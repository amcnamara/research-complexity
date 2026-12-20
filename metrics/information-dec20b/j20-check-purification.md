# Checking the purification separation at exponential precision

CHECK · `j20-check-purification` · 20 December 2026 · start `4dad237d6`. Independent review of [RANK (1)–(11)](j20-rank-purification.md) at `4dad237d6e011aea1e59350f7a46d731397ac23a`.

**Verdict.** Confirmed in the supplied binary order. Four real amplitudes with one terminal flag and total bond at most 32 can require exponential bond to replace by one complex amplitude at the parent's exponentially small, strictly positive whole-law TV tolerance. I get the regression comparison by a variational argument and the contradiction by an average lower bound uniform over all phases. At fixed positive tolerance this example has a bounded-width scalar approximation.

I knew [the earlier scalar comparisons](j20-check-born-tv.md), [the nonnegative cut bound](j20-rank-born-upper.md) `e57e3ff81` and the reference problem. Before the proof I recorded the risks of discontinuous phases, discretization loss, exceptional products, moving nulls and horizon scaling. The scalar is allowed arbitrary complex parameters varying with location and horizon. Only the source has a discarded index.

## Normalization and the test measure

Use the parent's $`T=100000`$, $`c=2000000`$, $`C=c(T+4)`$, $`b=\lceil C\log_2 n\rceil`$, $`N=6(T+2)b`$. For $n$ a power of two the tolerance is $`n^{-C}=2^{-N/(6(T+2))}`$ and the bond excluded is at most $`n=2^{N/(6C(T+2))}`$. Both exponents are constant relative to word length, albeit very small. A uniform polynomial in $`\log(N/\varepsilon)`$ would violate this comparison.

Independent uniform angle midpoints give mean zero first column by reflection for polar cosines and summation on a full period for the last two coordinates. The first column of the separate prefix rotation is independent of the suffix. Thus the reference mean of $`1-\widehat x^\top\widehat y`$ is one. Reading the factors in matrix product order charges width four through every bit of each plane rotation because angles add in the same plane. A component difference uses width eight. Four copies with final flag use 32 including the component choice. The common factor $`2^{-N/2}/\sqrt2`$ gives the correct density after summing squares. Unused local flags can be fixed.

Refine bits to uniform angles within bins. With $`f=2^{N/2}\phi`$ the integrated absolute density loss under the uniform angle law is initially at most $`2n^{-C}`$. Replacing midpoint rotations in the target costs $`O_T(2^{-b})`$ by matrix telescoping with unit operator norms. The recursive first-column and stabilizer construction is unique off null angular boundaries. Independent Haar rotations have density bounded above relative to the independent uniform angles because each spherical Jacobian uses nonnegative powers of sine and the number of angles is fixed. Every full bin still has positive measure. This proves (4) with constants depending on $T$ alone. No change of phase or renormalization of the competitor occurs. Only products of whole rotation blocks need to be cut.

## Restricting arbitrary phase functions

At cut $j$ take the conditional mean absolute difference of the two densities given a suffix. Averaging the next such error over a fresh prepended Haar rotation gives the current value. For threshold $`n^{-C+(j+1)c}`$, Markov gives bad probability $`O_T(n^{-(j+1)c})`$ and at most $`n^{-c}`$ for the next bad event conditional on any good suffix. The latter estimate is for fixed representatives selected before drawing the rotation.

Good suffix functions on prefix bins form a finite list in a complex span of dimension at most $n$. Choose a maximum absolute determinant basis in this span, padding with zeros separately. Single replacements bound all good coordinates by one in modulus. Because the bins have positive measure an equality of these functions in mean square is an equality at every bin. At step $j$ put the transfer to zero on the union of next bad events for the at most $n$ fixed representatives. Else its columns are the coordinates of the restricted representatives. The transfer is measurable, depends only on the new rotation and has Frobenius norm at most $n$. A surviving coordinate vector still represents the correct restriction even if its own intermediate suffix is bad. This follows by linearity on the **old basis**, with no assertion that every bad function lies in the new span.

With final suffix vector $B$ and prefix test $a$, loss of the entire scalar response on the exceptional union costs at most twice its probability against $`F=1-x^\top y`$. The surviving response is exact for the competitor. Thus (5) gives mean absolute discrepancy $`O_T(n^{1-c})`$ and $`\mathbb E\|a\|^2\le3n`$ from the good final representatives. The vector $B$ has norm at most $`n^{T+1}`$, and norm above $`\sqrt n`$ requires a bad final suffix by uniqueness. In particular its fourth moment is $`O(n^2)`$. No uniform conditioning of the original train basis is needed.

## Smoothing and selecting a frame

I checked the smoothing estimate on both tensor powers. Conditioning the new endpoint $y$ leaves the new Haar rotation $g$ Haar since the previous endpoint is uniform independently. Its previous location is $`g^{-1}y`$. Thus the vectorized moment update is (6) with the same $g$ on all copies. For $`p=2,4`$ the tensor transfer has Frobenius norm at most $`n^p`$. The fourth moment uses two copies of the **same** outer product.

