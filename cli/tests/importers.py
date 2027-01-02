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

    def read(self, *args):
        return subprocess.run([VAMP, "importers", *(args or ["a/index.ts"])], cwd=self.root,
                              capture_output=True, timeout=60)

    def revision(self):
        return subprocess.check_output([VAMP, "revision"], cwd=self.root, timeout=60, text=True).strip()

    def test_revision_includes_dirty_files_config_dependencies_and_names(self):
        initial = self.revision()
        self.assertRegex(initial, "^[a-f0-9]{64}$")
        for name in ("a/index.ts", "tsconfig.json", "node_modules/typescript/lib/typescript.js"):
            f = self.root / name
            content = f.read_bytes()
            f.write_bytes(content[:-1] + b"!")
            self.assertNotEqual(self.revision(), initial)
            f.write_bytes(content)
        extra = self.root / "new.ts"
        extra.touch()
        self.assertNotEqual(self.revision(), initial)
        extra.unlink()
        self.assertEqual(self.revision(), initial)

    def test_batch_matches_fresh_and_refuses_stale_inputs(self):
        targets = ["a/index.ts", "b/index.ts", "a/index.ts"]
        expected = [json.loads(self.read(t).stdout) for t in targets]
        version = self.revision()
        request = ["--revision", version, *targets]
        batch = self.read(*request)
        self.assertEqual(batch.returncode, 0, batch.stderr)
        self.assertEqual(json.loads(batch.stdout), {"revision": version, "results": expected})
        for args in [(*request, "missing.ts"), ("--revision", "bad", targets[0])]:
            failed = self.read(*args)
            self.assertNotEqual(failed.returncode, 0)
            self.assertFalse(failed.stdout)
        source = self.root / "a/use.ts"
        original = source.read_bytes()
        source.write_bytes(b"// edit\n" + original)
        stale = self.read(*request)
        self.assertEqual(stale.returncode, 4)
        self.assertFalse(stale.stdout)
        source.write_bytes(original)
        self.assertEqual(self.read(*request).stdout, batch.stdout)

    def test_drift_during_analysis_suppresses_all_results(self):
        lib = self.root / "node_modules/typescript/lib/typescript.js"
        with lib.open("ab") as stream:
            stream.write(b"\nrequire('node:fs').writeFileSync('late.ts','export const n=2')\n")
        result = self.read("--revision", self.revision(), "a/index.ts", "b/index.ts")
        self.assertTrue((self.root / "late.ts").exists())
        self.assertEqual(result.returncode, 4, result.stderr)
        self.assertFalse(result.stdout)

    def test_current_session_matches_guarded_without_an_extra_process(self):
        target = "a/index.ts"
        request = json.dumps({"current": True, "targets": [target]}).encode() + b"\n"
        expected = self.read("--revision", self.revision(), target)
        self.assertEqual(expected.returncode, 0, expected.stderr)
        result = subprocess.run([VAMP, "importers", "--session"], cwd=self.root,
                                input=request * 2, capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected.stdout * 2)
        self.assertEqual(self.read("--current", target).stdout, expected.stdout)
        bad = json.dumps({"current": True, "revision": "a" * 64, "targets": [target]})
        failure = subprocess.run([VAMP, "importers", "--session"], cwd=self.root,
                                 input=bad.encode(), capture_output=True, timeout=60)
        self.assertEqual(failure.returncode, 2)
        self.assertFalse(failure.stdout)

    def test_session_tracks_edits_and_stops_on_drift(self):
        target = "a/index.ts"
        version = self.revision()
        one = subprocess.run([VAMP, "importers", "--session"], cwd=self.root,
                             input=json.dumps({"revision": version, "targets": [target]}).encode() + b"\n",
                             capture_output=True, timeout=60)
        self.assertEqual(one.returncode, 0, one.stderr)
        self.assertEqual(one.stdout, self.read("--revision", version, target).stdout)
        with subprocess.Popen([VAMP, "importers", "--session"], cwd=self.root,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE) as child:
            def ask(version):
                child.stdin.write(json.dumps({"revision": version, "targets": [target]}).encode() + b"\n")
                child.stdin.flush()
                return child.stdout.readline()

            try:
                source = self.root / "a/use.ts"
                original = source.read_bytes()
                for prefix in (b"", b"// edit\n", b""):
                    source.write_bytes(prefix + original)
                    version = self.revision()
                    fresh = self.read("--revision", version, target)
                    self.assertEqual(fresh.returncode, 0, fresh.stderr)
                    self.assertEqual(ask(version).strip(), fresh.stdout.strip())
                # Same-length change, then a new compiler configuration.
                for spec in (b"../b/index.js", b"../a/index.js"):
                    source.write_bytes(original.replace(b"./index.js", spec))
                    version = self.revision()
                    fresh = self.read("--revision", version, target)
                    self.assertEqual(fresh.returncode, 0, fresh.stderr)
                    self.assertEqual(ask(version).strip(), fresh.stdout.strip())
                config = self.root / "tsconfig.json"
                parsed = json.loads(config.read_text())
                parsed["files"].remove("barrel.ts")
                config.write_text(json.dumps(parsed))
                version = self.revision()
                answer = json.loads(ask(version))["results"][0]
                self.assertEqual(answer["rootCount"], 4)
                self.assertEqual([r["file"] for r in answer["imports"]], ["a/use.ts"])
                source.write_bytes(b"")
                self.assertFalse(ask(version))
                self.assertEqual(child.wait(timeout=10), 4)
            finally:
                child.stdin.close()
                child.wait(timeout=10)

    def test_decline_changed_compiler_before_loading_it(self):
        version = self.revision()
        lib = self.root / "node_modules/typescript/lib/typescript.js"
        lib.write_text("require('fs').writeFileSync('loaded', 'yes')")
        result = self.read("--revision", version, "a/index.ts")
        self.assertFalse((self.root / "loaded").exists())
        self.assertEqual(result.returncode, 4)
        self.assertFalse(result.stdout)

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
