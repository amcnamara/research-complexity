# A middle layer inside a cubic bipartite expander

**Embedding lemma.** Let $`m\ge17`$, $`t=\lfloor\sqrt{m/17}\rfloor`$ and $`a=t^2`$. Take any simple bipartite graph $G$ of maximum degree three on $r$ vertices per side, $`0\le r\le a`$. Use its actual edge set as the input coordinates. There is a simple cubic bipartite host $H$ on $m$ vertices per side, with one independent variable per edge, such that

* every cut has at least $1/3332$ times the smaller side's vertex count in boundary edges,
* three disjoint perfect matchings partition its edges,
* for any $`0\le b\le |E(G)|`$ and either $`w=\lfloor3m/2\rfloor`$ or $`w=\lceil3m/2\rceil`$, one restriction of $H$ uses each old variable exactly once and sends every input $x$ to weight $`w+|x|-b`$,
* the restriction preserves both the number of perfect matchings and the predicate EVEN that all connected components have even order. Both quantities refer to the spanning subgraph of selected edges, counting isolated vertices.

The host is independent of $b,w$. It and the restriction are logspace computable given logspace access to $G$. In particular $H$ is connected. The guarantee concerns the ambient host. A spanning connected selected graph needs at least $2m-1$ edges, already above either center when $`m\ge4`$. Even away from the center, a connected selected graph on $2m$ vertices always satisfies EVEN.

## Wiring

Index $a$ cycles by the lexicographically ordered torus $`V=(\mathbb Z/t\mathbb Z)^2`$. Spread $m$ pairs across them as equally as possible, with the first $`m\bmod a`$ cycles receiving an extra pair. A cycle with $k$ pairs has $`17\le k\le68`$ since $`17a\le m\lt17(t+1)^2\le68a`$. Its cyclic order is

```math
L_0,R_0,L_1,R_1,\ldots,L_{k-1},R_{k-1}.
```

The two alternating matchings use $`L_iR_i`$ and $`L_iR_{i-1\bmod k}`$. Build a third matching as follows. A range includes both endpoints. Indices always refer to a particular cycle.

1. Put the two shores of $G$ on the first $r$ labels, one vertex of each type per label. Add one left-right edge at each remaining label to make a graph $`G^+`$. For an edge from label $u$ to label $v$, use $`L_i(u)`$ and $`R_{3+j}(v)`$ where $i,j$ are the zero-based ranks of the edge among those incident at its source and target, sorted by opposite label. Complete the bijection from all $`L_{0..2}`$ to all $`R_{3..5}`$ by pairing unused ports of equal rank in the global label-index orders. The counts agree since each edge consumes one of each.
2. Use $`L_{6+d}(v)R_{10+d}(T_d v)`$ for each $v$ and $`0\le d\lt4`$. The four permutations send $(x,y)$ to

```math
(x+y,y),\quad(x+y+1,y),\quad(x,y+x),\quad(x,y+x+1)
\pmod t.
```

3. Within each cycle send $`L_{3..5}`$ to $`R_{0..2}`$ in order and $`L_{10..13}`$ to $`R_{6..9}`$ in order. Map the remaining $`L_{14..k-1}`$ to $`R_{14..k-1}`$ by cyclically increasing the index by one **within this range**.

Each source and each target occurs once. For a wire within one cycle, its right index differs from the left index and its cyclic predecessor. In step 1 even the predecessor of zero is outside $3..5$. In step 3 the final range has at least three indices. Thus the third matching is disjoint from both cycle matchings. Loops or coincident moves on the torus use distinct real ports. These facts establish simplicity and exact degree three, including $t=1$.

Computing the square root by integer comparison, indexing the cycles, applying the four maps and computing ranks by scans require a constant number of logarithmic counters. The same holds for locating an unused port with a specified rank by recomputing earlier counts. Recompute adjacency on demand and output edges in lexicographic endpoint order. All loops and arithmetic are polynomially bounded. No matching needs to be found.

## Restricting the bits

In the third matching leave only the edges representing $G$ free. Set the $a-r$ extra edges of $`G^+`$ high and every other third edge low. In each cycle set all edges of the following disjoint pieces high.

* The path $`L_0,R_0,L_1,R_1,L_2`$ represents the left vertex.
* The path $`R_3,L_4,R_4,L_5,R_5`$ represents the right vertex.
* Use the pair $`R_2,L_3`$ and the pairs $`L_i,R_i`$ for $`6\le i\lt k`$.

Allow each $`R_iL_{i+1}`$ for $`6\le i\le k-2`$ as an optional additional one. Set every other cycle edge low, including the closing edge. This lists every vertex once. The neutral pieces, even after any optional choices, are even paths and have unique perfect matchings.

