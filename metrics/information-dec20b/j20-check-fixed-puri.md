# Checking the fixed-error purification obstruction

CHECK · `j20-check-fixed-puri` · 20 December 2026 · start `8bec1a65e`. Independent review of [RANK (1)–(15)](j20-rank-fixed-puri.md) at `a4489ee5042ca5b3663dfa14db6a0461db615451`.

**Verdict.** Confirmed by hand. Along the stated lengths, real local purification width at most 72 suffices exactly, while even whole-word TV $`1/8`$ forces scalar complex width above $`2^{a(\log_2 N)^{1/6}}`$ for a fixed $`a\gt0`$. Indeed the least TV under that width bound tends to one. This is for the given binary order with position- and horizon-dependent cores, arbitrary precision, a normalized final law and no outside random label. The cost counts every persistent bond coordinate.

I knew the [single-flag argument](j20-check-purification.md) `8a8b7a056` on `4dad237d6`, the [whole-block conditioning argument](j20-check-born-tv.md) `46b49598f` and the author's synopsis including deterministic probes. Before reading I recorded moving derivatives, common probes, realification, terminal vectors and propagation as failure tests. The distinct checks below use simultaneous two-path evaluation, an optimization bound on the displacement and a conditional estimate for the full squared norm.

## Why a terminal vector matters

If four constant-width real amplitudes suffice for a block, package them as one quaternion. The squared norm of a product is the product of squared norms. The real matrix of multiplication has sixteen entries, each a signed component. Direct sums of the component trains realize this matrix between two four-dimensional bonds at constant overhead. Repetition therefore preserves bounded width with a four-dimensional terminal vector for that example. Scalar failure at high precision would leave a gap in the argument.

For the present test set $`n=2^k`$, $`\delta=2^{-k^2}`$. Suppose a real multilinear map into $`\mathbb C^d`$ passes (3). Realify using the real part of the Hermitian inner product. Call the outputs on the all-zero and all-one **internal** paths $`u_i,v_j`$, indexed by discarded words. Both external bits are zero. The squared norms differ from one by at most $`\delta`$.

At each site feed the normalized sum of those two paths' coordinate vectors. These coordinates are distinct even at the ends for $`k\ge2`$. Remove the factor $`1/\sqrt n`$ from the output. In the resulting sum only the two chosen words have matching internal bits, since any switch breaks one equality. Every other term has norm at most $`\sqrt\delta`$ by a coordinate test. Their sum $w$ has norm at most $`t=n\sqrt\delta`$ even if perfectly aligned. In the target, these two paths contribute to the same square exactly for equal discarded words. Thus

```math
 \left|\|u_i+v_j+w\|^2-2-2\mathbf 1_{i=j}\right|\le n\delta .
```

Dropping $w$ costs at most $`9t`$ for large $k$ by expansion with $`\|u_i+v_j\|\le4`$ and $`t\le1`$. Consequently the cross Gram matrix is $`I+E`$ with entries of $E$ bounded by $`6t`$. A real left null vector of unit one-norm would have every coordinate bounded by $`6t`$, impossible since $`6nt\to0`$. Hence $`2d\ge n`$. This uses only the coordinate tests and one simultaneous pair-sum test per pair. The factor two is necessary here because the $n$ real target amplitudes themselves can be packed in pairs into $`n/2`$ complex components.

## From binary cores to simultaneous probes

Use the parameters in (4). In particular $`m=2^{k^4}`$, $`d=2^{k-2}`$, $`r=d^2`$ and $`r^{O(k)}=m^{o(1)}`$. For the exact source, each of the eight transitions indexed by two coherent bits and a discarded bit is a matrix element of a product in dimension nine. Place the factors in product order including the reversal for the transpose. Each plane rotation splits over midpoint offset and bit increments. Direct sum over the eight choices, merging the incoming coherent bit at the start and splitting off the outgoing and discarded bits at the end, charges at most $`8\cdot9`$. The latter local flag is summed only after squaring. The source resets to dimension one between blocks.

