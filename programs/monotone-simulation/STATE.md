# Conditional upper bounds at opening

The [shared comparison](../negation-bounds.md) fixes all conventions. The target size assumption is hypothetical. No unconditional ordinary circuit upper bound for either NP-complete family is supplied.

| Input | Supported use | Boundary |
|---|---|---|
| [Kardeş `5](https://arxiv.org/pdf/2612.00464v1#page=10) | For each fixed saving, an increasing family in P/poly has polynomial size at that saving for all large lengths | A polynomial whose degree grows with the saving gives no single polynomial at a growing saving |
| [Central intervals](../../metrics/2026-12-25-circuits/central-bands.md) | A common monotone extension on a growing band, with the required padding closure, implies a growing saving | The sparse hardness premise caps a universal guarantee at logarithmic width |
| [Rank and width](../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md) | Check the role of padding and the exact quantifier on the coefficient of log width | A family-specific premise need not cover ignored coordinates |
| [Fifth-hour report](../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-hour-05.md) | Compare the proposed literal criterion with subsequent reviews | Check whether a probabilistic statement actually implies an exact circuit in the required model |
| [Shared gate tables](../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/result.md) | A test of local compatibility under reuse | Check the charge for the original guard and later corrections before importing a bound |

For K3 even a universal logarithmic band would yield a saving of roughly $\log\log n$ via the cited translation. The opening lower witness loses roughly twice that amount. Narrowing the difference would be meaningful, with a further gap still to close.
