# Check of the shortest path bound for marked walks

This verifies the path step of [the pinned elimination lemma](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/peel.md#a-geodesic-bound-for-multiplicities-of-traversals). In the current union of retained walks every edge used at least twice is called double. Two uses within a single walk count twice. The graph is a subcubic multigraph. Distinct retained tags share no directed three-step segment, allowing changes of cut and reversal for comparison. The walks are cyclically reduced and have length at most five.

## Passing from traversals to the local alternatives

Assume a shortest path $`x_{-3},\ldots,x_{14}`$ of 17 double edges in this union. Every subpath realizes distance. The vertices of each closed walk are pairwise at distance at most two in the union. These statements concern the same metric. Edges of the original host that have left the union cannot be used as shortcuts.

An interior path vertex has two distinct path incidences and cannot have a loop. Suppose there is a parallel pair from $`x_i`$ to $`x_{i+1}`$ for $`-1\le i\le12`$. Orient an occurrence entering $`x_i`$ from $`x_{i-1}`$. The two vertices of the pair are saturated. The walk must cross the pair, and cannot reach $`x_{i+2}`$, which is three away from the starting point. It crosses back by the other edge. A third crossing would leave at most one step to span distance two. Returning to the starting point on step four reverses the first edge across the cut, or needs a loop there to finish in five. Neither is possible.

Thus each $`x_i`$ for $`1\le i\le10`$ has no parallel incidence, since a parallel edge to a new neighbour would need two spare slots. A second cyclic visit in one walk would give either a loop or a reduced two-step return there. So each such vertex appears at most once per walk, including when a walk repeats edges elsewhere.

Let $`y_i`$ be the third neighbour, appending a distinct private leaf if absent. These neighbours lie off the path and

```math
d(y_i,y_j)\ge \lvert i-j\rvert-2.
```

Adding leaves preserves distances among old vertices. For $`2\le i\le8`$, orient a traversal of $`x_i x_{i+1}`$ forward. There are only the following possibilities.

* $`A_i`$ uses the adjacent path edges centred at $`x_i`$. Its remaining route goes by $`y_{i+1}`$ and $`y_{i-1}`$, which must coincide or be adjacent. Indeed neither outer path edge can extend the span to three, and neither reversal nor a second visit is possible. If the two outside vertices coincide, a loop there would require four incidences.
* $`A_{i+1}`$ is the reflected possibility. The two alternatives are disjoint by the span bound.
* $`B_i`$ uses the segment $`y_i,x_i,x_{i+1},y_{i+1}`$.

Any one of these alternatives occurs at most once for this edge. In the first case even the three steps from $`y_{i-1}`$ through $`x_{i-1},x_i`$ to $`x_{i+1}`$ are forced. In the last case the displayed segment is forced. The no-sharing condition excludes a second tag, and the single-visit observation excludes a second occurrence in that tag. This is the step where one must justify applying the earlier simple-cycle intuition to the multigraph.

## An alternative contradiction using one saturated neighbour

Suppose $`A_i`$ is absent with $`3\le i\le8`$. Both adjacent path edges are double, so $`A_{i-1}, A_{i+1}, B_{i-1}, B_i`$ all occur. For an index with $`i+3\le8`$ only the first three will be needed. Use *near* for equal or adjacent.

The outside vertices $`y_{i-2},y_{i+2}`$ are each near $`y_i`$ and at distance at least two from each other. Hence they give two distinct neighbours of $`y_i`$. Together with $`x_i`$ they saturate it. In particular $`y_i\ne y_{i-1}`$, since equality would require the extra neighbour $`x_{i-1}`$.

On $`B_{i-1}`$ the walk after $`y_{i-1},x_{i-1},x_i,y_i`$ must take a step. It cannot reverse. Going to $`y_{i-2}`$ would share the three edges from $`x_{i-1}`$ through $`x_i,y_i`$ to $`y_{i-2}`$ with $`A_{i-1}`$. That outside edge is unique by saturation. The two tags are different by their incident choices at $`x_{i-1}`$. The walk must therefore step to $`y_{i+2}`$. This differs from $`y_{i-1}`$ by the distance bound, so the last step forces an edge between them.

Now $`y_{i+2}`$ has exactly the three neighbours

```math
x_{i+2},\quad y_i,\quad y_{i-1}.
```

1. If $`A_{i+3}`$ occurs, then $`y_{i+4}`$ is near $`y_{i+2}`$. Equality would add $`x_{i+4}`$ to that neighbour list. Adjacency would add $`y_{i+4}`$, distinct from all three by distance and the off-path condition.
2. If $`A_{i+3}`$ is absent, apply the same forced last step there. It gives the edge from $`y_{i+5}`$ to $`y_{i+2}`$. Again this adds a fourth neighbour.

This checks both alternatives using the same saturation. For the other missing indices reflect the path by $`j\mapsto11-j`$. The seven double edges are permuted by this reflection. Thus all the needed $`A_i`$ occur. In particular $`A_3,A_5,A_7`$ give a walk from $`x_2`$ to $`x_8`$ of at most five steps by going through $`y_2,y_4,y_6,y_8`$ and omitting equal consecutive positions. This contradicts distance six.

## Formal interface

[Window.lean](Window.lean) uses positions zero through seven for the window beginning at $`i-2`$. In `Strip`, `full` says a vertex with three distinct neighbours has no fourth. The remaining fields give symmetry, path injectivity, attachments, the off-path condition and the two separation facts. In `Gap` the first two hypotheses are the near pairs. The third allows coincidence at the end of the displayed segment or a next step avoiding reversal and the shared path, with at most one further step left.

`PeelWindow.forced` proves the outside edge and distinctness from these hypotheses. `PeelWindow.impossible` checks both alternatives three positions later. The translation of cyclically reduced walks into `Gap`, exclusion of parallel edges on the central path, reflection and the final shortcut are hand arguments. Neither lemma assumes an induced two-ball theorem or a counting procedure.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-peel
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Window.lean")
```

Both axiom reports on Lean 4.19.0 list `propext` and `Quot.sound`.
