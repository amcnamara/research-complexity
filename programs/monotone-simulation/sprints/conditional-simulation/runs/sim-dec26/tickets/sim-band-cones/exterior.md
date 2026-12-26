# When a comparable center may leave the graph placement

In [the native test](radius.md) the two graphs are compared inside the same pinned face. Here fix only the word being queried. Allow its comparison center to be **any K3 word on the promise**, even one using extra edges not allowed by that layout. Relax the rank condition throughout. This gives necessary conditions for all uses of actual first-yes and last-no cones.

Take the [fixed extreme branch inputs](cuts.md#full-k3-layers), $`d\le L^2`$, and $`1\le r\le d-1`$ available total additions or deletions in the direction considered. For zero reserve no opposite label is reachable. Use a mixed native weight $a$ on $u$ vertices, $`u=\Theta(\sqrt n)`$. For every graph at $a$ suppose the specified reserve is available. For impossibility it suffices that each placement have **at most** that reserve. This permits several different locations of its image in the outer window.

## Decision

* Direct. Equations (1) and (2) remain exact even with unrestricted relabelings.
* Plain nested. Both criteria stay exact for polynomially many predetermined placements or data vertex permutations. There is no assumption that they use common cuts. In particular failure at a layer rules out an all-input cone cover even if each placement can use an entirely different rank. Deletion has the same threshold for any number of placements.
* If arbitrarily many relabelings are allowed, the best possible nested upward reach from no inputs is instead

```math
T-a\lt 3(r+1). \qquad (12)
```

This is achievable on one choice of exterior lists with constant fillings using all data relabelings. Thus precisely three extra weights are available in the pure geometry of this layout. To gain even one needs $`2^{u/2-o(u)}`$ list occurrences or more. This quantifier concerns data vertex permutations and prescribed lists, with no claim of a polynomial implementation for (12).

The fixed K3 branches cannot switch on these comparisons by [endpoint stability](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#the-branch-conditions). For the direct placement the graph must therefore change its vote, and a raw graph edit changes one total coordinate. Ignored and branch edits cannot improve the distance. For both layouts changing data alone still suffices whenever (1) or (2) holds. In the nested layout a clique on $`b+r`$ data vertices extends with the padding to a clique on $`B+r`$ global vertices, where $`B=\lceil v/2\rceil`$. At most $r$ deletions anywhere leave a global $B$-clique by discarding one endpoint of each deletion. This proves the necessity in (2) also for the enlarged comparison.

## The only way past the addition test

Suppose $`T-a\ge3r`$. Put $`q=b-r-1`$. Use the no graph in (1), a subgraph of the balanced complete $q$-partite graph on the data vertices, filled to $a$ arbitrarily. This graph stays negative under $r$ additions on the data.

Allow all additions in the global graph instead. If a new $B$-clique contains $k$ outsiders, it must contain at least $`b-k`$ data vertices since only $`B-b`$ padding vertices exist. The additions must include the following disjoint types.

1. At least $`b-k-q=r+1-k`$ pairs internal to data parts, using one fewer than the selected count in each occupied part as a lower bound.
2. All $`\binom k2`$ outsider pairs.
3. New outsider incidences to the core, at least one for $`k=1`$ since each initially has at most $`B-2`$ neighbors.

For $`k=0`$ or $`k=1`$ the cost exceeds $r$. For $`k\ge3`$ the second cost is already at least $k$, again exceeding the budget after summation. Thus $`k=2`$, exactly one outsider pair and $`r-1`$ internal data pairs are added. No new incidence to the core is affordable. Both outsiders must have exactly the same $`B-2`$ original neighbors, all in the clique. They include every padding vertex since any extra data vertex would increase the first lower bound. Consequently their common list specifies **one** set of $`b-2`$ data vertices with at most $`r-1`$ missing pairs.

## Why a polynomial family cannot provide those sets

Randomly permute the $q$ balanced parts and their vertices onto the labels of the input graph by a uniform vertex permutation. This is an averaging proof against a fixed list family. A prescribed set of $`b-2=q+r-1`$ data positions samples that many vertices uniformly. To have at most $`r-1`$ internal pairs it must use every part, with $`r-1`$ doubled and no triples. An unused part or a tripled selection spends an additional missing pair. The number of size-three parts is $`s=u-2q=O(r+1)`$. Thus the chance of success is at most

```math
\frac{\binom q{r-1} 2^{q-s}3^s}{\binom u{b-2}}
 \le 2^{-u/2+O((r+1)\log u)}. \qquad (13)
```

Indeed, for either a single or a double choice there are at most two options on a pair and three on a triple. The denominator is within a polynomial factor of $`2^u`$ by comparing to the central binomial coefficient. Deleting edges to reach weight $a$ cannot create additional successes.

Each placement supplies at most $v$ candidate lists, counted after pulling the data relabeling back to the original graph. The lists may depend on the signed circuit. Even allowing any subset of each listed neighborhood to be initially present cannot help, since a full $`B-2`$ neighbors are necessary. The union bound gives an uncovered labeling against polynomially many placements, and in fact (13) bounds the fraction of this distribution covered **even with all possible centers**. It is unnecessary to union bound over keys.

## The gain with unrestricted relabelings

For impossibility in (12), repeat the balanced example with $`q=b-r-2`$ parts. Its capacity is $`T-3(r+1)`$. The first cost rises to $`r+2-k`$ and even two outsiders are too expensive.

Conversely assume (12). Every graph of weight $a$ has a $`(b-2)`$-set with at most $`r-1`$ missing edges. Apply [the induced-set proof](radius.md#proof-of-the-down-set-threshold) with starting set size $`b-2`$, minimum forbidden missing count $r$ and $`q=b-r-2`$. The required inequalities $`q\lt b-2\le 2q`$ and $`u\le3q`$ hold for these parameters at large lengths.

Give two outsiders identical lists consisting of the padding and a fixed $`b-2`$ data positions. Turn on their entire lists. This is allowed in the [plain nested middle-third filling](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/weight.md#original-and-nested-placements). The core capacity divided by $Q$ is at most $`(1/2+1/128)^2+o(1)\lt1/3`$, leaving more than the needed $`2(B-2)`$ adjustable ones. The full exterior capacity is unchanged. Among all vertex permutations one puts the favorable set in these positions. Add its missing pairs and the outsider pair. This makes a global clique with at most $r$ additions. The center lies outside the nested face. No rank bound was imposed on it.

This analysis uses the plain nested graph. A separate side carrying matching flags would change the addition cost. Arbitrary input-dependent graph transformations beyond vertex relabeling and the fixed placement lists are also outside the count.

## Checks

[Exterior.lean](Exterior.lean) checks the cases of the budget, the stronger universal obstruction and the part multiplicities. Lean 4.19.0 at trust zero used only subsets of `propext`, `Classical.choice` and `Quot.sound`. [exterior.py](exterior.py) checked 3,156,594 data subsets, including 72,036 with the required pattern, against the exact generating polynomial. For instance on 256 vertices with reserve four the exact ratio already requires at least $`2^{107}`$ list occurrences on the balanced example. The probability, asymptotic costs and layout proof are hand derivations.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones
python3 -B "$dir/exterior.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Exterior.lean")
node graph/github_math.cjs "$dir/exterior.md"
```
