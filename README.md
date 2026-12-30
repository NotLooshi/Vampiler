# Vampiler

**Drains your Blood, not your RAM.**

Vampiler aims to be a local-first development engine written in Blood. When an editor and several agents ask about the same JavaScript or TypeScript edit, how close can they get to doing the necessary work once?

**Stage: architecture research.** No shipping engine, speedup claim or licence decision. Vertical integration is a goal, not a commitment to replace existing tools. Nothing earns permanent residency: remembering a fact must cost less than forgetting it, including the cost of proving it still applies.

## Roadmap and evidence

- [Architecture map](docs/wayfinder/map.md) and [decision records](docs/wayfinder/issues/) track accepted answers, alternatives and dependencies. Start with the [glossary](GLOSSARY.md) and [safe reuse rules](docs/wayfinder/issues/07-safe-answer.md).
- [Capture one real development loop from checkout to idle](docs/wayfinder/issues/08-real-trace.md) measures the [Sunday regression](docs/wayfinder/issues/01-first-edit.md). An explained test suggestion, a verified failure and full completion are distinct outcomes.
- [First Windows observations](bench/windows-sunday.md) and [reproduction steps](bench/README.md): deterministic local consumers, a failing clean baseline and a reversible Sunday regression. No live Codex comparison yet.
- [Research and primary sources](docs/wayfinder/research/) separate [theoretical bounds](docs/wayfinder/research/reuse-bounds.md) from a [controlled experiment](docs/wayfinder/research/reuse-cost-probe.md). The [original brief](Vampiler-Codex-Megaprompt.md) contains proposals and reported synthetic results, not production capabilities.
- Next: establish the first removable cost and native Blood feasibility, then decide authority, ownership, lifetime and concurrency before the [reversible build handoff](docs/wayfinder/issues/16-handoff.md).
