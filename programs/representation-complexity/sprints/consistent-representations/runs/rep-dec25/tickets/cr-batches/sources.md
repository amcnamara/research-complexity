# Which results transfer to two batches?

The [two-batch result](proof.md) concerns exact support at density one half, fixed nonzero detection and miss probabilities, success at least $`2/3`$ for each input and worst expected rows. All logarithms below are natural. The comparison is about measurements. It gives no guarantee on decision time.

## Three observations with the same order here

For $s$ included positives, write $`p=1-\theta`$. The last two rows of this table both emit a bit.

| Observation | Conditional law | Divergence summed over single deletions in one mask |
|---|---|---|
| Thinned count | $`\mathrm{Bin}(s,\theta)`$ | At most $`\theta/p`$ |
| OR of detections | Zero with probability $`p^s`$ | At most $`\theta/p`$ by data processing |
| Z-channel after noiseless OR | Zero with probability $p$ for $`s\ge1`$, always zero for $`s=0`$ | $`-\ln p`$ for $`s=1`$, zero otherwise |

In the last column $s$ is the occupancy **before** the deletion in the restored experiment. For the last row, a deletion can change a nonempty pool to empty only at $`s=1`$. Exactly one deletion then changes the law, with divergence from a sure zero to the noisy positive bit of $`-\ln p\le\theta/p`$. Thus all three laws admit the [same list bound](proof.md#the-second-batch-forces-a-short-list-after-the-first). For all three, a singleton hit certifies a positive, and the distinguishing masks in the [upper bound](proof.md#matching-upper-budget-using-only-positive-count-bits) compare occupancies zero and one. Their affinity is identical in all three cases after taking the positive-count bit. Hence all three have two-batch cost $`\Theta_\theta(k\ln\ln k)`$. The laws differ already at two positives. For $`\theta=1/2`$ the two zero probabilities for the bits are $`1/4`$ and $`1/2`$.

* [Li, Sangwan, Li and Mazumdar v2, sections 2.2–2.3](https://arxiv.org/pdf/2601.11797v2#page=4) give the default fair independent matrix, exact recovery with vanishing error and the count law in (3). Here we change the design, density regime and success convention. The earlier [edition comparison](../cr-channel/editions.md) at `3fadfa61516fcc0cdf6b49c22926f2cd976c7774` records the conference coverage gap. This note uses v2.
* [Arpino, Grometto and Bandeira v2, Theorem 1](https://arxiv.org/pdf/2102.01200v2#page=4) treat the OR of detections as dilution noise. Their Bernoulli nonadaptive upper bound for $d$ positives of fixed-power sublinear size is of order $`d\ln n/\theta`$ in our detection notation. The residual count in the present proof is random and can range from zero to $k$. The affinity estimate covers that whole range at fixed detection.
* [Scarlett v3, equations (53)–(54) and Theorem 6](https://arxiv.org/pdf/1803.05099v3#page=16) puts one Z-channel after the OR. The three-stage rate there concerns fixed-power sublinear sparsity and vanishing error. It does not supply a two-batch dense lower bound. The last row above explains how the present lower and upper arguments apply to this different binary observation.
* [Hintze, Krieg, Scheftelowitsch and Zhu, COLT 2025](https://proceedings.mlr.press/v291/hintze25a.html) study linear prevalence with independent labels and both false-positive and false-negative probabilities positive. Their adaptive order is $`n\ln n`$. False positives invalidate certification by one detection and the known count of unresolved positives used here.

## Adaptation and the source of the lower bound

[Soleymani and Javidi, ISIT 2024, Quantitative Group Testing with Tunable Adaptation](https://cmsworkshops.com/ISIT2024/view_paper.php?PaperNum=2042) already compare restricted numbers of stages for additive testing. The public conference abstract specifies that a row reveals the number present, and discusses a sublinear regime. Here the row itself is noisy. Even the order separation in the [proof](proof.md) uses $`\theta\lt1`$ in an essential way. At perfect detection, singleton rows recover every support in one linear batch, and the divergence to the restored count can be infinite. The available conference abstract suffices for the observation comparison only.

The single-deletion side information has precedent in [Scarlett and Cevher, Theorem 2 and the Gaussian example](https://arxiv.org/pdf/1710.06766v1#page=6). The [nonadaptive independent-miss calculation](../cr-channel/precision.md#two-lower-bounds) evaluates that divergence on a restored count. The added step here bounds the number of deletions a **single common second batch** can distinguish at each first history, then charges the probability of reaching that list to the first record.

[Goyal and Saks, Theorem 1.1](https://theoryofcomputing.org/articles/v006a006/v006a006.pdf#page=2) already prove an iterated-logarithm query lower bound for computing Boolean OR by noisy parallel queries to individual input bits. Their proof uses a hidden exceptional position. The OR there is the target function. Our masks can examine arbitrarily many sites, return a count, and the target is the whole support. Applying an individual-query lower bound would require a simulation with controlled row and batch costs. The [backward list argument](rounds.md#pass-lists-back-one-batch-at-a-time) derives the corresponding obstruction directly from the divergence sum for a whole pooled row.

The [supervisor's dense support argument](../../reports/2026-12-26-052058-cell-size.md#an-exact-support-bound-including-dense-inputs) at `60bc7f920e11fed7a69a35d7e19451d767fabafd` uses approximation and full-count certificates to reduce remaining mass with unrestricted feedback. At fixed detection [the schedule here](rounds.md#a-linear-budget-using-few-batches) uses only singleton certificates and varies the approximation accuracy to bound the number of batches.

These comparisons use the program index, local academic index and primary records available on 26 December 2026 UTC. Search terms included quantitative group testing with stages, dilution noise, Z-channel group testing, linear prevalence and parallel noisy OR queries. The two-batch calculation is a candidate. The searches leave external priority open.
