# Establish the native Blood build boundary

Type: task
Label: wayfinder:task
Status: claimed
Assignee: NotLooshi
Blocked by: 04

## Question

Start from [What can pinned Blood substantiate on native Windows?](04-blood-evidence.md); a release description is not a local build.

Can an approved, pinned Blood toolchain actually compile and run the smallest relevant program on the target Windows host? Recover the original package if available; otherwise use only a disposable probe for the capability the decision needs. Check a known result and a discriminating failure, not just successful compilation.

Record tool provenance, exact revision, commands, host, output and missing capabilities. Keep a failed pin distinct from a working alternative and distinguish native execution from WSL or a cross-build. Obtain authorization before installing anything or changing the pin. This supplies evidence for a boundary decision, not a replacement scaffold.

## Comments

**Claimed for evidence review.** Reconcile the [isolated Windows probe](../../implementation/reference.md#what-the-probes-support) with the original prerequisite below. Check execution, the rejecting control, process cleanup and limitations before deciding what this host proves.

**Next prerequisite after claim — verify the native host against the [pinned Windows requirements](../research/blood-evidence.md#what-upstream-exercised).** The user authorized project/test dependencies and the Blood 0.0.26 probe, not a pin change. Inventory the actual x64 compiler, linker and SDK/UCRT paths and versions, then verify the Windows archive against the recorded digest and locate its bundled store. Record any missing prerequisite as a provisioning gap, not a failed pin. If ready, the [first discriminating check](../research/blood-evidence.md#discriminating-checks-not-run) is native exit 37 plus one executed passing test and a rejecting control before process-control work. Local readiness and execution remain unverified.
