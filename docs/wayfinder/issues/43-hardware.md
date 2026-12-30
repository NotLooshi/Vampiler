# Do allocation, data layout or CPU-specific paths still matter?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 09, 25

## Question

Identify a residual bottleneck after reducing unnecessary work and data movement.

Build on [Which measured cost should disappear first?](09-first-cost.md) · [Can a compact summary replace a retained syntax tree?](25-summaries.md).

## Comparison

Measure one hot operation against host bandwidth and latency. Compare portable scalar code with one change at a time, such as packed layout, shorter allocation lifetime, allocator choice or vectorization. Include small inputs and an unsupported CPU.

## Acceptance criteria

- [ ] Record alignment, allocations, bytes moved, cache and paging effects, allocator retention, dispatch overhead, output parity and whole-request contribution. Validate the portable fallback.
- [ ] Reject a microbenchmark win that disappears in the full workflow or makes supported hardware unsafe. Do not require a faster CPU for a speculative path.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
