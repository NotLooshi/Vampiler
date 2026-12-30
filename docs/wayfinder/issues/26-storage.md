# Do persistent generations beat rebuilding under churn?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 13, 24, 25

## Question

Test persistent storage only for facts with demonstrated reuse across requests.

Build on [When should reusable state stop existing?](13-lifetime.md) · [When can propagation stop after an edit?](24-incremental.md) · [Can a compact summary replace a retained syntax tree?](25-summaries.md).

## Comparison

Compare a rebuild with immutable generations, packed base plus updates and shared read-only pages. Hold an old reader during compaction, interrupt a write and reopen corrupted or incompatible data.

## Acceptance criteria

- [ ] Measure file size, page residency, dirty pages, temporary peaks, stale reader lifetimes, reclaim and time to first fresh answer after restart. Check behavior with a second workspace.
- [ ] Prefer no persistent storage without a measured crossover. Reject partial publication, a stale generation or recovery that requires trusting damaged records.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
