# Many physical comparisons must use many different slopes

**Author candidate for signed.** Put $`D_s=s(s+1)/2`$ and $`D=D_n`$. Consider any finite scalar graph in the [all-real model](records.md), after taking the ray limit. Count arbitrary signed affine gates and fan-out as free and binary maxima as paid. This note concerns the original physical comparisons. A slope means the linear coefficient vector of the **difference of the two slots** of one comparison on an open full-dimensional cell of the earlier graph. Only realizable cells count. A strict side means that the slot difference has the specified strict sign on an open subset there.

Fix constants $`0\lt\lambda\le1`$ and $`0\le\alpha\lt1/2`$. Before choosing a price, specify at most $`\exp(n^\alpha\ln^2 n)`$ arbitrary linear spaces of slopes, each of dimension at most $`(1-\lambda)D`$. The graph and all spaces may depend on $`n`$.

**Claim.** There is one nonzero price $`u`$ at which at least

```math
\big((1-\alpha)\lambda-o(1)\big)D\log_2 n                                      \qquad (1)
```

distinct physical comparisons tie. For each such comparison, on **each** strict side there is a realizable slope outside the entire list, on a cell incident to $`u`$. More strongly, the lower bound counts comparisons still needed after replacing strict maxima by wires and comparisons that are one-sided on the chosen directional slice by their winning slots. Further exact deletions cannot bring the size of that derivative graph below (1).

**Consequences.** In a graph with polynomially many maxima, at least (1) labels each require more than $`\exp(n^\alpha)`$ spaces of dimension at most $`(1-\lambda)D`$ to cover their positive slopes, and also more than that many to cover their negative slopes. Otherwise put one small cover for one side of each exceptional label on the list, all together. For $`\alpha=0`$ one can replace this cover threshold by any fixed polynomial. In particular the same bound for $`\alpha=0`$ counts gates for which the raw input rows of their own comparison and its ancestors span more than $`(1-\lambda)D`$ dimensions. To see this write a maximum as its second slot plus the positive part of the difference. Absorb linear operations in gate order. Each comparison then reads a single raw linear form plus a combination of earlier positive parts. Its slopes lie in the span of its own raw row and those of its ancestors. This counts one physical label once even if it has many paths to the output.

This is a constraint on reuse. (1) itself is of order $`D\log D`$. There is no step multiplying the number of labels by the number of necessary spaces.

## 1. Simultaneous selection of disjoint groups

The [earlier packing argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md) at `6331afffdbd52899ec3df4bb5f01e85f8fa2f332` and its [review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md) at `3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3` handle **one** price subspace. Choosing a new face per space would not eliminate a list of gates in one derivative. The following common choice replaces the favorable single anchor and representative set in that argument.

Write $`L=\ln n`$, let $`q`$ be the largest power of two at most $`n/L^3`$, put $`t=\lfloor n^{1-\alpha}/L^9\rfloor`$ and $`\kappa=1/(100L)`$. All estimates below hold for sufficiently large $`n`$. Consider at most $`\exp(n^\alpha L^2)+1`$ symmetric vector-valued bilinear forms on $`\mathbb R^q`$, possibly with different real target spaces. For each form $`B`$, the diagonal entries are zero and the off-diagonal entries $`B(e_i,e_j)`$ span at least $`\kappa q^2`$ dimensions.

We claim there exist $`t`$ disjoint group indicators $`f_i`$ in $`\{0,1\}^q`$ such that **for every form separately**, the $`D_t`$ vectors $`B(f_i,f_j)`$ for $`i\le j`$ are linearly independent.

### Two probability estimates

If independent coordinates have maximal atom at most $`1-p`$, membership in any fixed subspace of codimension $`b`$ has probability at most $`(1-p)^b`$. Eliminate $`b`$ pivot coordinates and condition on the rest.

