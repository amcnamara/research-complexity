# Which benchmark changes under independent misses?

SYNTH · `rep-dec25/cr-channel` · [partition](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Decision.** The fixed-noise, fixed-power order for exact recovery with independent fair site entries was already in [Li et al., Theorem 3](https://arxiv.org/pdf/2601.11797v2#page=7). The preprint conditions its converse on row occupancy. Its two versions do not give the full arbitrary-design, varying-noise comparison. I could verify the conference abstract only. Priority remains open.

The substantive candidate on the **original** benchmark is a uniform rate with their least-squares estimator and a lower bound allowing every nonadaptive binary matrix. The disclosure separation needs a different output and permission to change the joint design law. There is no timing gain for exact site recovery. Even for the weaker output there is none under the original independent fair site design.

## The comparison to keep

Keep the same unknown support of $k$ among $n$ sites throughout. One paid row selects a subset and returns one count. Of its $S$ marked members each contributes independently with known probability $`\theta=1-p`$, afresh in every row. The design uses free independent coins and only the partition information available before testing. The decoder may store the matrix and all outcomes. A repeated observation or a complementary count costs another row. Computation is unrestricted.

For $`n\ge d\ge2k`$, $`d\mid n`$, $`k\to\infty`$, $`0\lt p\lt1`$ and $`0\le\varepsilon\le1/20`$, set

```math
 u=\max(1,\varepsilon k),\quad v=1+kp/\theta,\quad L=\ln(1+k/v),
 \qquad M(a)=\frac{k\ln(a/k)}{L}+v\ln(k/u).
```

* **Exact support.** Use $`u=1`$. The order is $`M(n)`$, even allowing any nonadaptive design for the lower bound and requiring the original fair site matrix and least squares for the upper. The lower bound allows error up to one third averaged over uniform supports. The upper bound gives vanishing worst-input error. At $`k\le n^{1-\eta}`$ for fixed $`\eta\gt0`$, the first term suffices. At $`n=2k`$ and fixed $p$ the second term is necessary. [Estimator proof](least-squares.md) · [lower bounds](precision.md#two-lower-bounds).
* **One balanced partition.** Require additive error $`\varepsilon`$ on all union masses at once with probability at least two thirds for each fixed support and partition. Marks have mass $`1/k`$. With free choice of matrix, the order is $`M(d)`$ when the partition is available before design and $`M(n)`$ when revealed only after testing. Both are $`M(n)`$ if site entries must be jointly independent and fair given the partition. With free design and $`n=k^2,d=2k`$ at fixed noise, positive constant tolerance gives $k$ versus $`k\ln k`$ in order. Exact cell totals cost order $`k\ln k`$ either way. [Proof and design controls](agreement.md#consequence-on-the-thinned-count-experiment).
* **Same record.** A blind record usable separately at each partition with failure $`\delta`$ yields at most $`4\varepsilon k`$ site exchanges with failure at most $`2\delta/(1-8/k)`$ for $`k\gt8`$. It yields exact support if $`\varepsilon\lt1/(2k)`$. Equality admits an indistinguishable pair. This uses one common record and a possibly expensive search over decoder responses. [Proof and boundary](agreement.md#the-conversion).

## Editions and the missing hypothesis

[Li, Sangwan, Li and Mazumdar, v2, §§1.1, 2.2–2.4](https://arxiv.org/pdf/2601.11797v2#page=5) introduce fixed power sparsity $`k=n^\alpha`$, $`0\lt\alpha\lt1`$, the count in (3), and exact recovery with vanishing failure. The default random matrix has independent fair site entries. In [v1, pp. 6–7](https://arxiv.org/pdf/2601.11797v1#page=7) and [v2, pp. 6–7](https://arxiv.org/pdf/2601.11797v2#page=7) Theorem 3 gives a least-squares upper bound and this conditional lower bound, with a uniform support in the converse proof.

```math
 \mathbb E[1/\max(S_i,1)]\le c/k
 \quad\Longrightarrow\quad
 m=\Omega\left(\frac{k\ln(n/k)}{\ln((1-k/n+kp/n)/p)}\right).
```

Under the default design $`S_i`$ is binomial with parameters $k$ and one half, so a tail split at $`k/4`$ suffices. [V2, p. 17](https://arxiv.org/pdf/2601.11797v2#page=17) uses the premise at (b). The preceding output-entropy bound explicitly invokes fixed $p$ for large $k$. A constant inside the log in the proof can matter when $`p\to1`$. At the opposite endpoint, take $`n=k^2`$ and $`p=1/k`$. Our upper bound uses order $k$ rows with the same least-squares rule. Substituting in the preprint's [upper expression](least-squares.md#comparison-with-theorem-3) gives order $`k\ln(k)/\ln\ln k`$. This compares the functions without assuming the paper's constants are uniform in $p$.

There is a small finite issue in the same display on p. 17. Take $`p=1/2`$ and $`b=\frac12\ln(\pi e/2)\gt0`$. In moving the constant outside the minimum, the two terms compared are

```math
 \min\{-b-\tfrac12\ln s,0\}
 \quad\text{and}\quad
 -b-\tfrac12\ln\max(s,1).
```

They agree at every positive integer. At zero the first is zero by the limit and the second is $`-b`$. The stated upper comparison between expectations needs an extra $`b\Pr(S_i=0)`$ here, positive even for fair bits. This costs $`O(1/k)`$ under the premise and does not upset the fixed-noise order. The alternative information bound below avoids this step altogether.

The [ISIT 2026 record](https://ieeexplore.ieee.org/abstract/document/11653730) and [DOI](https://doi.org/10.1109/ISIT62367.2026.11653730) identify a six-page edition listing Xiaxin Li before Neha Sangwan. The abstract names the channel, both estimators and exact recovery. It singles out Gaussian noise for an order match and does not specify the Z-channel converse hypotheses. The [Sangwan](https://sites.google.com/view/nehasangwan/home/) and [Mazumdar](https://mazumdar.ucsd.edu/publications.html) listings and open-copy pointers led back to arXiv. I did not retrieve a separate conference proof or locate an erratum. The conference theorem, constants and possible revisions remain unverified.

| PDF inspected | SHA-256 |
|---|---|
| 16 January 2026 · v1 | `58838afbe41849e36480f07f94173ad6052008c8ed57946a6c5b7f12b68914cf` |
| 20 April 2026 · v2 | `43768209cf29e9770258905e06f37717bc0e30ed1a7f68ce581cc25c78255f23` |

## A successful design excluded by the premise

Choose independent entries with inclusion probability $`1/k`$, $`k\ge2`$. For every fixed support,

```math
 \mathbb E[1/\max(S,1)]\ge\Pr(S=0)=(1-1/k)^k\ge1/4.
```

For a rival at $h$ exchanges, require one true-only mark included, every other site of the union excluded, and that one mark counted. Its probability per row is

```math
 \theta(h/k)(1-1/k)^{k+h-1}\ge\theta h/(16k).
```

That positive reading is impossible for the rival. Select any weight-$k$ support meeting every positive row. The truth qualifies. At most $`n^{2h}`$ rivals are at distance $h$ in exchanges. For $`m\ge64k\ln(n)/\theta`$ the probability that any wrong one qualifies is bounded by $`\sum_{h=1}^k n^{-2h}=o(1)`$. This attains the optimal order at fixed noise and fixed power sparsity while failing the premise by a factor of order $k$. The count has even been reduced to a single positive indicator.

That reduction is the classical dilution experiment. See [Atia and Saligrama, Theorem VI.4](https://arxiv.org/pdf/0907.1061v6#page=20) and [Arpino, Grometto and Bandeira, Theorem 1](https://arxiv.org/pdf/2102.01200v2#page=4). The latter tune the inclusion probability using the detection probability and already give an upper bound of order $`k\ln(n)/\theta`$ for fixed power sparsity. The untuned calculation above shows that even an order-optimal design can violate the occupancy premise. A [converse on the thresholded record](https://arxiv.org/pdf/2102.01200v2#page=8) cannot give a lower bound for the richer count by this reduction.

## How much follows from earlier methods?

1. [Scarlett and Cevher, Theorem 2, (10)](https://arxiv.org/pdf/1710.06766v1#page=5) give a general noisy pooled-data converse. Their [Appendix C.4, (57)–(59)](https://arxiv.org/pdf/1710.06766v1#page=14) for Gaussian noise already leaves all positives and one negative hidden. Replay the finite conditioning argument, allowing varying proportions. Given the remaining $`k+1`$ sites, a row including $`s\ge1`$ of them hits the missing site with probability $`s/(k+1)`$. Compare to counting all $s$. The [binomial likelihood ratio](precision.md#charging-a-single-row-even-if-it-can-be-empty) gives divergence at most $`\theta/(sp)`$ on a hit, zero otherwise. Thus a row conveys at most $`\theta/((k+1)p)`$ nats about the deletion, including the trivial case $`s=0`$. Fano gives $`\Omega(kp\ln(k)/\theta)`$ rows. **Already enough** at fixed miss probability and fixed power sparsity. The calculation for this count law is a deduction. At small $p$ or much larger $n$ it can miss the global term.
2. For that term, [Mazumdar and Sangwan, Theorem 5](https://arxiv.org/pdf/2502.16008v1#page=5) also reduce to bounding row information. With uniform support and a fixed binary row, $`\mathrm{Var}(S)\le\mu=\mathbb E S`$. [MIX (1)](../cr-early/thinning.md#a-row-bound-without-a-lower-occupancy-assumption) compares to a Poisson law of mean $`\theta\mu`$. [Dümbgen and Wellner, Theorem 1](https://arxiv.org/pdf/1910.03444v4#page=2) bound the density ratio to the Poisson law of the same conditional mean by $`1/p`$. Changing the mean adds at most $`\theta\,\mathrm{Var}(S)/\mu\le\theta`$ in expectation for $`\mu\gt0`$. At zero the row is constant. Capping by log alphabet size gives $`O(L)`$ nats without an occupancy premise. This is the pinned input to the global lower bound here.
3. [Scarlett and Cevher, Theorem 4](https://arxiv.org/pdf/1710.06766v1#page=16) treat approximate site Hamming loss. [Hahn-Klimroth and Kaaser, Theorem 1](https://arxiv.org/pdf/2204.07491v1#page=2) allow sampling with replacement. [Hahn-Klimroth, Kaaser and Rau, Definition 2.2 and Theorem 2.3](https://arxiv.org/pdf/2303.00043v1#page=6) analyze approximate site recovery with random labels and nearly doubly regular pools. These conventions leave open the conversion from all unions on **one** disclosed partition to a site estimate on the same blind record. The [many-deletion argument](precision.md#two-lower-bounds) prices shrinking tolerance, and [agreement.md](agreement.md) supplies the conversion.

## Scope and uptake

The MIX comparison at [cr-early](../cr-early/thinning.md), `f811b73867047803d167a13f3fec04392fc4fefd`, was already visible. Both receiving predictions predate this transfer. At 04:22:57 UTC MIX expected a physical saving by paid site subsampling inside cells and planned to challenge heterogeneous masses and unknown nuisance with all unions and full storage. At 04:56:09 MIX separately predicted a fixed-detection feedback gap and planned to test whether posterior correlations defeat a simple variance rule. Those are retrospective comparisons here. The [feedback disposition](../../results/cr-feedback.json) at `c09ca034765a64d29b3920822905749562e9acfb` is separate.

After recording both tests, SYNTH made predictions about the published estimator (05:04:01), the nonadaptive precision penalty (05:07:16), and the blind record conversion and sparse control (05:20:30). The predicted bound of $`8\varepsilon k`$ exchanges improved to $`4\varepsilon k`$. The [supervisor report](../../reports/2026-12-26-050558-detection.md) at `2079a54a2c5a35e6485f2d831d1c0b2f6b1539ba` records MIX retaining the nonadaptive precision benchmark and choosing elimination of confirmed positives as a separate adverse test. The [MIX handback](../../results/cr-precision.json) at `d2e0a8ddfb2f456d041d3703c33bf481536b3b0b` cites that benchmark. This records uptake only. No separate uptake of the estimator or general conversion is assumed.

**Recommendation for MIX.** Keep the occupancy-free comparison and the published least-squares estimator together. Attribute the fixed-noise sparse order to earlier work. Reserve the disclosure claim for the relaxed union output with permission to correlate columns within cells. This ticket evaluates neither the physical proof nor any adaptive converse.

**Evidence.** [Precision](precision.md) at `0641c08163052d3d96f398b89984d357979c4c19`, [least squares](least-squares.md) at `075e8495477734dfb1e9fc5f3c764ff7281a5aab` and [agreement](agreement.md) at `be2c05f82b19582b1dd4d5f2202d2ec803a82876` are candidate hand arguments using the pinned MIX row estimates as indicated. The least-squares proof supplies its own upper exponent. The notes give replay commands and the boundaries of seven Lean lemmas. [agreement.py](agreement.py) also checks the p. 17 comparison at five sizes and 20 sparse-row comparisons. No full formalization or independent proof verdict.

**Search limits.** Starting at `58fdf69a36fe885529cd5c96aa0ea8a9b906d58e`, I extended the [23 December screen](../../../../../../../../metrics/2026-12-23-literature.md) with program and paper lexical and vector searches, local text and library lookups, and arXiv metadata through 25 December. The combined title and abstract filter returned 60 candidates across noisy quantitative group testing, pooled data, binomial thinning, adder channels and coin weighing. Some local vectors were stale. The 10 November S2AG CS slice merges the Li identifiers with 19 references and no incoming citations. The Crossref-to-arXiv index dates to July 2026. On 26 December at 05:01–05:02 UTC, OpenAlex returned one shared incoming work under the arXiv and ISIT identifiers. The [23 December version, Theorem 1.1 and §2](https://zenodo.org/records/25561115) estimates a total under Gaussian or Poisson readings with intensity costs. For the 2017 pooled-data preprint the 23 December OpenAlex snapshot had 28 incoming records and S2AG had 18. Citation refreshes were incomplete, including Semantic Scholar rate limits. Missing editions, recent work and differently indexed models remain gaps.
