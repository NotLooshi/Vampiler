# Which work may overlap, wait or be cancelled?

Type: grilling
Label: wayfinder:grilling
Status: open
Blocked by: 09, 11

## Question

Hold the budgets from [Which measured cost should disappear first?](09-first-cost.md) and the authority boundary from [When may Vampiler replace a project operation?](11-authority.md) constant.

When an editor, several agents and a heavy test run compete, which requests may join a pure computation, which must retain independent execution and which can yield capacity? How should the last interested reader, a cancelled subscriber, a writer with outputs and an unrelated worktree differ?

Compare no coordination, admission alone and shared execution under equal budgets. Specify the user-visible response to pressure and starvation, the effect on nested workers, and evidence for responsiveness, fairness, final completion and orphan cleanup. Do not fix worker counts before the comparison.
