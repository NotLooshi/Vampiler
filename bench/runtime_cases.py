"""Run from an exclusive installed fixture via the same portable npm on both Nodes."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from time import process_time

from loop import FILE, PRIVATE, REV, ROOT, family, git


def capture(folder, pinned):
    npm = str(pinned.parent / 'node_modules/npm/bin/npm-cli.js')
    nodes = {20: str(pinned), 24: shutil.which('node')}
    for version, expected in [(20, b'v20.14.0'), (24, b'v24.14.0')]:
        assert subprocess.check_output([nodes[version], '-v']).strip() == expected
        assert subprocess.check_output([nodes[version], npm, '-v']).strip() == b'10.7.0'
    path = os.environ['PATH']
    clean = FILE.read_bytes()
    edited = clean.replace(b'return day === 0 || day === 6;', b'return day === 6;')
    assert len(clean) - len(edited) == 13
    folder.mkdir()
    try:
        for state in ('clean', 'edited', 'restored'):
            if state != 'clean':
                FILE.write_bytes(edited if state == 'edited' else clean)
            for version in ((24, 20) if state == 'edited' else (20, 24)):
                node = nodes[version]
                os.environ['PATH'] = str(Path(node).parent) + ';' + path
                name = state + str(version)
                report = folder / (name + '.json')
                for kind, args in [('types', ['run', 'types']), ('test', ['test', '--', '--reporter=default',
                                   '--reporter=json', '--outputFile=' + report.as_posix()])]:
                    label = name + '-' + kind
                    before = process_time()
                    stats = family.run([node, npm, *args], str(ROOT), str(folder / (label + '.log')))
                    stats['observer'] = process_time() - before
                    (folder / (label + '.stats')).write_text(json.dumps(stats))
                    print(label, stats['exit'], round(stats['ms']), flush=True)
                    if kind == 'test' and not report.exists():
                        raise ValueError('Missing case data')
    finally:
        if FILE.read_bytes() == edited:
            FILE.write_bytes(clean)
        os.environ['PATH'] = path
    assert not git('status', '--porcelain')


if __name__ == '__main__':
    if not __debug__ or git('rev-parse', 'HEAD').decode() != REV or git('status', '--porcelain'):
        sys.exit('Expected assertions and clean pinned fixture')
    capture(PRIVATE / sys.argv[1], Path(sys.argv[2]).resolve())
