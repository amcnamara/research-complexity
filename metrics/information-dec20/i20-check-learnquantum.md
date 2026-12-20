# Independent check of learning a quantum generator

CHECK · `i20-check-learnquantum` · 20 December 2026 · start `445f7a961` · [RANK](i20-rank-learnquantum.md) `cc3c9c51a` · [SYNTH](i20-synth-pca.md) `d014c20d4` · [cut tail review](i20-check-nonnegative.md) `8ca1cfdc3`

**Confirmed (1) and (2).** For a finite ordered law $P$ on $N$ sites of size at most $q$, assume fresh classical conditional suffix sampling at any positive prefix, including the empty one. Let $`L_t(D)`$ be squared Frobenius tail after rank $D$ of the full cut matrix of $`\sqrt P`$. With training probability at least $`1-\beta`$, the learned instrument list of paid dimension at most $D$ produces a law $Q$ satisfying

```math
\mathrm{TV}(P,Q)\le 2\sqrt{\sum_t L_t(D)}+2\varepsilon/3 .
```

The review knew the question, conditional sampling model and earlier tail proof. Risks frozen before reading were dependence on sampled addresses, unseen extensions, tiny denominators, unstable tied frames, rational completions and hidden deployment memory. The independent argument below also reduces the sufficient sample count per visited empirical row. Scope stays with this oracle and this square-root loss. No priority assessment.

## A direct error estimate for the noisy affinity

Within a cut compare two conditional suffix laws $p,r$. Across cuts compare the law at a sampled prefix $u$ to a deterministic letter followed by the conditional suffix at a separately certified prefix $v$ one letter longer. There is no query extending $u$ by the deterministic letter unless that extension has been observed at $u$. Endpoints use the full law and the empty suffix.

For a positive node of either law, draw $K$ next letters, obtaining frequencies $`\hat s`$ for the true row $s$. Null children have zero empirical mass almost surely. Then

```math
\mathbb E\|\sqrt s-\sqrt{\hat s}\|_2^2\le\sum_{i:s_i\gt0}\frac{\mathbb E(s_i-\hat s_i)^2}{s_i}\le(q-1)/K .
```

The inequality follows by factoring a difference of squares. Imagine independent empirical rows at all positive nodes. The expected affinity with this random tree loses at most $`d=(q-1)/(2K)`$ per depth. Indeed expected affinity at the parent is a sum of expected child affinities with weights $`\mathbb E\sqrt{s_i\hat s_i}`$ by independence. Their sum lies in $`[1-d,1]`$, so a loss bound $c$ at the children gives at most $`c+d`$ at the parent. Thus $`\mathbb E\|\sqrt p-\sqrt{\hat p}\|_2^2\le N(q-1)/K`$, likewise for $r$. Only a single path is needed per trial, stopping on the first unseen symbol.

Draw a word independently from $`(p+r)/2`$. At that word put $`z=(x,y)=(\sqrt p,\sqrt r)`$ and $`v=(a,b)=(\sqrt{\hat p},\sqrt{\hat r})`$, reusing $v$ locally. Define $`H(z)=2xy/\|z\|^2`$, zero at the origin. The exact statistic averages to affinity. For nonzero $v$,

```math
\frac{\|z\|^2}{2}|H(z)-H(v)|=\frac{|(xb-ya)(yb-xa)|}{\|v\|^2}\le \|z-v\|\|z\| .
```

Use $`\det(z,v)=\det(z-v,v)`$ and Cauchy–Schwarz. The inequality also holds when $`v=0`$. Summing over words and taking expectations bounds absolute bias by $`2\sqrt{N(q-1)/K}`$. This costs no reciprocal minimum mass. For bias at most $`\xi/4`$, it suffices to take

```math
K=\left\lceil 64N\max(1,q-1)/\xi^2\right\rceil .
```

The larger budget at the pin suffices too. Round the statistic down within $`\xi/4`$ by squared rational comparisons. Each trial needs at most $`1+2NK`$ suffix calls and products of bit length $`O(N\log(2K))`$. Conditional on all sampled prefix addresses, fresh trials still have this guarantee. At least $`2\xi^{-2}\ln(4B/\beta)`$ trials per entry suffice by Hoeffding at radius $`\xi/2`$ and a union bound over $`B=2N(q+1)m^2`$ entries. This spends failure probability $`\beta/2`$. Reusing random answers in those trials without a fresh independence proof would be unjustified.

## Ties, compilation and physical cost

Set $`e=\varepsilon^2/(36N)`$, $`\tau=e/(4D)`$, $`\zeta=e/(128q)`$, $`\eta=\tau\zeta`$, $`\xi=\eta/2`$. At each internal cut sample $m$ iid addresses from full words. Let $U$ have columns equal to their conditional root vectors and write $`X=U/\sqrt m`$. The population second moment is the right Gram of the full root cut. The Hilbert–Schmidt deviation of $`XX^\top`$ has mean square at most $`1/m`$ by independence and changes by at most $`2/m`$ per draw. Thus for $`m\ge16D(1+\sqrt{2\ln(2N/\beta)})^2/e^2`$ bounded differences and a union bound spend the other $`\beta/2`$. The deviation simultaneously controls capture for every rank at most $D$ projector within $`e/4`$ by Hilbert–Schmidt duality.

