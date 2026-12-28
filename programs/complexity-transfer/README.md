# Communication Complexity and Proof-to-Circuit Lifting

How much of a proof lower bound survives when one computation can reuse an intermediate result on many inputs? The starting point is a communication game that asks for a violated clause. Its graph can merge histories, just as a Boolean circuit can reuse a gate.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Program map](../README.md)

## Sharing negations

[Lift3](sprints/shared-negation/SPRINT.md) asks whether one fixed polynomial size bound permits a growing saving in NOT gates. The team compares circuits on the same family and counts each physical gate once. The [Lift2 closeout](sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md) records the bounds and their assumptions.

## First follow-up

[Lifting beyond monotone computation](sprints/beyond-monotone/SPRINT.md) asks whether a single shared NOT defeats the lower bound on the order-closed promise. It also tests the external expander comparison and the cost of reducing the alphabet. One supervisor and eight researchers, with admissions through hour six and review at hour eight from a separate launch.

## Opening sprint

[When does a proof lower bound survive shared computation?](sprints/shared-computation/SPRINT.md)

Run `lift-dec27` pairs one supervisor with eight researchers. New tickets close 6 hours after launch. The team has two more hours to finish existing work and review the evidence. The [research dashboard](https://amcnamara.github.io/research-complexity/#tree) tracks published results.

The first target is a lower bound that survives arbitrary reuse for a precisely defined lifted relation. A second test asks what that relation says about a specified monotone separator. Transfer to unrestricted Boolean circuits needs a further argument.

[Candidate calculation](BASELINE.md) · [Reproducible checks](control.py) · [Search record](../2026-12-27-search.md) · [Project goal](../../GOAL.md)
