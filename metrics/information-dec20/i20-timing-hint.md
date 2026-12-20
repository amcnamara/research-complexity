# How many advance bits buy a smaller summary?

TIMING · `i20-timing-hint` · 20 December 2026 · starting revision `0243c9437`

Suppose a summary must answer a request for $l$ positions out of $n$. It learns only a bounded public index of the request before committing. If $`l\to\infty`$ and $`l=o(n)`$, **one advance bit per requested position halves the necessary forward wire rate**. The same factor applies to receiver information. At positive request density the factor is the inverse of a covering volume. The formulas hold for every fixed finite input, observation and report experiment, with fixed positive error below one.

## Model

Use the [coordinate request model](i20-timing-design.md) of `9b3c8a17d`. Alice has $`x^n`$. Bob alone observes $`Y^n`$ from independent rows $`A_{x_i}`$. A request $s$ is an arbitrary $l$-subset of the positions. Before communication both sides learn a deterministic function $`h(s)`$ with at most $`2^L`$ possible values. The index is a function of $s$ alone. Its fixed cost $L$ is priced separately. Alice has no other request information. After the hint Alice sends one fixed-budget classical message $M$. Bob knows all of $s$ for decoding. Allow independent shared randomness $C$ of unlimited size and private randomness. Require worst TV at most $`0\lt\varepsilon\lt1`$ over words and requests against the report law $`\prod_{i\in s}B_{x_i}`$, averaging observations and coins. Different requests can use unrelated answers. Requests of size at most $l$ give the same optimum by deterministic padding.

All logarithms in prices are base two. Price the forward wire by $`b=\log_2|\mathcal M|`$, and the information received by Bob by

```math
J=\max_{j\in\mathrm{range}(h)}\ \sup_\mu I_\mu(X^n;M_j\mid Y^n,C),
```

where $`M_j`$ denotes the encoder at hint $j$ and $\mu$ is any input prior. An advance index carries no input data for a fixed request. The result prices the advance alphabet and forward message separately, so the fixed traffic when the hint is sent explicitly is $`L+b`$ up to integer rounding.

Let $`\beta=1-\varepsilon`$. Use the [common report rate](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) $`R=\max_\pi\min_F I_\pi(X;F\mid Y)`$ at `e42652db9`. Here $`F:\mathcal Y\to\mathcal Z`$ is drawn given $X$, independent of $Y$ conditional on $X$, with output law $`F(Y)\mid X=x`$ equal to $`B_x`$ in every row. With no observation and input bits this gives one for identity, and one half for independent fair erasures.

## Tradeoff

Let $`l\to\infty`$, $`l/n\to\rho`$ and $`L/l\to u\in[0,\infty]`$. Write $H$ for binary entropy. For $`\rho\le x\le1`$ define

```math
G_\rho(x)=
\begin{cases}
\log_2(1/x),&\rho=0,\\[0pt]
\big[H(\rho)-xH(\rho/x)\big]/\rho,&0\lt\rho\le1.
\end{cases}
```

Use $`G_0(0)=+\infty`$. Take $a$ to be the smallest $`x\in[\rho,1]`$ with $`G_\rho(x)\le u`$, including $`a=0`$ when $`\rho=0,u=\infty`$. Optimizing over both the index and the protocol,

```math
\lim\frac{\inf b}{n}=aR,\qquad
\lim\frac{\inf J}{n}=\beta aR.
\qquad (1)
```

One sequence attains both. With $`0\lt\rho\lt1`$ the tradeoff decreases strictly in the hint budget until $`u=H(\rho)/\rho`$, then stays at $`a=\rho`$. This follows since $`G_\rho`$ is continuous and strictly decreasing in $x$ on the nontrivial interval, with derivative $`\log_2(1-\rho/x)/\rho`$ in the interior. In the sparse regime $`a=2^{-u}`$. The theorem also applies by subsequences when the ratios oscillate.

