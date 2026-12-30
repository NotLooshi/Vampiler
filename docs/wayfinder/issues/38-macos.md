# Can macOS meet the same correctness and recovery contract?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 05, 18

## Question

Define a separately supportable macOS target and document the limits of comparing it to Windows.

Build on [How can Windows account for the whole tool family?](05-windows-accounting.md) · [Which projects change the winner?](18-workloads.md).

## Comparison

Use an available native target with pinned tools. Check the toolchain before replay. Exercise case sensitivity, Unicode paths, event loss, a process tree under cancellation, memory compression and idle.

## Acceptance criteria

- [ ] Compare diagnostic locations, outputs, process ownership, physical footprint and responsiveness. Record CPU architecture, OS, filesystem, sampler limits and a clean install and removal check.
- [ ] Report missing hardware or toolchain as unverified. Do not infer macOS support from Linux or a successful cross-compile.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
