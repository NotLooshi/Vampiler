"""Compare dual-reporter captures against source, prior failures and held-out runs."""
from collections import Counter
from pathlib import Path
import json
import re
import sys

from loop import ROOT, PRIVATE, FRIDAY, SUNDAY


def key(file, suite, title):
    return (file, *suite, title)


def capture(path, inventory, order):
    data = json.loads(path.read_bytes())
    actual = []
    for result in data['testResults']:
        file = Path(result['name']).relative_to(ROOT).as_posix()
        assert [(i['ancestorTitles'][1:], i['title']) for i in result['assertionResults']] == order[file], file
        for item in result['assertionResults']:
            ancestors = item['ancestorTitles']
            assert ancestors[0] == ''
            actual.append((key(file, ancestors[1:], item['title']), item['status']))
    assert Counter(k for k, _ in actual) == inventory, path.name
    assert all(s in ('passed', 'failed', 'skipped') for _, s in actual)
    assert len(actual) == data['numTotalTests']
    assert sum(s == 'failed' for _, s in actual) == data['numFailedTests']
    return Counter(actual)


def failures(rows):
    return Counter(' > '.join(k) for k, s in rows.elements() if s == 'failed')


def verify(folder, previous, source):
    cases = json.loads(source.read_bytes())
    inventory = Counter(key(f, a, t) for f, a, t, _, _ in cases)
    skipped = Counter(key(f, a, t) for f, a, t, skip, _ in cases if skip)
    order = {}
    for file, suite, title, _, offset in cases:
        order.setdefault(file, []).append((suite, title))
    print('source', inventory.total(), 'duplicate occurrences', inventory.total() - len(inventory))
    runs = {}
    for version in (20, 24):
        for snapshot in ('clean', 'edited', 'restored'):
            name = snapshot + str(version)
            rows = capture(folder / (name + '.json'), inventory, order)
            runs[name] = rows
            assert Counter(k for k, s in rows.elements() if s == 'skipped') == skipped
            failed = failures(rows)
            log = (previous / (snapshot + '-test.log')).read_text(encoding='utf8')
            prior = Counter(re.findall(r'^ FAIL +(.+)$', log, re.M))
            log_now = (folder / (name + '-test.log')).read_text(encoding='utf8')
            assert failed == Counter(re.findall(r'^ FAIL +(.+)$', log_now, re.M))
            for kind, code in [('types', 0), ('test', int(bool(failed)))]:
                assert json.loads((folder / (name + '-' + kind + '.stats')).read_bytes())['exit'] == code
            if version == 24:
                assert failed == prior
            for title in (FRIDAY, SUNDAY, 'returns false if the given date is not in a weekend'):
                assert sum(n for (k, s), n in rows.items() if k[-1] == title and k[0] in
                           ('src/isWeekend/test.ts', 'src/addBusinessDays/test.ts') and
                           s == ('failed' if snapshot == 'edited' and title != 'returns false if the given date is not in a weekend' else 'passed')) == 1
            print(name, 'failed', failed.total(), 'outside previous', (failed - prior).total())
        assert runs['clean'+str(version)] == runs['restored'+str(version)]
    for version in ('20', '24'):
        clean, edit = (failures(runs[state + version]) for state in ('clean', 'edited'))
        assert not clean - edit
        print(version, 'new failures', (edit - clean).total())
    delta = failures(runs['edited24']) - failures(runs['clean24'])
    extra = failures(runs['edited20']) - failures(runs['clean20'])
    print('shared', (delta & extra).total(), 'pin only', (extra - delta).total())
    for replay in sys.argv[4:]:
        paths = sorted((PRIVATE / replay).glob('c*.json'))
        assert len(paths) == 4
        for path in paths:
            assert capture(path, inventory, order) == runs['edited20']
            for kind, code in [('types', 0), ('test', 1)]:
                stats = json.loads(path.with_name(path.stem + '-' + kind + '.stats').read_bytes())
                assert stats['exit'] == code
        print('held-out full check pairs matched', len(paths))
    # Preserve counts, substitute one passing identity or change only its status.
    rows = runs['clean20']
    passed = next(k for k, s in rows if s == 'passed')
    altered = rows.copy()
    altered[passed, 'passed'] -= 1
    altered[('substitute',), 'passed'] += 1
    assert Counter(k for k, s in altered.elements()) != inventory
    altered = rows.copy()
    altered[passed, 'passed'] -= 1
    altered[passed, 'failed'] += 1
    assert altered != runs['restored20']


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Assertions required')
    verify(*(PRIVATE / arg for arg in sys.argv[1:4]))
