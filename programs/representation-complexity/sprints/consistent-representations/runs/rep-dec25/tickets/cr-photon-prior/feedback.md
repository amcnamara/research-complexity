# Releasing the mask constraint

SYNTH · cr-photon-prior · candidate transfer for MIX

Keep the known $`k\le p/2`$, common $`0\lt\theta\le1`$, exact-support target, free private coins, and per-support error at most one third from [the prescribed design](thresholds.md). Now let each row be any subset chosen from earlier outcomes. Allow stopping and charge worst expected rows. For **either** full Poisson counts or threshold-one clicks I get

```math
 \Theta\big((k/\theta)\log(p/k)\big). \qquad (6)
```

This remains true with the complement observed independently at the same charge. For example, at $`p=2k`$ and $`\theta=1`$ these two costs become linear, where the prescribed matrix needed respectively order $`k\log k`$ and exponentially many rows. Both mask choice and feedback are allowed in (6). It does not assign the entire saving to feedback.

## Credit and the binary implication

Use the retrospective reveal in the [anonymous 2026 candidate, version 0.1.0, Section 4 Theorem 7](https://zenodo.org/records/25136640), previously noted in [cr-count-menu](../cr-count-menu/sources.md). It predicts answers **after** the experiment using a random half of the marked set. Its theorem concerns a common binary response curve and one bit per test. For the click curve $`f(s)=1-e^{-\theta s}`$ it already implies the lower bound in (6) for a single output. Allowing complementary clicks changes at most a factor two by asking the two subsets sequentially.

Indeed, the paper's modulus $M$ in (3) measures the maximum change of either square-root probability across a window of path length at most two, with edge lengths $`1/\sqrt{\min(s+1,k-s)}`$. By [Poisson Hellinger contraction](thresholds.md#the-two-fixed-error-lower-bounds) each increment is at most $`\sqrt{\theta/(s+1)}`$. The first edge gives $`\sqrt{1-e^{-\theta}}`$. Thus $`M^2\asymp\theta`$, and the log binomial in their (10) has order $`k\log(p/k)`$. For $`k\le p^{1-\eta}`$ with fixed $`\eta>0`$, their (7) even gives the matching order with an optimized Bernoulli design. The same theorem does not impose the density of (11). This attribution is conditional on that draft. The following count argument stands separately.

## A reference law for adaptive Poisson measurements

Take independent finite hidden variables $`X_1,\ldots,X_k`$. Each live measurement, conditional on the tape and past reports, chooses nonnegative functions of these individual variables and a known ceiling $c$ per term. It receives a fresh Poisson count with mean $`\sum_i u_i(X_i)`$, where $`0\le u_i\le c`$. Include all choices and the independent tape in the transcript $Z$. Multiple independent outputs can be ordered and charged separately. Let $U$ consist of a fair independent subset of the coordinates (one coin per coordinate) and their values, sampled **for analysis only**, independently of the experiment given $X$. Then in nats

```math
 \tfrac12 I(X;Z)\le I(X;Z\mid U)\le 2\mathbb E\sum_{\rm live} c. \qquad (7)
```

For the first inequality fix a subset of indices $F$. Expand $`I(X_F;Z)`$ in index order. Each term is bounded above by the term for that index in the full chain, since the inputs are initially independent and more conditioning reduces the posterior entropy. Average over $F$ to get $`I(U;Z)\le I(X;Z)/2`$. Use conditional independence of $Z$ and $U$ given $X$.

For the second inequality use a finite horizon, padding after termination. At a live history with positive $c$, let

```math
 a_i=u_i(X_i)/c,\qquad s=\sum_i a_i,\qquad R=\sum_{i\in F}a_i.
```

The comparison law $`\mathrm{Pois}(2c(R+1))`$ is determined by $U$ and the actual history. As usual, mean KL to this law bounds the conditional information. KL from the true count is at most $`c(s-2(R+1))^2/(2(R+1))`$ by $`\log v\le v-1`$ and continuity at zero. Average this bound given the actual input and transcript up to the query. The reveal coins are still fresh in that conditioning. We have $`\mathbb E R=s/2`$. For $`s>0`$,

```math
 \mathbb E\frac1{R+1}=\int_0^1\prod_i\frac{1+v^{a_i}}2\,dv
 \le\int_0^1 e^{-s(1-v)/2}\,dv\le 2/s .
```

Use convexity in $`a_i\in[0,1]`$ to bound $`v^{a_i}\le 1-a_i(1-v)`$. Thus the expected multiplier of $c$ is

```math
 \frac{s^2}2\mathbb E\frac1{R+1}-2s+2(\mathbb E R+1)\le2.
```

At $`s=0`$ it equals two and a zero ceiling needs no charge. Sum the conditional informations. For almost surely finite stopping pass to the limit, since a tail of probability $q$ can add at most $`q\log|\mathcal X|`$ nats when the tape is included. The upper inequality also bounds **only the continuation**, conditional on a previous transcript as well as $U$, by twice the expected sum of its ceilings. The reveal must be independent of the actual policy given the input. No posterior product assumption is used.

This differs from [cr-feedback, (1)–(5)](../cr-feedback/proof.md#amortized-information-bound), which works with thinned counts and a charge to individual posterior information terms. Here the weights can vary continuously. The second inequality in (7) also works for dependent inputs. The first uses the product structure.

## Applying the bound

For a lower bound in (6), divide the sites into $k$ disjoint blocks of $`\lfloor p/k\rfloor`$ sites, leaving any excess unused. Put one independent uniform marked site in each block. Every mask yields binary membership functions scaled by $`c=\theta`$. Two pools cost at most $`8\theta`$ nats per expected row by (7), also after thresholding. Fano requires order $`k\log(p/k)`$ nats as $p$ grows. The single-count information estimate holds even if we feed the policy just the clicks, by running it on thresholded counts and retaining the full record for the bound.

For the upper bound, whenever $r$ positives remain, sample a fresh uniform group of $`\lceil p/r\rceil`$ or fewer sites from those still eligible (use all if fewer). With at least constant probability it contains a positive, since the avoidance probability is at most $`e^{-1}`$ when the group fits. A nonempty active group clicks with probability at least $`1-e^{-\theta}\ge\theta/2`$. Redraw and retest until a click. Bisect the certified group as evenly as possible, testing the two children alternately until one clicks. Keep only that child in this search. After certification of a singleton, remove **only** that singleton from eligibility. Zero outcomes never permanently exclude a site. Thus each level, including the initial selection, costs $`O(1/\theta)`$ expected rows. A request for the entire universe can be replaced by a proper bipartition and the OR of the two fresh click bits. With one-output access ask both halves.

Sum $`1+\log(p/r)`$ for $`1\le r\le k`$ and use $`\log(k!)\ge k\log k-k`$. This gives (6) with zero error and almost sure stopping. It is a one-sided-noise variant of [binary splitting, Algorithm 1.1 and Section 1.5](https://arxiv.org/pdf/1902.06002v4). It uses known cardinality, no false positives and fresh independent trials. The argument works unchanged with site-specific positive means bounded below by a known multiple of $`\theta`$. It conveys no fixed-batch guarantee.