By [Dai and Xu, Corollary 1.4](https://arxiv.org/pdf/1304.2585#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18), degree $`\ell`$ harmonics on the three-sphere have dimension $`(\ell+1)^2`$. For complex irreducibility, the stabilizer of a point fixes just the zonal line. Invariant polynomials there use only the axial coordinate and squared transverse radius, and harmonicity determines consecutive coefficients. A commuting projection must therefore act by the same scalar on all reproducing vectors, which span. Orthogonality of the rotation matrix entries, normalized by $`\ell+1`$, gives a Hilbert–Schmidt bound $`n^p/(\ell+1)`$ by Bessel applied to each transfer entry and summing squares. This avoids any extra factor from the number of vector coordinates.

Initial moment norm in mean square is at most $`n^{p/2}`$. Point evaluation costs $`\ell+1`$ by the constant diagonal of the projection kernel. The summed tail beyond $`L=n^{10}`$ is bounded by

```math
 O_T(n^{p/2+pT}L^{2-T})=O_T(n^{22-6T}).
```

This is smaller than $`n^{-510000}`$. Truncation and that size identity shift give positive $S,H$ everywhere by continuity and almost everywhere accuracy to $`n^{-500000}`$. The integrated untruncated norm is $`O(n^2)`$. The projection kernel costs $`O(L^3)`$, and three great-circle derivatives at most $`O(L^4)`$ more by Fourier coefficients. Thus $`n^{100}`$ suffices.

Use the parent's $`\tau=n^{-1000}`$, $`\lambda=n^{-100}`$, $`h=n^{-30000}`$, $`\rho=n^{-100000}`$, $`W=(S+\tau I)^{-1}`$, $`A=S+H[W]`$ and $`R=\lambda I-\lambda^2(A+\lambda I)^{-1}`$. With $`w=1+B_y^*W B_y`$, contraction of the second moment factor in $H$ costs at most $`n\|W\|`$ in operator norm. Moving its positive square roots inside the traced factor preserves positivity. Thus $`A_0=\mathbb E[w B_y B_y^*]`$ is within $`n^{-490000}`$ of $A$. The bounds $`w\le n^{202000}`$ and $`\mathbb E[w\mid y]\le n+2`$ follow from the deterministic norm of $B$ and $`\mathrm{Tr}(WS)\le n`$, respectively, including the moment discrepancy.

The next argument needs only the typical $`R''`$ bound of (8). Restriction to a great circle gives rational trigonometric entries through two inverse operations. Clearing the first determinant costs degree $`nL`$ and the second at most $`2n(n+1)L`$. Denominators stay nonzero by the ridges. Three differentiations and taking real and imaginary parts cost only constant factors, so degrees are at most $`n^{13}`$ eventually. For a real entry $u$ or its derivative, the fraction with $`|u|\le B_*`$ and $`|u'|\gt M_*`$ is $`O(n^{13}B_*/M_*)`$ by counting monotone arcs and their variation in the indicated band. Constant functions pass automatically. With $`0\le R\le\lambda I`$, take successive thresholds $`n^{-70},n^{-41}`$. Even allowing $`2n^2`$ real entries and six frame directions, failure probability vanishes by rotational invariance along each circle. This gives $`\|R''(0)\|\le n^{-39}`$. A uniform small-curvature claim at *every* null would fail even for $`A(t)=t^2`$.

Select the six directions of (8) from one random frame. Jitter only the prefix endpoint within a radius $`\rho`$ cap and draw its conditional Haar completion. Its marginal remains Haar. Each tested suffix endpoint, including the center, is uniform. Given an endpoint, the conditional prefix density relative to Haar is a mixture of cap densities bounded by $`O(\rho^{-3})`$. Consequently the mean weighted discrepancy at each test is at most

```math
 O_T(n^{202000+300000+1-c})+\rho(n+2).
```

The second term moves the target back to the original frame center. Both are little-oh of $`n^{-99000}`$. Markov, the bound on $a$, and a finite union bound select one actual prefix with $`\|a\|\le n`$ and (9) at every test together with the curvature bounds. The conditional moment estimates hold at these points since their marginal laws avoid null sets.

## Independent variational proof of linear response

Along one selected great circle put $`A(t)=A(y_v(t))`$ and similarly for $R$. Hold $`z=(A(0)+\lambda I)a/\lambda`$ fixed. For any real $t$ consider

```math
 E(t)=\min_b\{b^*A(t)b+\lambda\|b-z\|^2\}=z^*R(t)z,\qquad b(t)=\lambda(A(t)+\lambda I)^{-1}z .
```

These follow by completing the Hermitian square. At zero the minimizer is $a$. The uniform derivative estimates through order three for $A$ cost at most $`n^{5000}`$ by the product rule, using at most four factors of $W$, three differentiated factors of $S$, one factor from $H$ and the partial trace. By (9) and the moment approximation, $`a^*A(0)a\le2n^{-99000}`$, so $`\|A(0)a\|^2\le 2n^{-94000}`$ and $`\|z\|\le n+1`$. Hence

```math
 E(0)=a^*A(0)a+\|A(0)a\|^2/\lambda=O(n^{-93900}),\qquad |E''(0)|=O(n^{-37}).
```

Differentiating the inverse with norm at most $`n^{100}`$ yields $`|E'''|\le n^{16000}`$ and $`\|b''\|\le n^{11000}`$ uniformly. The former uses at most four inverse and three differentiated matrix factors, the latter at most three and two. A central difference now removes the first derivative entirely,

```math
 0\le E(h)\le E(h)+E(-h)\le 2E(0)+h^2|E''(0)|+O(h^3 n^{16000})=o(h^2).
```

The negative displacement needs no sampled prefix estimate. The penalty at zero and $h$ implies $`\|b(h)-a\|/h=o(n^{50})`$. Thus $`d_v=-b'(0)`$ has norm at most $`n^{50}`$ eventually, by the uniform second derivative. It is real linear in the tangent direction by smooth differentiation, and equals the parent's $`(A(0)+\lambda I)^{-1}A'(0)a`$. We have

```math
 \|A(h)^{1/2}(a/h-d_v)\|\le \sqrt{E(h)}/h+O(n^{2500}h n^{11000})=o(1).
```

Replacing $`A(h)`$ in the squared form by $`A_0(y_v(h))`$ costs $`O(n^{-490000}(n/h+n^{50})^2)=o(1)`$. This proves (10) without assuming a derivative of any scalar amplitude.

## Returning to the center without phase selection

At the displaced endpoint set $`u=a^*B_y/h`$, $`v_*=d_v^*B_y`$ and $`k=(1-\cos h)/h^2`$. Equations (9) and (10) imply

```math
 \mathbb E[w(|v_*|-\sqrt k)^2]\le 2\mathbb E[w|v_*-u|^2]+2\mathbb E[w\,\bigl||u|^2-k\bigr|]=o(1).
```

In particular $`\mathbb E|v_*|^2=O(1)`$, so $`d_v^*(S+\tau I)d_v=O(1)`$ using the moment error and $`\tau n^{100}=o(1)`$. Weighted Cauchy–Schwarz bounds $`|v_*|^2`$ pointwise by $`O(1)w`$. Multiplication by the other factor $`(|v_*|+\sqrt k)^2`$ now yields (11). Transport of the unweighted squared error to the center costs at most $`O((hn^{100}+n^{-500000})(1+n^{200}))=o(1)`$ by the second and fourth moments. All six directions now test the same conditional law.

For a single center sample form the real Gram matrix $G$ of the three complex responses. Its rank is at most two, so $`\|G-kI\|_F^2\ge k^2`$ by testing a null vector. Write the three diagonal errors as $`e_i`$ and the errors in the normalized pair-sum directions as $`e_{ij}`$. Then $`G_{ij}=e_{ij}-(e_i+e_j)/2`$ for distinct indices. Consequently

```math
 k^2\le \|G-kI\|_F^2\le 5\left(\sum_i e_i^2+\sum_{i\lt j}e_{ij}^2\right).
```

Taking expectation contradicts $`k\to1/2`$. This holds for arbitrary phases. Replacing the fourth moment by a product of moments from independent suffixes would lose the same-sample comparison.

## Consequence and verification limits

[Glasser et al., v2, definitions (3)–(6)](https://arxiv.org/pdf/1907.03741v2#page=3) count the terminal flag on the purification side only. [Table 3 and Proposition 5](https://arxiv.org/pdf/1907.03741v2#page=7) distinguish the two starred purification comparisons with complex scalar amplitudes from an exact **real** lower bound for nonnegative trains. This argument gives exponential growth even for arbitrary complex phases at the stated positive tolerance, hence also for exact conversion. It does not compare all input classes at fixed TV. A polynomial approximation to $`\sqrt{1-z}`$ on the fixed interval $`[-1,1]`$ makes this particular source easy at fixed tolerance by taking $`z=\widehat x^\top\widehat y`$ and using sums and tensor products of fixed-width trains. Conversely [RANK (1)](j20-rank-born-upper.md) would give polynomial scalar width at the tested precision for bounded nonnegative cut ranks, so this source cannot satisfy that hypothesis. No ordering change, runtime theorem or priority is inferred.

[Lean](j20-check-purification.lean) verifies the quantitative six-test inequality over real and imaginary coordinates with trust zero, reporting `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-check-purification.py) checks 12 singular rotating covariances with ridge down to $`2^{-512}`$, 15,625 planar triples and integer exponent budgets. The parent Python and Lean controls replayed. The continuous argument, estimates and realization are hand proofs. A fixed-TV barrier would require another argument or family.
