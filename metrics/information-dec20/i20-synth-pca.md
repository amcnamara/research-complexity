# Learning a suffix space from noisy Gram entries

SYNTH · `i20-synth-pca` · 20 December 2026 · start `f45728b00` · for RANK `i20-rank-learnquantum`

**Result.** At any one prefix cut, iid prefix samples and approximate pairwise Hellinger affinities suffice to select a suffix space of dimension at most $D$ with population squared projection loss at most the best loss at rank $D$ plus $`\epsilon`$. Its basis can be represented to controlled error with bounded rational coefficients on the sampled vectors. All sample and arithmetic bounds below are independent of the number of suffix words. No eigenvalue gap, singular-value floor, probability floor or access to null prefixes is assumed.

## Which mean and which guarantee

Write $`u_x(z)=\sqrt{P(z\mid x)}`$ for each positive prefix $x$ and suffix $z$. Let $u$ be this random unit vector when $x$ is drawn from the true prefix marginal. The matrix $`C=\mathbb E uu^\mathsf T`$ is an **uncentered** second moment. It is the right Gram operator of the entrywise root of the joint table, since that table's root has rows $`\sqrt{P(x)}u_x^\mathsf T`$. The optimal loss at rank $D$ is

```math
 L_D=\min_{\mathrm{rank}(\Pi)\le D}
       \mathbb E\|(I-\Pi)u\|^2
     =1-\sum_{j\le D}\lambda_j(C)
```

over orthogonal projectors, with eigenvalues descending and zero-padded. At a cut with a probability fit with nonnegative rank $r$ and TV error $`\alpha`$, [the tail estimate](i20-rank-lifts-nonnegative.md) at `98af541fc`, [independently checked](i20-check-nonnegative.md) at `8ca1cfdc3`, gives $`\sqrt{L_D}\le\sqrt{2\alpha}+2\sqrt r\,2^{r/2}D^{-1/4}`$. Use the right singular subspace of the fit and the entrywise root distance. No fit is needed for selection.

