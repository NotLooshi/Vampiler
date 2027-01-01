# When do TypeScript, Node and Bun resolve the same import?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 02, 19

## Question

Decide which resolution facts a reader may share across tools or workspace boundaries.

Build on [Can a warm TypeScript project answer without a second index?](02-warm-owner.md) · [Can we avoid repeating package discovery after installation?](19-checkout.md).

## Comparison

Pin each resolver. Exercise conditional exports, type-only edges, ESM versus CommonJS, aliases, symlinks, generated targets and a missing earlier candidate that appears later. Include a module cycle and equal specifiers from different directories.

## Acceptance criteria

- [ ] Reproduce the [same-listing control](../research/blood-package-tools.md#local-counterexamples). Toggle only the installed package's export target and restore it. Require the current target from each resolver even if the package name, version and listing stay equal.
- [ ] For every caller record ordered probes, misses, configuration, package identity and selected target. Compare separately with fresh type, build and runtime answers using controlled inert fixtures.
- [ ] Keep separate answers where consumers disagree. Treat an unobserved dynamic edge as unknown. Reject reuse that returns the right path under the wrong conditions.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
