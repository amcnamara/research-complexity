# Switching between alternative reports after one message

**VALUE · i20-value-switch · 20 December 2026.** Seat 3, starting at `8bd70d881`. A diverging allowance of switches forces the full simultaneous rate for **every** fixed positive overlap floor. One switch already removes savings at the critical floor for fixed choices. With two equal independent reports there is an exact linear interpolation below that floor.

## Model

Use [alternative reports](i20-value-union.md) at `2a42d260a`. Alice sees an arbitrary input word $`x^n`$. Bob alone has the independent observations $`Y_i\sim A_{x_i}`$. Alice sends one fixed-length message before the choice sequence is known. The parties have independent private coins and unlimited shared randomness independent of inputs and observations. The input, observation and report alphabets and the nonempty menu $`[m]`$ of report channels $`B_j`$ are fixed and finite.

Given any sequence $`w\in[m]^n`$ with at most $`s_n`$ adjacent changes, Bob should output one word of target law $`\bigotimes_i B_{w_i,x_i}`$. He may see the entire choice sequence before decoding. Require TV after averaging observation and coins, maximized over inputs and allowed sequences, to have limsup at most $`1-\beta`$, with $`0\lt\beta\le1`$. Tests are separate for each sequence. No consistency or independence of errors across sequences is required. Rates allow $`nR+o(n)`$ forward bits. All logarithms are base two. Literal cutoff constraints at finite lengths are outside the claim.

For a subset $S$ and prior $`\pi`$, let $`C_\pi(S)`$ be the minimum of $`I(X;F\mid Y)`$ over random vectors of functions $`f_j:\mathcal Y\to\mathcal Z_j`$, $`j\in S`$, drawn given $X$ independently of $Y$. Require $`f_j(Y)\mid X=x`$ to have row $`B_{j,x}`$ for **all** states. Use zero for the empty subset. An auxiliary with stochastic decoders is equivalent since one can sample all response functions given the auxiliary and apply data processing. Define

```math
C=\max_\pi C_\pi([m]).
```

