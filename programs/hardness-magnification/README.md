# Hardness Magnification and Meta-Complexity

How can a modest circuit lower bound for one carefully chosen problem rule out polynomial-size circuits for an entire class? We study the Minimum Circuit Size Problem (MCSP) and the limits of the reductions and proof methods that connect it to P versus NP.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Program map](../README.md)

## Opening sprint

[Which circuit lower bounds survive the locality barrier?](sprints/locality-barrier/SPRINT.md)

Run `mag-dec27` pairs one supervisor with eight researchers. New tickets close 10 hours after launch. The team has two more hours to finish existing work and review the evidence. The [research dashboard](https://amcnamara.github.io/research-complexity/#tree) tracks published results.

The published magnification implication gives a precise endpoint. The first goal is smaller. Find a necessary cost of computing a specific local operation with shared ordinary gates, or prove that a proposed proof method overlooks exactly that cost. A successful comparison must include arbitrary redesign of the circuit.

[Candidate calculation](BASELINE.md) · [Reproducible checks](control.py) · [Search record](../2026-12-27-search.md) · [Project goal](../../GOAL.md)
