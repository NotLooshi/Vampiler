# How far can affected-test suggestions be trusted?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 23, 11

## Question

Bound the difference between useful early advice and a complete test inventory.

Build on [Which dependencies should invalidate each answer?](23-dependency-kinds.md) · [When may Vampiler replace a project operation?](11-authority.md).

## Comparison

Run proposed discovery in shadow mode beside the full project runner. Include a boundary violation, a dynamic import, setup file, generated case, duplicate title, skipped case, changed configuration and a retry.

## Acceptance criteria

- [ ] Adapt [Blood's shared-helper experiment](../research/blood-compiler.md#following-the-evidence) in shadow mode. Change a helper used by two of three tests, retry failures, restore the helper and damage the saved prediction. Compare predicted, replayed and actually executed case identities separately against the full runner on every revision. Reject a replay counted as fresh execution.

- [ ] For each edit record the causal path, uncertainty, false positives, missed failures and independent execution evidence. Compare first explanation with actual downstream failure and final verification.
- [ ] Any missed required case rules out substituting selection for a full check. Even perfect observations leave explicitly requested full commands mandatory.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
