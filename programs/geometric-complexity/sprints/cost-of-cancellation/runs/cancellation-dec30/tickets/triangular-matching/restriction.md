# Conditioning on one crossing gives a longer test

**Stronger candidate.** In [the finite experiment](finite.md), replace the odd-set size of order $`\sqrt N`$ by one of order $`\log(NB)`$ as specified below. Use $`R=4DA\,2^T`$ in (28). This gives a single graph-independent distribution with $O(N)$ bits per coordinate. For $`\log(B+2)\le c\sqrt N`$ and sufficiently small absolute $c$, every graph in that model needs

```math
\exp\big(\Omega(N/\log(NB))\big)
\quad\text{different endpoint lists from (27) under every policy}. \qquad (30)
```

Except with probability $`\exp(-\Omega(N/\log(NB)))`$, **every** compatible fractional mask at the sampled price has

```math
\Omega\left(\frac{N}{\log(NB)\log(B+2)}\right)
\quad\text{distinct physical indices with an interaction as in (27)}. \qquad (31)
```

In particular this requires $`\Omega(N/\log^2 N)`$ simultaneous negative backward coefficients at any polynomial budget. The estimates hold for a single graph chosen before sampling with absolute error at most one on the finite support. The distribution need not resolve any comparison tie. The same order of simultaneous contraction holds on an open cell for all but an $`\exp(-\Omega(N/\log(NB)))`$ fraction of matching vertices for exact homogeneous graphs. The latter proof also gives the [probe guarantee (25)](interaction.md) at these counts. The weaker [square-root test](finite.md) costs fewer bits at polynomial budget.

The change is to measure coverage among the rows that **the column itself maximizes**, and to restrict to small sets of sampled pairs without fixing the exterior of a column in advance.

## Column coverage lemma

