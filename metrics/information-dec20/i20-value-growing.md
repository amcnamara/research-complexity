# One message for an arbitrary menu of reports

**VALUE · i20-value-growing · 20 December 2026.** Seat 3, starting at `13dbcaf9c`. In the model of [finite alternative reports](i20-value-union.md) at `2a42d260a`, the uniform price of any family is the supremum of its finite-menu prices. The supremum can be strict over **every** finite menu, even with two states, binary reports and no side data. A finite library of more informative experiments suffices to approach the price while preserving all served single-letter rows exactly. Its size depends only on the state count and desired rate slack.

## Price and quantifiers

Fix nonempty finite state, observation and report alphabets $`\mathcal X,\mathcal Y,\mathcal Z`$ and a channel $`A_x(y)`$. Write $`k=|\mathcal X|`$. For any index set $J$, each choice $`j\in J`$ specifies a channel $`B_{j,x}(z)`$ and an overlap floor $`\beta_j\in[0,1]`$. Alice sees an arbitrary word $`x^n`$. Bob alone sees the independent observation rows $`A_{x_i}`$. One fixed-length message from Alice precedes the choice. The parties have private randomness and unlimited independent shared uniform bits. For choice $j$ Bob returns a word with law $`O_{j,x^n}`$ after averaging observation and coins. Require

```math
\limsup_{n\to\infty}\sup_{j\in J,\ x^n}
\left[\mathrm{TV}\left(O_{j,x^n},\bigotimes_i B_{j,x_i}\right)-(1-\beta_j)\right]\le0.
```

The chosen word supports repeated questions about that draw. We impose no joint target over choices or with the observation. The choice is a fixed parameter of each test, with no adaptive choice after viewing a random record. There is no literal cutoff at finite length. Compliance at rate $R$ allows $`nR+o(n)`$ bits, with all logs base two. Then

```math
\boxed{R(J)=\sup_{L\subseteq J,\ L\ {\rm finite}} R(L).} \qquad (1)
```

The empty menu has price zero. Singular channels are allowed. As a caution, a fixed row-TV net does not suffice by itself. Distinct Bernoulli parameters arbitrarily close at one letter give product TV approaching one by concentration around different empirical means.

## Experiments and the finite premise

An experiment $E$ is a channel $`P_x(du)`$ sampled at Alice independently of $Y$ conditional on $X$. It serves $j$ if some stochastic decoder $`V_j`$ satisfies

```math
B_{j,x}(z)=\sum_y A_x(y)\int V_j(z\mid u,y)P_x(du)
\qquad\text{for every }x,z. \qquad (2)
```

