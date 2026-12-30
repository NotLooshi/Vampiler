// Out-of-band instrumentation: never use this run as an uninstrumented timing.
const { spawn } = require('node:child_process');
const { once } = require('node:events');
const path = require('node:path');
const { createInterface } = require('node:readline');

async function observe() {
  const child = spawn(process.execPath, ['--trace-gc-nvp', path.join(__dirname, 'consumer.cjs'), 'AB'],
    { stdio: ['ignore', 'pipe', 'inherit'] });
  const done = once(child, 'exit');
  const recipients = new Map([['first', new AbortController()], ['second', new AbortController()]]);
  const delivered = [];
  let bytes = 0, collections = 0, payload;
  for await (const line of createInterface({input:child.stdout})) {
    // V8 and JS buffer stdout independently on Windows. A trace record
    // can straddle the complete JSON message, even within a single line.
    const start = line.indexOf('{"answer":');
    const trace = start < 0 ? line : line.slice(0, start);
    for (const match of trace.matchAll(/\ballocated=(\d+)/g)) {
      bytes += Number(match[1]);
      if (++collections === 1) recipients.get('first').abort();
    }
    if (start >= 0) {
      payload = JSON.parse(line.slice(start));
      for (const [name, recipient] of recipients) {
        if (!recipient.signal.aborted) delivered.push(name);
      }
    }
  }
  const [code] = await done;
  if (code || !collections || delivered.join() !== 'second' || !payload.answer.A.length ||
      payload.answer.B.status !== 'candidate') throw Error('Incomplete observation');
  console.log(JSON.stringify({collections, bytes, delivered, prediction:payload.answer.B.prediction}));
}
observe();