Use $k=1001$ and $`\delta_0`$ from [Rothvoß, v4, Lemma 7](https://arxiv.org/pdf/1311.2369v4#page=8) as in [(14)](simultaneous.md#the-rank-test-for-a-dense-row-set). Choose an odd $m$ within two of $`C_0\log(2BN)`$ for a sufficiently large absolute $`C_0`$, and use

```math
b=3m(k-3)+2k,\qquad t=\frac{m+1}{2}(k-3)+3 .
```

Thus $b$ is even, $t$ odd. For all large $N$, on any $`N/2\le n\le N`$ free labels with $n$ even, $`b/2\le n/64`$. Write $`q_j(M)`$ for the fraction of the $t$-sets meeting $M$ in $j$ crossings that belong to a given row family $E$. More explicitly the denominator counts all $t$-sets with $j$ edges of $M$ crossing the cut.

Suppose on $`E\times\mathcal C`$ a nonnegative matrix with nonnegative rank at most $2B$ agrees within $`\tau=1/(1024B\log(2BN))`$ entrywise with the internal-edge matching slack $S$ in (9). The family of perfect matchings

```math
\mathcal A=\{M\in\mathcal C:q_1(M)\ge3/4\}
```

has density at most $`\exp(-\kappa n)`$ among **all** perfect matchings on the free labels, for an absolute $`\kappa\gt0`$.

### Only three more sampled edges are needed to change the crossing count

Suppose instead the density is at least $`\exp(-\kappa n)`$. Take a uniform member of $\mathcal A$ and order its edges uniformly. By [the two-edge estimate (16) and its summation](simultaneous.md#sampling-a-few-edges-of-a-conditioned-perfect-matching), at every position up to $`n/64`$ the expected conditional relative entropy cost compared with a uniform pair on remaining labels is at most $`128\kappa`$. This uses the exact law on $\mathcal A$, not a product assumption on its edges.

Take both endpoints of the first $`(t-3)/2`$ edges. Given this history consider the next three edges.

* To sample a one-crossing row take both endpoints of the first of the three, one fair endpoint of the second, and ignore the third.
* To sample a three-crossing row take one independent fair endpoint of each.

Given $M$, before conditioning on the history, these give the respective uniform laws by symmetry under permuting pairs and swapping endpoints. If the next three ordered edges were uniform on the remaining labels, both rules would give a uniform triple there, for **each** history. The average conditional relative entropy cost of replacing just these three edges is at most $`384\kappa`$ by the chain rule. Thus for either rule the probability of $E$ differs from the uniform-triple reference with the **same history distribution** by at most $`\sqrt{192\kappa}`$, using the binary entropy inequality from the same proof, or applying it to the joint law that leaves the history unchanged. Hence

```math
\mathbb E_{\mathcal A} q_3(M)\ge 3/4-2\sqrt{192\kappa}\ge5/8. \qquad (32)
```

It is crucial that the common initial pairs were never compared with uniform in this step.

### Project the columns before applying the rectangle lemma

Keep just the first $b/2$ matched pairs and let $W$ be their labels, $J$ their perfect matching on $W$. Relative to a uniform $b$-subset and a uniform matching there, the law of $(W,J)$ costs at most $`64\kappa b`$ in relative entropy by the first $b/2$ bounds and forgetting order. Given these sampled pairs, now draw a uniform three-crossing $t$-set **in $W$**. Conditional on the original matching, after averaging over the sample of pairs this again gives the full uniform three-crossing law by symmetry. Thus with probability at least $1/4$ the sampled $(W,J)$ has both properties below.

1. It extends to some member of $\mathcal A$ with the labels in $W$ matched internally.
2. At least half of its three-crossing rows inside $W$ belong to $E$.

The first property holds surely, and the second follows from (32) since the coverage fraction is bounded by one. If an event of probability at least $1/4$ has reference probability $p$, relative entropy is at least $`(1/4)\log(1/p)-\log 2`$ by grouping into two outcomes. Consequently some fixed $W$ has a family of such $J$ of relative density

```math
\rho\ge\exp(-256\kappa b-4\log 2)
```

under the uniform matching law there.

For each of these $J$ select **one** extending column in $\mathcal A$. Different $J$ may have different exterior pairs. Every tested row contained in this same $W$ has exactly the slack for $J$ because it scores only edges internal to that row. The nonnegative rank upper bound and entry errors survive the submatrix restriction. The row set is now the part of $E$ contained in $W$. On this rectangle $`\mu_3\ge\rho/2`$ by property 2, while $`\mu_k\le\rho`$. Apply [the leakage estimate](interaction.md#the-rectangle-estimate-tolerates-small-leakage) on the $b$ labels using the larger $N$ in the bounds on the error and box area. For two-sided errors the retained value at three crossings is at least $`1-\tau-24B\tau\log(2BN)\ge31/32`$. We get

```math
\frac{31}{64}\rho\ \le\ \frac{400}{k^2}\left(\frac{k-1}{2}+\tau\right)\rho+2BN\,2^{-\delta_0 m}. \qquad (33)
```

The coefficient on the right is below $1/4$. Choose $`\kappa`$ sufficiently small for (32) and for $`256\kappa b\le(\delta_0\log 2)m/4`$ for large $m$. Choose $`C_0`$ sufficiently large that the error term is less than $`\rho/8`$. This contradicts (33), proving the column coverage lemma.

## The full price experiment

Use $`T=\lfloor N/(2(t+1))\rfloor`$. Given the already frozen pairs and the past, the final matching on the remaining labels is uniform. **Conditional also on that final matching**, the next $t$-set is uniform among its one-crossing rows. Indeed the step always realizes one crossing, and the permutations of free labels preserving the matching act transitively on those rows and preserve the conditional experiment. No comparison signs enter the sampling law.

Apply the [marked-set argument](finite.md#a-marked-set-with-no-large-interaction) with the new parameters. All estimates through the construction of the rectangle of nonnegative rank at most $2B$ at a prefix are unchanged, except the noise-box discard fraction is now at most $`2^{-T}`$. Let $E$ be its viable next rows and $\mathcal C$ its viable final matchings as before. A prefix is exceptional for the actual final matching if that free matching belongs to $\mathcal C$ and has $`q_1\ge3/4`$ for these rows. By the lemma the probability of this event at that stage, conditional on the past alone, is at most $`\exp(-\kappa N/2)`$.

For the other prefixes, analyze the path **conditional on the final matching from the start**. Discard exceptional prefixes as encountered. If the actual free matching lies outside $\mathcal C$, viability is already impossible. Otherwise at most $3/4$ of its next-row choices allow viability. Iteration bounds the probability of a viable path without an exceptional prefix by $`(3/4)^T`$. Average over the final matching and add back the exceptional events estimated with the past alone. Thus (29) becomes

```math
\Pr(X)\le2^{-T}+T\exp(-\kappa N/2)+(3/4)^T=\exp(-\Omega(N/\log(NB))). \qquad (34)
```

Taking one mask per price with a fixed list and then covering small lists exactly as in [the finite proof](finite.md#from-marked-sets-to-simultaneous-negative-comparisons) proves (30)–(31). The costs $`\log A=O(\log(NB))`$, $`\log R=O(T+\log(NB))`$ and $`J=2T+1`$ give (26) with $O(N)$ in place of the earlier expression. The choice of $`C_0`$ uses an absolute constant of the external theorem. We give no numerical value for it.

## Open cells and individual ancestry

In the [exact open-cell proof](simultaneous.md#a-chain-that-records-distinct-comparisons), for each fixed proposed index set $Z$ use the quiet rows as $E$ and the prefix-compatible columns as $\mathcal C$. For (25) use [its tolerance version](interaction.md#keeping-one-witness-across-the-probes). The same exceptional-prefix estimate holds. Conditional on the terminal matching, discard exceptional prefixes and those whose actual column is unavailable. Every retained prefix now has conditional quiet probability at most $3/4$. The same discount by $1/2$ on unquiet steps gives the bound

```math
(B+1)^r\big(T\exp(-\kappa N/2)+2^r(7/8)^T\big)
```

for failure with at most $r$ indexed gates. This proves the open-cell guarantee by taking $r$ a small constant times $`T/\log(B+2)`$. Perturbation sizes can depend on the graph in this open-cell version. No price could be selected to favor a different mask after a probe.

Finally apply this version **inside** the good face of [the individual-rank proof](individual.md#returning-to-the-same-invocation) with $`b'`$ the largest even integer at most $`\sqrt N/\log N`$. At polynomial $B$, $`\log(B+2)\le c\sqrt{b'}`$ eventually. The stable low-rank indices are omitted there exactly as before. On a single open cell for all but a vanishing fraction of matching vertices, every resolution now requires

```math
\Omega(\sqrt N/\log^3 N)
\quad\text{distinct contracting gates, each with at least }D-O(D/\log N)\text{ distinct proper ancestors}. \qquad (35)
```

This improves the number in (17). The incidence count on a single resolution is $`\Omega(N^{5/2}/\log^3 N)`$. Its two coordinates name gates in the same DAG. It still need not pay separately for any ancestor shared by two such gates.

All results in this file are hand deductions. The exact step in (16), certified in part by [Exposure.lean](Exposure.lean), is the input to the two entropy estimates. The [finite arithmetic checks](Finite.lean) apply unchanged. Neither formalization covers conditioning on the terminal matching or the external rectangle lemma.

[restriction.py](restriction.py) checks the two crossing rules and the marginal after an eight-label restriction on 40 matchings of twelve labels. Each time it finds 120 equiprobable one-crossing rows and 480 equiprobable three-crossing rows of size five. It checks 58,620 restricted row-column pairs on ten labels with one, two or three allowed exterior completions, and verifies the ordinary entropy comparison under this projection by integer powers. Run `python3 -B restriction.py` here. The small test does not check the constants in the asymptotic lemma.
