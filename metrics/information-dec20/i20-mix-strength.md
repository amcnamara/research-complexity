# The interaction strength needed to replace missing pairs

MIX · i20-mix-strength · Start `94341c458` · Hand proof with two Lean lemmas.

## Model and conclusion

Repeat a fixed strictly positive dependent law $p$ on two signs independently $n$ times, giving $P$. In sign coordinates write $`\log p(x,y)=c+hx+ky+Jxy`$, where $`J\ne0`$. A label drawn before generating the visible signs selects a Gibbs law $Q$ with arbitrary linear terms and quadratic terms between signs of **different** blocks. Every pair of blocks is available. The coefficient of each distinct quadratic monomial in $`\log Q`$ has absolute value at most $`a=a_n\ge0`$. This cap applies after combining all terms. Use natural logs, free sampling randomness, no other hidden variables and fixed global TV error $`0\lt\epsilon\lt1`$. Write $M$ for the minimum number of labels. Allowing limits of components respects all lower bounds by continuity at fixed size.

Then

```math
 \log M=o(n)\quad\Longleftrightarrow\quad a_n\sqrt n\longrightarrow\infty .
 \qquad (1)
```

In particular every fixed finite value at the boundary gives an exponential lower bound. The [uncapped graph criterion](i20-mix-gram-full.md) by itself ceases to suffice even on complete graphs. The upper bound in (1) achieves vanishing relative error uniformly over all words.

Define $`L(n,b)=b^{-2}\log(1+n b^2)`$ for $`b\gt0`$, and $`L(n,0)=n`$. Every single component satisfies

```math
 -\log\mathcal A(P,Q)\ \ge\ c_p L(n,\min(a,1)),\qquad
 \mathcal A(P,Q)=\sum_w\sqrt{P(w)Q(w)} . \qquad (2)
```

Here and below positive constants may depend on $p$. Even with arbitrary strengths this gives a logarithmic lower bound on the negative log affinity. For any fixed $`\beta\gt0`$, uniformly over $`0\le a\le n^{-\beta}`$ for large $n$,

```math
 \log M=\Theta_{p,\beta,\epsilon}\big(L(n,a)\big). \qquad (3)
```

Thus the threshold does not require a logarithmic margin, and in the polynomially small range one can also price the labels up to constant factors. We make no assertion of a matching order for every intermediate cap.

## Comparing earlier bounds