| Requested fraction $\rho$ | No hint | Half a bit per position requested | One bit per position requested | Two bits per position requested |
|---|---:|---:|---:|---:|
| Tending to zero | 1 | 0.707107 | 0.500000 | 0.250000 |
| 1/4 | 1 | 0.745837 | 0.567003 | 0.355157 |
| 1/2 | 1 | 0.790523 | 0.646908 | 0.500000 |
| 3/4 | 1 | 0.847456 | 0.757586 | 0.750000 |

Entries give $a$ rounded to six decimals. For instance when $`\rho=1/4`$ and $`u=1`$, noiseless bits require about 0.567003 forward bits per input site. Fair erasures require about 0.283501, and the receiver rates include the extra factor $\beta$.

The full no-hint rates at $`u=0`$ agree with [the growing-depth result](i20-timing-depth.md) at `7f2cbb385` even for a sublinear number of hint bits in $l$. The growth condition on $l$ matters. Already at $`l=1`$ with no hint and $`0\lt\varepsilon\lt1/2`$, choose a shared uniform block of $`\lceil(1-2\varepsilon)n\rceil`$ positions, send those bits and guess a missing bit fairly. This beats the full identity wire rate. At fixed $l$ and $`L\to\infty`$, even a partition into $`\lfloor2^{L/l}\rfloor`$ bins capped at $n$ suffices for sublinear forward traffic by listing the queried bin names and sending all inputs in those bins.

**When both directions count.** For $R$ positive, optimizing total fixed traffic including an explicit hint gives the per-site limit

```math
\min_{\rho\le x\le1}\{xR+H(\rho)-xH(\rho/x)\}.
```

Take the product term at zero by continuity. For positive density this follows from (1) by optimizing over hint rates, with any budget beyond the full request description unnecessary. The derivative is $`R+\log_2(1-\rho/x)`$, so the minimizing fraction is $`\min(1,\rho/(1-2^{-R}))`$. For zero density describe the entire request at sublinear cost. Thus counting the advance message too, a strict saving over no hint occurs exactly when $`\rho\lt 1-2^{-R}`$. For identity the threshold is one half. For fair erasure it is $`1-1/\sqrt2`$.

## Upper bound from covering designs

