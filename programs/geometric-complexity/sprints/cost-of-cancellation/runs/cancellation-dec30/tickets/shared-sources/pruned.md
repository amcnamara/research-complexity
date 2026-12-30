# When the receiving ties must be indispensable

This combines [the first receiver count (27)](receiver.md) with the pruning convention in [two-price linkage](../path-overlap/paths.md) at `d595ed4ce80757cff5f9c23e3901fcc1180b1510`. A term for fixed ties is necessary even on the full target. It can account for the entire bound.

## Charge after an arbitrary valid pruning

At a price of order $`u`$ use the true ambient directional graph. Fix some tied comparisons to either slot, retaining a set $`U_u`$ of free ties. Require the resulting scalar to equal the true support of the entire winning face on **all ambient directions**. Among such choices one may take a minimum by inclusion. Then fixing either slot of any remaining free tie fails on some open set of directions. The claim below holds even without minimality. This is a statement of functional equality, not a claim that the internal words after such pruning are incident in the original graph.

Count fixed labels with nonzero total post-maximum transfer to some free tied gap, resolving the free ties arbitrarily. Divide them into $`E_u`$ originally strict labels and $`Y_u`$ originally tied labels now fixed. As in (29), each has a fixed first receiver with a resolution-independent coefficient. On the same order family $`F`$ as in (27), for **any** such pruning, even chosen separately per order,

```math
                  \sum_{u\in F}2^{-|E_u|-|Y_u|}
                            \ \le\ 2^a\binom Gd.                         \qquad (31)
```

Indeed the free gap rows still annihilate $`W_u`$ since the directional word uses only slots compatible at the center, on the common weight patch. The genuine gradient differences still lie in the span of the free rows. On their common kernel the pruned computation returns a linear reading on each direction and its negative. Since its output is the entire face support, all winners must agree there. This proves the projected rank condition independently of the pruned internal resolutions.

Now use the two matrix identities (29) with $`U_u`$ replacing the full tied set. The other bits include the true strict choices and the selected slots of all fixed ties. A formal word agreeing on $`E_u\cup Y_u`$ preserves the free rows for the corresponding free resolution. Count exactly as in (27). There is **no separate cost for the locations** of the fixed ties or for the bits of those with zero total transfer. In particular at the sizes of (30), the same leading count holds for suppliers of indispensable free ties, paid as the union $`E_u\cup Y_u`$. In the common subgraph of (24) any matched choice of prunings gives identical charges across all ordered splits after transport, by the same argument as (19).

## Why the second term cannot be dropped

Use the graph of [equation (26)](bypass.md) at any tested center. At this center $`r=0`$. The following pruning preserves the entire directional scalar.

* In every group fix the cap to $`z`$. It ties at the center.
* If the old maximum was strict, fix the tied comparison giving $`z`$ to the branch of the old winner. That branch ties between its own slot and $`p-r`$. Fix it to its own slot. The losing branch is now irrelevant.
* If the old maximum was tied, fix both $`v_i`$ to their own input slots, which are winning slots there. Keep just the comparison giving $`z`$ free in this group. Its two inputs now give exactly the old slot derivatives.
* Fix unused ties arbitrarily. No path from the radius or from any $`p`$ reaches any retained gap.

This is precisely the old directional graph by induction. All comparisons that remain strictly fixed from the actual center, including losing branches and any strict radius tests, are disconnected from the surviving free gaps in this pruned computation. The routing of every selected strict winner now passes through comparisons that **tied** at the center and were fixed in the pruning. Thus $`E_u`$ is empty. Continue fixing remaining ties while preserving the entire directional scalar until the free set is inclusion-minimal. The disconnected labels cannot acquire new paths under further slot fixes. Still $`E_u`$ is empty. Every free receiver is now indispensable in this derivative.

Consequently if a polynomial all-price expression exists, a constant-factor equivalent one admits prunings with $`E_u=\varnothing`$ simultaneously at every order, with (30) paid entirely by $`Y_u`$ on typical orders. Even the old slot-fix failures in the unpruned graph can be preserved by the cap. This disproves the proposed removal of the fixed-tie charge for **arbitrary valid prunings of supplied expressions** whenever that would require positive strict counts there. The obstruction uses redundancy. It leaves open a bound on the *best* pruning, minimizing the fixed-tie cost in a globally minimum graph.

This is a hand deduction using the same two finite-sum implications and subcube inequality checked for (27). The directional argument and the explicit pruning are outside that Lean coverage.
