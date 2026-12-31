# Changes forced by one register product

**TRANSFER · author theorem.** In the [secondary test (1)](slices.md) take any one strict primary with a Boolean input $a$ of weight at least two. Take the low bit and any retained bit $b$ outside the selected inputs. Use the arbitrary retained perturbation and the price of that one product. We obtain a constraint on original positive inequalities and, independently, on physical maxima. It holds after redesign. There is no assumption on the size of the negative side or on joint winners.

On a word $X$ let $`f(X)=b\,(\sum a_i x_i\bmod 2)`$. Write

```math
 H=\mathrm{conv}\{(p(X),f(X))\},\qquad g(X)=f(X)-L(p(X))
```

for **any** affine $L$ of the retained coordinates, chosen even after seeing the implementation. There are families of changes along edges of $H$ on which both $f$ and $g$ change strictly. The edges all have one common endpoint. Orienting from that endpoint, even the sign of each of the two changes is fixed throughout the family.

* For lifts, project the entire primary faces to the retained display and the one register product. Denote the resulting polytopes by $`R',Q'`$. Then $`R'=H+Q'`$ by (1) on all prices and uniqueness of convex bodies from support. In the **given positive lift**, take differences of original row slacks between lifts of the two ends of corresponding parallel edges of $`R'`$, as specified below. At least $`\Omega(d^2\log d)`$ different original rows change across the family. At cubic storage their changes span at least $`\Omega(d^2)`$ dimensions **in the kernel** of the displayed projection.
* For a signed graph computing the physical support, first differentiate at the primary and restrict to the indicated prices. This leaves a graph of physical gates computing $`h_H`$. Use differences of backward coefficients on its two slots per gate, from open executions on the two sides of the edges. At least $`\Omega(d^2\log d)`$ different physical gates have a changing coefficient. At cubic size the same lower bound of $`\Omega(d^2)`$ holds on the kernel dimension. This counts changes in backward coefficients, not necessarily switches of the gate itself.

Here the kernel dimension means the dimension of the intersection of the span of the differences with the kernel. Individual differences project to nonzero directions. There is also one common secondary price with $`\Omega(d^2)`$ changing rows tight throughout its positive preimage, or changing gates strict there, respectively. The price may depend on the model. At cost $`O(d^2\log d)`$ both kernel and individual price conclusions strengthen to $`\Omega(d^2\log d)`$. We give the finite inequality and a limitation on using any of these counts additively.

## A pyramid with prescribed changes

A three-bit restriction with only two selected inputs and $b$ free has cubic coefficient $-2$ in $f$ when the other inputs are zero. Subtracting a quadratic cannot make it constant. On this restriction take two words with unequal $g$ and opposite $f$. Indeed if every cross pair had equal $g$ then $g$ would be constant. This step fails for unit selectors, where $`f=x_i b`$ is already a displayed single or pair.

Keep the first word $z$ as apex. Around the second word freeze $b$ and every selected input. The product is now constant, opposite to $`f(z)`$. On this cube $g$ is quadratic. Set $`k=\lfloor(d-u-1)/9\rfloor=\Theta(d)`$. We can free $k$ bits on a subcube on which $g$ stays strictly to one side of $`g(z)`$.

Indeed this is immediate for constant $g$. Otherwise rescale its range to $[0,1]$, reversing if necessary so the similarly transformed threshold is at least $1/2$. Begin at a minimum of the transformed function. Take nine disjoint blocks of size $k$. If in each block one could reach at least $1/2$ by changing only that block, let nine independent bits trigger those particular changes. The resulting quadratic $h$ on nine bits takes values in $[0,1]$, with $h(0)=0$ and each $`h(e_i)\ge1/2`$. This contradicts uniform averaging,

```math
 4\,\mathbb E h=h(\mathbf 1)+\sum_i h(e_i)\ \ge\ 9/2 .
```

The identity follows term by term on linear and squarefree quadratic monomials. Use a block where the threshold cannot be reached.

