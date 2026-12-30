# What would justify a supported release beyond the first fixture?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 35, 44, 45

## Question

Decide whether a new user can reproduce the benefit, recover and return to the original workflow on every claimed target.

Build on [When should CI reuse tasks instead of recomputing facts?](35-ci.md) · [Which configurations can we promise to support?](44-support.md) · [Can a developer explain a slow result without exposing their project?](45-diagnostics.md).

## Comparison

Have a reviewer follow the documented build from a clean checkout, verify provenance, install, inspect baseline cost, edit, run checks, handle failure, upgrade, bypass and remove. Repeat in CI for each proposed supported row.

## Acceptance criteria

- [ ] Produce a release decision with reproducible build inputs, third-party notices, artifact checks, supported matrix, regression evidence, sanitized diagnostics, rollback instructions and the largest remaining cost. Require [local review](../../implementation/issues/V18.md) for the first local candidate. Additionally require [live validation](../../implementation/issues/V20.md) for any cross-session claim.
- [ ] Block a release with unexplained effects, unavailable rollback or unverified promised behavior. Narrow the claims to supported rows. A review grants no publication or deployment authority.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
