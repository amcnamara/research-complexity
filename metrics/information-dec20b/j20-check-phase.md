# Checking the positive sign law at one common tolerance

CHECK · `j20-check-phase` · 20 December 2026. **Confirmed** [the phase generator](j20-mix-phase.md) at `32fcf4094` with [the exact cuts](j20-mix-exact-cuts.md) at `a3b5a518d`. Exposure before opening comprised the titles, ticket, [classical sign lower bound](j20-check-stream.md) `e457f65db` and earlier band and decoder reviews. The theorem comparison is retrospective. I registered the circular first moment, suffix cosine formula and signed reset tests before trying them.

Fix desired TV $`0\lt\epsilon\lt1`$, then choose any sufficiently large fixed $m$. For $`r\ge m^2`$ the specified family on $`N=2mr`$ signs has the following properties with $`n=m^{16}`$, $`q=4n`$ and $`D=n^{2m}`$.

* Every bipartition of every word law has exact nonnegative rank at most $`q^{2m}`$.
* A paid quantum memory of complex dimension $D$ suffices exactly with algebraic parameters. Real rational instruments of dimension $`2D`$ suffice at the fixed error.
* In the prescribed order of contiguous groups with all first mates before all second mates, the classical width at the same error diverges as $`r\to\infty`$.

One sign is generated per tick. Time and the horizon-dependent tables are available to both models. No other persistent control or reread of earlier outputs is allowed. There is one target per horizon. No consistency across horizons is required.

## Exact factorization and approximation to the classical obstruction

Use $`L=8m\lceil\sqrt r\rceil`$ and $`\lambda=m^{-3}`$. A group sum $x$ gives phase $`t=x/L`$. On labels modulo $q$ use

```math
p_t(j)=\frac1{nq}\left|\sum_{k=0}^{n-1}e^{2\pi i k(t-j/q)}\right|^2,\qquad H_t=p_t*p_0 .
```