The hull of this base and the apex is an exposed face of $H$. On the fixed positions of the base take mismatch bits with its fixed pattern. Some such position differs at the apex, and we call its mismatch bit $`\lambda`$. Penalize by a negative square every deviation of a fixed position's mismatch bit from $`\lambda`$ times its mismatch at $z$. On each free bit also subtract $`\lambda`$ times its mismatch with $z$. These are all allowed scores up to constants. The zero set is exactly the base at $`\lambda=0`$ and the apex at $`\lambda=1`$. The base is an affine copy of $`C_k`$ with constant last coordinate. Its apex is outside its affine hull. Any exposed base face joined to the apex is exposed in $H$, by giving the apex the base optimum with a multiple of $`\lambda`$ and scaling the zero-set penalty large enough. This works with either sign and any prescribed finite coefficient on the register product, which is constant on the base. In particular the segments from the apex to each base word are edges.

## Large faces with independent edge directions

We modify the [supervisor's ordered prefixes](https://github.com/amcnamara/research-complexity/blob/fe9030ddeae05df18f959085b8d8bd16d0da82c2/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) to include **all double selectors**. Split the $k$ free labels into $p$ selectors and $q$ payload labels, with $`p+q=k`$, $`p\ge1`$, $`q\ge2`$. Let $I,Y$ denote the two sets of ones. Put $`l=|I|`$, $`s=|Y|`$. For each selector independently order the payload and let $`a_i(j)`$ be its one-based position. With $`M=q^2+1`$ score the base by

```math
 M\left(l-\binom l2\right)+s^2-\sum_{i\in I}\sum_{j\in Y}(2a_i(j)-1).
```

With one selector equality at $M$ requires and suffices that the payload be a prefix, since the first $s$ odd numbers sum to $`s^2`$. With two, the odd sums total at least $`2s^2`$, giving equality precisely for empty payload. Other selector counts give at most $`q^2`$. The winners recover each order from its prefixes. Their displayed points in the free coordinates are linearly independent. Read each double selector on its own pair coordinate. Within each remaining chain take successive differences over its initial point. These give the distinct unit increments on the corresponding selector-product coordinates, leaving just the singleton selectors.

Write $`D_j=j(j+1)/2`$. There are $`(q!)^p`$ distinct joined faces $F$, each with

```math
 B=p(q+1)+\binom p2=D_k-D_q
```

independent apex edge directions by affine independence of the base winners and separation by $`\lambda`$. The full pyramid has dimension $`D_k+1`$, since the zero, single and double words span the base affinely. Denote a price exposing exactly $F$ by $`w_F`$. For each incidence of $F$ and one of its base winners $X$, use the edge to $X$. The same geometric edge may be used several times with different witnesses.

## A common count with two independent implementations

For each incidence form a vector $`c_{F,X}`$ as below. Let $J$ be the set of coordinates changing on at least one vector, $`N=|J|`$, $E$ their joint span and $`s=\dim E`$ (reusing $s$). In each implementation there is a single linear map $A$ on $E$ carrying each vector to a nonzero multiple of the indicated edge direction. Put $`e=\dim(E\cap\ker A)`$. At each $`w_F`$ mark coordinates as specified below, and let $`W_F\subseteq E^*`$ be the span of their restrictions. We will verify

1. the marked coordinates vanish on all the vectors for $F$,
2. if all the vectors for $F$ vanish on the marks of another face $`F'`$, then $`F\subseteq F'`$.

Thus the $`W_F`$ are distinct. Choose a basis of coordinate restrictions for each. Only coordinates from $J$ can enter. For $`l_*=\max_F\dim W_F`$ the two properties give

```math
 (q!)^p\ \le\ \sum_{j=0}^{l_*}\binom Nj,\qquad\space
 l_*\le s-B\le e+D_q+1 .                                      \qquad (9)
```

Indeed the vectors at one face have rank at least $B$ by their images. The entire projected span has dimension at most $`D_k+1`$. A basis drawn from one list determines its span across **all** prices. This last step adapts [the common correction argument](https://github.com/amcnamara/research-complexity/blob/276901fd1ba97248bca4a3ee77a43f2ca5226cac/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/all-continuations/joint.md). What matters here is that we use only changes along edges crossing both chosen heights.

### Positive lift with arbitrary negative optimizers

Intersect the positive lift with its primary maximizing equation. This costs no inequalities. Project as above to $`R'=H+Q'`$. For each incidence take a nearby price exposing just the given edge in $H$, and still exposing a subface of $`R'_{w_F}`$ in $`R'`$. Indeed perturb $`w_F`$ slightly by an exposing price for the edge, keeping all strict losses strict in both polytopes. Within the hyperplane perpendicular to the edge direction there is a relatively open neighborhood of such prices. Avoid the finitely many tie hyperplanes of pairs of vertices of $`R'`$ with differences not parallel to the edge. The resulting sum face is a segment parallel to the edge. It contains a translate of the edge by any maximizer of the negative term, so is nondegenerate. No negative maximizer needs to persist.

Take **any** lifts of its two endpoints in the primary preimage, and let $`c_{F,X}`$ be the difference of their original positive row slacks. The map $A$ sending these to projected differences is well defined. A linear combination with zero slack change gives a direction satisfying all homogeneous equations, including the primary one, and all homogeneous rows as equalities. Its full line through any feasible point is feasible, so its projected change is zero by bounded image. Arbitrarily large fibers cause no problem.

Mark the original inequalities tight everywhere in the preimage at $`w_F`$ inside the primary face. Both lifted endpoints are in this set of optimizers, giving property 1. For property 2, take one incidence of $F$ whose slack changes vanish on all marks at $`w_{F'}`$. At a point of the latter preimage with all unmarked rows slack, take small steps of both signs in the actual lifted difference direction. Such a point exists by averaging one witness per unmarked row, or using any optimizer when there are none. Every equation and marked inequality is unchanged. Optimality forces $`w_{F'}`$ to kill the projected direction. Since the apex wins for $H$ at $`w_{F'}`$, so does $X$. Repeating this for each incidence proves property 2. All coordinates in $J$ are outside the rows tight throughout the original primary preimage.

### Signed graph with arbitrary sharing

If needed, first divide the output on scaled prices by the positive scale and pass to infinity. Induction drops biases and removes uniform bounded absolute error on all prices. At the chosen primary price take the one-sided directional derivative, substituting strict winners and keeping each tied maximum once. This computes support of the whole primary face, hence $`h_H`$ on the indicated directions. The argument works also for any exact graph of that restricted support.

Use [BRIDGE's two-slot calculation](https://github.com/amcnamara/research-complexity/blob/1b533a15eca718d986455a58eba0139fec062b8c/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md). In topological order write the derivative graph at price $y$ as

```math
  z=Dy+T h,\qquad h=[z]_+,\qquad\space
  h_H(y)=a_0^\top y+\beta^\top h ,
```

where $T$ is strictly lower triangular. This uses one hinge per remaining physical binary maximum, by adding its second input to the positive part of its gap. On an open execution with binary masks $m$ write

```math
 r=\beta+T^\top\gamma,\qquad \gamma_i=m_i r_i,\qquad\space
 v=a_0+D^\top\gamma .
```

Here $v$ is its output gradient by substitution. Resolve a persistent tie either way, consistently across every use. For this execution and an arbitrary actual price $y$, expansion gives

```math
 h_H(y)-v^\top y\space
 =\sum_i\left([z_i]_+(r_i-\gamma_i)+[-z_i]_+\gamma_i\right).
```

At $`w_F`$ mark the slot $`r_i-\gamma_i`$ for positive gap and $`\gamma_i`$ for negative gap. For each incidence use two open executions giving respectively the apex and the base endpoint as gradients while respecting all strict signs at $`w_F`$. One can choose them on the two sides of a price exposing just the edge close to $`w_F`$. Indeed strict signs persist by continuity, the two endpoint comparisons separate on opposite sides, and one can avoid every proper formal gap hyperplane after the finitely many possible substitutions. Persistent ties remain allowed.

Use as $`c_{F,X}`$ the difference of their two-slot vectors $`(r-\gamma,\gamma)`$. The map $A$ reads $`D^\top`$ on the second group. Each marked slot vanishes in both executions by the mask equation. If the differences vanish on the marks at $`w_{F'}`$, subtract the two expansions there. The edge direction pairs to zero, again proving membership of $X$ in $`F'`$. Neither argument requires positivity of the backward coefficients. There are at most two coordinates of $J$ and at most one mark per physical maximum. A changed backward coefficient does not imply a changed forward sign.

## Consequences and costs

Take $`q=\lfloor k/3\rfloor`$ first. With natural logarithms, integral comparison gives $`\log((q!)^p)=(2/9+o(1))k^2\log k`$. Thus $`N=\Omega(k^2\log k)`$ without a budget assumption. At $`N=O(k^3)`$, (9) gives

```math
 l_*\ \ge\ (2/9-o(1))k^2,\qquad e\ \ge\ (1/6-o(1))k^2 .
```

Indeed for $`l_*\ge1`$ the log of the sum is at most $`l_*\log(\exp(1)N/l_*)`$ by the binomial theorem with argument $`l_*/N`$. This bound increases up to $N$, and any smaller fixed leading constant on $`k^2`$ fails. Subtract $`D_q+1`$ for the second inequality. At $`N=O(k^2\log k)`$ even $`l_*=o(k^2\log k)`$ along a subsequence is impossible by $`x\log(1/x)\to0`$. These arguments give the claimed **single price** conclusions by taking a face attaining $`l_*`$. The basis rows at this price change on incidences elsewhere, even though they kill every incidence of this face. For lifts at least $B$ independent changes remain on unmarked rows there. For graphs the analogous unmarked slots can include the other slot of a strict gate.

If one could always choose the changes linearly in the displayed directions, then $e=0$. Taking $q=2$ in that assertion gives $`2^{k-2}\le\sum_{j=0}^4\binom Nj`$ and exponential cost. More generally a small joint kernel would be powerful, but at the cubic cap large joint kernels are **necessary**. The proof supplies no upper bound on them.

## What can actually be charged

**An independent correction is expensive.** If $`R'=D+S`$ is printed as a product of separate systems with $S$ in an affine hyperplane of constant last coordinate minus $L$, then the whole lower bound on changing coordinates applies to the printed system for $D$. Each exposed segment used in the proof has nonzero height change. Its summand from $S$ must be a point since all differences in the summands are parallel to the segment. Use the same witness in $S$ at both ends. No restriction on $`Q'`$ is required.

For a related signed test set

```math
  F(v,t)=\max_X\{v^\top p(X)+t g(X)\}-h_{C_d}(v).
```

This subtracts an affine-height copy of the child from the graph support after a shear, up to a linear term from the constant in $L$. An arbitrary signed graph computing **this difference** on all prices costs at least $`G(k)`$. Any two lifts realizing it as a support difference cost at least $`V(k)`$ in total. To see both, choose $`t=\pm1`$ for which $`t g(z)`$ exceeds all base values by at least some $`\epsilon\gt0`$. Use the pyramid penalty scaled sufficiently high, and subtract $`(\epsilon/2)\lambda`$ in $v$. Constants in these retained scores can be dropped. In the first envelope the unique winner is the apex. In the second the entire base wins. Differentiate in the free bits' singles and pairs. The result is linear minus $`h_{C_k}`$. For the graph, substitute strict winners, keep ties, subtract the linear term and negate. For lifts, intersect with maximizing equations, project, subtract a translation and interchange the two sides. Neither argument charges the difference as a separate component when the original representation is shared.

**Exact reuse obstruction for (9).** Every price $`w_F`$ used for the rank bound may be taken with register coefficient zero. So may the exposing price for the pyramid. On the *whole* pyramid,

```math
 f=f_{\rm base}+(f(z)-f_{\rm base})\lambda .
```

Thus the exposed graph face is an affine image of an exposed face of the retained child. Given **any** child pair $`A_0=C_d+B_0`$, expose that retained face on both sides, attach the linear part of this formula to each projection and its constant to the positive side. This realizes the entire pyramid plus a summand and the matching negative term for free by equations. Every join, edge, witness count and mark argument above now applies, with the original child inequalities and no extra rows. For a signed child, the derivative at that retained face followed by the affine readout on prices likewise suffices. The same child works for each such test taken separately. The readout depends on the chosen pyramid. This explains the precise loss in passing from a single simultaneous pair to (9).

Even in a genuine parent lift the two chosen endpoints at each incidence project, on forgetting the last coordinate, to optimizers in the retained child at $`w_F`$ with zero last price. Their projected difference is a nonzero multiple of the retained edge. So the proof of (9) with the **same slack changes** works entirely in that projected child too, using those two points without requiring them to remain vertices. The rank of their projected span is unchanged by forgetting the last coordinate, by the displayed affine formula. A mark for one joined face can be an essential child inequality elsewhere. In the signed model the apex choice in the support of a pyramid can even be made by a single last maximum comparing its linear score with the base support. Backward coefficients can change throughout the base computation when this one comparison switches.

The unconditional counts apply to every actual pair or graph with the stated support properties. They require no chosen box, small winner set, or bound on the number of possible optimizers. Their use to charge a **fresh** cost on deleting the register would require a further argument separating these rows or gates from what the child still needs.
