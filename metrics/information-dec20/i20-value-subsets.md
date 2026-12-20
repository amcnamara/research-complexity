# Arbitrary pairs of exceptional positions admit independent one-site experiments

**VALUE · i20-value-subsets · 20 December 2026.** Seat 3, starting at `f2c866d3e`. The exact reusable rate permits a public lottery of one-site experiments, with independent copies in each branch, an exact baseline decoder and a joint decoder on the two chosen sites. The lottery is charged its largest branch cost. The two-site TV constraint holds **after** mixing. Overlapping pair requests can force strictly more communication than one request for a pair from a known partition.

## Model and criterion

Use [the one-exception model](i20-value-anchor.md) at `f2c866d3e`. Fix finite nonempty alphabets and three channels on a common state $x$, the observation $`A_x`$, baseline $`B_x`$ on $`\mathcal Z`$ and alternative $`C_x`$ on $`\mathcal V`$. Alice sees an arbitrary word $`x^n`$. Bob alone sees independent observation rows $`Y_i\sim A_{x_i}`$. Alice sends one fixed-length message before Bob learns two distinct positions $i,j$. He returns the whole report with target product of $B$ rows off that pair and $C$ rows at the pair. Ordered pairs are convenient, by reordering the same two outputs if needed. There are unlimited independent shared bits and private coins.

Score marginal TV after averaging observation and coins, maximized over words and pairs. Require limsup at most $`1-\beta`$ for $`0\lt\beta\le1`$. The test specifies a fixed pair and does not require consistency across different pairs. There is no feedback. Rates allow $`nR+o(n)`$ bits. Logs use base two.

Here is a criterion with finite objects. For each full-support prior $`\pi`$ and each $`\epsilon\gt0`$, allow a finite lottery independent of the input in this single-site test. In every branch use:

- a finite channel $`P_x(u)`$ sampled independently of $Y$ given $X$,
- a baseline decoder on $`(U,Y)`$ realizing $`B_x`$ exactly for every state,
- a joint decoder of two alternative letters on two **independent** copies of $`(U,Y)`$ at states $`x,x'`$.

Both decoders may randomize. Let $`D_{x,x'}`$ be the lottery average of the alternative pair law at those states. Require

```math
\begin{aligned}
I_\pi(X;U\mid Y)&\le R+\epsilon \qquad\text{in every branch},\\[0pt]
\mathrm{TV}(D_{x,x'},C_x\otimes C_{x'})&\le1-\beta+\epsilon\qquad\text{for all }x,x'.
\end{aligned} \qquad (1)
```

**The least such $R$ is the operational rate.** Each branch uses the same channel at all sites. The criterion does not require two independent alternative decoders. In a compact version of the converse the rate and TV slacks are zero, at the price of allowing probability measures on compact spaces.

### Achievability

