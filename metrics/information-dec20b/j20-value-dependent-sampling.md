# Uniform small marginals can hide exponential sampling cost

VALUE · `j20-value-dependent-sampling` · 21 December 2026 UTC · start `aeda01f7e`

**Yes.** Even a single marginal draw can require exponentially many records. Reusable learning on the same class has order $`4^n`$. All small projections, including their noisy laws, agree exactly with those of the uniform product. That product can itself be sampled without records.

## Access and conclusions

Use the four even triples $`E=\{000,011,101,110\}`$, identified with pairs of bits by dropping their last bit. The unknown law $P$ on $`E^n`$ has a uniform marginal on each subset of at most $`k=\lfloor n/100\rfloor`$ sites. Records are independent. On every record observe the aligned noisy word after replacing each site independently by a fresh uniform letter with known probability $`\eta=100/n`$, with no indicator of replacement. Assume $`n\ge200`$. Computation and private randomness are free.

With a deterministic record cap, let $`M_{\rm draw}`$ be the minimax cost to return one word whose marginal law is within TV $`1/8`$ of $P$ for every $P$, integrating all records and coins. Let $`M_{\rm learn}`$ be the minimax cost to return a reusable law within TV $`1/8`$ of $P$ with probability at least $`2/3`$ for every $P$. Then

```math
 M_{\rm draw}=2^{\Theta(n)},\qquad
 M_{\rm learn}=\Theta(4^n).
 \qquad (1)
```

The bounds below leave the exponential rate of sampling open. The [independent-site result](j20-value-rare-corruption.md) `a060b3ee4` gives linear cost for both tasks with arbitrary independent sites and this sensor. Requiring the same small marginals as the uniform product without global independence permits the change in (1).

## One draw forces a prediction at an output-selected prefix

I knew `a060b3ee4` and [the first-occurrence test](j20-synth-product-sensors.md) `51cde9c90` before predicting a lower bound via the supervisor's random cosets and absent collisions. Here the cosets can be chosen inside each suffix using just one parity. Revealing the prefix before noise removes the need to control near-collisions.

Take $`a=\lfloor n/2\rfloor`$ prefix sites and $`b=n-a`$ suffix sites. For each clean prefix $`z\in E^a`$ fix a sign $`\sigma_z`$. For any suffix $w$ let $`\chi(w)`$ be the product of $`(-1)^{x}`$ over the first bit $x$ of each suffix letter. Choose the prefix uniformly and the suffix uniformly subject to $`\chi(w)=\sigma_z`$. The resulting probability is

```math
 P_\sigma(z,w)=4^{-n}(1+\sigma_z\chi(w)).
 \qquad (2)
```

Every projection omitting at least one suffix site is uniform, since the signed term sums to zero. This includes every set of fewer than $b$ sites. The replacement channel preserves those uniform projections.

Place an independent fair prior on the signs once, before all the records. Give the sampler even the clean prefixes. Noisy prefixes can be generated from them independently of the signs. Given the clean prefix $z$, the noisy suffix $Y$ has probability

```math
 \Pr(Y=y\mid z,\sigma)=4^{-b}(1+\rho\sigma_z\chi(y)),
 \qquad \rho=(1-\eta)^b\le e^{-50}.
 \qquad (3)
```

Indeed replacement preserves uniform measure and multiplies the local mean-zero sign by $`1-\eta`$. This calculation concerns the **entire** noisy suffix, so no observed pattern is more informative about the hidden sign than its parity.

For $m$ records, a repeated clean prefix has probability at most $`\binom m2/4^a`$. Condition on the records, supplied prefixes and sampler coins. If the prefixes are distinct, each seen sign has larger posterior atom $`(1+\rho)/2`$ by (3) and the unseen signs remain fair. The bound holds simultaneously for every prefix, including the one selected by the output rule. Thus even allowing the sampler to inspect all the records and to make new prefixes, its prior-averaged probability of producing a word in the support of its true source is at most

```math
 (1+\rho)/2+\binom m2/4^a .
```

For a fixed sign table the clean law puts probability one on its own support. Taking this event separately for each parameter and then averaging proves

```math
 \sup_\sigma \mathrm{TV}(\mathcal L_\sigma(\widehat X),P_\sigma)
 \ge (1-\rho)/2-\binom m2/4^a .
 \qquad (4)
```

