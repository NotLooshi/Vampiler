# Would a combined compiler pipeline remove a real stage?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 30, 31, 32, 40

## Question

Choose the narrowest useful degree of integration for an identified workload.

Build on [Can we reuse type checking across projects and editors?](30-type-checking.md) · [Can lint and format checks share source processing?](31-lint-format.md) · [Can builds and hot reload reuse the same transform?](32-build-server.md) · [Can Rust and Oxc remove a measured parse or resolution pass?](40-oxc.md).

## Comparison

Compare a thin coordinator, shared facts and a fused compatible pass at the same state lifetime. Trace an edit through diagnostics, transform, source map and output. Force one unsupported plugin path.

## Acceptance criteria

- [ ] Identify each eliminated intermediate, read and allocation. Account for canonical work that still runs, setup, lifetime, fallback and every emitted difference. Compare interactive and clean build paths separately.
- [ ] Adopt only the smallest proven subset. Stop at coordination if a shared representation imposes extra scans, semantic drift or longer lifetimes.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
