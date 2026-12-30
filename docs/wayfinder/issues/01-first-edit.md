# Which real edit should Vampiler prove first?

Type: grilling
Label: wayfinder:grilling
Status: resolved
Assignee: NotLooshi

## Question

On an authorized, already-warm Windows JS/TS project, what single edit and concurrent requests should define the first comparison? Which concrete answer lets someone take the next correct action, what evidence must accompany it, and what must still complete?

Compare locating a direct importer with a span, identifying a boundary violation, explaining a candidate test and reporting a canonical diagnostic. Would an existing editor or test runner already answer the winning question? Pick a reproducible checkout and command set, a body-only change, a contrasting resolver change and an independent expectation for each. A fast progress message is not a finding.

## Comments

**Opening proposal, not a decision.** Try an edit with two real importers and a third file containing the same spelling but resolving elsewhere. One correctly resolved path and span can establish “this caller exists” before a full inventory. It cannot establish “only this caller exists.” Repeat with no true importer: what evidence would justify saying “none” rather than “not found yet”? Keep the complete requested answer and check obligations identical across designs. Start by agreeing which finding actually changes the developer’s next action; no real checkout was supplied at intake.

## Answer

**Accepted with the developer:** score time from save to the first correct, explained downstream test candidate. The developer can run a specific test for a reason before knowing whether it failed. A direct import alone is navigation, the edit crosses no new dependency boundary, and the unchanged signature gives a type checker no obvious new error. Waiting for a failure answers a different question; time it separately.

### Reproducible workload

Use [date-fns 4.1.0 at 313b902b9a72c64501074db9bc2b9897d2db5140](https://github.com/date-fns/date-fns/tree/313b902b9a72c64501074db9bc2b9897d2db5140) in an authorized disposable native Windows checkout. Record host, time zone, npm and actual Node version (the [upstream pin](https://github.com/date-fns/date-fns/blob/v4.1.0/.tool-versions) is 20.14.0, not the intake host version). Use `npm ci` with the committed lockfile after approval. Establish clean results first; preserve provisioning or baseline failures. No local checkout, install or run was performed in this decision.

Change only [isWeekend](https://github.com/date-fns/date-fns/blob/v4.1.0/src/isWeekend/index.ts#L27-L33) from `return day === 0 || day === 6;` to `return day === 6;`. At save release three independent Codex agents together, with editor diagnostics active. Record dispatch and overlap; do not serialize the requests.

- A requests direct importers with resolved locations. Known witnesses include [addBusinessDays](https://github.com/date-fns/date-fns/blob/v4.1.0/src/addBusinessDays/index.ts#L4) and [differenceInBusinessDays](https://github.com/date-fns/date-fns/blob/v4.1.0/src/differenceInBusinessDays/index.ts#L6), not an exhaustive list.
- B asks which downstream test to run and why. Require the snapshot, named case and assertion span, a resolved path through the consumer and an explanation of how the changed behavior matters. Score at delivery to B, subject to independent validation. A broad list, the predicate’s own test or an unsupported failure claim does not qualify.
- C requests both unfiltered [project scripts](https://github.com/date-fns/date-fns/blob/v4.1.0/package.json): `npm run types` and `npm test`. Run both regardless of exit status. Keep [Vitest discovery and isolation](https://github.com/date-fns/date-fns/blob/v4.1.0/vitest.config.ts) unchanged. Do not substitute related tests for either command.

### Independent expectations

[Friday plus one business day](https://github.com/date-fns/date-fns/blob/v4.1.0/src/addBusinessDays/test.ts#L18-L24) expects Monday, 13 January 2020. The [loop](https://github.com/date-fns/date-fns/blob/v4.1.0/src/addBusinessDays/index.ts#L56-L62) skips Saturday, but the edit consumes the remaining day on Sunday the 12th. This is a predicted failure, not a measured one. Accept another independently substantiated downstream case, not a hard-coded fixture answer. Compare to clean, edited and restored canonical runs; the [direct Sunday assertion](https://github.com/date-fns/date-fns/blob/v4.1.0/src/isWeekend/test.ts#L6-L15) distinguishes the regression while Monday remains a weekday.

Separately, from clean inputs rename `src/isWeekend/index.ts` to `index.moved.ts` in that directory and restore it without changing importers. Under [NodeNext](https://github.com/date-fns/date-fns/blob/v4.1.0/tsconfig.json), expect the old `.js` specifier to lose then regain its target. Check against fresh `npm run types -- --traceResolution` outside timed runs. The moved module has no corresponding renamed imports. The identical `./index.js` spellings in the two test directories resolve to different files. A stale positive after rename or stale miss after restore disqualifies reuse.

### Scorecard and rejection conditions

- Repeat cold, warm and memory-constrained trials. Record process and filesystem warmth separately, the enforced budget, pre-edit idle and a matched post-drain idle period. Include all startup and maintenance costs. Compare the existing warm editor and `npm exec -- vitest related src/isWeekend/index.ts --run` as discovery aids, not equivalent explanations or full verification.
- Match **the same three obligations** with one agent issuing the whole bundle, two agents splitting it, and three concurrent agents. Keep work and timing comparable. Report extra CPU time, duplicated launches, reads, resolutions, parses and executions against one agent. Compare aggregate peak RAM, idle RAM and memory-time, with adjacent differences for each added agent. Include helpers and background services; disclose sampling uncertainty and shared-page bounds per [How can Windows account for the whole tool family?](05-windows-accounting.md). Attribute duplication separately from necessary client overhead. Aim for the cost of doing unique work once; the single-agent control may itself duplicate work.
- From the same save timestamp report primary latency, time to first verified downstream failure and time to all answers and both checks completing separately. Preserve timeouts, no-answer trials and failures. Require **zero stale answers and zero missed required tests** against the independent inventory and outcomes for each snapshot. Missing coverage evidence is not success. Never use an earlier suggestion to hide slower completion or excessive idle memory. Set material regression budgets from the trace, not synthetic data.
- Reopen the choice if the clean/restored case cannot distinguish the edit or warm tools already explain it at negligible marginal cost. The next evidence needed is [Capture one real development loop from checkout to idle](08-real-trace.md); this decision grants no installation or execution rights.
