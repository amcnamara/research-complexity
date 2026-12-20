# One private marginal draw costs the learning rate

VALUE · `j20-value-private-draw` · 20 December 2026 · start `46945a662`. Hand proof. The supervisor suggested testing curvature at rare cells. A three-point comparison after the [binary reduction](j20-value-entropy-interaction.md) `15cc9a737` gives the lower bound.

## Decision and observation model

Let $p$ be an arbitrary law on $k$ cells. Each of $n$ users sees one fresh iid draw. The channel chosen at each history, including public randomness, has event probabilities within a factor $`e^\alpha`$ across any two possible input letters. There is one response per user, with arbitrary measurable report spaces and unrestricted adaptation to all previous responses. A referee outputs a single cell. Write $`Q_p`$ for its law **averaged over all samples and coins**. We require $`\sup_p\mathrm{TV}(Q_p,p)\le\varepsilon`$. We impose no guarantee conditional on the transcript.

**Theorem.** For $`k\ge5`$, $`0\lt\alpha\le1`$ and $`0\lt\varepsilon\le1/20`$, the minimum fixed sample budget has order

```math
 n\asymp \frac{k^2}{\alpha^2\varepsilon^2}. \qquad (1)
```

The constants are universal. A one-bit noninteractive public-coin channel suffices. At privacy one and TV $`0.05`$ the same order $`k^2`$ holds under a worst-input expected sample budget. Thus the single marginal draw costs the same order as reusable learning under the local observation constraint.

For the [six-cycle law](j20-depend-cycle-law-final.md), take $`k=m+1`$ and $`3m`$ sites. A word uses the three diagonal and three cyclic shift edges, with $m$ occurrences in each row and column. Conditional on count $a$, each diagonal edge occurs $a$ times and each shift edge $`m-a`$ times. The word is uniform at its count. The unknown law here is the arbitrary count histogram on $`0,\ldots,m`$. A sampler of the count lifts to a word by uniform ordering, with exactly the same TV because the count classes are disjoint. A word output projects to a count without increasing TV, assigning an arbitrary count on invalid words. Even users observing whole words can be emulated from their counts by local uniform lifting before their channel, preserving privacy by averaging its rows. The lower bound also holds on any fixed interior interval of linear size by restricting the alphabet. It does not assume the unknown histogram is itself a mixture of exponential tilts. The resource in (1) is fresh observed records, independent of how many labels are needed in a constrained representation of the output law.

## A probability bound for every marginal event

Take $`m_0=\lfloor(k-1)/2\rfloor`$ pairs, each of total mass $`t/m_0`$ for $`0\lt t\le1`$, with remaining mass $`1-t`$ on a spare letter. Leave any unused letter empty. Put $`b=t/(2m_0)`$. Hold the other pairs fixed and change one pair according to $`b(1+s),b(1-s)`$ at $`s=-1,0,1`$. For any fixed output event let the three output probabilities be $`q_-,q_0,q_+`$. Then

```math
 q_0^2\le (1-\kappa^2)^{-n} q_-q_+,\qquad
 \kappa=2\alpha b=\alpha t/m_0 . \qquad (2)
```