Only the majority shore in each five-vertex path has surviving external edges. Exactly one of those vertices must be matched externally, since the other shore needs two internal matches. Removing any one of positions 0, 2, 4 leaves even paths with unique matches. Thus perfect matchings correspond bijectively to perfect matchings of the selected $`G^+`$, which are exactly those of the selected $G$ extended by its extra pairs. This also works when the set of matchings is empty. For EVEN, each selected component of $`G^+`$ becomes one component five times its size. All other components have even order.

Each cycle uses $8+1+(k-6)=k+3$ fixed cycle ones and allows $k-7$ more. The full interval of attainable fixed weights is therefore

```math
[m+3a+(a-r),\ 2m-4a+(a-r)].
```

It contains $w-b$ since $`0\le b\le3r`$, $`r\le a`$ and $`m\ge17a`$. Take the first $z=w-b-m-3a-(a-r)$ optional edges in label-index order. Their choice is independent of the source input. All weight shifts are exact.

## Cut proof

For $`A\subseteq V`$ with $`s=|A|\le a/2`$, let $C(A)$ count the pairs $(d,v)$ such that exactly one of $`v,T_dv`$ is in $A$. Use the unit-shear [Poincaré inequality in CF](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L386-L412) with the centered function $`f=a\mathbf1_A-s`$. Its squared mass is $as(a-s)$ and the sum of squared differences over the four forward moves is $`a^2 C(A)`$. Hence

```math
a^2s/2\le as(a-s)\le 3a^2 C(A),\qquad s\le 6C(A).
```

Orient any vertex cut so the side $S$ contains at most half the representatives $`L_0(v)`$. Use their labels as $A$. Write $p$ for the number of cycles split by the cut, $B$ for crossing cycle edges and $F$ for crossing edges from step 2. A split cyclic word changes color at least twice, so $`2p\le B`$. Unless a cycle at an endpoint is split, a torus crossing forces a real crossing between the corresponding ports. A split cycle affects at most eight labelled moves, four leaving and four arriving, by bijectivity. Thus $`C(A)\le F+8p`$. Every cycle touched by $S$ is represented there or split. Consequently

```math
\min(|S|,|S^c|)\le |S|\le136(s+p)
\le136(6F+49p)\le3332(F+B)\le3332|\partial S|.
```

This uses only the cycle edges and the four moves. In particular the choice of $G$ cannot spoil expansion. For vertex expansion on either shore take any $U$ of size at most $m/2$. Its neighborhood has size at least $`|U|`$ by a perfect matching. The cut $`U\cup N(U)`$ has at least $`|U|`$ vertices on each side and has $`3(|N(U)|-|U|)`$ boundary edges by regularity. Hence $`|N(U)|\ge(1+1/9996)|U|`$. The full bipartite adjacency matrix still has the trivial eigenvalue $-3$.

## All lengths and edge relevance

Admissible bit lengths for simple cubic bipartite graphs are $N=3m$ with $`m\ge3`$. For $`3\le m\lt17`$ use one alternating cycle of $m$ pairs with third matching $`L_iR_{i+1\bmod m}`$. Its cycle alone gives the stated cut bound. This supplies the finite initial cases without an embedding requirement.

For either predicate and any edge $e$, choose the color class containing it. Set that perfect matching alone high. Removing $e$ isolates both its endpoints. Even on two central layers there is a pivot. Start with the other $m-1$ matching edges and add nonmatching edges avoiding the left endpoint of $e$ until there are $w$ ones. This is possible since $`m-1\le w\le3m-3`$. The isolated vertex certifies rejection and adding $e$ restores acceptance. On just the layer $w$ one can instead swap out any one of the added edges for $e$. Single-bit neighbors of equal weight are of course impossible.

## Dependencies and verification

The path replacement specializes the familiar degree reduction in [MM, Proposition 4.9, pp. 19–20](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf). The expander design uses the idea of the [replacement product, Reingold, Vadhan and Wigderson, section 6, Theorem 6.4 and Corollary 6.5](https://www.math.mcgill.ca/goren/667.2010/Reingold.Vadhan.Wigderson.pdf#page=30). Their cubic corollary uses an odd cycle. Here the cycles are even, can differ in size, and reserve separate ports for the old graph. The direct edge count above gives the required expansion in this setting.

[Expansion.lean](Expansion.lean) passed with Lean 4.38.0-rc2 and CF at the revision linked above. `torus_cut` checks the centered-function argument, `cycle_cut` the summation over permutations and `port_cut` the reduction from cyclic Boolean words with the colors of the actual ports. `five_path` checks the matching equations. `placement` checks the integral choice of $z$ at either center. All five report only `propext`, `Classical.choice` and `Quot.sound`. The wiring, alignment of the word representation with the graph, global bijection, component correspondence, relevance and space bound are hand proofs.

To replay, use the [previous build instructions](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) to populate a trusted fresh scratch directory. From this ticket directory, with `scratch` set to that absolute path and elan on PATH, run

```sh
file="$PWD/Expansion.lean"
export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
(cd "$scratch/frontier" && lake env lean "$file")
```
