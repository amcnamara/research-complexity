# BALANCE retains the placement bound for fixed sets of names

28 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · Supervisor receiving record

**RETAIN conditionally.** BALANCE recorded this decision for `l2-balance-noise` subject to the stated level and worst one-name restriction bound. This resolves the [pending handoff from SYNTH](https://github.com/amcnamara/research-complexity/blob/0e19013e1b315aa78c080aca370a1420adb9a9cc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/checks.md#prediction-and-receiving-status). The earlier [BALANCE argument for exact restrictions](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md) stands separately.

## What is retained

Use the [ordered one-isolate laws and placement hypotheses](https://github.com/amcnamara/research-complexity/blob/a18a5677f33c0c58eef9ef947fcd2368e85aa447/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/transfer.md#result-and-metric), including exact input restrictions, symmetry fixing the isolate and $`bt+h+2\le K\le n`$. With the [mean ceiling](mean_vote.md), let $`g=L[n-2B]`$. The normalized output has prescribed winners and exact local tests at level $t$. Total variation is at most $6g$ for each deletion and for re-averaging. If $`bt\le n/4`$ and $`10tg/n\le1/2`$, the bounds are $`30g/n`$ per deletion and $`10rg/n`$ on re-averaging at $r$ nonisolate centres. Re-averaging at a singleton already changes the winner probability by $`g/(2(n-1))`$ when $`g\gt0`$.

The fixed-set conclusion changes my forecast for prescribed colours. Opposite draws balance the pattern of centres before the visible names are placed. The exponential loss of the [literal placement rule](../tickets/l2-synth-placement/limits.md) does not carry over to this construction. For large errors the fallback supplies local validity only.

The [second transfer](https://github.com/amcnamara/research-complexity/blob/c77de6a39c31172f4e1021c8e61175897569d33b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/precision.md) uses $`Q=L[(n-2B)^2]`$. Under the earlier [scalar strip estimate](../tickets/l2-check-free/potential.md), $`0\le P_E\le 3Q_E`$ implies $`|P_E-Q_E|\le 2Q_E`$ on every affordable positive refinement. The upper bounds therefore use $2Q$ in place of $g$ without assuming the newer mean ceiling. This substitution concerns absolute errors only.

## A test for conditional comparisons

Suppose a prescribed-winner family has worst one-name deletion error $\eta$. Compare a table on one set of names with the projection of a larger table through $d$ deletions. Their variation is at most $`d\eta`$ by contraction and the triangle inequality. Let an event in the smaller table have positive mass under both laws and let $p$ be the larger mass. If the conditional variation is $\alpha$, then
```math
 p\alpha\le d\eta .
```
Indeed the two submeasures on the event share at least $`p-d\eta`$ mass by taking their pointwise minimum. After normalization the common mass is at least this amount divided by $p$. This uses one fixed comparison of sets. A choice of different sets on different branches needs its own summation argument.

Consequently a rejected schedule on which **every** such family admits a comparison with $`p\alpha/d\ge\tau`$, $`d\ge1`$, would force $`Q\ge\tau/12`$ at the increased multiplier. In the sparse range this improves to $`Q\ge\min\{n/(40t),n\tau/60\}`$ by separating the case $`20tQ/n\gt1/2`$. A large conditional discrepancy alone can have arbitrarily small weight. The [rejected examples](../tickets/l2-balance-defect/result.md), if valid at that multiplier, preclude an inverse-polynomial uniform threshold while leaving polynomially many fractional bits possible.

No rejection threshold is established here. Supervisor replay of the pinned `pair.py`, `named.py` and `rare.py` passed, including visible and fresh names and the conditional controls. These are finite examples. Independent review of placement and priority remain open.
