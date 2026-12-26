# A guard score that still fails after cancellation

Work in the [native model](pairs.md) at $`v=2k`$, $`k\ge6`$, $`n=\binom v2`$. Write $`w=\lfloor n/2\rfloor`$ and $`t=\lfloor k/2\rfloor`$, so $`w=k(k-1)+t`$. Suppose there are polynomial positive answers on all bands of up to $`1\le d\le t`$ consecutive weights. Ordinary polynomial size for HC gives this at $d=1$. The growing-width premise remains open.

There is a pointwise law of signed advantage $`d/(2n+d)`$ for which the following all hold.

1. The raw correction adding the input of each NOT fails to separate even at weight $w$, for **every** nonnegative reweighting of its corrected draws.
2. No nonnegative submixture containing any negative draw with positive mass has constant output mean even just on that layer. This excludes discarding any input-independent balanced part there. The single NOT in each negative draw affects its output.
3. Keeping the original output law, no increasing additive helper can make the raw load oscillation smaller than the margin on a band containing $w$ and $`w+1`$.

## The law

For $`e=\{i,j\}`$ let

```math
g_e(x)=x_e\land\bigvee_{a\notin\{i,j\}} (x_{ia}\land x_{ja}).
```

Each guard costs $`O(v)`$ gates, is a positive DNF of vertex width three and has $`2v-3`$ relevant inputs. Indeed fixing the other two edges in a triangle containing $e$ high and everything outside it low makes any chosen edge of that triangle pivotal. Put $`z=(g_e(x))_e`$, $`r(x)=|z|`$. This subgraph keeps every clique of size at least three. Hence HC has the same value $f$ on $x$ and $z$.

Take the [sliding list](sliding.md#proof-by-counting-partners) of $`n+d`$ clipped positive answers evaluated on the **same graph** $z$. Substituting its positive gates is charged. At index $`0\le i\lt n+d`$ the resulting vote on $x$ is precisely

```math
Y_i(x)=[i\lt r(x)+d f(x)] .
```

This follows from clipping, so each positive vote is invariant under vertex permutations regardless of the original circuit. Append the $n$ bare negative votes $`1-g_e`$ and sample uniformly from the $`2n+d`$ entries. The number of ones is $`n+df(x)`$, giving the claimed advantage. Costs remain polynomial. Every negative vote has distinct frozen outputs zero and one at every word. Its raw correction gives the constant one.

## Three graphs at the middle weight

* **Yes with many uncovered edges.** Take two $k$-cliques and a matching of $t$ cross edges. Exactly the matching edges lie in no triangle, so $`r=w-t`$.
* **Yes with one uncovered edge.** Take a $k$-clique, a disjoint $`(k-1)`$-clique and one extra vertex. Add cross edges from two distinct vertices of the first clique to respectively $`k-2`$ and $t$ vertices of the second. Join the extra vertex to just one vertex of the first clique. All but the pendant edge are in triangles, and $`(k-1)^2+(k-2)+t+1=w`$. Thus $`r=w-1`$.
* **No with no uncovered edges.** Start with two disjoint $`(k-1)`$-cliques and two extra nonadjacent vertices. Distribute $`w-(k-1)(k-2)=2k-2+t`$ edges as evenly as possible among the four pairs of an extra vertex and a clique. For each pair choose that many distinct neighbours. Each count is between two and $`k-2`$ for $`k\ge6`$. Thus all edges are in triangles and $`r=w`$. No clique can meet both original groups or contain both extra vertices, and neither extra vertex can extend a group to size $k$.

**Failure.** The first yes graph has prefix length $`w-t+d\le w`$. All its positive votes are bounded by the corresponding votes on the no graph. Every corrected negative vote is constant. This proves 1, even if the draws are individually relabelled. With the original weights there is strict reversal for $`d\lt t`$ and a tie at equality.

**No balanced cancellation.** Now use the second yes graph. Its prefix length $`w-1+d`$ is at least the no graph's length $w$. Average each graph over uniform vertex permutations. The positive part of any nonnegative submixture gives at least as much on this yes orbit as on the no orbit. Every original negative vote has mean $`1-r/n`$ on an orbit, by edge transitivity. Each therefore gives **strictly more** on the second yes orbit, by $`1/n`$. A submixture with any negative mass cannot be constant. This proves 2 even for fractional deletions. In particular the failure differs from the [earlier balanced example](../sim-limit-padding/votes.md#why-averaging-the-internal-guard-can-fail-even-on-hc) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`.

**A cost across weights.** The original expected guard load is $`r/(2n+d)`$. Take a balanced complete bipartite graph minus a matching of $`k-t`$ edges. This has weight $w$ and no triangle. Add an edge within one shore between two vertices untouched by the deletions. All $k$ vertices on the other shore are common neighbours, so the new edge and its $`2k`$ supporting edges now lie in triangles. On these comparable graphs the load increases by $`(2k+1)/(2n+d)\gt d/(2n+d)`$. Adding any increasing real function preserves at least this increase, proving 3.

The third claim concerns the **oscillation criterion** only. Both comparable graphs are no words. None of these failures excludes changing the guard representation or replacing the law. Indeed the assumed positive bands already give a different construction, and the [certificate conversion](restriction.md) itself covers these guards across native lengths.

## Checks

[Triangle.lean](Triangle.lean) checks prefix ordering, the impossibility of equality of the two orbit means given the stated inequalities, and persistence of a jump under an increasing helper. It uses the [pinned Lean setup](pairs.md#checks) and prints only axioms within propext, Classical.choice and Quot.sound. [triangle.py](triangle.py) counts edges in triangles on all the displayed graphs at 123 values of $k$ and checks 4,090 widths. It uses the constructed groups and degree inequalities for the labels. No band circuits are assumed by the finite check. The graph proof, circuit substitution and orbit averaging are hand arguments.
