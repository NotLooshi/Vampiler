"""Run with VAMP_TYPESCRIPT pointing at an installed TypeScript package directory."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

VAMP = Path(os.environ.get("VAMP_EXE", "build/vamp.exe")).resolve()


class Importers(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="vamp imports ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        library = self.root / "node_modules/typescript/lib"
        library.mkdir(parents=True)
        shutil.copyfile(Path(os.environ["VAMP_TYPESCRIPT"]) / "lib/typescript.js",
                        library / "typescript.js")
        (self.root / "package.json").write_text('{"type":"module"}')
        (self.root / "tsconfig.json").write_text(json.dumps({
            "compilerOptions": {"module": "NodeNext", "noLib": True, "types": []},
            "files": ["a/index.ts", "b/index.ts", "a/use.ts", "b/use.ts", "barrel.ts"]
        }))
        for name in ("a", "b"):
            sub = self.root / name
            sub.mkdir()
            (sub / "index.ts").write_text("export const x = 1")
            (sub / "use.ts").write_text('/* 😀 */ import { x } from "./index.js";', encoding="utf8")
        (self.root / "barrel.ts").write_text("export * from './a/index.js';")

    def read(self, target="a/index.ts"):
        return subprocess.run([VAMP, "importers", target], cwd=self.root,
                              capture_output=True, timeout=60)

    def test_resolve_from_containing_file_and_refresh_both_endpoints(self):
        expected = [
            dict(file="a/use.ts", kind="import", specifier="./index.js",
                 target="a/index.ts", start=[1, 28], end=[1, 40]),
            dict(file="barrel.ts", kind="re-export", specifier="./a/index.js",
                 target="a/index.ts", start=[1, 15], end=[1, 29])
        ]
        source = self.root / "a/use.ts"
        original = source.read_bytes()
        for prefix in [b"", b"// shifted\n", b""]:
            source.write_bytes(prefix + original)
            result = self.read()
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["rootCount"], 5)
            expected[0]["start"][0] = expected[0]["end"][0] = 2 if prefix else 1
            self.assertCountEqual(report["imports"], expected)
        (self.root / "b/use.ts").unlink()
        missing = self.read()
        self.assertNotEqual(missing.returncode, 0)
        self.assertFalse(missing.stdout)
        self.assertIn(b"incomplete", missing.stderr)


if __name__ == "__main__":
    unittest.main()
