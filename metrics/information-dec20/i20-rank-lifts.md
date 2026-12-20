# Two successive rotation segments separate PSD cuts from paid quantum memory

RANK · `i20-rank-lifts` · 20 December 2026 · start `c3cbb7ac5` · [ordinary-rank experiment](i20-rank-log.md) at `67922f1b0` · [independent review of that experiment](i20-check-log.md) at `b7744dfb3`

## What the separation establishes

For large integers $n$ and $`p\ge n^5`$, there are finite binary laws of length $`N=2^{7p}\,\mathrm{poly}(n,p)`$ with **real PSD rank at most $`7n^2`$ at every full prefix cut**. Every sequential quantum generator of complex dimension $`d\le 2^{np/40000}`$ has whole-word TV error at least $`1-\exp(-2^{2p-1})`$. This includes time- and horizon-dependent instruments with arbitrary initial state and fresh local randomness. Persistent classical memory counts within the dimension. No output readback, external persistent seed or shared ancillary memory is available. The target may depend on the horizon.

At one cut, a real PSD lift of size $r$ means factors $`A_u,B_v\succeq0`$ of size $r$ with $`P(uv)=\mathrm{Tr}\,A_uB_v`$ for the full prefix and suffix. It gives ordinary rank at most $`r(r+1)/2`$ by expanding the symmetric pairing. A nonnegative rank bound of $r$ requires that such factors can be taken diagonal. Our PSD construction uses nondiagonal factors. Small ordinary rank alone gives neither of these lift bounds.

As a consequence, a bounded real PSD rank allowance is necessary and sufficient for a **uniform polynomial upper bound** on paid dimension at any fixed TV strictly between zero and one. For sufficiency use the ordinary rank conversion and [representative construction](i20-rank-realization-cost.md). For necessity let $`r_M\to\infty`$ along any subsequence of available horizons $M$. Put $`p=\lfloor(\log_2 M)/8\rfloor`$, $`n=\lfloor\min(p^{1/5},\sqrt{r_M/7})\rfloor`$. Pad the constructed law with deterministic zeros to length $M$. The extra cuts have rank one and a competitor can be restricted to the original length. The required log dimension divided by $`\log M`$ tends to infinity.

[The earlier stationary example](i20-rank-stationary.md) used one positive map between two easy sides of a cut to rule out constant dimension. Here a similar map separates two **long rotation segments**. The proof first turns an adequate simulation into low-degree amplitudes in one variable. Delaying the observation of that variable on a reference system allows the same argument for the second variable, even though the states carrying information from the first segment can be completely changed during the second. [Spacing the cuts](i20-rank-spacing.md) handles aggregate errors at fixed rank. Here all the cut fits are exact.

## Finite target and full PSD lifts

