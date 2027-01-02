"""Opt-in Windows evidence harness for trusted projects. Run outside the source tree."""
from contextlib import ExitStack, contextmanager
import argparse
import ctypes as c
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import psutil
import family as job


def revision(exe, root):
    return subprocess.check_output([exe, "revision"], cwd=root, timeout=65, text=True).strip()


def compare_trees(source, target, top=True):
    names = set(os.listdir(source))
    if top:
        names.discard(".git")
    if names != set(os.listdir(target)):
        raise ValueError("different paths")
    for name in names:
        a, b = source / name, target / name
        if a.is_dir():
            compare_trees(a, b, False)
        else:
            with a.open("rb") as left, b.open("rb") as right:
                while True:
                    block = left.read(131072)
                    if block != right.read(131072):
                        raise ValueError("different contents")
                    if not block:
                        break


@contextmanager
def frozen_copy(source, parent):
    # Never change permissions on the source. Use a new disposable NTFS directory.
    root = parent / "project"
    shutil.copytree(source, root, copy_function=shutil.copyfile,
                    ignore=lambda path, names: [".git"] if Path(path) == source else [])
    acl = Path(os.environ["SystemRoot"]) / "System32/icacls.exe"

    def apply(*args):
        subprocess.run([acl, root, *args], stdout=subprocess.DEVNULL, check=True, timeout=90)

    try:
        apply("/deny", "*S-1-1-0:(OI)(CI)(WD,AD,DC,DE,WA,WEA)")
        for path, mode in [(root / "package.json", "ab"), (root / ".vamp-write-probe", "xb")]:
            try:
                with path.open(mode):
                    pass
            except PermissionError:
                continue
            raise RuntimeError("writer exclusion unavailable")
        compare_trees(source, root)
        yield root
    finally:
        apply("/remove:d", "*S-1-1-0")


def watch(command, root, log, errors):
    with ExitStack() as stack:
        handle = job._check(job._create(None, None))
        stack.callback(job.win.CloseHandle, handle)
        limits = job.Limits(flags=job.KILL_ON_JOB_CLOSE)
        job._check(job._set(handle, job.EXTENDED_LIMIT, c.byref(limits), c.sizeof(limits)))
        sampler = job._Sampler(handle, stack)
        proc, _, _ = job._launch(stack, handle, list(map(str, command)), str(root), str(log), errors)
        root_pid = job._check(c.windll.kernel32.GetProcessId(c.c_void_p(int(proc))))
        totals = job.Accounting()
        events = {}
        deadline = time.monotonic() + 1500
        while True:
            pids = list(sampler.pids())
            for pid in pids:
                if pid in events or not sampler.read(pid):
                    continue
                try:
                    p = psutil.Process(pid)
                    args = p.cmdline()
                    if args:
                        events[pid] = (p.ppid(), p.create_time(), p.exe(), args, p.cwd())
                except psutil.Error:
                    continue
            if not pids:
                job._check(job._query(handle, job.BASIC_AND_IO, c.byref(totals), c.sizeof(totals), None))
                if not totals.active:
                    break
            if time.monotonic() > deadline:
                raise TimeoutError("job did not drain")
            time.sleep(.002)
        return root_pid, events, totals.processes, job.win.GetExitCodeProcess(proc)


def judge(root_pid, events, total, root, node_dir):
    # Count actual npm CLI invocations, never script workers or report rows.
    observed = []
    known = root_pid in events and len(events) == total
    for pid, (parent, created, exe, args, cwd) in sorted(events.items(), key=lambda e: e[1][1]):
        cursor = pid
        seen = set()
        while cursor != root_pid:
            if cursor in seen or cursor not in events:
                known = False
                break
            seen.add(cursor)
            ancestor, birth, *_ = events[cursor]
            if ancestor not in events or events[ancestor][1] > birth:
                known = False
                break
            cursor = ancestor
        if not any(Path(arg).name.lower() == "npm-cli.js" for arg in args[1:]):
            continue
        if (parent != root_pid or Path(cwd) != root or Path(exe) != node_dir / "node.exe"
                or Path(args[1]) != node_dir / "node_modules/npm/bin/npm-cli.js"):
            known = False
        observed.append({("run", "types"): "types", ("test",): "test"}.get(tuple(args[2:]), "other"))
    return observed, known and observed == ["types", "test"]


def run(exe, source, expected, receipt=None):
    if revision(exe, source) != expected:
        return 4
    node_dir = Path(os.environ.get("VAMP_NODE_DIR", Path(shutil.which("node.exe")).parent)).resolve()
    os.environ["VAMP_NODE_DIR"] = str(node_dir)
    with tempfile.TemporaryDirectory(prefix="vamp isolated ") as tmp:
        parent = Path(tmp)
        if parent.is_relative_to(source):
            raise ValueError("use a temporary directory outside the checkout")
        log, report = parent / "output", parent / "report.json"
        with frozen_copy(source, parent) as root:
            target = revision(exe, root)
            if revision(exe, source) != expected:
                return 4
            command = [exe, "check", "--run", "--revision", target, "--report", report]
            errors = parent / "errors" if receipt else None
            pid, events, total, code = watch(command, root, log, errors)
            with log.open("rb") as output:
                shutil.copyfileobj(output, sys.stdout.buffer if receipt else sys.stderr.buffer)
            if errors:
                with errors.open("rb") as error:
                    shutil.copyfileobj(error, sys.stderr.buffer)
            data = json.loads(report.read_bytes())
            starts, confirmed = judge(pid, events, total, root, node_dir)
            confirmed = (confirmed and data["revision"] == target and
                         data["revision_status"] == "matched" and revision(exe, root) == target)
            print(json.dumps(dict(source=expected, report=data, observed=starts,
                                  processes=total, identified=len(events), starts_confirmed=confirmed)),
                  file=receipt or sys.stdout)
            return code if confirmed or code in (1, 4, 124) else 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exe", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("revision")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        source = args.source.resolve()
        with ExitStack() as stack:
            if args.report and args.report.resolve().is_relative_to(source):
                raise ValueError("choose an external report")
            receipt = stack.enter_context(args.report.open("x", encoding="utf8")) if args.report else None
            sys.exit(run(args.exe.resolve(), source, args.revision, receipt))
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print("observation incomplete", error, file=sys.stderr)
        sys.exit(2)
