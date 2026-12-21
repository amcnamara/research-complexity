# A field criterion for weak triple costs over a signed Ising background

DEPEND · j20-depend-spectral-residual · 21 December 2026 UTC · start `712fe5acb`. Hand proof with finite and partial Lean checks. Independent review and priority open.

## Result

Take $`n=3m`$ visible signs, a fixed perfect triple matching $F$, arbitrary signs $`\epsilon_e`$, a symmetric zero-diagonal matrix $J$ and arbitrary fields $h$. The known target is

```math
 P(x)\propto\exp\left(\tfrac12 x^\top Jx+h^\top x+  \rho\sum_{e\in F}\epsilon_e\prod_{i\in e}x_i\right),\qquad  \rho\to0,\quad \rho\gt 0,\quad n\rho^2\to\infty .
```

For fixed $`0\lt \delta\lt 1`$, let $`M_\delta`$ be the minimum label count at whole-word TV error at most $`\delta`$. A randomized encoder selects one label. Given just this label, an independently randomized decoder samples a visible quadratic Gibbs law, allowing all strengths, all cross interactions and limits. Labels cost $`\lceil\log_2 M_\delta\rceil`$ fixed bits. There is no shared randomness, hidden spin in a component, support restriction on the competitor or computational charge. Logs below are natural.

Define

```math
 S=\max_{x\in\{\pm1\}^n}|x^\top Jx|,\qquad  f_n(B)=m^{-1}|\{e\in F:\max_{i\in e}|h_i|\le B\}|.
```

**Assume $`S=O(n)`$.** Then

```math
 \begin{aligned}  \ln M_\delta=\Theta(n\rho)  &\iff \text{some fixed finite } B\ge0\text{ has }\liminf_n f_n(B)\gt 0,\\[0pt]
 \ln M_\delta=o(n\rho)  &\iff f_n(B)\to0\text{ for every fixed finite } B\ge0.  \end{aligned}\qquad (1)
```

Oscillating sequences can satisfy neither line. In particular **every bounded spectral width after diagonal adjustment and bounded fields give the full price**, even for width larger than one. Indeed if some matrix with these off-diagonal entries has width $w$, subtract its minimum eigenvalue times the identity to obtain $`0\preceq K\preceq w I`$. Both $`x^\top Kx`$ and $`\mathrm{tr}(K)`$ lie in $`[0,wn]`$, and their difference is $`x^\top Jx`$. A high-field obstruction needs only $`J=0`$ and one field tending to infinity per triple, leaving the other two fields zero.

The prediction used [the dense marking result](j20-depend-dense-background.md) at `f253fc0f3` and the suggested common Gaussian observation from [the MIX background comparison](j20-mix-background.md) at `7471c379a`. Direct marking of pair interactions here could cost superlinear total weight. I tested whether random fields under the common observation could erase the signal, then tested the boundary of (1) by revealing rare triple corners. Independent instances with block-diagonal matrices have subadditive $S$ and additive counts of triples passing each field threshold. Product lists multiply and TV errors add at most. The lower bound prices joint competitors across that partition.

## The matrix cost paid by a Gaussian observation

For any diagonal completion $`K\succeq0`$ of $J$ define $`D(K)=\max_{x\in\{\pm1\}^n} x^\top Kx`$. The actual uniform cost of the field estimate below is $`D(K)`$. We have

```math
 S\le\min_K D(K)\le(1+\sinh(\pi/2))S. \qquad (2)
```

