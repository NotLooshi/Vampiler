"""Optional V02 acceptance run using an installed date-fns 4.1.0 source checkout."""
from collections import Counter
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from importers import VAMP

TARGET = "src/isWeekend/index.ts"
# Independently audited inventory from docs/implementation/reference.md
FILES = [
    ("addBusinessDays/index.ts", "../isWeekend/index.js"),
    ("differenceInBusinessDays/index.ts", "../isWeekend/index.js"),
    ("eachWeekendOfInterval/index.ts", "../isWeekend/index.js"),
    ("eachWeekendOfYear/test.ts", "../isWeekend/index.js"),
    ("fp/isWeekend/index.ts", "../../isWeekend/index.js"),
    ("fp/isWeekendWithOptions/index.ts", "../../isWeekend/index.js"),
    ("index.ts", "./isWeekend/index.js"),
    ("isWeekend/test.ts", "./index.js"),
]


def expected(root):
    rows = []
    for name, specifier in FILES:
        text = (root / "src" / name).read_text(encoding="utf8")
        literal = f'"{specifier}"'
        assert text.count(literal) == 1
        prefix = text.split(literal)[0]
        line = prefix.count("\n") + 1
        column = len(prefix.rsplit("\n", 1)[-1].encode("utf-16-le")) // 2 + 1
        rows.append(dict(file="src/" + name, target=TARGET, specifier=specifier,
                         kind="re-export" if name == "index.ts" else "import",
                         start=[line, column], end=[line, column + len(literal)]))
    return rows


def inventory(rows):
    return Counter(json.dumps(row, sort_keys=True) for row in rows)


class Sunday(unittest.TestCase):
    def test_current_spans(self):
        src = Path(os.environ["VAMP_DATE_FNS"]).resolve()
        pin = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=src, text=True)
        self.assertEqual(pin.strip(), "313b902b9a72c64501074db9bc2b9897d2db5140")
        with tempfile.TemporaryDirectory(prefix="vamp sunday ") as tmp:
            root = Path(tmp)
            archive = root / "sources.tar"
            subprocess.run(["git", "archive", "-o", archive, "HEAD"], cwd=src, check=True)
            subprocess.run(["tar", "xf", archive], cwd=root, check=True)
            lib = Path("node_modules/typescript/lib/typescript.js")
            (root / lib).parent.mkdir(parents=True)
            shutil.copyfile(src / lib, root / lib)
            changes = [root / "src" / name for name, _ in FILES[1:3]]
            originals = [file.read_bytes() for file in changes]
            initial = inventory(expected(root))
            for prefix in (b"", b"// shifted\n", b""):
                for file, original in zip(changes, originals):
                    file.write_bytes(prefix + original)
                want = expected(root)
                output = subprocess.run([VAMP, "importers", TARGET], cwd=root,
                                        capture_output=True, timeout=90)
                self.assertEqual(output.returncode, 0, output.stderr)
                report = json.loads(output.stdout)
                self.assertEqual(report["rootCount"], 1519)
                self.assertEqual(inventory(report["imports"]), inventory(want))
                version = subprocess.check_output([VAMP, "revision"], cwd=root,
                                                  text=True, timeout=90).strip()
                guarded = subprocess.run([VAMP, "importers", "--revision", version, TARGET],
                                         cwd=root, capture_output=True, timeout=90)
                self.assertEqual(guarded.returncode, 0, guarded.stderr)
                self.assertEqual(json.loads(guarded.stdout), {"revision": version, "results": [report]})
                if prefix:
                    self.assertEqual(want[1]["end"], [7, 50])
                    self.assertEqual(want[2]["end"], [5, 50])
                    for index, fields in [(1, {"end": [6, 50]}), (1, {"end": [7, 49]}), (7, {"file": "src/fp/index.ts"})]:
                        wrong = want.copy()
                        wrong[index] = dict(want[index], **fields)
                        self.assertNotEqual(inventory(report["imports"]), inventory(wrong))
                else:
                    self.assertEqual(inventory(report["imports"]), initial)


if __name__ == "__main__":
    unittest.main()
