"""Black-box contracts for the native vamp binary. Run from the repository root."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest

VAMP = Path(os.environ.get("VAMP_EXE", "build/vamp.exe")).resolve()


class CLI(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix="vamp check ")
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.env = dict(os.environ, npm_config_offline="true", npm_config_audit="false",
                        npm_config_update_notifier="false",
                        npm_config_cache=str(self.root / "cache"),
                        npm_config_userconfig=os.devnull)
        if os.name == "nt":
            self.env["VAMP_NODE_DIR"] = str(Path(shutil.which("node")).parent)

    def invoke(self, *args):
        return subprocess.run([VAMP, *args], cwd=self.root, env=self.env,
                              capture_output=True, timeout=60)

    def project(self):
        scripts = {"types": "node types.cjs", "test": "node test.cjs"}
        (self.root / "package.json").write_text(json.dumps({"scripts": scripts}))
        for name in scripts:
            (self.root / f"{name}.cjs").write_text(
                f"require('fs').appendFileSync('starts', '{name}\\n');\n"
                f"console.log('{name}-out'); console.error('{name}-err');\n"
            )

    def test_preview(self):
        self.project()
        result = self.invoke("check")
        self.assertEqual(result.returncode, 0)
        self.assertIn(b"npm run types", result.stdout)
        self.assertIn(b"npm test", result.stdout)
        self.assertIn(b"--run", result.stdout)
        self.assertFalse((self.root / "starts").exists())
        for bad in ['{}', '{"scripts":{"types":"node types.cjs"}}', 'bad json']:
            (self.root / "package.json").write_text(bad)
            self.assertEqual(self.invoke("check", "--run").returncode, 2)
            self.assertFalse((self.root / "starts").exists())

    def test_usage(self):
        help_text = self.invoke("--help")
        self.assertEqual(help_text.returncode, 0)
        self.assertIn(b"vamp check", help_text.stdout)
        self.assertIn(b"0.1.0", self.invoke("--version").stdout)
        self.assertEqual(self.invoke("check", "--unknown").returncode, 2)

    @unittest.skipUnless(os.name == "nt", "Windows Node layout")
    def test_reject_relative_node_directory(self):
        self.project()
        self.env["VAMP_NODE_DIR"] = "."
        result = self.invoke("check", "--run")
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"absolute", result.stderr)
        self.assertNotIn(b"starting", result.stderr)

    @unittest.skipUnless(os.name == "nt", "Windows Node layout")
    def test_missing_toolchain(self):
        self.project()
        self.env["VAMP_NODE_DIR"] = str(self.root)
        result = self.invoke("check", "--run")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn(b"starting", result.stderr)

    def test_invalid_budget_or_pin_never_launches(self):
        self.project()
        for arg in ["0", "-1", "86401", "18446744073709551616", "xyz"]:
            self.assertEqual(self.invoke("check", "--run", "--timeout", arg).returncode, 2)
        self.assertEqual(self.invoke("check", "--run", "--pin", "HEAD").returncode, 2)
        self.assertFalse((self.root / "starts").exists())

    def test_streams_match_direct_npm(self):
        self.project()
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
        direct = [subprocess.run([npm, *args], cwd=self.root, env=self.env,
                                 capture_output=True, timeout=60, check=True)
                  for args in [("run", "types"), ("test",)]]
        (self.root / "starts").unlink()
        result = self.invoke("check", "--run")
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertEqual(result.stdout, b"".join(p.stdout for p in direct))
        errors = [line for line in result.stderr.splitlines() if not line.startswith(b"vamp: ")]
        self.assertEqual(errors, b"".join(p.stderr for p in direct).splitlines())
        self.assertEqual((self.root / "starts").read_text(), "types\ntest\n")

    @unittest.skipUnless(os.name == "nt", "Windows wide process exit")
    def test_wide_exit_stays_a_failure(self):
        self.project()
        (self.root / "types.cjs").write_text("process.exit(256)")
        direct = subprocess.run([shutil.which("npm.cmd"), "run", "types"],
                                cwd=self.root, env=self.env, capture_output=True, timeout=60)
        self.assertEqual(direct.returncode, 256)
        self.assertEqual(self.invoke("check", "--run").returncode, 1)

    def test_run_both(self):
        self.project()
        for types, tests in [(7, 0), (0, 1), (0, 0)]:
            self.project()
            for name, code in [("types", types), ("test", tests)]:
                with (self.root / f"{name}.cjs").open("a") as script:
                    script.write(f"process.exitCode = {code};")
            starts = self.root / "starts"
            starts.unlink(missing_ok=True)
            result = self.invoke("check", "--run")
            self.assertEqual(result.returncode, 1 if types or tests else 3, result.stderr)
            self.assertEqual(starts.read_text().splitlines(), ["types", "test"])
            for name, code in [("types", types), ("test", tests)]:
                self.assertIn(f"{name}-out".encode(), result.stdout)
                self.assertIn(f"{name}-err".encode(), result.stderr)
                self.assertIn(f"{name} exit={code}".encode(), result.stderr)
            self.assertIn(b"unverified", result.stderr)

    def test_report_is_separate_and_exclusive(self):
        self.project()
        with (self.root / "types.cjs").open("a") as script:
            script.write("process.exitCode = 9;")
        report = self.root / "check results.json"
        result = self.invoke("check", "--run", "--report", str(report))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stderr.splitlines(), [b"types-err", b"test-err"])
        original = report.read_bytes()
        data = json.loads(original)
        self.assertIs(data["verified"], False)
        self.assertEqual(data["types"], {"state": "exited", "code": 9})
        self.assertEqual(data["test"], {"state": "exited", "code": 0})
        retry = self.invoke("check", "--run", "--report", str(report))
        self.assertEqual(retry.returncode, 2)
        self.assertEqual(report.read_bytes(), original)
        self.assertEqual((self.root / "starts").read_text(), "types\ntest\n")

    def test_invalid_revision_never_reserves_report(self):
        self.project()
        for bad in ("g" * 64, "A" * 64):
            result = self.invoke("check", "--run", "--revision", bad, "--report", "bad.json")
            self.assertEqual(result.returncode, 2)
            self.assertFalse((self.root / "bad.json").exists())
            self.assertEqual(self.invoke("importers", "--revision", bad, "index.ts").returncode, 2)

    def test_revision_checkpoints(self):
        self.project()
        with tempfile.TemporaryDirectory() as external:
            self.env["npm_config_cache"] = str(Path(external) / "cache")
            report = Path(external) / "result.json"
            for drift in ["types", "test", None]:
                for name in ("types", "test"):
                    code = f"console.log('{name}-ran');"
                    if drift == name:
                        code += "require('fs').writeFileSync('edit.ts','changed')"
                    (self.root / f"{name}.cjs").write_text(code)
                version = self.invoke("revision").stdout.decode().strip()
                args = ["check", "--run", "--revision", version]
                result = self.invoke(*args, "--report", str(report))
                self.assertEqual(result.returncode, 4 if drift else 3, result.stderr)
                data = json.loads(report.read_bytes())
                self.assertEqual(data["revision"], version)
                self.assertIs(data["verified"], False)
                self.assertEqual(data["revision_status"], "changed" if drift else "matched")
                self.assertIn(b"types-ran", result.stdout)
                self.assertEqual(b"test-ran" in result.stdout, drift != "types")
                if drift:
                    stale = self.invoke(*args)
                    self.assertEqual(stale.returncode, 4)
                    self.assertNotIn(b"types-ran", stale.stdout)
                    (self.root / "edit.ts").unlink()
                report.unlink()

    def test_timeout_stops_the_tree_and_skips_tests(self):
        self.project()
        (self.root / "types.cjs").write_text("""
