# Can Rust and Oxc remove a measured parse or resolution pass?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 25, 39

## Question

Decide whether a Rust component helps the Blood core enough to justify another toolchain.

Build on [Can a compact summary replace a retained syntax tree?](25-summaries.md) · [Which responsibilities should stay inside Blood?](39-blood-boundary.md).

## Comparison

On a measured parsing cost compare the project’s parser, an Oxc pass beside its allocator and compact facts exported to Blood. Exercise TSX, syntax errors, type-only edges, Unicode spans, conditions and cancellation.

## Acceptance criteria

- [ ] Compare exact spans, authoritative resolution, diagnostics, copies across the boundary, peak lifetime, startup, crash isolation and fallback parsing. Show which parser invocation disappears.
- [ ] Reject dual ownership of large trees, incompatible spans or an unchanged second full parse that erases the benefit. Keep TypeScript semantic checks authoritative.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