Write $`c_\pi(E)=I_\pi(X;U\mid Y)`$ at prior $`\pi`$. The [finite theorem, equation (1)](i20-value-union.md#menu-and-criterion) says that for every prior there must be a lottery over experiments costing at most the rate, each choice served with probability at least its floor. For finite menus this suffices and the endpoint is included. Indeed a subset's minimum cost can use finite vectors of functions from observations to reports. Sample all those function values conditionally on $U$, using separate randomization. Evaluation preserves (2), and data processing does not increase cost. Conversely the vectors are experiments. The finite converse uses one simultaneous restriction to the successful choices with separate marginal divergences. We use that converse only on **fixed finite** submenus.

With a constant observation and full floors, the fixed-prior finite minimum is [Kolchinsky, 2022, equations (28), (31) and Appendix G](https://artemyk.github.io/assets/pdf/papers/Kolchinsky_2022_Novel_Approach_to_the_PID.pdf#page=14), Blackwell union information. The common dominating experiment and a coupling of the report values have the same minimum. Here (2) also specifies the timing of side data, and partial floors permit lotteries.

## A finite library with exact postprocessing

Given $`\eta\gt0`$, we construct a finite collection $`\mathcal E_\eta`$ depending only on $`k,\eta`$. Every finite experiment $E$ is a postprocessing of some $`E'\in\mathcal E_\eta`$, with

```math
c_\pi(E')\le c_\pi(E)+\eta\qquad\text{for all priors and all }A. \qquad (3)
```

In particular every report served by $E$ is served exactly by $`E'`$, including on null-prior states and zero output cells.

Take integer $`q,N\ge1`$, put $`B=(q+1)^k`$, and write $`w(u)=k^{-1}\sum_x P_x(u)`$, dropping zero columns. Partition columns into bins $a$ by the integer vector

```math
a_x=\left\lfloor q\,\frac{P_x(u)}{k w(u)}\right\rfloor .
```

These are floors of the posterior coordinates scaled by $q$ under a uniform reference prior. For each nonempty bin write $`w_a=\sum_{u\in a} w(u)`$. On row $x$, the upgraded experiment sends bin $a$ with probability

```math
b_{xa}=\frac{\lfloor N k w_a a_x/q\rfloor}{N}.
```

It sends a distinct reveal symbol for $x$ with remaining probability $`\rho_x=1-\sum_a b_{xa}`$. Empty bins have zero probability. Take as library all channels of this form of output alphabet and denominator, allowing arbitrary nonnegative multiples of $`1/N`$ for the bin masses with row sums at most one and filling by the indicated reveal. There are at most $`(N+1)^{kB}`$ members.

To recover $E$, on bin $a$ use the common law $`w(u)/w_a`$ within it. This contributes at most $`P_x(u)`$ for every $x,u$ by both floors. On reveal of $x$ sample from the row residual divided by its mass, using any law if the mass is zero. Thus the original channel is restored exactly. Also

```math
0\le \rho_x\le \frac{k}{q}+\frac{B}{N}=:\delta.
```

Indeed within each bin the first rounding loses at most $`k w_a/q`$ and the second at most $`1/N`$. Compare $`E'`$ to the channel outputting just the original bin index, padded with unused reveal symbols. The joint laws with $`X,Y`$ differ in TV by at most $`\delta`$. For $`\delta\le1/2`$ the conditional entropy of $X$ given the other variables changes by at most $`h_2(\delta)+\delta\log k`$. Split into common mass and residuals, conditioning on the part bit at cost at most its entropy. The original bin is a function of $U$, so data processing proves (3) by choosing $q$ then $N$ sufficiently large.

[Ordentlich and Tal, v2, Theorem 2](https://arxiv.org/pdf/2004.00869v2#page=4) give a sharper cardinality-dependent upgrading bound for a specified input law. We use a direct rounding argument to obtain a **finite list of channels**, with the same choice working for all priors and side channels. No efficiency or optimal library size is claimed.

## One code for all the choices

Let $`R_0`$ denote the right side of (1). Restricting a code to a finite menu gives $`R(J)\ge R_0`$. For the reverse direction, fix a prior $`\pi`$ and retain the library members of cost at most $`R_0+\eta`$. By (3) every finite menu has a lottery on that same list meeting all its floors. The constraints

```math
\sum_{E'\ {\rm serves}\ j} p(E')\ge\beta_j
```

are closed in the compact simplex of probabilities on the retained list. Their finite intersection property gives a lottery for the full family. Repeat for each input type. The library size does not depend on the number of types or choices.

At length $n$ send only the type in a header of $`O_k(\log(n+1))`$ bits. Use shared coins indexed by the type to sample the selected experiment, known to Bob once he reads the header. For that experiment use the [exponential race of the finite theorem](i20-value-union.md#constructing-one-message) on words of its output alphabet. Alice's target is $`\prod_i P_{x_i}`$, Bob's proposal $`\prod_i P_{U\mid Y_i}`$ at the type prior. The winner under Alice's weights has her ideal product law. With $M$ labels the conditional mismatch is at most the target-to-proposal ratio divided by $M$, capped at one, by the exponential residual clock calculation there.

The log ratio has mean $`nc_\pi(E')`$ and variance at most $`nC_k`$ for a constant depending on $k$ alone. Indeed for fixed input the terms are independent, and the average second moment is the second moment of $`L=\log(P_X(U)/P_{U\mid Y}(U))`$ under the type prior, where $`P_X(U)`$ means the row of the experiment at the sampled state. On positive cells $`L\le-\log P(X\mid Y)`$ with the latter probability evaluated at the sampled state, since the proposal contains this state's term. Thus $`\Pr(L\gt t)\le k2^{-t}`$ for $`t\ge0`$. Also $`\mathbb E 2^{-L}\le1`$ by summing the proposal on the target support conditional on $`X,Y`$. The two tails give the asserted second moment even for singular rows.

Payload length $`\lceil n(R_0+\eta)+2n^{3/4}\rceil`$ makes mismatch uniformly vanishing by Chebyshev with slack $`n^{3/4}`$ and the race bound. On agreement use the decoder in (2) with fresh independent randomization per letter. More precisely, Bob always applies that decoder to his candidate when the experiment serves the choice. Coupling to the same decoder on Alice's ideal sample gives the exact product target on the ideal side, without conditioning its law on agreement. Return any fallback for unserved choices. The resulting excess TV is at most the common mismatch bound for **every** choice and word.

All lotteries and races before report selection involve only finite alphabets at fixed length. Their random strategies can be approximated in TV by dyadic mixtures with arbitrarily small error, uniformly over later decoders by contraction. Private decoder randomness is permitted. We can take $`\eta=n^{-1/4}`$ because the moment bound is independent of the library and no library index is charged. This proves (1). The same construction gives a uniform upper bound with $`nR(L_n)+O_k(n^{3/4}+\log(n+1))`$ bits for any sequence of finite menus $`L_n`$. The converse here is for a fixed family tested uniformly, without an exchange of converses for unrelated triangular arrays.

### A bounded witness

In fact

```math
R(J)\le\eta+\sup_{L\subseteq J,\ |L|\le |\mathcal E_\eta|} R(L). \qquad (4)
```

Use that restricted supremum in the preceding argument. At each prior let $s$ be the number of retained channels. At least one remains, by upgrading the trivial experiment. The constraints on the simplex are convex and any $s$ of them have a common solution. For completeness, if a minimal infeasible finite family has more than $s$ constraints, take a feasible point omitting each constraint in turn. These points in dimension $`s-1`$ are affinely dependent. Split an affine dependence into positive and negative coefficients and normalize both sides to convex combinations giving the same point. Each constraint holds on at least one whole side, so the common point satisfies all, a contradiction. Compactness finishes as above.

## An exact lottery over posterior laws

There is also a version free of rate slack. Let $`\mathcal P`$ be the probability measures $`\mu`$ on the state simplex with uniform barycenter. Use the experiment

```math
P_x(dt)=k t_x\,\mu(dt).
```

For finite experiments this is the posterior representation used in the bin argument, with the original column sampled conditionally on its posterior if necessary. See [Nasser, v2, Propositions 1 and 2](https://arxiv.org/pdf/1701.04467v2#page=13) for the finite support characterization and equivalence. Here arbitrary Borel probabilities are allowed as mathematical witnesses.

The price in (1) is the least $R$ such that **at each prior** there exists a probability law on $`\mathcal P`$ supported on experiments of cost at most $R$ and giving mass at least $`\beta_j`$ to those satisfying (2) for each $j$. To prove this, $`\mathcal P`$ is compact in the weak topology by compactness of the simplex and closedness of the moment constraints. At fixed prior the cost is continuous. In fact $`H(X\mid Y,U)`$ is the integral over $t$ of the sum over $y$ of the entropy of the vector $`(k\pi_x A_x(y)t_x)_x`$ normalized to sum one and weighted by its sum. Zero vectors contribute zero, giving a continuous integrand.

The set serving each $j$ is closed. Witness it by a joint law of $t$ and a function $`f:\mathcal Y\to\mathcal Z`$, with first marginal $`\mu`$ and constraints (2) evaluated using $`f(y)`$. Such laws form a compact set by the continuous moment constraints. Sampling all function values given $t$ or taking the conditional law of $f$ given $t$ proves equivalence. Project onto the first marginal. Thus the lower bounds on lottery mass for these closed serving sets are closed conditions under weak convergence. The probability laws on the compact cost sublevel are themselves compact. Apply the finite theorem at $`R_0`$ and the finite intersection property again. Conversely any such lottery induces, on each finite submenu, a distribution on the sets served. Every positive-probability pattern has a witness experiment, which reduces to finite response maps on that pattern by (2). This proves the criterion. With all floors one, every point in the support of the lottery serves all choices simultaneously since each serving set is closed and has full probability.

## Every finite menu can be strictly cheaper

Use binary states, no observation and full overlap floors. Under a fair state let $T$ be uniform on $`[0,1]`$ with $`\Pr(X=1\mid T)=T`$. Equivalently, the two experiment densities are $`2(1-t),2t`$. Ask for each threshold $`s\in[0,1]`$ the binary report $`\mathbf1_{\{T\ge s\}}`$, meaning just its channel

```math
B_{s,0}(1)=(1-s)^2,\qquad B_{s,1}(1)=1-s^2.
```

The exact family price is

```math
1-\int_0^1 h_2(t)\,dt=1-\frac{1}{2\ln 2}. \qquad (5)
```

The experiment $T$ serves them all. Its mutual information is concave in the input prior and symmetric by reflection, so the fair prior maximizes it. At that prior take any common experiment with posterior probability $P$ of state one. For each threshold its decoder's probability of output one is a random variable $`g_s`$ in $`[0,1]`$ determined by the experiment. Then

```math
\mathbb E[P-s]_+\ge \mathbb E[(P-s)g_s]
=\frac{(1-s)^2}{2}=\mathbb E[T-s]_+.
```

Here the left and right expectations apply to the positive parts. The middle identity uses only the two required probabilities. Both posteriors have mean one half. Integrate these inequalities against $`1/((\ln 2)s(1-s))`$, the second derivative of $`1-h_2`$. More explicitly, subtract the tangent at one half and represent the remainder by integrating $`[s-P]_+`$ below one half and $`[P-s]_+`$ above it against that weight, by two integrations. Equal means give the same comparison for the lower hinges. Nonnegative integration also covers the endpoints. Hence the cost is at least (5). Equality requires equality of the continuous hinge expectations throughout the open interval. Their right derivatives determine the tail probabilities, so $P$ must itself be uniform. In particular no finite common experiment attains the optimum at the fair prior.

For a finite set of thresholds, partition the interval at them and their reflections. Send the interval containing $T$ as the experiment, ignoring null endpoints. This still serves the finite set, and reflection again maximizes its cost at the fair prior. There the posterior is the conditional mean on each interval. Strict concavity of binary entropy gives a strictly smaller cost than (5). This proves strict nonattainment by finite menus. If desired, add one constant-output report to each finite-menu comparison to include a singular channel without changing any costs. The exact upgrade above also handles nonconstant singular channels directly.

[Liu, Hassani and Urbanke, v1, Theorem 11](https://arxiv.org/pdf/1304.5150v1#page=4) study a least upgraded channel for binary-input symmetric channels of common capacity using an envelope. The threshold reports here can be asymmetric and have different capacities. The explicit posterior calculation supplies the strict finite-menu comparison under the operational price. No priority claim.

## Checks and scope

[Python](i20-value-growing.py) verifies restoration on 1,225 two-row channels with four outputs on a quarter grid. It finds 597 with pooled columns and handles 1,114 zero and 1,336 positive residual rows. For equal interval partitions through size 64 it checks every threshold on the grid and 2,080 strict midpoint violations for the quantized experiment. [Lean](i20-value-growing.lean) proves existence of the residual decoder in the finite upgrade given the per-column domination and normalization hypotheses, including the zero residual case. It uses only `propext`, `Classical.choice` and `Quot.sound`. The floor inequalities, information bounds, compactness, coding and example are handwritten. No independent review. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-growing.py
file="$PWD/metrics/information-dec20/i20-value-growing.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The choice in this result is one channel for the entire word. Reopen for a choice varying within the word, a charged seed or a prescribed joint law across reports.