const fs = require('fs');
const child = require('child_process').spawn(process.execPath, ['-e',
  "setInterval(()=>require('fs').appendFileSync('ticks','.'), 100)"
], {stdio:'inherit'});
console.log('before deadline');
setTimeout(() => child.kill(), 15000);
""")
        result = self.invoke("check", "--run", "--timeout", "4")
        self.assertEqual(result.returncode, 124, result.stderr)
        self.assertIn(b"before deadline", result.stdout)
        self.assertIn(b"timed out", result.stderr)
        self.assertFalse((self.root / "starts").exists())
        ticks = self.root / "ticks"
        count = ticks.stat().st_size
        self.assertGreater(count, 0)
        time.sleep(0.5)
        self.assertEqual(ticks.stat().st_size, count)

    @unittest.skipUnless(os.name == "nt", "Windows job lifetime")
    def test_live_output_and_owner_termination(self):
        self.project()
        (self.root / "types.cjs").write_text("""
const fs = require('fs');
console.log('live-out');
console.error('live-err');
setInterval(() => fs.appendFileSync('ticks', '.'), 100);
setTimeout(() => process.exit(42), 20000);
""")
        out, err, ticks = [self.root / name for name in ("out", "err", "ticks")]
        with out.open("wb") as stdout, err.open("wb") as stderr:
            process = subprocess.Popen([VAMP, "check", "--run"], cwd=self.root,
                                       stdout=stdout, stderr=stderr, env=self.env)
            try:
                deadline = time.monotonic() + 15
                while not ticks.exists() and time.monotonic() < deadline:
                    time.sleep(0.1)
                self.assertTrue(ticks.exists())
                self.assertIsNone(process.poll())
                self.assertIn(b"live-out", out.read_bytes())
                self.assertIn(b"live-err", err.read_bytes())
            finally:
                process.kill()
                process.wait(timeout=5)
        time.sleep(0.3)
        size = ticks.stat().st_size
        time.sleep(0.6)
        self.assertEqual(ticks.stat().st_size, size)
        self.assertFalse((self.root / "starts").exists())


if __name__ == "__main__":
    unittest.main()
