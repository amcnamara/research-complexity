# Order-one hidden replacements can make a single draw cost as much as learning

VALUE · `j20-value-rare-corruption` · 21 December 2026 UTC · start `27984d79c`

**Both tasks cost $`\Theta(n)`$ aligned records at replacement probability $`100/n`$.** A sampler may choose a site after inspecting even the most atypical counts across the full dataset. A pointwise posterior bound still applies. The overlap of distinct output laws at one site tends to zero, yet one marginal draw loses the clean-sample advantage.

## Experiment and scope

The clean law $`P=\bigotimes_{i=1}^n p_i`$ has arbitrary site probabilities on the even triples $`E=\{000,011,101,110\}`$. Each record is an independent clean word with each letter independently replaced, with known probability $`\eta`$, by a uniform letter from $E$. The new letter may equal the old one. Positions stay aligned and no replacement flag is available. Use $`s=4`$ for this experiment. The same proof includes $`s=8`$ if replacement is instead uniform among all raw triples, including odd triples. This is a replacement decision per site, with no bitwise corruption inside a retained letter.

Count a deterministic cap $m$ on records. Coins and computation are free. The sampler's whole-word **marginal** TV to $P$ must be at most $`1/8`$ separately for every $P$, averaging records and coins. The learner may return any reusable law and must achieve whole-word TV at most $`1/8`$ with probability at least $`2/3`$ for every $P$. For both definitions the minimax record count is

```math
 \Theta(n^2\eta)\qquad\text{uniformly for}\quad 100/n\le\eta\le1/2 .
 \qquad (1)
```

For comparison, at $`\eta=o(1/n)`$ one record suffices for a draw by coupling to its clean version, with TV at most $`n\eta`$. Zero records fail on point masses. Learning still costs $`\Theta(n)`$ there by the clean lower bound and the upper estimate below. Thus vanishing one-site overlap alone does not specify the relative cost. We do not determine the smallest constant giving a linear sampling cost at the scale $`1/n`$.

## Lower bound for even one draw

I knew the [positive sensor lower](j20-synth-product-sensors.md) `51cde9c90` and [support classification](j20-value-sensor-support.md) `4a5e8a880` before predicting that rare true letters could obstruct a marginal sampler. Their likelihood constants need not stay bounded here. The new test was to make the *noisy rare probabilities* geometric, so selecting very large counts cannot break the comparison.

Fix a rare letter $b$ of $E$ and put

```math
 q=\eta/s,\qquad u=1-\eta+4q,\qquad d=20/(sn).
```

The sensor keeps total probability $u$ on legal letters. Take independent indices $`\theta_i`$ with prior weights $`15,4,1`$ for $`0,1,2`$. Use clean rare probabilities

```math
 p_0=0,\qquad p_1=\frac d{1-\eta},\qquad
 p_2=\frac{2d+d^2/q}{1-\eta},
```

splitting the remaining mass uniformly on the three other legal letters. These are valid since $`n\ge200`$, $`1-\eta\ge1/2`$ and $`d/q\le1/5`$. The noisy probabilities of $b$ are $`q,q+d,q+2d+d^2/q`$. For the specified $`100/n`$ four-letter experiment they are exactly $`25/n,30/n,36/n`$.

For each possible sensor output take its probability under index zero times that under index two, divided by the squared probability under index one. The ratio is one on $b$ and on every odd output. For each other legal output it is

```math
 \frac{(u-q)(u-q-2d-d^2/q)}{(u-q-d)^2}
 =1-\frac{u d^2}{q(u-q-d)^2}
 \ge 1-\frac{400}{n^2\eta},
 \qquad (2)
```

using $`u-q-d\ge1/2`$ and $`d^2/q\le100/(n^2\eta)`$. Thus if $`m\le n^2\eta/2000`$, every site history has likelihoods satisfying $`L_0 L_2\ge (4/5)L_1^2`$, by multiplication and Bernoulli's inequality. Consequently

```math
 \Pr(\theta_i=1\mid\text{all observations and coins})
 =\frac{4L_1}{15L_0+4L_1+L_2}\le\frac38 ,
 \qquad (3)
```

since $`15L_0+L_2\ge2\sqrt{12}L_1`$. The independent prior and site observations give the same posterior as for one site. A variable-length rule can be supplied the entire cap and ignore its unused records. This is a uniform statement about all histories, so it applies to a site chosen after reading them.

