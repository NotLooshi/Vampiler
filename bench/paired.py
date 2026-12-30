"""Disposable, exclusive date-fns replay. One language-service process per block."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from time import perf_counter_ns as clock, sleep
import ctypes as c
import json
import os
import subprocess as sp
import sys

from loop import ROOT, PRIVATE, FILE, REV, NODE, git, family, FRIDAY


def sample(proc):
    mem = family.Memory()
    mem.cb = c.sizeof(mem)
    family._check(family._memory(int(proc._handle), c.byref(mem), mem.cb))
    status = (c.c_uint64 * 8)()
    status[0] = c.sizeof(status)
    family._check(family.kernel.GlobalMemoryStatusEx(c.byref(status)))
    return [clock(), mem.private_ws, mem.ws, mem.private_commit, mem.faults, status[2], status[4]]


def check(answer, data, clean):
    if data is None:
        assert answer['snapshot']['sha256'] is None and not answer['A']
        assert answer['B']['status'] == 'unresolved'
        assert any(d['code'] == 2307 for d in answer['diagnostics']['codes'])
        return
    assert answer['snapshot']['sha256'] == sha256(data).hexdigest()
    if 'diagnostics' in answer:
        assert not answer['diagnostics']['codes']
        assert len(answer['A']) == 8
    b = answer['B']
    assert b['case'] == FRIDAY and b['assertion']['start'][0] == 19 and b['assertion']['end'][0] == 23
    assert b['predicted'] == ('2020-01-13' if data == clean else '2020-01-12')
    assert b['expected'] == '2020-01-13'
    assert [e['target'] for e in b['chain']] == ['src/addBusinessDays/index.ts', 'src/isWeekend/index.ts']


def checks(out, node, label):
    npm = Path(node).parent / 'node_modules/npm/bin/npm-cli.js'
    report = out / (label + '.json')
    for kind, args in [('types', ['run', 'types']), ('test', ['test', '--', '--reporter=default',
                        '--reporter=json', '--outputFile=' + report.as_posix()])]:
        base = out / (label + '-' + kind)
        log = base.with_suffix('.log')
        with ThreadPoolExecutor(1) as pool:
            job = pool.submit(family.run, [node, str(npm), *args], str(ROOT), str(log))
            observed = None
            if kind == 'test':
                while not job.done() and not log.exists():
                    sleep(.02)
                with log.open('rb') as stream:
                    tail = b''
                    while True:
                        finished = job.done()
                        tail += stream.read()
                        if b' FAIL  src/addBusinessDays/test.ts > addBusinessDays > ' + FRIDAY.encode() in tail:
                            observed = clock()
                            break
                        if finished:
                            break
                        tail = tail[-256:]
                        sleep(.02)
            stats = job.result()
            stats['failure_seen_ns'] = observed
            base.with_suffix('.stats').write_text(json.dumps(stats))


def block(out, node, limit, clean, edited, order, contend):
    args = [node, *([f'--max-old-space-size={limit}'] if limit else []), *NODE[1:], 'trial']
    start = clock()
    with (out / f'{limit}.jsonl').open('x', encoding='utf8') as log, (out / f'{limit}.err').open('xb') as err, \
            sp.Popen(args, cwd=ROOT, stdin=sp.PIPE, stdout=sp.PIPE, stderr=err) as proc:
        def record(**row):
            print(json.dumps(row), file=log, flush=True)

        def ask(label, action, data, supersede=False):
            before = sample(proc)
            sent = clock()
            proc.stdin.write((action + '\n').encode())
            proc.stdin.flush()
            raw = proc.stdout.readline()
            received = clock()
            if not raw:
                raise RuntimeError((label, proc.wait()))
            response = json.loads(raw)
            if supersede:
                FILE.write_bytes(clean)
            current = FILE.read_bytes() if FILE.exists() else None
            valid = current == data
            delivery = clock()
            record(label=label, action=action, before=before, after=sample(proc), sent=sent,
                   received=received, delivery=delivery, valid=valid, **response)
            check(response['answer'], data, clean)
            assert valid != supersede
            return response['answer']

        def idle(label):
            series = [sample(proc)]
            for _ in range(20):
                sleep(.1)
                series.append(sample(proc))
            record(idle=label, samples=series)

        try:
            record(start=start, limit=limit)
            baseline = ask('initial', 'fresh', clean)
            idle('before')
            assert ask('noop', 'reuse', clean) == baseline
            for i, actions in enumerate(order):
                pair = []
                for action in actions:
                    if contend:
                        with ThreadPoolExecutor(1) as pool:
                            FILE.write_bytes(edited)
                            saved = clock()
                            label = f'c{limit}-{i}-{action}'
                            job = pool.submit(checks, out, node, label)
                            pair.append(ask(f'edit{i}', action, edited))
                            job.result()
                            record(bundle=label, saved=saved, done=clock())
                    else:
                        FILE.write_bytes(edited)
                        pair.append(ask(f'edit{i}', action, edited))
                    witness = ask('witness', 'narrow', edited)
                    assert witness == {k: pair[-1][k] for k in witness}
                    FILE.write_bytes(clean)
                    assert ask(f'reset{i}', 'reuse', clean) == baseline
                assert pair[0] == pair[1]
                print(limit, i, 'pair matched', flush=True)
            for action in ['compare', 'walk', 'walk', 'compare']:
                assert ask('ablation', action, clean) == baseline
            # Lose the entire change interval; never use silence as proof.
            moved = FILE.with_name('index.moved.ts')
            FILE.rename(moved)
            try:
                ask('lost-rename', 'gap', None)
            finally:
                moved.rename(FILE)
            assert ask('lost-restore', 'gap', clean) == baseline
            FILE.write_bytes(edited)
            assert ask('superseded', 'reuse', edited, True) == pair[0]
            assert ask('redirect', 'reuse', clean) == baseline
            idle('after')
            assert ask('return', 'reuse', clean) == baseline
            # Cancel the last reader of an isolated pure rebuild, never C.
            proc.stdin.write(b'fresh\n')
            proc.stdin.flush()
            sleep(.25)
            before = sample(proc)
            proc.terminate()
            code = proc.wait(timeout=30)
            record(cancel=before, exit=code, end=clock(), lateBytes=len(proc.stdout.read()))
        finally:
            proc.stdin.close()
            if proc.poll() is None:
                proc.kill()


if __name__ == '__main__':
    if not __debug__ or git('rev-parse', 'HEAD').decode() != REV or git('status', '--porcelain'):
        sys.exit('Expected assertions and clean pinned fixture')
    clean = FILE.read_bytes()
    edited = clean.replace(b'return day === 0 || day === 6;', b'return day === 6;')
    assert len(clean) - len(edited) == 13
    out = PRIVATE / sys.argv[1]
    out.mkdir()
    orders = [('reuse', 'fresh'), ('fresh', 'reuse')]
    node = str(Path(sys.argv[2]).resolve())
    os.environ['PATH'] = str(Path(node).parent) + ';' + os.environ['PATH']
    contend = sys.argv[3] == 'contend'
    try:
        for limit in map(int, sys.argv[4:] if contend else sys.argv[3:]):
            block(out, node, limit, clean, edited, orders[::-1] if limit else orders, contend)
    finally:
        if FILE.exists() and FILE.read_bytes() == edited:
            FILE.write_bytes(clean)
    assert not git('status', '--porcelain')
