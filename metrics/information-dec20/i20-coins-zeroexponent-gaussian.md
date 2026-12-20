# A Gaussian obstruction stable under changes of the paired protocol

**COINS · i20-coins-zeroexponent · 20 December 2026.** In a class with parity constraints we can optimize over **all** one-message encoders, seeds, pairings and decoders. Fixed positive overlap is possible, but vanishing report TV is impossible. The optimal limiting TV is exactly the distance between centered normals of variances one and two. This holds even if a vanishing fraction of the pairs may fail. The extra constraints matter. Dropping them allows perfect simulation with no communication in this example. This is an obstruction to a general repair method, **not an unrestricted rate separation**.

The underlying necessary condition for unrestricted legal protocols concerns the variation of input-report counts given the decoder data. It applies when the input and report each have sublinear conditional total correlation across bounded blocks. It is different from [the sufficient covariance test](i20-coins-regular-covariance.md) at `ccec3283e`, which conditions on the actual input and auxiliary. Here we control variation remaining hidden even after the decoder knows its observation and transcript.

## Fluctuations from the hidden inputs and the private output

Let $C$ be a common conditioning variable. Conditional on it, let $`X^m,Z^m`$ be independent **vectors** over fixed finite alphabets. For a legal protocol we can use $`C=(K,M,Y)`$ with seed, message and decoder observations. A bounded block of letters can be one coordinate here, with the arrangement itself determined by $C$. Let $`\mu_i,\nu_i`$ be the two conditional marginal laws at site $i$, depending on $C$. Require

```math
\mathbb E\left[D(P_{X^m\mid C}\Vert\textstyle\bigotimes_i\mu_i)+ D(P_{Z^m\mid C}\Vert\textstyle\bigotimes_i\nu_i)\right]=o(m). \qquad (1)
```

For uniformly bounded cell scores $`f_i(x,z)`$, possibly depending on $C$, define their interactions

```math
h_i(x,z)=f_i(x,z)-\mathbb E_{\nu_i} f_i(x,Z_i)-\mathbb E_{\mu_i} f_i(X_i,z)+\mathbb E_{\mu_i\nu_i} f_i,\qquad V_m=\frac1m\sum_i\mathbb E_{\mu_i\nu_i} h_i^2 .
```

Each interaction is centered in each argument separately. Let $`T_m=m^{-1/2}\sum_i f_i(X_i,Z_i)`$.

**Claim.** There are random shifts $`B_m`$ such that for each fixed real $t$,

```math
\mathbb E e^{itT_m}=\mathbb E\left[e^{it B_m-t^2 V_m/2}\right]+o(1). \qquad (2)
```

Here $i$ in an imaginary exponential denotes the imaginary unit. One may add arbitrary finite real terms separately depending on $`C,X^m`$ and on $`C,Z^m`$ to the statistic.

**Consequences.** If $`T_m`$ converges to a centered normal of variance $`\sigma^2`$, then for every $`\epsilon\gt0`$,

```math
\Pr(V_m\gt\sigma^2+\epsilon)\longrightarrow0. \qquad (3)
```

Indeed the centered Gaussian mixture with shifts $`B_m`$ and variances $`V_m`$ has the same limit by the characteristic function continuity theorem. Since variances are bounded, the shifts are tight. Any subsequential limit $`(B,V)`$ gives an exact representation of the limiting normal. Taking the expected hyperbolic cosine at any real $s$,

```math
e^{s^2\sigma^2/2}=\mathbb E\left[\cosh(sB)e^{s^2 V/2}\right].
```

Let $s$ grow to see $`V\le\sigma^2`$ almost surely, proving (3). For an additive score of input-report pairs at a fixed iid prior, vanishing joint input-report TV enforces its ordinary target central limit after centering. All linear tests of the count covariance therefore obey (3), using the variance per block. A finite net also gives the matrix version in fixed dimension for bounded scores.

If $`V_m\to v\gt0`$ in probability, even without tightness of $`T_m`$ we have for any $`a\gt0`$,

