"""Windows integration benchmark. Use clean, pinned local checkouts and an external log."""
import hashlib
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter_ns

CASES = {
    "date-fns": ("313b902b9a72c64501074db9bc2b9897d2db5140", "src/addBusinessDays/index.ts",
                 ["src/isWeekend/index.ts", "src/toDate/index.ts", "src/addDays/index.ts"]),
    "zod": ("ca42965df46b2f7e2747db29c40a26bcb32a51d5", "src/external.ts",
            ["src/types.ts", "src/errors.ts", "src/ZodError.ts"]),
}


def worker(name, mode, barrier):
    exe = os.environ["VAMP_EXE"]
    _, path, targets = CASES[name]
    source = Path(name) / path
    original = source.read_bytes()
    session = None
    rows = []
    try:
        for prefix in (b"", b"// edit\n", b""):
            source.write_bytes(prefix + original)
            barrier.wait(timeout=120)
            start = perf_counter_ns()
            current = mode.startswith("current-")
            version = None if current else subprocess.check_output(
                [exe, "revision"], cwd=name, text=True, timeout=65).strip()
            ready = perf_counter_ns()
            if mode.endswith("session"):
                if session is None:
                    session = subprocess.Popen([exe, "importers", "--session"], stdin=subprocess.PIPE,
                                               stdout=subprocess.PIPE, cwd=name)
                selector = {"current": True} if current else {"revision": version}
                request = json.dumps(dict(**selector, targets=targets)).encode()
                session.stdin.write(request + b"\n")
                session.stdin.flush()
                output = session.stdout.readline()
            else:
                selector = ["--current"] if current else ["--revision", version]
                output = subprocess.check_output([exe, "importers", *selector, *targets],
                                                 timeout=65, cwd=name)
            end = perf_counter_ns()
            result = json.loads(output)
            if ((not current and result["revision"] != version) or
                    [r["target"] for r in result["results"]] != targets):
                raise ValueError("incorrect revision or targets")
            answers = result["results"]
            if not all(r["imports"] for r in answers):
                raise ValueError("empty inventory")
            rows.append(dict(ms=(end-start)/1e6, revision_ms=(ready-start)/1e6,
                             roots=answers[0]["rootCount"], counts=[len(r["imports"]) for r in answers],
                             digest=hashlib.sha256(output.strip()).hexdigest(),
                             spans=[r["start"] for r in answers[0]["imports"] if r["file"] == path]))
    finally:
        if session:
            session.stdin.close()
            if session.wait(timeout=65):
                raise RuntimeError("reader failed")
    if rows[0]["digest"] != rows[2]["digest"] or not rows[0]["spans"] or (
            rows[1]["spans"] != [[line+1, col] for line, col in rows[0]["spans"]]):
        raise ValueError("wrong edit or restoration")
    return rows


def prepare(name, repo, tmp):
    pin = CASES[name][0]
    if subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip() != pin:
        raise ValueError("unexpected commit")
    root = Path(tmp) / name
    root.mkdir()
    archive = Path(tmp) / f"{name}.tar"
    subprocess.run(["git", "archive", "-o", archive, pin], cwd=repo, check=True)
    subprocess.run(["tar", "xf", archive], cwd=root, check=True)
    lib = root / "node_modules/typescript/lib"
    lib.mkdir(parents=True)
    shutil.copyfile(Path(os.environ["VAMP_TYPESCRIPT"]) / "lib/typescript.js", lib / "typescript.js")


def compare(projects, rounds, current):
    import family
    os.environ["VAMP_EXE"] = str(Path(os.environ.get("VAMP_EXE", "build/vamp.exe")).resolve())
    os.environ["VAMP_NODE_DIR"] = str(Path(shutil.which("node.exe")).parent)
    with tempfile.TemporaryDirectory(prefix="vamp real ") as tmp:
        for name, repo in projects.items():
            prepare(name, repo, tmp)
        expected = None
        for i in range(-1 if current else 0, rounds):
            for mode in (["session", "fresh"] if i % 2 else ["fresh", "session"]):
                if i < 0:
                    if mode == "session":
                        continue
                elif current:
                    mode = "current-" + mode
                log = Path(tmp) / f"{i}-{mode}.log"
                usage = family.run([sys.executable, str(Path(__file__).resolve()), "worker", mode, *projects],
                                   tmp, str(log))
                if usage["exit"]:
                    raise RuntimeError(log.read_text()[-1200:])
                rows = json.loads(log.read_bytes())
                digests = {k: [r["digest"] for r in values] for k, values in rows.items()}
                if expected is None:
                    expected = digests
                if digests != expected:
                    raise ValueError("fresh and reused answers disagree")
                print(json.dumps(dict(round=i, mode=mode, rows=rows, usage=usage)), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        names = sys.argv[3:]
        barrier = Barrier(len(names))
        with ThreadPoolExecutor(max_workers=len(names)) as pool:
            jobs = {name: pool.submit(worker, name, sys.argv[2], barrier) for name in names}
            print(json.dumps({name: task.result() for name, task in jobs.items()}))
    else:
        cases = {sys.argv[1]: Path(sys.argv[2]).resolve()}
        if "--zod" in sys.argv:
            cases["zod"] = Path(sys.argv[sys.argv.index("--zod") + 1]).resolve()
        compare(cases, int(sys.argv[3]), "--current" in sys.argv)
