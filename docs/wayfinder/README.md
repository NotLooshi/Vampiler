# Research and decision queue

[Roadmap](../roadmap.md) · [Decision map](map.md) · [Implementation issues](../implementation/README.md) · [Contributor guide](../../CONTRIBUTING.md)

A research ticket ends with a decision. “Keep the existing tool” is a useful result if the evidence supports it. A V-numbered issue delivers or validates behavior. The two queues answer different questions.

Eight questions are resolved, including the native build review in the original 08 through 17 group. Questions 18 through 49 cover the wider roadmap. The issue files are authoritative. Update this index when status or dependencies change.

## Picking up work

Read the [claim rules](map.md#notes) before starting. Resume an assigned investigation first. Otherwise take the first eligible unassigned issue in filename order and coordinate the claim on current main before doing the work. Every ID in **Needs** must be resolved. A dependency-free proposal still needs a claim. A question about a product choice requires a live decision with the maintainer.

At this revision [the Windows trace](issues/08-real-trace.md) is claimed. The [native Blood boundary](issues/10-blood-build.md#answer) is resolved for the isolated Windows fixture. The first eligible unassigned question is [What should a vamp invocation promise?](issues/15-invocation.md). It requires a live maintainer decision.

## Established starting points

| ID | Question | Status | Needs |
|---|---|---|---|
| 01 | [Which real edit should Vampiler prove first?](issues/01-first-edit.md) | resolved | — |
| 02 | [Can a warm TypeScript project answer without a second index?](issues/02-warm-owner.md) | resolved | — |
| 03 | [Can Windows prove freshness without another directory walk?](issues/03-windows-freshness.md) | resolved | — |
| 04 | [What can pinned Blood substantiate on native Windows?](issues/04-blood-evidence.md) | resolved | — |
| 05 | [How can Windows account for the whole tool family?](issues/05-windows-accounting.md) | resolved | — |
| 06 | [Where can concurrent Codex requests actually meet?](issues/06-codex-boundary.md) | resolved | — |
| 07 | [What makes a finding safe to share?](issues/07-safe-answer.md) | resolved | 01, 02, 03 |

## First local workflow

| ID | Question | Status | Needs |
|---|---|---|---|
| 08 | [Capture one real development loop from checkout to idle](issues/08-real-trace.md) | claimed | 01, 05, 06 |
| 09 | [Which measured cost should disappear first?](issues/09-first-cost.md) | open | 07, 08 |
| 10 | [Establish the native Blood build boundary](issues/10-blood-build.md) | resolved | 04 |
| 11 | [When may Vampiler replace a project operation?](issues/11-authority.md) | open | 07, 08 |
| 12 | [Who owns each fact, and which representations can disappear?](issues/12-ownership.md) | open | 09, 10, 11, 17 |
| 13 | [When should reusable state stop existing?](issues/13-lifetime.md) | open | 09, 17 |
| 14 | [Which work may overlap, wait or be cancelled?](issues/14-contention.md) | open | 09, 11 |
| 15 | [What should a vamp invocation promise?](issues/15-invocation.md) | open | 06, 07 |
| 16 | [What is the smallest reversible route to shipping?](issues/16-handoff.md) | open | 12, 13, 14, 15 |
| 17 | [Measure when reuse costs more than reconstruction](issues/17-reuse-crossover.md) | open | 09 |

## Projects, installation and workspace views

| ID | Question | Status | Needs |
|---|---|---|---|
| 18 | [Which projects change the winner?](issues/18-workloads.md) | open | 01, 07 |
| 19 | [Can we avoid repeating package discovery after installation?](issues/19-checkout.md) | open | 18 |
| 20 | [When do TypeScript, Node and Bun resolve the same import?](issues/20-resolution.md) | open | 02, 19 |
| 21 | [Can two dirty worktrees share a read safely?](issues/21-workspace-views.md) | open | 03, 07 |
| 22 | [Can an editor supply answers without another project copy?](issues/22-editor.md) | open | 02, 21 |

## Sharing work and controlling resource use

| ID | Question | Status | Needs |
|---|---|---|---|
| 23 | [Which dependencies should invalidate each answer?](issues/23-dependency-kinds.md) | open | 20, 21 |
| 24 | [When can propagation stop after an edit?](issues/24-incremental.md) | open | 23 |
| 25 | [Can a compact summary replace a retained syntax tree?](issues/25-summaries.md) | open | 23, 17 |
| 26 | [Do persistent generations beat rebuilding under churn?](issues/26-storage.md) | open | 13, 24, 25 |
| 27 | [Which client connection removes work across sessions?](issues/27-agent-access.md) | open | 06, 15, 21 |
| 28 | [Can coordinated admission protect responsiveness under pressure?](issues/28-resources.md) | open | 14, 18 |

## Compatibility with existing tools

| ID | Question | Status | Needs |
|---|---|---|---|
| 29 | [Can a lighter launcher remove runtime startup costs?](issues/29-runtime.md) | open | 18, 19 |
| 30 | [Can we reuse type checking across projects and editors?](issues/30-type-checking.md) | open | 20, 22 |
| 31 | [Can lint and format checks share source processing?](issues/31-lint-format.md) | open | 18, 20 |
| 32 | [Can builds and hot reload reuse the same transform?](issues/32-build-server.md) | open | 18, 20 |
| 33 | [How far can affected-test suggestions be trusted?](issues/33-test-discovery.md) | open | 23, 11 |
| 34 | [Can browser and integration workers share setup safely?](issues/34-browser-workers.md) | open | 28, 33 |
| 35 | [When should CI reuse tasks instead of recomputing facts?](issues/35-ci.md) | open | 18, 23 |

## Platform measurements

| ID | Question | Status | Needs |
|---|---|---|---|
| 36 | [What does a Linux or container run really cost?](issues/36-linux.md) | open | 05, 18 |
| 37 | [Does a Windows and WSL split save anything?](issues/37-wsl.md) | open | 36, 21 |
| 38 | [Can macOS meet the same correctness and recovery contract?](issues/38-macos.md) | open | 05, 18 |

## Native integration and specialized work

| ID | Question | Status | Needs |
|---|---|---|---|
| 39 | [Which responsibilities should stay inside Blood?](issues/39-blood-boundary.md) | open | 10, 12 |
| 40 | [Can Rust and Oxc remove a measured parse or resolution pass?](issues/40-oxc.md) | open | 25, 39 |
| 41 | [Would a combined compiler pipeline remove a real stage?](issues/41-fusion.md) | open | 30, 31, 32, 40 |
| 42 | [Can generated native queries repay their compilation cost?](issues/42-ftlc.md) | open | 09, 39 |
| 43 | [Do allocation, data layout or CPU-specific paths still matter?](issues/43-hardware.md) | open | 09, 25 |

## Support and release decisions

| ID | Question | Status | Needs |
|---|---|---|---|
| 44 | [Which configurations can we promise to support?](issues/44-support.md) | open | 16, 18 |
| 45 | [Can a developer explain a slow result without exposing their project?](issues/45-diagnostics.md) | open | 15, 05 |
| 46 | [What would justify a supported release beyond the first fixture?](issues/46-release.md) | open | 35, 44, 45 |

## Blood component reuse

[When can Blood stop after an edit?](research/blood-compiler.md) separates compiler techniques from components we could call directly. The [Gush and BloodC review](research/blood-package-tools.md) covers package explanations and verification failures. The [bloody-tsc and tsb comparison](research/blood-typescript-tools.md) covers editor handover and import extraction. These comparisons do not commit us to a dependency.

| ID | Question | Status | Needs |
|---|---|---|---|
| 47 | [Can Blood's query types describe one import answer?](issues/47-query-types.md) | open | 10, 23 |
| 48 | [Can SingleFlight share one lookup without coupling cancellations?](issues/48-single-flight.md) | open | 10, 14, 21 |
| 49 | [Can Gush explain one installed dependency without another tree walk?](issues/49-package-explanation.md) | open | 19, 20 |

## Evidence checklist

1. State the decision, caller, supported environment, competing explanations and what would change the choice. Name the process, read, allocation or transfer expected to disappear.
2. Pin source revisions, effective inputs, configuration, permissions and the comparison tool. For a source review, cite the exact version and mechanism. For a measurement, compare against the unchanged operation and the best compatible configuration under equal obligations. Include an adverse control capable of disproving the result.
3. Check the actual recipient's result, diagnostics, spans, outputs, exits, effects, cleanup and required test coverage where applicable. Keep [safe publication](issues/07-safe-answer.md) intact. Report missing evidence as unknown. Never infer coverage from a count alone.
4. For performance, follow the [measurement contract](../implementation/spec.md#performance-contract). Report fresh and warm conditions, sample counts and variance, per-client and whole-family costs, timeouts, pressure, recovery, and which work still ran. Show both a working and a fallback path. Mark unsupported comparisons explicitly.
5. Keep raw traces and private fixtures local. Publish only reviewed evidence with reproducible steps. No ticket authorizes live quota, third-party execution, production changes or external publication on its own.
6. On resolution, append an **Answer** with evidence, rejected alternatives, remaining uncertainty and reversal condition. Record the status and link the decision in the map. A missing prerequisite is a blocker. If implementation is justified, propose a small user-visible issue with independent acceptance checks and dependencies before building it.

## What the original investigations still owe

| Investigation | Evidence or decision still needed | Related delivery work |
|---|---|---|
| [Trace](issues/08-real-trace.md) | Separate the local record from missing callback identity, coherent acquisition, helper accounting and actual agent results. | [Execution credit](../implementation/issues/V12.md), [local baseline](../implementation/issues/V14.md), [live comparison](../implementation/issues/V20.md) |
| [Cost priority](issues/09-first-cost.md) | Pick the first removable cost and set regression limits against a measured baseline. | [Comparison criteria](../implementation/issues/V14.md) |
| [Authority](issues/11-authority.md) | Decide which claims are advisory and which require original execution or refusal. | [Proof loss](../implementation/issues/V08.md) |
| [Ownership](issues/12-ownership.md) | Name the actual owner and last user of each representation on both paths. | [Local demonstration](../implementation/issues/V13.md) |
| [Lifetime](issues/13-lifetime.md) | Decide what survives the last reader, pressure or restart. | [Workspace retention](../implementation/issues/V16.md) |
| [Contention](issues/14-contention.md) | Agree fairness, cancellation and nested-worker limits against measured alternatives. | [Live analysis sharing](../implementation/issues/V15.md) |
| [Invocation](issues/15-invocation.md) | Review script completion, listener withdrawal, accepted pins and direct bypass with the maintainer. | [Surviving demand](../implementation/issues/V09.md), [bypass](../implementation/issues/V10.md) |
| [Handoff](issues/16-handoff.md) | Confirm a reversible design, unresolved risks, abandonment conditions and next supported journey. | [Local release review](../implementation/issues/V18.md) |
| [Reuse crossover](issues/17-reuse-crossover.md) | Price proof, maintenance, idle and recovery against rebuilding for each material class. | [Retention comparison](../implementation/issues/V16.md) |

The local specification is a planning decision. It does not settle the research questions above. The deferred live comparison gates cross-session claims, and does not block local issue work.
