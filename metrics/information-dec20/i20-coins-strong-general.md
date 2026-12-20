# An exponential strong converse with decoder-only observations

**COINS · i20-coins-strong-general · 20 December 2026.** This proves the fixed-error counterpart of [the conversion rate](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) at `e42652db9`. It uses the entropy telescope in [Tyagi and Watanabe, v2, Theorem 4, pp. 12–13](https://arxiv.org/pdf/1805.04625v2#page=12). The report constraint below is imposed on the input-report pair, with no target coupling to the observation.

## Statement

Take any finite nonempty input, observation and report alphabets and channels $`A_x(y),B_x(z)`$. Alice sees $`x^n`$ only and sends $b$ bits in one fixed-length message. Bob sees $`Y^n\sim\prod_i A_{x_i}`$. The parties may use unlimited input-independent shared randomness and independent private coins. Bob makes one report before any questions arrive. Its marginal law, averaged over observations and coins, is compared to $`\prod_i B_{x_i}`$ in TV, maximized over input words. Let $`\beta`$ be one minus this maximum error for a particular protocol.

Write $`\mathcal F`$ for all maps $`f:\mathcal Y\to\mathcal Z`$. Under a prior $`\pi`$, draw $F$ given $X$, independently of $Y$ given $X$, requiring $`F(Y)\mid X=x\sim B_x`$ for every $x$. Put

```math
R_\infty=\max_\pi\min_{P_{F\mid X}\ {\rm feasible}} I(X;F\mid Y).
```

For a finite constant $K$ depending only on the experiment, at every block length,

```math
\boxed{\beta\le 2^{-n(R_\infty-b/n)_+^2/K^2}.} \qquad (1)
```

In particular the fixed-error minimum message length for any $`0\lt\epsilon\lt1`$ is $`nR_\infty+O_\epsilon(\sqrt n)`$. The upper bound uses at most $`\lceil n\log_2|\mathcal Z|\rceil`$ shared bits. The converse permits any amount. The quadratic dependence on small rate gaps cannot be strengthened in order uniformly over experiments.

## Why a change of auxiliary is needed

Fix a maximizing prior in the displayed compact optimization. Use $`P=\pi A`$ for the input-observation pair law and $`P_*=\pi B`$ for the target input-report pair law. All divergences are in bits. Let $`P_0`$ denote the full protocol law under the independent product prior. A shared seed $C$ and message $M$ together form $J$. We may use finite $C$ since even arbitrary shared randomness induces a mixture of finite deterministic encoder-decoder tables after including private coins in the seed. The original tables can continue to ignore any extra randomness revealed to them.

Take the common mass of the actual and ideal input-report laws and lift to full records by the actual conditional law given the pair. Its mass is the prior mean overlap $`\alpha\ge\beta`$. For positive mass normalize to $Q$, setting $`n\kappa=-\log_2\alpha`$. By domination,

```math
D(Q\|P_0)\le n\kappa,\qquad D(Q_{X^n Z^n}\|P_*^{\otimes n})\le n\kappa. \qquad (2)
```

These are the same two budgets used in the [checked restricted tilt](i20-check-coefficient.md) at `76f1d8fcb`. Any further restriction before normalizing also works with its own mass. No pointwise bound conditional on every input is required.

The weak converse used all other observations in the auxiliary. That step can fail here. With one input state, let observations be independent fair bits, the target all zeros, and the decoder output the observation parity repeated at every site. The lifted law conditions on even parity at cost one bit. Under it each observation is determined by all the others, so summing their individual divergence defects using all other observations would charge $n$ bits. This is a failure of that proof step only.

## A mixed sequence of inputs and observations

Let $i$ be uniform independent on the sites, and use $`X,Y,Z`$ for the letters at that site under $Q$. Define

```math
U_i=(J,X_{\lt i},Y_{\gt i}),\qquad U=(i,U_i),\qquad R_{XYUZ}=P_{XY}\, Q_{U\mid X}\, Q_{Z\mid UY}.
```

Complete conditional probabilities arbitrarily on null cells. Under $R$, $U$ has the encoder's information pattern and $Z$ the decoder's. We claim

```math
D(Q_{XYUZ}\|R)\le\kappa,\qquad D(Q_{XZ}\|P_*)\le\kappa,\qquad I_Q(X;U\mid Y)\le b/n+\kappa. \qquad (3)
```

The second estimate follows by subadditivity against the product target and convexity for a uniform coordinate. Here is the full argument for the other two. All entropies in this section use $Q$.

**The two conditional independence defects.** By the original protocol factorization and (2),

```math
D(Q_{X^nY^n}\|P^{\otimes n})+ I(J;Y^n\mid X^n)+I(Z^n;X^n\mid J,Y^n)\le n\kappa .
```

Indeed the original conditional kernels for $J$ given $`X^n`$ and $`Z^n`$ given $`J,Y^n`$ can only have larger cross entropies than the corresponding kernels under $Q$. With $`c=\mathbb E_Q[-\log_2 P(X,Y)]`$, expand the left side as

```math
nc-H(X^n)+H(X^n\mid J)-H(Y^n\mid J)-H(X^n\mid J,Y^n,Z^n).
```

The middle difference equals $`\sum_i[H(X_i\mid U_i)-H(Y_i\mid U_i)]`$ by replacing the observations in order with inputs in the conditional entropy given $J$. The last entropy is at most $`\sum_i H(X_i\mid U_i,Y_i,Z_i)`$ by the chain rule. Also $`H(X^n)\le nH(X)`$. Thus after dividing by $n$ a lower bound is

```math
c-H(X)+H(X\mid U)-H(Y\mid U)-H(X\mid U,Y,Z) =D(Q_{XYUZ}\|R).
```

This proves the first estimate. The same mixed-index identity underlies [Tyagi and Watanabe's Wyner–Ziv argument](https://arxiv.org/pdf/1805.04625v2#page=13). Their Corollary 5 concerns excess distortion. Here we retain the two divergences to handle an entire prescribed marginal and its forbidden cells.

**Message charge.** The seed is independent under the original protocol but can depend on the input after tilting. Its new dependence and the input-observation divergence share a single budget by the chain rule against $`P^{\otimes n}P_C`$. Consequently

```math
D(Q_{X^nY^n}\|P^{\otimes n})+I(X^n;J\mid Y^n) \le n\kappa+b .
```

Expanding the left side gives the divergence on $`Y^n`$, plus $`n\mathbb E_Q[-\log_2 P(X\mid Y)]`$, minus $`H(X^n\mid J,Y^n)`$. Drop the nonnegative divergence, lower bound the cross entropy by $`H(X\mid Y)`$, and upper bound the last entropy by $`\sum_i H(X_i\mid U_i,Y_i)`$. This gives the final estimate in (3).

## Repairing the channel exactly

Write $`d=|\mathcal X|`$, and let $`a_0,b_0,\pi_0`$ be the smallest positive entries of $`A,B,\pi`$, respectively. One choice in (1) is

```math
K=1+6\sqrt d(1+\sqrt{2/a_0})+ \frac{(2+1/a_0)\log_2 d}{\pi_0 b_0}.
```

It suffices to consider $`0\le\kappa\le1`$ since $`R_\infty\le\log_2 d\le K`$. For finite laws $`p,q`$ write $`h(p,q)=\|\sqrt p-\sqrt q\|_2`$. Then $`\mathrm{TV}(p,q)\le h(p,q)\le\sqrt{D(p\|q)}`$, by Cauchy–Schwarz and Jensen applied to the square-root likelihood ratio. Marginalization cannot increase this distance.

**Entropy continuity without a logarithm.** For any joint laws of a $d$-letter variable and arbitrary finite conditioning variable $W$,

```math
|H_p(X\mid W)-H_q(X\mid W)|\le3\sqrt d\,h(p,q).
```

Indeed as a homogeneous function of the root vector $v$, take the contribution of each block $`v_w`$ to be its squared norm times the entropy of its normalized squares. The derivative in coordinate $`v_{xw}`$ is $`2v_{xw}\log_2(\|v_w\|^2/v_{xw}^2)`$, extended by zero at zeros. Its magnitude is at most $`3\|v_w\|`$ since $`4/(e\ln 2)\lt3`$. The block function has zero derivative at the zero vector by homogeneity and bounded entropy. Along the segment between root vectors the total norm is at most one. Integrating the gradient proves the bound, independent of the size of $W$.

**Removing impossible responses.** By (3), under $R$ we may sample a map $F$ given $U$ using the decoder probabilities at each observation, independently across possible observations. Evaluating $`F(Y)`$ realizes the repaired law. Data processing and the entropy bound twice give

```math
I_R(X;F\mid Y)\le I_R(X;U\mid Y) \le b/n+\kappa+6\sqrt{d\kappa}.
```

The input-report pair law under $R$ is within $`2\sqrt\kappa`$ TV of $`P_*`$ by (3). A stronger bound holds on cells forbidden by $`P_*`$. Under $Q$ those cells have zero probability. Binary data processing in the first inequality of (3) gives repaired mass at most $`1-2^{-\kappa}\le\kappa`$ there.

At each positive-prior input, discard every map $f$ with $`B_x(f(y))=0`$ for some $y$ satisfying $`A_x(y)\gt0`$. Each such map would cause a forbidden response with probability at least $`a_0`$, because it was sampled independently of the observation given the input. Their prior-weighted mass is therefore at most $`\kappa/a_0`$. Redirect this mass at each input to a constant valid map. Write $`R'`$ for the result. The TV change on $`X,Y,F`$ is at most $`\kappa/a_0`$ by coupling. Squared root distance is at most twice TV. Hence the information increases by at most $`6\sqrt{2d\kappa/a_0}`$.

**Correcting the remaining probabilities.** For each positive-prior input the new response row $`D_x`$ is within $`(2\sqrt\kappa+\kappa/a_0)/\pi_0`$ TV of $`B_x`$ and is supported on its allowed letters. Set

```math
\lambda=\min\left\{1,\frac{2\sqrt\kappa+\kappa/a_0}{\pi_0 b_0}\right\}.
```

Then $`(1-\lambda)D_x\le B_x`$ entrywise. Mix the corrected encoder with a channel of constant maps, with the same probability $`\lambda`$ for every input. When positive, use the residual row $`(B_x-(1-\lambda)D_x)/\lambda`$ for this second channel. At zero-prior inputs use constant maps with the target law throughout. The resulting kernel is feasible. Convexity of conditional mutual information in the encoder kernel bounds the last increase by $`\lambda\log_2 d`$. The common mixing probability avoids paying a binary entropy term for a state-dependent switch.

By the maximizing prior and the definition of $`R_\infty`$, these bounds imply

```math
R_\infty\le b/n+K\sqrt\kappa .
```

This proves (1) because $`\beta\le\alpha=2^{-n\kappa}`$. The argument permits every interaction between observation and report consistent with the original one-way protocol.

## Length dependence and comparisons

For overlap at least $`1-\epsilon`$, (1) requires $`b\ge nR_\infty-K\sqrt{n\log_2(1/(1-\epsilon))}`$. To see the matching order of the upper remainder, use the [type construction and two simultaneous tests](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region). For each empirical prior choose a feasible map law attaining the minimum. The two log ratios per site are the encoder probability of a map divided by its posterior given the observation, and the conditional report probability given input and map divided by the target report probability, both on the log scale. Their block means are bounded above by $`nR_\infty`$ and $`n\log_2|\mathcal Z|`$.

The variances of their sums are $`O(n)`$ uniformly over types. For a fixed word the letters in the tests are independent, and averaging the second moments over positions is exactly averaging under the empirical prior. Each log probability in either ratio is sampled from its own conditional distribution under that average. Every conditional law on $m$ outcomes has second log moment at most $`m\max_{0\le v\le1} v\log_2^2 v`$ with the continuous convention at zero. The map and report alphabets are fixed. Chebyshev with a sufficiently large multiple of $`\sqrt n`$ on each test makes total discarded probability at most $`\epsilon/2`$. Use the seed bits for the second test and pay its extra slack out of the message. The [finite coding overhead](i20-coins-conversion.md#a-finite-test-charging-both-resources) for fixed error slack and the type header cost $`O_\epsilon(\log(n+1))`$ additional bits. This proves the fixed-error upper bound.

**Order of the exponent.** For the [fair ternary channel](i20-coins.md) let $`d_3=\log_2(3/2)`$, $`b=\lfloor n(d_3/2-g)\rfloor`$ and $`k=\lfloor b/d_3\rfloor`$. With an independent uniform random first-hit table the probability of auxiliary agreement conditional on $k$ blanks is at least one half for each input. This follows from $`2^b(2/3)^k\ge1`$. An unlimited uniform bit seed can approximate the finite uniform table law to TV smaller than any prescribed positive tolerance. Coupling to the ideal auxiliary under the full fair mask gives overlap at least a constant times $`\Pr(\mathrm{Binom}(n,1/2)=k)`$. Thus for fixed small $`g\gt0`$ the limiting upper bound on the optimal negative normalized log overlap is the binary divergence of $`1/2-g/d_3`$ from $`1/2`$, of order $`g^2`$ as $g$ decreases. This only asserts order for the example.

**Two potentials and decoder-only information.** [VALUE's product witnesses](i20-value-conversion.md) at `f573e657e` prove a strong converse for an observation-preserving coupling. That criterion can allow the encoder to observe $Y$. In the [tagged example](i20-coins-conversion-tagged.md), with blank probability $`0\lt p\lt1/2`$, the two-potential threshold is $`p d_3`$. By (1) the higher decoder-only threshold $`p d_3+(1/2-p)/2`$ holds even at fixed positive error below one. A rate strictly between these thresholds gives vanishing overlap with exponentially small upper bound when only Bob sees the observation. The result here does not establish a strong converse for the full bounded-seed region.

## Reproduction

[Lean](i20-coins-strong-general.lean) checks `StrongConversion.transfer` after the entropy identities, `repair` on each output cell and `square` using `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-strong-general.py) uses rational enumeration of five tilted examples with a shared bit, one randomized message bit and a decoder using all observations. Entropy and parity defects are checked numerically. It also verifies 6,561 map corrections by exact arithmetic. The probability proof and analytic estimates are handwritten. No independent verification or novelty claim is made here.

```sh
python3.13 -B metrics/information-dec20/i20-coins-strong-general.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-strong-general.lean)
```
