"""Read private runs, check independent witnesses, emit numeric aggregates only."""
import hashlib
import json
from pathlib import Path
import sys
import re
from collections import Counter

PRIVATE = Path(__file__).resolve().parents[1] / '.private'
ROOT = PRIVATE / 'date-fns'
TARGET = 'src/isWeekend/index.ts'
clean = (ROOT / TARGET).read_bytes()
edited = clean.replace(b'day === 0 || ', b'')
expected = {'src/' + path + '.ts' for path in (
    'addBusinessDays/index', 'differenceInBusinessDays/index', 'eachWeekendOfInterval/index',
    'eachWeekendOfYear/test', 'fp/isWeekend/index', 'fp/isWeekendWithOptions/index',
    'index', 'isWeekend/test')}


def check_answer(answer, changed):
    assert answer['snapshot']['sha256'] == hashlib.sha256(edited if changed else clean).hexdigest()
    if 'A' in answer:
        assert {e['file'] for e in answer['A']} == expected
        for edge in answer['A']:
            assert edge['target'] == TARGET
            line, column = edge['span']['start']
            text = (ROOT / edge['file']).read_text(encoding='utf8').splitlines()[line-1]
            assert text[column-1:].startswith('"' + edge['specifier'] + '"')
    if 'B' in answer:
        b = answer['B']
        assert b['status'] == 'candidate' and b['case'] == 'returns the Monday when 1 day is added on the Friday'
        assert b['expected'] == '2020-01-13' and b['predicted'] == ('2020-01-12' if changed else '2020-01-13')
        assert b['test'] == 'src/addBusinessDays/test.ts' and b['assertion']['start'][0] == 19
        assert [e['target'] for e in b['chain']] == ['src/addBusinessDays/index.ts', TARGET]


def inventory(log):
    text = log.read_text(encoding='utf8', errors='replace')
    files = re.findall(r'^ [^ ] (src/[^ ]+/test\.ts) +\((\d+) tests?', text, re.M)
    assert {name for name, _ in files} == {p.relative_to(ROOT).as_posix() for p in (ROOT/'src').rglob('test.ts')}, log.name
    failures = Counter(re.findall(r'^ FAIL +(.+)$', text, re.M))
    total = sum(int(n) for _, n in files)
    assert re.search(rf'^ +Tests +{sum(failures.values())} failed .*\({total}\)', text, re.M), log.name
    return Counter(files), failures


def controls(folder):
    clean_files, before = inventory(folder / 'clean-test.log')
    edited_files, after = inventory(folder / 'edited-test.log')
    assert clean_files == edited_files
    assert inventory(folder / 'restored-test.log') == (clean_files, before)
    added = after - before
    assert not before - after
    assert any('returns the Monday when 1 day is added on the Friday' in k for k in added)
    assert any('returns true if the given date is in a weekend' in k for k in added)
    assert not any('returns false if the given date is not in a weekend' in k for k in after)
    print('Baseline failures:', sum(before.values()), 'additional:', sum(added.values()))
    return (clean_files, before), (edited_files, after)


def summarise(folder, name):
    def read(label):
        return json.loads((folder / (label + '.json')).read_bytes())
    event = read(name)
    rows = [read(label) for job in event['outputs'] for label in job]
    changed = not name.startswith(('noop', 'reset', 'parallel'))
    if event['diagnostic']:
        check_answer(event['diagnostic']['answer'], changed)
    for r in rows:
        test = r['label'].endswith('-test')
        assert r['exit'] == int(test and bool(oracles[changed][1])), r['label']
        if test:
            assert inventory(folder / (r['label'] + '.log')) == oracles[changed]
        if test and changed:
            assert r['friday'] and r['sunday']
        if 'answer' in r:
            check_answer(r['answer'], changed)
    for key in 'AB':
        assert sum(key in r.get('answer', {}) for r in rows) == sum(key in role for role in event['roles'])
    if 'C' in event['roles'] or 'ABC' in event['roles']:
        assert all(sum(r['label'].endswith('-' + k) for r in rows) == 1 for k in ('types', 'test'))
    start = event['start_ns']
    summary = {k: sum(r[k] for r in rows) for k in ('cpu_ms', 'read_bytes', 'write_bytes', 'processes', 'private_ws_mib_s')}
    summary.update({k: sum(r['metrics'][k] for r in rows if 'metrics' in r)
                    for k in ('reads', 'readBytes', 'parses', 'resolutions')})
    summary['wall_ms'] = (event['end_ns'] - start) / 1e6
    summary['B_job_end_ms'] = next(((r['end_ns'] - start) / 1e6 for r in rows if 'B' in r.get('answer', {})), None)
    print(name, json.dumps(summary))


oracles = controls(PRIVATE / sys.argv[1])
for arg in sys.argv[1:]:
    folder = PRIVATE / arg
    for path in sorted(folder.glob('*.json')):
        if 'outputs' in json.loads(path.read_bytes()):
            summarise(folder, path.stem)
