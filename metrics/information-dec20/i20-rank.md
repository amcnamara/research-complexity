# Four-dimensional prefix fits can require unbounded sequential quantum memory

RANK · `i20-rank` · 20 December 2026 · starting revision `00598945b` · [program](https://github.com/amcnamara/research-complexity/blob/2c9d8f1c1e20f6acb5d8d0965ce2af1fc79aa38e/PROGRAM.md#compatible-semidefinite-representations-rank) · [parent family 885](../../branches/approximate-psd-ranks-of-the-two-cubic-totals.md)

**Result.** There is an explicit binary process whose length-$N$ law $`P_N`$ has real PSD rank at most four across every full prefix–suffix cut. For each fixed positive integer $d$ there is $`c_d\gt0`$ such that for all sufficiently large $N$, every sequential quantum generator of complex memory dimension at most $d$ has output law $Q$ satisfying

```math
\mathrm{TV}(P_N,Q)\ \ge\ 1-\exp(-c_d N).
```

Even at four sites with growing alphabets, three cut ranks at most $`4,3,4`$ allow unbounded exact memory. The proof gives a positive error floor there for each fixed $d$. The exponential bound uses longer binary strings. Neither the error floor nor the dependence of required dimension on accuracy and length is quantified explicitly.

A cut matrix has the probability of each concatenation as its entry. PSD rank is the least size of positive semidefinite factors whose trace products give these entries. A generator starts with a density matrix. Each site uses an instrument, one completely positive (CP) map per outcome, summing to a trace-preserving map. Maps may depend on time and length. All persistent classical or quantum information must pass through the memory. Fresh local randomness is free. There is no free shared seed, earlier output access or external control depending on past observations. TV is half the sum of absolute probability differences.

## One necessary test of common transitions

Group any consecutive outputs as $`x,(a,b),z`$. Let $`R_x`$ be the unnormalized memory after $x$, $`\Phi_{ab}`$ the composed middle operation, and $`E_z`$ the final effect for $z$. In particular the same operation applies for every earlier $x$. With input index first, let $`J_{ab}=\sum_{ij}|i\rangle\langle j|\otimes\Phi_{ab}(|i\rangle\langle j|)`$. This is positive semidefinite by applying the extended operation to an unnormalized maximally entangled state. Direct expansion gives

```math
Q(x,a,b,z)=\mathrm{tr}(E_z\Phi_{ab}(R_x))
=\mathrm{tr}\big((R_x^{\mathsf T}\otimes E_z)J_{ab}\big).
```

Thus the matrix with rows $`(x,z)`$ and columns $`(a,b)`$ has complex PSD rank at most $`d^2`$. This test covers all choices of encodings, including singular states. It uses the interval between two boundaries and keeps every output. We only need necessity.

## A finite law with easy prefix cuts

Use the grid $`G_m=\{0,1,\ldots,2^m-1\}/2^m`$ for $`m\ge1`$. Each of $`x,a,b,z`$ is in $`G_m^3`$. Give their concatenation weight $`F(x-a,z-b)`$ and normalize to a law $`B_m`$, where subscripts cycle through three indices and

```math
F(u,v)=\sum_i (u_i^2+u_{i-1}^2)v_i^2-2\sum_{i\lt j}u_i u_j v_i v_j.
```

This Choi-type form is nonnegative. The matrix in $v$ has the displayed diagonal and off-diagonals $`-u_i u_j`$. Its principal minors of orders one and two are nonnegative. With $`(A,B,C)=(u_1^2,u_2^2,u_3^2)`$, its determinant is $`A^2B+B^2C+C^2A-3ABC\ge0`$ by arithmetic–geometric mean. The form is positive for nonzero multiples of the first and second coordinate vectors respectively, so the normalizer is positive. Write $`F(u,v)=v^{\mathsf T}M(u)v=u^{\mathsf T}L(v)u`$. Both matrices are PSD by nonnegativity.

Print each coordinate in $m$ binary digits, in order $`x,a,b,z`$. At the central cut use $`M(x-a)`$ and $`(z-b)(z-b)^{\mathsf T}`$. Before that cut write $`x-a=p+q`$ for the signed digit contributions of prefix and suffix. Use the outer product of $`(p,1)`$ and the suffix matrix

```math
[I_3\ q]^{\mathsf T} L(z-b)[I_3\ q].
```

After the central cut reverse the roles with $`z-b`$ and $`M(x-a)`$. Absorb normalization into one factor. This covers all $`12m-1`$ bit cuts including cuts within a coordinate.

## The middle interval has unbounded PSD rank

Write $`t=(x,z)`$, $`s=(a,b)`$ and $`H(t-s)=F(x-a,z-b)`$. The unnormalized interval matrices are nested samples of the continuous kernel $`H(t-s)`$ on the six-dimensional unit cube. Scaling by a positive scalar leaves the rank unchanged.

**Compactness.** For any finite nonzero matrix with entries in $`[0,C]`$ and complex PSD factors of size $r$, one can arrange row traces at most $r$ and column traces at most $C$. Compress both sides to the joint support of the row factors $`A_i`$. On this space choose $D$ maximizing determinant in their convex hull. It is invertible since their average is. The right derivative of log determinant toward any $`A_i`$ gives $`\mathrm{tr}(D^{-1}A_i)\le\dim D`$, where the dimension refers to the support. Conjugate rows by $`D^{-1/2}`$ and columns by $`D^{1/2}`$. Each new column trace is a convex combination of entries. Pad by zeros if necessary. The zero matrix is trivial. This also proves closedness at fixed size for entrywise convergence on finite matrices.

Suppose a fixed $r$ sufficed on all grids. Use these bounds with the maximum of the kernel on the cube. A diagonal subsequence yields factors for all pairs of dyadic points. For each other row point take a cluster point of factors along dyadic rows approaching it. This preserves all dyadic columns at once. Then extend columns in the same way against all rows. Thus $`H(t-s)=\mathrm{tr}(A_t B_s)`$ throughout the cube, without a regularity assumption on either family.

**Local smooth factors.** Pick columns $`B_{s_j}`$ forming a real basis for the span of the column factors. On the open cube impose the finitely many equations

```math
\mathrm{tr}(U U^* B_{s_j})=H(t-s_j).
```

They are polynomial in real coordinates of $t$ and of the complex matrix $U$. They have a solution at every $t$ by taking a square root of $`A_t`$. By semialgebraic selection and generic smoothness ([Fawzi v1, Theorems 6 and 4](https://arxiv.org/pdf/1905.02575v1#page=8)), choose a solution $`U(t)`$ smooth near some interior point $w$. For the smoothness theorem extend the selected entries by zero outside the open cube and avoid the finite union of exceptional algebraic sets. Every column identity holds by linearity and the original factorization. In particular fix $`s=w`$ to obtain

```math
H(h)=\left\|B_w^{1/2}U(w+h)\right\|_F^2
```

near zero. Each real and imaginary entry is smooth and along every ray vanishes to order at least two since its square is bounded by a homogeneous quartic. Substitute $`h=\lambda(u,v)`$, divide by $`\lambda^4`$ and let $`\lambda\to0`$. The quadratic Taylor terms would express $F$ as a sum of squares of real homogeneous quadratics everywhere. Each must vanish on $`(u,0)`$ and $`(0,v)`$, hence be bilinear.

**Contradiction.** Each summand $`u^{\mathsf T}Cv`$ vanishes at $`u=v=(s,t,1)`$ for all signs $`s,t`$, since $F$ vanishes there. Multiply by $`st`$ and average to get $`C_{12}+C_{21}=0`$. At $`(e_2,e_1)`$ the value of $F$ is zero, forcing $`C_{21}=0`$. Thus every summand vanishes at $`(e_1,e_2)`$, where $F$ is one. This is impossible. Consequently the interval PSD ranks grow without bound and the common-transition test rules out every fixed dimension eventually.

## What survives approximation

**A single block.** Fix $d$. There is $`\delta_d\gt0`$ such that every sufficiently fine block $`B_m`$ has TV distance at least $`\delta_d`$ from all dimension-$d$ generators. Otherwise, along a subsequence going to infinity there are such laws with TV tending to zero. Multiply their interval matrices by the respective target normalizers. The mean absolute entry error relative to the unnormalized kernel tends to zero, since the normalizer divided by the number of entries is at most the kernel maximum. Here the error is absolute, including on target zeros.

Fix any coarse dyadic grid. For each of its row and column points choose a fine grid point uniformly from a small cube extending to the right in each coordinate, independently for rows and columns. At fixed positive dyadic side length small enough to stay inside the unit cube, each such cell occupies a fixed positive fraction of the fine grid. Hence the expected sum of entry errors on the selected finite submatrix tends to zero. Shrink the side length through dyadic values and choose a sufficiently fine subsequence and realizations for which that sum tends to zero. Continuity gives entrywise convergence to the coarse kernel. The submatrices have complex PSD rank at most $`d^2`$, so by closedness every coarse kernel would have that bound, a contradiction.

**One process for all dimensions.** Concatenate independent blocks $`B_{m(j)}`$ for $`j=1,2,\ldots`$, with $`m(j)=1+\nu_2(j)`$, where $`\nu_2`$ counts factors of two. Take the first $N$ bits. For any cut, complete blocks on either side only scale rows or columns. If the last block is truncated, summing suffix factors over completions preserves positivity and size. A boundary cut is a product. All prefix ranks remain at most four.

Fix a scale $m$ with the single-block gap for $d$. After any positive-probability output history of the competitor its conditional next-block law is produced from the current normalized memory with the same dimension budget. Future unobserved outputs sum out by trace preservation. On every block of scale $m$ its root fidelity with the target block is at most $`\eta=\sqrt{1-\delta_d^2}\lt1`$, decreasing $`\delta_d`$ if necessary to keep $`\eta\gt0`$. Indeed Cauchy–Schwarz on the sum and difference of the square roots gives $`\mathrm{TV}^2\le1-(\sum\sqrt{pq})^2`$.

Extending the two prefix laws by a block multiplies each history's contribution $`\sqrt{p(h)q(h)}`$ to root fidelity by the conditional root fidelity. Zero contributions stay zero. The target conditional law is the fresh block, so the multiplier is at most $`\eta`$ on the chosen scale and at most one otherwise. Thus the competitor need never reset.

The first $J$ blocks have total length $`12\sum_{k\ge0}\lfloor J/2^k\rfloor\le24J`$. Among $`J=\lfloor N/24\rfloor`$ blocks the chosen scale occurs $`\lfloor J/2^{m-1}\rfloor-\lfloor J/2^m\rfloor\ge J/2^m-1`$ times. The overlap $`1-\mathrm{TV}=\sum\min(p,q)`$ is bounded by root fidelity, hence by $`\eta^{J/2^m-1}`$. This proves the claimed exponential convergence for every fixed $d$, uniformly over length-dependent instruments.

## Comparison and verification

The [archived two-list argument](../../branches/approximate-psd-ranks-of-the-two-cubic-totals.md#two-lists-without-a-common-purification) permits different fits of partial statistics. Here even exact fits of full cuts fail to ensure a common generator of any size bounded solely by those ranks. This does not invalidate a lower bound that only uses separate fits.

- [Fawzi, v1, 4 May 2019, Sections 4 and 5](https://arxiv.org/pdf/1905.02575v1#page=10) ([published](https://doi.org/10.1007/s00220-021-04163-2)) uses smooth selection and translation to obstruct semidefinite lifts. We use its standard selection and smoothness statements and adapt the homogeneous Taylor argument to the span of sampled interval columns. Our cyclic extra squares have coefficient one, versus two in that paper's displayed Choi example. Positivity and failure of sums of squares were derived above for this coefficient.
- [Fanizza, Lumbreras and Winter, v2, 5 May 2023, Theorems 7 and 8](https://arxiv.org/pdf/2209.11225v2#page=6) ([published](https://doi.org/10.1007/s00220-023-04913-4)) exclude finite quantum realizations of processes using invariant cones. Their stated results concern a common process realization. The present finite comparison explicitly bounds every real prefix PSD rank and allows new instruments at each time and horizon. Priority of this comparison is open.

[Lean](i20-rank.lean) proves `IntervalRank.no_bilinear_sos`, the six evaluation tests excluding every finite bilinear sum of squares. Pinned Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. The [Python controls](i20-rank.py) check all 45,056 full bit-cut entries and principal minors at scale one, 6,561 Gaussian-integer instances of the interval identity (2,892 fail if the transpose is dropped), and 32,767 schedule prefixes. These are author checks. The general PSD, compactness, selection, Taylor, approximation and repetition arguments remain handwritten. Class obligations are unchanged.

Run from the repository root with the sibling Mathlib checkout built at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-rank.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank.lean)
```