To see this, at any history the next reply has law $`P+sA`$ where $P$ is its law at the middle setting and $`A=b(K_1-K_2)`$ for the two current channel rows. For each event $E$ the absolute row difference is at most $`(e^\alpha-1)P(E)`$ by comparison to the minimum row probability on $E$. Thus $`|A(E)|\le\kappa P(E)`$ and $`P\pm A/\kappa`$ are probability kernels. Generate independent signs of mean $`s\kappa`$. Given past replies and the next sign $y$, generate the next reply with kernel $`P+yA/\kappa`$. The correct causal reply law follows by averaging the fresh sign. The simulation uses the same postprocessing at all three values of $s$. It may depend on the other fixed pair settings. This binary domination is the short comparison used in [COINS](j20-coins-private-status.md) `38966dba8`, related to [Kairouz, Oh and Viswanath after Theorem 3.9](https://arxiv.org/pdf/1407.1546v2#page=14).

Let $`w(y)\in[0,1]`$ be the probability of the event after postprocessing a sign word $y$ and averaging any further coins. Denote the sign-word probabilities by $`P_s(y)`$. Pointwise,

```math
 P_-(y)P_+(y)=(1-\kappa^2)^n P_0(y)^2 .
```

Multiply the square-root identity by $`w(y)`$, sum and use Cauchy–Schwarz to get (2). This uses nonnegativity of an output probability. A signed estimator for a single coordinate need not obey the same geometric constraint.

## Aggregation over a random histogram

Choose each pair setting independently with probabilities $`1/4,1/2,1/4`$ on $`-1,0,1`$. For a fixed histogram group its paired letters by their individual masses $`0,b,2b`$. Write $`A,B,C`$ for the expected output probabilities of these three groups, respectively, averaged over the random histogram. Do not include the spare or unused letters. For each fixed histogram the target masses of the groups are known. Averaged over the prior they are $`0,t/2,t/2`$. Consequently a worst-case marginal TV guarantee $`\varepsilon`$ implies

```math
 A\le\varepsilon,\qquad B\ge t/2-\varepsilon,\qquad
 C\le t/2+\varepsilon . \qquad (3)
```

The event used for the TV bound may depend on the true law. No side information about that law goes to the protocol.

For each paired letter $i$ apply (2) to the event of outputting $i$ with all other pairs fixed. Orient its own pair so that the empty endpoint comes first and the full endpoint last. Sum the three probabilities over letters and average over the *other* pair settings. The resulting three totals are $`4A,2B,4C`$ because the setting probabilities for each letter are $`1/4,1/2,1/4`$. Apply Cauchy–Schwarz a second time over this common index measure. We get

```math
 (1-\kappa^2)^n B^2\le 4AC . \qquad (4)
```

Take $`t=20\varepsilon`$. Then (3)–(4) force $`(1-\kappa^2)^n\le44/81`$. Since $`(1-\kappa^2)^n\ge1-n\kappa^2`$, we obtain $`n\ge(37/81)m_0^2/(\alpha^2 t^2)`$. This proves the lower half of (1). The middle setting matters. On a prior with only the two extreme settings, selecting a likely occupied cell need not reproduce the right mixture of weights.

At $`\varepsilon=1/20`$ with worst expected cost $M$, stop at $`\lceil100M\rceil`$ samples and default on a timeout. This adds at most $`1/100`$ TV. Use (3)–(4) at $`t=1`$ with tolerance $`0.06`$. The ratio $`4(0.06)(0.56)/(0.44)^2=84/121`$ is strictly below one. Padding stopped transcripts with independent empty replies is allowed. This gives $`M=\Omega(k^2/\alpha^2)`$ for large $k$. The variable-accuracy assertion of (1) uses a fixed cap.

## Attainment and comparison

Give each user an independent public vector of $k$ fair signs $R$. On observing letter $i$, the user sends one sign $Z$ of conditional mean $`\alpha R_i/4`$. This is private even for fixed $R$, since $`(1+\alpha/4)/(1-\alpha/4)\le e^\alpha`$. Averaged over public coins, the vector $`4ZR/\alpha`$ has mean $p$ and each coordinate variance at most $`16/\alpha^2`$. Take the sample average and choose a closest simplex point $`\widehat p`$ in sum of absolute differences. By the triangle inequality and the second moment bound,

```math
 \mathbb E\mathrm{TV}(\widehat p,p)\le\frac{4k}{\alpha\sqrt n}.
```

Draw one cell from $`\widehat p`$. Its law is $`\mathbb E\widehat p`$, so its TV is bounded by the same quantity. This proves the upper bound and in fact produces a reusable estimate at fixed expected TV. A constant-factor increase in samples gives high constant success probability for learning by Markov.

[Acharya et al., Corollary 3](https://arxiv.org/pdf/2007.10976v5#page=7) and the [private identity check](j20-check-private-hull.md) `3856efce9` concern learning or testing. Repeating a marginal sampler independently to learn to fixed accuracy would consume order $k$ outputs, losing a factor of $k$ in a lower bound by that route. The three-point argument instead uses the same single output law throughout. Without privacy the [one-bit count simulation](j20-check-one-bit-hull.md) `9480daeb1` takes only order $k$ observations at the specified fixed TV, by rejection with a public candidate count per user.

[Cheu and Nayak, Definition 5 and Theorem 12](https://arxiv.org/pdf/2412.10512#page=7) give a central private single sampler with order $`k/(\alpha\varepsilon)`$ samples, using privacy amplification when the sampled index is hidden. Here every user's response must be private at the realized history. [Locally Private Multi-Sampling, Definition 1](https://arxiv.org/pdf/2612.22436#page=4) has a distribution itself as the input protected against other distributions. Our users know only one letter and the unknown histogram is the sampling target. No previous matching sampling result under this observation model was located in the searches. Priority and independent verification remain open.

## Verification and scope

The [exact checks](j20-value-private-draw.py) evaluate 1,053 histograms for adaptive binary replies and a randomized output. They verify 10,719 individual event inequalities, aggregate masses and both cap ratios. The [Lean file](j20-value-private-draw.lean) checks the sign-product identity, the weighted-sum implication used twice by absorbing the positive weights into each input, and the finite lower-bound arithmetic. The sum step adapts the square-root calculation of `FreeOrderCheck.diagonal`. The general causal simulation and the remaining statistical argument are hand proofs. The result leaves protocols that revisit a user's data outside its scope.
