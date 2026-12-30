# What does a ready answer cost between questions?

**Inference for Wayfinder:** Compare maintaining a finding through every intervening edit with deriving the requested finding from current evidence when asked. The alternative to maintaining every answer may be finding **one** valid explanation, not rebuilding the entire view.

## Deletions distinguish membership from evidence

[Gupta, Mumick & Subrahmanian, *Maintaining Views Incrementally*, SIGMOD 1993, Example 1.1 and §§4, 7](https://kirusa.com/inderpal/papers/sigmod93PubViewMaint930322.pdf#page=2) give two routes to the same derived pair. Removing one route changes its support count from two to one, not its set membership. Their nonrecursive counting algorithm stores counts, not the derivations. For recursive set views their Delete and Rederive algorithm first removes a **superset** of the affected facts, then recovers those still derivable and processes insertions. A small final change can conceal substantial work.

**Inference:** If two calls justified recommending the Friday test and the cited call disappears, a positive count may still justify membership but cannot identify the surviving call. Charge for finding a new witness even when the recommendation never changes. Conversely, a single current witness can justify inclusion without counting all routes.

## Absence needs both scope and completion

[Gupta et al., §6.1, Example 6.1 and Lemma 6.1](https://kirusa.com/inderpal/papers/sigmod93PubViewMaint930322.pdf#page=7) treat safe, stratified negation: positive terms bind the candidates, and the negated relation is evaluated first. For a fixed candidate, the first matching blocker retracts an absence-based answer; deleting the last restores it. Going from two blockers to one does neither. **Inference:** Forgetting a blocker is not deleting it from the source. An empty lookup after eviction cannot establish that no higher-priority match exists.

[McSherry et al., *Differential Dataflow*, CIDR 2013, §§3.1–3.3, eqs. 1–3](https://www.microsoft.com/en-us/research/wp-content/uploads/2013/01/differentialdataflow.pdf#page=3) reconstruct a collection at logical time `t` by summing signed differences at times `s ≤ t`. Input revision and loop iteration can vary independently. A replacement can retract the old fact and insert the new at the same logical time; arrival order is not a sequence of finished answers.

[McSherry et al., *Shared Arrangements*, PVLDB 13(10), 2020, §§3.1, 3.3, 4.1](https://vldb.org/pvldb/vol13/p1793-mcsherry.pdf#page=4) distinguish updates from progress. Future messages at an input must have times at or beyond some member of its frontier. Thus `t` is complete there when **no** frontier member is `≤ t`. An empty completed batch conveys information that silence does not. **Inference:** A replacement arriving in two pieces can briefly look like zero blockers. For a final negative result, require completion through the same revision across the relevant inputs and derived work, not just the most recent value from each. Progress cannot cover an unobserved source.

## What moves off the query path

[Shared Arrangements, §§4.1–4.3](https://vldb.org/pvldb/vol13/p1793-mcsherry.pdf#page=6) charges the producer for buffering, indexing and merging updates. Sharing avoids duplicate indexes for compatible readers, not the first index. Input progress says which updates are complete; reader frontiers say which historical distinctions may be lost. One lagging reader can prevent coalescing otherwise obsolete differences. When all readers release the trace, the operator stops maintaining it but can still produce batches.

Two counterexamples to assuming maintenance wins: [Gupta et al., §1](https://kirusa.com/inderpal/papers/sigmod93PubViewMaint930322.pdf#page=1) point out that emptying a required relation can make recomputation immediately empty, cheaper than enumerating removals. [Differential Dataflow, §3.4, Algorithm 1](https://www.microsoft.com/en-us/research/wp-content/uploads/2013/01/differentialdataflow.pdf#page=5) shows a general operator can retain indexed input histories **and** reconstruct the whole collection to evaluate an arbitrary function.

**Inference:** Count initial construction, edits even when nobody asks, temporary and retained bytes over time, compaction, catch-up and explanation repair against work actually avoided on later questions. A fast lookup alone cannot justify those costs. With no subsequent reader, there is no query saving to credit.
