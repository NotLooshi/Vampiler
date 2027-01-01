# Can we avoid repeating package discovery after installation?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 18

## Question

Separate dependency installation from the walks and package reads that later requests repeat.

Build on [Which projects change the winner?](18-workloads.md).

## Comparison

Trace a clean install and two unchanged requests with npm and a linked workspace layout such as pnpm. Use supported project commands. Change a lockfile, workspace link and generated file separately. Include a project with install scripts disabled.

## Acceptance criteria

- [ ] Challenge the [Gush install fingerprint](../research/blood-package-tools.md#which-interface-is-worth-trying) as a discovery hint. Keep the root manifest, lockfile and state marker intact while changing a local dependency or patch. Recheck the affected installed files and charge that cost. Fall back on unreadable inputs. Do not log settings contents.
- [ ] Attribute metadata reads, real paths, post-install effects and launches to package manager, editor and caller. Check the resulting dependency tree against the manager’s own view.
- [ ] Leave installation, scripts and link creation with the package manager. Reuse discovery only when a later walk disappears and a changed link cannot hide an input.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