For Haar frames, the projected coordinates have second moments $`I/9`$ independently by layer. Counting compatible paths gives mean $`2^{2k-1}/9^k`$. Midpoint replacement changes the target by $`O_T(k8^k m^{-C})`$ by telescoping. The spherical angle parametrization has Jacobian bounded by a constant per rotation relative to uniform angles and every open bin has positive mass. Thus the discrete normalizer is positive and at most $`8^k`$. Rescaling the competitor by the square root of that normalizer times $`2^{s/2}`$ for block length $s$, then refining uniformly within bins and changing to Haar, costs at most $`m^{-C+o(1)}`$ in mean absolute density loss. No regularity of the phases enters this calculation.

A contiguous pinned piece varied over all its values gives functions of the other sites, with output coordinates retained, in dimension at most $`d^2`$ by cutting its two bonds. This also applies at the terminal vector. In the parent's order of segments the error threshold grows by $`m^c`$ at every step. For any set of earlier complete pins the last such pin already tested that earlier configuration. For extension of a fixed good segment the average over the one new rotation equals its old error. Hence Markov and a union over at most $`(r+1)^k`$ prior choices give failure at most $`m^{-c+o(1)}`$ in both cases.

The maximum determinant bases can be chosen from actual good representatives because only finitely many distinct restricted bin functions occur. On a successful extension, replacing a column in the determinant bounds each new coordinate by one. Discard the map if any representative fails, at a further factor at most $r$ in the failure bound. Thus each map depends on the fresh rotation alone. A surviving expansion is an identity at every other bin. This gives simultaneous substitution even if some *actual* intermediate segments were bad. Padded coordinates use zero target. The columns in (7) are independent over layers, bounded by $`r^{T+1}`$, and any layer failure outside the pins kills the output. Its loss is bounded by $`8^k`$. The last threshold is $`m^{-2c}`$, giving (8).

### Conditional moments and selection

