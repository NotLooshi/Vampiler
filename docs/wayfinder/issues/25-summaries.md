# Can a compact summary replace a retained syntax tree?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 23, 17

## Question

Determine the smallest representation needed for importers, boundary violations and an explained test prediction.

Build on [Which dependencies should invalidate each answer?](23-dependency-kinds.md) · [Measure when reuse costs more than reconstruction](17-reuse-crossover.md).

## Comparison

Compare a fresh parse per consumer, a streamed summary and a retained tree. Ask for the three reports separately and together. Add a span-only edit and an unexpected follow-up requiring source detail.

## Acceptance criteria

- [ ] Compare [tsb-style request extraction](../research/blood-typescript-tools.md) on editor bytes against fresh TypeScript results for aliases, type imports and re-exports. Distinguish a missing session file from a known file with zero edges. Force fresh resolution after a package export changes. Reject any savings that depend on dropping required locations or persisting another project graph.
- [ ] Measure bytes read, copied, retained and rebuilt per consumer. Include source maps, diagnostics and fallback parsing. Compare every location and reason with independent source inspection.
- [ ] Discard the tree after its last required use if rematerialization wins. Reject summaries that lose location precision or keep a second full representation alive.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