Let $`T`$ be any bilinear map on two coordinate spaces of dimensions at most $`q`$ whose entries span at least $`\kappa q^2/4`$ dimensions. The span of all $`v`$ with

```math
\mathop{\mathrm{rank}} T(v,\cdot)\lt \kappa q/8
```

has codimension at least $`\kappa q/8`$. Choose a basis from those vectors for their span and extend by $`b`$ other vectors. Summing ranks gives at most $`q(\kappa q/8)+bq`$ dimensions for all entries together. This proves the assertion even though the low-rank set itself need not be a subspace. Thus for a random vector as above the probability of such low rank is at most $`\exp(-p\kappa q/8)`$.

For a symmetric form on the currently unused labels with zero diagonal and at least $`\kappa q^2/2`$ dimensions of entries, a vector $`f`$ of independent Bernoulli bits of mean $`0\lt p\le1/2`$ satisfies

```math
\Pr[B(f,f)=0]\le 2^{1/4}\exp(-p\kappa q/32).                              \qquad (2)
```

Indeed a bipartition separates at least half of a basis of unordered entries, by averaging. For the two parts write $`f=(X,Y)`$ and take independent copies $`X',Y'`$. The probability of zero at all four corners is at least the fourth power of the one-corner probability. For the event indicator $`I`$, first condition on $`X,X'`$ to get the second moment of $`\mathbb E_Y I(X,Y)I(X',Y)`$. Its mean is $`\mathbb E_Y(\mathbb E_X I(X,Y))^2`$. Apply the second-moment inequality twice. On four zeros the alternating difference gives $`2T(X-X',Y-Y')=0`$ for the cross map $`T`$. The coordinates of either difference have maximal atom $`1-2p(1-p)\le1-p`$. With probability at least $`1-\exp(-p\kappa q/8)`$ the first difference gives a map of rank at least $`\kappa q/8`$. Condition on it and apply the pivot bound to the second difference. This proves (2).

### Choose the indicators in order

For each $`B`$ separately let $`H_i`$ be the span of $`B(f_h,e_v)`$ for $`h\le i`$ and **all** $`q`$ labels $`v`$, with $`H_0=0`$. At step $`i`$ use the quotient by $`H_{i-1}`$ and the currently unused labels. Take $`p=\kappa/(64t)`$ and require each group to use at most $`2pq`$ labels. Thus all groups together delete at most $`\kappa q/32`$ labels. The quotient and deletion leave rank at least

```math
\kappa q^2-tq-(\kappa q/32)q\ \ge\ \kappa q^2/2.
```

Draw independent bits of mean $`p`$ on the unused labels, zero elsewhere. The chance of exceeding the size bound is at most $`1/2`$ by Markov's inequality. Impose three more conditions simultaneously for every form.

1. The new diagonal is nonzero modulo $`H_{i-1}`$. Use (2).
2. The new map $`B(f_i,\cdot)`$ on the unused labels before this deletion has rank at least $`\kappa q/8`$ modulo $`H_{i-1}`$. Use the span estimate.
3. For every $`h\lt i`$, the new $`B(f_h,f_i)`$ is independent of $`B(f_h,f_j)`$ for $`h\le j\lt i`$ modulo $`H_{h-1}`$. Indeed the map tested at step $`h`$ has lost at most $`\kappa q/32`$ columns in rank and the existing list costs at most $`t`$ further dimensions. Its rank in this test is still at least $`\kappa q/16`$. Use the pivot bound before deleting the new group.

The sum of the failure bounds for these three conditions is $`o(1)`$ since $`p\kappa q=\Omega(n^\alpha L^4)`$, even after multiplying by the number of forms and $`O(t)`$ tests. We can fix one successful group and proceed. In a dependence take the largest first index $`h`$ occurring with a nonzero coefficient. All terms with smaller first index vanish modulo $`H_{h-1}`$, contrary to conditions 1 and 3. This proves simultaneous selection.
## 2. A common face for a list of price spaces