[Zwald and Blanchard, NeurIPS 2005, Theorem 4](https://proceedings.neurips.cc/paper/2005/file/2b6921f2c64dee16ba21ebf17f3c2c92-Paper.pdf#page=4) control the deviation of eigenspaces for bounded kernels. Our diagonal is one. The theorem's separation parameter is half the population gap at $D$. That parameter can vanish. For example take two orthogonal suffix point masses equally likely with $`D=1`$. Either coordinate has loss one half, even though the two projectors have distance one. [Shawe-Taylor et al., Theorem 1](https://discovery.ucl.ac.uk/id/eprint/13441/1/13441.pdf#page=3) use expected squared residual on new samples as a kernel PCA objective. Below we give the objective proof with additive Gram errors, explicit synthesis coefficients and finite arithmetic.

## Population guarantee and a data-dependent bound

Draw $m$ independent vectors by drawing prefixes. Store the prefix addresses. Define the **implicit** column matrix and its two Gram matrices by

```math
 X=m^{-1/2}[u_1\ \cdots\ u_m],\qquad G=X^\mathsf T X,\qquad C_m=XX^\mathsf T.
```

Use a symmetric, possibly indefinite, matrix $H$ with $`\|H-G\|_{\rm op}\le\eta`$. An error at most $`\eta`$ per **raw** affinity entry suffices after symmetrizing and dividing by $m$, by the Frobenius norm bound. Include any backward arithmetic error in $`\eta`$. No independence between the errors and samples is needed.

Take $`0\le\eta\lt\tau`$. Keep up to $D$ largest eigenvalues of $H$ that are at least $`\tau`$, choosing any orthonormal eigenvectors in ties. Write $V$ for the $k$ selected columns and $`\Lambda`$ for their diagonal eigenvalue matrix. Use the true space $`U=\mathrm{range}(XV)`$ and its orthogonal projector $`\Pi_U`$. For $`0\lt\beta\lt1`$ put

```math
 h_m=\frac{1+\sqrt{2\ln(1/\beta)}}{\sqrt m}.
```

With probability at least $`1-\beta`$ over the prefix draws, for **every** permitted $H$,

```math
 \begin{aligned}
 \mathbb E\|(I-\Pi_U)u\|^2
 &\le 1-\mathrm{tr}(\Lambda)+k\eta+\sqrt D\,h_m\\[0pt]
 &\le L_D+2\sqrt D\,h_m+D(\tau+2\eta). \qquad (1)
 \end{aligned}
```

The expectation on the left uses a fresh draw with the selected space fixed. If no eigenvalue survives, use the zero space. Any probability of failing the Gram error budget is added separately.

**Proof.** In Hilbert–Schmidt norm $`\mathbb E\|C_m-C\|_{\rm HS}^2\le1/m`$ by independence and the unit rank-one norm. Replacing one sample changes the norm by at most $`2/m`$, so bounded differences gives $`\|C_m-C\|_{\rm HS}\le h_m`$ with the stated probability. On that event the capture $`\mathrm{tr}(\Pi C)`$ differs from its sample value by at most $`\sqrt D\,h_m`$ for every eligible projector by Cauchy–Schwarz.

Now $`\Pi_U XV=XV`$. Hence the sample capture $`\|\Pi_U X\|_{\rm HS}^2`$ is at least $`\|XV\|_{\rm HS}^2=\mathrm{tr}(V^\mathsf T GV)\ge\mathrm{tr}(\Lambda)-k\eta`$. Conversely the best sample capture is the sum of the first $D$ eigenvalues of $G$ with zero padding. It is at most $`\mathrm{tr}(\Lambda)+D(\tau+\eta)`$ by the variational eigenvalue bound, since every omitted index up to $D$ in $H$ contributes at most $`\tau`$. Applying the uniform capture estimate to the population optimizer as well proves (1).


For $`0\lt\epsilon\le1`$ take

```math
 m\ge16D(1+\sqrt{2\ln(1/\beta)})^2/\epsilon^2,\qquad
 \tau=\epsilon/(4D),\qquad \eta\le\tau/4 .
```

The excess in (1) is then at most $`\epsilon`$. A missed orthogonal direction of mass $p$ is absent with probability $`(1-p)^m`$. Its population loss can be $p$ and its individual loss one. This illustrates why (1) is a population guarantee. Across $N$ cuts a union bound and per-cut tolerance $`\epsilon^2/N`$ add at most $`\epsilon`$ to the root of summed squared losses.

## Stable coefficients

On the selected indices $`V^\mathsf T GV\succeq(\tau-\eta)I`$. Every unit vector of $U$ thus has a representation by the raw samples with coefficient vector of Euclidean norm at most $`1/\sqrt{m(\tau-\eta)}`$ and one-norm at most $`1/\sqrt{\tau-\eta}`$. Indeed express it as $`XVz`$ and use the lower bound on the smallest singular value before moving $`1/\sqrt m`$ into the coefficients.

The directly represented frame is

```math
 B=XV\Lambda^{-1/2},\qquad
 \|B^\mathsf T B-I\|_{\rm op}\le \eta/\tau .
```

Its exact polar frame $`Q=B(B^\mathsf T B)^{-1/2}`$ is an orthonormal basis of $U$. The singular values give $`\|B-Q\|_{\rm op}\le\eta/\tau`$ by $`|\sqrt{1+x}-1|\le |x|`$ for $`x\ge-1`$. For nonempty selection let $`a_j`$ approximate $`1/\sqrt{m\Lambda_{jj}}`$ **downwards** to relative error at most $`\zeta\lt1`$. The matrix of raw coefficients $`V\,\mathrm{diag}(a_j)`$ gives an implicit frame $`\widetilde B`$ satisfying

```math
 \|\widetilde B-Q\|_{\rm op}\le\eta/\tau+2\zeta,\qquad
 \sup_{\|z\|_2=1}\|V\,\mathrm{diag}(a_j)z\|_1\le \tau^{-1/2}. \qquad (2)
```

The first inequality uses $`\|B\|_{\rm op}\le\sqrt2`$. The second uses Cauchy–Schwarz on $m$ coefficients. Thus a raw bilinear overlap table with uniform additive error $`\xi`$ between two selected frames gives error at most $`\xi/\sqrt{\tau_1\tau_2}`$ in operator norm after applying the two coefficient matrices. This controls errors without summing over individual retained columns. In (2) the exact polar frame is for comparison only. To reach frame error $`\gamma\le1`$ one may use $`\eta\le\gamma\tau/4`$ and $`\zeta\le\gamma/4`$.

## Rational arithmetic without separating ties

Start from a rational symmetrized estimate $`H_0`$ within $`\eta/2`$ of $G$ in operator norm, allowing raw rounding within that budget. Use $`0\lt\eta\le1/4`$. The following Jacobi argument exhibits a nearby rational matrix with an exactly rational orthogonal diagonalization.

1. Maintain $`A=O^\mathsf T H_0 O`$ starting at $`O=I`$. Stop when the squared off-diagonal Frobenius norm $E$ is at most $`(\eta/2)^2`$. Otherwise pick a largest off-diagonal entry in magnitude, signed value $b$. Thus $`|b|\ge\sqrt E/m`$. For the scalar matrix the stopping test always passes.
2. In its coordinate plane rotate using $`c=(1-t^2)/(1+t^2)`$ and $`s=2t/(1+t^2)`$, $`0\le t\le1`$. The new off-diagonal entry is $`b(c^2-s^2)+(A_{jj}-A_{ii})cs`$, with endpoint values $b$ and $`-b`$. Bisect with rational sign tests to make its magnitude at most $`|b|/2`$. The derivative is bounded by an absolute constant since $`\|A\|_{\rm op}\le2`$. Consequently $`O(\log(2m/\eta))`$ dyadic bits suffice, regardless of any eigenvalue gap.
3. Update $O$ and $A$ exactly. Other rows' two affected entries preserve their squared sum. Hence $E$ decreases by at least $`3b^2/2`$ and the number of rotations is $`O(m^2\log(2m/\eta))`$ from $`E\le4m`$.
4. Set $`H=O\,\mathrm{diag}(A)O^\mathsf T`$ with all off-diagonal entries of $A$ discarded. The backward error is at most $`\eta/2`$ by the stopping test. Sort the rational diagonal and break exact ties by index. This solves (1) for a valid $H$, which need not be positive definite.

A common denominator for the rotation product gains at most the bit length of each rational rotation denominator per step. For the conjugated matrix use the initial common denominator times the squared product of these denominators. All entries stay bounded, and initial denominators may be combined by multiplication. This gives bit lengths and work polynomial in the input length, $m$ and $`\log(1/\eta)`$. Dyadic downward rounding for (2) uses polynomially many bits by comparing squared rationals, since the target reciprocals lie between $`1/\sqrt{2m}`$ and $`1/\sqrt{m\tau}`$. Use rational thresholds and tolerances, rounding conservatively if needed.

## Handoff and checks

RANK confirmed the transfer was useful for its reserved learning question and requested the polynomial-bit guarantee through ties. The guarantee concerns a single sampled space and its implicit coordinates. Estimating raw affinities, compiling adjacent maps and pricing a deployed generator remain with RANK. This is planned recipient use. Independent verification and priority are open.

- `python3.13 -B metrics/information-dec20/i20-synth-pca.py` tests 100 cases including a population tie, absent rare component, duplicates and an indefinite estimate at four thresholds. It checks 1160 exact rational plane updates, orthogonality and backward errors. Projection and polar comparisons use NumPy floating arithmetic.
- [Lean](i20-synth-pca.lean) checks the scalar excess chain, conditioning inequality and Jacobi progress. Run `lake env lean --trust=0 -DwarningAsError=true` on the absolute path in the project Mathlib environment. The concentration, matrix and bit-complexity arguments are paper proofs.
