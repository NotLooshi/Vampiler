"""Executable contracts for the opt-in Windows check observer."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

VAMP = Path(os.environ.get("VAMP_EXE", "build/vamp.exe")).resolve()
PROOF = Path(__file__).with_name("observe.py")


class Controlled(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix="vamp proof ")
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        (self.root / "package.json").write_text(json.dumps({"scripts": {
            "types": "node guard.cjs", "test": "node pass.cjs"}}))
        (self.root / "guard.cjs").write_text("""
const fs = require('fs')
for (const write of [() => fs.appendFileSync('pass.cjs',' '),
                     () => fs.writeFileSync('new.ts',''),
                     () => fs.renameSync('pass.cjs','renamed.cjs')]) {
  try { write(); process.exit(8) }
  catch(e) { if (!['EPERM','EACCES'].includes(e.code)) throw e }
}
console.log('blocked writes')
""")
        (self.root / "pass.cjs").write_text("console.log('ran test')")

    def run_check(self, stale=False, extra=()):
        version = subprocess.check_output([VAMP, "revision"], cwd=self.root, text=True).strip()
        self.assertRegex(version, "^[a-f0-9]{64}$")
        if stale:
            (self.root / "late.ts").touch()
        return subprocess.run([sys.executable, PROOF, VAMP, self.root, version, *extra],
                              capture_output=True, timeout=100)

    def test_external_report_preserves_streams(self):
        (self.root / "pass.cjs").write_text("console.log('sent-out'); console.error('sent-err')")
        with tempfile.TemporaryDirectory() as external:
            receipt = Path(external) / "result.json"
            result = self.run_check(extra=("--report", receipt))
            self.assertEqual(result.returncode, 3, result.stderr)
            self.assertIn(b"sent-out", result.stdout)
            self.assertNotIn(b"sent-err", result.stdout)
            self.assertIn(b"sent-err", result.stderr)
            self.assertNotIn(b"sent-out", result.stderr)
            self.assertTrue(json.loads(receipt.read_bytes())["starts_confirmed"])
            again = self.run_check(extra=("--report", receipt))
            self.assertEqual(again.returncode, 2)
            self.assertNotIn(b"sent-out", again.stdout)

    def test_block_writes_and_observe(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 3, result.stderr)
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["observed"], ["types", "test"])
        self.assertTrue(receipt["starts_confirmed"])
        self.assertFalse(receipt["report"]["verified"])
        self.assertIn(b"blocked writes", result.stderr)
        self.assertIn(b"ran test", result.stderr)
        self.assertEqual((self.root / "pass.cjs").read_text(), "console.log('ran test')")

    def test_no_launch_on_stale_revision(self):
        result = self.run_check(stale=True)
        self.assertEqual(result.returncode, 4)
        self.assertFalse(result.stdout)
        self.assertNotIn(b"ran test", result.stderr)

    def test_no_launch_if_permissions_are_ineffective(self):
        import observe
        from unittest.mock import patch
        version = observe.revision(VAMP, self.root)
        execute = subprocess.run

        def ignored_acl(command, **kwargs):
            if Path(command[0]).name == "icacls.exe":
                return subprocess.CompletedProcess(command, 0)
            return execute(command, **kwargs)

        with patch.dict(os.environ), patch.object(subprocess, "run", ignored_acl), \
                patch.object(observe, "watch", side_effect=AssertionError("unexpected launch")):
            with self.assertRaisesRegex(RuntimeError, "writer exclusion unavailable"):
                observe.run(VAMP, self.root, version)

    def test_missing_or_duplicate_observation(self):
        from observe import judge
        node = self.root / "node.exe"
        cli = str(self.root / "node_modules/npm/bin/npm-cli.js")
        events = {
            10: (9, 1, VAMP, ["vamp"], self.root),
            11: (10, 2, node, ["node", cli, "run", "types"], self.root),
            12: (10, 3, node, ["node", cli, "test"], self.root),
            13: (12, 4, "cmd.exe", ["cmd", "/c", "node pass.cjs"], self.root),
        }
        self.assertTrue(judge(10, events, 4, self.root, self.root)[1])
        self.assertFalse(judge(10, events, 5, self.root, self.root)[1])
        events[14] = (13, 5, node, ["node", cli, "test"], self.root)
        observed, confirmed = judge(10, events, 5, self.root, self.root)
        self.assertEqual(observed, ["types", "test", "test"])
        self.assertFalse(confirmed)
        del events[13]
        self.assertFalse(judge(10, events, 4, self.root, self.root)[1])

    def test_actual_nested_npm_test(self):
        (self.root / "pass.cjs").write_text("""
if (!process.env.VAMP_NESTED) {
  require('child_process').execFileSync(process.execPath, [process.env.npm_execpath, 'test'],
    {env: {...process.env, VAMP_NESTED:'1'}})
}
""")
        result = self.run_check()
        self.assertEqual(result.returncode, 2, result.stderr)
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["observed"], ["types", "test", "test"])
        self.assertFalse(receipt["starts_confirmed"])

if __name__ == "__main__":
    unittest.main()
