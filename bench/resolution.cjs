'use strict';
// Disposable two-edge experiment, not an importer inventory. Exclusive frozen
// root, compiler settings, ESM mode, requests and authority for the whole run.
const ts = require(require.resolve('typescript', { paths: [process.cwd()] }));
const path = require('node:path');
const assert = require('node:assert/strict');
const { performance } = require('node:perf_hooks');
const root = process.cwd();
const config = ts.readConfigFile('tsconfig.json', ts.sys.readFile);
assert(!config.error && !config.config.extends);
const { options, errors } = ts.convertCompilerOptionsFromJson(config.config.compilerOptions, root);
assert(!errors.length && options.moduleResolution === ts.ModuleResolutionKind.NodeNext);
const queries = [
  ['src/addBusinessDays/test.ts', './index.js', 'src/addBusinessDays/index.ts'],
  ['src/addBusinessDays/index.ts', '../isWeekend/index.js', 'src/isWeekend/index.ts'],
].map(([source, specifier, target]) => [path.resolve(source), specifier, path.resolve(target)]);
const makeCache = () => ts.createModuleResolutionCache(root, ts.createGetCanonicalFileName(ts.sys.useCaseSensitiveFileNames), options);
const probes = [];
const host = { useCaseSensitiveFileNames: ts.sys.useCaseSensitiveFileNames, getCurrentDirectory: () => root };
for (const method of ['readFile', 'fileExists', 'directoryExists', 'realpath', 'getDirectories']) {
  host[method] = (...args) => {
    const value = ts.sys[method](...args);
    if (!probes.some(p => p.method === method && p.args.length === args.length && p.args.every((a, i) => a === args[i]))) {
      probes.push({ method, args, value });
    }
    return value;
  };
}
function resolve(sys, cache) {
  for (const [source, specifier, target] of queries) {
    const result = ts.resolveModuleName(specifier, source, options, sys, cache, undefined, ts.ModuleKind.ESNext);
    assert.equal(path.resolve(result.resolvedModule.resolvedFileName), target);
  }
}
function prove() {
  for (const p of probes) assert.deepEqual(ts.sys[p.method](...p.args), p.value);
}
const begin = performance.now();
const cache = makeCache();
resolve(host, cache);
const captureMs = performance.now() - begin;
assert(probes.length);
const policies = {
  bare: () => resolve(ts.sys),
  fresh: () => resolve(ts.sys, makeCache()),
  sealed: () => resolve(ts.sys, cache),
  recheck: () => { prove(); resolve(ts.sys, cache); },
};
const order = Object.keys(policies);
const rows = [];
for (let round = 0; round < 12; round++) {
  for (const mode of order) {
    const cpu = process.cpuUsage();
    const start = performance.now();
    policies[mode]();
    const ms = performance.now() - start;
    const { user, system } = process.cpuUsage(cpu);
    rows.push({ round, mode, ms, cpuUs: user + system });
  }
  order.push(order.shift());
}
const changed = probes.find(p => typeof p.value === 'boolean');
assert(changed);
changed.value = !changed.value;
assert.throws(prove, assert.AssertionError);
changed.value = !changed.value;
prove();
console.log(JSON.stringify({ captureMs, rows, probes: probes.map(p => [p.method, p.value === false,
  typeof p.value === 'string' ? Buffer.byteLength(p.value) : 0]) }));