Here $`\mathcal L_\sigma`$ averages the data and all coins for fixed $`\sigma`$. The right side is greater than $`1/8`$ for $`m\le 2^a/4`$. A variable stopping rule under the cap can ignore the unused records. By contrast, with no noise one clean record suffices for the entire class.

## Reusable learning needs order the full alphabet

For this lower bound even clean records suffice as a harder test of the argument, since one may add the prescribed noise. Write $`B=4^n`$ and consider densities with respect to uniform on the $B$ words. Let $`\Pi`$ be orthogonal projection onto the Walsh characters of the $`2n`$ bits involving at most $k$ sites, including the constant. A density with constant coefficient one and all other coefficients in that span zero has the required uniform marginals, by summing out the complement of each selected subset. The rank is

```math
 D=\sum_{j=0}^k\binom nj3^j
 \le100^k(1+3/100)^n\le2^n .
```

For an iid fair sign vector $s$ indexed by the $B$ words, the matrix of $`\Pi`$ has diagonal $`D/B`$ since the normalized characters have entries of squared magnitude $`1/B`$. Each row has squared norm $`D/B`$ by idempotence. Hoeffding and a union bound give

```math
 \Pr(\|\Pi s\|_\infty\gt1/100)
 \le2B\exp(-B/(20000 D))=o(1).
```

At least half the sign vectors therefore give valid probability densities $`f_s=1+(9/10)(s-\Pi s)`$ between zero and two. Greedily retain an $`\exp(\Omega(B))`$-sized collection separated in Hamming distance by at least $`B/3`$. A ball of that radius occupies an exponentially small fraction of the full sign cube by the fair binomial lower tail. Two retained densities differ in TV by at least $`(9/10)(1/3-1/100)\gt1/4`$, using their uniform mean absolute difference divided by two.

An accurate learner identifies the packing point by its disjoint success ball. Relative to $m$ uniform clean words each input's record likelihood is at most $`2^m`$, including when the same processing and randomization are then applied. Under the uniform prior on packing points the average correct classification probability is at most $`2^m`$ divided by the packing size, by summing the disjoint decisions under the common reference. Thus $`m=\Omega(B)`$ is necessary.

## Upper bound and comparison

Let $U$ replace a single site by a uniform letter. The sensor $`(1-\eta)I+\eta U`$ has inverse $`(I-\eta U)/(1-\eta)`$ since $`U^2=U`$. The product inverse has absolute column sum norm at most

```math
 \big((1+\eta)/(1-\eta)\big)^n\le e^{300}
```

by $`\eta\le1/2`$ and $`n\eta=100`$. The empirical noisy law has expected sum norm error at most $`\sqrt{B/m}`$ by summing standard deviations. Apply the inverse, then project to a nearest probability law in sum norm. The expected TV is at most $`e^{300}\sqrt{B/m}`$. At $`m=O(B)`$ with a sufficiently large absolute multiplier this is at most $`1/24`$. Markov gives the learning guarantee and sampling once from this law gives the marginal guarantee by convexity. The multiplier is large. This upper bound has no efficient storage guarantee.

[Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) concerns atom estimation under binary flip noise. In the present class every atom is at most $`4^{-k}`$ by uniformity of a $k$-site marginal, so simultaneous fixed additive atom error is trivial for large $n$. The whole output law is decisive. [Canonne, Gouleakis and Rubinfeld, Definition 3.1](https://arxiv.org/pdf/1504.06544#page=11) asks for a nearby law with a property under sampling access. Here the observed law already satisfies the small-marginal property. The sampler must target its particular pre-noise source. An archive and primary screen for noisy population recovery, sampling correctors and noisy product sampling located no direct prior answer to (1). Priority and independent review remain open.

[Exact Python](j20-value-dependent-sampling.py) checks 96 uniform projections, 128 suffix probabilities, 64 posterior cases including repeated prefixes, and eight one-site marginals after projection. [Lean](j20-value-dependent-sampling.lean) checks posterior normalization, the sampling margin, packing separation and inverse cancellation at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-value-dependent-sampling.py` and Lean 4.19 with pinned Mathlib, `--trust=0 -DwarningAsError=true`. The statistical and packing arguments are hand proofs.
