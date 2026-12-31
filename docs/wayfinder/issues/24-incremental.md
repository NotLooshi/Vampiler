# When can propagation stop after an edit?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 23

## Question

Find where checking an unchanged result saves downstream work without losing the reason it remains true.

Build on [Which dependencies should invalidate each answer?](23-dependency-kinds.md).

## Comparison

Compare fresh evaluation, eager invalidation and demand-driven validation on a leaf edit, an API change, high fan-out and a burst with no readers. Change an input path while keeping the visible answer equal.

## Acceptance criteria

- [ ] Apply [Blood's separate checks for each output](../research/blood-compiler.md#following-the-evidence) to the Sunday edit. Keep import candidates only if their reads still hold. Change a function body, then add a nearer resolver candidate. Compare the explanation and exact locations against fresh resolution after each edit. An unrecorded input makes the answer usable for this run only.

- [ ] Record observed reads, recomputations, metadata bytes, first delivery and later demand after eviction. Change the replacement dependency again to test whether the explanation was refreshed.
- [ ] Keep fresh work for classes where proof costs more. Reject any stale explanation or result even when the first returned value happened to match.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
