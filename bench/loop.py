"""Run only against an exclusive disposable checkout. Never run on a working project."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import perf_counter_ns, time, sleep
import json
import re
import subprocess as sp
import sys
import family

HERE = Path(__file__).resolve().parent
PRIVATE = HERE.parent / '.private'
ROOT = PRIVATE / 'date-fns'
REV = '313b902b9a72c64501074db9bc2b9897d2db5140'
FILE = ROOT / 'src/isWeekend/index.ts'
NODE = ['node', str(HERE / 'consumer.cjs')]
NPM = ['cmd.exe', '/d', '/c', 'npm']
CHECKS = {'types': NPM + ['run', 'types'], 'test': NPM + ['test']}
FRIDAY = 'returns the Monday when 1 day is added on the Friday'
SUNDAY = 'returns true if the given date is in a weekend'


def git(*args):
    return sp.check_output(['git', *args], cwd=ROOT).strip()


def execute(label, argv):
    log = OUT / (label + '.log')
    stats = family.run(argv, str(ROOT), str(log))
    row = {'label': label, **stats}
    if argv[:2] == NODE and not stats['exit']:
        row.update(json.loads(log.read_bytes()))
    if argv == CHECKS['test']:
        text = re.sub(r'\x1b\[[0-9;]*m', '', log.read_text(encoding='utf8', errors='replace'))
        row.update(friday=FRIDAY in text, sunday=SUNDAY in text,
                   summary=re.findall(r'^\s*(?:Tests|Test Files) +(.+)$', text, re.M))
    (OUT / (label + '.json')).write_text(json.dumps(row), encoding='utf8')
    print(label, stats['exit'], round(stats['ms']), row.get('summary', ''), flush=True)
    return row


def canonical(label):
    return [execute(label + '-' + k, v) for k, v in CHECKS.items()]


def local(role, label):
    if role == 'C':
        return canonical(label)
    return [execute(label, NODE + [role])]


def bundle(label, roles, adapter=local, editor=None, gap=0):
    start = perf_counter_ns()
    if editor:
        editor.stdin.write('\n')
        editor.stdin.flush()
    with ThreadPoolExecutor(len(roles)) as pool:
        jobs = []
        for i, role in enumerate(roles):
            if i and gap:
                sleep(gap)
            jobs.append(pool.submit(adapter, role, f'{label}-{i}-{role}'))
        diagnostic = json.loads(editor.stdout.readline()) if editor else None
        results = [job.result() for job in jobs]
    event = dict(start_ns=start, end_ns=perf_counter_ns(), roles=roles, diagnostic=diagnostic,
                 outputs=[[r['label'] for r in rows] for rows in results])
    (OUT / (label + '.json')).write_text(json.dumps(event), encoding='utf8')
    return results


def trace_resolution(label):
    row = execute(label, CHECKS['types'] + ['--', '--traceResolution'])
    text = (OUT / (label + '.log')).read_text(encoding='utf8', errors='replace')
    expected = 'was not resolved' if label == 'moved' else 'was successfully resolved'
    if f"Module name '../isWeekend/index.js' {expected}" not in text:
        raise ValueError(f'{label}: missing independent resolver evidence')
    return row


def simulate():
    with sp.Popen(NODE + ['editor'], cwd=ROOT, text=True, encoding='utf8',
                  stdin=sp.PIPE, stdout=sp.PIPE) as editor:
        try:
            (OUT / 'ready.json').write_text(json.dumps(json.loads(editor.stdout.readline())))
            sleep(2)
            bundle('noop', ['AB'], editor=editor)
            for n, roles in enumerate([['ABC'], ['AB', 'C'], ['A', 'B', 'C']]):
                if n:
                    FILE.write_bytes(clean)
                    bundle(f'reset{n}', ['B'], editor=editor)
                FILE.write_bytes(edited)
                bundle(f'save{n+1}', roles, adapter=simulated, editor=editor)
            bundle('same', ['A', 'A'])
            bundle('different', ['A', 'B'])
            bundle('stagger', ['A', 'B'], gap=0.25)
            sleep(30)
            bundle('idle', ['AB'], editor=editor)
        finally:
            editor.stdin.close()
            editor.wait(timeout=30)


def simulated(role, label):
    if role == 'ABC':
        return local('AB', label) + local('C', label)
    return local(role, label)


if __name__ == '__main__':
    if git('rev-parse', 'HEAD').decode() != REV or git('status', '--porcelain'):
        sys.exit('Expected clean, pinned disposable fixture')
    clean = FILE.read_bytes()
    old = b'return day === 0 || day === 6;'
    if clean.count(old) != 1:
        sys.exit('Unexpected predicate')
    edited = clean.replace(old, b'return day === 6;')
    OUT = PRIVATE / f'run-{int(time())}'
    OUT.mkdir()
    print(OUT.name, flush=True)
    layer = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if layer not in ('raw', 'parallel', 'local', 'all'):
        sys.exit('Use raw, parallel, local or all')
    try:
        if layer in ('raw', 'all'):
            canonical('clean')
            FILE.write_bytes(edited)
            canonical('edited')
            FILE.write_bytes(clean)
            canonical('restored')
            moved = FILE.with_name('index.moved.ts')
            FILE.rename(moved)
            try:
                trace_resolution('moved')
            finally:
                moved.rename(FILE)
            trace_resolution('back')
        if layer in ('parallel', 'all'):
            execute('startup', ['node', '-e', 'process.stdout.write(String(performance.now()))'])
            bundle('parallel', ['types', 'test'], lambda role, label: [execute(label, CHECKS[role])])
        if layer in ('local', 'all'):
            simulate()
    finally:
        if FILE.exists() and FILE.read_bytes() == edited:
            FILE.write_bytes(clean)
    if git('status', '--porcelain'):
        sys.exit('Fixture changed during capture; quarantine results')
