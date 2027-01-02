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

## Find direct importers

Invoke the executable by absolute path in a trusted project with a root tsconfig.json and local node_modules/typescript. Tested with TypeScript 5.4.5. The example target is from [date-fns 4.1.0](../docs/implementation/reference.md#reader-a).

```powershell
& $vamp importers src/isWeekend/index.ts
```

The reader returns JSON with the target, configured root count and one row per resolved top-level static import or re-export. Paths are relative to the working directory. One-based UTF-16 positions include the quotes and exclude the end position. No npm scripts run. The reader uses the compiler's own resolution mode and rebuilds the program on each request.

Pass several files to share one program and one scan. Multiple targets or a revision guard return `{"revision":null,"results":[...]}` with the requested ID in place of null when guarded. Results preserve order and duplicates. A bad target fails the entire batch.

Guarded analysis captures up to 128 MiB of file contents in memory, checks the ID before loading TypeScript and checks the tree again before returning results. Source and configuration reads use the captured tree and require UTF-8. The host cannot see ancestor dependencies. The compiler itself still loads from disk. Keep the trusted toolchain stable and avoid concurrent writers. A scan is not atomic. [See the measured cost of batching](../bench/vamp-importers.md).

This is a point-in-time query for a single project. It excludes dynamic imports, CommonJS calls, unresolved bare specifiers and files outside the configured roots. Missing configured sources, syntax errors, unresolved relative imports and project references can prevent an answer. Keep the tree stable. An empty list does not prove absence across inaccessible directories, other projects or concurrent edits. Discard stdout if the query fails or exceeds its 60-second budget.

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
```

The Windows tests use real child processes. They check live streams, ordinary failures, owner termination, timeout, exclusive reports and a direct npm comparison. The importer tests cover identical specifiers in different folders, non-BMP text, shifted spans, restoration and a missing root. No model calls are involved.
