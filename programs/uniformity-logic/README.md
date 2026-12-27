# Uniformity, Logic and Computational Self-Reference

Can the cost of using one checker for every program expose an obstruction that disappears when each program gets its own implementation? Start with an order-dependent algorithm on labelled finite structures. Ask for a single test of whether any structure up to a given size can receive different answers under two orders.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Program map](../README.md)

## Follow-up on E versus NE

[Can one graph size distinguish E from NE?](sprints/exact-balance/SPRINT.md) proposes a separate 12-hour window with ten researchers. The first independent review concerns one fixed complete sentence. The main objective is to decide existence at a prescribed size without reconstructing a witness. [Literature](sprints/exact-balance/LITERATURE.md) · [Search record](sprints/exact-balance/SEARCH.md) · [Tests](sprints/exact-balance/CONTROL.md)

## Opening sprint

[How hard is it to certify independence from the input order?](sprints/bounded-invariance/SPRINT.md)

Run `logic-dec27` pairs one supervisor with eight researchers. New tickets close 10 hours after launch. The team has two more hours to finish existing work and review the evidence. The [research dashboard](https://amcnamara.github.io/research-complexity/#tree) tracks published results.

The link to P versus NP goes through p-optimal propositional proof systems. Chen and Flum identify a particular bounded-order semantics whose efficient model checking is equivalent to their existence. Proving failure in that setting would separate P from NP. The proof register tracks exactly which restrictions preserve the implication.

A [second candidate](TWO-HEADS.md) tests how close two reading heads can stay while checking a computation history. Its [small-instance tests](heads.py) cover the search and size calculation. This candidate needs separate review.

[Candidate calculation](BASELINE.md) · [Reproducible checks](control.py) · [Search record](../2026-12-27-uniformity-transport.md) · [Project goal](../../GOAL.md)
