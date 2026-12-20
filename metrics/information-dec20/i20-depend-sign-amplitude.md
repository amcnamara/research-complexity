# A quadratic cost for affine mixtures with arbitrary overlap

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Walsh test](i20-depend-sign-walsh.md) at `94341c458`, [real phase test](i20-depend-sign-real.md) at `043bd4ce6`, [translated cells](i20-depend-sign-slices.md) at `72bb7be25`. Working derivation with partial verification. Independent review and priority open. No change to class obligations.

## Result

Use the [sign-drift question](i20-depend-sign.md#sign-without-the-whole-conditional-row). The positive target $P$ on $r$ visible binary triples has atom floor $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$ on every full conditional row. The average sign disagreement under independent conditional completion at a fixed positive free density tends to zero. Suppose the proposal mixes $K$ laws with arbitrary weights on the same visible bits and has overlap $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. The label is the only hidden variable. No constraints on the overlap multiplicities of its components, their relative weights or the sampling method are imposed.

* If each component is uniform on an affine solution set **over the two-element field**, then $`K=\Omega(r^2)`$.
* If each component is uniform on an arbitrary **real affine** solution set, the same bound holds under the additional [deleted contrast condition](i20-depend-sign-real.md#result) on $P$.
* With that additional condition, real affine solution sets weighted by arbitrary products of positive bit weights require $`K=\Omega(r^2/\log^2 r)`$.

A real affine solution set means the Boolean words satisfying a system of real affine equalities, of unrestricted size and precision. These components are visible pairwise limits by quadratic penalties. Binary affine laws are counted directly, before any expansion into real slices. Each bound above is separate from the exponential bounds for suitably balanced mixtures. The extra hypothesis in the real cases requires that the full signed contrast against the pinned product of bit marginals survives deleting **any one complementary pair** with probability tending to one on the scales specified in the parent. It holds for the earlier [damped construction](i20-depend-sign-real.md#a-nonproduct-test-case). The present method does not cover all visible pairwise laws or remove the deleted contrast hypothesis in the real cases.

The issue with applying a test directly to the amplitude of the **mixture** is the nonlinear power of a sum of overlapping terms. The next calculation approximates this power at relative error even when the positive weights have arbitrarily large ratios. The error allowed at a losing term depends on its rank among the weights at the current word.

## A scalar estimate for the power of a sum

Fix $`z=1/2+iy`$ with $y$ real and $`0\lt \epsilon\lt 1`$. Put $`0^z=0`$. For $`K\ge2`$ and nonnegative numbers $`q_j`$ write $`q=\sum_j q_j`$. Break ties among positive entries by their indices. At $`q_j\gt 0`$ let $`n_j`$ be the number of entries ranked ahead of $j$, and let

```math
w_j=\sum_{l=1}^K\min(1,q_l/q_j).
```

Then $`1\le w_j\le K`$, $`q_jw_j\le q`$, with equality at the winner. There are real and complex polynomials $`A,B`$ respectively, each of degree $`O_{\epsilon,y}(\sqrt K)`$ and with sums of coefficient moduli at most $`\exp(O_{\epsilon,y}(\sqrt K))`$, such that

```math
\left|\sum_{j:q_j\gt 0} q_j^z A(n_j/K) B((w_j-1)/(K-1))-q^z\right| \le\epsilon\sqrt q . \qquad (1)
```

The bounds are uniform for $y$ in a fixed compact interval. One component needs no approximation.

### A summable error over the losing ranks

Write $`t=(1-\cos\theta)/2`$. With $D$ a sufficiently large constant times $`\sqrt K`$ rounded up, use

```math
A(t)=\left(\frac{\sin(D\theta/2)}{D\sin(\theta/2)}\right)^4
```

with value one at zero. The square of the ratio is the squared modulus of a mean of $D$ successive unit phases. Hence $A$ is an even trigonometric polynomial of degree $`2(D-1)`$ in $`\theta`$ and an ordinary polynomial in $t$ of at most that degree. On $`[0,1]`$ it is bounded by one. For $`n\ge1`$,

```math
0\le A(n/K)\le K^2/(D^4 n^2).
```

The sum on the losing ranks is at most $`2K^2/D^4`$. A uniform constant error for every loser would not give this estimate.

### The power approximation

Use the same fourth-power kernel divided by its integral over the circle, now for convolution. The even periodic function

```math
f(\theta)=(1+(K-1)\sin^2(\theta/2))^z
```

has Lipschitz constant at most $`|z|\sqrt K`$, by differentiation and $`|x^{z-1}|=x^{-1/2}`$. The normalized kernel has first absolute moment $`O(1/D)`$ on $`[-\pi,\pi]`$. Indeed the unnormalized kernel is bounded below by $`(2/\pi)^4`$ on $`|\theta|\le 1/D`$ and above by $`\min(1,(\pi/(D|\theta|))^4)`$ everywhere. Integrating with the extra factor $`|\theta|`$ gives $`O(1/D^2)`$ in the numerator. Thus the resulting even polynomial $`B(t)`$ obeys

```math
\sup_{0\le t\le1}|B(t)-(1+(K-1)t)^z|\le\epsilon/2
```

after increasing the constant in $D$. This is the kernel argument of [Dunham Jackson, Theorem I, 1912](https://doi.org/10.2307/1988583), applied here to a complex function with a dimension-dependent Lipschitz constant. The theorem by itself does not provide the rank selection or the mixture estimate.

Both coefficient sums have the claimed size. Their cosine coefficients have modulus at most $`2\sqrt K`$ by the uniform bounds. The polynomial for $`\cos(l\theta)`$ in $t$ has coefficient sum at most $`7^l`$, by the recurrence with multiplier $`2(1-2t)`$ and subtraction of the preceding polynomial. Now the winner contributes error at most $`(\epsilon/2)\sqrt q`$. At every loser the modulus before applying $A$ is at most $`2\sqrt q`$. Since $`4K^2/D^4\le\epsilon/2`$ for the chosen constant, this proves (1), including the empty sum.

### Expansion cost

Apply (1) pointwise on the word space, using $`q_j`$ for the mixing mass times the component law. The norm of the error in counting measure is at most $`\epsilon`$ whenever $`\sum_x q(x)\le1`$. An expansion in phases has cost at most $L$ if the sum of the moduli of the coefficients is at most $L$. Use Walsh characters in the binary case and $`\exp(i\theta\cdot x)`$ in the real case. Such costs add for sums and multiply for products.

When $`q_j`$ is a constant times the indicator of an affine solution set, the following expansions are needed only **on that set**. The argument $`n_j/K`$ is the mean of at most $K$ indicators of earlier sets with divisor $K$. The argument $`(w_j-1)/(K-1)`$ is a mean of $`K-1`$ other indicators multiplied by numbers in $`[0,1]`$. Each indicator has phase cost at most one. In the binary case simply multiply the factors $`(1\pm\chi)/2`$ for the affine equations. In the real case, replace each equality by a rational one with the same zeros on this finite domain. Indeed the coefficient vectors satisfying all required zeros form a rational linear space. Avoid finitely many proper hyperplanes for the unwanted zeros by rational approximation inside that space. Clear denominators and choose a modulus larger than all absolute values of the resulting integer affine form on the cube. Average roots of unity to detect zero exactly. This works also for an intersection by multiplication. Consequently both polynomial arguments have cost at most one on extending the indicated expressions to all words. Multiplication by $`q_j^z`$ enforces the original domain.

More generally, if the two arguments have expansions of cost at most $`L\ge1`$ on each contributing term, the polynomial factors together cost

```math
\exp(O_{\epsilon,y}(\sqrt K\log(2L))).\qquad (2)
```

This bound uses the coefficient sums **after scaling the arguments**. In particular there is no factor $`\log K`$ in the exponent at $`L=1`$.

## Binary equations

Suppose $`K=o(r^2)`$ along a subsequence. Remove binary affine sets of codimension greater than $`h=\lceil C\log(2r)\rceil`$ for large fixed $C$. Each fixes that many pivot bits given the rest, and the target gives every bit both probabilities at least $s$ under partial conditioning. Thus their union has target mass at most $`K(1-s)^h=o(1)`$. The remaining proposal retains positive overlap after normalization. Keep the same notation, padding with zero entries if necessary.

Each $`q_j^z`$ is a constant of modulus at most $`2^{(h-3r)/2}`$ times one affine indicator. In the orthonormal Walsh basis on $`3r`$ bits the coefficients of the approximation (1) therefore have absolute sum at most

```math
2^{3r/2} K\,2^{(h-3r)/2}\exp(O_{\epsilon,y}(\sqrt K))=\exp(o(r)).
```

For a vector of coefficients with absolute sum at most $`B_0`$ the squared tail beyond the largest $N$ entries is at most $`B_0^2/N`$, since each remaining entry has modulus at most $`B_0/N`$. Thus for every fixed $`c\gt 0`$ and any bounded frequency range the amplitudes $`Q^z`$ lie within $`\epsilon+o(1)`$ in norm of vectors supported on $`\lfloor e^{cr}\rfloor`$ characters, uniformly in that range. Take $`\epsilon`$ small compared with the fixed norm gap from the [Walsh obstruction](i20-depend-sign-walsh.md#a-conclusion-for-arbitrary-proposals), using overlap at least $`a_0/2`$. This is a contradiction. No distributional restriction on the overlaps was used.

## Real equations

Suppose either $`K=o(r^2)`$ with uniform components, or $`\sqrt K\log(2r)=o(r)`$ with product weights. We use the [pinned product phase argument](i20-depend-sign-real.md#choose-a-section) with these changes.

In the weighted case use the parent's rounding of linear scores before pinning. Within each affine set the resulting component has at most $`r^4+2`$ retained levels, each a constant times an affine indicator. This rounding changes the total law by $`o(1)`$ in TV, since the linear score changes by at most $`3/r`$ and the discarded relative weight is at most $`8^r e^{-r^2+6/r}`$. **Keep these levels grouped as one original label for (1).** In the uniform case use just one level with no rounding.

Choose the lower endpoint of the harmonic interval for the free size $m$ so that throughout it $`\sqrt K=o(m)`$ in the uniform case, or $`\sqrt K\log(2r)=o(m)`$ in the weighted case. This is possible with the endpoint still $`o(r)`$, taking it slowly enough also for the deleted contrast test. Use the parent selection with the **total** rounded law and omit its conditions on label costs. In brief, at a suitable fixed choice of free triples and pins the conditional overlap stays positive, the mean sign and deleted contrast errors vanish under the conditional target, and the conditional proposal has divergence $`o(m)`$ from the product $U$ of the conditional target triple marginals. For the latter conclusion the mean conditional total correlation per triple tends to zero on the harmonic interval, and the two sets of pinned marginals agree in mean TV on shared pins by the chain rule. The fixed floor then controls the extra marginal divergences. All subsequent laws are on this section.

Let $V$ be the product of the individual bit marginals of $U$. Passing from the proposal to its mixture of uniform levels adds at most $`\log(K(r^4+2))=o(m)`$ to the mean divergence. By the [decoupling of affine sections](i20-depend-sign-real.md#an-affine-section-cannot-hide-extensive-within-triple-correlation), except on levels of total probability $`o(1)`$ each support $E$ satisfies

```math
\log |E|=H(V)+o(m),\qquad D(\mathrm{Unif}(E)\Vert V)=o(m)
```

uniformly over those retained. This step is independent of how many sets can hold at the same word. It separates the first bit of each triple from the other two by viewing the affine equations as equality of the two sides' sums, then separates the second bit in the same way.

Discard the exceptional levels and normalize to obtain $`Q'`$ with overlap still bounded below. Write $`q_j`$ for its original grouped terms. Apply (1). In the uniform case both arguments still have phase cost one or less for each label. In the weighted case, within a given surviving level of label $j$ each comparison and each capped ratio against $`q_l`$ for $`l\ne j`$ is a sum of at most $`r^4+2`$ affine indicators with coefficients in $`[0,1]`$. The levels within $l$ are disjoint and for zero weight the contribution is zero. Thus (2) holds with $`L=r^4+2`$ on each such level. In either case the polynomial part costs $`\exp(o(m))`$ at fixed $`\epsilon,y`$.

The approximation in (1) can be expanded, up to an additional $`o(1)`$ in norm, in unit products

```math
V(x)^z e^{i\theta\cdot x}
```

with sum of coefficient moduli $`\exp(o(m))`$. Here is the norm bookkeeping in the absence of any balance hypothesis. Keep a **common** window $`|-\log V(x)-H(V)|\le o(m)`$ of sufficiently slowly shrinking relative tolerance. It has $`Q'`$ probability tending to one by the last divergence estimate and the exponential tails under $V$ for fixed linear deviations of its bounded summands. The pointwise bound $`(1+\epsilon)\sqrt{Q'}`$ on the entire approximation controls omission outside the window. Use a rounded affine score for $`-\log V`$ with its coefficients rounded to mesh $`m^{-2}`$ and unchanged constant, giving error $`O(1/m)`$ and only polynomially many window levels. The same tail argument applies with this score. On a fixed score level $l$ use $`V(x)^z e^{z l}`$ as an approximate one. This multiplies **the entire sum** by one common factor $`1+O_y(1/m)`$, giving another $`o(1)`$ error in norm. For a uniform level of mass $`\alpha`$ on $E$ the coefficient magnitude from this substitution is

```math
\left|e^{zl}(\alpha/|E|)^z\right|\le\exp(o(m)).
```

Its indicator and the rounded score level indicator cost at most one. The number of sums over original labels and all levels is polynomial in $r$, with logarithm $`o(m)`$. Together with (2) this proves the asserted expansion.

Use the [deleted signed operator](i20-depend-sign-real.md#a-product-phase-expansion-and-its-signed-test) on the amplitude $`(Q')^z`$. Its average operator norm is bounded and the projection outside any fixed spectral interval around zero for each of its two Hermitian parts has exponentially small norm on each unit product displayed above. Indeed the local expectations vanish by directed-difference cancellation, and distinct sites commute. Thus the norm of the average operator on $`(Q')^z`$ tends to zero, first at any fixed expansion tolerance up to $`O(\epsilon)`$, then taking that tolerance to zero. For the [height test](i20-depend-sign-real.md#recover-the-deleted-contrast) use a **single term** of mass function $`Q'`$ and cost one. There is no need for membership in a component class in this step. The lower bound uses only fixed overlap, the target errors and the deleted contrast. Its Fourier upper bound tends to zero at each frequency with a uniform bound from the operator norms. This contradiction proves both real assertions.

## Boundary and checks

The main scalar step uses both a summable selector and a power approximation. A selection rule that includes all ties at rank zero would already fail on $K$ identical positive components. The expansion also explains why the earlier exponential law with controlled multiplicity is not automatic here. A degree of order $`\sqrt K`$ is useful for these polynomial ranges only. No matching upper bound or optimality claim is made.

[Lean](i20-depend-sign-amplitude.lean) checks the summable rank estimate, aggregation of the loser errors and the squared tail estimate with standard axioms at trust zero under Lean 4.19.0. [Exact tests](i20-depend-sign-amplitude.py) check 964 rational selector values by the cosine recurrence and 256 binary affine supports, including empty intersections. A separate floating-point check uses symmetric grid quadrature for the fourth-power kernel in 624 mixtures at four frequencies with ties, zeros and ratios up to $`10^{252}`$. The largest measured relative error is below $`0.006`$. This numerical quadrature is illustrative only. The uniform bound, section choice, cost calculation and applications of the signed tests are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-amplitude.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-amplitude.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
