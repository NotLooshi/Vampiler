// Opt-in Linux lab only. Run with trusted tools in a disposable offline container.
'use strict'
const fs = require('node:fs')
const path = require('node:path')
const { tmpdir } = require('node:os')
const { spawnSync } = require('node:child_process')
const { isDeepStrictEqual: equal } = require('node:util')

const dir = fs.mkdtempSync(path.join(tmpdir(), 'placement-'))
const via = 'node_modules/via'
const top = 'node_modules/dep'
const inner = via + '/' + top
const write = (file, data) => fs.writeFileSync(path.join(dir, file),
  typeof data === 'string' ? data : JSON.stringify(data))

function run(tool, args, status = 0, cwd = dir) {
  const p = spawnSync(tool, args, {
    cwd, encoding: 'utf8', timeout: 15000, killSignal: 'SIGKILL',
    env: { ...process.env, npm_config_offline: 'true', npm_config_ignore_scripts: 'true' }
  })
  const diagnosticOnStderr = tool === 'tsb' && status === 2
  if (p.error || p.status !== status || (diagnosticOnStderr ? p.stdout : p.stderr)) {
    throw Error(tool + ' failed or returned unexpected diagnostics')
  }
  return (diagnosticOnStderr ? p.stderr : p.stdout).trim()
}

function chains(raw) {
  return JSON.parse(raw).map(row => {
    const chain = []
    for (let item = row; ; ) {
      if (item.location === dir || item.location === '') return chain
      if (item.version !== '1.0.0' || item.dependents.length !== 1) throw Error('ambiguous chain')
      chain.push([item.name, item.location])
      item = item.dependents[0].from
    }
  }).sort((a, b) => a.length - b.length)
}

function target(cwd, location) {
  const file = run(process.execPath, ['-p', "require.resolve('dep')"], 0, cwd)
  if (path.dirname(file) !== path.join(dir, location)) throw Error('unexpected package location')
  return path.basename(file, '.js')
}

function snapshot() {
  return fs.readdirSync(dir, { recursive: true, withFileTypes: true }).map(entry => {
    const file = path.join(entry.parentPath, entry.name)
    return [file, entry.isDirectory() ? null : fs.readFileSync(file)]
  })
}

function probe() {
  fs.mkdirSync(path.join(dir, inner), { recursive: true })
  fs.mkdirSync(path.join(dir, top))
  const base = { version: '1.0.0', dependencies: { dep: '1.0.0' } }
  write('package.json', { ...base, name: 'consumer', dependencies: { ...base.dependencies, via: '1.0.0' } })
  write(via + '/package.json', { ...base, name: 'via' })
  write('tsconfig.json', { compilerOptions: { module: 'Node16', moduleResolution: 'Node16',
    skipLibCheck: true, noEmit: true }, files: ['index.ts'] })
  write('index.ts', 'import {n} from "dep"; const v: number = n;\n')
  const dep = { name: 'dep', version: '1.0.0', types: './a.d.ts', exports: './a.js' }
  write(inner + '/package.json', dep)
  for (const d of [top, inner]) {
    write(d + '/a.js', 'exports.n=1')
    write(d + '/b.js', 'exports.n="s"')
    write(d + '/a.d.ts', 'export declare const n: number;')
    write(d + '/b.d.ts', 'export declare const n: string;')
  }
  const expected = [[['dep', top]], [['dep', inner], ['via', via]]]
  return ['a', 'b', 'a'].map(key => {
    write(top + '/package.json', { ...dep, exports: './' + key + '.js' })
    const before = snapshot()
    const root = target(dir, top)
    const nested = target(path.join(dir, via), inner)
    if (root !== key || nested !== 'a') throw Error('unexpected Node result')
    const npm = chains(run('npm', ['explain', 'dep', '--json']))
    const gush = chains(run('gush', ['why', 'dep', '--json']))
    if (!equal(npm, expected) || !equal(gush, npm)) throw Error('placement mismatch')
    const diagnostic = key === 'b' ? 2322 : 0
    const check = tool => {
      const result = run(tool, ['-p', 'tsconfig.json'], diagnostic ? 2 : 0)
      const expectedText = diagnostic ? "index.ts(1,30): error TS2322: Type 'string' is not assignable to type 'number'." : ''
      if (result !== expectedText) throw Error(tool + ' diagnostic mismatch')
      return diagnostic
    }
    const tsc = check('tsc')
    const tsb = check('tsb')
    if (!equal(before, snapshot())) throw Error('fixture changed')
    return { root, nested, gushMatchesNpm: true, tsc, tsb }
  })
}

try {
  console.log(JSON.stringify(probe()))
} catch (error) {
  console.error('Probe inconclusive. ' + (error.constructor === Error ? error.message : 'Check tools and fixture format.'))
  process.exitCode = 1
} finally {
  fs.rmSync(dir, { recursive: true, force: true })
}
