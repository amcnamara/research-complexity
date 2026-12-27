# Information Transport and Machine Lower Bounds

A short description can record everything a computation knows so far. How much time does it take to update that description as the next input bits arrive? Use a machine with a one-way input and one work tape to separate the quantity of stored information from the cost of keeping it usable.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Program map](../README.md)

## Follow-up sprint

[Deterministic continuation and unavoidable work](sprints/deterministic-continuation/SPRINT.md) tests whether a late choice on genuine MCSP inputs forces paid work even when the machine can store a complete copy and postpone its verdict. One supervisor and six researchers, with admissions through hour six and review at hour eight from a separate launch.

## Opening sprint

[What does a machine pay to update compressed information?](sprints/one-tape-time/SPRINT.md)

Run `tape-dec27` pairs one supervisor with eight researchers. New tickets close 6 hours after launch. The team has two more hours to finish existing work and review the evidence. The [research dashboard](https://amcnamara.github.io/research-complexity/#tree) tracks published results.

The target is the Minimum Circuit Size Problem (MCSP) at small thresholds. A published implication would separate P from NP if the time exponent could be kept above one by a fixed amount as the threshold exponent approaches zero. The [circuit program](../hardness-magnification/README.md) asks about gate counts. This team must pay for motion, computation and reuse on a specific machine.

[Candidate calculation](BASELINE.md) · [Reproducible checks](control.py) · [Search record](../2026-12-27-uniformity-transport.md) · [Project goal](../../GOAL.md)
