# Can a lighter launcher remove runtime startup costs?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 18, 19

## Question

Determine when a Node helper, Bun helper or precompiled entry point reduces startup without changing project behavior.

Build on [Which projects change the winner?](18-workloads.md) · [Can we avoid repeating package discovery after installation?](19-checkout.md).

## Comparison

Compare project-native execution with warm workers and eligible precompiled helpers. Include ESM, dynamic loading, an approved native addon, environment changes and worker restart. Separate package-script behavior from helper behavior.

## Acceptance criteria

- [ ] Compare output, exit, side effects and runtime-specific failures. Attribute launch time, module compilation, shared code, private heaps, external buffers and rebuild costs.
- [ ] Keep the project’s declared runtime wherever behavior diverges. Replace a launcher only when it actually removes startup work after recovery and maintenance.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
