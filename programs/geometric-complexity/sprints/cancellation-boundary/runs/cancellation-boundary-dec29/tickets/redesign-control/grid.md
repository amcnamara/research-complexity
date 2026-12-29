# What fails on a fixed integer price grid?

**Decision.** On the small bipartite graph from [the menu control](../signed-control/menus.md), nearly every price direction is necessary for the affine edge model even at inverse-polynomial error on an explicit integer grid after scaling. On that **same grid**, one shared scalar and a continuous piecewise-linear price map recover every original graph price, every matching score and all ties exactly. The decoder uses polynomially many bits and gates. Counting just real measurement dimension can miss that cost.

## What is already known

The [affine](../../reports/2026-12-29-185116-edge-prices.md) and [nonlinear](../../reports/2026-12-29-190616-shared-prices.md) supervisor reports at `e0f525851b3d3e122363a452c917007d5ad25067` and `6398d231dad91e6669246507f8e01151770ee2cc` precede [the dimension calculation](dimension.md). Their exact results have stronger asymptotic rates and allow other price models. [The menu comparison](../signed-control/menus.md) at `b809fff95df6a8096663837e8de0dbd3526853a3` already gives the near-quadratic exact test and cheap common addition. [The matching fiber estimate](../shared-ports/fibers.md) at `0cb3e73388d73ca16ca99a3b78548e4b4f991af6` obtains an approximate result for arbitrary functions on the real chain box and a precision bound for rational measurements. It already points out that a finite set permits scalar tabulation. Those exact and real-box phenomena are not priority claims here.

Below, the distinction is a fixed integer grid independent of every measurement coefficient, an explicit small continuous decoder on that grid, and a lower bound on the number of physical max gates for price recovery. The stronger counting step below combines the published robust mask reconstruction with the menu count. It also supplies a shorter alternative to the Gaussian step in [the chain proof](dimension.md) for the purpose of obtaining near-full dimension.

## The one-measurement control

Take $u$ integral prices in $[-B,B]$ with $`B\ge1`$. Set $`q=\lceil\log_2(2B+1)\rceil`$. Read the single linear form $`\sum_{i=0}^{u-1}2^{qi}p_i`$. Add the constant $`B\sum_i 2^{qi}`$. This gives a nonnegative integer $`x\lt 2^{qu}`$. For $`j=qu-1,\ldots,0`$ take the following two maxima, then update $x$.

```math
b_j=\max(0,x-2^j+1)-\max(0,x-2^j),\qquad x\gets x-2^j b_j.
```

The difference is exactly one iff the current integer is at least $`2^j`$. Induction leaves precisely the lower bits. Grouping digits and subtracting $B$ recovers all $`p_i`$. The same formulas define continuous functions off the grid, with no off-grid guarantee. Feed these prices to the **unchanged** bipartite matching control. This only transmits the price list. It reads no optimal response.

With affine gates and fan-out this uses $2qu$ binary maxima and $O(qu)$ affine arithmetic operations with integer constants of $O(qu)$ bits. Explicit storage and printing take $`O((qu)^2)`$ bits and bit operations, including indices. Shifts and additions on the stated inputs also fit $`O((qu)^2)`$ bit work. None of this counts the matching primitive. For dyadic prices on one known common grid, rescale before and after decoding.

Conversely, if a circuit of affine gates and $s$ binary maxima must recover all these prices from a single scalar, its vector output is covered by at most $`2^s`$ affine lines, allowing points. Fix a winning input at every max gate to obtain one affine function of the scalar. Each line contains at most $2B+1$ distinct grid vectors, by projection to a nonconstant coordinate. Hence $`s\ge(u-1)\log_2(2B+1)`$. This pays for the **decoder task**. A claim that matching value computation must recover its prices would need a separate argument.

## Affine obstruction on the same grid

