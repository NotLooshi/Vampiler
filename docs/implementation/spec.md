# The Sunday edit

**Planning contract · revision 1 · native Windows x64**

A developer saves a change to a weekend predicate. Before the suite finishes, they want to know which downstream test to run and why. A second reader wants every direct importer. A script needs both original project checks. The developer can leave as soon as they have a useful answer. The script still gets its result.

[Work queue](README.md) · [Original workload](../wayfinder/issues/01-first-edit.md) · [Sharing rules](../wayfinder/issues/07-safe-answer.md) · [Fixture expectations](reference.md)

## Scope decision

The maintainer approved using local evidence for specification and ticketing. Live one-, two- and three-agent validation moves to [the live comparison](issues/V20.md) before any claim of cross-session gains. The original workload and rejection conditions remain intact. No model quota, implementation results or public release are implied.

The following engineering defaults are delegated planning choices. Revisit them against the acceptance checks below. The first delivery is an explicit local invocation on a controlled workspace. Blood owns the request and process lifecycle. A disposable TypeScript reader answers pure questions. Keep the user's editor independent. Keep the project’s own tools authoritative for execution. No automatic editor access, background service, disk index, replacement compiler, custom test runner or fixed transport. Exact command branding, packaging format and bindings can evolve without changing the outcomes.

## One edit through the system

~~~mermaid
flowchart TD
    D[Developer or agent] -->|authorized question| B[Blood request owner]
    S[Script] -->|explicit check obligation| B
    W[Controlled writer] -->|revision and stable inputs| B
    W -->|save| E[Existing editor diagnostics]
    B -->|read only| T[Request scoped TypeScript reader]
    T -->|findings and support| B
    B -->|validate per recipient| D
    B -->|explicit execution only| C[Original types and test processes]
    C -->|output, effects and drain| B
    B -->|observed or verified outcome| S
    S -->|explicit bypass| X[Direct project tools]
~~~

1. The controlled writer records clean S0, then saves S1. Bind the project, effective configuration, dependency view, resolution conditions, permissions, revision and requested operations. An arbitrary changing checkout is outside the supported guarantee.
2. Accept independent interests in a single request. A asks for importers, B for an explanation, C for both project operations. Any subset is valid. Emit distinct recipient-visible records as results become available. No fixed A/B ordering. Do not wait for C to produce B.
3. The reader owns source buffers, program and resolution evidence. It may answer both authorized questions from one coherent view. Blood holds bounded request metadata and delivery evidence. Revalidate the view and disclosure authority at publication, including unsuccessful earlier resolution candidates. Recompute or withhold if support is lost.
4. A script can pin S1 only under enforceable writer exclusion through both commands, descendants and final writes. Keep dependencies stable and account for permitted effects. Queue S2 until release. If concurrent writing is required, decline before launch. A copied directory alone cannot establish isolation. A reader-only request never takes an execution pin.
5. Once B leaves, keep A and C alive. Release reader-owned state when its last obligation ends. Drain and reconcile C before releasing its pin. Record S2 as a new revision, even when it matches S0 byte for byte. Withdraw current S1 findings. A historical receipt keeps its original attribution.

## Caller contract

Expose a human explanation and a machine-readable event stream with equivalent facts. A script must be able to distinguish the following without parsing prose.

| Event | Required information |
|---|---|
| Accepted or declined | Request, recipient, authorized view, latest or pinned target, operation, reason for refusal and outstanding obligations |
| Finding | Actual revision, scoped claim, location, supporting path, limits, prediction or observation, direct or fallback path |
| Withdrawal or cancellation | Affected prior receipt, order relative to save, reason and remaining demand |
| Check result | Execution identity, original command, actual target, starts, streams, exit or missing outcome, effects, coverage and cleanup |
| Terminal | Disposition per obligation, unresolved work, loss of authority and whether the requested contract was fulfilled |

Use opaque request-local identities. Avoid disclosing other sessions, secrets or unrequested project contents. Preserve original command output separately from structured events. Each accepted interest has one terminal disposition. An ended subscription receives no further findings. A new listener cannot silently renew an expired proof.

A findings-only request succeeds when all requested answers are safely delivered. A check request succeeds only with verified passing checks, required effects and confirmed cleanup. Verified failure is complete and unsuccessful. Observed failure with incomplete evidence, refusal, cancellation and uncertain cleanup remain separately machine-distinguishable and unsuccessful. A prediction can never turn a check green. Bypass preserves the direct commands’ own behavior and marks unavailable extra answers.

