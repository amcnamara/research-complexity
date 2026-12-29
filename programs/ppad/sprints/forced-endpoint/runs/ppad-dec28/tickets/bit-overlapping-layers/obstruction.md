# Overlapping copy tests resist every bounded-locality change of names

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md).** The [separating phase](https://github.com/amcnamara/research-complexity/blob/056a5f8f2de073760d56d0f90ef81303dc610d91/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/comparison.md) cannot be dropped in general. A polynomial-time printable family of unary proposals with all answers blue has the following property.

Fix **any** positive forward and inverse locality bounds $`a,b`$. At all sufficiently large dimensions of the family, for **every** bijection $H$ of the vertex cube with those bounds, and **every** order chosen after seeing the instance and $H$, the exact residual width of the renamed nonzero endpoint predicate is at least

```math
2^{\Omega_{a,b}(m^{1/(512ab)})}.
```

For the interpretation by conjugated proposals require that $H$ fix zero and the colour coordinate. The width proof applies even without those restrictions when transporting the predicate itself. The maps may be nonlinear and need no uniformity. No auxiliary coordinates are added. The [graph proof](graphs.md) also gives an existence bound with exponent linear in $m$.

The predicate concerns **vertex labels**, with the description fixed. Its width in an order is the maximum, over cuts, of the number of distinct functions of the remaining bits obtained by fixing a prefix. Equivalently these are the states needed in a deterministic layered read-once scan, with rejection counted if present. A diagram skipping variables still needs distinct nodes or terminals for distinct residuals at a cut. This is a structural lower bound. The promised answer is constant on the family.

## The unary pair

Use a simple connected bipartite graph $`G=(L,R,E)`$ with $n$ vertices on each shore, degrees two or three, and $`5n/2\le M=|E|\le3n`$. Index each shore separately by $`[n]`$. The vertex word has a colour bit and one bit per edge, $`m=M+1`$. Write $`r_i=[i=1]`$ on the left. Choose an edge $`\pi_i`$ at each left vertex $i$ and an edge $`\rho_j`$ at each right vertex $j$ whose left endpoint is different from one. The degree assumption permits this. Both proposals set colour to zero. At edge $`e=(i,j)`$ use

```math
S(x)_e=r_i\oplus x_{\pi_j},\qquad P(x)_e=x_{\rho_i}.
```

The anchor subscripts deliberately cross the two index sets. Each input is used at most six times across both proposals. For a blue word $x$, subtract the common offset by writing $`\bar x_e=x_e\oplus r_i`$. The two fixed sets, including colour, are

```math
U=\mathrm{Fix}(PS)=\{A(u):\overline{A(u)}_{ij}=u_i\},\qquad V=\mathrm{Fix}(SP)=\{B(v):\overline{B(v)}_{ij}=v_j\}.
```

Here $u,v$ range over all independent bits of their respective shores, and the displayed coordinates run only over edges. Indeed the compositions output $`x_{\pi_i}`$ and $`r_i\oplus x_{\rho_j}`$ respectively. Each is a projection onto its indicated set. Also $`P(0)=0`$, $`S(0)=A(0)=B(0)\ne0`$ and $`P(S(0))=0`$. Connectedness makes the intersection exactly the two constant assignments in offset coordinates. In particular the first step reaches an internal word. A common word rules out any separating phase, even after a bijection.

Every mutual edge starts in $U$ and ends in $V$, and $S,P$ give inverse bijections between them. This accounts for every component. The endpoints are their symmetric difference, with the original zero $`A(r)`$ deleted from the answer set. Thus $`2^{n+1}-5`$ answers remain, all blue. Let $F$ denote their indicator and $`D=F\circ H^{-1}`$. We prove the bound for $D$ directly, including cancellation at both common words.

## A stronger statement about products across blocks

Put $`k=ab`$, $`s=2k`$, $`\epsilon=1/(64k)`$. Let $B_0$ grow with $n$, with $`B_0\le m`$. Assume the following graph condition.

> Every edge set of size at most $`aB_0`$ has a forest containing at least a $`1-\epsilon`$ fraction of its edges.

For any fixed partition of the new coordinates into blocks of size at most $`B_0`$, a box is a product of arbitrary allowed bit patterns, one set per block. **Every exact cover of the ones of $D$ by boxes for that partition has at least $`2^{\Omega_{a,b}(n)}`$ boxes.** Overlap between boxes is free. The partition and the cover can depend on $H$.

This suffices. Split any order into $`q=\lceil m/B_0\rceil`$ consecutive blocks. For width $w$, grouping accepted words by their $`q-1`$ boundary states gives at most $`w^{q-1}`$ boxes. Taking a whole block from any word in one group preserves its transitions between the indicated states and acceptance in the last block. Consequently $`\log_2 w=\Omega_{a,b}(B_0)`$ whenever the hypothesis holds for the block sizes used below.

## 1. A small cover would allow independent choices in each block

Write $`T_j`$ for the old edge names used by new coordinate $j$ of $H$, omitting the fixed colour. Write $`J_e`$ for the new names used by old edge $e$ of $`H^{-1}`$. Thus $`|T_j|\le a`$ and $`|J_e|\le b`$. A block mixture of the left layer takes each block of $`H(A(u))`$ from its own assignment of the left labels. Define right mixtures using $`H(B(v))`$. Read any mixture back by $`H^{-1}`$ and subtract the edge offsets. No such mixture is initially assumed valid.

Suppose there are $C$ boxes. We claim that, unless $`\log_2 C=\Omega_{a,b}(n)`$ already, we can pin $`O_{a,b}(1+\log_2 C)`$ labels to **zero** on each shore such that the following holds.

* On every left mixture respecting the pins, the recovered offset bits agree on edges incident at each left vertex.
* On every right mixture respecting the pins, they agree at each right vertex.

We need only these equations. A recovered mixture can be a common word, the original source or a word of unspecified colour.

Prove the left assertion first. Start without pins. A tested equation compares two recovered offset bits at edges with a common left endpoint. Its support consists of the left labels queried anywhere in the two inverse lookups followed back through $H$, with pinned labels omitted. This is the union over all blocks, of size at most $s$. Call the equation active if some allowed mixture fails it. Empty supports cannot be active since the diagonal mixture of the common zero labels satisfies every equation.

In one round take a maximal packing of active equations with pairwise disjoint unpinned supports. Suppose its size is $t$. If at least $`n/4`$ labels have already been pinned, stop and use the bound from the preceding rounds. Otherwise choose two edges with a common **right** endpoint and distinct unpinned left endpoints. Such a pair exists since the unpinned left vertices have more than $n$ incident edges. Give their left labels different values and choose the first so the corresponding old raw edge bit is one. This excludes both $V$ and the deleted zero. Freeze all unpinned data labels used in reading back these two bits, at most $s$ labels, to consistent values. This freeze is only for the counting argument. Every mixture of the resulting words still fails the opposite test and differs from zero, since both recovered bits are fixed.

Omit the at most $s$ packing members meeting those temporary labels. On the remaining disjoint supports allow **all** patterns independently, holding other labels fixed. Every diagonal word is accepted. In any one covering box, for each retained equation at least one pattern on its support must be missing among the diagonal assignments in that box. Otherwise choose, block by block, diagonal words in the box matching the local patterns of a failing mixture. The resulting word still belongs to the box, violates the left equation, and fails the opposite test by the temporary freeze. This contradicts acceptance. It does not matter which patterns outside the support were used by the original failing mixture.

Each such omission costs a factor at most $`1-2^{-s}`$ because the supports are disjoint. Counting diagonal assignments in the cover gives

```math
1\le C(1-2^{-s})^{\max(0,t-s)},\qquad t\le s+\frac{\log_2 C}{-\log_2(1-2^{-s})}.
```

Discard the temporary freeze. Permanently pin the union of the **whole** packing to zero. Every still active equation was active before and has lost at least one free label by maximality. In at most $s$ rounds there are no active equations. The pin count on each shore is at most $`s^2`$ times the displayed bound on $t$, including in the early-stop case. The right argument interchanges the shores, choosing the two temporary edges at one left vertex. This proves the claim without any bound on fan-out.

## 2. How much of the graph a block can use

For block $I$ and old edge $e$ form the demand

```math
T_{e,I}=\bigcup_{j\in J_e\cap I}T_j,\qquad G_I=\bigcup_{e\in E} T_{e,I}.
```

Here $`G_I`$ denotes an edge set on the original two shores. It has at most $`aB_0`$ edges. Weight each of its edges by the number of demands in that block containing it. The total weight over all blocks is at most $`kM`$ since each inverse row uses at most $b$ new names in total.

In each block inspect edges in decreasing weight, retaining an edge unless it closes a cycle. In every prefix this gives a maximal forest, hence a maximum-cardinality forest of that prefix. The graph condition bounds the fraction of omitted edges by $`\epsilon`$ in **each** prefix. Summing the prefix counts with coefficients equal to successive weight drops bounds the omitted weight by $`\epsilon`$ times the block weight.

Root the remaining trees. Put $`l=64k`$. Delete parent edges whose child depth lies in the cheapest residue class modulo $l$, losing at most another $`1/l`$ fraction of the original block weight. Include isolated vertices. Each resulting forest $`Q_I`$ has components of diameter at most $`2l`$.

Retain an original edge $e$ for comparison only if $`T_{e,I}\subseteq Q_I`$ for every block. Each lost comparison can be charged to at least one omitted occurrence. Thus at most $`(\epsilon+1/l)kM=M/32`$ comparisons are lost. The weight accounting permits a single old coordinate to occur in many new rows and a new row to be read back many times.

## 3. Two incompatible values on one component

Choose the constant in the assumed small bound on $`\log_2 C`$ sufficiently small, depending only on $a,b$. With $`R_0=4kl`$, the two pin sets together have size at most $`2^{-R_0}n/128`$ for sufficiently large $n$ by Step 1. In particular neither early stop occurred. Delete from the comparison graph the radius-$`R_0`$ neighbourhoods of all pins, measuring distance in the original graph. A degree-three ball has at most $`3\cdot2^{R_0}`$ vertices. At most $`9n/128`$ further comparisons are lost. There remain at least

```math
(31/32)(5n/2)-9n/128\gt 2n/(1-\epsilon)
```

edges. Some connected component therefore has more than $`aB_0`$ edges. Otherwise the graph condition would give disjoint forests totalling more than $`2n`$ edges. Since $`B_0`$ grows and degrees are bounded, choose two vertices $x,y$ of this component at original distance greater than $`R_0`$.

For each block assign one bit to every vertex of the two shores. The left values supply that block's left mixture and the right values its right mixture. Respect the pins. By Step 1 each vertex has a well-defined recovered label from its incident edges, using the mixture of its own shore. Two observations give the contradiction.

1. **Agreement.** If in each block the assigned bits are constant on each component of $`Q_I`$, then the two recovered labels agree across every retained comparison edge $e$. Indeed for every queried $`j\in J_e\cap I`$, the two mixtures' old inputs to row $j$ agree on each edge in $`T_j`$ by the component condition. Both use the same offset and colour. Thus each queried new bit is identical and the inverse row returns the same value. The recovered labels at $x,y$ must coincide.
2. **Local recovery.** At each of $x,y$ choose one incident edge. On its own shore the recovered label uses at most $k$ original data labels across all blocks, namely the shore endpoints of the demanded edges. This set includes the vertex itself, since on diagonal assignments recovery returns that vertex's arbitrary input label. Let $D_0$ be the union for the two vertices. Then $`|D_0|\le2k`$. If all blocks agree with one assignment on $`D_0`$, recovery at $x,y$ gives that assignment's two bits, regardless of other labels.

Join two members of $`D_0`$ if they share a component of any one $`Q_I`$. Let $X$ be the component of $x$ in this auxiliary graph. It excludes $y$, since a simple path has at most $`2k-1`$ steps of original distance at most $`2l`$ each. Even one more such step cannot reach a pin from $X$. In each block put one on the entire forest components meeting $X$ and zero elsewhere. This respects all pins. On $`D_0`$ every block now agrees with the indicator of $X$. Agreement forces equal recovered labels, while local recovery gives one and zero.

This proves the cover lower bound. It uses the same $H$ in both layers. It allows unrelated data on different blocks and never assumes that a phase can be inferred from an internal word.

## Comparing the two observables

Let $`w_{UV}`$ be the residual width of the ordered pair of transported membership bits and $`w_F`$ that of the transported allowed predicate, in the same order. Taking the exclusive OR and tracking the single forbidden word gives $`w_F\le2w_{UV}`$. Step 1 proves hardness directly for the exclusive OR with the deletion. A lower bound on the pair alone would not imply it. Each original test separately has constant width in its own order by grouping the copies at a vertex. On the [linear-exponent examples](graphs.md) both joint widths have logarithm $`\Theta_{a,b}(m)`$ in every order. The statement does not require either individual membership test to be expensive in all orders.

## Formal coverage

[Splice.lean](Splice.lean) checks the missing-pattern implication for a product set (`missing`), recovery when the queried labels agree with a diagonal assignment (`diagonal`), propagation of equality through a retained comparison (`transport`), and the incompatibility of a retained path with the marked support (`incompatible`). The last lemma takes valid splices, component names and the stated closure and pin separation as hypotheses. Counting the packing, constructing the forests and distant supports, realizing the unary pair, and the asymptotic estimates are hand proofs. Lean 4.19.0 reports no axioms for `diagonal` or `transport` and only `propext`, `Classical.choice` and `Quot.sound` for `missing` and `incompatible`.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Splice.lean")
```
