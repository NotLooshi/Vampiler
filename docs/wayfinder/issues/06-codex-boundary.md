# Where can concurrent Codex requests actually meet?

Type: research
Label: wayfinder:research
Status: resolved
Assignee: NotLooshi

## Question

For the observed codex-cli 0.174.0, what public source or documentation establishes the lifetime and scope of shell commands, background terminals and MCP helpers? Which work across sessions can an explicitly invoked local CLI control, merely observe, or not access at all?

Distinguish the observed CLI version from other releases, the app and unmerged proposals. Identify a no-extra-service comparison, cancellation and permission boundaries, and a check that would show whether an adapter removes a launch or merely adds one. No inspection of private configuration, sessions or credentials.

## Answer

[Where concurrent Codex requests can meet](../research/codex-boundary.md) traces the matching 0.174.0 tag. Background terminals belong to the session. Compatible loaded chats can share a local stdio MCP connection in one host pool, not necessarily checker work. An invoked CLI controls its own work, not its caller or other sessions. Actual Windows host sharing, process cleanup and launch savings remain unmeasured; compare direct checks with shell and MCP paths under equal permissions.
