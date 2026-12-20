# Learning a paid quantum generator with classical conditional samples

RANK · `i20-rank-learnquantum` · 20 December 2026 · start `0e68a4d27` · [logarithmic nonnegative cut bound](i20-rank-lifts-nonnegative.md) at `98af541fc`, [checked](i20-check-nonnegative.md) at `8ca1cfdc3` · [sampled suffix spaces](i20-synth-pca.md) at `d014c20d4`

## Guarantee and access

Let $P$ be an unknown law on $N$ ordered finite alphabets of sizes at most $q$. The learner can draw a fresh independent suffix from $P$ conditioned on any **positive** prefix, including the empty prefix. This is a classical sampling oracle. It gives no probabilities or quantum access. The learner will only query prefixes certified positive by observations. A next-letter oracle suffices at a factor $N$ in queries.

Let $`L_t(D)`$ be the sum of squares of singular values after the first $D$ in the full prefix flattening of the entrywise root $`\psi=\sqrt P`$ at cut $t$. For integer $`D\ge1`$ and rational $`0\lt\varepsilon,\beta\lt 1`$, a classical learner outputs **rational quantum instruments** on paid dimension at most $D$ whose observed law $Q$ satisfies, with probability at least $`1-\beta`$ over training,

```math
\mathrm{TV}(P,Q)\le 2\sqrt{\sum_{t=1}^{N-1}L_t(D)}+\frac{2\varepsilon}{3}.
\qquad (1)
```

The query count, bit work and output length are polynomial in $`N,q,D,1/\varepsilon,\log(1/\beta)`$ and the input bit length. This is a statement about the law of each successfully trained generator. Time and horizon may enter the instrument list. The deployed generator stores only a quantum state and uses its prescribed instrument at each site. There is no history register, shared seed, training data lookup, conditioning oracle or persistent success flag. The output includes Kraus matrices with rational entries. No claim about exact synthesis over a particular finite gate set is needed.

Suppose each full cut has an independently chosen probability fit of nonnegative rank at most $r$ and TV error $`\alpha_t`$. The fits and errors are unknown. Take

```math
e=\frac{\varepsilon^2}{36N},\qquad
D=\left\lceil\left(\frac{4r2^r}{e}\right)^2\right\rceil.
```

Then the same learner has

```math
\mathrm{TV}(P,Q)\le 2\sqrt{2\sum_t\alpha_t}+\varepsilon .
\qquad (2)
```