Take $m$ a positive multiple of four, $`r=gk\le m`$, $`k\ge2`$, and $u=r(m-1)$. In place of the odd chain masks use [CANCEL's cyclic blocks](../signed-control/menus.md#the-larger-test) on $r$ bits. Every bit has three exit flags. Force the first two flags to equal the bit. On the first two rows allow just the own exit and the link pairing port two to the next port one around its block. Elsewhere allow exits only. Penalize each forbidden indicator and each specified disagreement by $4r+2$. On the third rows vary all alternative exit prices, meaning those other than the own label. The own product has price two and the first bit in each block costs one. The fixed extra center term of that control is harmless. Scale all fixed prices by $D$.

For prices of magnitude at most $4D$ the penalties dominate. A valid all-zero choice exists, and before penalties the gain per third row is at most $4D$. The block bit is constant and every label choice is available independently. Equivalently the two branches on a block have scores, maximized over $x=0,1$,

```math
-Dx+\sum_{i\ \mathrm{in\ block}}\max(2Dx,p_{i1},\ldots,p_{i,m-1}).
```

The menu control's bipartite matching summand $S$ has exactly this support up to a fixed constant, by putting offset $D(1-x)$ on the branch and weight $2Dx$ on label zero. Thus we can test **either** the slice or the explicit tractable summand. Add any compact convex summand and use an integer $H$ at least one plus its maximum projected coordinate width. The added support is convex. After translation the total function is $H$-Lipschitz in the one-norm. In particular $S$ alone needs only $H=1$.

Use [the affine price model](dimension.md#model-and-bound) with $L$ matching alternatives, at most $V$ vertices each, arbitrary dense vertex prices and edge vectors in a space of dimension at most $h$ per graph. All measurement choices precede the probes. Let $`t=g-\lfloor\log_2 L\rfloor\ge1`$. For absolute error at most $1/8$ everywhere on the **integer grid** $`\|p\|_\infty\le4D`$ we obtain

```math
(m^k-1)^t\le L\binom gt(2V+1)^{2t} \left(1+\frac{h+t}{kt}\right)^{kt} \sum_{j=0}^{t}\binom{2kt(m-1)}j. \qquad (1)
```

Use $n=u-g$, $`\tau,\delta,R,B,N,A`$ from [the grid calculation](dimension.md#the-slice-and-an-integer-neighborhood), with this $u$. Here $B$ denotes the perturbation bound of that calculation. Set $D=16k(n+1)(N+1)A$. This is polynomial in $u,H$. In the decoder take its input bound to be $4D$.

**Integer prices at simultaneous ties.** In each block choose a word of length $k$ from labels zero through $m-1$, excluding the zero word. If $s$ positions are nonzero, divide $D$ as evenly as possible into $s$ positive integers $`\Delta_i`$ differing by at most one. Give a nonzero symbol's alternative price $`2D-\Delta_i`$. For a zero symbol give alternative one price $3D$. Put $-D$ on all remaining alternatives. Conditional on bit zero each favored alternative wins. Conditional on bit one a nonzero symbol takes the own exit and a zero symbol keeps its favored alternative. These choices have gaps at least $D/(2k)$. The total improvement $D$ cancels the bit cost. Around this integer center each block thus contributes an affine function plus one hinge with normal minus the indicator of the nonzero symbols at their named labels. Sup perturbations strictly below $D/(4k)$ suffice for strict local choices. The center needs no common denominator across word weights.

**Common tangent test.** Use a positive unit pivot at any nonzero position of each word. The hinge is now the negative part of the sum of the named pivot and other indicated coordinate changes. Tangent vectors are as in [the grid calculation](dimension.md#the-slice-and-an-integer-neighborhood), one per nonpivot, using the positive indicator masks. The estimates through (3) there use only the local hinges, affine matching prices, the Lipschitz bound, and integer probes in the neighborhood. All hypotheses hold since $`n(N+1)A+B+1\lt D/(4k)`$. Thus at a common center, differences of selected slopes from their graph's reference are convex combinations of zero and vectors $v$ with the following properties.

* Each vector belongs to the graph's edge space plus the span of one of at most $`(2V+1)^2`$ endpoint sums.
* Every coordinate differs from that block's pivot times the corresponding mask bit by at most $`2\delta`$.

For each graph count the blocks where some such vector has absolute pivot at least $1/8$. Assign all $`2^g`$ unit pivot sign choices to the selected winners. Two assigned to one graph must differ on a counted block. Indeed if all $`d\ge1`$ changes miss, the two selected slopes differ by at most $1/4$ on every changed pivot. The sum of their two affine gains over the integral midpoint is at most $d/4$. The hinge gap plus convexity of the summand and the $1/8$ errors force a gain at least $d-1/2$. Thus at least one graph counts $t$ blocks.

**Recovering the labels.** Choose those $t$ blocks and one witnessing endpoint sum each. Project onto these blocks. In the resulting fixed space of dimension at most $h+t$, normalize each witness to pivot one on its own block. Its residual per coordinate is then at most $`16\delta`$. Combine the witnesses with coefficients from one to $t+1$ so every combined pivot $`\beta_i`$ has magnitude at least $1/2$. With all but its own coefficient fixed, each pivot forbids at most one choice by strict distance below $1/2$. The union bound gives a valid choice. The combined vector differs from the ideal $`\beta_i`$ times each mask by at most $`16\delta t(t+1)`$ in every coordinate.

Choose determining coordinates of maximum absolute basis minor as in [the robust reconstruction](../shared-ports/fibers.md#recovering-the-masks-despite-error). Their reconstruction coefficients have magnitudes at most one. Recording ideal mask bits there gives at most $`1+d_i`$ choices for row $i$ with $`d_i`$ selected coordinates, since at most one symbol is active. Multiply and use arithmetic mean at fixed sum at most $h+t$ to get the power in (1). Reconstruct from the recorded bits times the symbolic pivots. Each resulting linear form in the $t$ pivots differs from its ideal value by at most $`(u+1)16\delta t(t+1)\lt1/8`$. A strict absolute threshold at $1/4$ recovers the support. The two threshold planes per coordinate cut at most the displayed binomial sum of regions in $t$ dimensions, by adding planes one at a time and counting the regions on each new plane. Every recovered support determines the chosen words. Counting graph, blocks and endpoint sums and canceling the unrecorded words proves (1).

On the square family $`m=g^2`$, $k=g$, polynomial $V,L$ give $`t=g-O(\log m)`$. Taking logarithms of (1) and using $`\sum_{j=0}^t\binom{2kt(m-1)}j\le(2ek(m-1))^t`$ gives

```math
\log m-\log\left(1+\frac{h+t}{kt}\right)\le O((\log m)/k).
```

Exponentiating gives $`h\ge m(m-1)-O(m^{3/2}\log m)`$. On the binary chain test of [the dimension note](dimension.md), use $`2^{h+t}`$ records instead of the row product and $`2^{k-1}`$ possible masks instead of words. The resulting argument works on its original integer box with the original scale, matching the leading rate of [the real-box chain count](../shared-ports/fibers.md) for the affine model.

## Scope and replay

The bipartite $S$ is one uniform matching control. It can be added identically to both sides of the two-port comparison, as shown in [the menu construction](../signed-control/menus.md#a-cheap-addition-that-forces-the-same-price-at-two). Each side inherits the affine grid lower bound with the other components treated as convex additions. The decoder still restores the entire given price list for both sides. All tied records remain exact at every grid point. A product-to-XOR substitution with the corresponding pullback changes none of the tested scalar prices. The number of gates needed to decode a list cannot be transferred to a representation that only computes an optimal value.

At unit scale the test uses spacing $1/D$ and additive error $1/(8D)$ after rescaling. It is a universal requirement on an exponentially large grid. The nonlinear decoder was chosen **after** specifying that grid. It makes no guarantee on arbitrary real measurements or the representation-dependent rationals of [the fiber argument](../shared-ports/fibers.md). Any claim on finite directions alone must track the representation's precision, regularity or actual computation.

Run `python3 -B grid.py` here. The check covers 8,358 signed integer vectors, 844 block anchors including unequal integer shares and off-center perturbations, and the reconstruction inequalities. The general bound and decoding cost are hand proofs, with no independent review.
