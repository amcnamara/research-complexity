# One list of prefix sums for all selectors at a target

This is the shared part needed for the [full ambient control](private.md). Use the [secondary prices](../incident-pairs/nested.md#second-prices-on-both-sides) at `f31a422817bb69cd07500c71efc079ea02c1b908`. At one primary matching choose **one base order per side**, moving a matched left prefix to the front for its selector. This fixes legal orders before sampling any lengths. The construction works for all arrays, all positive weights and arbitrary orders within equal target lengths. It does not handle arbitrary unrelated permutations of the prefixes by different selectors.

## A continuous query

Fix one target $j$ on one side. Let $`x_k=[y_{kj}]_+`$ for the prefix labels in base order, where $y$ is the [centered price](private.md#the-face-in-all-coordinates). Put $`P_l=\sum_{k=1}^l x_k`$ with $`P_0=0`$ and $`\delta=\min_k x_k/8`$. At selector $i$ the query is $`T=-y_{ij}`$. Write $`P^i_l`$ for the prefix sum in that selector's order. We need a continuous piecewise linear reading $`R_{ij}`$ with

```math
0\le R_{ij}\le P_p,\qquad |T-P^i_l|\le\delta\ \Longrightarrow\ R_{ij}=P^i_l.       \qquad (1)
```

Allow $`0\le l\le p`$ except in the moved order where we need only $`1\le l\le p`$. Indeed the moved prefix is always present in the left comparisons, including at the matched dummy. At the secondary price the query equals the indicated sum exactly.

Use the disjoint interiors of the intervals

```math
I_k=[P_{k-1}+x_k/4,\ P_{k-1}+3x_k/4].
```

For the base order let $`R(T)`$ be twice their total length to the left of $T$. It is nondecreasing from zero to $`P_p`$. Within $\delta$ of $`P_l`$ all intervals up to $l$ contribute their entire lengths and all later intervals contribute zero. This includes equality when there are zero weights.

For a move from base position $m$ to the front use two queries and

```math
R_{ij}=x_m+R(\min(T,P_m)-x_m)+R(\max(T,P_m))-P_m.                         \qquad (2)
```

For $`T\le P_m`$ this is $`x_m+R(T-x_m)`$, in $`[x_m,P_m]`$. For $`T\ge P_m`$ it is $`R(T)`$, since $`R(P_m-x_m)=P_{m-1}`$. The desired sums through length $m$ are $`x_m+P_{l-1}`$, and those from $m$ onwards are $`P_l`$. A band about a different sum cannot cross $`P_m`$ because consecutive centers are separated by at least $`8\delta`$ when $\delta$ is positive. At $`P_m`$ both formulas give the required plateau on their respective half bands. This proves (1).

## Physical sharing

Apply the [disjoint interval calculation](../permutation-masks/local.md#3-reading-all-the-weights-continuously) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` to all at most $`2b`$ base queries together for this target. Insert an empty interval at each query. Sort starts and ends separately, giving $`s_v,t_v`$. The inequalities $`s_v\le t_v\le s_{v+1}`$ where defined follow from endpoint order and disjoint interiors. A violation of the second gives a cut crossed by two intervals. Coverage to the left of $`s_v`$ is $`\sum_{u\lt v}(t_u-s_u)`$, since pairing sorted endpoints preserves the count across each cut. These values are nondecreasing 1-Lipschitz tags of the starts even at duplicated or interior queries.

Reverse the start network. At saved inputs $x,y$ with sorted tags $`a\le b'`$ set $`v=\min(b'-a,[x-y]_+)`$ and return $`a+v,b'-v`$. The Lipschitz inequality exchanges the tags exactly when required, with equal tags at a tie. Double them **after** reversal. See also the parent's [Lean verification of these steps](../permutation-masks/Gather.lean). This costs a constant number of physical maxima per comparator. The [Ajtai–Komlós–Szemerédi network, Combinatorica 3 (1983), pp. 1–19, abstract](https://doi.org/10.1007/BF02579338) gives $`O(b\log b)`$ comparisons on a list of length $`O(b)`$. The interval argument supplies the continuous readout even at a tied key. Across all $`2q`$ targets the total cost is $`O(D\log D)`$.

## An allocation for each selector

Reinsert the target index on $x$. With $k$ at position $l$ for selector $i$ put

```math
r_{ikj}=\min(x_{kj},[R_{ij}-P^i_{l-1}]_+)
       =\min(R_{ij},P^i_l)-\min(R_{ij},P^i_{l-1}).
```

These amounts are in $`[0,x_{kj}]`$ and telescope to $`R_{ij}`$ at every real price. Within a band (1) the amounts are the full weights up to the indicated length and zero beyond it. Computing the individual amounts in each private block costs another $`O(bpq)`$ maxima overall. Only the shared reading is needed to compute the sum at a target.

[Routing.lean](Routing.lean) checks the two interval contributions, the two move branches, the plateau at the join and telescoping one step. All six use only `propext`, `Classical.choice` and `Quot.sound`. [routing.py](routing.py) checks 34,916 queries using fixed small insertion networks including duplicate keys, interior queries, arbitrary moves and zero weights. There are 18,996 tests of (1) and its exact allocations. These tests exercise the formulas. The asymptotic comparator count uses the cited theorem.
