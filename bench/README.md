# Native Windows development-loop experiment

For the separate offline Linux comparison, see [Gush placement and tsb diagnostics](package-probe.md).

Read [Which real edit should Vampiler prove first?](../docs/wayfinder/issues/01-first-edit.md) and [What makes a finding safe to share?](../docs/wayfinder/issues/07-safe-answer.md). This is an experiment, not Vampiler. Use a private disposable directory with no other writers, generated inputs or editor overlays. Do not run third-party scripts without authorisation. These commands assume Windows x64, CPython 3.14, Git, npm and Node on PATH. From the repository root in PowerShell:

```powershell
& {
    $ErrorActionPreference = 'Stop'
    function Invoke-Checked($tool) {
        & $tool @args
        if ($LASTEXITCODE -ne 0) { throw "$tool $args failed (exit $LASTEXITCODE)" }
    }

    $fixture = Join-Path $PWD '.private/date-fns'
    if (Test-Path -LiteralPath $fixture) { throw 'Fixture destination already exists' }
    Invoke-Checked git clone --depth 1 --branch v4.1.0 https://github.com/date-fns/date-fns.git $fixture
    $original = $PWD.Path
    try {
        Set-Location -LiteralPath $fixture
        $root = Invoke-Checked git rev-parse --show-toplevel
        if ((Get-Item -LiteralPath $root).FullName -ne $PWD.Path) { throw 'Wrong checkout root' }
        $head = Invoke-Checked git rev-parse HEAD
        if ($head -ne '313b902b9a72c64501074db9bc2b9897d2db5140') { throw 'Wrong fixture' }
        if (Invoke-Checked git status --porcelain --untracked-files=all) { throw 'Dirty fixture' }
        Invoke-Checked npm.cmd ci --no-fund --no-audit
        Invoke-Checked node ../../bench/replay.cjs
        Invoke-Checked node ../../bench/boundary.cjs
        Invoke-Checked node ../../bench/allocation.cjs
    } finally {
        Set-Location -LiteralPath $original
    }
    Invoke-Checked python bench/loop.py raw
    Invoke-Checked python bench/loop.py parallel
    Invoke-Checked python bench/loop.py local
}
```

Run the block as one invocation. Stop on any setup or driver failure; never reuse or clear an existing destination. The driver records expected failing test exits as evidence, not setup failures.

Record host load, free memory, versions, timezone, power state, lockfile checksum, script revision and every exit. A fresh process does not imply a cold OS cache. Never overlap runs. If interrupted, quarantine the fixture and logs; re-provision rather than trusting an unfinished restore. Run `python bench/report.py RAW PARALLEL LOCAL` with the printed run directory names. Do not use `python -O`. This checks a specific **failing baseline**: retain unexpected outcomes, do not declare success on exit alone. File inventory, case counts and named failure multisets cannot exclude substitutions among passing cases. Full independent per-case comparison remains required. Keep logs, path-bearing JSON, dependency trees and machine details outside publication.

## Pinned runtime and proof replay

