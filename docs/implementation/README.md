# Vampiler · First local workflow

[Read the specification](spec.md) · [Check the fixture](reference.md) · [Product roadmap](../roadmap.md) · [Research queue](../wayfinder/README.md)

**20 open issues · 8 user stories · 1 controlled Windows workflow**

Start with [Explain a downstream failure](issues/V01.md). A developer should get a test location and a reason while the suite is still pending. The [importer inventory](issues/V02.md) and [original check receipts](issues/V03.md) can proceed independently. The fourth independent issue, [live benchmark safeguards](issues/V19.md), is offline work. It does not block local development.

The maintainer moved real Codex measurements to a later milestone. Only [the live comparison](issues/V20.md) can substantiate cross-session claims. None of these tickets grants permission to spend model quota, distribute a release or change user tools.

## Work queue

The Markdown files below are the implementation issues. The [Wayfinder questions](../wayfinder/issues/) preserve research and historical constraints. Use the V identifiers for delivery dependencies. An open issue may still be blocked by earlier work.

### First independent results

| Issue | Outcome | Needs |
|---|---|---|
| [V01](issues/V01.md) | Explain a downstream failure before the suite finishes | None |
| [V02](issues/V02.md) | List every direct importer at its current location | None |
| [V03](issues/V03.md) | Report both original project checks on a requested revision | None |

### Revision changes, isolation and recovery

| Issue | Outcome | Needs |
|---|---|---|
| [V04](issues/V04.md) | Compare a clean baseline with the edited project | V01, V02, V03 |
| [V05](issues/V05.md) | Withdraw findings when the saved revision changes | V01 |
| [V06](issues/V06.md) | Distinguish restored verification from a borrowed clean result | V03 |
| [V07](issues/V07.md) | Protect disk readers from conflicting editor overlays | V01 |
| [V08](issues/V08.md) | Withhold unsupported findings and recover after authority loss | V01, V02, V03 |
| [V09](issues/V09.md) | Let a reader leave while a pinned check continues | V01, V02, V03 |
| [V10](issues/V10.md) | Bypass the candidate and preserve direct tool behavior | V03 |
| [V11](issues/V11.md) | Roll back during active work without duplicating effects | V08, V09, V10 |
| [V12](issues/V12.md) | Distinguish verified execution from matching test counts | V03 |

### Integration and local release review

| Issue | Outcome | Needs |
|---|---|---|
| [V13](issues/V13.md) | Demonstrate one complete local edit and restore | V04, V05, V06, V07, V08, V09, V10, V11 |
| [V14](issues/V14.md) | Measure the strongest local alternative and freeze comparison criteria | V13 |
| [V15](issues/V15.md) | Decide whether sharing live analysis earns its cost | V14 |
| [V16](issues/V16.md) | Measure when retaining workspace state pays back | V14 |
| [V17](issues/V17.md) | Install and remove a local build without taking over existing tools | V11, V13 |
| [V18](issues/V18.md) | Verify the local release candidate from a fresh workspace | V12, V13, V14, V15, V16, V17 |

### Deferred live validation

| Issue | Outcome | Needs |
|---|---|---|
| [V19](issues/V19.md) | Prove the live benchmark can stay within its limits | None |
| [V20](issues/V20.md) | Validate concurrent Codex sessions before claiming cross-session gains | V18, V19 |

## Coverage

| Story | Direct work and checks |
|---|---|
| SUN-001 | [V03](issues/V03.md), [V04](issues/V04.md), [V13](issues/V13.md), [V14](issues/V14.md) |
| SUN-002 | [V01](issues/V01.md), [V02](issues/V02.md), [V04](issues/V04.md), [V13](issues/V13.md), [V14](issues/V14.md), [V15](issues/V15.md), [V16](issues/V16.md) |
| SUN-003 | [V05](issues/V05.md), [V06](issues/V06.md), [V13](issues/V13.md), [V16](issues/V16.md) |
| SUN-004 | [V07](issues/V07.md), [V13](issues/V13.md), [V15](issues/V15.md) |
| SUN-005 | [V09](issues/V09.md), [V11](issues/V11.md), [V13](issues/V13.md), [V14](issues/V14.md), [V15](issues/V15.md), [V17](issues/V17.md) |
| SUN-006 | [V08](issues/V08.md), [V11](issues/V11.md), [V13](issues/V13.md), [V15](issues/V15.md), [V16](issues/V16.md), [V17](issues/V17.md) |
| SUN-007 | [V10](issues/V10.md), [V11](issues/V11.md), [V13](issues/V13.md), [V16](issues/V16.md), [V17](issues/V17.md) |
| SUN-008 | [V03](issues/V03.md), [V06](issues/V06.md), [V12](issues/V12.md), [V13](issues/V13.md), [V14](issues/V14.md) |

V18 reviews all eight stories together. V20 repeats the full workload with real agents. A measurement issue can close with a defensible negative decision. An unproven behavior cannot close as a success.

## Working on an issue

1. Check the current branch and assignment before starting. Coordinate a single owner on the Markdown issue and link related work by ID. Avoid duplicate trackers.
2. Read the linked contract and fixture. Keep the change vertical, from caller input to an observable result. For changed production behavior, demonstrate a failing test against the previous revision, implement the smallest passing change, then review and rerun.
3. Include positive and adverse cases, exact commands, revision and remaining limits. Keep raw evidence, private workspaces, third-party checkouts, credentials and model transcripts out of the repository.
4. Ask a reviewer to reproduce the outcome and inspect scope, failure handling and rollback. For missing evidence, record the blocker and keep the requirement open.

## How the research feeds delivery

| Research question | Delivery decision or test |
|---|---|
| [Trace](../wayfinder/issues/08-real-trace.md) and [cost priority](../wayfinder/issues/09-first-cost.md) | V13–V14 establish a local baseline. V19–V20 retain real-agent validation. |
| [Native build](../wayfinder/issues/10-blood-build.md) and [authority](../wayfinder/issues/11-authority.md) | V01–V03 exercise native behavior. V08 and V12 test proof and execution limits. |
| [Ownership](../wayfinder/issues/12-ownership.md), [lifetime](../wayfinder/issues/13-lifetime.md) and [reuse](../wayfinder/issues/17-reuse-crossover.md) | Start request-scoped. V15–V16 decide whether more coordination or retention earns its cost. |
| [Contention](../wayfinder/issues/14-contention.md) and [invocation](../wayfinder/issues/15-invocation.md) | V05–V11 specify observable cancellation, fallback and recovery. V15 compares fairness. |
| [Reversible handoff](../wayfinder/issues/16-handoff.md) | V13 integrates the loop. V17–V18 test installation, removal and the independent local review. |

The working contract covers the first controlled slice. Broader projects, platforms, persistent services, alternative runtimes and replacing project tools require separate evidence and scope decisions.

## Contributing

Follow the [contributor guide](../../CONTRIBUTING.md) to coordinate an issue with the maintainer, prepare a reproducible change and submit a pull request. Review the [project licence](../../LICENSE) before submitting.
