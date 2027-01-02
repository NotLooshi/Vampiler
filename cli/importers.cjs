// One compiler program per request. The project and its compiler must be trusted.
'use strict'
const fs = require('node:fs')
const path = require('node:path')
const root = process.cwd()
const relative = file => path.relative(root, file).split(path.sep).join('/')

function inventory(target) {
  const ts = require(path.join(root, 'node_modules/typescript/lib/typescript.js'))
  const config = path.join(root, 'tsconfig.json')
  const parsed = ts.getParsedCommandLineOfConfigFile(config, {}, {
    ...ts.sys,
    onUnRecoverableConfigFileDiagnostic() { throw Error('cannot read tsconfig.json') }
  })
  if (!parsed || parsed.errors.length || parsed.projectReferences?.length) {
    throw Error('expected one valid tsconfig.json without project references')
  }
  // NodeNext resolves each literal in its containing module's mode.
  const host = ts.createCompilerHost(parsed.options, true)
  const program = ts.createProgram(parsed.fileNames, parsed.options, host)
  const wanted = program.getSourceFile(path.resolve(target))
  if (!wanted || !parsed.fileNames.some(file => program.getSourceFile(file) === wanted)) {
    throw Error('target must be a configured source file')
  }

  const imports = []
  for (const file of parsed.fileNames) {
    const source = program.getSourceFile(file)
    if (!source || !fs.statSync(file).isFile() || program.getSyntacticDiagnostics(source).length) {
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
      if (program.getSourceFile(resolved.resolvedFileName) !== wanted) continue
      imports.push({
        file: relative(file), kind: ts.isImportDeclaration(s) ? 'import' : 're-export',
        specifier: spec.text, target: relative(wanted.fileName),
        start: position(spec.getStart(source)), end: position(spec.getEnd())
      })
    }
  }
  return { target: relative(wanted.fileName), rootCount: parsed.fileNames.length, imports }
}

try {
  console.log(JSON.stringify(inventory(process.argv[2])))
} catch (error) {
  console.error('vamp: incomplete importer inventory. ' + error.message)
  process.exitCode = 2
}
