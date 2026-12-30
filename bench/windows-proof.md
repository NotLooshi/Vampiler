# Sunday loop: what does proving freshness cost?

Continuation of [the first capture](windows-sunday.md), not a replacement. [Workload](../docs/wayfinder/issues/01-first-edit.md) · [publication contract](../docs/wayfinder/issues/07-safe-answer.md). Local deterministic requests only. No production change, live model, new index or ownership decision.

## Do not use the newer runtime's failure delta as the oracle

Same private Windows x64 fixture, date-fns `313b902b9a72c64501074db9bc2b9897d2db5140`, same installed dependency tree and working lock digest as the first capture, TypeScript 5.4.5, Vitest 1.3.1, Europe/London, eight available logical processors. Reused the install to avoid changing another variable; not an independent install under the pin. The host npm 11.9.0 excludes 20.14.0. Used npm 10.7.0 from the [official portable distribution](https://nodejs.org/dist/v20.14.0/SHASUMS256.txt) on **both** runtimes, prepending the chosen Node directory to child PATH. Checked win-x64 zip SHA-256 `04cc745e572ff53a6b9ce5b573e4a18303e32351e60c278a93b84466b60d532f`; standalone executable `8f45741ec6ba07be8d199c0cebc838a58c0430c9228dbe50f8ac5d4859e58bae`. Shell tar rejected the zip; native tar.exe extracted it. No global install.

Sequential unfiltered types then tests, rotating 20/24, 24/20, 20/24. Both default and JSON reporters; output overhead included. All types exited 0. Tests exited 1 iff failures occurred. Each suite had one explicit skip.

| Snapshot / Node | Types wall / CPU s | Tests wall / CPU s | Failed / passed |
|---|---:|---:|---:|
| Clean / 20.14.0 | 292.91 / 32.33 | 75.69 / 33.77 | 0 / 3157 |
| Clean / 24.14.0 | 50.53 / 21.20 | 21.89 / 27.41 | 239 / 2918 |
| Sunday removed / 24 | 21.13 / 19.59 | 19.01 / 27.02 | 251 / 2906 |
| Sunday removed / 20 | 26.29 / 30.41 | 22.44 / 31.83 | 20 / 3137 |
| Restored / 20 | 26.80 / 29.69 | 18.00 / 29.88 | 0 / 3157 |
| Restored / 24 | 17.24 / 19.06 | 19.83 / 26.72 | 239 / 2918 |

Cold processes, unknown OS cache; host availability varied sharply. First pinned types alone had a 740 ms sampling gap, 54,397 private MiB·s and 0.78 s driver CPU. Do not infer a runtime speed ranking or assign wall minus CPU to I/O. No host-wide trace or cache purge.

[Source inventory](cases.cjs) parses the actual test files without loading Vitest. Expand parameter rows and timezone titles, take the Node branch of the iframe guard, expect DST and full ICU cases active. Initial extractor rejected interpolated timezone names; then counting both iframe branches produced 3,159, correctly rejected. [Comparison](verify_cases.py) checks all 250 files, 3,158 ordered registrations (3,152 distinct file/suite/title keys), multiplicity, skip, outcomes, text failures, exits and restoration. A passing-case substitution at constant count and a status flip are negative controls. Six repeated titles require file-local order; identical-name swaps or replay of the same callback in those slots are not disproved by reporter output. This is independent inventory and differential outcome evidence, not 3,158 independently specified semantic predictions. Old logs cannot certify historical passing identities.

All prior Node 24 failure names reproduced. The 12 new failures are a subset of the pin's 20; **eight were already failing**. All 239 old failure messages were unchanged across the edit. Friday and the direct Sunday assertion fail only with the edit; Monday stays green. A passing clean pin and a restored pin distinguish a regression from baseline noise.

`@date-fns/tz` 1.0.2 slices a formatted offset at character six. For Singapore at 2024-04-20T07:00Z the en-GB numeric hour + longOffset format starts `15 GMT` on ICU 75.1 versus `15h GMT` on ICU 78.2. The actual helper returns 480 versus NaN. Feeding just those two formats to the helper under **each** runtime flips the result. Only 105 of 239 messages contain “Invalid time value”; a matching symptom alone cannot assign every failure to that parser.

A stronger counterfactual: on Node 24 only, use a process-local `NODE_OPTIONS=--require=…` diagnostic preload wrapping constructed `Intl.DateTimeFormat` instances for `en-GB`, `hour: numeric`, `timeZoneName: longOffset` only. On their bound `format` output replace `/^(\d\d)h GMT/` with `$1 GMT`. Rerun the unfiltered dual-reporter suite on clean and edited inputs. Exits 0 and 1; **every reported case status matched Node 20**. Neither fixture nor dependencies changed. This isolates formatter shape more tightly than swapping runtimes; it is not a canonical run or a proposed patch. A residual failure under the same intervention, or a different title inventory, would defeat that explanation for the affected case.

## Equal questions before faster answers

[Paired driver](paired.py) and [consumer](consumer.cjs): a real TS language service supplies three-file diagnostics, all eight configured static edges and the explained case. Identical process and JS runtime within each block. Start clean, idle, no-op; alternate reuse/reconstruct then reconstruct/reuse with a clean refresh between edits. Reverse order in capped blocks. Reconstruct disposes service, snapshots and config, **not** the process or OS cache. Retain uses project version and stable snapshots, not the original editor's repeated full reads. The exclusive writer guarantees that only the known predicate can change; reread and digest it, and independently compare bytes again before release. This guarantee, not the digest, eliminates discovery. No extension to dirty roots, arbitrary writers or missing package/config observations.

All four default-heap edited answers matched their paired counterparts and the earlier independent-process AB payloads. Local receipt includes the pipe, both answers, diagnostics and final target check; no user interface. Timings below are individual observations, not quantiles.

| Default heap, no C | Receipt ms | Process CPU ms | Logical read bytes | Parses / resolution batches |
|---|---:|---:|---:|---:|
| Reuse first | 1027 | 1297 | 330513 | 1 / 1 |
| Reconstruct second | 9799 | 8875 | 13016900 | 2044 / 1873 |
| Reconstruct first | 9737 | 6937 | 13016900 | 2044 / 1873 |
| Reuse second | 763 | 812 | 330513 | 1 / 1 |

- Initial ready from process launch 12.53 s. Fresh edit disposal/clear 4.46–5.42 ms, enumeration 540–666 ms, Parse 3822–3846 ms, ResolveModule 1182–1326 ms, Bind 1395–1594 ms, Check 125–146 ms. Retained edit target read/hash 1.73–3.11 ms, Parse 0.63–0.69 ms, ResolveModule 0.27–0.80 ms, but Program still 551–744 ms and diagnostics 665–939 ms. One parse is **not** one file's total cost. Compiler timers nest; no exclusive internal invalidation time by subtraction. A extraction 58–104 ms across edits; B 0.72–1.37 ms once a program exists.
- On unchanged inputs no-op took 134 ms, one 919-byte read, zero parses. Add only a source-snapshot comparison: 862 / 603 ms for that phase, 12,664,855 bytes total per request. Add only config rediscovery instead: enumeration 705 / 533 ms. Neither validates missing candidates or a racing tree. Counter order reversed. These charges can exceed the *entire* cheaper retained edit; they did not exceed fresh **project** construction.
- Can B avoid waiting for a project? Separately parse three files and resolve two ESM edges from the known test seed using the same config. Same B and snapshot, 82–129 ms including delivery, seven reads / 633,728 bytes, after each edited answer. Direct resolver calls are not TS program resolution marks. This needs neither exhaustive A nor diagnostics to derive the witness; it **does** inherit warm config, process, fixture-specific seed and earlier disk activity. Not a discovery algorithm or a substitute for A or C. Reverse launch order and remove the seed before claiming primary-latency savings.

## When checking four observations costs more than starting again

[Two-edge resolver replay](resolution.cjs), TS 5.4.5 on the pin. Hold ESM mode, configuration, compiler, source requests and authority fixed. The actual successful queries touched two directory and two file existence facts, all positive. Replay each distinct host observation and use TS's own cache, versus use the cache under an externally sealed scope, versus resolve from scratch. Invert one saved observation: comparison rejects it. This is not sufficient for a missing candidate, a package condition change, source spans, or proving the external seal itself.

The first 12 rotations omitted the cheapest competitor: a **new cache** isn't required to resolve two names. Adding bare TS resolution cut the fresh median from 0.774 to 0.556 ms in the four-way run. Recheck plus lookup 0.308 ms, sealed lookup 0.036 ms, one recheck slower than bare. Count capture as the first of twelve demands, not free preparation. **6.22 ms capture + eleven checks/lookups = 10.72 ms versus 7.72 ms bare**; sealed total 6.67 ms. This is elapsed work, not a general break-even point.

Strongest rival: first-use compiler and instrumentation costs charged only to capture. Reload only the probe module thirteen times in one Node process, keeping TS loaded (`delete require.cache[require.resolve(probe)]` before each require). First block again lost 10.04 vs 7.36 ms. Next twelve, medians including capture: bare 4.75 ms, new cache each time 5.97, recheck 3.73, sealed 1.21. Recheck won all twelve warm blocks despite losing 10 of 144 individual lookups. Capture median 0.73 ms. **The apparent loss reversed with compiler warmth.** Cold-order randomisation, negative lookups and charging residency, writer coordination and recovery could reverse it again. The few milliseconds do not justify keeping a project alive. Recheck here is an experimental charge on frozen inputs, not a proposed invalidation scheme.

## Put both checks back

Pinned, same paired service, AB and diagnostics alongside C (types then tests). From save, QPC seconds. `Friday` is the first observed matching default-reporter failure heading, **not** first internal failure or necessarily the earliest useful downstream failure. Validate retrospectively against full results. Done includes both commands draining, not later offline audit.

| Order | AB received | Friday | Done | C CPU s | C private MiB·s |
|---|---:|---:|---:|---:|---:|
| Reuse first | 1.17 | 38.36 | 38.86 | 59.66 | 13663 |
| Reconstruct second | 8.47 | 41.12 | 41.59 | 58.95 | 14317 |
| Reconstruct first | 11.85 | 38.62 | 39.12 | 61.94 | 12878 |
| Reuse second | 0.61 | 34.00 | 34.47 | 58.36 | 11683 |

C started 3–46 ms after save. All four types exited 0, tests 1, exact held-out case inventories and outcomes matched the edited pin. Max C sampling gap 102 ms. C figures exclude the editor/AB process, observer and undeclared external helpers. Rotation and identical parse counts across orders challenge a pure scheduling explanation for **work** avoided. Earlier completion by 2.73 / 4.65 s is weaker evidence: C CPU varied and C still executed in full. Reject a completion advantage if it disappears with matched CPU availability or wider repetitions. This is two local lanes, not the full one/two/three-client matrix.

Independent discovery aid `npm exec --offline -- vitest related src/isWeekend/index.ts --run` on the edit: 35.47 s, exit 1, eight files, 89 tests, same 20 named failures. It really did find Friday, but did not furnish the causal chain, and omitted 3,069 case slots. No claim of a speed win or permission to skip the full check.

## Lost evidence and residency

- Simulated notification gap: withhold, discard all project proof, move then restore on disk in separate epochs. No old target, empty A, unresolved B and diagnostic 2307; after restoration the original answer returned. Default rebuilds took 9.87 / 10.71 s. This exercises reconciliation, **not** detection of Windows notification loss.
- Restore after reading a completed edited response but before interactive publication: old bytes disagreed, response suppressed, redirect matched clean. The lost 2.00 s response was not a fast hit. Last-reader abort 250 ms into a separately requested pure rebuild: termination to exit 107 ms, exit 1, zero late pipe bytes. Not cooperative cancellation, a shared-reader detach or permission to kill a check.
- Sampled private working set / total working set / private commit MiB at idle before 358 / 381 / 372, after 557 / 579 / 576. Matched twenty 100 ms waits, sampled private 724 / 1148 MiB·s, largest gap 131 ms. Return after idle 87 ms. This is one mixed-process history, not incremental retained bytes versus a terminated owner. V8 slack, earlier reconstruction and deferred collections compete with useful state as explanations.
- `--max-old-space-size=320` reversed pairs: fresh 16.68 / 14.76 s vs reuse 1.64 / 2.25 s. Both matched; rename and restore returned, then V8 exhausted the heap on the supersession request (exit 134, last reducing collection 319.0 → 318.1 MB). **Failed lifecycle**, no timing imputed for missing tail. Old-space is not a family RAM limit. A constrained mixed history cannot identify which arm caused the failure.
- Separate 320 MiB processes: initial fresh, two seconds idle, no-op, four edit/clean cycles, force fresh on both rename and restore, one edit/clean cycle, two seconds idle then return. One arm reconstructed every request and died on request nine (fourth edit; ineffective mark-compacts, exit 134). One reused except on gaps and returned 15/15, exit 0. Thus the failure does not require retaining across edits. Neither one success nor one crash establishes a safe limit; reverse process order and inspect live object ownership at equivalent collection points before attributing it to retained snapshots. The mixed 448 MiB block completed both pairs, reconciliation, supersession, idle and abort. Different host availability precludes a dose-response claim.
- Pinned fresh `npm run types -- --traceResolution` lost the `.js` target on rename (exit 2, 15.20 s) and regained it on restore (exit 0, 14.93 s). A stale hit **or miss** would disqualify the arm regardless of latency.

## Reproduction and limits

[Commands](README.md#pinned-runtime-and-proof-replay). Repository base `1acefc74643b00e765c45fd5f705b81f808022e9`. SHA-256 prefixes of measured working files: `consumer.cjs` 91b2744c09fa61d7, `paired.py` 70e8e429c89c919a, `cases.cjs` 0e3bcb5096c291da, `verify_cases.py` 541871e2b3076515, `resolution.cjs` 0073b18c211dfdba. First dual-runtime driver dd97d24ff1af0156, [replay driver](runtime_cases.py) 26b3e54bca1bdc7d. Independent second sweep reproduced all six per-case results; pinned clean types alone changed from 292.91 to 13.30 s. Do not pool times. Diagnostic-only preload 909a144f5f64ed2d and isolated pressure driver 1bca287029e4ed8c remain private with the raw observations. No dependencies or traces in the tracker.

No controlled cold filesystem, external-helper reconciliation, simultaneous whole-family memory integral, real notification overflow, GUI, live model or proof of equal reader authority across sessions. Driver CPU is not the counterfactual cost of observation. The mixed process pays disposal but does not isolate later GC from the next arm. The narrow case is a lower-scope comparator, not an alternative completion. Zero observed mismatches in successful frames does not clear unobserved scopes or the failed pressure trial.
