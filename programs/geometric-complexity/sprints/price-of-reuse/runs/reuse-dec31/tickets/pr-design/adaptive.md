# On-path starts separate the stages of reuse

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · author result.** After paid padding there is one graph of large payments in which **no selected recipient is shared between different stages**. All $`tm`$ sources have $`\Omega(d/\log n)`$ such recipients each. They can receive exponential amounts simultaneously. Each selected set already occurs above unit raw capacity on **one switch starting on the path**. This last assertion explains the stage separation. The large amounts use a reselection of intervals.

There is also a test of deletion on the actual normalized matrix. On groups of $`\Theta(d/\log n)`$ payload steps at a time, at least half the steps can use one common end. Every nonzero linear combination of those columns needs $`\Omega(d/\log n)`$ physical rows. These two tests use the same path, sources, prices, lifts and terminal columns. They can ask for different switches.

## 1. Scope and costs

Use [pairs.md](pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`. Thus $Q$ is any nonempty polytope, $`R=Q+C_n`$, and $`a+b\le n^3`$ in the real model of the [brief](../../../../SPRINT.md). Count each physical inequality once, allow free equations, affine projection, unbounded fibers and all redesigns. The lifts apply at all real prices. Use the same register dimensions $`d,m,r,t`$ and cumulative price tree. Put
```math
 \lambda=n^9,\qquad Q^*=Q+\lambda R,\qquad R^*=(1+\lambda)R.
```
The product and rescaling cost at most $`a+2b`$. Allow **any** presentation of these bodies with $`a_*+b_*\le 2n^3`$. Work at all sufficiently large $n$. Define
```math
 k=\left\lfloor\frac{d}{256\log_2 n}\right\rfloor,\qquad
 T'=2^{d/128},\qquad G=\lfloor 2^{d/32}\rfloor.
```

Make one change to the negative terminal average in pairs.md. To the matched words there, add words with data empty or a singleton and payload any unit vector. All registers match the whole history $V$ on the indicated data and spares are zero. Write $`c_V(X,y)`$ for the resulting word image. Take the uniform average of the preimages of
```math
 (1+\lambda)q^0_V+\lambda c_V(X,y),\qquad
 N=1+d+\binom d2 + m(d+1)
```
over this enlarged set of $N$ words, with the same old terminal optimizer $`q^0_V`$. Each component wins all the prices on that history. Fix optimal multipliers per node, these lifted columns, all translated positive columns, and the order tie breaks across every price. Nothing requires unique lifts. The earlier pair test still works with $N$ in place of $`N_0`$ since $`s a_* N\lt\lambda`$. Keep all the old terms and the whole crossed table.

Use the [reviewed register calculation, Section 1](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f`. At each stage of each leaf and each disjoint cell $`(A,B)`$ of mask and data choose a retained payer per payload step once and for all. These are true payments at least $`1/(2b_*)`$ on the disjoint probes with unit payload, prior counts, register one at this stage and zeros later. The paying step of that row at the mask is unique even over all leaves. Any choices on one path give distinct physical sources. In a source order an earlier mask $A$ hitting end data once has zero target gap on that probe. If $e$ is the switch to that end at leaf $V$, the end payment $`p_e`$ satisfies
```math
 1/(2b_*)\le p_e\le 1,\qquad
 p_e\le A_{ee}=\sum_\ell Y_{\ell e},\qquad
 Y_{\ell e}=\beta_{w_e\ell}\bar z_\ell^V,\qquad
 P_{\ell e}=Y_{\ell e}/A_{ee}.
```
Here $`\bar z^V`$ is the slack at the average, $`P=\pi^\top`$ and $`\beta`$ is from the negative lift. We will choose switches whose starting masks and starting payers are those of the path itself.

## 2. A mutual hit with many orders

Give the $`3^d`$ disjoint cells uniform mass $`\mu`$. Colorings below are of **cells**. Within a set of marks, call two distinct masks a mutual pair if each hits some marked data of the other in exactly one bit. The two hit witnesses may differ.

**Counting lemma.** If there is no mutual pair, the mass $`\delta`$ of marks satisfies
```math
                        \delta^2\le 2(5/6)^d.                         \qquad (1)
```
For each data set $B$ let $`n_B`$ count its marked masks. Sample $B$ from its marginal and then draw two independent masks $`A,A'`$ conditionally on $B$, each uniform on subsets of its complement. The chance both are marked is at least $`\delta^2`$ by the second moment. Equivalently
```math
 6^d\delta^2\le\sum_B 2^{|B|} n_B^2.
```
For each pair counted on the right, one mask never hits any marked data of the other. Include equal masks in this assertion. Charge to one of the two directions.

Fix $A$ and count in the direction where $`A'`$ hits no marked data of $A$. On the $`l=d-|A|`$ remaining bits the restrictions of these $`A'`$ form a hit-free rectangle with the marked columns of $A$. The choices inside $A$ cost at most $`2^{|A|}`$. In any such rectangle on $l$ bits the sum of $`2^{|B|}`$ over disjoint entries is at most $`3^l`$. Indeed count one copy for each $`S\subseteq B`$. For fixed $S$ restrict rows to be zero there and columns to be one there. The projection is injective on the restricted pairs, is hit-free and has at most $`2^{l-|S|}`$ disjoint entries by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also proved in CHECK Section 2. Sum over $S$. Thus both directions together cost at most $`2\sum_A 2^{|A|}3^{d-|A|}=2\cdot5^d`$, proving (1).

**Arbitrary orders.** For each color separately give its masks any positive number of orders. Orient every mutual pair from the earlier mask in at least half the orders, breaking ties once. The oriented edge can use one common hit witness for its end in all those orders. Suppose some marks are called bad. Build this graph within the bad marks of each color, using only witnesses among those marks. If the indegree of each mask is at most $G$, the bad mass over $C$ colors is at most
```math
                    C(2G+1)\sqrt{2}(5/6)^{d/2}.                    \qquad (2)
```
Every induced subgraph has average degree at most $`2G`$. Remove vertices of degree at most $`2G`$ successively and color in reverse order with $`2G+1`$ colors. Each part has no mutual pair. Apply (1) to the marks with masks in that part. This argument uses neither a transitive majority order nor a common ordering of the different positive rows.

## 3. Few possible starts are lost at a fixed end

Fix a stage $h$ and **all the other masks**, both prefix and suffix. Every current mask determines just one leaf. This is an analysis of the original tree. A choice of suffix depending on the starting mask could invalidate the next count. Fix an end leaf $V$ and write $`v=V_h`$. For each physical position and data index $i$ and payload index $j$ take the mixed difference of its component slacks at
```math
 (\{i\},e_j),\quad(\{i\},0),\quad(\varnothing,e_j),\quad(\varnothing,0)
```
with signs $`+,-,-,+`$. Divide by $`\bar z_\ell^V`$ to get the $`(i,\ell)`$ entry of $`U_j^V`$, using zero at a zero denominator. By nonnegativity this gives $`|U_{j,i\ell}^V|\le N`$ and multiplication by $`\bar z_\ell^V`$ recovers the difference in every case.

Let $`Y_{A,p}`$ be the raw column at the start price of payload step $p$ for mask $A$, using this one averaged end. It is defined even before checking legality. With $`\alpha_{p,j}`$ the weight of current payload $j$ in that price, the identity is
```math
              U_j^V Y_{A,p}=-\lambda\alpha_{p,j}(A-v).            \qquad (3)
```
Earlier stages match on these words. The old negative loss stays constant across the four components. In the current loss, with $`u=(A-v)\cdot\mathbf1_X`$, the payload dependence is $`-u\sum_j\alpha_{p,j} y_j`$. This proves (3). The weights are triangular with diagonal one in payload order, even with arbitrarily large cumulative multipliers.

Call $A$ exceptional at $V$ if, for some $j$ and at most $k$ physical indices, $`A-v`$ is within $`1/4`$ in maximum norm of the span of the corresponding columns of $`U_j^V`$. There are at most
```math
                   m(a_*+1)^k 6^k\ \lt\ G                         \qquad (4)
```
exceptional masks at each $V$. The index sets can be encoded by padded lists of length $k$. In a given span choose an approximant for each such mask. They have norm at most $`5/4`$ and mutual distances at least $`1/2`$. Disjoint open balls in the span of radius $`1/4`$ lie in the ball of radius $`6/4`$, giving $`6^k`$ by volume, with the zero-dimensional case immediate. The inequality follows from $`a_*\le2n^3`$.

For a nonexceptional start two facts follow.

* At **each** step $p$, more than $k$ entries of $`Y_{A,p}`$ are at least one. Otherwise omit the entries below one for this estimate only. With $`j=p`$, after division by $`-\lambda`$ the error in (3) is at most $`a_*N/\lambda\lt 1/4`$.
* Keep any subset of the steps at the same start and end. After deletion of any $k$ physical rows the true columns are independent. Indeed a nonzero linear combination supported on the deleted set would, by (3) and triangularity, recover a nonzero multiple of $`A-v`$ on this set for some $j$. This contradicts (4)'s exception test. Positive column scalings give the identical conclusion for the true $P$ on legal switches. Equivalently every nonzero combination, in any basis of this column space, has support greater than $k$ in physical coordinates. The second claim keeps even the smallest terms. No conditioning of the triangular inverse is assumed.

## 4. One path and two tests

**First test, a graph with disjoint stages.** Fix the other masks as above and work with one payload step $p$. Use [CUT's graph, Sections 1–2](../pr-cut/cut.md) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf`. For each source $i$ let $`W_{i\ell}`$ be the maximum disjoint sum of $`\min(p_e,Y_{\ell e})`$ in its order, using all retained switches at this prefix. Set $`N'_i=\{\ell:W_{i\ell}\ge T'\}`$. This is a subset of the graph at $`2^{d/512}`$.

In that source order call a switch exceptional for the graph if it has any raw entry at least one outside $`N'_i`$. Let $`D_i(v)`$ be the largest number of disjoint such switches wholly in the prefix ending at mask $v$. Then
```math
                      D_i(v)\le 2a_* b_* T'.
```
Indeed assign each interval in such a family to one of its offending positions. Its clipped contribution there is at least $`1/(2b_*)`$. Sum the individual maxima. Moreover an exceptional switch from $A$ to $v$ implies $`D_i(v)\ge D_i(A)+1`$, by appending it.

Color each cell by its chosen payer $i$ at step $p$ and by $`D_i`$ at its mask. Call a cell bad if its mask has no forward switch for that payer to an end in this color with a nonexceptional start in the sense of Section 3. Use the payer's order. Within bad cells of one color any incoming mutual edge at $v$ gives a legal switch using a marked end witness there. Hence its start must be exceptional at the corresponding $V$. The indegree bound follows from (4). There are at most $`b_*(1+2a_* b_* T')`$ colors. Equation (2) bounds the bad mass by $`2^{-\Omega(d)}`$, since
```math
 1/128+1/32\lt \tfrac12\log_2(6/5).
```
For each good cell there is a legal switch from its mask to such an end. Equality of $`D_i`$ excludes every raw entry at least one outside $`N'_i`$. Thus we can mark **$k$ distinct positions in $`N'_i`$**, each with raw capacity at least one on this one switch. Each of them can individually pay the whole demand. One may also split it equally among the $k$ positions.

**Second test, a common end in many orders.** Partition the first $`k\lfloor m/k\rfloor`$ payload steps into groups of $k$. In one group color each disjoint cell by the ordered tuple of its chosen payers. The number of colors is at most $`b_*^k\le 2^{d/64}`$ eventually. Use their $k$ orders. Call a cell bad if its mask has no nonexceptional forward comparison in at least half the orders to one end cell of the same color. The oriented mutual graph on bad cells again has indegree at most $G$ by (4). For the common witness, a hit works for every payload in the group and the tuple fixes each source on both masks. Equation (2) gives exponentially small bad mass. In each good case at least $`\lceil k/2\rceil`$ sources have one legal switch each with the same start and end masks and the same end leaf. Their actual columns retain full rank after any $k$ physical deletions by Section 3. No assertion that these same intervals realize the large graph weights is needed.

**Simultaneity.** Sample a path with independent Bernoulli $`1/3`$ mask bits and at every stage sample a single uniform data subset of the complement of its mask. Conditional on all the other masks the cell has law $`\mu`$. Union bound over the polynomial number of steps, groups and stages. With probability $`1-2^{-\Omega(d)}`$ the two tests succeed everywhere with **the very same starting cells**. In particular at least this fraction of paths admit suitable data choices. One may intersect with the high probability event of pairs.md. If its cleaning of marks is needed too, exclude its deleted cells, of total mass at most $`b_*2^{-d/64}`$ per visited surviving prefix by CHECK Section 3. This costs another exponentially small error in path and cell probability.

For any of the chosen switches at stage $h$, its starting mask lies on the path. Every end at a later stage extends that mask. Its negative optimizer wins the earlier starting price. Thus the earlier multiplier times each such later slack is zero. **No physical negative position in the support of an earlier chosen column can occur in a later chosen column.** This applies across the two tests, even on the tiny entries. The positive payers are distinct by CHECK. Choosing one common-end group per stage gives a block diagonal submatrix after permuting the physical rows. Its rank is at least $`t\lceil k/2\rceil`$ even after deleting $k$ rows per stage. Its per-stage support size is at least $`k+\lceil k/2\rceil`$. An invertible left map preserves rank but can change the physical supports. Different groups at the same stage have no proved separation.

**Realizing the graph amounts.** The $k$ marked recipients per source in the first test remain the same physical positions when we reselect intervals. For each such recipient take a disjoint list giving at least $`T'`$ in clipped payments. Divide it greedily into $k$ consecutive groups of sum at least $`T'/k-1`$ each. Each group uses at most $`T'/k`$ since each term is at most one. Use each group's interval hull. The $k$ hulls within any one list are disjoint. Select a remaining hull of smallest right endpoint, remove its list, and discard every hull meeting it. At most one hull per other list is lost since every intersecting hull contains that endpoint. This yields one group per recipient. Allocate its clipped payments first and complete each demand from remaining capacities. This is CUT's simultaneous selection argument. Each marked edge receives at least $`T'/k-1\gt 2^{d/256}`$ for large $n$. The extra positions used to finish demands need not be stage-disjoint. We do not add the graph loads to the capacities of the single switches used to identify the marked positions.

## 5. What remains after separating stages

There are $`tmk=\Omega(n^3/\log^2 n)`$ marked source and recipient pairs with exponential amounts in one selection. For these pairs every recipient now has degree at most $m$ rather than $`tm`$. If a constant fraction can be kept at degree $B$, then $`a+b\ge a_*=\Omega(n^3/(B\log^2 n))`$ on the product presentation. The winning regime is $`B=o(n/\log^3 n)`$. The remaining task in this test is **within-stage** sharing. In CUT's network restricted to these edges the minimization separates by stage, with a single quota $k$ and the same cap $B$. A small cut here need not be small on the full graph. Conversely a small cut on the full graph has to pay at least the sum of these restricted stage optima.

On the actual $`tm`$ single-switch columns of the first test, the design parameters of [deletion.md](deletion.md) satisfy $`q\le m`$, minimum support at least $k$ and overlap zero across stages. Within a stage the overlap can cost the entire smaller support. Even after the second test, support size and rank cannot simply be multiplied. For a linear control take $`m+k`$ positions per stage and $m$ columns of successive powers $`0,\ldots,m-1`$ evaluated at $`m+k`$ distinct positive numbers, scaled to have unit sum per column. Every square submatrix keeping $m$ rows is nonsingular by the polynomial root bound. Every nonzero combination uses at least $`k+1`$ rows. Still there are only $`t(m+k)`$ rows in all and two columns in a stage have the entire common support. This checks an inference from the rank, deletion and separation data alone. It gives no lift or price identity. As in deletion.md the design theorem cannot outperform nonzero counting on any physical submatrix.

**Comparisons.** [The fixed-path lift](shared.md) at `85c78756134e512c8f20a7486f1c179f09afbd64` and [JOINT's aligned blocks](../pr-joint/core.md) at `cf89bd3b0a75b9a30477885d9f4eed140582e607` use a path prescribed before constructing the special factors. Their repeated masks need not start on that path. Our choices come after the lifts and insist on the path start. This gives no contradiction to either example. The stagewise support conclusion is also compatible with a box, which already has separate positions per stage. Adding a box before padding retains the older raw losses throughout. The mixed differences remove only a constant on the component words and the proof never infers an old zero from a small normalized payment. At a point before padding there is no negative demand, and the positive lift carries the full target cost.

CUT Section 3 treats two of three orders by bins. The mutual-pair argument uses a common random column for the count and different hit witnesses for the two directions. It permits growing tuples at the stated color cost. [CUT's later helpers](../pr-cut/helpers.md) at `0f17e35fb6ecdd08302bd59c22ffdff56e25c7d2` address exact support on other lists in a failed cut. Our graph positions can coexist with additional positive entries off that graph. The [earlier projection argument](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-083034-mask-faces.md) at `c926c8e234f3e85a22f31efb1a9298b22f01dcf1` counts subspaces fixed before a mask. Here each mixed readout acts on the physical payments at one true end and (4) permits a small error. The face and ordered-pair comparisons in pairs.md still apply. No priority claim or independent verdict on this extension.

**Checks.** [Adaptive.lean](Adaptive.lean) verifies the common-column second moment, the charging inequality with a supplied row bound, the one-bit mixture and the mixed identity. For the mixture, conditional on $A$ the pair $`(A',B)`$ outside it has probabilities $`(1/4,1/2,1/4)`$ for $`(10,01,00)`$, equivalently uniform disjoint with probability $`3/4`$ and forced $`01`$ otherwise. This gives the same weighted rectangle bound as the subset expansion in Section 2. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](adaptive.py) test 65,814 hit-free rectangles obtained by maximizing allowed columns for fixed row sets through four bits, all 512 mark sets on two bits, 1,512 mixed readings with a large constant and tiny components, and 2,184 single deletions in those algebra examples. The geometry, choice of a path, rank and assignment conclusions are hand deductions.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design
python3 -B "$d/adaptive.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Adaptive.lean")
node graph/github_math.cjs "$d/adaptive.md"
```
