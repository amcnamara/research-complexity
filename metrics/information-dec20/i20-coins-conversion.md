# Converting a finite side observation into a reusable report

**COINS · i20-coins-conversion · 20 December 2026.** This gives a general message and shared seed criterion. The companion [tagged channel](i20-coins-conversion-tagged.md) at `c11cc8673` separates the rate from two observation-based lower bounds. This answers the coding part of the [common conversion test](README.md#a-common-test-for-conversion).

## Experiment and timing

Let $`A_x(y)`$ be an observation law and $`B_x(z)`$ a desired report law for each state $x$. The alphabets $`\mathcal X,\mathcal Y,\mathcal Z`$ are finite and nonempty. Alice sees only $x$. A uniform independent seed of $s$ bits is shared before encoding. Alice sends one fixed-length message of $b$ bits. Bob has $`Y\sim A_x`$, generated independently of the coins, and produces one report $Z$. Each party may use private randomness. Neither knows a future question when the report is made.

Score $`\max_x\mathrm{TV}(\mathcal L(Z\mid x),B_x)`$ **after averaging the observation and coins**. No coupling of $Y$ and $Z$ is specified. All later replies use this same report. Even an adaptive transcript generated using independent questioner coins is a postprocessing, and asking every singleton recovers the report. Thus this TV test has the same error as unrestricted repeated queries to one report.

A separate question is free if a possibly question-dependent random rule on $Y$ alone has the required answer law at every $x$. For binary report events this means $`B1_E\in A[0,1]^{\mathcal Y}`$ for every $E$. Threshold averaging extends this to all unit-interval functions. As in TIMING's observation, the promise passes to arbitrary events on product reports by replacing one argument at a time. The coding results below work whether or not that promise holds.

We give three forms of the result.

- At sufficient shared seed, a single convex optimization gives the exact asymptotic message rate. The encoder's auxiliary must be chosen without seeing $Y$.
- With bounded seed, a finite test on the actual alphabets gives coding and converse bounds differing by logarithmic message terms and arbitrarily small error slack. The seed budget is unchanged. Applied to blocks this gives an exact regularized rate criterion.
- A family of single-letter lower bounds gives the analyst a more informative observation that can be degraded to Bob's. It captures the private penalty in the biased ternary example. The finite test remains applicable when the lower bounds are loose.

All logs are binary except $`\ln`$. In rate statements the observations and targets are independent products given an arbitrary input word, and the maximum row error must vanish. Rate constraints allow sublinear rounding and overhead.

## Exact rate with sufficient shared seed

Let $`\mathcal F`$ be the finite set of maps from $`\mathcal Y`$ to $`\mathcal Z`$. A stochastic encoder kernel $`P_x(f)`$ is feasible if

```math
\sum_{y,f} A_x(y)P_x(f)\mathbf1_{\{f(y)=z\}}=B_x(z)\qquad\text{for all }x,z.
```

A feasible kernel exists by taking random constant maps. For a prior $`\pi`$, draw $`X\sim\pi`$, then $`Y,F`$ independently given $X$ with laws $`A_X,P_X`$. The exact rate with unlimited seed is

```math
\boxed{R_\infty=\max_{\pi}\min_{P\ {\rm feasible}}I(X;F\mid Y) =\min_{P\ {\rm feasible}}\max_\pi I(X;F\mid Y).} \qquad (1)
```

Shared seed rate $`\log_2|\mathcal Z|`$ suffices. One may equivalently use any finite auxiliary $U$ drawn given $X$ and a randomized rule $`V(z\mid u,y)`$. Given $U$, sample the entire response map using this rule for each $y$. Its evaluation gives the required output and data processing cannot increase the conditional mutual information. The reverse inclusion uses deterministic evaluation. The minimax equality follows by continuity and compactness. The objective is convex in the encoder channel at fixed prior by the log-sum inequality, and concave in the prior at fixed channel by $`H(F\mid Y)-H(F\mid X)`$.

**Converse.** Feed the code an i.i.d. input of law $`\pi`$. Write $J$ for the message together with the seed. Independence of the seed and conditional subadditivity give

```math
b\ge I(X^n;J\mid Y^n)\ge\sum_i I(X_i;J,Y_{-i}\mid Y_i).
```

At site $i$, the auxiliary $`(J,Y_{-i})`$ is independent of $`Y_i`$ given $`X_i`$. Draw the response map of this site using Bob's conditional rule on each possible value of $`Y_i`$, with fresh coins. Its evaluation has the actual marginal law. Thus each summand dominates the minimum in (1) with row TV slack equal to the block error. Indeed, averaging over other inputs gives this slack on each positive-prior row. For zero-prior inputs set the encoder to use constant maps realizing their target. With the fixed finite map alphabet, compactness recovers the exact constraints as error tends to zero. This proves the lower bound for every prior. Achievability follows below from the finite test.

**Composition.** The rate adds for products of finite experiments on unrestricted state pairs. Independent encoder kernels attain the sum by subadditivity of conditional entropy even under a correlated prior. Conversely use a product of maximizing priors. The same chain argument on the two coordinates, now using a joint auxiliary map and the other observation, lower bounds the rate by the sum of the two minima.

## A finite test charging both resources

Use finite stochastic matrices $`P_x(u),Q_y(u),V_{uy}(z)`$. The proposal $Q$ is arbitrary. The encoder draws a hypothetical auxiliary according to $P$. With this auxiliary fixed, its report law averaged over the observation is

```math
D_{xu}(z)=\sum_y A_x(y)V_{uy}(z).
```

Assign each pair $`x,u`$ an integer $`a_{xu}\in\{0,\ldots,b\}`$. That many message bits may supplement the shared seed, leaving the rest to identify the auxiliary from the observation. Retain contributions satisfying **both** inequalities

```math
P_x(u)\le2^{b-a_{xu}}Q_y(u),\qquad D_{xu}(z)\le2^{s+a_{xu}}B_x(z). \qquad (2)
```

Form $`H_x(z)`$ by summing $`P_x(u)A_x(y)V_{uy}(z)`$ over retained $`u,y`$. Define

```math
\mathcal L(b,s)=\max_{P,Q,V,a}\min_x\sum_z\min\{H_x(z),B_x(z)\}.
```

There is no per-observation clipping to a target. The second test uses the marginal law before restricting by the first test. The allocation may depend on $`x,u`$ but cannot depend on the as yet unobserved $`y,z`$.

**Finite support.** At most $`|\mathcal X|+|\mathcal Y|+|\mathcal X||\mathcal Z|`$ auxiliary letters are needed. For each $u$ concatenate its columns of $P,Q$ and its contributions to all $`H_x(z)`$. The target sum is a nonnegative combination of these vectors. Eliminate linear dependences until at most the dimension remain. Positive rescaling of the two columns for that letter preserves both tests and rescales its contributions. Drop zero columns. For fixed alphabet and integer choices the retained entries are upper semicontinuous on compact simplices by the weak inequalities, so the maximum exists. For rational channels this may also be tested by a finite system of polynomial inequalities, allowing retention only if both inequalities hold.

Let $`\mathcal O(b,s)`$ be the best worst-input overlap, one minus TV error. Fix a positive integer $g$, $`\delta=2^{-g}`$, $`l=\lceil\log_2(b+1)\rceil`$ and $`w=\lceil\log_2(1+\ln|\mathcal X|)\rceil`$. Then

```math
\boxed{\begin{aligned} \mathcal O(b,s)&\le\mathcal L(b+2g,s)+2\delta,\\ \mathcal O(b+2l+5g+w,s)&\ge\mathcal L(b,s)-3\delta . \end{aligned}} \qquad (3)
```

### Necessity

Take $`u=(c,j)`$ consisting of the actual seed and message, $`P_x(u)=2^{-s}p(j\mid x,c)`$, $Q$ uniform over all $`2^{s+b}`$ possibilities, and $V$ the actual decoder. For each $x$, ignore conditional message probabilities $`p\lt 2^{-b-g}`$, of total mass at most $`\delta`$ after averaging seeds. For all others set

```math
a_{xu}=\lceil-\log_2 p\rceil+g\le b+2g .
```

The first test at budget $`b+2g`$ holds because $`p2^{a_{xu}}\le2^{g+1}\le2^{2g}`$. Let $`O_x`$ be the actual report law. Its mass dominates $`P_x(u)D_{xu}(z)`$. At every $z$ where $`O_x(z)\le2^g B_x(z)`$, the second test holds since $`1/p\le2^{a_{xu}-g}`$. The remaining reports carry at most $`\delta`$ target mass, so they can remove at most that much overlap. Ignored messages can be given any allocation. This proves the first inequality.

### Sufficiency

Use the optimizing kernels. Alice first draws $a$ with probabilities $`\alpha_a(x)=\sum_{u:a_{xu}=a}P_x(u)`$. Conditional on this choice the desired auxiliary distribution is the normalized restriction $`P'_x(u)=P_x(u)\mathbf1_{\{a_{xu}=a\}}/\alpha_a(x)`$. Skip zero-mass choices. For each $a$ use

```math
M_a=2^{b-a+l+g}\quad\text{labels},\qquad N_a=2^{s+a+2g}\quad\text{tables}.
```

A single table has independent mean-one exponential clocks indexed by auxiliary and label. Alice minimizes the clock divided by $`P'_x(u)`$ and sends its label. At that label Bob minimizes the clock divided by $`Q_y(u)`$, then uses $V$ with the decoded auxiliary. This is the [finite race](i20-coins-conversion-tagged.md#construction-without-a-shared-seed) from the matching argument of [Li and Anantharam, v2, Theorem 3 and proof](https://arxiv.org/pdf/1812.03616v2#page=5). In that theorem the criterion is excess distortion. Here the proof supplies the conditional disagreement estimate for an arbitrary proposal, before fixing any table. Specifically the winning word has law $`P'_x`$, and at fixed $`x,u,y,a`$ the disagreement probability is at most $`P'_x(u)/(M_a Q_y(u))`$ when $`Q_y(u)\gt0`$. This follows by conditioning on the winning clock ratio of mean $`1/M_a`$ and using exponential residuals at other clocks. On the first test, the bound is at most $`2^{-l-g}/\alpha_a(x)`$. Weighting and summing the strata costs at most $`\delta`$.

For one random table and a fixed $`x,a`$, let $`R(z)`$ be the report subprobability restricted to both tests and agreement. These are bookkeeping events. The decoder need not check them. At a fixed table Alice's winner $u$ is fixed before seeing $Y$, so

```math
0\le R(z)\le2^{s+a}B_x(z).
```

Indeed the contribution vanishes when the second test fails, and otherwise it is at most $`D_{xu}(z)`$. Write $`\mu(z)=\mathbb E R(z)`$. The weighted mean over the strata differs from $`H_x`$ by a loss of mass at most $`\delta`$ by the disagreement bound. Average $`N_a`$ independent tables uniformly to obtain $`\bar R`$. Its coordinate variance is at most $`\delta^2 B_x(z)\mu(z)`$. Therefore

```math
\mathbb E\sum_z|\bar R(z)-\mu(z)|\le\delta\sum_z\sqrt{B_x(z)\mu(z)}\le\delta.
```

This bound survives averaging with the stratum probabilities. Clipping is 1-Lipschitz and the actual report dominates the retained one. Thus the expected overlap at every input is at least $`\mathcal L(b,s)-2\delta`$.

Finally draw $`2^{w+2g}`$ independent copies of the entire design. By Hoeffding and a union bound, the probability that any input's average overlap falls more than $`\delta`$ below its expectation is at most $`|\mathcal X|\exp(-2\delta^2 2^{w+2g})\lt1`$. Fix such a collection. Alice can choose the best design for her input and send its index. The message fields cost $`w+2g`$ for that index, $l$ for $a$, $`a+2g`$ private supplement bits for a uniform table index together with the $s$ shared bits, and $`b-a+l+g`$ for the label. The total is fixed. All clocks may be stored as deterministic lookup rules after fixing the design. This proves (3).

## Independent products and a simple sufficient region

Apply (2) to arbitrary block kernels on the product channels and call the resulting maximum $`\mathcal L_n`$. For finite rates $`R,S`$, vanishing error is achievable at those rate upper bounds exactly when there are integers $`b_n\le nR+o(n)`$, $`s_n\le nS+o(n)`$ with $`\mathcal L_n(b_n,s_n)\to1`$. This follows in both directions from (3), for example with $`g=\lceil\log_2(n+1)\rceil`$. Even the number of input words costs only $`O(\log n)`$ overhead through $w$. Zero shared bits may be kept exactly zero. This is a regularized test, with no bound here on the block size needed for a specified rate gap.

A useful sufficient condition is the following. For every prior $`\pi`$ choose $`P_x(u),V_{uy}(z)`$ on a common bounded auxiliary alphabet, so that under $`\pi_xP_x(u)A_x(y)V_{uy}(z)`$ the report conditional on every positive-prior $x$ is $`B_x`$, and

```math
R\ge I(X;U\mid Y),\qquad R+S\ge I(X;U\mid Y)+I(Z;U\mid X). \qquad (4)
```

To prove sufficiency, send the empirical input distribution in $`O(\log n)`$ bits. For each such type use its kernels in product form on that type class, with $`Q_y=\Pr(U\in\cdot\mid Y=y)`$. For a fixed word of that type, the two log ratios in (2) are sums of independent terms with respective means $`nI(X;U\mid Y)`$ and $`nI(Z;U\mid X)`$. This uses $`U-X-Y`$ and the **averaged** report law $`D_{xu}`$. Conditional on the word, the variances are $`O(n\log^2(n+1))`$ uniformly. Indeed $`Q_y(u)\ge P_x(u)A_x(y)/n`$ on sampled cells and positive entries of $A,B$ have fixed lower bounds. Negative log tails are controlled by boundedness of $`v\log^2 v`$ on the unit interval, using the finite alphabet bound.

Allow $`n^{3/4}`$ extra bits on each test by adding $`2\lceil n^{3/4}\rceil+2`$ message bits and rounding. Choose $a$ as the nonnegative part of the rounded second threshold minus available seed bits. Both tests pass jointly with probability tending uniformly to one by Chebyshev. The untruncated marginal equals the target, so retained mass equals retained overlap. Apply (3) at each type, padding fields to the common maximum. This proves (4). Taking deterministic evaluation of the map in (1) uses $`I(Z;F\mid X)\le\log_2|\mathcal Z|`$, proving the asserted matching achievability there.

## A converse by adding an observation

For any prior $`\pi`$, choose **any** finite factorization $`X\to T\to Y`$ with prescribed $`Y\mid X=A`$. The analyst sees $T$ and Bob still sees only $Y$. A necessary condition for rates $`R,S`$ is the existence of auxiliaries and a decoder in the law

```math
\pi_x P(v\mid x)P(u\mid v)P(t\mid x)P(y\mid t)P(z\mid u,y), \qquad Z\mid X=B
```

on positive-prior inputs, satisfying

```math
\begin{aligned} G&=I(X;V\mid T)+I(T;U\mid Y),\\ R&\ge G,\\ R+S&\ge G+I(Z;V,T\mid X)-I(Y;T\mid X). \end{aligned}\qquad (5)
```

The auxiliaries may depend on the prior and factorization. Use $J$ for message plus seed again. Conditional independence and the chain rule give

```math
\begin{aligned} I(X^n;J\mid Y^n) &=I(X^n;J\mid T^n)+I(T^n;J\mid Y^n)\\ &\ge\sum_i[I(X_i;J,T_{-i}\mid T_i)+I(T_i;J,Y_{-i}\mid Y_i)]. \end{aligned}
```

Also $`b+s\ge I(X^n;J\mid Y^n)+I(Z^n;J\mid X^n)`$ by the entropy of $J$ and $`J-X^n-Y^n`$. By the report error, $`H(Z^n\mid X^n)=nH_B(Z\mid X)+o(n)`$ by finite-alphabet entropy continuity. To bound $`H(Z^n\mid X^n,J)`$, adjoining $`T^n`$ costs at most $`nI(Y;T\mid X)`$ by data processing. The remaining conditional entropy is at most $`\sum_i H(Z_i\mid X_i,J,T^n)`$. With a uniform independent coordinate $i$ take $`V=(i,J,T_{-i})`$ and $`U=(i,J,Y_{-i})`$. The actual other observations are generated from the other extensions by degradation independently of the current coordinate given $V$. This gives the displayed factorization and inequalities up to vanishing error.

For the limit, replace $U$ by a sampled response map as in (1). This preserves the conditional report law given $`X,V,T`$ and can only decrease the second summand of $G$. A bounded $V$ suffices by convex combination. For each value retain the joint vector of $`X,U`$ conditional on that value and the two conditional entropy contributions to $`H(X\mid V,T)`$ and $`H(Z\mid X,V,T)`$. Carathéodory gives at most $`|\mathcal X||\mathcal F|+2`$ values. Compactness yields (5). This step does not assert a common single-letter completion of the observation-report law across sites.

**Support test.** If a target letter is forbidden for some inputs, conditional independence of $X,Z$ given $`V,T`$ forces the conditional supports there to form an allowed rectangle. For instance, in the ternary exclusion experiment the two supports are disjoint. Take reveal probability $`r\le1/2`$, blank probability $`q=1-r`$ and uniform input. Use an extension that reveals at density $`t=2r`$, retaining half the reveals. Then

```math
G=(1-t)I(X;V)+(t-r)I(X;U),\qquad I(Y;T\mid X)=h(q)-t .
```

Both auxiliaries exclude a letter on an actual blank, so $`I(X;U),I(X;V)\ge d=\log_2(3/2)`$. Conditional on an extension blank, $`H(X\mid V)+H(Z\mid V,T=\mathrm{blank})\le1`$, with zero-weight terms omitted. Inside a reveal the report costs at most one bit given the input. Substitution gives $`R\ge qd`$ and $`R+S\ge qd+1-h(q)`$. These match the [biased construction](i20-coins-biased.md) at `b50bf1309`. For four labels and blank probability $`2/3`$, (4) with a uniform valid auxiliary, outputting it on blanks and using the two other valid letters uniformly on reveals, gives $`R\ge(2/3)\log_2(4/3)`$ and an additional $`1/3`$ in the sum budget as sufficient conditions. The [checked private converse](i20-check-private.md) at `5855c47fb` uses the compatibility of response laws **across** extension densities. We do not claim that optimizing (5) separately at each density reproduces that converse.

## Operational comparisons

Guessing the message gives an entrywise dominating decoder, with the message count as factor. For a prior and a unit-interval payoff $`f(x,z)`$, the supervisor's stronger conditional bound on any code's expected payoff is

```math
\mathbb E_Y\min\{1,2^b\max_z\mathbb E[f(X,z)\mid Y]\}.
```

Indeed at each observation and fixed independent seed and decoder coins there are at most $`2^b`$ possible reports. Bound a selected payoff by their sum and by one. Target expected payoff differs from actual by at most the row TV error. With fair ternary erasures, validity gives conditional best payoff $`(2/3)^K`$ at $K$ blanks. Its mean $`(5/6)^n`$ gives only $`\log_2(6/5)`$ per site through multiplication, whereas truncating before averaging recovers the correct $`d/2`$ by concentration.

This stronger bound can still be strict. For the [tagged example](i20-coins-conversion-tagged.md) with blank probability $`p\in(0,1/2)`$, a reveal with probability $`1/2`$ and an independently sampled valid letter otherwise, it predicts $`pd`$ using validity. Knowing which sites already supply a valid letter lets Alice attain that rate, so no conditional payoff bound of this form can impose a larger rate. Formula (1) instead costs $`pd+(1/2-p)/2`$, achieved even privately. A blank response map must exclude the true input, costing information also on sites where the observation alone could give a report. The cost tends to one quarter bit per site as $`p\downarrow0`$ while the conditional bound tends to zero. [VALUE](i20-value-conversion.md) studies preserving the observation margin in a dominated coupling. [TIMING](i20-timing-summary.md) uses common response maps for question batches. Those distinctions concern what the encoder sees and what answers must be jointly available.

## Scope and checks

The matching step adapts [Li and Anantharam, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5), as compared in [SYNTH](i20-synth.md) at `cc9df1bd1`. The retained-density estimate uses the second moment method of [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16). Neither imported estimate on its own supplies (2)–(3). [Graczyk, Lapidoth and Wigger, Corollary 2.3](https://doi.org/10.1093/imaiai/iaab021) studies a joint synthesis criterion. The difference matters already for the [fair mask](i20-coins.md). Priority remains open, including relative to work on [strong coordination with side information](https://research.tue.nl/en/publications/strong-coordination-with-side-information/).

[Lean](i20-coins-conversion.lean) checks `ReportConversion.cover`, `matchBudget` and `variance` using `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-conversion.py) checks 720 rational protocol rows, including 389 dropping small encoder atoms, 3,414 tail cells, 800 conditional exponential races and 500 clipping cases. The probability bounds, minimax, support reductions and rate proofs are handwritten and need independent review.

```sh
python3.13 -B metrics/information-dec20/i20-coins-conversion.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-conversion.lean)
```