For fixed hidden indices score a proposed word zero if it has no $b$. Otherwise at the first appearance $I$ of $b$ use $`1_{\{\theta_I=1\}}-3/8`$. By (3) the prior average for any sampler is nonpositive. A clean draw under the prior has independent rare indicators with mean $`p_*=(4p_1+p_2)/20`$. We have $`np_*\ge3/4`$ even for $`s=8`$, so the probability of at least one occurrence is at least $`1-e^{-3/4}\gt1/2`$. Given the first occurrence, the middle-index probability there is $`4p_1/(4p_1+p_2)\ge20/31`$. For each fixed parameter the score lies in an interval of width one, hence the worst marginal TV is at least the prior-averaged gap,

```math
 \frac12\left(\frac{20}{31}-\frac38\right)=\frac{67}{496}\gt\frac18.
 \qquad (4)
```

## Separate learning lower bound

The sampler gap in (4) alone need not exclude a learner with a failure allowance. Instead take independently at each site clean rare probability zero or $`4/n`$ with equal prior, all remaining mass on a single other legal letter. For one sensor output the two laws differ by $`a=4(1-\eta)/n`$ transferred from the ordinary letter to the rare one. Their KL divergence in the direction from positive to zero rare probability is bounded by the chi-square divergence

```math
 a^2\left(\frac1q+\frac1{1-\eta+q}\right)\le \frac{256}{n^2\eta}.
```

For $`m\le n^2\eta/4096`$ the two possible data laws at one site have TV less than $`1/4`$ by additivity of divergence and Pinsker. Let $x,y$ denote their densities. Draw two independent parameter vectors from the posterior given the records. The unconditional probability of a zero in the first and a positive rare probability in the second at one site is

```math
 \int\frac{xy}{2(x+y)}\ge \frac14\int\min(x,y)\ge\frac3{16}.
```

These oriented discrepancies are independent across sites after averaging the data. With probability tending to one at least $`n/8`$ occur. The two products then have TV at least $`1-(1-4/n)^{n/8}\ge1-e^{-1/2}\gt1/4`$, using the event of any rare letter on those sites. Given data and learner coins, the probability of success against both posterior draws is the square of the conditional probability against one. Its expectation would be at least $`4/9`$ by Jensen under the required guarantee. This contradicts the distance bound by the triangle inequality, including for learners returning dependent laws.

## A common upper bound

At a legal coordinate of one site with true mass $p$, observed mass $`z=(1-\eta)p+q`$ and empirical frequency $`\hat z`$, put $`v=\max(0,(\hat z-q)/(1-\eta))`$. For $`0\le\eta\le1/2`$, clipping gives $`\mathbb E(v-p)^2\le4z/m`$. If $`p\ge q`$ and $`p\gt0`$, divide by $p$ to bound the expected squared square-root difference by $`8/m`$. For $`p\lt q`$ use instead

```math
 \mathbb E(\sqrt v-\sqrt p)^2\le\mathbb E|v-p|
 \le\sqrt{8q/m}\le\sqrt{2\eta/m}.
```

When $`p=q=0`$ the error vanishes. Normalize the four clipped entries of a site, using a fixed probability row if all entries vanish. In square-root coordinates this chooses a nearest nonnegative unit vector, increasing distance to the truth by at most a factor two. Form the product of the normalized rows. Squared square-root distances subadd under products by multiplication of affinities and bound squared TV by Cauchy–Schwarz. Therefore

```math
 \mathbb E\,\mathrm{TV}(\widehat P,P)^2
 \le 16n\left(8/m+\sqrt{2\eta/m}\right).
 \qquad (5)
```

At $`m\ge C(n+n^2\eta)`$ choose an absolute constant $C$ making this at most $`1/192`$. Markov gives the learning guarantee, and a draw from the estimate has marginal TV at most $`1/\sqrt{192}`$ by convexity and Cauchy–Schwarz.

## Comparison and checks

[Raskhodnikova, Sivakumar, Smith and Swanberg, Theorem 5.1](https://arxiv.org/pdf/2211.08193#page=22) gives a centrally private sampler on clean product Bernoulli data. In (1) only the specified noisy records are accessible and there is no privacy condition on the output. The geometric likelihood choice gives a lower bound for any postprocessing in this observation model. The archive and literature screen for sampling correctors, randomized response and noisy product sampling located no direct statement of this comparison. This addresses access to a product law in the even-triple model. It does not price a latent representation. Priority and independent verification are open.

[Python](j20-value-rare-corruption.py) checks 16911 exact likelihood cases, including histories made entirely of rare or flagged outputs, and 105 inverse-moment controls. [Lean](j20-value-rare-corruption.lean) verifies the two likelihood identities, posterior inequality, score gap and posterior orientation bound at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Use `python3.13 -B metrics/information-dec20b/j20-value-rare-corruption.py` and Lean 4.19 with pinned Mathlib, `--trust=0 -DwarningAsError=true`. The statistical arguments are hand proofs.
