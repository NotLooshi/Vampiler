# Sunday loop: initial Windows observations

[Harness revision](https://github.com/NotLooshi/Vampiler/tree/c9eaee59aa75bb39de6d909647cc0a98aa47916c/bench). No live agent, network inference or production engine participated.

**Exploratory, not a ranking.** Follow the [runbook](README.md) and [accepted workload](../docs/wayfinder/issues/01-first-edit.md). Windows 10.0.26100 x64, eight available logical processors, 31.9 GiB installed, about 3.5 GiB free at one provisioning observation, Europe/London, CPython 3.14.3, Node 24.14.0 (not upstream 20.14.0), npm 11.9.0, TypeScript 5.4.5, Vitest 1.3.1. date-fns `313b902b9a72c64501074db9bc2b9897d2db5140`, working lockfile SHA-256 `cfbc0e7ce4fe789023b20d16933ee0fd41886534b84819f7658d454f2773749f`. `npm ci` added 782 packages in about three minutes with deprecation warnings. Checkout/install outside timing. New processes, unspecified filesystem warmth, no enforced memory limit. Load, power, hardware scheduling and filesystem caches uncontrolled. One ordered pass; variance between nominally similar jobs is large.

## Raw checks and failure discrimination

| Snapshot | Types wall / CPU s | Tests wall / CPU s | Failed / passed / skipped | Summed private residency MiB·s |
|---|---:|---:|---:|---:|
| Clean | 50.41 / 22.28 | 72.52 / 38.64 | 239 / 2918 / 1 | 43435 |
| Sunday removed | 96.42 / 22.25 | 34.58 / 31.52 | 251 / 2906 / 1 | 37093 |
| Restored | 33.84 / 23.14 | 53.15 / 32.86 | 239 / 2918 / 1 | 33472 |

All three type checks exited 0. All three suites exited 1. The existing failures include time-zone context tests; cause not established. Across 250 discovered files and 3,158 cases, per-file counts matched the clean run. **Twelve additional named failures**, none removed, original failure multiset restored. Friday plus one business day returned 12 January instead of 13 January 2020. The direct Sunday assertion also failed, not its Monday control. File failure count stayed 184: even that count hides the regression. A missing file, changed count, stale prediction or unexplained failure-set change invalidates a comparison. This is not proof of individual passing test identity.

The independent resolver trace lost `../isWeekend/index.js` on rename (exit 2, 38.36 s), regained it on restore (exit 0, 31.59 s). Tracing itself wrote over 6 MB per run. These are not scored latencies.

## Orchestration and boundaries

Clean parallel checks took 38.77 s elapsed, 53.61 CPU s, 15 processes, 70,955,584 job read bytes and 29,578 private MiB·s. Compare 122.93 s elapsed and 60.92 CPU s on the first serial pass, or 86.99 s and 56.00 CPU s restored. Overlap alone can shorten the wait; the difference is not proof of removed work. Root creation through resume took 35 ms per parallel job. Observed drain after root exit was below 0.1 ms each; teardown before exit remains inside runtime. Observed sample gaps reached 489 ms on edited types despite 20 ms polling. No simultaneous family peak follows from separate maxima.

A standalone Node job used 267 ms wall, 141 CPU ms, 11.6 ms launch and reported 131 ms at first script observation. Separate fork calibration: 368 ms until ready, child clock 157 ms, disconnect to exit 54 ms. Upper middle of 50 observations: empty IPC acknowledgement 0.206 ms, 4,705-byte payload 0.283 ms, 1,000 in-process copies 0.171 ms. These include scheduling and synchronization; neither kernel waits nor total stack copy volume can be derived by subtraction.

## Where the work goes

In the first edited combined A+B request, 1,519 roots led to 2,044 parses, 1,873 module-resolution batches, 2,149 reads of 13,057,204 decoded/re-encoded bytes and 5,081 top-level specifiers inspected for A. TypeScript marked 6.07 s parse and 1.91 s module resolution inside 12.80 s program construction. Directory enumeration took 557 ms; file reads 3.25 s. There were 2,923 negative file probes. A and B extraction then took 99 and 11 ms. The process observed 28 GC events totalling 318 ms and ended the request at 442 MB RSS for a 2,607-byte answer. Timings overlap. The warm service initially parsed 2,044 files, then parsed none on the no-op but repeated a 655 ms directory enumeration; diagnostics took 7.4 ms. Its post-no-op RSS remained 516 MB. Rechecking membership buys correctness under possible changes; this experiment holds membership fixed.

- **Necessary under this contract:** prove the target, eight static edges and assertion chain, deliver the answer and run both canonical checks. Their current implementation cost is not a mathematical lower bound.
- **Identical versus equivalent:** identical A/A can share a pure scan in this frozen fixture. A and B have different outputs yet require compatible project construction. A source edit can preserve the importer set but reverse B. Different roots, overlays, authorities or missing observations invalidate that inference.
- **Unused speculation:** the B-only query consumes a narrow chain. A full project build is a candidate for pruning, not proof that every other parse was useless. Resolution, configuration and negative probes can affect the answer. No unconsumed prefetch volume established.
- **Boundaries:** separate Node initialisation, message copies and re-encoding exist because of how these probes communicate. Required isolation and subscriber validation cannot be priced at zero.
- **Maintenance and retention:** language-service refresh, equality checks and eviction bookkeeping are costs of reuse. Resident memory after last use is not necessarily reclaimable. Compare last-reader time with actual release; do not equate high RSS with a leak.

## Deterministic requests under contention

All three saves yielded the same eight import/re-export locations and the same explained Friday assertion at `src/addBusinessDays/test.ts:19–23`. The test imports `addBusinessDays`, whose loop advances before counting non-weekend days. Saturday still skips; Sunday now consumes the remaining day. The separate A and B answers merged exactly to AB. All three complete check pairs matched the edited failure multiset and file counts. B time below is job completion from save, **not** verified failure delivery. Test logs lack a monotonic first-failure timestamp.

| Dispatch | B proxy s | All done s | Job CPU s | Job reads MB | Private MiB·s | Processes |
|---|---:|---:|---:|---:|---:|---:|
| AB then C | 14.56 | 97.02 | 65.72 | 94.72 | 36628 | 16 |
| AB alongside C | 21.19 | 78.94 | 67.56 | 94.84 | 36605 | 16 |
| A, B and C | 36.32 | 76.49 | 78.80 | 118.62 | 39920 | 17 |

Third save dispatch offsets were 12, 30 and 45 ms. A and B overlapped type checking; tests followed types. Splitting AB coincided with **more work but slightly earlier completion**. It is not evidence for a wall-time win in either direction. The following counts distinguish repeatable work from scheduling noise:

- A/A delivered identical answers, taking 20.77 CPU s. A/B together used 22.33 CPU s, and with 251 ms dispatch skew 22.30 CPU s. Each pair parsed 4,088 sources and ran 3,746 resolution batches for 26,114,408 logical read bytes. Staggered still overlapped. After 30 seconds without a request, a new AB process took 11.48 CPU s, 36.28 s elapsed, reading half those bytes. The retained editor used 0.45 CPU s and zero parses on refresh. Different obligations: editor diagnostics are not an AB substitute.
- Across warm no-op, three edits alternating with two resets, and final idle refresh, seven editor requests saw five changes, five single-file reparses and no change to the three-file diagnostic result. Each changed refresh still read 2,109 times for about 13 MB; each unchanged refresh read twice. Post-refresh RSS ranged from 433 to 516 MB, 452 MB on entry after idle. Snapshots do not measure continuous residency. Do not add RSS to job private residency.
- Across those seven snapshots B's prediction changed five times. A was requested on five of them, with no membership change. A and B both need the same program in this probe; diagnostics and type checking observe related inputs but their compatibility for sharing is unproved. Six local clean/edited/restored plus simulated save check pairs, and one parallel pair, each ran both commands. Excluding resolver probes, types never changed outcome, tests changed with the predicate. Exit alone never distinguished the two.
- Out-of-band clean AB: 30 V8 GC trace records reported 1,623,404,696 cumulative `allocated` bytes, not live bytes, a complete native allocation total or an exclusive allocation duration. First attempt lost the JSON frame because V8 buffered a trace prefix on the same line. After separating it, withdrawing one subscriber during GC observation left the second with the clean Monday prediction. This tests delivery suppression only, not cancellation of a canonical check.

## Minimum-work estimate under a fixed contract

Use the third save as reference. Replace only the measured separate A and B jobs with the second save's combined job. Hold C fixed. This removes one project construction, not a check. The resulting **demonstrated-work residual model** is 68.09 CPU s, 94.82 MB job reads and about 6.30 MB writes, versus 78.80 CPU s and 118.62 MB reads. That is about 14% CPU and 20% read-volume headroom before any cross-client coordination charge. One combined scan still reads 13.06 MB of logical text and produces 2,607 bytes in this encoding. Do not subtract those logical bytes again. For the live-information proxy, a single AB job peaked at 394 MB private residency; C's staggered type and test jobs peaked separately at 619 and 872 MB. Their peaks are not simultaneous. Substitution gives about 30,000 private MiB·s, versus 39,920, but varying wall time makes this estimate especially unstable.

Adding the observed third editor refresh to both CPU scenarios gives 69.53 versus 80.23 CPU s. The editor still re-reads about 13 MB and holds its own program. No evidence that the entire toolchain could share it safely. Neither the driver, OS cache, external helpers, real editor UI nor live model costs are in those totals. No absolute stack minimum, unique RAM floor or latency speedup follows. Current representations are sufficient, not necessary. To tighten the estimate, compare frozen-input membership validation against editor rereads, and measure a warm owner answering both questions including subscriber delivery, idle release and invalidation. Reject any saving that loses a witness or skips a required effect.

## Temporal counterexample, not a policy choice

Twelve rotating rounds of the [one-file replay](replay.cjs) request a return expression eleven times from three logical readers. Ten transitions include three input changes, two output changes; adding a newline leaves the expression unchanged. The clock is synthetic, not agent telemetry. Equality against already-available immutable strings excludes discovery. Four contiguous source epochs, three distinct strings, two distinct outputs. Knowing the latter in advance would be an oracle.

| Policy | Builds / hits | Median total ms | Policy / transition µs | Payload byte·s | Unused tail byte·s |
|---|---:|---:|---:|---:|---:|
| Fresh | 11 / 0 | 7.50 | 7.05 / 7.70 | 0 | 0 |
| Fixed 300 ms | 5 / 6 | 2.67 | 5.15 / 30.70 | 1401 | 1164 |
| Retain | 4 / 7 | 3.37 | 4.95 / 24.20 | 31043 | 2482 |
| Last gap ≤300 ms | 7 / 4 | 8.93 | 6.15 / 35.90 | 31043 | 30806 |

Median fresh derivation time summed over eleven requests was 7.01 ms. Median validation totals were 4–5 µs including timers, not general validity proofs. The adaptive rule switched three times, dropped two reusable results and kept four without an identical next request. It retained through the long pause only to discard on return. Peak logical payload 941 bytes when retaining, plus entry and timing state. Predictor needs prior arrival and mode; incremental heap overhead unresolved. Even fresh runs execute instrumentation. First-round warm-up and timer noise prevent a speed ranking. The static expiry made fewer builds with much less payload-time here. Require held-out workload changes, fully charged learning and fallback before considering adaptation.