The squared sum counts $`n-|k|`$ occurrences of each frequency $`|k|\lt n`$. Summing over the grid kills all nonzero frequencies and proves normalization. The discrete transform at frequency $k$ with positive exponent is $`(1-|k|/n)e^{2\pi i kt}`$ on those residues and zero elsewhere. There is at most one such representative since $`q\gt2(n-1)`$. This is the exact grid identity of [Trefethen and Weideman, (2.7)](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf#page=6). Multiplication gives $`p_a*p_b=H_{a+b}`$ including wraparound. An undersampled grid can identify different Fourier modes and invalidate this step.

Independently draw a label per group using $H$. Decode $`z(j)=(L/\sqrt r)\langle j/q\rangle`$ with representative in $`[-1/2,1/2)`$. The weight $f$ of the label tuple is $`\lambda`$ plus the indicator that the paired product sum of decoded values has absolute value at most $`m^{-1/2}`$. Reweight the uniform sign law $U$ by the expected weight $g$ given the word and normalize once to get $`P^*`$. The positive floor applies on every word.

Split every group's sum according to any sign partition and use its two phases $`a,b`$ on the two sides. Draw two independent label tuples from the respective $p$ laws. The expected weight of their coordinatewise sum equals $g$ exactly. For each left tuple, multiply its left-side probability by the right-side expectation of the weight at that shift. This yields the rank bound after multiplying by the two fair word masses and dividing by the normalizer. It works even on extreme sums where decoding is inaccurate.

The first transform coefficient gives a short accuracy test for $`J\sim H_t`$,

```math
\mathbb E[1-\cos(2\pi(J/q-t))]=1-(1-1/n)^2\le2/n.
```

Since the integrand dominates eight times squared circular distance, the probability of a phase error above $`m^{-5}`$ is $`O(m^{-6})`$ per group. Fair group sums all have magnitude at most $`m\sqrt r`$ except on probability $`4m e^{-m^2/2}`$. On these joint good events there is no wrap and decoded errors are $`O(m^{-4})`$. The product sum differs from $`T/r`$, for true paired sum $T$, by $`O(m^{-2})`$. Thus membership in $`|T|\le r/\sqrt m`$ can differ only in two strips of width $`O(r/m^2)`$. The [checked atom and central estimates](j20-check-physical.md) bound their mass by $`O((1+r/m^2)/(r\sqrt m))=O(m^{-5/2})`$ and give band probability comparable to $`1/m`$. Adding the floor and both failure probabilities still gives expected absolute weight error $`o(1/m)`$. Normalizing therefore costs vanishing TV uniformly over $`r\ge m^2`$ as $m$ grows.

By `e457f65db` any $W$-state classical generator with $`r\ge\exp(\exp(CW^2))`$ has TV tending to one from the band, hence also from $`P^*`$, along every sequence with $`m\to\infty`$ in this range. If infinitely many $m$ admitted even one violating $`r,W`$ at the fixed tolerance, those choices would contradict this limit. Thus all sufficiently large fixed $m$ work uniformly, and each fixed classical width eventually fails as $r$ increases. This argument does not take the band approximation error to zero at fixed $m$.

## Absorbing the terminal weight

Use the uniform tensor unit vector $`\psi`$ in $`2m`$ registers of size $n$. The trial sign matrix multiplies a coordinate with register index $k$ in its current group by $`e^{2\pi i k x/L}/\sqrt2`$ for emitted sign $x$. Let $`v_j`$ have entries $`e^{2\pi i k j/q}/\sqrt q`$. Form local positive operators

```math
C_l=\sum_j p_0(l-j)v_jv_j^*,\qquad E_N=\sum_{\mathbf l} f(\mathbf l)\bigotimes_g C_{l_g}.
```

Grid orthogonality gives $`\sum_l C_l=I`$. Their expectation on each normalized register after a trial path is exactly $H$ at the accumulated phase. Thus $`\lambda I\preceq E_N\preceq(1+\lambda)I`$ and the normalized path expectation is $g$. There are no sampled persistent labels.

At time $t$, let $`u_g(t)`$ count remaining ticks in group $g$. The suffix Gram matrix on register indices $`i,j`$ is

```math
E_t(i,j)=E_N(i,j)\prod_g\cos(2\pi(i_g-j_g)/L)^{u_g(t)} .
```

Indeed each future tick averages two unitary conjugations, so spectral bounds persist. Pick any invertible factors $`F_t^*F_t=E_t`$, for example upper triangular Cholesky factors. For trial matrices $`A_{t,x}`$ set $`B_{t,x}=F_t A_{t,x}F_{t-1}^{-1}`$. Their Gram sum is the identity by the suffix recursion. Starting from normalized $`F_0\psi`$ yields word probability $`2^{-N}g/\|F_0\psi\|^2`$ by cancellation. Completeness fixes the normalizer. This is a finite terminal rule, distinct in assumptions from the asymptotic tilted dynamics in [Cilluffo et al., v2 (11)](https://arxiv.org/pdf/2007.15659v2#page=4). No postselection occurs. Roots of unity and positive pivots give algebraic factors. Realifying vectors and operators doubles dimension and preserves multiplication, adjoints and norms.

## Rational tables and total error

At real dimension $`d=2D`$ include the initial preparation from a scalar as a separate column isometry. For each isometry $V$ including the stacked two letter blocks, take $`\gamma=\epsilon/(8(N+1))`$ or a dyadic value within a factor two below it. Round $`(1-\gamma)V`$ to dyadic $Y$ with entry errors at most $`\gamma/(100d^2)`$. This uses $`p=O(\log(d/\gamma))`$ bits. The Frobenius error is at most $`\gamma/(50d)`$. Consequently $`R=I-Y^\top Y`$ differs from $`(2\gamma-\gamma^2)I`$ in each absolute row sum by at most $`3\gamma/50`$ using the operator error times $d$. It is strictly diagonally dominant with positive diagonal and $`R\preceq4\gamma I`$.

Each off-diagonal entry $a$ supplies the dyad on $`e_i+\mathrm{sign}(a)e_j`$ with weight $`|a|`$, leaving nonnegative diagonal remainders. The weights have denominator dividing $`2^{2p}`$. Each binary digit in the numerator uses at most two integer squares. Thus $`R=\sum u u^\top`$ with $`O(d^2p)`$ rational vectors of support at most two. Add Kraus operators $`e_1u^\top`$ to one outcome, discarding the reset index. This is exactly trace preserving, including initialization where the resulting state can be mixed.

For any unit trace positive input the difference in the unmeasured main outputs has trace norm at most $`2\|Y-V\|_{\rm op}\le4\gamma`$ by the two-term expansion and contractivity of both matrices. Measuring the output blocks is contractive and the added resets cost at most $`4\gamma`$ in trace. Apply this at each step to the direct sum over classical output prefixes with their probability weights. Including preparation gives trace error at most $`8(N+1)\gamma`$, sufficient for the TV budget. That direct sum is analytical bookkeeping only.

The displayed sparse representation uses $`O((N+1)d^2p^2)`$ bits including reset indices. For computing approximants one may use the parent's positive square roots instead of triangular factors. The terminal sum has $`q^{2m}\le D^2`$ tuples, and testing the grid score uses rational comparisons after squaring. The explicit cosine products need only additive precision polynomially smaller than the requested entry tolerance since exact factors have modulus at most one. For normalized effects $`E_t/2`$ within operator error $`\lambda/4`$, the inverse square root series in the complement contracts with ratio at most $`1-\lambda/4`$. Coefficients are bounded by one. Tail after degree $k$ is at most $`4(1-\lambda/4)^{k+1}/\lambda`$ and perturbations cost at most $`16/\lambda^2`$ times operator error by telescoping powers. Since $`1/\lambda=m^3`$, polynomial precision and polynomially many arithmetic steps in $`N,D,\log(1/\epsilon)`$ suffice with dyadic inputs, using bounded-argument trigonometric series. Exact dyadic products grow linearly in total degree in bit length, allowing final rounding with guard digits. No eigenvalue separation is assumed.

[The general rational filter](j20-synth-condition.md) `a848740f3` permits singular effects with a dimension bound depending on description size. Here the positive floor permits rounding the compiled instrument at unchanged real dimension. [The learner](j20-rank-decoder.md) `17a669243` uses conditional examples and horizon-dependent resources. Here the law is known. Independent parallel tasks tensor their registers with additive TV allowances and serial tasks can reset them at externally supplied boundaries. This proves neither optimal quantum dimension nor a fixed operation set.

## Checks

[Python](j20-check-phase.py) exercises two reduced grids with wraparound, interleaved ticks and a floor as small as $`2^{-32}`$. Direct label averaging and the cosine and Cholesky generator agree over 1,280 words to numerical TV below $`2\cdot10^{-15}`$. Separate integer stress cases verify signed defect identities through dimension 256. [Lean](j20-check-phase.lean) checks the circular tail implication, row residual and signed dyad identity at trust zero with standard axioms. Both parent scripts and five Lean lemmas replayed, including the undersampling failure. Archive comparison covered terminal weights, phase registers and the Doob transform. The matrix, bit cost and asymptotic arguments are handwritten. Priority unassessed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-phase.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-phase.lean)
```
