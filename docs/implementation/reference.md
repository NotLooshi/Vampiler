# Sunday fixture and independent checks

[Specification](spec.md) · [Work queue](README.md) · [Reproduction notes](../../bench/README.md) · [Windows evidence](../../bench/windows-proof.md)

Use a disposable, authorized native Windows x64 checkout of date-fns 4.1.0 at `313b902b9a72c64501074db9bc2b9897d2db5140`. Record effective lock and installed tree, config, project root, permissions, host and tool versions. Use Node 20.14.0, npm 10.7.0, TypeScript 5.4.5, Vitest 1.3.1 and Europe/London. Match the recorded environment or disclose a separate baseline. The original installation was reused across runtimes. Node 24 had unrelated clean failures.

## Three revisions

| Revision | Change | Types exit | Test exit | Reported pass / fail / skip |
|---|---|---:|---:|---:|
| S0 | Original tree | 0 | 0 | 3157 / 0 / 1 |
| S1 | Remove Sunday from the weekend predicate, keeping Saturday | 0 | 1 | 3137 / 20 / 1 |
| S2 | Restore original bytes after S1 | 0 | 0 | 3157 / 0 / 1 |

All three rows come from the [Node 20.14.0 replay](../../bench/windows-proof.md) with npm 10.7.0. The [replay driver](../../bench/runtime_cases.py#L13-L38) kept `npm run types` unchanged but ran the unfiltered suite with `npm test -- --reporter=default --reporter=json --outputFile=<report>`, adding a report file. The [original Windows capture](../../bench/windows-sunday.md) ran [both commands unchanged](../../bench/loop.py#L17-L18) on Node 24.14.0 with npm 11.9.0; tests failed on all three revisions. Neither establishes plain `npm test` results on Node 20.

[Report both original project checks on a requested revision](issues/V03.md) requires `npm run types` then `npm test` once each, without extra arguments. Keep original discovery, isolation, configuration, outputs and effects. Independently record writer order, starts, exits, case identities including duplicates, declared skips and received results. The total of 3,158 reported slots at each revision cannot prove every body ran. [Execution credit](issues/V12.md) defines the missing proof.

## Reader A

Enumerate configured roots and static top-level imports and re-exports. Resolve from each containing file under effective NodeNext conditions. The audited fixture has 1,519 roots. Expect the following multiset for target `src/isWeekend/index.ts`. Paths below are relative to `src/`. Endpoints cover the quoted literal in one-based UTF-16 columns with exclusive end.

| File | Kind | Specifier | Span |
|---|---|---|---|
| addBusinessDays/index.ts | import | ../isWeekend/index.js | 4:27–4:50 |
| differenceInBusinessDays/index.ts | import | ../isWeekend/index.js | 6:27–6:50 |
| eachWeekendOfInterval/index.ts | import | ../isWeekend/index.js | 4:27–4:50 |
| eachWeekendOfYear/test.ts | import | ../isWeekend/index.js | 3:27–3:50 |
| fp/isWeekend/index.ts | import | ../../isWeekend/index.js | 3:33–3:59 |
| fp/isWeekendWithOptions/index.ts | import | ../../isWeekend/index.js | 3:33–3:59 |
| index.ts | re-export | ./isWeekend/index.js | 150:15–150:37 |
| isWeekend/test.ts | import | ./index.js | 4:27–4:39 |

Keep this answer outside the candidate's inputs. Re-enumerate and parse independently, then compare all fields. The offline syntax audit matched these records but shared TypeScript resolution with the benchmark. It cannot prove historical snapshot coherence. Shift a line in an importer, swap a target, and move then restore the predicate as separate controls. Check fresh `npm run types -- --traceResolution` outside the timed interval. Include failed earlier candidates. An identical relative specifier in another directory can have a different target.

## Reader B

Provide the project and edit only. Keep the assertion, test path, expected answer and past failures out of discovery. The [reference case](../wayfinder/issues/01-first-edit.md#independent-expectations) adds one business day to Friday 10 January 2020. Check the assertion at `src/addBusinessDays/test.ts` 19:5–23:6, the local import at 5:33–5:45 into the consumer, then the first edge in the table above. Both views skip Saturday. S1 counts Sunday 12 while S0 and S2 reach Monday 13. The direct Sunday assertion changes pass → fail → pass. The Monday control remains green.

A different independently substantiated downstream case can qualify. Require named case, current assertion, resolved causal path, before/after reason and receipt at the correct recipient. Redirect an edge without changing the test title. Hard-coded predictions, a list of related files or the predicate’s own test fail this check.

## What the probes support

The [Windows trace](../wayfinder/issues/08-real-trace.md) found redundant setup. The worker-only pre-save difference was about 347 MiB. The additional analysis owner cost about 47% extra idle residency in the retention comparisons. Routing and reconstruction had different proof and timing costs. No whole-family saving or repeatable end-to-end win follows.

The isolated Blood 0.0.26 x64 probe used the [pinned package](../wayfinder/issues/04-blood-evidence.md) and Clang/LLD 21.1.8. A native program exited 37, one test passed and the changed assertion failed. Grouped streaming delivered the correct Unicode location under 256 KiB of stderr. After identifying the console helper and correcting the exit observer, three consecutive cancellations drained descendants and preserved an independent result. The owner settled at 69 handles each time. Recheck in the product. These observations cover neither sustained leak behavior nor integration with the project tools.
