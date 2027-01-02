"""Native Windows integration test. Set VAMP_TYPESCRIPT to TypeScript 5.4.5."""
from itertools import permutations
import json
import os
from pathlib import Path
import shutil
from statistics import median
import tempfile
import unittest

import family


class ImporterBenchmark(unittest.TestCase):
    def test_three_targets(self):
        exe = Path(os.environ.get("VAMP_EXE", "build/vamp.exe")).resolve()
        node = Path(shutil.which("node.exe")).resolve()
        os.environ["VAMP_NODE_DIR"] = str(node.parent)
        reader = exe.with_name("importers.cjs")
        typescript = Path(os.environ["VAMP_TYPESCRIPT"])
        self.assertEqual(json.loads((typescript / "package.json").read_bytes())["version"], "5.4.5")
        work = tempfile.TemporaryDirectory(prefix="vamp measured ")
        self.addCleanup(work.cleanup)
        parent = Path(work.name)
        root = parent / "app"
        lib = root / "node_modules/typescript/lib"
        lib.mkdir(parents=True)
        shutil.copyfile(typescript / "lib/typescript.js", lib / "typescript.js")
        (root / "package.json").write_text('{"type":"module"}')
        (root / "tsconfig.json").write_text(json.dumps({
            "compilerOptions": {"module": "NodeNext", "noLib": True, "types": []},
            "include": ["*.ts"]
        }))
        targets = ["red.ts", "blue.ts", "green.ts"]
        for target in targets:
            (root / target).write_text("export const x = 1")
        records = []
        launches = 0

        def command(*argv):
            nonlocal launches
            launches += 1
            log = parent / f"{launches}.log"
            row = family.run(list(map(str, argv)), str(root), str(log))
            self.assertEqual(row["exit"], 0, log.read_bytes()[:300])
            records.append(row)
            return log.read_bytes().strip()

        def exercise(mode):
            records.clear()
            base = [node, reader] if mode == "node" else [exe]
            version = command(*base, "revision").decode()
            self.assertRegex(version, "^[a-f0-9]{64}$")
            actual = []
            for group in ([[t] for t in targets] if mode == "separate" else [targets]):
                report = json.loads(command(*base, "importers", "--revision", version, *group))
                self.assertEqual(report["revision"], version)
                actual.extend(report["results"])
            self.assertEqual(len(actual), 3)
            for answer, target in zip(actual, targets):
                self.assertEqual(answer["target"], target)
                self.assertEqual(answer["rootCount"], 93)
                self.assertCountEqual(answer["imports"], expected[target])
            self.assertTrue(all(r["peak_private_ws_bytes"] for r in records))
            return dict(ms=sum(r["ms"] for r in records),
                        cpu=sum(r["cpu_ms"] for r in records),
                        peak=max(r["peak_private_ws_bytes"] for r in records) / 2**20,
                        commit=max(r["job_peak_bytes"] for r in records) / 2**20,
                        processes=sum(r["processes"] for r in records),
                        missed=sum(r["missed_reads"] for r in records))

        modes = ["separate", "shared", "node"]
        orders = list(permutations(modes))
        results = []
        for i in range(-1, 12):
            shifted = i % 3 == 1
            expected = {t: [] for t in targets}
            for j in range(90):
                target = targets[j % 3]
                file = f"use{j}.ts"
                spec = "./" + target[:-3] + ".js"
                line = 2 if shifted and j < 3 else 1
                prefix = "// save\n" if line == 2 else ""
                (root / file).write_text(prefix + f'import {{ x }} from "{spec}";\n')
                expected[target].append(dict(file=file, target=target, kind="import",
                                             specifier=spec, start=[line, 19],
                                             end=[line, 21 + len(spec)]))
            order = orders[i % 6] if i < 6 else orders[(i + 1) % 6]
            row = {mode: exercise(mode) for mode in order}
            print(json.dumps({"pair": i, **row}), flush=True)
            if i >= 0:
                results.append(row)
        for mode in modes:
            print(mode, {k: median(r[mode][k] for r in results) for k in results[0][mode]})


if __name__ == "__main__":
    unittest.main()