Take any list of at most $`\exp(n^\alpha L^2)+1`$ real price subspaces $`K`$, each of dimension at least $`\lambda D`$. Put

```math
j=\left\lfloor\frac{(\lambda-2/L)D}{D_t}\right\rfloor,\qquad
a=\log_2 q,\qquad u_0=6aq+j.
```

Here $`j=\Theta(n^{2\alpha}L^{18})=o(n/L)`$ and $`u_0=O(n/L^2)`$ for fixed $`\alpha\lt1/2`$. Reserve $`u_0`$ control labels and designate the other $`N=n-u_0`$ as data. Let $`E`$ be the space of prices supported only on pairs of distinct data labels.

We obtain a single exposed face $`F`$ with $`j`$ groups of generators, called modes. Each mode is parametrized by a word of length $`t`$. On $`E`$ the score in mode $`i`$ is exactly $`v_i\cdot p(x)`$ for a tuple $`(v_1,\ldots,v_j)=T(w)`$ of linear readings of $`w`$. The map $`T`$ is onto the full product on **each** $`K\cap E`$ separately. No common right inverse into the intersection is claimed.

**Simultaneous representatives.** Partition the data almost equally into $`q`$ buckets. For each new mode, work separately in each $`K\cap E`$ further intersected with the kernel of all previous modes' readings. Each residual dimension is at least

```math
\lambda D-n(u_0+1)-(j-1)D_t\ \ge\ D/L.
```

For every residual space take a basis of its dual from data-pair evaluations. At most $`N^2/q`$ basis pairs are internal to buckets. Pick one representative independently and uniformly per bucket. For each basis, the expected number of retained pairs is at least $`(D/L-N^2/q)(q/(2N))^2\ge2\kappa q^2`$. Changing one pick changes the count by at most $`q`$. The chance of fewer than $`\kappa q^2`$ retained is at most $`\exp(-\kappa^2 q/2)`$. For instance expose picks in sequence and use the conditional expectations of the count. Each increment has conditional mean zero and lies in $`[-q,q]`$, so by the chord bound for the exponential its conditional exponential moment at $`s`$ is at most $`\cosh(sq)\le\exp(s^2q^2/2)`$. Multiply the bounds and use $`s=-\kappa/q`$ for the lower tail. Since $`\kappa^2 q`$ dominates $`n^\alpha L^2`$, there is one representative choice good for every residual space.

Apply Section 1 to the forms whose off-diagonal entries are the pair evaluations on those representatives in each residual dual. In this mode keep the selected representatives, identifying bits within each of the $`t`$ groups, and pin other data to zero. The resulting singles are the internal pair sums, namely half the diagonal vectors, and the pairs are the cross sums. Their independence in every residual dual makes all new readings onto on each old kernel. Correct the new values inside that kernel after realizing the old readings. This proves joint surjectivity by induction, allowing repeated use of a data label across modes.