This full rate always suffices with vanishing error, even with unlimited switches. Use the [finite construction](i20-value-union.md#constructing-one-message) transmitting the whole response vector with uniformly vanishing mismatch against independent ideal samples at the input type. Evaluating any specified path on those ideal samples gives its product law. There is one error event for the whole vector. If $`C=0`$ all prices below are zero, so suppose $`C\gt0`$.

## A fixed grid converse

Take any fixed integer $K$ and restrict to $`n=KN`$. Divide the word into $K$ equal successive intervals. Use any fixed nonempty menu $`W\subseteq[m]^K`$ of paths constant on each interval, admissible for all large $N$. Group letter number $a$ from each interval together, giving $N$ independent observation channels on enlarged letters, each with $K$ components. This regrouping is a permutation of inputs and of each path's outputs. The finite-menu converse applies at rate $`K R`$ per enlarged letter, with $K$ fixed throughout that limit.

For each prior $`\pi`$ use product prior $`\pi^{\otimes K}`$. There must be a lottery over sets $`S\subseteq W`$ with

```math
\Pr(w\in S)\ge\beta\quad(w\in W),\qquad
\sum_{i=1}^K C_\pi(S_i)\le KR\quad\text{on its support},\qquad
S_i=\{w_i:w\in S\}. \qquad (1)
```

Indeed the [finite theorem](i20-value-union.md#why-simultaneous-service-is-necessary) restricts to joint flag patterns for the finite list of paths and bounds their simultaneous enlarged-letter costs. For any one such set let $U$ be a feasible enlarged-letter auxiliary. Independence under the product prior gives

```math
I(X^K;U\mid Y^K)\ge\sum_i I(X_i;U,Y_{-i}\mid Y_i)
\ge\sum_i C_\pi(S_i).
```

The first inequality is conditional entropy subadditivity. For the second, $`(U,Y_{-i})`$ is independent of $`Y_i`$ given $`X_i`$. For each label in $`S_i`$ choose a path using it there and project that decoder's output to coordinate $i$. This realizes the required rows upon averaging the other inputs. Conversely independent feasible auxiliaries on the $K$ projections serve all those paths at the summed cost, so the projection cost is exact. Only the lower bound is needed in (1).

## Diverging switches

If $`s_n\to\infty`$, the answer is $C$. Even a subsequence with unbounded switch budgets suffices for this necessity, as explained below. At a maximizing prior take $`W=[m]^K`$ for each fixed $K$. The case $`m=1`$ follows directly from (1). For $`m\ge2`$, the expected size of $S$ is at least $`\beta m^K`$. Some support element therefore has at least this many paths. If $r$ of its projections are proper subsets, then

```math
\beta m^K\le |S|\le \prod_i|S_i|\le m^K(1-1/m)^r.
```

Thus $`r\le\log(1/\beta)/\log(m/(m-1))`$, independent of $K$. By (1), $`R\ge (1-r/K)C`$. Send $K$ to infinity. No independence of success flags has been used.

For a subsequence of lengths with budgets tending to infinity, pad $`K\lfloor n/K\rfloor`$ inputs by fewer than $K$ fixed symbols, simulate their observations at Bob and extend the last path label through the padding. Project the output back. The finite converse works along this subsequence as well, since it extracts a converging subsequence of flag laws and uses vanishing per-letter divergence on patterns of positive limiting mass. This justifies the same lower bound even for unbounded oscillating budgets.

## Which bounded switch counts still save rate?

Define a game at prior $`\pi`$. Call a subset cheap if $`C_\pi(S)\lt C`$. Let

```math
h_\pi=\max_{\text{lottery on cheap sets}}\min_{j\in[m]}\Pr(j\in S),
\qquad h=\min_\pi h_\pi .
```

There are only finitely many families of cheap sets, so the minimum is attained. At any maximizing prior the whole set is excluded, giving $`0\le h\le 1-1/m`$. The complete strict savings test is

```math
\begin{aligned}
s_n=0:\quad &R_{\rm opt}\lt C\quad\Longleftrightarrow\quad \beta\le h,\\[0pt]
s_n=s\ge1\ \text{fixed}:\quad &R_{\rm opt}\lt C\quad\Longleftrightarrow\quad \beta\lt h .
\end{aligned} \qquad (2)
```

For zero switches this follows from the finite theorem. When $`\beta\le h`$, at every prior some cover has maximum support cost strictly below $C$. The minimum over covers of this maximum is continuous in the prior because the families are finite and each cost minimizes a continuous function over a fixed compact feasible set. Its maximum on the simplex is therefore strictly below $C$. The other direction follows by testing a minimizing prior for $h$.

Suppose $`\beta\lt h`$. Choose a floor $`\beta'\in(\beta,h]`$ and a zero-switch code of rate $`R'\lt C`$ at that floor. Divide into $K$ almost equal intervals with $`(1-s/K)\beta'\gt\beta`$. Pick one uniformly by shared coins and use the cheaper code there, using full service elsewhere with independent randomness. A fixed path changes inside at most $s$ intervals. On a selected constant interval the cheaper code gives overlap at least $`\beta'-o(1)`$, and the other intervals together have vanishing TV. Concavity of overlap gives the desired floor, at rate $`C-(C-R')/K`$.

For necessity take $`R\lt C`$, set $`a=1-R/C`$, and use a prior attaining $h$. By finite minimax there is a distribution $p$ on labels assigning every cheap subset mass at most $h$. Apply (1) to paths with at most one change. Each support element has at least $`aK`$ cheap projections since the others cost at least $C$ apiece. Draw a cut uniformly from the $`K-1`$ interior gaps, and independently sample two labels from $p$ for the prefix and suffix. Membership in $S$ requires membership in all projections. Its probability is at most $h$, and at most $`h^2`$ when cheap projections occur on both sides. At least $`aK-1`$ cuts separate the extreme cheap positions. Average also over the lottery. Since every allowed path must have inclusion probability at least $`\beta`$, we obtain, for large $K$,

```math
\beta\le h-\frac{aK-1}{K-1}h(1-h).
```

This excludes every positive floor if $`h=0`$, and forces $`\beta\lt h`$ otherwise. This proves (2). In particular one bounded switch saves rate exactly when a strictly larger floor would save rate for constant choices.

## Exact one-switch price for two components

Suppose for two labels that some prior gives costs $`d,d,2d`$ on the two singletons and the pair, respectively, and no prior gives larger costs. Take $`d\gt0`$. Then $`C=2d`$, $`h=1/2`$ and

```math
\boxed{R_{\rm one}(\beta)=d\min(1+2\beta,2).} \qquad (3)
```

For the lower bound suppose $`R\lt2d`$. The $`2K`$ paths of length $K$ with at most one change form a cycle. Start with all zeros, flip the positions in order to reach all ones, then flip them back in the same order. Each position fixed to one specified label cuts out $K$ consecutive paths. The $`2K`$ possible restrictions give distinct such arcs since exactly one bit flips at each step.

A nonempty support set in (1) with $r$ singleton projections costs $`d(2K-r)`$, so $`r\ge1`$. Its paths lie in the intersection of $r$ distinct arcs of length $K$ through any one of those paths. Unwrap the arcs through this common point, lifting it to integer $K$. Each start then lies between one and $K$. All the arcs fit inside one period, so their intersection contains at most $`K-r+1`$ paths by the span of the starts. Some support element has at least $`2K\beta`$ paths by averaging. Thus

```math
KR\ge d(K-1+2K\beta).
```

Send $K$ to infinity. In particular a price below full is impossible at or above one half.

For the matching construction with $`\beta\le1/2`$, use the same cycle at length $n$. Choose a uniformly rotated arc of $`L=\lceil 2n\beta\rceil\le n`$ paths, independently of inputs. Exactly $`L-1`$ coordinates vary along that arc, since consecutive flips over that many steps are distinct. Serve both labels there and only the fixed label at each other position. Group positions by which of the three subsets is needed, and apply the respective full simultaneous codes to those groups. This costs

```math
d(n+L-1)+o(n)\quad\text{bits}
```

with vanishing TV uniformly on the selected arc. For groups shorter than $`\sqrt n`$ one may send the inputs directly at sublinear total cost. The longer groups have uniformly vanishing errors and sublinear overhead since there are at most three. A fixed path lies in the random arc with probability $`L/(2n)\ge\beta`$. Concavity gives the required limsup guarantee. Finite lotteries can use dyadic approximations to vanishing TV. For larger floors use the full code.

Two examples satisfy the hypotheses.

- With no observation and two unrestricted bits, return either bit deterministically. The independent fair prior gives $`d=1`$.
- With two ternary components, Bob sees the pair or a blank with equal probability. Each target is uniform on the other two symbols for its component. The independent uniform prior gives $`d=\tfrac12\log_2(3/2)`$. At a blank each served response excludes one letter from its component, reducing entropy by at least $`\log_2(3/2)`$ per selected component. At reveals the state is known. Sampling independent valid constant responses at Alice gives matching upper bounds for every prior by the alphabet size and conditional entropy. Every **separate advance event** on any specified path is free. A singleton test on one letter answers yes on a reveal of a different symbol. Complements and constants cover all events there, and [lifting bounded functions](i20-value-conversion.md#which-questions-cost-nothing) works coordinatewise with the specified label at each site.

## Comparisons and verification

[TIMING, `7f2cbb385`](i20-timing-depth.md) uses a growing list of questions on one report and bounds overlap by sampling coordinates. Here the decoder returns one report combining different target channels. Taking fixed grids before the length limit lets the finite simultaneous flag argument handle a possibly unrelated decoder for every path. [Ben-Aroya, Regev and de Wolf, v2, Theorem 2](https://arxiv.org/pdf/0705.3806v2#page=4) study joint retrieval of specified bits from a quantum random access encoding. The argument here concerns classical fixed-length messages, decoder observations, stochastic report rows and separate marginal TV tests. No literature priority or independent verification claim.

[Python](i20-value-switch.py) checks 88,562 restricted binary projection patterns and 770 rotated arcs through grid size ten. It also tests 87,369 three-label projection patterns under the uniform dual distribution with at most two labels at cheap projections, through grid size eight. [Lean](i20-value-switch.lean) proves the lifted arc cardinality bound given distinct starts represented as a set, and strict loss from a positive probability of separating cheap projections, using only `propext`, `Classical.choice` and `Quot.sound`. The grid reduction, finite theorem application, minimax, circular representation and coding limits are handwritten. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-switch.py
file="$PWD/metrics/information-dec20/i20-value-switch.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

For bounded positive switches (2) settles strict savings. The exact price beyond (3) remains open. Choice sequences adaptive to answers or to the observed message require a different error test.
