# Which measured cost should disappear first?

Type: grilling
Label: wayfinder:grilling
Status: open
Blocked by: 07, 08

## Question

Compare [Capture one real development loop from checkout to idle](08-real-trace.md) against [What makes a finding safe to share?](07-safe-answer.md).

Given the real trace, which component limits time to the first usable finding, and which dominates total memory-time? For each significant cost, who owns it, how often is it paid, when does it die, and what proof would let us skip it? Separate minimum input observations, bytes and serial work from host best cases and deployable measurements.

Should the first comparison eliminate a request, launch, traversal, copy, retained object or queue delay, or improve existing tool configuration instead? Set numerical acceptance and reversal criteria from the baseline, including tails, final completion, equivalent work, pressure and idle cost. What result would make a new engine unjustified?
