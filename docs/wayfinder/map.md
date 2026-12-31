# Vampiler: the shortest trustworthy path from edit to answer

Label: wayfinder:map

[Product roadmap](../roadmap.md) · [Research queue and dependencies](README.md) · [Implementation backlog](../implementation/README.md)

## Destination

Choose a defensible, local-first, Blood-native architecture for concurrent JS/TS development and hand off a reversible route to shipping. Show one edit through the chosen process and data owners, the smallest useful first slice, and the evidence that would kill it.

## Notes

**Foundational law:** Nothing earns permanent residency. Every byte must be cheaper to remember than to forget.

- **Agreed scope, 2026-12-29:** prioritize time to the first [actionable feedback](../../GLOSSARY.md) under contention, protecting verified completion, memory over time and responsiveness. Start with native Windows, a warm real project, editor and concurrent Codex requests. This is measurement order, not a platform support claim. Set numerical limits after the baseline.
- **User-approved scope amendment:** Proceed with local-first Wayfinding, the specification and [implementation tickets](../implementation/README.md) using local evidence within its measured limits. The [original scorecard](issues/01-first-edit.md#scorecard-and-rejection-conditions) still requires real one-, two- and three-agent Codex validation **before any cross-session performance claim**, not before local planning. This deferral grants neither live quota nor production work.
- **Speed and memory (user target):** Aim for 80% more speed for up to 20% extra memory. Our aspirational interpretation is **1.8× speed (55.6% of baseline elapsed time)** versus a matched leaner alternative doing equally correct work, not 80% less time. Report first correct actionable feedback and verified completion separately. Compare like-for-like peak and idle memory separately against 1.20× baseline; report memory-time and charge freshness proof, idle and recovery. Keep Pareto-efficient candidates with useful, repeatable speed gains leaner options cannot match; prefer lower memory at equal speed. This is not a hard product gate or a retroactive change to trial criteria.
- **Commitments:** local operation, Blood at the core, correct project behavior, explicit control and bypass, cross-session efficiency, reproducible end-to-end use. A CLI callable as `vamp` is a suggestion, not an interface freeze. A daemon, private index, Rust, FTLC and replacing existing tools all have to earn their place.
- **Measurement context:** [Sunday runtime and proof observations](../../bench/windows-proof.md) are provisional, not a decision. Keep each runtime's clean, edited and restored case evidence together. Compare the cost of establishing validity with fresh work for the same promise, including capture, idle and loss recovery; separate an externally guaranteed snapshot from the cost of obtaining one.
- **Recovery:** [architecture brief](../../Vampiler-Codex-Megaprompt.md), SHA-256 `66e6ac5e3754ab3314d8cac84da10345ae58d12a4740aa0b56306ea7b100773e`. At intake the brief was the only project file. No Git metadata, scaffold, archive, raw traces or representative checkout. Its Linux synthetic medians are reported evidence, not a local baseline. Windows x64 PATH probes (`--version`): Node 24.14.0, Bun 1.4.5, rustc 1.94.0, Cargo 1.94.0, codex-cli 0.174.0. No PATH match for Blood, FTLC, GCC, Clang, tsc or vamp. No compiler build or performance result verified here.
- **Working agreement:** use Wayfinder; use grilling and domain-modeling for human decisions, research for primary-source questions, prototype only for disposable comparisons. Ask one product tradeoff at a time. Inspect the relevant part of the stack from checkout to idle, not just the fast path. Name the consumer, competing designs, what would actually disappear, the strongest failure case, distinguishing check, revision-bound evidence and reversal condition. Preserve negative results and required reviews. Do not equate selection with execution or an early finding with a complete check.
- **Repository tracker:** [NotLooshi/Vampiler](https://github.com/NotLooshi/Vampiler) is canonical. Use [the Markdown child tracker](issues/), not parallel GitHub issues. In filename order claim the first open, unassigned child whose `Blocked by` entries are resolved. Set `Status: claimed` and `Assignee:` before work. Append `## Answer` on resolution, mark resolved and index by title below. Only research may resolve in bulk. Link sanitised evidence from the ticket.

## Decisions so far

- [Can a warm TypeScript project answer without a second index?](issues/02-warm-owner.md): TypeScript 5.9.3 can return candidate spans, not proof of all direct imports for a particular dirty snapshot.
- [Can Windows prove freshness without another directory walk?](issues/03-windows-freshness.md): Notifications and journal records can narrow rechecks; neither silence nor a live walk proves a coherent snapshot.
- [What can pinned Blood substantiate on native Windows?](issues/04-blood-evidence.md) established upstream release evidence. A [later isolated local probe](../implementation/reference.md#what-the-probes-support) demonstrated compilation, streaming and cancellation under controlled conditions. [Establish the native Blood build boundary](issues/10-blood-build.md#answer) confirms native execution and scoped supervision on one Windows x64 host. Independent project verification stays with the original commands.
- [How can Windows account for the whole tool family?](issues/05-windows-accounting.md): Job totals include exited members but miss outside helpers; summed working sets are not unique RAM or Linux PSS.
- [Where can concurrent Codex requests actually meet?](issues/06-codex-boundary.md): Codex CLI 0.174.0 can pool eligible local MCP connections, not automatically coalesce project checks across sessions.

- [Which real edit should Vampiler prove first?](issues/01-first-edit.md): Score the first correct, explained downstream test after the date-fns Sunday regression, with three concurrent agents against equal-work controls.
- [What makes a finding safe to share?](issues/07-safe-answer.md): Reuse only claims justified together for the recipient’s target; interactive demand follows the latest edit, while pinned results retain their attribution.

## Wider questions now tracked

The [research queue](README.md) extends the original investigations without changing their status. Follow the listed dependencies before claiming work.

- [Project selection and workspace views](README.md#projects-installation-and-workspace-views) cover packages, generated inputs, dirty worktrees and editors.
- [Shared work and resources](README.md#sharing-work-and-controlling-resource-use) cover invalidation, storage, fairness and client access.
- [Tool compatibility](README.md#compatibility-with-existing-tools) and [platform measurements](README.md#platform-measurements) cover runtimes, checking, build and test tools, CI and host boundaries.
- [Native integration](README.md#native-integration-and-specialized-work) examines compiler and hardware options only after a measurable cost emerges.
- [Support and release](README.md#support-and-release-decisions) cover diagnostics, recovery, packaging and reproducible target claims.

## Out of scope

- Implementing, distributing or deploying Vampiler in this effort. Decision-specific measurements and disposable experiments are allowed; the production build follows the handoff.
- Publishing private workspace data or changing external trackers, repositories, installed tools or user services without an applicable grant.