The [squared interaction argument](i20-depend-sign.md#a-necessary-information-jump-and-a-squared-interaction-bound) at `bedd24360` estimates a component's conditional log weights from pins, after deriving a label information jump for triples. For pairs, cross terms can destroy the uncapped obstruction. Here we reveal under an auxiliary law depending on both target and competitor and price the entire sequence of sections. This also yields the logarithm in (3).

[Jain, Koehler and Mossel, COLT 2018, Theorem 1](https://proceedings.mlr.press/v75/jain18b/jain18b.pdf) upper bounds the best product-to-Ising divergence by a Frobenius norm expression with a logarithmic loss. [Jain, Koehler and Risteski, version 2, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1808.07226v2#page=7) give a correlation rounding statement for an appropriately chosen number of pins, including general alphabets. Neither statement gives (2). We use a related entropy calculation with an adaptive choice of the next pin and a divergence budget relative to a product of **pairs**.

## Information paid along the reveal order

For positive $Q$ put $`\nu=\sqrt{PQ}/\mathcal A(P,Q)`$ and

```math
 D_P=D(\nu\Vert P),\qquad D_Q=D(\nu\Vert Q),\qquad
 D_P+D_Q=-2\log\mathcal A(P,Q).
```

Reveal whole pairs under $`\nu`$. At a history with $m$ remaining blocks write $u$ for their conditional law under $`\nu`$, $q$ for their conditional law under $Q$, and $`u_i`$ for the block marginals of $u$. Each step uses only the history and fresh randomness. Use the same rule under all three laws. Thus the histories give the ordinary sections at the revealed values. In particular $q$ retains the original quadratic coefficients on the remaining blocks. The conditional divergence $`H_m=D(u\Vert q)`$ satisfies $`\mathbb E H_m\le D_Q`$ at each stage by the chain rule.

Set $`d_i=D(u_i\Vert p)`$. If any $`d_i\gt\delta`$ reveal one such block, using a fixed tie rule. Otherwise reveal a uniformly random remaining block. The constant $`\delta\gt0`$ will depend only on $p$. Call the former histories bad. For the chosen index $j$ let $`U_j=\sum_{i\ne j} I_u(X_i;X_j)`$, where $`X_i`$ denotes the sign pair. The potential $`B=\sum_i d_i`$ has conditional expected value after revealing $j$ equal to

```math
 B-d_j+U_j.
```

Indeed each other marginal divergence increases in expectation by precisely its mutual information with the revealed pair. Summing along the reveal order, the chain rule against $P$ gives $`\sum_m\mathbb E d_j=D_P`$. The potential ends at zero and starts nonnegative. Consequently

```math
 \sum_m\Pr(\text{bad at }m)\le D_P/\delta,\qquad
 \sum_m\mathbb E U_j\le D_P. \qquad (4)
```

The second sum retains the correlations at every stage, including stages where very few blocks remain.

## A competing law in a good section

On a history with all $`d_i\le\delta`$ write $w$ for the remaining $2m$ signs, $`\mu=\mathbb E_u w`$ and $A$ for the symmetric matrix of remaining log coefficients with all diagonal blocks zero. Thus $`\log q`$ is a constant plus a linear form plus $`w^\mathsf T A w/2`$. Put

```math
 s^2=\sum_{r\lt t} A_{rt}^2,\qquad
 z^2=\sum_{i\lt j}I_u(X_i;X_j).
```

Here $`r,t`$ index individual signs and $`i,j`$ index blocks. Take nonnegative roots. The original section's expected quadratic score in excess of its value at $`\mu`$ is at most $4sz$. Indeed each covariance is bounded in absolute value by $`\sqrt{2I_u(X_i;X_j)}`$ by Pinsker, and there are four terms per block pair. Apply Cauchy–Schwarz.

Construct a trial law with the same sign means and with gains in both entropy and quadratic score relative to separate baselines. When $`s\gt0`$ take a centered normal with covariance

```math
 R=I+A/(\sqrt2 s).
```

This is positive semidefinite since the Frobenius norm of $A$ is $`\sqrt2 s`$. When $`s=0`$ use identity. Given its coordinate signs $Y$, sample all visible signs independently with conditional means $`\mu_r+\eta Y_r`$, where $`\eta\gt0`$ is small and fixed.

For some $`\delta,\eta,\gamma\gt0`$ depending only on $p$, these are legal means and the trial has entropy at least $`H(u)+\gamma m`$. To see this, at $`u_i=p`$ and zero perturbation the sum of the two separate entropies exceeds $`H(p)`$ by the strictly positive mutual information under $p$. By positivity and continuity the means stay interior and at least half this gap persists for all allowed $`u_i`$ and both choices of each perturbation sign after decreasing $`\delta,\eta`$. Add over blocks, use $`H(u)\le\sum_i H(u_i)`$, and lower bound trial entropy by its conditional entropy.

The trial's excess quadratic score over the value at $`\mu`$ for $`s\gt0`$ is

```math
 \eta^2 \sum_{r\lt t} A_{rt}\frac{2}{\pi}
       \arcsin\!\left(\frac{A_{rt}}{\sqrt2 s}\right)
 \ \ge\ \frac{\sqrt2}{\pi}\eta^2 s .
```

For two normal coordinates the sign disagreement probability is the angle between their unit vectors divided by $`\pi`$ by rotational symmetry. This gives the displayed expectation. The inequality uses $`x\arcsin x\ge x^2`$. At zero norm both sides vanish. The perturbation is only a variational trial, so it imposes no representation assumption on $Q$.

The gain in entropy plus expected log $q$ is at most $`H_m`$, since that gain is a decrease in divergence to $q$. The linear terms cancel exactly. Fix $`h_0\gt0`$ with $`2h_0\le\gamma`$ and $`h_0\le\sqrt2\,\eta^2/\pi`$. On a good history where $`H_m\lt h_0m`$ we therefore have

```math
 h_0(m+s)\le 4sz,\qquad s\le 2ma. \qquad (5)
```

For $`b=\min(a,1)`$ this gives $`s\le 2b(m+s)`$, hence $`h_0\le8bz`$. In particular at zero cap such histories cannot occur. The expected price of choosing a uniform next block satisfies

```math
 \mathbb E_j U_j=2z^2/m\ \ge \frac{h_0^2}{32(1+m b^2)}. \qquad (6)
```

The positive term proportional to $s$ in (5) keeps this argument valid even for unbounded coefficients.

## Adding the prices

For every integer $`m\gt 2D_Q/h_0`$, Markov gives $`\Pr(H_m\ge h_0m)\le1/2`$. Hence the probability of a good history satisfying the strict divergence test plus the bad history probability is at least one half. Multiply by $`(1+m b^2)^{-1}`$, apply (6) to the first term and use weight at most one for bad histories. Summing and bounding the skipped initial sizes by their count gives

```math
 \sum_{m=1}^n \frac1{1+m b^2}
 \ \le\ 2D_Q/h_0+2D_P/\delta+64D_P/h_0^2 .
```

Since $`b\le1`$, the sum is at least half the integral from zero to $n$, proving (2). For any mixture of $M$ labels its affinity is at most $`\sqrt M`$ times the largest component affinity by subadditivity of square root and Cauchy–Schwarz. It is at least the overlap $`1-\mathrm{TV}`$, proving the lower bounds. In particular any bounded subsequence of $`a_n\sqrt n`$ prevents subexponential size along the whole sequence.

### Stress test with strong exceptions

The same proof supplies a local check for the boundary case. For the matrix of a whole component put $`v_{ij}=\min(1,\|A_{ij}\|_F^2)`$ using its two-by-two blocks, with $`v_{ii}=0`$. Set $`t_i=1/(1+\sum_j v_{ij})`$ and $`W=\sum_i t_i`$. Then $`-\log\mathcal A(P,Q)\ge c'_p W`$. For example adding arbitrarily strong terms on a linear number of block pairs to coefficients of order $`n^{-1/2}`$ still gives exponential cost. This statement concerns the actual coefficients of each component.

First, if $`s^2\le n`$ initially, this norm bound persists in every section. At $`m\ge n/2`$ the first inequality of (5) forces $`2z^2/m\ge h_0^2 m/(8n)`$ whenever that inequality applies. Summing over the upper half of sizes as before gives $`D_P+D_Q\ge c n`$. Indeed either $`2D_Q/h_0\ge n/2`$ or all these sizes exceed the Markov cutoff.

Select blocks independently with probabilities $`t_i/4`$. Write $N$ for their count and $V$ for the sum of $`v_{ij}`$ on selected unordered pairs. Then $`\mathbb E N=W/4`$ and

```math
 \mathbb E V=\tfrac1{16}\sum_{i\lt j}v_{ij} t_i t_j
 \le\tfrac1{32}\sum_i t_i^2 \sum_j v_{ij}\le W/32.
```

Choose a realization with $`N-4V\ge W/8`$. Delete one endpoint of each selected pair of weight one. At least $`N-V\ge W/8`$ blocks remain, with sum of squared coefficients at most $V$ and hence at most their count. Condition on the exterior. Every remaining component section satisfies the preceding estimate, while the target section is the same product on the retained blocks. Summing section affinities with geometric marginal weights of total at most one proves the check. This recovers the capped square scale of `bedd24360` in the present setting by a different method.

## Construction

We use [SYNTH's real frame construction](i20-synth-frames.md#real-frames-for-every-size) at `264764470` and [Gaussian discretization](i20-synth-gram.md#a-pointwise-finite-mixture) at `3230bd9e5`, [checked independently](i20-check-gram.md) at `97ce80085` for the Gaussian step.

Choose $n$ real unit vectors in dimension $`d\le n`$ with Gram matrix $G$ and $`|G_{ij}|\le a/|J|`$ for distinct indices. Write $B$ for the matrix of columns. Given a target word, use the normal field of covariance identity and mean $Bf$ with $`f_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i)`$. Conditional on field value $z$ the log score of a word up to normalization is

```math
 \sum_i(hx_i+ky_i)+z^\mathsf T Bf-\sum_{i\lt j}G_{ij}f_i f_j.
```

The diagonal part of the normal exponent cancels the forbidden terms $`Jx_i y_i`$ exactly. Every cross coefficient has magnitude $`|J G_{ij}|\le a`$.

For clarity, using the broader normal proposal of covariance $`I+(n/d)BB^\mathsf T`$ and zero mean, the density ratio of the given-word field to the proposal is bounded by

```math
 R_0=\exp\left(\tfrac12 d\log(1+n^2/d^2)+2|J|d\right).
```

This follows by completing the square as in the cited calculation, then using $`\|f\|^2\le4|J|n`$ and concavity on the $d$ eigenvalues of $`BB^\mathsf T`$ of sum $n$. Sample $`O(R_0(n+1)^3)`$ proposal points. Each word's empirical mean ratio has mean one. The bounded multiplicative Chernoff estimate and a union bound over $`4^n`$ words give a choice with all means within $`1/(n+1)`$ of one. Reweight field points by their unconditional field density divided by proposal density and normalize. The resulting finite mixture has uniform relative error $`O(1/n)`$ and

```math
 \log M\le O_p\big(d\log(1+n/d)\big). \qquad (7)
```

Here $`O_p`$ denotes dependence on the fixed pair table. The continuous field is only used to prove existence of this finite label set.

For (1) take the least power of two $`q\ge\max(2,|J|/a,n^{1/3})`$ when $`a\gt0`$. The affine plane construction gives $`(q+1)q^2`$ unit vectors in dimension $`q^2`$, taking the real Walsh basis on every line and extending by zero elsewhere. Two different lines intersect at most once, so the coherence is at most $`1/q`$. Take any $n$ vectors. When $`a_n\sqrt n\to\infty`$ the dimension is $`o(n)`$ and (7) proves the claim. This also gives the upper order in (3) when $`a\le n^{-1/3}`$, using the identity Gram if the frame dimension would exceed $n$.

For the rest of (3) use the polynomial graphs in [DeVore, Theorem 3.1 and its construction](https://users.math.msu.edu/users/iwenmark/Teaching/MTH995/Papers/Coherence_D2007Deterministic.pdf#page=5). We give the needed calculation for powers of two. Fix a positive integer $k$ with $`\beta(k+1)\ge1`$. For $`a\gt0`$ take the least power of two

```math
 q\ge \max(2,k+1,k|J|/a,n^{1/(k+1)}).
```

On the plane over the field of size $q$ take each polynomial of degree at most $k$, with vector $`1/\sqrt q`$ on its graph and zero elsewhere. This gives $`q^{k+1}\ge n`$ unit vectors. Distinct polynomials agree at at most $k$ points, so the coherence is at most $`k/q\le a/|J|`$. Since $`a\le n^{-\beta}`$, we have $`q^2\le C_{p,\beta}/a^2`$. Use the identity Gram when cheaper, including at $`a=0`$.

Finally $`d\log(1+n/d)`$ increases with $d$. With $`d\le\min(n,C_{p,\beta}/a^2)`$ this is $`O_{p,\beta}(L(n,a))`$, taking the constant at least one. This verifies (3) including the boundary. If $`a\ge |J|`$, one may take $`d=1`$, so the logarithmic floor in (2) is also attained in order in this regime.

## Checks and scope

[Lean](i20-mix-strength.lean) checks `StrengthMix.price` from (5) and `StrengthMix.budget` from the one-step identity for the expected potential. With Lean 4.19.0, prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true`, both report only `propext`, `Classical.choice` and `Quot.sound`. Conditional identities, trial construction, concentration and asymptotics are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-strength.py` with NumPy 2.3.4. The [finite check](i20-mix-strength.py) traverses 42 four-block examples with 3,994 nonterminal conditional histories, including 60 with all marginal divergences small and three of these with small remaining divergence to the component. It numerically checks the potential, both chain rules, score bounds and the trial inequality, and exactly counts roots of all 2,400 nonzero cubic-or-lower differences over the field of seven elements. These are finite stress tests. Independent review and literature priority remain open.

This decides subexponential feasibility for every cap sequence in the stated model. A finer resource question would require matching bounds between polynomially small caps and the rank-one regime. Support zeros, changing target parameters and exact zero TV are outside the claim. No class obligation changes.
