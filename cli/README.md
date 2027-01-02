# vamp · developer preview

Build the native CLI to find direct TypeScript importers or observe two npm checks. This version targets Windows x64. Blood handles requests, command arguments, timeouts, process ownership and reporting. A short-lived Node reader loads the project's TypeScript compiler. Vampiler starts no resident service. It does not certify that every descendant has stopped.

## Build from source

Use [Blood 0.0.26 and the Windows toolchain](../CONTRIBUTING.md#working-with-blood) in an x64 developer shell. Run these commands from the repository root. Keep the executable and reader together.

```powershell
New-Item -ItemType Directory -Force build | Out-Null
Push-Location cli
blood build vamp.main -o ../build/vamp.exe
Pop-Location
Copy-Item cli/importers.cjs build/importers.cjs
$vamp = (Resolve-Path build/vamp.exe).Path
& $vamp --version
& $vamp --help
```

Use an installed Node distribution with bundled npm. The default is the nodejs directory under Program Files. For another installation set `$env:VAMP_NODE_DIR = Split-Path (Get-Command node.exe).Source` to a trusted drive-absolute directory. Check that it contains both node.exe and node_modules/npm/bin/npm-cli.js. Use the same Node version on PATH for the project's own child commands.

## Try it in a trusted checkout

Keep the same shell and change to a JS/TS project. The preview only reads package.json. It requires nonempty `types` and `test` scripts.

```powershell
& $vamp check
```

**Execution is opt-in.** Project scripts, npm configuration and the local compiler can run arbitrary code with your permissions. Use a disposable checkout with stable inputs. No sandbox, dependency installation, file locking or rollback is provided.

```powershell
& $vamp check --run
& $vamp check --run --timeout 120 --report ../checks.json
```

Choose one invocation. Each runs `npm run types` then `npm test` in the current directory. An ordinary nonzero exit from the first command still starts the second. A timeout, launch error or abnormal termination stops the sequence. The timeout applies per command, from 1 to 86400 seconds, default 600. On Windows the launcher passes fixed arguments to Node and the selected npm CLI without a shell wrapper. npm still uses the project's normal script shell.

Child stdout and stderr stream to the caller. By default Vampiler adds status lines to stderr. For separate machine-readable results, supply a **new** report path outside the project. The CLI reserves it before execution and writes one JSON document at the end. An existing file prevents launch. A crash or cancellation can leave an empty or partial file. Only consume a complete report from the current invocation.

```json
{"verified":false,"revision":null,"revision_status":"unchecked","types":{"state":"exited","code":2},"test":{"state":"exited","code":0}}
```

| Exit | Meaning |
|---|---|
| 0 | Help, version, preview, revision or importer query completed |
| 1 | Both commands exited and at least one reported a failure |
| 2 | Invalid request, missing input, execution error or incomplete result |
| 3 | Both commands exited zero. Revision, effects, coverage and cleanup remain unverified |
| 4 | Workspace revision mismatch |
| 124 | Check timed out |

Blood reports eight-bit process codes. On Windows a direct npm exit of 256 was reported as 1. Use npm directly if the full platform exit value matters.

**Do not use this preview as a green CI gate.** A script could change files, skip work or start other processes. Use the original project commands directly to bypass Vampiler. The [check ticket](../docs/implementation/issues/V03.md) tracks independent verification.

## Check a workspace revision

Use a trusted, self-contained project. Replace the example paths with two configured source files. Keep the executable, npm cache, logs and report outside the tree.

```powershell
$id = & $vamp revision
if ($LASTEXITCODE -ne 0) { throw 'Cannot read workspace' }
& $vamp importers --revision $id src/a.ts src/b.ts
# Optional, runs the project's scripts
& $vamp check --run --revision $id --report ../checks.json
```

The ID is a SHA-256 digest of the canonical working directory, sorted paths, directory entries and file contents. It includes dependencies, untracked files and generated outputs. Only the root .git entry is excluded. Links and special files are unsupported. Each revision walk reads the whole tree. Moving the checkout changes its ID.

With `--revision`, checks compare the ID before launch and after each command. A mismatch or unreadable tree stops subsequent launches. The report records the requested ID and `revision_status` as `matched`, `changed`, `unavailable` or `unchecked` (no ID requested). Even cache writes can cause drift. A matching sequence cannot detect a temporary edit restored between observations or establish writer exclusion. Two successful scripts still return 3.

## Observe npm starts in a disposable copy

For a trusted, self-contained Windows project, the optional [check observer](../bench/observe.py) runs the built CLI in a new NTFS copy. Use Python 3.12 or later with psutil 7.2.2. From the repository root, set `$project` to the absolute project directory. Keep TEMP and npm's cache outside the project.

```powershell
Push-Location $project
try {
    $id = & $vamp revision
    if ($LASTEXITCODE -ne 0) { throw 'Cannot read workspace' }
} finally { Pop-Location }
python bench/observe.py $vamp $project $id
```

The observer checks the source ID before and after copying. It excludes the root .git entry, compares paths and bytes and uses a separate revision for the copy because its absolute path differs. Only the disposable copy receives a deny-write access rule. The observer probes modification and creation before launch and keeps the rule in place through job drain. Scripts needing repository metadata, in-tree writes, absolute paths or external inputs can behave differently. This mode cannot certify the original checkout or hostile code. Owners can change permissions.

The observer compares Windows job totals with observed creation times, parent chains and command lines. It expects one direct bundled npm invocation per required command in order. A missed process, missing ancestry or extra npm start leaves `starts_confirmed` false. By default the combined child log goes to stderr after drain and the receipt goes to stdout. Append `--report PATH` for a new external receipt and separate replay of the original stdout and stderr after drain. An existing receipt prevents launch. Keep these outputs private. A confirmed start count says nothing about test selection or callback execution. Two zero exits still return 3.

## Find direct importers

Invoke the executable by absolute path in a trusted project with a root tsconfig.json and local node_modules/typescript. Tested with TypeScript 5.4.5. The example target is from [date-fns 4.1.0](../docs/implementation/reference.md#reader-a).

```powershell
& $vamp importers src/isWeekend/index.ts
```

The reader returns JSON with the target, configured root count and one row per resolved top-level static import or re-export. Paths are relative to the working directory. One-based UTF-16 positions include the quotes and exclude the end position. No npm scripts run. The reader uses the compiler's own resolution mode and rebuilds the program on each request.

Pass several files to share one program and one scan. Multiple targets or a revision guard return `{"revision":null,"results":[...]}` with the requested ID in place of null when guarded. Results preserve order and duplicates. A bad target fails the entire batch.

Guarded analysis captures up to 128 MiB of file contents in memory, checks the ID before loading TypeScript and checks the tree again before returning results. Source and configuration reads use the captured tree and require UTF-8. The host cannot see ancestor dependencies. The compiler itself still loads from disk. Keep the trusted toolchain stable and avoid concurrent writers. A scan is not atomic. [See the measured cost of batching](../bench/vamp-importers.md).

Use `vamp importers --current src/index.ts` to ask about the files on disk without computing a separate ID first. The reader returns the captured revision and checks it again before publishing. Use `--revision ID` whenever you need a particular saved state.

This is a point-in-time query for a single project. It excludes dynamic imports, CommonJS calls, unresolved bare specifiers and files outside the configured roots. Missing configured sources, syntax errors, unresolved relative imports and project references can prevent an answer. Keep the tree stable. An empty list does not prove absence across inaccessible directories, other projects or concurrent edits. Discard stdout if the query fails or exceeds its 60-second budget.

## Reuse analysis across saves

Run `vamp importers --session` in one trusted project. Write one JSON object per line to stdin. For example, in Python with `vamp` set to the absolute executable path, run this from a project that contains `src/index.ts`.

```python
import json, subprocess

with subprocess.Popen([vamp, "importers", "--session"], text=True, encoding="utf8",
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE) as reader:
    def query():
        revision = subprocess.check_output([vamp, "revision"], text=True).strip()
        request = {"revision": revision, "targets": ["src/index.ts"]}
        print(json.dumps(request), file=reader.stdin, flush=True)
        line = reader.stdout.readline()
        if not line:
            raise RuntimeError(f"session ended with exit {reader.wait()}")
        return json.loads(line)

    print(query())
    # After the next save, call query() again before closing stdin.
    reader.stdin.close()
    if reader.wait():
        raise RuntimeError("reader failed")
```

For current disk contents the request can instead be `{"current":true,"targets":["src/index.ts"]}`. Choose exactly one selector. Wait for each answer before sending another request. Every successful line has the same format as a guarded batch. On drift the session ends with exit 4. Invalid input or a changed compiler ends the session with exit 2. Discard incomplete lines. Close stdin to release the reader. The launcher sets a five-minute budget for the whole session.

The reader keeps the compiler and one generation of parsed source files. It checks source bytes, compiler options and module format before reusing syntax. Each request reads the tree again, constructs a new program and resolves imports again. This supports saved files only. Keep sessions private to one caller. There is no background service.

## Reproduce the checks

From the repository root after building, use Python 3.11 or newer, Node with npm and an installed TypeScript 5.4.5 package. Set `VAMP_TYPESCRIPT` to the absolute path of that package. The optional Sunday test also expects `VAMP_DATE_FNS` pointing at an installed checkout of [the pinned revision](../docs/implementation/reference.md). It uses Git and tar to extract a disposable source copy and copies the compiler into it.

```powershell
Push-Location cli
$env:BLOOD_NO_VERDICT_CACHE = '1'
try { blood test } finally { Remove-Item Env:BLOOD_NO_VERDICT_CACHE }
blood check
blood lint
Pop-Location
node --check cli/importers.cjs
python cli/tests/cli.py -v
python cli/tests/importers.py -v
python cli/tests/sunday.py -v
# Optional Windows observer with psutil 7.2.2
python bench/test_observe.py -v
```

The Windows tests use real child processes. They check live streams, ordinary failures, owner termination, timeout, exclusive reports and a direct npm comparison. The importer tests cover identical specifiers in different folders, non-BMP text, shifted spans, restoration and a missing root. No model calls are involved.