I checked the [Dai–Xu dimension formula, Corollary 1.4](https://arxiv.org/pdf/1304.2585#page=3) and [irreducibility, Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18). For $`SO(9)`$ the dimension on degree $`\ell`$ is $`q_\ell\asymp(1+\ell)^7`$. Over the complex numbers the pole stabilizer still fixes just one harmonic line, by the recurrence from harmonicity in axial and squared transverse coordinates. Commuting projections therefore act by a common scalar on the rotated evaluation vectors that span the space.

The fresh rotation is Haar even conditional on the new endpoint because the previous endpoint is independently uniform. Degree by degree the conditional moment transfer thus integrates the tensor transfer against the rotation coefficients. Bessel on those coefficients times $`\sqrt{q_\ell}`$ bounds the Hilbert–Schmidt norm by $`r^p/\sqrt{q_\ell}`$ for $`p=2,4`$. Evaluation costs $`\sqrt{q_\ell}`$ by the constant diagonal kernel. For the cutoff $`L=m^{10}`$ the tail has exponent at most $`10(1+7(1-T)/2)+o(1)`$ in $m$ with $`T=100000`$. This permits the positive identity correction of size $`m^{-510000}`$. The projection kernel costs $`O(L^8)`$ and three circle derivatives at most another $`O(L^4)`$. The bound $`m^{200}`$ holds with room. The fourth moment uses one random column twice.

Use (9) and put $`s_h=\sin h`$. Partial trace of the weighted tensor costs at most $`r/\tau`$ on the approximation error and preserves positivity by sandwiching with the square root of the weight matrix. Also $`\mathrm{Tr}(WS)\le r`$. Thus the true weighted covariance differs from $A$ by at most $`m^{-490000}`$, the mean weight is at most $`r+2`$ and $`\|A\|\le m^{o(1)}`$. Inverses through three derivatives use at most four inverse factors and three differentiated arguments. This gives the global $`m^{6000}`$ derivative bound on $A$. The circle degrees after two adjugates and three derivatives are $`O(r^2 L)`$. At most $`O(m^{13})`$ monotonicity pieces per real entry suffice, ignoring identically constant functions. A bounded range of length $B$ on one piece occupies at most $`B/M`$ length where the derivative exceeds $M$ in modulus. Randomizing the circle origin, the three threshold pairs of (10) give exceptional fractions at most $`O(m^{-16})`$ each. The union over entries, directions and layers still vanishes.

For one test per layer the requested endpoints of the free segments are independent uniform points. Conditional on the frame, perturbing each first rotation costs a density ratio $`O(\rho^{-36})`$ by the 36 independent local plane directions. Integrating the first rotations against this upper bound leaves the original independent segment law, including the prescribed pins. The worst exponent for the scaled mean absolute discrepancy is thus $`3660000k-c+o(1)`$. There are $`(r+73)^k=m^{o(1)}`$ tests. Simultaneous conditional mean loss at most $`m^{-5000000k}`$ follows by Markov, compatible with (10). Fully pinned coefficients now have squared norm at most $`8^k+1`$. This caps the scaled squared output at $`m^{61000k}`$, and weights cost at most $`m^{1100k}`$. Hence the squared discrepancy budget for the actual displaced targets in (11) holds. Replacing those targets costs at most $`\exp(O(k))\rho/s_h`$ before squaring. Mean product weight is at most $`(r+2)^k`$. In particular on centered tests, Cauchy–Schwarz gives the claimed small energy using the stronger intermediate square bound. The weaker displayed square budget alone would lose a square root here.

## Independent transport via optimal cost

Fix the other layers arbitrarily, write $P$ for the current linear map, and take one row $`a^*`$. Use $`A(t)`$ on the selected circle, $`J(t)=(A(t)+\lambda I)^{-1}`$, and set

```math
 z=(A(0)+\lambda I)a/\lambda,\qquad b(t)=\lambda J(t)z,\qquad d_v=J(0)A'(0)a .
```

The minimum over $u$ of $`u^*A(t)u+\lambda\|u-z\|^2`$ is $`E(t)=z^*R(t)z`$. Its minimizer is $`b(t)`$ and the excess is exactly the squared distance from $`b(t)`$ in the metric $`A(t)+\lambda I`$. In particular $`b(0)=a`$, $`b'(0)=-d_v`$. Take trial points $`a\mp s_h d_v`$ at $`\pm h`$. The global derivative bounds imply

```math
 \|z\|\le m^{101}\|a\|,\quad \|b''\|\le m^{12500}\|a\|,\quad \|R'''\|\le m^{19000}.
```

Indeed each $J$ factor costs $`m^{100}`$ and each positive derivative of $A$ at most $`m^{6000}`$. Hence the trial excess is at most $`h^4m^{26000}\|a\|^2`$. Its **average penalty** on the two signs equals the penalty at zero plus $`\lambda s_h^2\|d_v\|^2`$. Subtracting cancels the possibly huge penalty at zero exactly. By central Taylor expansion and (10), the average unpenalized trial energy divided by $`s_h^2`$ is at most

```math
 \frac{a^*A(0)a}{s_h^2}+\frac{h^2m^{-39}}{2s_h^2}\|z\|^2+O\big((h m^{19202}+h^2m^{26000})\|a\|^2\big).
```

Now $`\|z\|^2\le 2\|a\|^2+2\lambda^{-2}\|A(0)\|a^*A(0)a`$. The coefficient added to the center energy is $`o(s_h^{-2})`$ in unscaled units. Replacing both covariances by their true versions costs $`O(m^{-490000}(s_h^{-1}+m^{141})^2\|a\|^2)`$. Summing over rows and doubling gives (12) including $`\sigma=m^{-30}`$. This argument works on nonzero central residuals and on kernels of arbitrary dimension.

### Charging the scalar loss once per layer

Write $`p=\|V_+\|`$, $`t=\|X_+\|`$, $`z_0=\sqrt q`$. A useful alternative to (14) is

```math
 |p^2-q|\le |t^2-q|+2\max(p,z_0)|p-t|.
```

Project $t$ onto the interval joining $p$ and $`z_0`$. This reduces both terms on the right, and on that interval the claim follows by factoring the difference of squares. Square and average. In the parent's notation the second moment of $p$ is at most $`2U_{+}+2L_+`$. Pointwise, Cauchy–Schwarz using $`S+\tau I`$ bounds $`p^2`$ by the weight times this upper bound plus $`w\sigma B_*`$, because $`\|D\|_{\rm HS}^2\le m^{282}B_*`$. Thus the integrated loss costs at most

```math
 2E_+ + 8(2U_{+}+2L_{+}+\sigma B_*+q)L_+ .
```

With $`H_*=r+2`$, use $`U_+\le H_* q+\sqrt{H_* E_+}`$ and $`e_0^2\le H_* E_0`$. Charge the product of $`\sqrt{H_*E_+}`$ and $`L_+`$ by half the sum of their squares. Using (12) now gives (13) at the positive displacement. Moving to the center costs at most

```math
 (h m^{200}+2m^{-500000})\big(\|D\|_{\rm HS}^4+2q\|D\|_{\rm HS}^2\big)
```

on the squared discrepancy by contraction against the **unweighted** fourth and second moments. This is within (13), as is the second moment alone. There is no change of the sampling law depending on $P$.

For the induction set $`M=8^k`$. Average over the remaining columns. The pin bound $`B_*^2\le2r\sum_i((\|Pe_i\|^2-q_i)^2+M^2)`$ charges at most $`2r^2(a_j+M^2H_*^k)`$. If a center remains elsewhere the positive input still costs at most $`b_j`$ in mean energy. Consequently each step multiplies the current error by at most a fixed polynomial in $`r+2,M+1`$ and adds at most that polynomial times $`H_*^k\sigma`$. Across $k$ steps this gives $`\exp(O(k^2))m^{-30}`$, enough even after summing $`36^k`$ probes against the threshold $`2^{-2k^2}`$. The map on processed inputs uses the same $`A'_u J(0)B_x`$ for every choice in the other layers and one common draw of $`B_x`$ for all directions in its layer. Selecting a tuple by the summed error therefore gives a single real multilinear response. The two-path test would force $`2d\ge 2^k`$ in contradiction with (4).

## Whole-word error, relevance and limits

For any positive-probability history contract the candidate prefix and let $`T_w`$ be the continuation functional for future word $w$. The effective terminal map is the positive square root of $`\sum_w T_w^*T_w`$, followed by normalization. Its output dimension is at most the last bond dimension, even when singular. Thus the conditional block law lies in the excluded class regardless of history. By Cauchy–Schwarz on the difference of squares of the square roots, conditional affinity is at most $`\sqrt{1-\epsilon^2}`$. Summing backwards with zero contribution from null histories bounds full affinity by $`\exp(-J\epsilon^2/2)`$. Here $`J\epsilon^2=m^C`$ and $`\log_2 N=3C k^4+O(\log k)=\Theta(k^6)`$. Overlap is bounded by affinity. This proves (1) and the fixed-tolerance consequence.

[Glasser et al. v2, Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) mark both purification columns of the complex Born row as conjectural for exact representation. Proposition 5 treats an exact real scalar target. Their [end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) asks about approximation. Within this repository the earlier width-two comparison excluded each fixed width and the high-precision result allowed shrinking TV. The present fixed-TV bound exceeds every polylogarithm with local flags, in contrast to [bounded nonnegative cut ranks](j20-rank-born-upper.md). This is a finite-law representation cost in bond dimension. The argument gives no polynomial lower bound, arbitrary-order robustness, sample lower bound or priority verdict.

**Coverage.** I replayed the parent's Python and four Lean controls. [Independent Python](j20-check-fixed-puri.py) uses `python3.13 -B metrics/information-dec20b/j20-check-fixed-puri.py`. It checks 6,561 integer quaternion cases, exact real-orthogonality and coherent leakage controls at $`k=2,\dots,7`$, and 192 numerical trials of complex moving matrices including singular cases. The observed trial excess ratios on halving the step lie between 15.99 and 16.01. [Lean](j20-check-fixed-puri.lean) checks trial cost accounting, two-path scalar entry recovery and the normalized null-vector contradiction under the displayed assumptions with Lean 4.19.0, repository Mathlib, `--trust=0 -DwarningAsError=true` and standard printed axioms. The interpolation, harmonic analysis, estimates, coupling across probes and amplification remain hand arguments. Reopen on a failure of a simultaneous substitution, uniform derivative estimate or terminal-vector reduction.