```math
\limsup_m\Pr(|T_m|\le a)\le 2\Phi(a/\sqrt v)-1, \qquad (4)
```

where $`\Phi`$ is the standard normal distribution function. For smooth compactly supported test functions the difference of expectations between the two laws in (2) tends to zero by Fourier inversion and dominated convergence. Majorize the interval indicator by such a function between zero and one supported in a slightly larger interval. Among translates of a Gaussian the centered one maximizes its mass there by symmetry and monotonicity of the density. Shrink the interval enlargement to zero.

## Proof of (2)

Use the sequential maximal coupling separately in each vector as in [the exact-margin reduction](i20-coins-zeroexponent-defect.md#exactification-at-zero-exponent). Given $C$ the two couplings are independent. They give product copies $`\widehat X,\widehat Z`$ differing in $`o(m)`$ expected letters by (1). For each side record the changed positions and old and new letters. Both descriptions have conditional entropy $`o(m)`$ by the binary entropy bound on the mask plus the replacement values.

In the interaction sum replace both vectors by the product copies and expand the difference into two single changes and one mixed change. For example the first single change is

```math
m^{-1/2}\sum_i [h_i(X_i,\widehat Z_i)-h_i(\widehat X_i,\widehat Z_i)] .
```

Given the input coupling and $C$, its terms are independent and centered, and the conditional variance is bounded by a constant times the fraction of edits. This term and its counterpart vanish in mean square. The mixed change is supported where both sides changed and is determined by the two descriptions and $C$. Thus up to a negligible error $`T_m`$ equals

```math
m^{-1/2}\sum_i h_i(\widehat X_i,\widehat Z_i)+ B_m,
```

where $`B_m`$ includes the mixed change and all separate terms from the original scores.

To see why shifts cannot cancel the Gaussian part, fix $t$ and append to the input description the phase of the input-only term at $t$ rounded on the circle to mesh at most $`1/m`$. Call this augmented description $D$. It has $`H(D\mid C)=o(m)`$. Thus $`e^{itB_m}`$ is known up to $`o(1)`$ given $`C,D`$ and the full report coupling. Conditional on these variables the characteristic function of the interaction sum is

```math
\psi=\mathbb E\left[\exp\left(\frac{it}{\sqrt m}\sum_i h_i(\widehat X_i,\widehat Z_i)\right)\ \middle|\ C,D,\widehat Z\right].
```

We show $`\psi-e^{-t^2 V_m/2}\to0`$ in mean square. Its first moment given $C$ is $`e^{-t^2 V_m/2}+O_t(m^{-1/2})`$ by the product expansion of centered uniformly bounded summands. For the second absolute moment take two conditionally independent copies $`A,A'`$ of $`\widehat X`$ given $`C,D`$. After integrating the product vector $`\widehat Z`$, the result is the expectation of

```math
e^{-t^2 W_m/2}+O_t(m^{-1/2}),\qquad W_m=\frac1m\sum_i\mathbb E_{\nu_i} [h_i(A_i,Z_i)-h_i(A'_i,Z_i)]^2 .
```

The expectation in this definition is of the squared difference. Both product expansions follow by Taylor expansion of each factor to second order with uniform remainder $`O_t(m^{-3/2})`$, then multiplication.

The expected divergence of the conditional joint law of $`A,A'`$ given $C$ from two independent product draws is $`I(A;A'\mid C)\le H(D\mid C)=o(m)`$. Under the two product draws $`W_m`$ has mean $`2 V_m`$ by separate centering, and deviations of any fixed positive size are exponentially unlikely uniformly in $C$ by Hoeffding. The same deviations have probability tending to zero under the copies sharing $D$, by binary data processing of divergence on the deviation event. Indeed $`Q(E)\log_2(1/P(E))\le D(Q\Vert P)+1`$. Therefore $`W_m-2V_m\to0`$ in probability under this coupling. The second moment calculation now gives $`\mathbb E|\psi|^2=\mathbb E e^{-t^2V_m}+o(1)`$, proving the mean square assertion. Multiplication by the known phase proves (2). The shifts themselves did not depend on $t$.

## Sharp fixed-error cost of maintaining parity on pairs

Take iid fair signs $`X_1,\ldots,X_n`$, constant observation and independent fair target signs $Z$. Alice sends one fixed-length message $M$ using an independent uniform seed $K$ and possibly private coins. Bob produces the report using $`C=(K,M)`$ and his private coins. Require both the message and the seed to have at most $`n/2+o(n)`$ bits. Any pairing of $`m=\lfloor(n-1)/2\rfloor`$ disjoint pairs may be chosen from $C$, leaving one or two singletons. The only extra requirement is

```math
\mathbb E\#\{(i,j)\text{ paired}:X_i X_j\ne Z_i Z_j\}=o(n). \qquad (5)
```

No particular parity vector is prescribed. Score TV on the input and report, leaving the transcript hidden. Then the **least limiting TV** under (5) is

```math
\boxed{\mathrm{TV}(N(0,1),N(0,2)) =2\left[\Phi(\sqrt{2\ln 2})-\Phi(\sqrt{\ln 2})\right].} \qquad (6)
```

All protocols obey the lower bound in liminf. There is an attaining sequence even for maximum row TV. In contrast, without (5) Bob can sample fair signs locally.

### Why the input and the useful part of the report both have high entropy

Given $C$, input and report are independent. At each pair use as a parity predictor the more likely input parity given $C$. Its input error is no larger than the parity disagreement probability because the report parity acts as a randomized guess. Its report error is at most twice that probability by the union bound. Thus each parity vector has conditional entropy $`o(n)`$ by describing the mistakes. A vector of first signs from the pairs and the leftover signs then specifies the word given its parity vector. Hence $`H(X\mid C)\le m+o(n)`$. The wire constraint gives

```math
n-H(X\mid C)=I(X;M\mid K)\le n/2+o(n).
```

Consequently $`H(X\mid C)=m+o(n)`$ and $`H(M\mid K,X)=o(n)`$.

The full report need not have high entropy at fixed error. Trim it without discarding appreciable **overlap**. Let $s$ be the seed length. Take $`b_n=o(n)`$ positive and tending to infinity such that $`-\log_2 P(M\mid K,X)\le b_n`$ except on probability $`o(1)`$, by Markov. At each $C$ remove report atoms with

```math
P(Z=z\mid C)\gt 2^{s+2b_n-n}.
```

On a removed record outside the exception, the actual conditional report probability given the input exceeds $`2^{b_n-n}`$ by just the contribution from the current transcript. All such input-report cells have total target mass at most $`2^{-b_n}`$. Hence the overlap removed is $`o(1)`$. If the retained fraction at a transcript is below $`2^{-b_n}`$, discard its remainder too.

Let $`\lambda_n`$ be the remaining mass. Along subsequences where it tends to zero, TV tends to one. Otherwise pass to a subsequence with a positive lower bound and normalize. Retention depends only on $`C,Z`$. Thus given $C$ the input law is unchanged and the two words remain independent. The new conditional report atom maximum is at most $`2^{s+3b_n-n}`$, giving report entropy at least $`m-o(n)`$. Parity mistake counts still have expectation $`o(n)`$ after normalization, giving the upper bound $`m+o(n)`$ for both word entropies. For the input lower bound, the first signs of its pairs originally had entropy $`m-o(n)`$ given $C$. Their nonnegative conditional deficits from $m$ can increase on average by at most the inverse of $`\lambda_n`$. So the same lower bound holds after trimming.

### Apply the interaction bound

Regard each pair as one site. In the normalized law the sum of conditional pair entropies on either side is at most $`m+o(n)`$, by the parity predictors. Its conditional word entropy ignoring the at most two leftovers is at least $`m-o(n)`$. Thus (1) holds. At a uniform random pair the conditional laws given $C$ on both sides approach a fair first sign and its mate with the predicted parity. Indeed the mean error tends to zero, and the mean first-sign entropy tends to one, using conditional subadditivity. These assertions concern the conditional laws in probability over the transcript and site.

Use score $`(X_i Z_i+X_j Z_j)/\sqrt2`$ on a pair. For two independent fair first signs at a common fixed parity, it is centered separately and has variance two. By boundedness and continuity $`V_m\to2`$ in probability. The two leftovers affect the normalized sum by $`o(1)`$ deterministically, as does replacing $`\sqrt{2m}`$ by $`\sqrt n`$ in the denominator. Apply (4) to $`T=n^{-1/2}\sum_i X_iZ_i`$. For any central interval the original overlap is at most the retained mass inside it plus target mass outside it plus $`o(1)`$. The retained mass is at most the normalized law's probability. Under the target $T$ tends to $`N(0,1)`$. Thus TV is asymptotically at least $`2(\Phi(a)-\Phi(a/\sqrt2))`$ for every $`a\gt0`$. The two normal densities cross at $`a=\sqrt{2\ln 2}`$, proving (6) from below.

### Attainment with a paid pairing

For a uniform random pairing with $r=n-2m$ singletons, Alice sends all $m$ pair parities. Bob samples each pair independently with that parity using a fair first sign, and samples the remaining signs fairly. Conditional on any input, the error pattern is permutation invariant and has weight

```math
2\,\mathrm{Bin}(m,1/2)+\mathrm{Bin}(r,1/2)
```

with independent terms. The target error weight has law $`\mathrm{Bin}(n,1/2)`$. Their TV tends to (6). To see this directly, on every bounded window in the variable $`(2k-n)/\sqrt n`$, Stirling gives the target point mass as $`2/\sqrt n`$ times the standard normal density plus $`o(n^{-1/2})`$ uniformly. For the paired weight sum over singleton counts $j$ of the same parity as $k$. These have total probability one half since $`r\ge1`$. Stirling on $`(k-j)/2`$ in the first binomial gives the same mesh times the density of $`N(0,2)`$ after averaging. Riemann sums and the variance tail bound give the limit. Conditional on weight both patterns are uniform.

Pay for the pairing as in [the triple comparison](i20-coins-regular-triples.md). Take a fixed list of $`N=2^{m+\lceil 2\log_2 n\rceil}`$ pairings sampled independently. The error pattern for one pairing has density $`2^m`$ on its support relative to uniform, so the integrated second moment is $`2^m`$. The expected TV of the list average to the full mixture is at most $`\tfrac12\sqrt{2^m/N}`$ by variance and Cauchy–Schwarz. Fix a good list. This single choice works for all inputs because the error law is independent of the input. Its uniform index costs $`m+O(\log n)`$ seed bits and the message costs $m$ bits. This attains (6) with no parity mistakes.

## What must change in a general repair

The obstruction allows the entire protocol to change, including which positions are paired and what is sent about them, subject to (5) and the two budgets. In particular repairing a small fraction of coordinated pairs cannot suffice. A postselection argument starting with this fixed positive overlap would have to discard a positive density of these constraints or change a rate. There is no such pairing requirement in the original question. Hence this proof cannot establish that a zero exponent lies outside the vanishing-error region. It identifies a fluctuation constraint for attempted repairs and one scope where it is sharp. The same distinction applies to [SYNTH's fixed extraction obstruction](i20-synth-boundary.md) at `5b01bd4a5`, which concerns a different class of permitted changes.

## Checks

[Python](i20-coins-zeroexponent-gaussian.py) verifies 324 exact interaction variances, 21 numerical characteristic-function comparisons with a shared prefix and parity, and exact weight TV through 5,000 pairs with one and two leftovers. The limit in (6) is approximately $`0.166064075`$. [Lean](i20-coins-zeroexponent-gaussian.lean) checks `PairVariance.parity`, `trim`, `expand` and `replica` with `propext`, `Classical.choice` and `Quot.sound`. The probability, characteristic function and asymptotic arguments are handwritten and await independent review. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-coins-zeroexponent-gaussian.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-zeroexponent-gaussian.lean)
```
