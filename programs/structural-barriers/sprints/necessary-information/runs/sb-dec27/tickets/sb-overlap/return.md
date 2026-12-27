# The disjoint-change prediction underprices overlap

**Candidate for the prediction obligation.** The overlapping triple requires a strictly larger leading coefficient than $14/9$. For the limiting optimum maximum reads per physical bit $`t(\eta)`$, the [converse](converse.md) and the [parent protocol](../sb-groups/construction.md) give

```math
\frac{14}{9}=\frac{126}{81}\lt\frac{128}{81}
\le \liminf_{\eta\downarrow0}\frac{t(\eta)}{\log_3(1/\eta)}
\le \limsup_{\eta\downarrow0}\frac{t(\eta)}{\log_3(1/\eta)}
\le \frac{46}{27}.
```

The observer reads physical bits of $n$ arbitrary triples with independent correctness $3/4$ on every adaptive read. Only public coins and one report of at most $`\lfloor 3n(1-H_2(1/3)+\eta)\rfloor`$ bits including control reach the reader. Local work and coins are free. Every fixed word and late question about one coordinate of $`(a,a\oplus b,b\oplus c)`$ must have error at most $1/3$. Take $`n\to\infty`$ at fixed positive slack first.

## The missing cost

At a reconstruction, count the maximum number of disjoint sets of physical flips that individually change the number of wrong answers. Near the minimum report rate the mean count is forced close to the mean for independent answer errors of probability $1/3$. The parent prices each such set by the posterior evidence it must carry. Its maximizing family can depend on all the eventual errors.

On one error pattern the family uses $a,c$ and leaves $b$ free. On another it uses $b,c$ and leaves $a$ free. An observer that could see the error pattern would always know which bit to start with. Actual observers must decide which of $a,b$ first reaches a specified vote gap based on the evidence available so far. Giving an analyst all the preliminary replies up to this gap lets us examine the decision even for trees that move freely between groups.

Conditional on the past, the two ways a single pilot majority can be wrong have equal probability. Conditional also on a report, a backward channel instead weights each possibility by its reconstruction loss. The report cap bounds the discrepancy from this second law in relative entropy averaged over the adaptive order of group reveals. Comparing the two one-flip probabilities forces a signed balance between the two error patterns. Even allowing the error of $c$ to offset this balance, a fraction at least $`1/27-o(1)`$ of groups pay for a first bit outside the count, at thresholds arbitrarily close to the full logarithmic scale. The proof includes groups with neither hit and subsequent loss of evidence. The resulting extra coefficient is $2/81$.

## Equal mean, different prices

Compare repeated blocks of six physical bits. The two transforms are bijections onto the same six-bit answer cube. In the clean storage problem, converting either input to the other while preserving the answer vector costs no report bits. The disjoint-change count adds on independent blocks. Indeed any changing set has a component that changes the local loss, so a disjoint family projects to disjoint local families by assigning each set to one such component. The reverse direction uses the union of local families.

| Six-bit transform | Mean maximum count | Leading read coefficient per physical bit |
|---|---|---|
| Three copies of $`(a,a\oplus b)`$ | $`3(14/9)=14/3`$ | $14/9$ |
| Two copies of $`(a,a\oplus b,b\oplus c)`$ | $`2(7/3)=14/3`$ | Lower limit at least $128/81$ |

