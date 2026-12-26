# One added native edge between hard comparisons

Fix a simple subcubic bipartite host of side $h$ with $m$ essential flags and at least one perfect matching. Write $g$ for its matching predicate. Take any two laws $`Y,Z`$ supported on its yes and no inputs. Use [the directed positive gap](wires.md) and set
```math
\delta=\mathbb E|Z|-\mathbb E|Y|,\qquad \Delta_s(Y,Z)\le\epsilon . \qquad (1)
```
Here $s$ is an absolute number of gates. The construction preserves the gap of each forward component at **every** absolute price. In applications $s$ and $`\epsilon`$ must be chosen using the new native edge count $N$.

## Four laws

Set $`v=8(m+2)`$, $`N=\binom v2`$, $`k=v/2`$. Use two independent selector vertices, one common set of $m$ leaves, a further vertex $u$ and $`b=k-h-2`$ fillers. Keep these pairs.

* Make the fillers universal on this block. Make two leaves adjacent exactly when their host edges have disjoint endpoints.
* Join $u$ to every leaf. The edge from selector $i$ to $u$ is bit $`c_i`$. The edge from this selector to leaf $e$ reads flag $`x_{ie}`$.
* Selectors are nonadjacent. All remaining vertices are isolated. Indeed the number used is $`b+m+3=k+m-h+1\le v`$.

A clique reaching $k$ takes every filler, exactly one selector, $u$ and exactly $h$ leaves. These are separate upper bounds summing to $k$. Its leaves give a perfect matching in the flags of that selector, and the edge to $u$ must be high. Conversely a matching at an enabled selector gives such a clique. The full predicate is
```math
(c_1\land g(x_1))\lor(c_2\land g(x_2)). \qquad (2)
```
Every labelled edge here is a distinct native coordinate. This is the [reviewed selector construction](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md#finite-projection) with one additional required vertex.

Draw $`Y_1,Z_1,Y_2,Z_2`$ independently with the indicated laws. Set the following four graphs **in one experiment**. The expected weights in the last column omit the same constant $C$ at every position. Write $`a=\mathbb E|Y|`$.

| Law | First slot | Second slot | $`(c_1,c_2)`$ | Expected weight less $C$ |
|---|---|---|---|---|
| $`P_1`$ | $`Y_1`$ | $`Y_2`$ | $`(1,0)`$ | $`2a+1`$ |
| $`Q_1`$ | $`Z_1`$ | $`Y_2`$ | $`(1,0)`$ | $`2a+\delta+1`$ |
| $`P_2`$ | $`Z_1`$ | $`Y_2`$ | $`(1,1)`$ | $`2a+\delta+2`$ |
| $`Q_2`$ | $`Z_1`$ | $`Z_2`$ | $`(1,1)`$ | $`2a+2\delta+2`$ |

Here $`C=\binom b2+b(m+3)+m+c`$, with $c$ the number of disjoint unordered host-edge pairs. There are $`2(m+1)`$ variable positions. The other $`N-C-2(m+1)`$ coordinates are zero. In particular the future yes word already contributes its weight at the first position. Every displayed weight is exact if each source law has one weight.

Equation (2) gives the four required signs. In the first forward comparison condition on $`Y_2`$, and in the second condition on $`Z_1`$. These are common indices on the respective signs. At each index (2) reduces to $g$ on the **whole cube** of the active flags. The active laws remain the given $`Y,Z`$ by independence. Any native test pulls back by substitution without cost, and every original test is available on the corresponding selector wires. The gap is thus exactly the source gap for each component. It is also exactly that gap after mixing in this fixed labelling, by the same representative wires.

In the middle, the very $`Q_1`$ and $`P_2`$ of the two forward comparisons have the **same data** $`(Z_1,Y_2)`$. Just the edge from the second selector to $u$ rises. Thus $`Q_1\le P_2`$ in this coupling, with Hamming distance exactly one. It follows that
```math
\Delta_t(Q_1,P_2)=0\quad\text{for all }t,\qquad \mathbb E|Q_2|-\mathbb E|P_1|=2\delta+1 . \qquad (3)
```
The middle comparison passes even all increasing functions. Its increment is the least possible for an increasing coupling between disjoint sign classes. The two endpoint increases are each exactly $`\delta`$. There is no error sum in (3).

Uniformly relabel the vertices together if invariance is desired. Each forward component may include the relabelling in its index and still has the same gap. The mixed forward gaps are at most that gap. The ordered coupling persists and each native edge has middle increase $`1/N`$ in expectation. No conditioning or replacing of either interior law is involved.

## Many slots in the same graph

For any $`v\ge 8(m+1)`$ take $`A=\lfloor v/4\rfloor`$ independent selectors and $`T=\lfloor v/(4(m+1))\rfloor`$ panels of $`m+1`$ vertices each. Each panel is a copy of the leaves and its own vertex $u$. No edges run between panels. Use $`b=\lceil v/2\rceil-h-2`$ common fillers. These fit since $`A+T(m+1)\le\lfloor v/2\rfloor`$. Put one slot, including its own control edge, on each selector-panel pair. Any clique meeting threshold uses just one panel because its $`h+1`$ nonselector, nonfiller vertices must lie there. The cap in each panel is $`h+1`$ and requires its $u$. Thus the predicate on all $`AT(m+1)`$ distinct positions is the OR of the enabled slot answers. The fixed ones now number
```math
C=\binom b2+b(A+T(m+1))+T(c+m).
```
All other coordinates, including unused slots, can be pinned zero.

Order any $`1\le K\le AT`$ slots. Draw independent $`Y_i,Z_i`$ for them. At pair $i$ enable exactly the first $i$ slots. Use $`Z_j`$ for earlier slots, $`Y_j`$ for later slots, and $`Y_i,Z_i`$ respectively on the current one. Every intervening link adds exactly one edge. Every forward component, freezing both the past and future data, has the gap in (1). Therefore
```math
AT\ge \frac{N}{32(m+1)},\qquad \mathbb E|Q_K|-\mathbb E|P_1|=K\delta+K-1 . \qquad (4)
```
The capacity uses the two floor bounds by half their arguments and $`2N\le v^2`$. With fixed source weights $a$ and $`a+d`$ the initial native weight is $`C+Ka+1`$. The entire list lies within a span $`Kd+K-1`$ above it.

[Sheshadri v2, Theorem 17, p. 30](https://arxiv.org/pdf/2608.07611v2#page=30) and [the earlier native lists](https://github.com/amcnamara/research-complexity/blob/e80f7138002213b24dae4296ec371d2fa3d5e5b9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/native.md#packing-and-the-first-list) use a zero suffix. Growing a whole next yes word then costs its weight. The change is to sample the suffix on yes words at the outset and withhold just one edge of each unused slot. Equivalently apply the product idea to $`c\land g(x)`$ with a common random lower input $`(0,Y)`$ on the suffix. Independence from the current word permits conditioning on this suffix. The fixed native coordinates realize each such control at unit cost.

This requires $`K(m+1)`$ distinct bits. It cannot alone beat the $`N/\log N`$ order at arbitrarily high polynomial prices. A small gain per transition and a large number of available transitions are different requirements.
