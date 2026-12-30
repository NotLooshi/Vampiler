# Can a warm TypeScript project answer without a second index?

Type: research
Label: wayfinder:research
Status: resolved
Assignee: NotLooshi

## Question

What can an existing TypeScript language service or server expose to a separate requester about direct importers, source spans, resolution and diagnostics? Distinguish supported protocol, in-process API and internal state. Can the requester establish the project, versions, dirty buffers and completeness of the answer without creating another program?

Use versioned upstream sources. Contrast a body edit with creating a previously missing module. Identify the cheapest reusable fact, where the no-copy proposal breaks, and a falsifiable check against the project’s own tool. Do not assume an editor grants access to its live service.

## Answer

[What a warm TypeScript owner can answer](../research/warm-owner.md) — TypeScript 5.9.3 can return candidate file-reference spans and file diagnostics. A cooperating host can bind evidence to its buffers and inspect an existing program; ordinary replies certify neither the snapshot nor complete inverse imports. Test a newly created module against the project's own resolver with the importer unchanged and an unsaved overlay.