Use the angle encoding and parameters of [the ordinary-rank construction](i20-rank-log.md#the-binary-law-and-an-auxiliary-continuous-experiment), including $`T=2^{3p}`$, $`b=10p`$ and $`J=2^{4p}`$. Each of $J$ independent copies emits first one segment of $`T+1`$ independent binned Haar rotations in $`SO(n)`$, then a second independent segment of the same form. Each rotation uses $`n(n-1)/2`$ independent angles encoded in $b$ bits apiece. Compute the final unit vectors $x,y$ from the two segments starting separately at $`e_1`$, using the midpoint of every emitted angle bin. Let $D$ project to the first three coordinates. One final bit has probability of one

```math
f(x,y)=\tfrac14 F(Dx,Dy),\qquad
F(u,v)=\sum_{i=1}^3(u_i^2+u_{i-1}^2)v_i^2-2\sum_{i\lt j}u_i u_j v_i v_j
```

with cyclic subscripts. Thus $`N=J(1+(T+1)n(n-1)b)`$. The [Choi form calculation](i20-rank-log.md#the-binary-law-and-an-auxiliary-continuous-experiment) gives nonnegativity. Dropping the negative square in the diagonal-minus-square representation gives $`F(u,v)\le 2\|u\|^2\|v\|^2`$. Write $`F(u,v)/4=u^\top A(v)u=v^\top B(u)v`$. Both matrices are PSD contractions for unit-ball arguments.

At a complete angle boundary during the first segment, let $w$ be the current unit vector and $g$ the remaining rotation product for that segment. The row factor is $`ww^\top`$ and the column for bit one is $`g^\top D^\top A(Dy)Dg`$. For zero use its complement in the identity. During the second segment write $w$ for its current vector and $g$ for its remaining product. Put $`H=Dg`$, $`B=B(Dx)`$ and let $`h=\mathrm{vec}(H)`$ stack the rows of $H$. Take the following direct sums as row and two column factors.

```math
\begin{aligned}
R&=(B\otimes ww^\top)\oplus((I_3-B)\otimes ww^\top)\oplus ww^\top ,\\[0pt]
C_1&=hh^\top\oplus0\oplus0 ,\\[0pt]
C_0&=0\oplus hh^\top\oplus(I_n-H^\top H).
\end{aligned}
```

They are PSD of size $`7n`$. Pairing gives $`(Hw)^\top B(Hw)`$ and its complement because $`H^\top H`$ is a projection. The change of row factor between segments is particular to the cut. No positive or completely positive update between the two factorizations is assumed.

Multiply both factors by the probabilities of the respective past and future angle words, excluding any split angle. Completed copies and untouched copies likewise contribute row and column scalars. Cuts between copies are product cuts.

### The split angle costs at most $n$ nonnegative factors

At a proper bit cut inside a polar angle let $`\delta=\pi 2^{-k}`$ for $k$ bits already seen. The prefix chooses the left endpoint $a$ of a coarse interval of width $`\delta`$. The suffix chooses a fine interval $`I\subseteq[0,\delta]`$ relative to $a$. Split the plane rotation into the rotation by $a$ and the rotation by the midpoint of $I$. These go into $w$ and $g$ respectively. For the bin mass use

```math
\sin(a+s)=\sin a\,\frac{\sin(\delta-s)}{\sin\delta}
+\sin(a+\delta)\,\frac{\sin s}{\sin\delta},
\qquad s\in I .
```

All factors are nonnegative. Raise to the polar exponent $`j\le n-2`$, expand binomially, integrate in $s$ and apply the scalar normalizer. This gives $`j+1`$ nonnegative separated terms. The uniform azimuth costs one term and uses the same additive rotation split. Multiply each PSD factor pair by the corresponding row and column weights and take a direct sum. This proves the claimed bound independently of bit precision.

## Use the rotation estimate twice

Assume one copy has TV error at most $`2^{-p}`$ for an allowed simulator. Refine every rotation by sampling the continuous angles within their given bins with the target conditional law, independently as in [the parent jitter argument](i20-rank-log.md#jitter-for-the-proof). The ideal target uses these true rotations in the readout. The polynomial has absolute Lipschitz constant on two unit balls, so the total TV error is at most $`2^{1-p}`$ for large $n$, including $`O((T+1)n^2 2^{-b})`$ from the idealization. All continuous variables here are analytical devices.

We use the following consequence of [equations (1)–(3) in the parent](i20-rank-log.md#large-harmonics-cannot-survive-the-rotation). For a segment started in **any** state of dimension $`m\le 2^{np/20000}`$, suppose its individual refined rotation marginals have TV at most $`\epsilon`$ from Haar. At some full rotation boundary after at least one rotation, let $s$ be the current sphere point and $`R(s)`$ the corresponding simulator memory density relative to uniform sphere probability $ds$. There exists a matrix polynomial $`Q(s)`$ of degree at most $`L=\lfloor 2^{p/1000}\rfloor`$ with

```math
\int\mathrm{Tr}\, Q Q^*\,ds\le1,\qquad
\int\|R(s)-Q(s)Q(s)^*\|_1\,ds=O\big(\sqrt{2^{-p}+\epsilon}\big).
\qquad (1)
```

Here $`\|\cdot\|_1`$ is trace norm. Indeed the proof of the parent estimate uses only the marginal bound for the discarded set of rotations. With $`\gamma=2^{-p}`$ and $`H_L\ge 2^{np/2000}`$, the term $`m^4/(\gamma H_L)`$ is at most $`2^{-p}`$ for large $n$. Write $`Y=R^{1/2+iu}`$ for the chosen complex power and take $Q$ to be the low-degree projection. The integrated trace error is at most

```math
\|Y-Q\|_{L^2}(\|Y\|_{L^2}+\|Q\|_{L^2})
```

by the trace ideal inequality and Cauchy–Schwarz with Hilbert–Schmidt integrands. The parent gives the required squared tail. In particular (1) does not presume any outcome measurements after the segment.

### First segment and deferred observation

Apply (1) to the first segment with $`m=d`$, $`\epsilon=2^{1-p}`$. Globally normalize $Q$ by its integrated Hilbert–Schmidt norm. The squared norm before rescaling differs from one by at most the trace error, so this at most doubles the error. Denote the resulting matrix polynomial by $U$, the new density by $`\sigma(s)=U(s)U(s)^*`$ and its mean by $`\omega`$. The joint law of $s$, all remaining first rotations $g$, the entire second segment and the bit is now within $`O(2^{-p/2})`$ of the ideal, by measurement contraction and the initial TV bound.

Use an eigenbasis of $`\omega`$ with positive eigenvalues $`\lambda_i`$ on its support. Prepare $`\sum_i\sqrt{\lambda_i}|i\rangle|i\rangle`$ on memory and a reference with one coordinate per positive eigenvalue. Put

```math
C(s)=\omega^{-1/2}U(s),\qquad D(s)=\overline{C(s)}\,C(s)^\top
```

on the support rows, using the inverse only there. All columns of $`U(s)`$ lie in that support almost everywhere, by integration and positivity. We have $`\int D(s)\,ds=I`$ on the reference. Measuring this POVM density there prepares the desired memory density on the other side since

```math
\omega^{1/2}D(s)^\top\omega^{1/2}=\sigma(s).
```

The entries of $C$ have degree at most $L$. Their coefficients need no uniform bound. The remaining simulator acts on the memory alone. We can therefore defer the reference measurement until after the second segment. This argument constructs a comparison state for the proof. It confers no reference on the original simulator.

Write $`k_g`$ for the product of the remaining first rotations. Fix a list $g$ of positive simulator density such that the **conditional** joint error in $s$, second segment and bit is $`O(2^{-p/2})`$. To see this, integrate the TV between conditional laws against the simulated marginal. It is at most joint TV plus marginal TV by inserting the product of that marginal with the ideal conditional kernel. The ideal reference for $g$ is product Haar, and the simulator is absolutely continuous by bin jitter. This also handles an empty list. Given $g$, the ideal $s$ is still uniform and the second rotations are independent Haar, with first terminal point $`k_gs`$. Before the deferred measurement, conditioning on $g$ gives a normalized memory-reference state of dimension at most $`d^2`$.

### Second segment and joint squares

Run (1) again, now with $`m\le d^2`$, $`\epsilon=O(2^{-p/2})`$. The marginal condition follows on forgetting $s$ and the bit. Let $t$ be the current second sphere point at the selected boundary, $V(t)$ the new polynomial amplitude and $h$ the list of remaining second rotations with product $`k_h`$. The trace error is $`O(2^{-p/4})`$. The remaining instrument density for $(h,1)$ on the original memory has a PSD effect $`E_{h,1}`$ relative to product Haar $dh$, with the effects for both bits integrating to identity in sum. On the reference use $D(s)$. By contraction the joint density for bit one approximates its ideal value as follows.

```math
\iiint\left|
\left\|\big(E_{h,1}^{1/2}\otimes C(s)^\top\big)V(t)\right\|_{\mathrm{HS}}^2
-f(k_gs,k_ht)\right|\,ds\,dt\,dh=O(2^{-p/4}).
\qquad (2)
```

In particular, the tensor factor acting on the reference is a polynomial in $s$. Its adjoint times itself is $D(s)$. Using a pointwise positive square root of $D(s)$ would lose this degree guarantee. The comparison in (2) uses **integrated** trace contraction under a complete POVM, so no conditioning number of $`\omega`$ occurs.

Fix $h$ by averaging (2) and rotate coordinates by $`k_g,k_h`$ separately. Taking real and imaginary parts yields a joint sum of squares on two independent spheres with degree at most $L$ in each argument before squaring, approximating $f$ in absolute integral to $`O(2^{-p/4})`$.

## The two-sphere obstruction

Such squares must have error greater than $`n^{-2}L^{-100}`$ for large $n,L$. Here are the adjustments to [the parent cube argument](i20-rank-log.md#a-dimension-uniform-obstruction-on-six-coordinates).

Write $`a=1/(4\sqrt n)`$ and $`Dx=au,Dy=av`$. The density on the cube $`(u,v)\in[-1,1]^6`$ is bounded below by an absolute positive constant. For each three-dimensional component this follows by slicing the sphere, with density

```math
a^3\frac{\Gamma(n/2)}{\pi^{3/2}\Gamma((n-3)/2)}
(1-a^2\|u\|^2)^{(n-5)/2}
```

and the gamma ratio asymptotic $`(n/2)^{3/2}`$ by Stirling's formula. The two remaining directions are conditionally independent uniform unit vectors. Put $`w(u)=1-a^2\|u\|^2`$. Average over those directions, separating the even and odd powers of each radial factor independently. Cross terms of different parity vanish. After multiplying by $`4/a^4`$ the result has the form

```math
G(u,v)=\sum_{i,j=0}^1 w(u)^i w(v)^j\|A_{ij}(u,v)\|^2
```

where the coefficient vectors lie in a finite-dimensional Hilbert space and the degrees before squaring are at most $L$ in each variable group. If the proposed error held then $`\int|G-F|=O(L^{-100})`$ on the cube. The degree in each scalar coordinate of $G$ is at most $`2L`$, counting radial powers. The one-sided Markov box estimate from the parent gives $`\|G-F\|_\infty=O(L^{-88})`$. All four weights are bounded below, so the vector formed by adjoining the four weighted amplitudes $`w(u)^{i/2}w(v)^{j/2}A_{ij}(u,v)`$ has derivatives through order three bounded by $`O(L^6)`$ by the same univariate Markov estimates.

Take its quadratic Taylor vector at zero, evaluate at $`L^{-8}(u,v)`$ and divide by $`L^{-16}`$. The norm of the vector remainder is $`O(L^{-2})`$ and the discrepancy of the exact scaled squared norm from $F$ is $`O(L^{-56})`$. This gives uniform approximation of $F$ by squared norms of quadratic vectors, impossible by the closed diagonal Gram obstruction of the parent. This proves the lower error bound, contradicting (2) since $`2^{-p/4}=o(n^{-2}L^{-100})`$.

Thus every finite one-copy simulator in the claimed dimension has TV greater than $`2^{-p}`$. Applying the [same conditional affinity multiplication](i20-rank-log.md#amplification) for $J$ copies gives the stated whole-word bound. Every history can change the simulator's initial state for the next copy. All such states were covered, and histories of zero common mass cost zero affinity.

## Why these lifts fail the logarithmic nonnegative rank test

Use the threshold argument from SYNTH, `i20-synth-cones`. Choose an interior cut of the first segment with a complete rotation on each side. Divide out the strictly positive angle probabilities, which are row and column scalars, and restrict to bit one. Fix all rotations except one on each side and one in the second segment. Work first with ideal choices before rounding. Prepare a unit vector $z$ in a fixed $`(n-1)`$-dimensional subspace. In the suffix choose the first row of the remaining product to be an arbitrary unit vector $w$ of that subspace, and the third row perpendicular to it and the entire subspace. Complete to a special orthogonal matrix and choose the second terminal point $`y=e_1`$. The fixed rotations are absorbed into the three adjustable ones. Since $`F(u,e_1)=u_1^2+u_3^2`$, four times this submatrix is the squared inner product kernel. Rounding just the adjustable rotations to bin midpoints changes each entry by at most $`\eta=Cn^2 2^{-b}`$. The argument needs only finite choices.

Suppose its nonnegative rank is $r$. Write $`K(z,w)=\sum_i f_i(z)g_i(w)`$ with each nonzero $g_i$ normalized to maximum one, so $`f_i\le2`$. Mark the indices with $`f_i(z)\gt\sqrt\eta`$. For $`w\perp z`$ we have $`g_i(w)\le\sqrt\eta`$ on this set. If $z'$ has the same marks, then $`K(z',w)\le 2r\sqrt\eta`$. In the unit sphere patch $`z=(\sqrt{1-\|v\|^2},v)`$ with $`\|v\|\le1/2`$ take a maximal $`\eta^{1/8}`$-separated packing of $v$. Its size is at least $`(1/(2\eta^{1/8}))^{n-2}`$ by covering volume. For each ordered pair include the column given by the normalized projection of $z'$ to the orthogonal complement of $z$. Then $`(z'\cdot w)^2=1-(z'\cdot z)^2\ge\|z'-z\|^2/2\ge\eta^{1/4}/2`$. Either $`r=\Omega(\eta^{-1/4})`$ or all marks are distinct, forcing $`2^r`$ at least the packing size. Thus $`r=\Omega(nb)`$ here, exceeding every fixed multiple of $`\log N`$ as $n$ grows.

This excludes the direct use of these examples for logarithmic nonnegative rank. It gives no bound on the compatibility of general diagonal factorizations at that rank.

## Verification status

The two-segment proof is handwritten and uses the rotation estimate reviewed separately at `b7744dfb3`. [Lean](i20-rank-lifts.lean) checks `RankLifts.prepare` and `complete` without axioms, given the support and inverse identities. `RankLifts.complement` checks the three-dimensional complementary pairing and reports `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-rank-lifts.py) checks a complex rank-three mean on dimension five, a zero ensemble outcome, two instruments with multiple Kraus operators, all proper splits of nine-bit angle bins for eleven polar exponents, and the two sets of PSD factors on 64 samples. On this run the joint deferred probabilities had absolute sum discrepancy below $`10^{-14}`$. The incorrect conjugated factor gave discrepancy above 0.013. The 45,056 angle masses and PSD pairings had maximum absolute discrepancies below $`10^{-14}`$. These are finite diagnostics. No formal proof of the entropy estimate, continuous conditioning or Taylor argument is claimed.

```sh
python3.13 -B metrics/information-dec20/i20-rank-lifts.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-lifts.lean)
```