**Realization as a face.** Use the conditional equalities and permutation wiring of the [reviewed construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md#one-quadratic-exposure). Here are the details to specify which extra directions it may introduce.

* Use $`j`$ mode bits with exactly one set. Any fixed binary condition on the mode is now a linear form $`d`$ on these bits. For a data bit $`x`$ with activity $`d`$ and its bucket proxy $`y`$, charge $`x-2xy+dy+2(1-d)x`$. When active this equals $`(x-y)^2`$. When inactive it is $`x(3-2y)`$. Pin the proxy by a conditional linear penalty when its bucket has no active bit.
* For an equality of bits $`x,y`$ enabled by $`d`$, use a fresh bit $`z`$ with penalty $`d(x+y)+5z-3dz-2z(x+y)`$. If enabled this is $`(x-z)^2+(y-z)^2`$. Otherwise it vanishes exactly for $`z=0`$.
* Permute the proxy wires so that the groups occupy consecutive intervals in a prescribed order, with unused wires last. A fixed wiring on $`q=2^a`$ wires uses $`2a-1`$ layers of two-wire switches. For two wires use one switch. For more wires pair the inputs and the outputs. The permutation gives a degree-two bipartite multigraph between the pairs. Alternating colors on its cycles divide it into two permutations on half as many wires, implemented recursively between the first and last switch layers. Enable two of four equalities per switch for the mode. Enable equality between consecutive final wires exactly within each group.
* The $`2aq`$ wire bits, $`2q(2a-1)`$ switch relays, at most $`q-1`$ final relays and $`j`$ mode bits fit the reservation. Pin unused controls to zero. Add the square of the mode-count error times one plus the sum of absolute expanded coefficients of all other penalties including constants. The combined penalty is strictly positive on invalid modes and is a sum of nonnegative terms otherwise.

Negate this quadratic and omit its constant. Its maximizers form the required proper face. Every word in every mode extends and every maximizer has the prescribed data. On $`E`$ all control coordinates are unpriced. In particular the all-zero data word has zero value in every mode.

## 3. Why the derivative cannot use the listed slopes

For the listed slope spaces $`V`$ take $`K=V^\perp`$, and include the full price space as well. Apply Section 2. Choose **any** linear right inverse $`I`$ of $`T`$ into $`E`$. Let $`A`$ be the linear span of differences of vertices of $`F`$. Then

```math
A\cap V\ \subseteq\ E^\perp\qquad\text{for every listed } V.                \qquad (3)
```

Indeed on $`E`$ every linear combination of these differences acts as a functional on $`T(w)`$ by the mode readings. If it belongs to $`V`$, it vanishes on $`K\cap E`$, which already realizes all $`T(w)`$. Hence it vanishes on $`E`$. This argument does **not** require that the control-only part of $`A`$ avoid $`V`$.

Choose $`u`$ exposing exactly $`F`$ and generic in $`A^\perp`$ with respect to the finite set of open-cell comparison slopes. The exposing prices are relatively open there, by the strict inequalities for all vertices outside $`F`$. For every such slope $`b`$, $`b\cdot u=0`$ now implies $`b\in A`$. At a comparison tied at $`u`$, every open-cell gap slope incident to $`u`$ satisfies that equality by continuity.

Differentiate at $`u`$ along directions $`I(v)`$. If a tied comparison's derivative gap is positive somewhere on this slice, approach $`u`$ along that ray. The gap is strictly positive for sufficiently small positive steps. A finite polyhedral subdivision by earlier comparisons gives an incident full-dimensional cell whose closure contains a sequence of these points, passing to a subsequence. The linear gap on it has slope $`b`$ with $`b\cdot I(v)\gt0`$, and its positive side is realizable on an open set. By (3) this slope lies outside every listed space. The negative sign gives the same conclusion on the other side. All sign tests refer to the original graph, before any simplification.

The derivative computes

```math
 h_F(I(v))=\max_{1\le i\le j} h_{C_t}(v_i).
```

Strict comparisons become wires. If the derivative gap never takes both signs one can substitute a single slot valid everywhere on the slice. These substitutions preserve subsequent signals in topological order. The remaining binary maxima retain distinct original labels and have the two required incident slopes.

**Count in the common slice.** This maximum is support of the convex hull of $`j`$ copies of $`C_t`$ on disjoint coordinate blocks. From [overlapping orders](blocks.md) there are at least $`2^{D_t\log_2 t-O(t^2)}`$ faces available per copy with **positive** exposing value. Indeed the dropped constant in $`A-MH`$ raises the maximum from zero to $`M\gt0`$. Normalize these prices independently to value one. All modes now tie and none of their selected faces contains zero. The exposed face recovers each selection by intersection with its coordinate block, since every selected point in any other block has positive price there. This yields log face count at least $`jD_t(\log_2 t-O(1))`$. Apply [the record bound](records.md#3-signed-scalar-work) in dimension $`jD_t`$ to the remaining graph. The binomial correction is $`O(jD_t\log\log n)`$ unless the graph already exceeds $`D\log_2 n`$. Since $`jD_t=(\lambda-o(1))D`$ and $`\log_2 t=(1-\alpha)\log_2 n-O(\log\log n)`$, this proves (1).

## Limit of the inference

For a single admissible space the earlier construction could tailor its groups and order to that space. Intersecting all the price spaces instead can leave only zero, already for two complementary coordinate spaces. Here the same data readings are onto separately and only the single slice $`I`$ is evaluated. Precision of a finite price box, a cost to construct the slice, and the size of an arbitrary pair of lifts are outside the result.

A wide slope family need not require a large number of **private** predecessors. For example the function $`\max(z,\sum_i\max(0,x_i))`$ has a last comparison with exponentially many open-cell slopes after a linear number of optional independent choices. Those slopes lie in a single small span if extra unused coordinates are appended. Even with no extra coordinates, many later gates could reuse all the same choices. To exceed $`D\log D`$ by slope diversity one still needs an incompatibility between the required families of slopes at **different** gates under sharing.
**An explicit stress test.** Take $`m`$ real variables, one more price $`z`$ and $`b=\lceil m\log_2 m\rceil`$ for $`m\ge2`$. Put

```math
S=\sum_{i=1}^m\max(0,x_i),\qquad H=\sum_{j=1}^b\max(0,S-jz).
```

All $`b`$ final gates reuse the same $`m`$ choices. On each open orthant with nonempty positive set $`A`$ each such gate has slope of the slot gap $`(\mathbf1_A,-j)`$ on both sides. Set $`z=S/j`$ there. All other final comparisons are strict, so this wall makes a genuine scalar kink. For fixed $`j`$ a linear space of dimension $`r`$ contains at most $`2^r`$ of these slopes by projection on $`r`$ independent coordinates. Thus for any fixed fractional rank deficit, **each** of these gates needs exponentially many such spaces even though the whole graph costs only $`m+b`$. An unused coordinate can put all ties at a nonzero price. This is a sum of supports of simple pyramids over cubes, with integral, generally nonbinary slopes. It refutes multiplying the two costs on the basis of slope diversity alone. It does not preclude using the specific incidences of the correlation family.

## Comparison and checks

The earlier packing and review above are the nearest inputs for the group construction, placement and rank accounting. Their single-space conclusion permits changing the face with the space. The use of two independent copies on each side in (2) is classical decoupling. Compare [Kwan and Sauermann, December 2023 v1, `2.2 and footnote 8](https://arxiv.org/pdf/2312.13826v1#page=6), also [published in Compositio](https://doi.org/10.1112/S0010437X25102789). Their central scalar concentration problem involves Rademacher inputs. Here the estimate uses the span of vector-valued entries and sparse bits to obtain an exponentially small exception for many simultaneous quotients. The local semantic and academic searches included quadratic Littlewood–Offord, decoupling and independent group sums. The [snapshot limitations](records.md#comparison-and-limits) apply. The preprint had no resolved CS node. No priority claim or new external theorem premise.

[StarRank.lean](StarRank.lean) proves the dimension budget for the sum of the star ranges, given their individual ranks on the two parts of an extended basis. On Lean 4.19.0 `#print axioms StarRank.spanBudget` reports `propext`, `Classical.choice` and `Quot.sound`. The choice of the basis, probability bounds, placement, derivative and counting conclusions are hand proofs. [readings.py](readings.py) tests two six-dimensional subspaces intersecting only in zero on one common pair of modes, with 11,664 signed evaluations. The rectangle test has 24 zero corners among 64 possibilities, 230 all-zero rectangles and 1,584 zero mixed differences among 4,096 rectangles. It also checks both local control penalties and 3,060 distinct hinge directions. These checks have no asymptotic force. No independent review is claimed.

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records
python3 -B "$T/readings.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/StarRank.lean"
)
```