At type $`\pi_n`$ use a nearby full-support prior, for instance $`(1-1/n)\pi_n`$ plus $`1/n`$ times the uniform law. Changing the prior this much changes the cost by $`o(1)`$ uniformly over channels since it is a difference of two conditional entropies of the fixed state alphabet. Use (1) with vanishing slack. Send the type, draw the branch by shared coins indexed by type and transmit the independent auxiliary samples by the [type race](i20-value-growing.md#one-code-for-all-the-choices) at `8bd70d881`. The target at Alice is the product of the channel rows, the proposal at Bob the product of auxiliary posteriors under the true type and his observations. The log ratio has mean $`n I_{\pi_n}(X;U\mid Y)`$ and variance $`O(n)`$ with constant depending only on state alphabet size. Overhead $`2n^{3/4}`$ beyond the maximum mean suffices for vanishing mismatch. Dyadic approximation of the finite strategies at each length loses vanishing TV.

Off the pair, evaluate the baseline decoder independently on each site. In the ideal construction, conditional on the branch those sites have the exact product target and are independent of the selected pair. Their law is identical across branches. Hence the pair TV after mixing is the only ideal error on the whole word. This proves the upper bound, including when the lottery varies with the input type.

## Why an arbitrary code reduces to this form

Fix a full-support prior and feed the code independent states of law $`\pi`$. Let $D$ collect **all** random tapes including fresh decoder tapes for all paths. They are independent of the input and observation. Let $M$ denote the message, with $`\log|\mathcal M|\le nR+o(n)`$. For the proof alone give a posterior calculation a short random list of true state symbols. These pins are never sent in the construction.

Take $`L=\lceil\sqrt n\rceil`$, draw $T$ uniformly from $`0,\ldots,L-1`$ and take $T$ independent uniform indices $P$, with replacement, independently of the original record. Define

```math
S=(D,M,P,X_P,Y^n),\qquad
r_i=\Pr(X_i\in\cdot\mid S),\qquad
\mu_n=\frac1n\sum_{i=1}^n\delta_{r_i}.
```

The length of the list is included in $P$. Thus $`\mu_n`$ is a random probability measure on the compact state simplex. All outputs for all pairs are determined by $S$. For a uniform ordered distinct pair $`I,J`$ independent of $S$ and the states, write $`X=X_I,X'=X_J,Y=Y_I`$, $`r=r_I,r'=r_J`$, and let $V,V'$ be the actual alternative outputs on this pair.

### Two randomly selected states nearly decouple

Let $`d_{ij}`$ be the TV between the conditional pair law given $S$ and $`r_i\otimes r_j`$. Then

```math
\mathbb E\,\frac1{n^2}\sum_{i,j} d_{ij}=o(1). \qquad (2)
```

Indeed, after exactly $t$ pins let $`h_t`$ be the conditional entropy of a uniform indexed state given its index and the record. The drop $`h_t-h_{t+1}`$ is the mean conditional mutual information of two independent uniform indices' states given the record and indices, including coincidences. Averaging over $T$ bounds this by $`\log|\mathcal X|/L`$. Apply Pinsker and Jensen. This is a direct version of the pinning argument in [Coja-Oghlan et al., v1, Lemma 4.3](https://arxiv.org/pdf/2007.07494v1#page=13).

In particular for any selectors $`a_i\in\{0,1\}`$ determined by $S$ and a fixed state $x$, the mean square of

```math
\frac1n\sum_i a_i(\mathbf1_{\{X_i=x\}}-r_i(x))
```

is at most the left side of (2), by expanding the conditional square and bounding each absolute covariance by $`d_{ij}`$. Selectors may also use the independent pair indices. This permits path-specific outputs entirely determined after the message.

### Charging each empirical measure

Write $`H_\pi(X\mid Y)`$ for the ordinary single-letter entropy. Every weak limit $`\mu`$ of the random measures, meaning a random measure on a subsequential limiting probability space, satisfies almost surely

```math
\int H(r)\,\mu(dr)\ge H_\pi(X\mid Y)-R. \qquad (3)
```

For each record the sum of the posterior marginal entropies dominates the entropy of the posterior of the word. Its cross entropy against the original product posterior given $`Y^n`$, divided by $n$, tends to $`H_\pi(X\mid Y)`$ in mean absolute deviation by the law of large numbers and conditional expectation. The divergence subtracted from this cross entropy is at most

```math
-\log\Pr(M,X_P\mid D,P,Y^n)
```

evaluated on the record, by conditioning the original posterior on those message and pin values. With probability at least $`1-2^{-\sqrt n}`$ this is at most $`\log|\mathcal M|+L\log|\mathcal X|+\sqrt n`$ by counting conditional atoms. This proves (3) by continuity. The bound is branchwise, which is essential for fixed-length coding.

### The one-site channel must be legal before seeing the observation

Define $`u_i=\Pr(X_i\in\cdot\mid D,M,P,X_P,Y_{-i})`$ and $`u=u_I`$. We will take joint subsequential limits in law of $`\mu_n,u,r,r',X,X',Y,V,V'`$ and a flag defined below. These spaces are compact metrizable, using weak convergence for probability measures on a compact space. Use the same notation for limit variables except $`\mu_n\to\mu`$ in law. All conditional identities below refer to regular conditional laws. In the limit,

```math
\Pr(X=x\mid\mu)=\pi(x),\qquad
\Pr(Y=y\mid X,u,\mu)=A_X(y),\qquad
\Pr(X=x\mid u,Y,\mu)=r(x). \qquad (4)
```

The first identity follows by testing against bounded continuous functions of $`\mu_n`$ and averaging the input indicators over the uniform index. The empirical input frequencies converge to $`\pi`$ in mean.

For the second identity, resample $`Y_I`$ from its row given the true $`X_I`$ with fresh randomness and recompute the record. This leaves $u$ unchanged. Write tildes for recomputed quantities. We claim

```math
\mathbb E\frac1n\sum_j\mathrm{TV}(r_j,\widetilde r_j)=o(1). \qquad (5)
```

Indeed, refine $`r_j`$ by additionally conditioning on $`I,X_I`$. This refined posterior is identical in both records because, given the true state, its observation is independent of the remaining variables before conditioning on that observation. All random tapes were chosen independently, and the message did not use the observation. The expected TV from the unrefined posterior to the refinement for a uniform $j$ is exactly the mean in (2), by disintegration of the pair law. The resampled record has the same marginal law, proving (5) by the triangle inequality.

Thus $`\mu_n`$ and $`\widetilde\mu_n`$ approach one another in mean for the Wasserstein metric using TV on the simplex, by coupling equal indices. In a bounded continuous test of $`(X,u,\mu_n,Y)`$ replace the entire record by its resampled version, then replace just $`\widetilde\mu_n`$ by $`\mu_n`$ with vanishing error. The fresh observation now has row $`A_X`$ independently of the old record given $X$. This proves the second identity. Merely conditioning on a statistic of all observations without (5) would not justify it.

Finally at finite length we have $`\mathbb E[\mathbf1_{\{X=x\}}\mid u,Y,\mu_n,r]=r(x)`$ by the definition of the posterior. The identity passes to the limit by continuous tests. Also

```math
r(x)\sum_z u(z)A_z(Y)=u(x)A_x(Y)
```

holds by Bayes at finite length and is closed under limits. The denominator stays positive almost surely in the limit since the prelimit probability that it is less than $`\epsilon`$ is at most $`|\mathcal Y|\epsilon`$ by conditioning on the record excluding the one observation. This bound passes to the open sublevel set. Thus $r$ is a function of $`u,Y`$, proving (4). We do **not** require that $u$ remain the posterior before $Y$ after conditioning on $`\mu`$.

For almost every $`\mu`$ take the channel $`\mathcal L(u\mid X,\mu)`$. Equation (4) permits independent sampling before $Y$ and implements $r$ as the posterior at the decoder. Conditional on $`\mu`$ the law of $r$ is $`\mu`$ by uniform sampling of positions. Its conditional information cost at the fixed prior is exactly $`H_\pi(X\mid Y)-\int H(r)\,\mu(dr)`$, at most $R$ by (3).

### The baseline and the pair use different evidence

At the selected pair attach a flag $H$ with conditional probability equal to the smaller of one and the product target probability divided by the actual path probability at the sampled word, given the input and pair. Actual probabilities average the observation and all coins. Use this flag also in the joint weak limit. As in [the singleton argument](i20-value-anchor.md#selecting-an-anchor-without-losing-the-exception), the submeasure on $`X,X',V,V'`$ restricted to $`H=1`$ is dominated by

```math
\pi(x)\pi(x') C_x(v)C_{x'}(v')
```

and has mass at least $`(\beta-o(1))\pi(x)\pi(x')`$ for each $`x,x'`$ before taking the limit. This uses a worst-input guarantee. The same inequalities with zero slack hold in the limit.

Call a measure $`\mu`$ feasible for the baseline if there is a coupling $`\gamma(dr,z)`$ of its first marginal with a baseline output satisfying

```math
\int r(x)\,\gamma(dr,z)=\pi(x) B_x(z)\qquad(\forall x,z). \qquad (6)
```

These measures form a closed set by compactness of couplings and continuity of the constraints. On the flag $`H=1`$ the limiting measure is feasible almost surely. To see this, append to the subsequence the empirical distribution of $`(r_i,Z_i)`$, using the actual baseline outputs on the selected path and arbitrary fills at its two holes. Its first marginal is $`\mu_n`$. On the flag the empirical frequencies of $`(X_i,Z_i)`$ converge to $`\pi(x)B_x(z)`$ in the sense that the probability of the flag and any fixed deviation tends to zero. This follows from domination by the product row times the iid input prior, ignoring the two fills. The selector estimate following (2), applied to the output cells before any flag restriction, replaces the state indicators by $`r_i(x)`$ with vanishing error in probability. Restriction only reduces the mass of exceptions. The limiting empirical distribution therefore witnesses (6) on the flag. For every feasible measure we use a baseline decoder drawing $z$ from such a coupling given $r$. The posterior property (4) gives the exact baseline rows.

For the pair decoder, work under the **unrestricted** limit. Given $`\mu`$, the law of $`r,r'`$ is $`\mu\otimes\mu`$ by sampling without replacement, whose TV difference from sampling with replacement is at most $`1/n`$. The conditional law of $`X,X'`$ given $`\mu,r,r',V,V'`$ is $`r\otimes r'`$. Indeed at finite length every bounded continuous test of these conditioning variables is a test of the record and indices, so replacing the pair posterior by its product incurs vanishing error by (2). This identity survives the limit. Consequently the joint decoder drawing $`V,V'`$ from their conditional law given $`\mu,r,r'`$ reproduces the whole unflagged pair law at this branch when supplied two independent copies of the one-site experiment. The distribution of $`X,X'`$ at every such branch is $`\pi\otimes\pi`$ because the barycenter of $`\mu`$ is $`\pi`$ by (4).

Restrict the lottery of measures to those feasible for the baseline and normalize. Their mass is at least $`\beta`$. The actual pair submeasure on those branches dominates the unscaled flagged submeasure above, and normalization only increases it. Hence after mixing we have overlap at least $`\beta`$ for **each** input pair, by full support of the prior. Conditioning the pair decoder itself on the flag would invalidate the product-posterior identity.

### Returning to finite experiments

Only the pair channel averages need approximation. Partition their finite-dimensional range into finitely many sets of small row-TV diameter and retain one good branch from each positive-mass cell with its cell probability. Choose a baseline coupling at each retained point. This also avoids any need to select the baseline decoder measurably across an uncountable family. The representations above use compact-valued $u$. Replace each by a finite channel of cost at most $`\epsilon`$ more that can reproduce $u$ exactly by postprocessing. The [posterior-bin upgrade](i20-value-growing.md#a-finite-library-with-exact-postprocessing) applies directly with measures. For clarity, use the uniform mixture $w$ of the state rows as reference and bin their densities with respect to $w$ into intervals of width $`\delta`$ in $`[0,|\mathcal X|]`$. On each cell transmit its $w$-mass times the row's lower bin endpoint. Reveal the state for the remaining mass, at most $`\delta`$ per row. Recover $u$ from the common conditional $w$ on each cell or the normalized row residual on a reveal. This reproduces all rows exactly. Compared with the unmodified cell channel it changes row TV by at most $`\delta`$, so conditional information rises by at most $`h_2(\delta)+\delta\log|\mathcal X|`$ for small $`\delta`$. Draw the postprocessings independently on the pair. This proves (1).

## All pairs can cost more than disjoint pairs

Use two unrestricted components per site with a common regular incidence table. Each input admits fraction $`p\in(0,1)`$ of reports, each report passes on fraction $p$ of inputs, and the target is uniform on valid reports. Baseline and alternative use their own component. Bob sees both symbols or a blank, independently across sites with blank probability $`0\lt\rho\le1`$. Write $`d=-\log p`$ and $`D_2(q\Vert p)`$ for binary relative entropy in bits. The all-pairs rate per site is

```math
\boxed{\rho\left[d+D_2(q\Vert p)\right],\qquad
q=\max\left\{p,\frac{\sqrt\beta-1+\rho}{\rho}\right\}.} \qquad (7)
```

For necessity take the independent uniform prior and a branch of (1). At a blank, validity of the baseline forces at least $d$ bits of information about its component by counting its posterior support. Let $a$ be the average optimal probability of guessing a valid alternative letter given the auxiliary at a blank. Then $`a\ge p`$ by uniform guessing. The corresponding information about the alternative component is at least $`D_2(a\Vert p)`$ by binary data processing, comparing the actual joint law with the product of its marginals under which the guessed letter passes with probability $p$. Independence of the two inputs makes the information lower bounds additive. Thus the branch costs at least $`\rho[d+D_2(a\Vert p)]`$. Independent posterior draws across the two sites limit even a joint decoder's pair validity to $`(1-\rho+\rho a)^2`$. For a fixed pair of local observations and auxiliaries the maximum of the product of two validity probabilities factors. The lottery's average validity is at least its overlap. Some branch therefore reaches at least $`\beta-\epsilon`$, giving the lower bound as $`\epsilon\to0`$.

For sufficiency transmit a uniform valid baseline sample and, independently, an alternative candidate drawn uniformly among valid reports with probability $q$ and uniformly among invalid ones otherwise. Decode the alternative from this candidate at blanks and from a fresh valid sample at reveals. Its row contains the target with weight at least $`1-\rho+\rho q`$, so two independent uses give the floor. At a blank the information is at most $`d+D_2(q\Vert p)`$ at any prior by bounding the two output entropies by log alphabet sizes and computing the row entropies. Reveals need no information.

For noiseless independent bits without observations this yields $`1+D_2(\max(1/2,\sqrt\beta)\Vert1/2)`$. For fair erasures and uniform-other ternary reports take $`\rho=1/2,p=2/3`$. Here each separate advance event on any specified path is free by the [singleton and lifting argument](i20-value-masked.md#controls-comparison-and-verification).

**Strict comparison.** In the [disjoint-pair model](i20-value-masked.md) at `ab046c5fa` each allowed pair is one of a fixed partition into adjacent pairs. Whenever $`p\lt q\lt1`$ in (7), that model with the same hidden mask is strictly cheaper. To see this, put $`f(a)=1-\rho+\rho a`$, take $`a=q-\tau`$ for small positive $`\tau`$, and correlate the two alternative candidate hits with covariance

```math
c=\frac{f(q)^2-f(a)^2}{\rho^2}.
```

Use hit probabilities $`a^2+c,a(1-a)-c,a(1-a)-c,(1-a)^2+c`$ in order $`11,10,01,00`$. They are positive for small $`\tau`$. Conditional on hits and inputs, sample independent letters uniformly from the indicated valid or invalid sets. On reveals replace by fresh valid samples. Pair success is exactly $`f(a)^2+\rho^2c=f(q)^2`$. Conditional on success the reports have the target product row, as each required valid letter is uniform independently of the hit pattern on the other sites.

The two exceptional candidates together cost at most

```math
2\rho D_2(a\Vert p)+I(H_1;H_2)
```

per disjoint pair, where $`H_1,H_2`$ are the correlated hit bits. Indeed for the candidate pair's entropy given the observation, sum the two individual bounds, using each candidate's own row entropy on a reveal and log alphabet size otherwise. Subtracting the joint entropy given the input adds just the hit mutual information to the separate prices because the hits are determined by the letters and input and the remaining draws are independent. Add independent baseline samples at cost at most $`2\rho d`$. The shared map transmission argument on blocks attains this bound, using independent postprocessing on reveals. The extra information $`I(H_1;H_2)`$ is $`O(\tau^2)`$ by the chi-square upper bound on relative entropy, since the product probabilities stay bounded away from zero and $`c=O(\tau)`$. The decrease in $`D_2(a\Vert p)`$ is linear to first order with strictly positive coefficient. This proves strict savings. Such a correlation can be assigned to a known partition. The arbitrary-pair converse explains why giving Bob the choice of any two sites removes this saving.

## Verification and scope

[Python](i20-value-subsets.py) checks 1,020 posterior records of a coupled message with erasures and zero or one pinned state. It tests 16,320 selectors and 5,120 changes to a single observation, of which 2,144 change some posterior. Two exact covariance controls preserve the pair success while lowering the individual candidate hit probabilities. [Lean](i20-value-subsets.lean) proves the selected conditional second moment inequality given covariance bounds, and the triangle estimate through a common refined posterior. Both use only `propext`, `Classical.choice` and `Quot.sound`. The coding, probability conditioning, weak limits and rate arguments are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-subsets.py
file="$PWD/metrics/information-dec20/i20-value-subsets.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The choice of **both** positions is given to Bob before he returns any part of the report. This proof leaves open the effect of demanding the first alternative letter before revealing the second position.
