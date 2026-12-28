# Moving the two exchanged joins beyond the requested balls

Independent CHECK of the [named laws](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/laws.md) for the [two orders](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/layouts.md) at `d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42`. I get the same probability law by an explicit involution on the placements of names. This verifies the step where individual answers can reveal other requested names.

## What must remain unchanged

Use the notation of the parent. Row indices are $`0,\ldots,s-1`$. Whole follows cyclic successor. Split exchanges the targets of the vertical edges entering rows $a$ and $`a+H`$. In a column interval where both orders are allowed, every column has a uniformly random bijection between its $s$ packets and the rows. These bijections are independent across columns. Every packet has the same slots, since the shortened corner is elsewhere. Each requested vertex determines its packet and column before any random placement.

Use $`k=\lfloor b/(2R+1)\rfloor`$. The union of the cyclic column intervals of radius $R$ about at most $k$ centres contains at most $b$ columns. The isolate requires none. A connected component of this union cannot meet both exclusive regions. They are separated on either side by $`4b`$ columns where both orders are allowed. Thus each component can use one common order.

Consider one component where the choice is free. Use the graph on all packet slots with the prescribed port edges, restricted to the component's columns. Every path of length at most $R$ from any of its requested names stays in these columns in either order. Every edge joining reached vertices remains in this restriction too. Conclusions about its induced balls therefore carry over to the full graph. Neither a degree outside the ball nor an unobserved vote is used.

The argument needs the following properties of the two layouts.

1. The two row vectors at $`a+i`$ and $`a+H+i`$ on these columns are identical for $`0\le i\lt b`$. The negative offsets are not needed for the involution.
2. We have $`H\gt b+2R`$, $`a\gt R`$ and $`a+H+b+R\lt s`$. These hold eventually since $`H\ge t`$, $`1000b\le t`$ with the explicit small constant in the parent, the joins are more than $`10b`$ from the ends, and $R$ is fixed.

## Choosing a join from the actual placement

For a request let $y$ be its starting row in the placement. Compute

```math
 z(y)=\begin{cases}
 y-a & y\le a+b+R,\\[0pt]
 y-a-H & y\gt a+b+R .
 \end{cases}
```

Choose the least $`m\in\{0,\ldots,b\}`$ outside every interval $`[z(y)-R,z(y)+R]`$ for the requests of this component. Even if all requests fall here they exclude at most $`k(2R+1)\le b`$ values. Repeating a name or asking several slots of its packet does no harm.

Every starting row has ordinary distance greater than $R$ from **both** rows $`a+m,a+H+m`$. Indeed the separation of the two windows makes $z$ use the corresponding offset for either possible near hit. The two targets are also more than $R$ from the exterior of the linear indexing interval. Wrapping in Whole cannot give a short approach. A graph edge changes the row by at most one cyclic step in Whole. Hence no slot of either target row occurs in any requested Whole ball.

## Reversible change of packet placement

Simultaneously in all columns of this component exchange packets at rows $`a+i`$ and $`a+H+i`$ for $`0\le i\lt m`$. Call this row permutation $`\tau_m`$. Use Split for the resulting placement. Each request now starts at $`\tau_m(y)`$, even when another query refers to the same packet. The function $z$ gives the same value at a row and its image. Thus the least allowed $m$ stays the same. Applying the same placement change twice restores every name.

Check the resulting graphs on the actual names.

* Each moved packet has unchanged internal edges since its whole letter agrees. Horizontal edges inside the component still join identical rows in all columns, and hence the same named ports.
* For an ordinary edge of Whole, with $`y+1`$ neither target row,
  $`\mathrm{Split}(\tau_m(y))=\tau_m(y+1)`$. The global wrap is unchanged. At the two exceptions the targets are exchanged instead. This includes $`m=0`$ when the packet permutation is the identity. Only the incoming port joins at the two target rows change. The target packets themselves stay in place.
* No changed edge has both ends in the old ball. To enter either target row for the first time on a new path of length at most $R$, the path would have to use an unchanged prefix and a final edge into that row. Even if that edge changed, the very same departing port had a former edge into one of the target rows. This would already have reached a target row in the old ball. Thus no path of the allowed length uses a changed edge in either graph.

It follows that every requested **named induced** ball agrees pointwise, with edges between boundary vertices retained. This comparison is simultaneous. It covers names shared between different answers even if one is the centre of the other.

Every placement has equal weight. An involution preserving the entire answer tuple therefore proves equality of the two laws, including atoms of very small probability. It is important that the cut is selected reversibly. Selecting an arbitrary feasible replacement for each outcome would establish at most a support comparison.

## Restrictions and the conditional histogram

For a smaller set of requests, the old component choices are still permissible on all the new components. Take these choices first. Sampling the unchanged independent packet bijections and dropping answers gives exactly the smaller law with those choices. One may now switch any component with two choices by the proved equality. This works also when a removed query formerly connected two components. Every original tuple of positive probability comes from genuine choices of bijections and orders in a single graph. Commutation need only hold throughout the observed tests.

For a conditioning event $A$ on at most $`k-1`$ names, add **one** target column's radius-$`R`$ interval. Choose orders once on this enlarged union. It fits the same budget for every single additional query in that column. The resulting random graph gives each required joint marginal with $A$, so it gives each conditional marginal too. This uses equality of laws before conditioning. A centre already named or visible in an answer is handled without resampling a packet.

At any one choice of orders the full column count of each unlabelled rooted type is deterministic because packet names do not affect it. If another order can be used throughout the target interval, the law of each single centre agrees by the involution. Summing over those names gives the same deterministic count in either order. This is an alternative to the direct short-word comparison of column histograms. Write this count as $`h_{x,T}`$ for column $x$ and type $T$. In the one probability space chosen for that column,

```math
 \sum_{v\text{ in column }x}\Pr(T_v=T\mid A)
 =\mathbb E\!\left[\sum_{v\text{ in column }x}\mathbf1_{T_v=T}\mid A\right]
 =h_{x,T}.
```

Now sum over columns and add the isolated type once. The vector is nonnegative, integral and of total $n$, and independent of $A$. No witnessing graph must realize all the column counts at once.

## Checks and limits

[Seam.lean](Seam.lean) verifies `room`, `avoid`, `swapTwice`, `preserveOffset` and `edge`, including the strict endpoints and the zero-length swap. The ordinary final wrap is handled above. [Balls.lean](Balls.lean) checks `induced` for abstract adjacency relations and `coupling` for uniform finite placements with invariant choice. The conversion of port geometry into the adjacency hypotheses and the identification of legal layout windows are hand arguments. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports no axioms for `induced`, `propext` and `Quot.sound` for `preserveOffset`, and those plus `Classical.choice` for the other five declarations.

[seam.py](seam.py) uses a small subcubic test graph of seven-cycle packets with four ports and a movable leaf. At $`R=3,k=3,b=21`$ it checked all 2,048,383 ordered triples of starting rows including repetitions. Exactly 48 required $`m=b`$. For every possible cut it compared all slots outside the excluded interval against their actual named induced balls after the change. Of 178,992 comparisons, 156,618 had an edge between two vertices at distance three. A visible exchanged join and changing just one column both caused disagreements as expected. The test exercises adjacency and the choice of cut. It does not implement the compiler, the history or the ballot.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans
python3 -B "$here/seam.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for file in Seam Balls; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$file.lean"
  done
)
```
