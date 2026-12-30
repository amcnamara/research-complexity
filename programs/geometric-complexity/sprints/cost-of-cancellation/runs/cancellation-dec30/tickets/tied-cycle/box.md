# A planar common addition separates every lattice price ray

GLUE · [Faces](../../../../../../OBLIGATIONS.md) · Author proof

A repeated lifted optimizer is a stronger requirement than a repeated scalar answer. Even testing **all** bounded integer prices, chosen after the lifts, cannot force two distinct rays to reuse an optimizer. One fixed addition of dimension at most two prevents it, with optimal order of inequalities and binary maxima for the separation property. The same addition resists a restricted class of subsequent removals.

## Statement

Take integers $`D\ge2`$ and $`M\ge1`$. Put

```math
\ell=\lceil\log_2(M+1)\rceil,\quad T=2^{5+3\ell},\quad
A=(2T)^D,\quad B=4A^2,\quad L=16A^4,\quad N=2AL .
```

Write $`h_X`$ for the support function of a nonempty polytope $X$. There is one integral polytope $Z$ in the given $D$ coordinates, of dimension at most two, with an ordinary lift of $`O(D\ell)`$ inequalities and an exact signed affine circuit with $`O(D\ell)`$ physical binary maxima. Both descriptions have $`O(D\ell)`$ nonzeros or wires and constant-bit coefficients with auxiliary equations or gates. They work at all real prices.

Take **any** identity $`Z+Y=W+S`$ of nonempty polytopes in these coordinates. Assume that $`h_S`$ is approximated within one on integer prices of infinity norm at most $BM$ by a continuous function piecewise affine with fewer than $`A/2`$ breakpoints on each line. In particular $`S=\{0\}`$ is permitted. For **every** pair of nonzero integer prices $`w,w'`$ of infinity norm at most $M$ on different positive rays,

```math
h_W(w)+h_W(w')-h_W(w+w')\ge15. \qquad (1)
```

For every point of $W$ its two optimality deficits therefore sum to at least $15$. In particular the sets of points within seven of optimal are disjoint, also after lifting. On one positive ray exact optimizers always coincide as sets. Zero imposes no constraint.

Given any pair $`P+Q=R`$, append $Z$ to both $Q$ and $R$. Take $Y$ to be either supplied term. The scalar difference remains $`h_P`$ on **all** prices. Even if a common term $S$ meeting the above bound is removed from both, (1) holds for each residual. Both initial lifts can append the same printed description by product and an affine sum. For an efficient example start with the [matching control](matching.md) and zero negative term. This gives no construction for an unknown hard pair.

## Two integer readings

For $`w=(w_0,\ldots,w_{D-1})`$ write $`f_w(t)=\sum_i w_i t^i`$. Put $`U=(T^i)_i`$ and $`V=((2T)^i)_i`$. The readings $`u=w\cdot U`$ and $`v=w\cdot V`$ have magnitudes less than $A$ in the box by a geometric sum. The leading nonzero coefficient dominates all lower terms at $T$, so $`u\ne0`$ for $`w\ne0`$.

**Every independent pair stays independent.** Consider the determinant of evaluations of two independent polynomials at $`T,2T`$. If their degrees agree, retain the first polynomial and replace the second by the difference after cross multiplication by the two leading coefficients. This multiplies the determinant by a nonzero integer. In the unequal-degree case put the higher degree first. We now have polynomials $`f,g`$ of degrees $`a\gt b`$ with coefficients bounded respectively by $`M,2M^2`$. The determinant is

```math
\sum_{i,j} f_i g_j(2^j-2^i)T^{i+j}.
```

The coefficient at $`a+b`$ has magnitude at least $`2^{a-1}`$. At degree $`a+b-r`$ there are at most $`r+1`$ terms, each of magnitude at most $`2M^3 2^a`$ before the power of $T$. Relative to the leading term the lower terms have total absolute weight at most

```math
4M^3\sum_{r\ge1}(r+1)T^{-r}\le\frac{8M^3}{T-2}\lt1 .
```

This dimension-independent base keeps the bit length linear in $`D\ell`$ even at $`M=1`$.

## Polygon and description cost

Use the centrally symmetric sum $`Z=K+(-K)`$ where

```math
K=\mathrm{conv}\{2LkV-k^2 U : -N\le k\le N,\ k\in\mathbb Z\}.
```

