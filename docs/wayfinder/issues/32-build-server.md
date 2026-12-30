# Can builds and hot reload reuse the same transform?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 18, 20

## Question

Determine whether integration with a bundler or development server removes a transform, dependency scan or reload.

Build on [Which projects change the winner?](18-workloads.md) · [When do TypeScript, Node and Bun resolve the same import?](20-resolution.md).

## Comparison

Compare the project’s existing warm Vite or esbuild workflow with a cooperating transform on the same edit. Exercise a plugin-generated module, changed environment, CSS or asset import, hot update and production build.

## Acceptance criteria

- [ ] Compare emitted bytes or specified equivalence, source maps, browser-visible state, invalidation scope and reload time. Include startup, plugin execution and fallback work.
- [ ] Preserve the native server and plugin pipeline if state or mappings diverge. A second transform run before an unchanged build counts as extra work.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