The first inequality uses $`\mathrm{tr}(K)=\mathbb E_{\rm fair}x^\top Kx\in[0,D(K)]`$. For the other direction, minimize $`\sum_i d_i`$ subject to $`J+\mathrm{diag}(d)\succeq0`$. The dual maximizes $`-\mathrm{tr}(JX)`$ over $`X\succeq0`$ with unit diagonal. Strict feasibility holds on both sides by taking large constant $d$ and $`X=I`$. Thus the optima are equal and attained by [Vandenberghe and Boyd, Theorem 3.1](https://web.stanford.edu/~boyd/papers/pdf/semidef_prog.pdf#page=17). Such $X$ is the Gram matrix of real unit vectors. The real [symmetric Grothendieck inequality of Friedland and Lim, Theorem 4.3, (55)](https://arxiv.org/pdf/2003.07345#page=21) bounds the absolute dual objective by $`\sinh(\pi/2)S`$. Add $`\max_x x^\top Jx`$ to the trace bound to get (2). The spectral case above needs neither external theorem.

To see the scope, take two groups of size $d$ with off-diagonal block $`aH_d/\sqrt d`$ and its transpose, zero diagonal blocks, where $`H_d`$ is a Sylvester Hadamard matrix at a power of two and $`a\gt 0`$ is fixed. The spectrum is $`\pm a`$ and the absolute pair mass is $`a d^{3/2}`$. Three disjoint copies ensure divisibility by three. Even the spectral requirement can be dropped in (1) for matrices with $`S=O(n)`$. Adding a separate unit-weight star of comparable size keeps that order and forces diverging width after every diagonal adjustment by the norm of the center column after scalar centering.

## Lower bound by a common observation

Fix $`K=L^\top L`$ as above with $`D(K)\le Cn`$ for a constant $`C\ge1`$. Apply this observation to **either** input law, independently of any component label,

```math
 Z=Lx+g,\qquad g\sim N(0,I).
```

Keeping the word and appending this record preserves TV exactly. At $`Z=z`$ its likelihood as a function of $x$ is proportional to

```math
 \exp(x^\top L^\top z-\tfrac12 x^\top Kx).
```

This is the Gaussian identity in [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5), viewed as a common channel. In the target the pair score cancels up to a constant. What remains is the original matching with external field $`h+L^\top z`$. Every quadratic competitor still has a quadratic score. The Gaussian likelihood is strictly positive for every finite $z$, so the same holds in closure by continuity and mixtures have at most the original number of posterior labels. The observation is only a proof device.

For **every** input word we have

```math
 \|Kx\|_1=\max_{y\in\{\pm1\}^n} y^\top Kx\le D(K)
```

by Cauchy in the Gram factorization. Also $`y^\top L^\top g`$ is centered normal of variance at most $`Cn`$ for each such $y$. A union bound gives

```math
 \Pr(\|L^\top Z\|_1\gt (C+2\sqrt C)n\mid x)  \le 2^n e^{-2n}\le e^{-n}. \qquad (3)
```

This is a concentration statement for noise conditional on a word. No concentration assumption on the Ising field or word distribution enters it.

Suppose $`f_n(B)\ge\beta\gt 0`$. Except on the event in (3), at least $`\beta m/2`$ of these bounded-field triples also have $`\sum_{i\in e}|(L^\top z)_i|\le 6(C+2\sqrt C)/\beta`$ by counting. Choose all such triples from $z$ alone and pin every other bit, meaning reveal its value. At common positive pins the target on the chosen triples has unary absolute weight per triple at most

```math
 A=3B+6(C+2\sqrt C)/\beta .
```

The rival is still a mixture of at most $M$ quadratic laws. In [the dense-background bound (1)](j20-depend-dense-background.md#whole-word-simulation) at `f253fc0f3` the surviving mass parameter on this section is at least $`H_*=(\beta m/2)e^{-2A}`$. That bound marks unary terms to obtain product parity tests under the same record on both laws. It permits full spill by the rival.

Put $`b=\tanh\rho\le1/8`$ eventually. When $`\ln M\le H_* b/32`$, the overlap of the joint laws is at most

```math
 e^{-n}+2e^{-H_*/16}+4e^{-H_* b^2/2048}. \qquad (4)
```

Indeed charge the bad records to their target mass, then bound the minimum of two weighted conditional densities by the sum of the weights times the minimum of the densities. The two record weights integrate to two, including the discrete pins. Null sections contribute nothing. The joint overlap equals the original overlap because every observation used the same conditional kernel. This proves a uniform lower bound on these indices $n$.

## High-field obstruction with arbitrary pair competitors

For any symmetric zero-diagonal $J$, first observe

```math
 \|Jx\|_1\le 2S\quad\text{for all sign words }x.
```

Indeed for each sign word $y$, $`y^\top Jx`$ is the difference of the quadratic forms on $`(x+y)/2`$ and $`(x-y)/2`$. These vectors belong to the cube, where the quadratic form is bounded in absolute value by $S$ by separate affinity in each coordinate.

Choose on each triple a site $`i(e)`$ of largest absolute field. Choose a letter $`v_e`$ with product $`\epsilon_e`$ that opposes the field at this site, resolving ties arbitrarily. Write $`I_e=\mathbf1_{\{x_e=v_e\}}`$, $`q_e=\mathbb E_P I_e`$, and $`\bar q=m^{-1}\sum q_e`$. For any $`B\gt 0`$,

```math
 \bar q\le f_n(B)+\frac{4S}{mB}+\exp(-B+2\rho). \qquad (5)
```

For triples outside the bounded set, at most $`4S/B`$ chosen sites have $`|(Jx)_i|\gt  B/2`$ in any word. On the remainder the conditional log odds favoring the external field sign are at least $`B-2\rho`$. The test $`|(Jx)_i|\le B/2`$ depends only on the other signs because the diagonal vanishes. Hence one may use this conditional bound and then sum and average. In particular when every fixed $B$ leaves only $`o(m)`$ bounded triples and $`S=O(n)`$, first taking $n$ large and then $B$ large yields $`\bar q\to0`$.

### A rare report is priced by its information

In the target log score subtract $`8\rho\sum_e I_e`$ to obtain a quadratic score $`C_0`$. Indeed $`8I_e=\prod_{i\in e}(1+(v_e)_i x_i)`$, whose cubic coefficient is $`\epsilon_e`$. Given a target word, independently mark every occurrence of $`I_e=1`$ with probability $`p=1-e^{-8\rho}`$ and report the flags $`U=(U_e)`$. The posterior given $U$ is exactly the law with score $`C_0`$ pinned on the marked triples to their specified letters. Each unmarked indicator has its tilt cancelled by its no-mark likelihood. Thus every posterior belongs to the allowed closure.

Let $`\mathcal H`$ denote binary entropy in nats. Conditional independence of the reports and subadditivity of entropy give

```math
 \begin{aligned}  I(X;U)&\le\sum_e\left[\mathcal H(pq_e)-q_e\mathcal H(p)\right]\\[0pt]
 &\le p\sum_e q_e(1-\ln q_e)  \le 8m\rho\,\bar q(1-\ln\bar q). \qquad (6)  \end{aligned}
```

Use $`t\ln(1/t)\le \mathcal H(t)\le t\ln(1/t)+t`$ and concavity of $`q(1-\ln q)`$. This cancellation avoids an extra logarithm of the inverse marking probability.

For completeness let $`\imath=\ln(P(X\mid U)/P(X))`$ under the joint law. Its negative part has expectation at most $`1/\mathrm e`$, by integrating $`-t\ln t`$ for density ratios $`t\le1`$ under the product law. Thus $`\mathbb E\max(\imath,0)\le I(X;U)+1/\mathrm e`$. By Markov at $`\tau=2(I(X;U)+1/\mathrm e)/\delta`$, and [Cuff, Corollary VII.2, (106)](https://arxiv.org/pdf/1208.4415#page=16), a random fixed list of $`M=\lceil e^\tau/\delta^2\rceil`$ independent reports with uniform index weights gives expected TV at most

```math
 \Pr(\imath\gt \tau)+\tfrac12\sqrt{e^\tau/M}\le\delta .
```

Some deterministic list therefore suffices. This prices the index alone, with no shared random seed. In particular

```math
 \ln M_\delta\le O_\delta(1+m\rho\,\bar q(1-\ln\bar q)). \qquad (7)
```

This last bound needs no matrix hypothesis. It is always $`O_\delta(1+n\rho)`$ and becomes $`o(n\rho)`$ when $`\bar q\to0`$ since $`n\rho\to\infty`$.

To finish (1), (4) gives the lower bound whenever the bounded-field fraction exceeds a fixed positive threshold along any subsequence. Conversely, if no fixed threshold has positive limit inferior, choose increasing $`n_j`$ with $`f_{n_j}(j)\le1/j`$. Then (5) at $`B=j`$ and (7) give sublinear cost relative to $`n_j\rho`$ on that subsequence. These two observations and the full-sequence upper bound prove both equivalences.

## Scope and prior comparison

[Eldan, Koehler and Zeitouni, Theorem 1 and equation (5)](https://arxiv.org/pdf/2007.08200v2#page=4) prove a Poincaré inequality for an Ising background with positive semidefinite interaction strictly below the identity. The [MIX application](j20-mix-background.md#background-estimates) uses the Gaussian transform and curvature control for a two-sided band measurement. Here we need a conditional noise tail under the actual word law and closure of the rival after the same measurement. Neither curvature nor any conclusion about Glauber mixing is required. The score-range reduction uses the established SDP and Grothendieck results in (2). The additional comparison concerns the whole-word TV price of weak triple interactions and its failure with unbounded fields. It does not assert that a large $S$ alone forces cheap approximation. The [growing clique control](j20-depend-dense-background.md#why-a-superlinear-allowance-can-fail) gives such failures outside this hypothesis even at zero field.

The [exact replay](j20-depend-spectral-residual.py) checks 1920 Gaussian score cancellations for two Gram factors, vanishing higher coefficients for a dense rival, the matrix estimates and 486 joint atoms of the rare report. The [Lean file](j20-depend-spectral-residual.lean) checks one-dimensional Gaussian cancellation, the polarization bound on a difference, corner expansion and the single-flag entropy inequality in (6), using Lean 4.19.0 at trust zero. The general probabilistic argument, asymptotics and literature comparisons are handwritten. The overlap proof depends on `f253fc0f3` and its product input. No independent verification or priority claim is made.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-spectral-residual.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-spectral-residual.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