The [pair theorem](https://github.com/amcnamara/research-complexity/blob/e8f125d1d0c22786460b53284892b51e3cc63e44/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-basis/return.md) applies to all pairs together and (1) to all triples together. Both permit a joint report and joint scheduling. Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap/six.py` to [enumerate](six.py) all six-bit changes, even those spanning components. The masses at counts $`3,4,5,6`$ over denominator $729$ are $`(64,240,300,125)`$ and $`(0,324,324,81)`$. This refutes sufficiency of the **mean**. The full distributions differ.

With the question supplied before acquisition, three reads of each of at most two relevant bits and one report bit suffice. Majority of three errs with probability $5/32$, so the union bound is at most $5/16$. The order penalty concerns preparing one report before knowing which answer will be used.

## Evidence and decision

* [Forecast](prediction.md) at `2fef144b9a24d0b4ed33cc2043c1e419837780b3`. I authored [the parent](https://github.com/amcnamara/research-complexity/blob/ea7ba118a95a69a54b148fec1d39ac8b47ea1e11/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-groups/return.md) and knew both earlier bounds. The supervisor asked whether an observer can choose what to skip before learning it. I predicted a strict gap and froze the threshold test before running it.
* [Order control](control.md) at `95ad891b0824b79b69a74f3af11493d9d0442cc0`. An unrestricted coupling can avoid the wrong order entirely. A coupling respecting the local posterior constraints approaches $1/27$. It need not be implementable. With one even column the parent count remains tight.
* [Lower bound](converse.md) at `f8c0e6ea8b19b13d3bc1fae633cf6cb88a44b243`. The [upper bound](../sb-groups/construction.md#the-frozen-triple) measures $b,c$ first, chooses their reconstruction, then measures $a$ except on ties. Two list indices fit the single cap, with no omission list. A global read cutoff and public translation and shift give the pointwise bound for each answer type.
* [Verification](verification.md) at `ad94ff705dd340d5da89ab13c6b3822eb70630d2`. An exhaustive two-group test checks the conditional laws. Five Lean lemmas cover the signed difference, binary divergence inequality and conversion to an order probability. The full probabilistic proof is by hand.

**Recommendation.** Stop on the strict obstruction and seek independent review of the adaptive reveal in (6)–(8) and the charge in (11)–(14). The supervisor's decision is pending. A distinct unresolved question is whether one code can realize the local coupling across successive thresholds while meeting the report and pointwise constraints. An implementation would narrow the upper bound. A proof of incompatibility could raise the lower bound. The exact coefficient and convergence of the ratio are open. No general class consequence follows.

## What earlier results supply

**Backward channels.** Schieler and Cuff [v1, Theorem 2, (15)–(19)](https://arxiv.org/pdf/1307.7770v1#page=3), [ITW 2013](https://doi.org/10.1109/ITW.2013.6691321), give vanishing normalized divergence to a backward memoryless channel with a uniformly selected codebook entry for good coordination codes under a positivity condition. Kostina and Verdú [ITA 2015, Theorem 2, (22)–(24)](https://www.its.caltech.edu/~vkostina/pdfs/2015KostinaVerdu-output.pdf#page=3) bound the conditional divergence by excess mutual information per symbol under the distortion constraint. This is the closest rate estimate. Our (2) keeps the actual report marginal and the entire experiment driving the encoder. This pays for stochastic dependence of the report on read noise while preserving the two ways of exposing a history. The rate estimate alone does not select a physical coordinate to learn.

**Noisy decisions.** Gu, Li and Xu [v2, Lemma 4.1](https://arxiv.org/pdf/2502.04632v2#page=12) and [v1, Proposition 7](https://arxiv.org/pdf/2606.11448v1#page=8) simulate a noisy decision tree using initial batches of noisy replies and later exact queries. Their [Theorem 1](https://arxiv.org/pdf/2606.11448v1#page=2), [COLT 2026](https://proceedings.mlr.press/v336/gu26a.html), gives an influence lower bound for computing a specified Boolean function. Every individual question here has bounded influence. We instead stop pilot paths at a common likelihood ratio and use the first hit to order pair reveals in the divergence chain rule. Gu and Xu [v2, Lemma 13](https://arxiv.org/pdf/2302.12440v2#page=7) give the related sequential comparison estimate. Zhu et al. [v1, Lemma A.3](https://arxiv.org/pdf/2306.11951v1#page=13) decompose divergence into query counts under two environments. Here the comparison law changes the input distribution conditional on a reconstruction. Equations (9)–(11) exploit the opposite signs at the two exceptional corners.

**Sampling.** Liu, Simeone and Erkip [v3, Section II](https://arxiv.org/pdf/1206.1389v3#page=5) fix samples before observing the source in their [Proposition 6](https://arxiv.org/pdf/1206.1389v3#page=14) XOR problem. Boda and Narayan [v1, (1)–(3)](https://arxiv.org/pdf/1607.04143v1#page=3) and [Theorem 2](https://arxiv.org/pdf/1607.04143v1#page=5) treat subsets of fresh source vectors, distinguishing independent sampling from rules using source values. The present timing charges every repeated noisy read, including preliminary evidence used to decide which bit to leave imprecise.

**Search limits.** On 27 December 2026 I checked the program and historical indexes, parent records, code, Lean declarations and pinned Mathlib, semantic paper search and the academic graph. Queries included block sensitivity, noisy queries, empirical distributions of good codes, backward channels, adaptive sampling and rate distortion. The local history index warned of staleness. I used pinned parent files for the comparisons. The academic cache covered arXiv 316 with changes through 25 December, Semantic Scholar CS from 10 November with citing years from 2020 and July 2026 Crossref links to arXiv. I searched both citation directions under the available preprint and DOI identifiers for the listed sources, then checked online primary statements. Several older records had no outgoing links in this cache. Edition equivalence, full citation coverage, absence of corrections and priority are unresolved. The proof uses no unproved literature premise.