The consecutive parabola lift is prior work, [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Use the [normalized fold](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md#a-folded-lift) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Start from $`(t,y)=(t,t)`$ for $`0\le t\le1`$. Each step sets

```math
(t',y')=(t/2+\lambda,y/4+\lambda),\qquad 0\le\lambda\le1-t .
```

Its two endpoint maps take a parabola sample to the samples at $`t/2`$ and $`1-t/2`$, so the new hull is exactly the next dyadic grid hull by convexity. After $`p=\log_2(2N)`$ steps use $`k=N(2t-1)`$ and the affine readout $`N^2(4y-4t+1)`$ for $`k^2`$ on generators. Each polygon uses $`2+2p`$ inequalities. The support recurrence at price $`(a,b)`$ adds $`g=\max(0,a+b)`$ and continues at $`(a/2-g,b/4)`$, with base answer $`\max(0,a+b)`$. The two polygons cost $`2(p+1)`$ binary maxima at maximum depth $`p+1`$ with parallel copies.

For the output use running multiples by $`T,2T`$ of the two readouts and add at each coordinate. For the input use the two corresponding Horner evaluations. All powers of two can be implemented by chains of doublings, with total length $`O(D\ell)`$ including the final scale factors. With indexed wires or sparse rows the full printing costs $`O(D\ell\log(2D\ell))`$ bits, uniformly in polynomial time in this length. Large **values** remain essential. For prices of bit length $b$ the dyadic intermediate numerators and denominators in the circuit take $`O(b+D\ell)`$ bits by the recurrence.

## Curvature on every independent chord

Take independent box prices $`w,w'`$. On $`w(t)=(1-t)w+tw'`$ choose either $K$ or its negative so that the signed readings $`u(t),v(t)`$ have $`u(0)\ge1`$. For $`0\le t\le1/(4A)`$ we have $`1/2\le u(t)\le A`$ and $`|v(t)|\le A`$. The continuous best index $`Lv(t)/u(t)`$ is in $`[-N,N]`$. Rounding to the nearest integer reduces the score $`E(t)=L^2 v(t)^2/u(t)`$ by at most $`A/4`$, by completing the square. Either index at a tie suffices.

Use equally spaced samples $`t=j/B`$ for $`0\le j\le A`$. At an interior sample write $`u,v`$ for the readings and $`a,b`$ for their increments over one step. Then $`|ub-va|`$ is the magnitude of the nonzero integer endpoint determinant divided by $B$. With minus and plus denoting the adjacent samples,

```math
E_-+E_+-2E
=\frac{2L^2(ub-va)^2}{(u-a)u(u+a)}
\ge\frac{2L^2}{B^2 A^3}=32A .
```

Rounding loses at most $`A/2`$ in this lower bound. The other polygon and $Y$ contribute nonnegative second differences by convexity. By homogeneity the second differences of $`h_{Z+Y}`$ at the integer prices $`P_j=(B-j)w+jw'`$ are at least $31AB$.

If (1) failed, take $`q\in W`$ maximizing at $`w+w'`$. The nonnegative sublinear function $`F(x)=h_W(x)-q\cdot x`$ has $`F(w)+F(w')\lt15`$, hence $`0\le F(P_j)\le15B`$. The second difference of $`h_W`$ is that of $F$ and at most $30B$. Consequently the second difference of $`h_S`$ is at least $`B(31A-30)\gt4`$. Even after the unit errors it remains positive. Each of the $`A/2`$ disjoint open intervals between samples $2i$ and $`2i+2`$ must contain a breakpoint of the continuous approximant. All samples are inside the stated **larger** box. This contradicts the hypothesis.

For opposite rays write the prices as positive integer multiples of $`w_0`$ and $`-w_0`$ for a primitive integer vector $`w_0`$. Pick a signed coordinate unit $z$ independent of $`w_0`$ with $`z+w_0`$ still in the box, choosing the sign against that coordinate. The independent case and subadditivity give

```math
15\le h_W(z)+h_W(z+w_0)-h_W(2z+w_0)
\le h_W(w_0)+h_W(-w_0).
```

The desired defect is this width times the smaller multiplier. This step uses $`D\ge2`$.

## Sharp cost and boundary

Use prices with first coordinate one and all others in $`\{-M,-M+2,\ldots,M\}`$. Their $`(M+1)^{D-1}`$ rays are distinct with integral pairwise midpoints in the box. By (1) they expose disjoint faces. Thus any lift of $W$ needs at least $`(D-1)\log_2(M+1)`$ inequalities by active sets, even with unbounded fibers. Any circuit of signed real affine gates and binary maxima within one on the original integer box needs that many physical maxima. Fix a winning input at each maximum, allowing weak ties. Each fixed binary record gives a convex set on which the output is affine, by substitution in gate order. If two tested prices had the same record, their midpoint would lie there too. Affineness and the three unit errors bound the defect by four, impossible. There are at most $`2^G`$ records with $G$ physical maxima. Both estimates apply to $Z$ itself. These are matching orders for **separated supplied terms**.

For a removed support computed by $G$ binary maxima of maximum depth $`d\ge1`$, at most $`(1+G/d)^d`$ affine intervals occur along any line. Partition in height order. On each earlier interval each maximum of that height adds at most one cut. Multiply the bounds and use the arithmetic-geometric mean. Affine outputs have no breakpoints. In particular for polynomial $G$ in $`D\ell`$ and $`d=o(D\ell/\log(2D\ell))`$ the breakpoint hypothesis holds asymptotically. This test allows a sum of removals if their combined function meets the same bound. Removing the entire printed $Z$ is cheap in inequalities and possible at unrestricted depth. Both readings can also be killed by a change of subspace into their common kernel. The result addresses neither unrestricted removal nor arbitrary changes of coordinates or unbounded height.

### How large must the values become?

The large output scale cannot be dropped while keeping a fixed margin and low dimension. Suppose a polytope of affine dimension $r$ and Euclidean diameter $R$ satisfies (1) with right side $`\alpha\gt0`$ on $`m\ge3`$ different rays represented by prices of norm at most $`K_0`$. Then $`r\ge2`$, since three disjoint exposed faces require three vertices. We have

```math
m\le r4^r\left(\frac{R K_0}{\alpha}\right)^{(r-1)/2}.
```

Choose an optimizing point for each price. Each other chosen point has deficit at least $`\alpha`$ there, by testing it at the sum of the two prices. Translate one point to zero and divide all points by $R$, obtaining $`x_i`$ in the unit ball of their ambient $r$-space. Project the prices to that space and normalize to unit vectors $`e_i`$. The projections are nonzero by the deficits. For $`i\ne j`$,

```math
e_i\cdot(x_i-x_j)\ge \delta^2=\frac{\alpha}{R K_0},\qquad 0\lt\delta\le1 .
```

The points $`x_i+e_i`$ on the boundary of $`C=\mathrm{conv}\{x_i\}+\mathbb B`$, with $`\mathbb B`$ the Euclidean unit ball, are pairwise at distance at least $`2\delta`$. Square the distance and use the two directed inequalities on its cross term. Their open balls of radius $`\delta`$ are disjoint, lie in $`(1+\delta)C`$ since $`\mathbb B\subseteq C`$, and miss $`(1-\delta)C`$ by support in direction $`e_i`$ of height at least one. Since $`C\subseteq 2\mathbb B`$, volume gives

```math
m\delta^r\le 2^r\big((1+\delta)^r-(1-\delta)^r\big)\le r4^r\delta .
```

Take the parity family above and its negatives, so $`m=2(M+1)^{D-1}`$ and $`K_0=M\sqrt D`$. In dimension two at fixed margin, $`\log_2(1+R)=\Omega(D\log(M+1))`$. Our plane construction has this order by its displayed coordinates. In particular the minimum possible dimension of a separator is two, and with $`M=1`$ even polynomial diameter in $D$ forces $`r=\Omega(D/\log(2D))`$ at fixed margin. At zero margin one can shrink a separator arbitrarily while retaining disjoint optimal faces.

## What changed and what was checked

The [separating segments](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md) at `31e6f84c55f6f7cfd5fabf987014f16ff606865a` give distinct optimizers on designated subset rows. The [earlier chord argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/protection.md) at `f7446a038483b1a4890f45354b97ecf59c1e0b1e` already protects independent mask evaluations against limited removals. Its [review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-defects/review.md) concerns particular rows after maps. Here two fixed readings suffice for **all** independent box prices in the original coordinates. The opposite-ray step completes the classification. No mask or map theorem is used.

[Gap.lean](Gap.lean) checks the three-sample identity, rounding loss, arithmetic forcing a bend, width inequality and midpoint contradiction from their stated premises. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The two-reading construction, support recurrence, parameter substitution, interval and resource counts are hand proofs. [box.py](box.py) checks the exact fold and gaps in boxes $`(D,M)=(2,3),(3,2),(4,1)`$ on all primitive rays, including $8304$ independent pairs and three sample locations per such pair. Replay from the root with the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tied-cycle
python3 -B "$d/box.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Gap.lean")
```
