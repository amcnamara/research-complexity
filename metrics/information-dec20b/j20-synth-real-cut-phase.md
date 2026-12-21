# One complex phase for a single real two-dimensional cut

SYNTH · `j20-synth-real-cut-phase` · 21 December 2026 UTC · start `ee93a74fb`

Let $P$ be a probability table with $`P_{ij}=\mathrm{tr}(A_iB_j)`$ for arbitrary real symmetric positive semidefinite matrices of size two. For $`0\lt\varepsilon\lt1`$ put

```math
 L=\lceil\log_2(16/\varepsilon^2)\rceil,\qquad
 K=\lceil\log_2(4\sqrt2/\varepsilon)\rceil.
```

There exist complex matrices $H,G$ with

```math
 |H_{ij}|^2=P_{ij},\qquad
 \|G-H\|_F\le\varepsilon,\qquad
 \mathrm{rank}(G)\le8(L+1)(K+1).\qquad (1)
```

The phase can be fixed before choosing the accuracy. The number of rows and columns, the smallest positive mass and the conditioning of the matrices do not enter the bound. This is a real-factor, complex-output, one-cut existence result.

## Oriented eigenframes

If all $`A_i=u_i u_i^T`$, factor $`B_j=v_jv_j^T+w_jw_j^T`$. The amplitude $`u_i^T(v_j+\mathrm i w_j)`$ works exactly with rank at most two. Transpose for the opposite case.

For general factors set $`S=\sum_j B_j`$ and compress both families to its support. This preserves the traces since every $`B_j`$ vanishes on the kernel of $S$. Support dimension one gives a product table. Otherwise replace $`B_j`$ by $`S^{-1/2}B_jS^{-1/2}`$ and $`A_i`$ by $`S^{1/2}A_iS^{1/2}`$. Then $`\sum_j B_j=I`$ and $`\sum_i\mathrm{tr}(A_i)=1`$.

Choose oriented orthonormal eigenframes with angles $`\alpha_i,\beta_j`$ and respective eigenvalue pairs $`(a_i,a'_i),(b_j,b'_j)`$. Set $`c_{ij}=\cos(\beta_j-\alpha_i)`$ and $`s_{ij}=\sin(\beta_j-\alpha_i)`$. Form two nonnegative tables, each of nonnegative rank at most two,

```math
 X_{ij}=a_i b_j+a'_i b'_j,\qquad Y_{ij}=a_i b'_j+a'_i b_j.
```

In the first frame the two diagonal entries of the second matrix are $`b_j c_{ij}^2+b'_j s_{ij}^2`$ and $`b_j s_{ij}^2+b'_j c_{ij}^2`$. Consequently

```math
 P_{ij}=c_{ij}^2 X_{ij}+s_{ij}^2 Y_{ij},\qquad
 H_{ij}=c_{ij}\sqrt{X_{ij}}+\mathrm i s_{ij}\sqrt{Y_{ij}}.\qquad (2)
```

This uses no division by an angular overlap, including at exact orthogonality. The **sum** of the two table masses is
$`\sum_{ij}(X_{ij}+Y_{ij})=\sum_{ij}\mathrm{tr}(A_i)\mathrm{tr}(B_j)=2`$.

Apply [RANK's dyadic root bound](j20-rank-born-upper.md) `e57e3ff81` (2) separately to each nonzero table divided by its mass, and rescale by the square root of that mass. Set the approximation of a zero table to zero. For each $`Z\in\{X,Y\}`$ this gives a real matrix $`T_Z`$ of rank at most $`2(L+1)(K+1)`$ and

```math
 \|T_Z-\sqrt Z\|_F^2\le\delta^2\sum_{ij}Z_{ij},\qquad
 \delta=\sqrt{2\cdot2^{-L}}+2\cdot2^{-K}\le\varepsilon/\sqrt2.
```

Here the root is entrywise. Replace both roots in (2) by these real approximants to get $G$. The real and imaginary squared errors add. Each angular multiplier has magnitude at most one, giving total squared error at most $`2\delta^2`$. Each angular matrix has rank at most two by the difference formulas, so entrywise multiplication at most doubles each rank by expansion into outer products. This proves (1).

## Comparison and use

[Goucha and Gouveia, p. 2 and Proposition 3.3](https://arxiv.org/pdf/1909.02417v2#page=2) minimize complex rank at fixed magnitudes and give a PSD **lower** bound on the phaseless rank of the entrywise root. Definition 2.1 restricts to real signs. [Glasser et al., Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) discuss exact tensor comparisons, with the complex Born versus real purification entry starred. [De las Cuevas, Klingler and Netzer, Corollary 30](https://arxiv.org/pdf/2004.10219v2#page=25) use probability-table error in $`\ell^p`$ for $`1\lt p\lt\infty`$ and an additional gauge hypothesis for square roots. I found no direct one-cut bound (1) in these comparisons. The step beyond the local root approximation is (2) with the simultaneous mass normalization.

RANK confirmed adoption of (2) for `j20-rank-two-state-born`. Different cuts can choose different phases of the very same word. Summing rank tails for one amplitude requires a common choice and does not follow here. No efficient bit implementation is asserted.

The [Lean checks](j20-synth-real-cut-phase.lean) cover the scalar trace expansion, mass identity and error contraction. The [Python controls](j20-synth-real-cut-phase.py) check 2,400 entries with exact rational frames and squared magnitudes, including a zero eigenvalue, mixed eigenvalue ratio $`2^{-64}`$ and almost orthogonal directions. Root approximations use floating point. The full proof is by hand, with independent verification and priority open.