## Acceptance by story

| ID | User need | Required demonstration |
|---|---|---|
| SUN-001 | Establish a clean baseline | Show the clean interpretation, spans, diagnostics and independently requested S0 outcomes. Detect a different skipped test even with equal totals. |
| SUN-002 | Act on a save | Deliver B’s independently discovered downstream assertion and reason plus A’s exact importer set on S1. Reject seeded answers, wrong targets or drifted endpoints. |
| SUN-003 | Restore safely | Withdraw S1 on S2. Run no automatic second suite. An explicit restored check has distinct post-restore starts. |
| SUN-004 | Keep views separate | A clean disk reader gets its answer while an unsupported dirty overlay is refused. No transient disclosure or writeback. |
| SUN-005 | Stop listening | A detached B cannot cancel A or an accepted C. Two listeners on one obligation never duplicate execution. Two independent obligations stay separate. |
| SUN-006 | Lose authority safely | Stop affected publication on invalidation. On lost execution authority prevent new starts, account for partial effects and disclose uncertainty. Recover only from freshly established authority. |
| SUN-007 | Leave or bypass | Run direct tools explicitly. Preserve already accepted work during transitions. No implicit rerun or takeover of unrelated tools. |
| SUN-008 | Trust completion | Reject borrowed green, same-count substitution, absent body, ambiguous retry and missing cleanup. Report only the evidence available for the same execution. |

For every story independently observe the recipient, writer order and relevant operating-system effects. Test both useful delivery and refusal. A system that always declines fails the supported positive cases. Preserve real failures, missing observations and timeouts.

## Decisions and reversal

| Question | First design | Evidence that changes it |
|---|---|---|
| What disappears? | Avoid a redundant analysis build where A and B can use the same reader. Compare to unchanged tools and a single on-demand reader. | If direct tools already answer equally well, or proof and queueing erase the gain, retain the simpler path. |
| Who may answer? | TS supplies scoped static evidence. Editor diagnostics continue independently. Only authorized project tools run checks. | An alternate owner must demonstrate equivalent facts, effects, isolation and recovery. |
| How long does state live? | Release on last need. Start with no retained workspace between requests. | Retention must beat fresh work after validation, page cache, idle, pressure, corruption recovery and extra workspaces. |
| Who waits? | Admit only work that can finish safely. Preserve check progress and oldest eligible reader progress. Include nested workers. | Compare direct, admission alone and shared pure work. Reject starvation, hidden duplication or displaced cost. |
| How do we exit? | Explicit bypass, opt-in installation and reversible removal. | Stop rollout on stale output, unaccounted effects, lost obligations, orphaned work or absent benefit. |

No persistence or coordination optimization is required to deliver the first explanation. These choices carry forward the questions in the [decision map](../wayfinder/map.md) without claiming all research questions are resolved.

## Performance contract

Match correct work, authority, diagnostics, tool versions, initial warmth and enforced budget. Compare the strongest available unchanged path, an efficient single reader and the candidate. A discovery list lacks an explanation. Where direct tools cannot deliver an equivalent answer, report a capability difference and leave the speed ratio unknown.

Measure from save to first correct explanation, first independently verified downstream failure and final answers with both checks drained. Record writer release, editor and A delays, distributions, raw sample counts, timeout rate, CPU, logical reads, launches, parse and resolution counts. Include capture, validity proof, queueing, recovery and teardown. Compare the whole participating family plus marginal workspace costs. Track peak and matched idle residency separately, integrate memory over time, distinguish commit from residency and disclose sampling and shared-page uncertainty.

The aspiration is **1.8× speed for up to 20% more memory**. Divide matched lean time by candidate time for each endpoint. A 1.8× result takes about 55.6% of baseline elapsed time. Compare each corresponding peak and idle measure against 1.20× baseline. Leave missing, zero-denominator or unequal-work ratios undefined. Report tradeoffs even when the target is missed. Prefer less memory at equal speed. Retain a more expensive option only for meaningful repeatable gains leaner choices cannot match within constraints.

Set material latency, tail, writer-delay and resource regression limits from a measured baseline before comparing candidates. Prior scheduling cutoffs apply only to that stopped trial. Require zero stale disclosures and zero missed required tests. Missing proof blocks verification. No existing sample establishes product speed, long-term stability or live-agent savings.
