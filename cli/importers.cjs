// One compiler program per request. The project and its compiler must be trusted.
'use strict'
const fs = require('node:fs')
const path = require('node:path')
const { createHash } = require('node:crypto')
const root = process.cwd()
const relative = file => path.relative(root, file).split(path.sep).join('/')

// Content identity, not a lock. Include dependencies, untracked files and empty
// directories. Ignore only the root Git metadata, never a resolution candidate.
function revision(view) {
  const hash = createHash('sha256')
  const record = fields => hash.update(JSON.stringify(fields) + '\n')
  record(['vamp-tree-v1', fs.realpathSync.native(root)])
  const buffer = Buffer.alloc(128 * 1024)
  let bytes = 0
  function visit(dir) {
    const entries = { files: [], directories: [] }
    if (view) view.directories.set(view.key(dir), entries)
    const children = fs.readdirSync(dir, { withFileTypes: true })
    children.sort((a, b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0)
    for (const stat of children) {
      const name = stat.name
      if (dir === root && name === '.git') continue
      const file = path.join(dir, name)
      if (stat.isDirectory()) {
        entries.directories.push(name)
        record(['dir', relative(file)])
        visit(file)
        continue
      }
      if (!stat.isFile()) throw Error('unsupported link or special file')
      entries.files.push(name)
      const content = createHash('sha256')
      const chunks = []
      const fd = fs.openSync(file, 'r')
      try {
        let size
        while ((size = fs.readSync(fd, buffer)) > 0) {
          const part = buffer.subarray(0, size)
          content.update(part)
          if (view) {
            bytes += size
            if (bytes > 128 * 1024 * 1024) throw Error('snapshot exceeds 128 MiB')
            chunks.push(Buffer.from(part))
          }
        }
      } finally {
        fs.closeSync(fd)
      }
      if (view) view.files.set(view.key(file), chunks.length === 1 ? chunks[0] : Buffer.concat(chunks))
      record(['file', relative(file), content.digest('hex')])
    }
  }
  visit(root)
  return hash.digest('hex')
}

// Guarded resolution operates on exactly the captured bytes and directory names.
// Compiler and runtime are trusted. No fallback to an ancestor node_modules.
function snapshot(expected) {
  const files = new Map()
  const directories = new Map()
  const key = file => process.platform === 'win32' ? path.resolve(file).toLowerCase() : path.resolve(file)
  const entries = dir => directories.get(key(dir)) || { files: [], directories: [] }
  const id = revision({ files, directories, key })
  if (expected !== null && id !== expected) return null
  const host = {
    fileExists: file => files.has(key(file)),
    directoryExists: dir => directories.has(key(dir)),
    getDirectories: dir => entries(dir).directories,
    realpath: file => file,
    readFile(file) {
      const data = files.get(key(file))
      if (!data) return undefined
      return new TextDecoder('utf-8', { fatal: true }).decode(data)
    },
    readDirectory(dir, extensions, excludes, includes, depth) {
      const ts = compiler()
      return ts.matchFiles(dir, extensions, excludes, includes, ts.sys.useCaseSensitiveFileNames,
        root, depth, entries, host.realpath)
    }
  }
  return { id, host, files, key }
}

function compiler() {
  return require(path.join(root, 'node_modules/typescript/lib/typescript.js'))
}

function inventory(args, session) {
  const pinned = args[0] === '--revision'
  const guarded = pinned || args[0] === '--current'
  const expected = pinned ? args[1] : null
  const targets = args.slice(pinned ? 2 : guarded ? 1 : 0)
  if ((pinned && !/^[a-f0-9]{64}$/.test(expected)) ||
      !targets.length || targets.some(t => !t || t.startsWith('--'))) {
    throw Error('expected [--revision ID | --current] FILE...')
  }
  const view = guarded ? snapshot(expected) : null
  if (guarded && !view) return null
  if (session) {
    const data = view.files.get(view.key('node_modules/typescript/lib/typescript.js'))
    if (!data) throw Error('missing compiler')
    const digest = createHash('sha256').update(data).digest('hex')
    if (session.compiler && digest !== session.compiler) throw Error('compiler changed, restart session')
    session.compiler = digest
  }
  const ts = compiler()
  const config = path.join(root, 'tsconfig.json')
  const parsed = ts.getParsedCommandLineOfConfigFile(config, {}, {
    ...ts.sys,
    ...view?.host,
    onUnRecoverableConfigFileDiagnostic() { throw Error('cannot read tsconfig.json') }
  })
  if (!parsed || parsed.errors.length || parsed.projectReferences?.length) {
    throw Error('expected one valid tsconfig.json without project references')
  }
  // NodeNext resolves each literal in its containing module's mode.
  const host = ts.createCompilerHost(parsed.options, true)
  if (view) Object.assign(host, view.host)
  host.trace = () => {}
  if (session) {
    // Keep one generation of syntax only. Resolve imports again on every request.
    const options = JSON.stringify(parsed.options)
    const previous = options === session.options ? session.syntax : new Map()
    const syntax = new Map()
    const parse = host.getSourceFile
    host.getSourceFile = (file, language, onError, fresh) => {
      const key = view.key(file)
      const old = previous.get(file)
      const bytes = view.files.get(key)
      const format = language.impliedNodeFormat
      const source = !fresh && old && old.format === format && bytes?.equals(old.bytes)
        ? old.source : parse(file, language, onError, fresh)
      if (source && bytes) syntax.set(file, { bytes, format, source })
      return source
    }
    session.options = options
    session.syntax = syntax
  }
  const program = ts.createProgram(parsed.fileNames, parsed.options, host)
  const roots = new Set(parsed.fileNames.map(f => program.getSourceFile(f)))
  const bySource = new Map()
  const results = targets.map(target => {
    const source = program.getSourceFile(path.resolve(target))
    if (!source || !roots.has(source)) throw Error('target must be a configured source file')
    if (!bySource.has(source)) {
      bySource.set(source, { target: relative(source.fileName), rootCount: parsed.fileNames.length, imports: [] })
    }
    return bySource.get(source)
  })

  for (const file of parsed.fileNames) {
    const source = program.getSourceFile(file)
    if (!source || !host.fileExists(file) || program.getSyntacticDiagnostics(source).length) {
      throw Error('missing or invalid project source')
    }
    const position = offset => {
      const { line, character } = source.getLineAndCharacterOfPosition(offset)
      return [line + 1, character + 1]
    }
    for (const s of source.statements) {
      if (!ts.isImportDeclaration(s) && !ts.isExportDeclaration(s)) continue
      const spec = s.moduleSpecifier
      if (!spec || !ts.isStringLiteral(spec)) continue
      const resolved = program.getResolvedModuleFromModuleSpecifier(spec, source)?.resolvedModule
      if (!resolved) {
        if (spec.text.startsWith('.')) {
          throw Error('unresolved relative import in ' + JSON.stringify(relative(file)))
        }
        continue
      }
      const result = bySource.get(program.getSourceFile(resolved.resolvedFileName))
      if (!result) continue
      result.imports.push({
        file: relative(file), kind: ts.isImportDeclaration(s) ? 'import' : 're-export',
        specifier: spec.text, target: result.target,
        start: position(spec.getStart(source)), end: position(spec.getEnd())
      })
    }
  }
  if (guarded && revision() !== view.id) return null
  if (!guarded && targets.length === 1) return results[0]
  return { revision: view?.id ?? null, results }
}

async function main() {
  if (process.argv[2] === 'revision') console.log(revision())
  else if (process.argv[3] === '--session' && process.argv.length === 4) {
    const session = {}
    const lines = require('node:readline').createInterface({ input: process.stdin, crlfDelay: Infinity })
    try {
      for await (const line of lines) {
        const { revision, current, targets } = JSON.parse(line)
        const latest = current === true && revision === undefined
        const pinned = current === undefined && typeof revision === 'string'
        if ((!latest && !pinned) || !Array.isArray(targets)) throw Error('expected one selector and targets')
        const selector = latest ? ['--current'] : ['--revision', revision]
        const result = inventory([...selector, ...targets], session)
        if (!result) {
          console.error('vamp: workspace revision mismatch')
          process.exitCode = 4
          break
        }
        console.log(JSON.stringify(result))
      }
    } finally {
      lines.close()
      process.stdin.destroy()
    }
  }
  else {
    const result = inventory(process.argv.slice(3))
    if (result === null) {
      console.error('vamp: workspace revision mismatch')
      process.exitCode = 4
    } else console.log(JSON.stringify(result))
  }
}

main().catch(error => {
  console.error('vamp: incomplete importer inventory. ' + error.message)
  process.exitCode = 2
})
