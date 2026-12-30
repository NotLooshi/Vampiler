# Can we reuse type checking across projects and editors?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 20, 22

## Question

Decide whether to keep the project checker, use project references more effectively or cooperate with a native TypeScript implementation.

Build on [When do TypeScript, Node and Bun resolve the same import?](20-resolution.md) · [Can an editor supply answers without another project copy?](22-editor.md).

## Comparison

Compare a pinned project build and its best compatible incremental configuration with a candidate checker. Change an internal body, exported type, declaration file and project boundary. Include a cold build after a warm edit.

## Acceptance criteria

- [ ] Compare diagnostic codes, spans, emitted declarations, build metadata, output writes and status. Record duplicated semantic state against the running editor.
- [ ] Keep the canonical checker on any unexplained difference. Faster diagnostics alone cannot replace a required build or establish output equivalence.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
