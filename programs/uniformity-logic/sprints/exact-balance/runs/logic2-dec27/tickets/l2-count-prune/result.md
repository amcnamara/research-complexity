# A single exponential list under approximate deletion

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof · [controls and prior work](checks.md)

**Yes, including the top level.** For the unchanged [fixed-winner universal scans](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/result.md#bounds-and-hypotheses), take
```math
 s=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad
 A\log_2 n\le k\le\min(n,C(j+1)).
```
The constants $A,C$ are fixed and positive. Keep the sole isolate one, the first half as the prescribed winners, simultaneous extension of the named closed induced balls at radius $`R=10c(W+5)`$, all rim edges and the exact local tests of the joint row preorder. There is no inventory. Use normalized nonnegative tables invariant under class permutations. For **each** prescribed set and **each** deleted query, the projected law of all retained readings and comparisons must be within total variation $`\epsilon`$ of its specified table.

Set
```math
 \begin{aligned}
 h&=\lceil\log_2(k+2)\rceil,\qquad r=h\lceil\log_2(h+1)\rceil,\\[0pt]
 L&=100(2(R+c)+1)(r+1),\qquad \Gamma=n^{10L}.
 \end{aligned}
```
One can enumerate a deletion-closed list independent of the input tables and tolerance in $`2^{O_R(k)}\mathrm{poly}(n)`$ bit time on unary input, with at most $`2^{O_R(k)}`$ orbits. For every allowed family and every set $S$ of up to $k$ names the mass $`\delta_S`$ off the list satisfies
```math
 \delta_S\le \min(1,\Gamma\epsilon),\qquad
 \log_2\Gamma
 =O_R\big(\log(n+2)\log(k+2)\log\log(k+4)\big).
```
In particular the proposed $`O(k\log n+\log^2 n)`$ logarithmic budget suffices. The mass estimate itself does not require symmetry. Bounded exceptional levels use the full list.

After normalizing on the list, the change on $S$ has variation $`\delta_S`$. Deleting one name from $T$ leaves error at most $`\min(1,\epsilon+\delta_T)`$. This includes an added centre that was already visible and all comparison insertions. The retained list supports exact computation of these costs from the retained invariant coordinates with the bit accounting in [the transfer proof](transfer.md). There is no claim of repairing the resulting approximate equations to exact ones.

## Why it works

1. [Sort only short paths](paths.md). The signed slot count controls local faults before any conditioning on rare tuples. Compare the mass on all named paths before and after a perpendicular swap. The retained source recovers the discarded intermediate name. This makes the projections for different old choices disjoint on the new vector. Consequently each swap adds error once. Two rounds of extensions on restrictions of at most $L$ names suffice, even when the original observation uses all $k$ places.
2. [Count local growth](growth.md#one-displacement-from-two-overlapping-balls). Join centres sharing a visible name. A walk between their owners with one possible missing degree still has a readable half of every hub connection. It gives a bounded offset per chosen edge. For two destinations at the same offset and slot, just the two paths fit the short test. Zero displacement forces a common endpoint. Thus this overlap graph has quadratic growth through radius $r$. The converse about nonzero returns, used in [the earlier list](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/support.md), is unnecessary.
3. [Encode the whole reading](growth.md#encoding-the-overlap-graph). Cut at most $`O_R(k/\log(k+2))`$ top edges, then recurse inside the parts at decreasing scales. Store all coincidences on overlap edges and recover short rank changes using the two arcs in the original order. Long changes are few enough to store directly. This costs linear bits and requires no common choice of extensions of different short paths.
4. [Price each deletion](transfer.md#counting-the-parent-events-for-a-specified-name). Split the parent multiplicities by the automorphism orbits of possible visible positions of the additional name, with a separate fresh case. Take absolute differences before summing these cases. Deletion closure ensures no omitted parent has a listed extension.

## Limit of the estimate

The [matching perturbation](adverse.md) forces amplification at least $`(1-o(1))n/(4bk)`$ for $`b=3\cdot2^R-2`$ along large accepting schedules. A family of local templates has factorially many top orbits. Dropping a query differs from fresh sampling only by excluding one label among the visible noncentres. Mixing with honest laws makes the tolerance arbitrarily small. The same effect holds on the fixed two-state wait, whose accepted sides are the odd ones.

The upper and lower factors are separated. This is a cost and mass estimate for explicit lists under approximate restriction. It decides neither existence on the complete instance nor the complexity of recognizing sizes by other representations. Independent review and priority remain open.