The within-cut symmetrized estimated Gram divided by $m$ differs from $`X^\top X`$ by at most $`\xi`$ in operator norm. The rational Jacobi step of SYNTH spends another $`\eta/2`$. Even on failed trials the estimated entries before division lie in $`[0,1]`$, hence the matrix norm is at most one. Until the off-diagonal Frobenius norm reaches $`\eta/2`$, some entry has magnitude at least $`\eta/(2m)`$. The rational parametrization on $`[0,1]`$ reverses its sign with bounded derivative, so bisection to halve its magnitude costs $`O(\log(2m/\eta))`$ bits. This drops squared off-diagonal mass by a fraction at least $`1/m^2`$. Common denominators grow by at most twice each rotation denominator's bit length for the conjugations. Discarding the remainder gives a nearby rational diagonalization in polynomial work.

Keep up to $D$ largest modes $`V,\Lambda`$ above or at $`\tau`$. Empirical capture of their span after applying $X$ is at least $`\mathrm{tr}\Lambda-D\eta`$ by testing $`XV`$. Optimal empirical capture is at most $`\mathrm{tr}\Lambda+D(\tau+\eta)`$ by eigenvalue perturbation. Thus population loss is at most $`L_t(D)+e`$ even at a tie. An empty selection makes the bound trivial since then $`L_t(D)\ge1-e`$.

The polar frame $`Q_t`$ of $`XV\Lambda^{-1/2}`$ is well defined by Gram error $`\eta/\tau\lt1`$. With $`A_t`$ equal to $V$ scaled by downward relative $`\zeta`$ approximations of $`1/\sqrt{m\Lambda_{jj}}`$, singular values and rounding give $`\|UA_t-Q_t\|\le\eta/\tau+2\zeta=\rho`$. Orthogonality gives $`\|A_t\|_{2\to1}\le\tau^{-1/2}`$. Only the rational coefficients are computed. Endpoint frames are $`Q_0=\sqrt P`$ and $`Q_N=1`$ with coefficient one. The compressed adjacent tables approximate the blocks of $`W_t=(I\otimes Q_t^\top)Q_{t-1}`$ within $`\xi/\tau+2\rho+\rho^2\le e/q`$. This uses the coefficient bound on both sides of the entry errors, then contractivity of letter slicing. Stacking and dividing by $`1+e`$ gives a contraction $`B_t`$ within $`2e`$ of $`W_t`$.

Always check $`I-B_t^\top B_t`$ by rational elimination. A negative pivot or nonzero row at a zero diagonal rejects. Output a deterministic generator on rejection or empty selection. Otherwise each positive pivot $`a/b`$ decomposes into rational squares by expanding $`ab`$ in binary, splitting each odd exponent into two equal squares and dividing the roots by $b$. Elimination entries are ratios of minors after clearing denominators, so this costs polynomial bits. Send each residual row into one fixed basis ket on a default symbol. Separately reset unused padded input coordinates. This covers all input states. Every running label fits in the $D$ dimensional memory. Training records, Kraus indices and past outputs are unnecessary at deployment. Time selects the prescribed site map. All work and output lengths are polynomial in $`N,q,D,1/\varepsilon,\log(1/\beta)`$ and input length.

## Full word law

The ideal composition gives $`\phi`$ by projecting $`\psi=\sqrt P`$ successively on the extended suffix spaces. Let $L$ sum the individual squared losses on $`\psi`$. Each increment removed is orthogonal to that step's range and the sum of squared increments is $`R=1-\|\phi\|^2`$. Hence telescoping and Cauchy–Schwarz give $`s=1-\langle\psi,\phi\rangle\le\sqrt{LR}`$. Since $`2s-R=\|\psi-\phi\|^2`$, we get $`s\le2L`$ without nested spans. Replacing the contractions one by one changes the vector by at most $`2Ne`$. The resulting vector contributes its pointwise square to the word law through a single Kraus history. Other histories add nonnegative mass. Thus affinity is at least $`1-2L-2Ne`$, including when entries have changed signs. Consequently

```math
\mathrm{TV}(P,Q)\le2\sqrt{L+Ne}\le 2\sqrt{\sum_t L_t(D)}+4\sqrt{Ne}.
```

The empty sum covers $`N=1`$. For independent nonnegative rank $r$ probability fits at TV $`\alpha_t`$, the checked tail estimate gives $`\sqrt{L_t(D)}\le\sqrt{2\alpha_t}+\sqrt e`$ with $`D=\lceil(4r2^r/e)^2\rceil`$. Taking Euclidean norms gives $`2\sqrt{2\sum_t\alpha_t}+\varepsilon`$ for word TV, with polynomial dimension for logarithmic $r$. The learner needs a dimension budget only.

## Replay

[Python](i20-check-learnquantum.py) enumerates empirical path distributions including mass $`2^{-50}`$ and an inaccessible first symbol. Path probabilities are rational and root diagnostics floating point. A second exact check rotates four tied modes independently across three cuts of the uniform law on four constant words. Scaling by $`399/401`$ and adding a fifth reset symbol with amplitudes $`40/401`$ gives exact completeness and TV $`1-(399/401)^8`$ on all 625 words. This isolates frame changes and completion. It does not simulate worst-case training. [Lean](i20-check-learnquantum.lean) checks the row inequality, one affinity recursion and the squared weighted ratio bound at positive denominator after clearing it. Only standard axioms occur. Concentration, matrix arguments and resources are hand proofs. Both parent Python and Lean diagnostics also replayed.

```sh
python3.13 -B metrics/information-dec20/i20-check-learnquantum.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-learnquantum.lean)
```