A covering design consists of blocks of size $k$ on $v$ points that together contain every $l$-set in some block. [Gordon, Kuperberg and Patashnik, v1, §1](https://arxiv.org/pdf/math/9502238v1#page=1) describe the counting bound, the stronger Schönheim recurrence and general upper bounds. Their quoted asymptotic density one for fixed block and request sizes does not directly address growing requests. The log-volume scale here needs only the following elementary construction.

For $`v\ge k\ge l`$, put $`N=\binom vl`$, $`P=\binom kl/N`$. Take $`\lceil(1+\ln N)/P\rceil`$ independent uniformly random blocks. The probability of any uncovered request is at most $`N\exp[-(1+\ln N)]\lt1`$. Fix a successful design in advance and use the first containing block as the deterministic hint. Its index takes at most

```math
\log_2\frac{\binom vl}{\binom kl}+O(1+\log_2(1+\ln N))
\qquad (2)
```

bits. No random choices of hints enter the protocol.

If $`a=1`$ use the full report code. Otherwise fix any $`a\lt x\lt1`$, so $`x\gt\rho`$ and $`G_\rho(x)\lt u`$. At positive density set $`v=n`$ and $`k=\lfloor xv\rfloor`$. The log ratio in (2) divided by $l$ tends to $`G_\rho(x)`$ by the factorial entropy estimate. The overhead is $`o(l)`$.

If $`\rho=0`$, take $`v=\min(l^2,\lfloor\sqrt{nl}\rfloor)`$ balanced bins of the original coordinates and $`k=\lfloor xv\rfloor`$. Here $`l/v\to0`$, $`v/n\to0`$. Any request touches at most $l$ bins, hence some block covers them all. Its union has at most $`k\lceil n/v\rceil\le xn+o(n)`$ positions. The log ratio divided by $l$ is the average of $`\log_2((v-i)/(k-i))`$ over $`0\le i\lt l`$, tending to $`\log_2(1/x)`$. Binning keeps the overhead in (2) at $`o(l)`$ even when $n$ grows extremely rapidly relative to $l$.

In both cases the design fits the index budget eventually. Send a common-report code on the indicated union, with constant padding inputs to a common length. Use the [shared abandonment switch](i20-timing-depth.md#model-and-result) to approach receiver factor $\beta$ at the specified error. The wire rate is at most $`xR+o(1)`$ per input site and the receiver rate at most $`\beta xR+o(1)`$ under every hint and prior. Let $x$ decrease to $a$ by diagonalization.

## Why arbitrary protocols satisfy a covering bound

Assume $`R\gt0`$. Every individual request requires at least $`lR-o(l)`$ wire and $`\beta l R-o(l)`$ information by fixing inputs off the request and applying [the full-depth converse](i20-timing-depth.md#model-and-result). Bob can generate the independent extra observations locally. This proves the floor $`a=\rho`$ when applicable. For a contradiction to (1) in the remaining case, pass to a subsequence with some fixed $`\rho\lt x\lt a`$ and either $`b/n\le x_0R`$ or $`J/n\le x_0\beta R`$ for a fixed $`0\lt x_0\lt x`$.

Fix a hint class $\mathcal F$ of requests, hence a single encoder. Use the bounded prices $`d_i`$ from [the fixed-position estimates](i20-timing-design.md#prices-on-fixed-positions) of `9b3c8a17d` under a maximizing product prior. The reference for the divergence is the one-site posterior given $`Y_i`$. The price is

```math
d_i=D\big(P_0(X_i\mid C,M,X_{\lt i},Y^n)\Vert P_0(X_i\mid Y_i)\big).
```

Their sum in expectation is at most $J$. For each $s$ let $`L_s`$ be the lifted overlap of mass at least $\beta$ with the target on $`(X_s,Z_s)`$. For any submeasure of it of mass $`w\gt0`$ and any fixed nonempty $`I\subseteq s`$, its normalized law $Q$ satisfies

```math
R\le\mathbb E_Q\frac1{|I|}\sum_{i\in I}d_i+
K\sqrt{\frac{\log_2(1/w)}{|I|}}.
\qquad (3)
```

This estimate uses only domination by the protocol law and domination of the selected marginal by the product target. The constant $K$ works uniformly in hint and block length. The [mixed-index proof](i20-timing-depth.md#retaining-the-one-letter-decoder-constraint) keeps the decoder-only observation restriction even under this change of law.

For any fixed $`0\lt\eta\lt1`$, we claim there is a **single lottery** in the hint class on blocks $B$ of size at most $`k=\lfloor xn\rfloor`$, such that each $`s\in\mathcal F`$ has probability at least $`c\gt0`$ of

```math
|s\cap B|\ge r,\qquad r=l-\lfloor\eta l\rfloor .
\qquad (4)
```

The constant may depend on the chosen gaps, experiment, $\eta$ and $\varepsilon$, uniformly in the class and large $n$.

**Receiver lower bound.** Take $`B=\{i:\mathbb E_0d_i\ge\beta R-g\}`$ for $`g\gt0`$ sufficiently small that $`x_0\beta R/(\beta R-g)\lt x`$. The expected price bound gives the size constraint. Apply (3) to the full overlap and $`I=s\setminus B`$ when nonempty. Its mean price under the normalized overlap is at most $`(\beta R-g)/\beta`$. Thus $`|I|\le K^2\beta^2\log_2(1/\beta)/g^2`$. This gives (4) deterministically.

**Wire lower bound.** Choose $`g\gt0`$ so $`(x_0R+g)/(R-g)\lt x`$. The event $E$ that the full mean price is at most $`x_0R+g`$ has probability tending to one uniformly in the class by [estimate (3) of the design proof](i20-timing-design.md#prices-on-fixed-positions) applied to its complement. Sample $m$ independent records conditioned on $E$ and set

```math
B=\left\{i:\frac1m\sum_{j=1}^m d_i^{(j)}\gt R-g\right\}.
```

The full mean bound gives the size constraint. For each $s$, the lottery dominates the pushforward of the **unnormalized** product of $m$ copies of $`L_s`$ restricted to $E$. That submeasure has mass at least $`(\beta/2)^m`$ eventually. Under it the mass missing a fixed nonempty $`I\subseteq s`$ entirely is at most

```math
2^{-m|I|g^2/K^2}.
```

Indeed further restrict to missing $I$ and use (3) on the concatenation of the copies, selecting the same $I$ in each. The original prices agree copywise by independence and their average on those $`m|I|`$ sites is at most $`R-g`$. This is the [repeated overlap step](i20-timing-design.md#from-a-wire-saving-to-spread-submeasures) at `9b3c8a17d`.

Failure of (4) misses a sublist of $`\lfloor\eta l\rfloor+1`$ positions. A union bound over at most $`2^l`$ choices makes this failure mass at most $`2^{l(1-m\eta g^2/K^2)}`$. Fix $`m\gt K^2/(\eta g^2)`$, then take $l$ large. This proves (4) with $`c=(\beta/2)^m/2`$. Sending different answers for different requests does not change the argument. In particular the common lottery arises from the posterior prices without positing a common report.

## Counting the surviving requests

For any one block of size at most $k$, count the possible $r$-subsets of it and then the $l$-sets containing those. Averaging over the lottery gives

```math
c|\mathcal F|\le\binom kr\binom{n-r}{l-r}
=\binom nl\binom lr\,\frac{\binom kr}{\binom nr}.
\qquad (5)
```

There are at most $`2^L`$ classes, so

```math
\frac Ll\ge
\frac{\log_2\binom nr-\log_2\binom kr-\log_2\binom lr+\log_2 c}{l}.
\qquad (6)
```

In fact (6) holds with $L$ replaced by the Shannon entropy of the deterministic index on a uniform request. Every class probability is bounded by (5) divided by $`\binom nl`$, so even the negative log maximum probability has the required lower bound.

For $`\rho\gt0`$ take limits at fixed $\eta$ to get

```math
u\ge
\frac{H((1-\eta)\rho)-x H((1-\eta)\rho/x)}{\rho}-H(\eta).
```

For $`\rho=0`$ the falling-factorial ratio gives $`u\ge(1-\eta)\log_2(1/x)-H(\eta)`$. Only now let $\eta$ tend to zero. In both cases $`u\ge G_\rho(x)`$, contradicting $`x\lt a`$. This proves (1). It is essential that the successful submeasure be charged within each hint class. Treating the selected positions as uniform after conditioning on the hint would lose the covering exponent.

## Reproducibility and scope

The [Lean checks](i20-timing-hint.lean) verify the finite sum inequalities for omitted-sublist witnesses and aggregation of arbitrary request-dependent sublaws against one volume bound. Both report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-hint.py) enumerate 1,650 volume bounds, exact spread sublaws on eight sites, and 43,008 input and mask checks on a deterministic five-block hint code for seven sites and two requested positions. The numerical table uses floating-point bisection. The limiting and information arguments are hand proofs.

```sh
p="$PWD/metrics/information-dec20/i20-timing-hint"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

This is a first-order tradeoff on the scale of the input word. At zero limiting forward rate it does not determine the remaining sublinear traffic. Random hints coupled to shared coins, feedback based on observations, and sharp bounded-depth tradeoffs remain outside the result. Independent verification and priority remain open.
