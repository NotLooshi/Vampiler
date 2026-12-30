// Calibrate a boundary on a real source payload, outside scored runs.
const { fork } = require('node:child_process');
const { performance: p } = require('node:perf_hooks');
const { once } = require('node:events');
const fs = require('node:fs');

async function measure() {
  const payload = fs.readFileSync('src/addBusinessDays/test.ts');
  const dest = Buffer.allocUnsafe(payload.length);
  const begin = p.now();
  const worker = fork(__filename, ['child'], { serialization: 'advanced' });
  const exited = once(worker, 'exit');
  const [ready] = await once(worker, 'message');
  const result = { bytes: payload.length, readyMs: p.now()-begin, runtimeMs: ready,
    empty: [], roundtrip: [], copyBatch: [] };
  for (let i=0; i<50; i++) {
    for (const key of i%2 ? ['roundtrip','empty'] : ['empty','roundtrip']) {
      const data = key === 'empty' ? null : payload;
      const reply = once(worker, 'message');
      const t = p.now();
      worker.send(data);
      const [n] = await reply;
      result[key].push(p.now()-t);
      if (n !== (data?.length ?? 0)) throw Error('Truncated payload');
    }
    const t = p.now();
    for (let j=0; j<1000; j++) payload.copy(dest);
    result.copyBatch.push(p.now()-t);
    if (!dest.equals(payload)) throw Error('Copy failed');
  }
  const end = p.now();
  worker.disconnect();
  const [code] = await exited;
  if (code !== 0) throw Error('Worker failed');
  result.teardownMs = p.now()-end;
  console.log(JSON.stringify(result));
}
if (process.argv[2] === 'child') {
  process.on('message', data => process.send(data?.length ?? 0));
  process.send(p.now());
} else measure();
