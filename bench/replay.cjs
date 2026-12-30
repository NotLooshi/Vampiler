// Frozen fixture replay. Equality here covers one source-derived fact, not a project.
const fs = require('node:fs');
const { performance: clock } = require('node:perf_hooks');
const ts = require(require.resolve('typescript', { paths: [process.cwd()] }));
const path = 'src/isWeekend/index.ts';
const source = fs.readFileSync(path, 'utf8');
const sunday = source.replace('day === 0 || ', '');
if (sunday === source) throw Error('Unexpected predicate');
const versions = [source, sunday, sunday + '\n', source];
function derive(text) {
  const tree = ts.createSourceFile(path, text, ts.ScriptTarget.Latest, true);
  const fn = tree.statements.find(s => s.name?.text === 'isWeekend');
  return fn.body.statements.find(ts.isReturnStatement).expression.getText(tree);
}
const expected = versions.map(derive);
// Arrival times are replay coordinates, not wall-clock measurements.
const events = [[0,0,'editor'],[0,0,'A'],[0,0,'B'],[250,0,'B'],[500,1,'A'],
  [501,1,'B'],[502,1,'editor'],[600,2,'editor'],[900,3,'A'],[31000,3,'B'],[31000,3,'A']];
function replay(policy) {
  let entry, previous = -Infinity, retain = false, start, lastRead;
  const m = { builds:0, hits:0, changes:0, falseKeep:0, falseDrop:0, switches:0, byteMs:0, unusedByteMs:0,
    peakPayload:0, buildMs:0, validateMs:0, policyMs:0, transitionMs:0 };
  function discard(at) {
    if (!entry) return;
    m.byteMs += entry.size * (at - start);
    m.unusedByteMs += entry.size * (at - lastRead);
    entry = undefined;
  }
  const begin = clock.now();
  for (const [i, [at, version]] of events.entries()) {
    const text = versions[version];
    let t = clock.now();
    const keep = policy === 'adaptive' ? at - previous <= 300 : policy !== 'fresh';
    if (policy === 'adaptive' && retain !== keep) m.switches++;
    retain = keep;
    m.policyMs += clock.now() - t;
    t = clock.now();
    if (policy === 'burst' && at - previous > 300) discard(previous + 300);
    if (!keep) discard(at);
    m.transitionMs += clock.now() - t;
    t = clock.now();
    const hit = entry && entry.text === text;
    m.validateMs += clock.now() - t;
    let value;
    if (hit) {
      m.hits++;
      value = entry.value;
      lastRead = at;
    } else {
      if (entry) m.changes++;
      discard(at);
      t = clock.now();
      value = derive(text);
      m.buildMs += clock.now() - t;
      m.builds++;
      if (keep) {
        t = clock.now();
        entry = { text, value, size: Buffer.byteLength(text) + Buffer.byteLength(value) };
        m.peakPayload = Math.max(m.peakPayload, entry.size);
        lastRead = start = at;
        m.transitionMs += clock.now() - t;
      }
    }
    if (value !== expected[version]) throw Error('Invalid reuse');
    // Score after deciding; no future observations are inputs to the policy.
    const next = events[i + 1];
    const reuse = next && versions[next[1]] === text;
    if (keep && !reuse) m.falseKeep++;
    if (!keep && reuse) m.falseDrop++;
    previous = at;
  }
  discard(previous + (policy === 'burst' ? 300 : 2000));
  m.elapsedMs = clock.now() - begin;
  return m;
}
const policies = ['fresh','burst','retain','adaptive'];
const samples = [];
for (let round=0; round<12; round++) {
  policies.push(policies.shift());
  for (const policy of policies) samples.push({round,policy,...replay(policy)});
}
console.log(JSON.stringify({events,expected,samples}));
