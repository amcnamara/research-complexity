# A logarithmic cost for pricing one skipped edge at a time

The [upper estimate](forest.md) pays each skip separately. Here that restriction costs a logarithmic factor for **every** choice of the common edge order, even with arbitrary nonnegative prices depending on the whole column. This is a limitation on one argument. It gives no lower bound on ordinary nonnegative rank.

Use the supervisor's balanced merging construction and spoke-pair test. The top-down choice of anchors below avoids the loss from first extracting ordered stars by Ramsey's theorem. It also gives two odd components of linear size, no isolated vertices, and a cycle through every present edge.

## Model and bound

For fixed $y$ give each $`e\in F_y`$ prices $`c(e,f;y)\ge0`$ on $`f\notin y`$. Demand, separately for every $e$ and every accepted $x$,

```math
[e\in x\setminus F_x]\le\sum_{f\in x\setminus y}c(e,f;y).
```

Only the maximum load $`\max_{f\notin y}\sum_{e\in F_y} c(e,f;y)`$ is charged. One may even add arbitrary payments from $`y\setminus x`$ as they vanish in the test below. The smaller-side cut prices in the upper estimate have load at most $`2\lfloor\log_2 n\rfloor`$.

Take even $`n\ge 32`$, $`k=\lfloor\log_2(n/8)\rfloor`$, $`m=2^k`$. For every fixed edge order some rejecting column forces load at least $`k/2`$.

## Scheduling all the merges

Stop the order when some vertex $w$ first has $m$ incident edges. Select its $m$ neighbors as leaves. All vertices then have degree at most $m$ in the scanned prefix. The pool of anchors consists of the $`n-1-m`$ remaining vertices outside these leaves and $w$.

At each node with more than one leaf, choose two distinct leaves $i,j$ in its block and fresh anchors connecting them by paths of length two. Both edges in each path must follow the stopping time. Call the position of the later one the completion time. At most $`2m`$ anchors are disqualified for a fixed pair by early edges. In total only $`2(m-1)+1=2m-1`$ anchors will be used. Thus at every choice at least $`n-5m\ge3`$ eligible fresh anchors are available for each pair.

Process a node before its children, removing used anchors permanently.

1. For each pair of leaves in the block score it by the **third latest** completion time among eligible fresh anchors. Pick a pair maximizing this score.
2. Use the anchor attaining this score and one with later completion. At the root use both later anchors. Insert their paths in $y$. Designate the edge completing the third latest path by $e$.
3. Split the leaves equally between the children, putting the chosen pair on opposite sides. Recurse down to singleton blocks.

Child scores are strictly smaller. Restriction of the remaining pool cannot increase an order statistic of this kind. For a surviving pair to tie the chosen parent score it would have to use its very same completing edge, since edge times are distinct. That anchor has been removed. This also handles possible ties between different pairs using the same anchor at the parent.

Consequently, just before a node's designated $e$, all its child leaves are connected within each child by completed paths. They are still separate across the split. Every ancestor path has at most its first leg present, which attaches only a private anchor. All other paths either lie within children, lie in disjoint blocks or have yet to complete at this node. The earlier leg of the designated path attaches its anchor to one child. Thus $`e\in F_y`$.

Complete $y$ with a clique on all vertices outside the leaves and used anchors, including $w$. There are no edges between the two parts. The constructed component has $`3m-1`$ vertices and the other has $`n-3m+1`$, both odd. Parallel paths use distinct anchors and the graph is simple.

## Summing the tests

For *any* leaves $i,j$ across the split set $`x=y\cup\{wi,wj\}`$. This graph is connected and accepted. Both spokes precede the designated completion, so just before $e$ its endpoints are already connected in $x$. The required prices satisfy

```math
c(e,wi;y)+c(e,wj;y)\ge1 .
```

If both children have $s$ leaves, sum over the $`s^2`$ pairs and divide by $s$. This node requires total price at least $s$ on spokes into its own block. Each of the $k$ levels requires $`m/2`$ across its disjoint blocks. The designated edges are distinct. One spoke therefore bears at least $`k/2`$.

This remains true for the best separate prices tailored to the column and for an order chosen in advance to minimize the worst-case load. It does not address averaging many orders or a joint inequality for the total. In fact for each tested $x$ there is only one skipped edge of $`F_y`$. The first spoke connects components and the second creates one cycle relative to $y$, displacing precisely the designated edge. The obstruction is to charging all possible skips with the same individual prices.

## Reproducible checks

[Exact replay](orders.py) tests all 720 orders on four vertices and all 678,960 resulting yes/no pairs for the greedy comparison and smaller-side charge. For the lower estimate it checks eight orders each on 32, 46, 64, 128 and 256 vertices, including four seeded permutations at each size. All 5,248 spoke pairs accept and displace just the designated edge. [Lean](Doubling.lean) checks the doubling count in the upper estimate given the growth and size hypotheses. The graph proofs and price summation remain hand arguments. The pinned Lean 4.19.0 reports only `propext` and `Quot.sound` across the two declarations.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-even
python3 -B "$d/orders.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Doubling.lean")
node graph/github_math.cjs "$d/forest.md" "$d/prices.md"
```