[Follow-up observations and exclusions](windows-proof.md). From the repository root, reuse the **clean**, exclusive fixture. Keep Node 24.14.0 on PATH. Extract the verified official Node 20.14.0 x64 zip privately with its bundled npm intact. Run this block as one invocation. At the prompt enter only the original `run-<seconds>` basename printed by `loop.py raw`, not `RAW`, a path or a parallel/local run. The block reserves a fresh `.private/replay-<basename>` directory. Never clear an earlier attempt to make room.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    function Invoke-Checked($tool) {
        & $tool @args
        if ($LASTEXITCODE -ne 0) { throw "$tool $args failed (exit $LASTEXITCODE)" }
    }

    $raw = Read-Host 'Original raw run basename'
    if ($raw -cnotmatch '\Arun-[0-9]+\z') { throw 'Invalid raw basename' }
    foreach ($state in 'clean','edited','restored') {
        $log = Get-Item -LiteralPath ".private/$raw/$state-test.log"
        if ($log.PSIsContainer -or !$log.Length) { throw "Missing raw evidence for $state" }
    }
    $runtime = '.private/node-v20.14.0-win-x64'
    $pin = (Get-Item -LiteralPath "$runtime/node.exe").FullName
    if (!(Test-Path -LiteralPath "$runtime/node_modules/npm/bin/npm-cli.js" -PathType Leaf)) {
        throw 'Missing bundled npm'
    }
    $out = "replay-$raw"
    $original = $PWD.Path
    try {
        Set-Location -LiteralPath .private/date-fns
        $root = Invoke-Checked git rev-parse --show-toplevel
        if ((Get-Item -LiteralPath $root).FullName -ne $PWD.Path) { throw 'Wrong checkout root' }
        $head = Invoke-Checked git rev-parse HEAD
        if ($head -ne '313b902b9a72c64501074db9bc2b9897d2db5140') { throw 'Wrong fixture' }
        if (Invoke-Checked git status --porcelain --untracked-files=all) { throw 'Dirty fixture' }
        $node = '..\node-v20.14.0-win-x64\node.exe'
        if ((Invoke-Checked cmd.exe /d /c "$node --version") -ne 'v20.14.0') { throw 'Wrong pin' }

        New-Item -ItemType Directory -Path "../$out" | Out-Null
        function Capture-Json($script, $file) {
            # cmd redirects the original bytes; parse a copy without rewriting them.
            Invoke-Checked cmd.exe /d /c "$node ..\..\bench\$script > ..\$out\$file"
            Get-Content -LiteralPath "../$out/$file" -Raw -Encoding UTF8 | ConvertFrom-Json
        }
        $cases = Capture-Json cases.cjs cases.json
        if (!$cases) { throw 'Missing cases' }
        $edges = Capture-Json resolution.cjs edges.json
        if (!$edges.rows -or !$edges.probes) { throw 'Missing resolution evidence' }
    } finally {
        Set-Location -LiteralPath $original
    }
    Invoke-Checked python bench/runtime_cases.py "$out/canonical" $pin
    Invoke-Checked python bench/verify_cases.py "$out/canonical" $raw "$out/cases.json"
    Invoke-Checked python bench/paired.py "$out/pairs" $pin 0
    Invoke-Checked python bench/paired.py "$out/bundle" $pin contend 0
    Invoke-Checked python bench/verify_cases.py "$out/canonical" $raw "$out/cases.json" "$out/bundle"
    Invoke-Checked python bench/paired.py "$out/capped" $pin 448
    Invoke-Checked python bench/paired.py "$out/pressure" $pin 320
}
```

Stop on unexpected errors. The pressure trial can exhaust V8; retain partial frames and stderr, check restoration before any other use. The driver intentionally terminates a final pure query. `0` means no explicit old-space cap, **not** unlimited memory. `contend` adds both unfiltered checks on each edited arm. Save to `delivery` is local receipt after target comparison; `failure_seen_ns` is observation of the named failure line, validated afterwards, not the assertion's execution time. Durations use Python monotonic nanoseconds; Node phase and CPU intervals are local. Compare frames only within a block. A `gap` is a declared loss, not a working watcher. Never use the fixed membership or constant script versions on an unconstrained tree.

## Layers

1. Raw: sequential unfiltered `npm run types` and `npm test` on clean, Sunday edit, restored. Fresh `npm run types -- --traceResolution` after moving the predicate and after restoring it. No test filters, changed isolation or replacement runner.
2. Orchestration: an empty Node process and the same clean checks released in parallel. Compare elapsed envelope separately from summed CPU. [Windows job accounting](family.py) documents what is missed. Use [boundary calibration](boundary.cjs) to separate a Node fork, empty acknowledgement, source payload, memory copy and exit. These are controls, not costs to subtract from arbitrary jobs.
3. Local requests: a warm TypeScript language service issues diagnostics on three files. A finds static imports/re-exports among project roots, B infers a candidate from a resolved chain and a parsed test, C runs both canonical checks serially. The same obligations run as ABC (shared AB program, then C), AB plus C, and A plus B plus C. Dispatch after the save write returns. Compare two against three to isolate splitting AB; one against two also changes scheduling. Repeat A/A, A/B, stagger by 250 ms and requery after 30 s. The editor is not a GUI or part of the job sums. Read per-event diagnostics separately. No changes during a request. This fixture-specific proof does not cover arbitrary code, concurrent writes or unsaved changes.
4. Live validation requires separate quota approval **after** local evidence. Replace the `bundle` adapter only. Keep role strings, save clock, inputs, editor, command obligations, logs and answer schema fixed. Capture dispatch, tool queue/start/end and delivery on one monotonic clock. Keep model, token and network waits separate; unknown intervals are not tool time. A job end is only a local delivery proxy. Record cancellation, non-answers, failures, attribution and supersession before comparing adapters.

## Accounting

For each phase record requested question, consumer, ordered observations (including negative probes), input change, output change, last use and drain. Count identical pure work only under equivalent authority and snapshots. Different questions can share a prerequisite without sharing answers. A measurement includes its children unless explicitly exclusive. Do not add overlapping parse, resolve, file, GC and wall intervals. Job reads include non-file I/O; compiler bytes are re-encoded source, not physical transfers. Samples miss short workers. Never add asynchronous peaks. A cumulative saving is not a critical-path saving.

[Source replay](replay.cjs) uses a real pinned TypeScript parse but synthetic arrivals, including a whitespace-only revision. It deliberately supplies immutable strings, making validation optimistic. It compares fresh, 300 ms expiry, retention and a last-gap predictor. Charge prediction, transitions, builds and observed idle payload separately. `falseKeep` scores no identical next source, `falseDrop` a dropped identical next source; expiry can independently miss. UTF-8 payload excludes object headers, allocator slack, VM and predictor state. These are not product thresholds or measurements of actual agent demand.
