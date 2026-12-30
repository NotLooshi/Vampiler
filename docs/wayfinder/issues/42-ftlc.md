# Can generated native queries repay their compilation cost?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 09, 39

## Question

Determine whether FTLC has a useful role for an eligible stable C or C++ kernel after avoidable work is removed.

Build on [Which measured cost should disappear first?](09-first-cost.md) · [Which responsibilities should stay inside Blood?](39-blood-boundary.md).

## Comparison

Select one measured repeated query. Confirm target and calling compatibility using controlled inputs. Compare a compact index and warm native query with a conventional compiled helper and an FTLC candidate. Include an input revision that invalidates the artifact.

## Acceptance criteria

- [ ] Report generation, compiler startup, build, load, execution, memory, invalidation and cleanup. Calculate valid uses to break even when the per-use saving is positive. Compare with observed uses before replacement.
- [ ] Reject incompatible output or ABI, untrusted generated input and insufficient reuse. If the compiler is unavailable, report the gap without substituting another result.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
