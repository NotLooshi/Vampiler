# Can SingleFlight share one lookup without coupling cancellations?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 10, 14, 21

## Question

Blood's [SingleFlight](https://github.com/anomalyco/blood/blob/5e39bf1df33b6f948a10ad29dc8060682bf0233d/std/sync/flight.blood#L1-L22) joins overlapping calls. Cancelling a caller can leave the work running. Can we use it for one pure import lookup with independent subscribers?

Build on [Establish the native Blood build boundary](10-blood-build.md), [Which work may overlap, wait or be cancelled?](14-contention.md) and [Can two dirty worktrees share a read safely?](21-workspace-views.md).

## Comparison

Compare two independent reads with two overlapping requests in one disposable Blood process. Hold the first read until the second joins. Count actual reader starts and compare each delivered location with fresh resolution. Keep original verification commands independent.

## Acceptance criteria

- [ ] Require one read for a compatible pair and fresh work after completion. Vary dirty bytes, access rights and resolver settings separately. Never deliver one caller's restricted result to another.
- [ ] Cancel the leader, a waiter, then both in separate runs. Verify surviving delivery, bounded cleanup after the last departure and no stale publication. Compare returning an error with raising one. Count retries and bound recursive same-key waits.
- [ ] Compare first feedback, completion, peak and idle bytes and leftover handles with independent reads. Fall back to separate reads if isolation, cleanup or savings fail. Follow the [evidence checklist](../README.md#evidence-checklist).

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