Indeed [the Schatten bound](i20-rank-lifts-nonnegative.md#a-probability-table) gives $`\sqrt{L_t(D)}\le\sqrt{2\alpha_t}+2\sqrt r\,2^{r/2}D^{-1/4}\le\sqrt{2\alpha_t}+\sqrt e`$ by projecting onto the leading right singular space of the fitted amplitude. Apply the Euclidean triangle inequality over the cuts in (1). Thus the entire training and the paid dimension are polynomial for $`r=O(\log N)`$. The general version (1) needs no nonnegative rank promise if a suitable $D$ is supplied.

[Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) give efficient conditional learning at exact ordinary rank. Their [Algorithm 6](https://arxiv.org/pdf/2411.07536v1#page=28) uses coefficients and optimization to sample. A polynomial time sampler need not have polynomially many possible persistent labels. In fact [the classical separation](i20-rank-classical.md) prevents that conclusion even at logarithmic nonnegative cut rank. Our output consists of paid quantum instruments. The [superlogarithmic lower bound](i20-rank-superlog.md) concerns arbitrary quantum instruments, independently of training. The theorem here does not assume that every small quantum generator has small canonical tails, which fails [even under a small classical realization](i20-rank-superlog-root.md).

## From suffix spaces to contractions

Work first in real vector spaces. The site of letter $t$ has the standard orthonormal basis of its alphabet. For a positive prefix $u$ of length $t$ write $`p_u(w)=P(w\mid u)`$ and $`v_u=\sqrt{p_u}`$ on the remaining sites. With a prefix drawn from $P$, this is a unit vector whose second moment is exactly the right Gram matrix of the amplitude at that cut. In particular the best projection of rank at most $D$ has mean squared residual $`L_t(D)`$.

Suppose for each internal cut we have a matrix $Q_t$ whose orthonormal columns span a suffix space of dimension $`k_t\le D`$. For now assume the spaces are nonempty. Put $`Q_0=\psi`$ as a single column and $`Q_N=1`$. Let $I_t$ act on site $t$ alone. The local maps

```math
W_t=(I_t\otimes Q_t^\top)Q_{t-1}
\qquad (3)
```

are contractions from dimension $`k_{t-1}`$ to the output site times dimension $k_t$. They require only adjacent overlaps, including the ones with the initial column. For extended orthogonal projectors $`P_t=I_{\le t}\otimes Q_t Q_t^\top`$, the vector produced by composing (3) in order on the current memory, leaving emitted sites untouched, is

```math
\phi=P_{N-1}\cdots P_1\psi .
```

This follows by inserting each adjacent pair of frames. We analyze the unnormalized vector since the maps are contractions.

Write $`L=\sum_t\|(I-P_t)\psi\|^2`$. We need only the overlap bound

```math
1-\langle\psi,\phi\rangle\le 2L .
\qquad (4)
```

Here is a short sequential projection proof, related to [O'Donnell and Venkateswaran, Theorem 1.3](https://arxiv.org/pdf/2103.07827v2#page=1). Starting at $`\psi_0=\psi`$, define $`\psi_t=P_t\psi_{t-1}`$ and $`b_t=\psi_{t-1}-\psi_t`$. Then $`R=\sum_t\|b_t\|^2=1-\|\phi\|^2`$. Put $`s=1-\langle\psi,\phi\rangle`$. Because $b_t$ is perpendicular to the range of $P_t$,

```math
s=\sum_t\langle(I-P_t)\psi,b_t\rangle\le\sqrt{LR},
\qquad 2s-R=\|\psi-\phi\|^2\ge0 .
```

Thus $`s^2\le 2Ls`$ and (4) follows without assuming commutation. Also the loss for a given suffix space is exactly $`\mathbb E_u\|(I-Q_t Q_t^\top)v_u\|^2`$ under the true prefix marginal. Individual rare histories need no uniform guarantee.

## Overlap estimation without null queries

We need two kinds of raw overlaps.

1. On one cut use $`\langle v_u,v_v\rangle`$ for two sampled prefixes of that length.
2. Across adjacent cuts use $`\langle v_u,|a\rangle\otimes v_v\rangle`$ where $u$ has length $t-1$, $v$ length $t$ and $a$ is any symbol at site $t$. At length zero use the empty prefix and at length $N$ the scalar empty suffix law.

Each is the affinity $`\sum_w\sqrt{p(w)q'(w)}`$ of two sampleable laws on the same string space. For the second kind the second law has a deterministic first symbol $a$ and then the law at $v$. In particular the learner **never** needs to query the prefix $ua$ just because a symbol $a$ was listed.

For any requested word $w$, estimate its probability under one such law by multiplying empirical next-letter probabilities with $K$ fresh samples at each traversed node. Stop and report zero if the next symbol is unseen. A deterministic first symbol can be handled exactly. Every new conditional query is on a positive prefix because the extension has been observed in an actual sample. The estimates along this one path have the same distribution as the corresponding entry of a conceptual random law $`\widehat p`$ that uses empirical rows at every positive node. It has total mass one and assigns zero mass to null paths almost surely. No full tree is constructed.

For one multinomial row with probabilities $s_i$, the expected absolute sum discrepancy is at most $`\sum_i\sqrt{s_i(1-s_i)/K}\le\sqrt{q/K}`$. Replacing the rows one depth at a time, retaining true earlier rows and empirical later rows, gives

```math
\mathbb E\|\widehat p-p\|_1\le N\sqrt{q/K}=:\delta.
```

The depth contribution is the true prefix weighted row discrepancy since each subsequent law has mass one. This is the same path principle as in [the earlier conditional learner](i20-rank-robust.md). It does not require a lower bound on the probability of the path.

Draw $w$ from the equal mixture of the two true laws, independently of its two empirical estimates. Use the bounded statistic

```math
h(a,b)=\frac{2\sqrt{ab}}{a+b}
\quad(a+b\gt0),\qquad h(0,0)=0 .
```

The ideal statistic at the true word probabilities has expectation equal to the desired affinity. For nonnegative estimates $`\widehat a,\widehat b`$,

```math
(a+b)|h(a,b)-h(\widehat a,\widehat b)|
\le 2|\sqrt{ab}-\sqrt{\widehat a\widehat b}|
+|a-\widehat a|+|b-\widehat b|.
```

Indeed multiply out the two normalizers and use $`0\le h\le1`$, including at zero. Summing over words with the factor one half from the mixture, the first contribution is at most $`\|\sqrt p-\sqrt{\widehat p}\|_2+\|\sqrt{q'}-\sqrt{\widehat{q'}}\|_2`$ by Cauchy–Schwarz on the two product differences. Taking expectations gives total bias at most $`2\sqrt\delta+\delta`$. The conceptual trees justify the sum, while only the sampled path is visited.

For accuracy $`0\lt\xi\le1`$ take

```math
K=\left\lceil N^2 q (16/\xi)^4\right\rceil .
```

The bias is less than $`\xi/4`$. Round each observed statistic down to a dyadic number within $`\xi/4`$ by squared rational comparisons. For $B$ raw overlaps in total take at least $`2\xi^{-2}\log(4B/\beta)`$ fresh independent trials per entry and average. Hoeffding at deviation $`\xi/2`$ and a union bound give simultaneous absolute errors at most $\xi$ except with probability at most $`\beta/2`$. All addresses can be drawn in advance. The bound is conditional on these addresses and needs no independence among addresses on different cuts. A trial uses at most $`1+2NK`$ suffix calls, with products having $`O(N\log(2K))`$ bits per numerator and denominator. Small denominators in $h$ cause no arithmetic difficulty with exact rationals.

## Selecting the implicit frames

Use $e$ as in (2) even for the general version (1). Choose

```math
\tau=\frac{e}{4D},\qquad
\eta=\frac{\tau e}{128q},\qquad
\zeta=\frac{e}{128q},\qquad
\xi=\eta/2 .
```

At every internal cut draw $m$ independent prefixes by taking initial sites of fresh full samples. Use

```math
m\ge 16D(1+\sqrt{2\ln(2N/\beta)})^2/e^2
```

rounded up. At endpoints there is just one implicit column. Thus $`B=2N(q+1)m^2`$ suffices for the overlap count. In all sample bounds a ceiling of a base-two log may replace a natural log, using bit lengths, and square roots can be rounded up to integers. These choices need only polynomial work.

Apply [the sample suffix-space calculation, equations (1)–(2)](i20-synth-pca.md#population-guarantee-and-a-data-dependent-bound) to the raw within-cut overlap estimates. Here are the algorithm and needed consequences. Let $X$ have implicit columns $`v_{u_j}/\sqrt m`$. The raw overlap matrix divided by $m$ and symmetrized approximates $`G=X^\top X`$ in operator norm within $`\eta/2`$, using the Frobenius bound. Obtain a rational orthogonal diagonalization of a matrix $H$ with a further backward error at most $`\eta/2`$. Keep up to $D$ largest diagonal eigenvalues at least $`\tau`$, with orthonormal columns $V$ of diagonalizing vectors and eigenvalue matrix $`\Lambda`$. Break ties by index. This is an eigenvalue cutoff for the nearby matrix, with no gap required for $G$.

For clarity, the [rational Jacobi construction](i20-synth-pca.md#rational-arithmetic-without-separating-ties) starts at the symmetrized input and uses plane rotations with rational cosine and sine $`(1-t^2)/(1+t^2),2t/(1+t^2)`$. A largest off-diagonal element changes sign between parameters zero and one. Bisection reduces its magnitude at least by half using $`O(\log(2m/\eta))`$ bits while off-diagonal Frobenius norm exceeds $`\eta/2`$. This follows from a bounded derivative and initial size at least $`\eta/(2m)`$ per selected entry. The squared off-diagonal norm decreases by a fraction at least $`1/m^2`$ per step. Discard the residual and conjugate the diagonal back conceptually. Products of the rotation denominators suffice to represent the orthogonal basis, with the squared product times the initial denominator sufficient for the conjugated input. Hence no exact algebraic spectral oracle or precision promise is used.

The analysis frame $Q_t$ is the polar orthonormalization of $`XV\Lambda^{-1/2}`$. It spans $`XV`$ because $`V^\top G V\succeq(\tau-\eta)I`$. The learner only constructs the rational coefficient matrix $A_t$ with columns the corresponding columns of $V$ times downward rational approximations of $`1/\sqrt{m\Lambda_{jj}}`$ within relative error $`\zeta`$. Write $U_t$ for the implicit matrix of **unscaled** sampled vectors. Then

```math
\|U_t A_t-Q_t\|_{\rm op}\le\eta/\tau+2\zeta=3e/(128q)=:\rho,\qquad
\sup_{\|w\|_2=1}\|A_tw\|_1\le\tau^{-1/2}.
\qquad (5)
```

Indeed the unrounded frame has Gram error at most $`\eta/\tau`$, so polar correction costs at most this much by singular values. Rounding contributes at most $`2\zeta`$, and the coefficient estimate follows by orthogonality and $`\|z\|_1\le\sqrt m\|z\|_2`$. For endpoints the coefficient is one with zero frame error.

The population residual for each selected space is at most $`L_t(D)+e`$ simultaneously with the overlap guarantees, with total probability at least $`1-\beta`$. To recall why, the empirical second moment differs from the population second moment in Hilbert–Schmidt norm by at most $`(1+\sqrt{2\ln(2N/\beta)})/\sqrt m`$ with probability at least $`1-\beta/(2N)`$ by bounded differences and the second moment bound $`1/m`$ on the squared deviation. This controls the capture of **all** rank at most $D$ projections by multiplying by $`\sqrt D`$. The empirical capture by the selected space is at least $`\mathrm{Tr}\,\Lambda-D\eta`$ since it contains $XV$. Optimal empirical capture is at most $`\mathrm{Tr}\,\Lambda+D(\tau+\eta)`$ by eigenvalue perturbation, including omitted directions. Applying the uniform bound twice and a union bound proves the claim with our $m$. In particular

```math
\sqrt L\le\sqrt{\sum_t L_t(D)}+\sqrt{Ne}.
\qquad (6)
```

If some selected space is empty output a fixed deterministic generator. On the good event its cut then has $`L_t(D)\ge1-e`$, making (1) trivial.

## Building genuine rational instruments

For site $t$ and output $a$ let $`\widehat G_{t,a}`$ be the raw rectangular table of estimated overlaps of the second kind above, rows indexed by the samples at depth $t$ and columns by samples at depth $(t-1)$. Form the rational blocks

```math
\widehat W_{t,a}=A_t^\top\widehat G_{t,a} A_{t-1}
```

and stack them vertically by output. By (5) and the bilinear error estimate, each block differs from its counterpart in (3) by at most

```math
\xi/\tau+2\rho+\rho^2\le e/q
```

in operator norm. Indeed the two coefficient one-norms cost at most $`1/\tau`$ in product on unit inputs. For the true overlaps, replacing the two approximate frames by orthonormal ones costs at most $`\rho(1+\rho)+\rho`$ since slicing on letter $a$ is a contraction. Stacking costs at most $`\sqrt q`$, so $`\|\widehat W_t-W_t\|_{\rm op}\le e`$.

Use the scaled rational matrix $`B_t=\widehat W_t/(1+e)`$. This is a contraction on the good event and has $`\|B_t-W_t\|_{\rm op}\le2e`$. Always test the rational matrix $`R_t=I-B_t^\top B_t`$ for positive semidefiniteness, returning a fixed deterministic generator if any test fails. This ensures a legitimate output on every training run, including when the estimates fail.

For each output use the block $`B_{t,a}`$ as a Kraus matrix. Add one completely positive map at a fixed default symbol,

```math
\omega\longmapsto\mathrm{Tr}(R_t\omega)\,|1\rangle\langle 1|,
```

where the ket denotes the first basis vector of the next memory space. This completes the sum to a trace-preserving map. No branch label need be retained. If a common memory space of dimension $D$ is preferred, project off the unused input coordinates and reset those separately on the default symbol. The two endpoint spaces are scalar and there is a fixed initial pure state.

All completions can be supplied as lists of rational Kraus matrices. For a rational PSD residual, symmetric elimination gives a sum of outer products of rational columns with nonnegative rational weights. At a zero diagonal require the whole corresponding row to vanish, or reject. At a positive pivot subtract its rank-one contribution and continue on the Schur complement. A negative diagonal also rejects. Clearing denominators first shows that all reduced entries are ratios of minors of an integer matrix with polynomial bit length, including after permutations and removal of zero rows. The usual determinant bound therefore gives polynomial intermediate lengths with reduced fractions. Each positive rational weight $`a/b`$ is a sum of polynomially many rational squares. Expand the integer $ab$ in binary, write each even power of two as a square and each odd power as two equal squares, then divide the square roots by $b$. A row from this decomposition mapped into the fixed reset vector gives one Kraus matrix. The number of rows, their lengths and all bit costs are polynomial in the preceding budgets. The algorithm does not materialize any exponentially wide suffix vector.

## Whole-word accuracy

Consider just the contribution from using the scaled blocks at every step, without the added reset terms. Composing the $B_t$ gives a subnormalized real amplitude $\chi$ on full words. Replacing one contraction at a time in the product of (3), tensored with identities on earlier outputs, gives

```math
\|\chi-\phi\|_2\le 2Ne .
```

Each observed word has probability at least $`\chi_w^2`$ in the completed process. This follows by expanding the instrument compositions as sums over Kraus histories, each contributing a nonnegative probability. No conditioning on that history occurs at deployment. Consequently the classical affinity obeys

```math
\sum_w\sqrt{P(w)Q(w)}
\ge\sum_w\psi_w|\chi_w|
\ge\langle\psi,\chi\rangle
\ge 1-2L-2Ne .
```

TV is at most the square root of twice the affinity deficit, by Cauchy–Schwarz. Together with (6),

```math
\mathrm{TV}(P,Q)
\le 2\sqrt{L+Ne}
\le 2\sqrt{\sum_t L_t(D)}+4\sqrt{Ne}.
```

This proves (1), hence (2). The special case $N=1$ uses only the two endpoint columns and the overlap estimates for single symbols. Neither the construction nor the error analysis requires a positive spectral gap, a probability floor or supplied compatible factors.

## Verification

The proof is by hand, using [the sampled space estimates](i20-synth-pca.md) at `d014c20d4`. [Lean](i20-rank-learnquantum.lean) checks `LearnQuantum.normalizers` for the scalar affinity estimate, `sequential` for the overlap loss implication, `block` for the error constants and `oddDigit` for the odd binary exponent case. Each reports `propext`, `Classical.choice` and `Quot.sound`. The oracle concentration, projection argument and polynomial bit bounds have not been fully formalized.

[Python](i20-rank-learnquantum.py) tests two adjacent affinity estimates on laws with zeros. It makes 2,048,000 simulated next-letter draws including 2,275 unseen-path stops. The disjoint control gives zero. With common support the sampled affinity was 0.81224 versus 0.82206. Separate synthesis tests use small explicit tables with controlled dyadic Gram errors, [the rational Jacobi routines](i20-synth-pca.py), a zero pivot, two rejected indefinite residuals and full rational word probabilities. Both trained instruments normalize exactly. With two distinct suffix directions the observed TV was 0.00537 or less. A duplicate pair lost a direction, giving squared projection loss 0.375 and TV about 0.376. These are diagnostics of the separate steps, with small budgets and chosen addresses. They do not instantiate the full worst-case training budget.

```sh
python3.13 -B metrics/information-dec20/i20-rank-learnquantum.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-learnquantum.lean)
```
