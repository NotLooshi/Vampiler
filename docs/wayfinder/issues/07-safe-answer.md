# What makes a finding safe to share?

Type: grilling
Label: wayfinder:grilling
Status: resolved
Assignee: NotLooshi
Blocked by: 01, 02, 03

## Question

Apply [Can a warm TypeScript project answer without a second index?](02-warm-owner.md) and [Can Windows prove freshness without another directory walk?](03-windows-freshness.md) to the scenario from [Which real edit should Vampiler prove first?](01-first-edit.md).

For the chosen answer, what observations establish identity, freshness, completeness and authority? Which facts can cross a path, project, dirty worktree or client boundary, and what changes require a new answer, an explicit incomplete result, reconciliation or the canonical command?

Walk through an editor overlay versus disk, a body edit with unchanged imports, a conditional export or configuration change, a newly present resolver candidate, rename, deletion, branch switch, event loss and a second edit mid-query. Distinguish module relationships, inputs actually read and jobs with effects without assuming three stored graphs. How will a caller recognize a superseded answer?

## Answer

**Accepted with the developer.** Reuse a specific claim only if the evidence available at publication rules out every admissible history in which that claim would be false, incomplete relative to its promise, or unauthorized for this consumer. The claim includes its explanation, not just a matching result ID. Interactive requests follow the latest edit; explicit pins do not move. Apply the residency law in the [architecture map](../map.md) to evidence itself.

### What must survive

A reusable finding carries its justification directly **or through guarantees still in force**. These are logical obligations, not a list of fields to duplicate.

- **Promise and provenance:** what question, scope, precision and coverage did the producer actually establish? Bind the originating evidence, producer semantics and relevant versions, target snapshot and authority. A change explanation needs before and after evidence. Revalidate disclosure permission for each recipient. Prior permission is not a transferable capability.
- **Sufficient observations:** account for the facts and guards that support that promise, including negative observations and the assumptions under which the derivation is sound. A trustworthy owner may discharge many obligations at once. Separate what imported what, what the answer depended on, and what executing a command would do.
- **Continued validity:** establish that the relevant observations still hold together for the requested interpretation. Keep the original derivation distinct from the last successful validation and the last relevant change. If recalculation takes a different path to the same result, replace the old justification even when consumers observing only that result can stop.

[Minimum evidence and cost bounds](../research/reuse-bounds.md) derives why zero additional validation bits per finding can suffice inside a sealed scope, why independent exact status queries can require one bit per finding, and why a one-bit answer can require a full scan. No universal minimum byte count exists independently of the permitted questions, external guarantees and re-observation budget.

### Reuse only what survived

- Identical bytes permit source-local reuse under equivalent decoding, language mode, parser rules and other relevant assumptions. They do not establish path, package, project, runtime or configuration equivalence. Different bytes may yield the same import relation. That does not preserve a span, diagnostic, call behavior or test explanation. Require a sound equivalence for the specific observation, not general program equivalence.
- Treat a change as reason to question the dependent part, not proof that it changed. Check controlling conditions before relying on an old branch. Stop propagation at proven equality for each consumer; independent changed inputs still matter. A coarse invalidation may forfeit reuse, never create false certainty. Preserve valid parts but do not present fragments as a complete answer.
- A positive test recommendation needs one valid route and its reason. An exhaustive list or “none” additionally needs coverage of the promised universe. Ordered resolution depends on earlier misses, effective conditions, package/configuration selection and winning target. Missing is distinct from denied, unobserved or evicted. An environment, lockfile or conditional export change alone can redirect the same specifier. A TS resolution is not necessarily a runtime resolution.
- Source buffers, syntax trees, intermediate results and even dependency traces may disappear once sufficient evidence exists elsewhere or the right to reuse is surrendered. Evidence of equality need not reconstruct the value. Rematerialise missing output from trusted inputs; if a historical observation cannot be recovered, report it unavailable. Never reconstruct a prior execution from current files.

### Publication and concurrent work

“Current” means as of an identifiable coherent publication point, not a promise about later edits. Bind worktree, effective configuration, generated inputs and applicable editor overlays to that view. Do not mix latest individual file reads. Two dirty roots at the same commit and an unsaved editor versus disk require separate proofs even if some source facts are shared.

If an edit supersedes the target before publication, suppress the old interactive answer, re-establish surviving parts for the newest coherent target and redirect the remaining demand. If it cannot settle, report **superseded**, identifying the old target and replacement when known. A pinned request may finish on its named view, marked historical when superseded. An existing check keeps its actual attribution; a run reading mixed inputs cannot certify either snapshot.

Share one in-flight computation only for equivalent pure obligations with compatible inputs, interpretation, authority and permitted execution context. If equivalence is known only for a subquestion, join only that part. Validate each subscriber's target and permission at delivery. Cancellation detaches one reader, not the others; stop abandoned work only when no remaining obligation requires it. Do not merge mutable runtimes, credentials, test environments, writes or required side effects on the strength of identical commands.

After rename, deletion, branch switch, watcher loss, crash or unexplained generation gap, stop accepting affected claims. Reconcile all uncertain observations, including directory membership and earlier missing candidates; widen to all relevant roots if scope is unknown. Alternatively recompute on coherent inputs or run the authorized canonical check. Neither a new scan racing writes nor a canonical command without snapshot evidence proves currentness. Withhold unsupported claims and state the reason. Zero stale answers and zero missed required tests remain gates.

### Discriminating examples

For the Sunday edit, the importer may survive while the prediction changes. Shift the test by one line: retain the reason if independently valid, repair its span. Restore Sunday handling: withdraw the Sunday prediction even with identical test ID and imports. Remove the cited call while a second route survives: membership may stand, but the explanation needs a new witness. Rename and restore the module in only one dirty root: reject stale hits and misses there without changing the other root. Create a higher-priority file during a notification gap: unchanged old winner and import text cannot justify reuse.

### Evidence and reversal

- [rustc and Salsa](../research/reuse-red-green.md): validation can outlive values, but eviction can remove the ability to prove equality. [Adapton and self-adjusting computation](../research/reuse-demand.md): deferred repair still pays for tracking; losing invalidation coverage invalidates the reuse right.
- [Skyframe and ThinLTO](../research/reuse-summaries.md): register missing inputs and ask only questions the surviving summary can answer. [Materialised views and differential updates](../research/reuse-views.md): deleting one justification can change an explanation without changing membership; silence is not completion.
- [Coherence and cache-oblivious algorithms](../research/reuse-coherence.md): a shared owner can eliminate individual walks, not the cost of establishing a consistent cut. [Spilling and rematerialisation](../research/reuse-spilling.md): price the recovery chain, not just the last operation.
- [Controlled cost probe](../research/reuse-cost-probe.md): even perfect observation did not make eager refresh uniformly cheaper. This is not a Windows development-loop benchmark. [Measure when reuse costs more than reconstruction](17-reuse-crossover.md) before choosing a mechanism. Reject any shortcut with a counterexample; prefer fresh computation wherever maintaining the proof does not pay. No hash, storage format, graph representation or process lifetime selected.
