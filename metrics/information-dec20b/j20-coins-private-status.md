# Which private testing guarantees follow from earlier results?

COINS · `j20-coins-private-status` · 20 December 2026 · start `476497878` · primary-source comparison

**Finding.** I located a short derivation of the adaptive moment comparison used in [VALUE (6)](j20-value-private-hull.md) at `0b251216d`. I found no primary theorem giving the full statistical rate. The additional steps are control of the moments after exact normalization and estimation of many light-cell powers from the same private reports. Priority remains open. [CHECK](j20-check-private-hull.md) at `3856efce9` independently examined the proof. This note assesses attribution for identity testing only.

For $k$ cells, fix $`0\lt a\lt b\lt1`$. The claim concerns TV from uniform at most $a$ versus at least $b$, success $`2/3`$, and the worst case over known references. The sample cost is $`\Theta_{a,b}(k^2/\log^3 k)`$. Each fresh user has one independent sample. The converse permits one arbitrary measurable reply per user with likelihood ratio at most $e$ for each history and public tape. The matching protocol uses public randomness, no interaction and one private bit per user.

## What the comparison theorems cover

[Acharya, Canonne, Liu, Sun and Tyagi, equation (2) and Corollary 7](https://arxiv.org/pdf/2007.10976v5#page=5) treat sequential local channels. At constant privacy and separation their uniformity lower bound is linear in alphabet size. Acceptance is required at exact equality. Their Corollary 3 gives a quadratic lower bound for learning the whole law, which need not follow from estimating one distance. [Berrett and Butucea, Theorems 3 and 8](https://arxiv.org/pdf/2005.12601v1#page=11) likewise take a point null in interactive testing.

[Acharya et al., Theorem III.10](https://arxiv.org/pdf/2101.07981v1#page=18) give a public one-bit identity test with linear sample cost at fixed parameters. [ITCS 2026, Section 1.1 and Theorem 8](https://doi.org/10.4230/LIPIcs.ITCS.2026.33) also allow several samples per user. Both require equality under the null. Thus the statistical change at one sample per user is a rise by a factor of order $`k/\log^3 k`$ when the null includes a fixed positive TV ball.

[Canonne et al., Theorems 3.1 and 3.4](https://arxiv.org/pdf/2106.13414v2) address tolerance with access to the samples. [Narayanan, Theorem 1.10](https://arxiv.org/pdf/2203.01537v2#page=6) treats central privacy and Gaussian or Boolean product families. Neither supplies the local discrete experiment here.

## The adaptive comparison is a short composition

[Issartel, Remark 1, Definition 1 and Theorem 3 (21)](https://arxiv.org/pdf/2611.25063v1#page=15) use independent output mechanisms and pairs of masses $`w(1\pm t)`$ with $`2mw\le1`$ for $m$ pairs. A direct check shows a limitation of the matching-moments application. The overlap with uniform contributed by one pair is

```math
 F(t)=\min(w(1+t),1/k)+\min(w(1-t),1/k).
```

On the unit interval this is $`2w`$-Lipschitz. [Han, Jiao and Weissman, Lemma 22](https://arxiv.org/pdf/1802.08405v2#page=18) give a degree $L$ polynomial with uniform error $`O(w/L)`$. Two laws matching through $L$ therefore change expected TV by only $`O(mw/L)=O(1/L)`$ when the exterior cells agree. This cannot give two priors concentrating on opposite sides of the fixed gap as $L$ grows. This check concerns exact moment matching in that family.

For the actual replacement step, fix all other weights with positive sum $S$ and let $P$ be their normalized law. The sample distribution when cell $i$ has raw weight $u$ is $`(1-x)P+x\delta_i`$ with $`x=u/(S+u)`$. At any history let $`Q_0,Q_1`$ be the next output laws from $P$ and $`\delta_i`$. Each dominates the other divided by $e$. Apply binary randomized response dominance as in [Kairouz, Oh and Viswanath, after Theorem 3.9](https://arxiv.org/pdf/1407.1546v2#page=14). Explicitly, take an independent bit with probability of one $`(1+(e-1)x)/(1+e)`$ and use the corresponding output kernel

```math
 K_0=\frac{eQ_0-Q_1}{e-1},\qquad K_1=\frac{eQ_1-Q_0}{e-1}.
```

These are measurable probability kernels by the history-wise inequalities. Their mixture gives the correct conditional law. Iteration with the public coins simulates the entire transcript from $N$ iid bits by a single channel independent of $x$. It may depend on the fixed exterior weights. Only one coordinate is replaced at a time.

The bit endpoints have chi-square divergence $`(e-1)^2/e`$. For two mixing laws on $x$, write $`c_j`$ for their order $j$ moment difference. TV contraction and [Issartel, Proposition 2, p. 18](https://arxiv.org/pdf/2611.25063v1#page=18) give

```math
 4\,\mathrm{TV}(\text{transcript mixtures})^2  \le\sum_{j=1}^N\binom Nj\left(\frac{(e-1)^2}{e}\right)^j c_j^2 .
```

This suffices for the normalized hybrid. The more general signed-coefficient recurrence in VALUE is a separate direct argument. Using a pair of width $`w=1`$ in Theorem 3 would violate Definition 1 even for one pair. Proposition 2 imposes no such restriction.


## What remains to obtain the rate

**Lower bound.** [Wu and Yang, immediately after (32)](https://arxiv.org/pdf/1504.01227v2#page=13) already give mean-one nonnegative variables matching through $L$ with nonzero values in $`[1+\nu,AL^2]`$. Their difference of nonzero probabilities tends to $`\exp(-2\sqrt{(1+\nu)/A})/(1+\nu)`$ for fixed positive $`\nu,A`$. Taking $`\nu`$ small and $A$ large gives the near-opposite masses needed in VALUE (9).

The matched variable is $u$. For example, constant one and a fair choice of zero or two match means, yet the transformed means are $`1/(S+1)`$ and $`1/(S+2)`$. VALUE (7) pays for this change by expanding the normalized powers and bounding the unmatched tail. With $`B=AL^2`$ and $`S\gt 2B`$, it gives $`|c_j|\le 2^{-L}(2B/(S-2B))^j`$. This is the extra estimate required before summing replacements. The lower bound is a short synthesis once this normalization step and concentration of the weights are supplied.

**Upper bound.** [Bassily et al., Section 3.2, first frequency oracle](https://arxiv.org/pdf/1707.04982v1#page=7) already give the public sign matrix and randomized bit. A sign bias of $`1/3`$ gives likelihood ratio at most two. [Han, Jiao and Weissman, Lemmas 22 and 27](https://arxiv.org/pdf/1802.08405v2#page=26) supply the endpoint approximation and coefficient control. [Jiao, Han and Weissman, Theorems 2 and 3](https://arxiv.org/pdf/1705.00807v7) treat distance estimation from clean counts.

The remaining calculation in VALUE (3)–(4) chooses light scale $`r=\tau L^2/k`$ with $L$ a small constant times $`\log k`$. It uses $L$ groups of $`T=\lceil9/r^2\rceil`$ common reports. For powers of orders $h$ and $`\ell`$ at distinct cells the product expectation gains a factor $`(1-1/T)^{\min(h,\ell)}`$ relative to the product of means. A common report has zero cross moment even though the estimates are dependent. This calculation allows summation of the polynomial estimates at cost $`O(L/r^2)`$. A simultaneous frequency error bound alone would charge the error separately at every cell.

## Search scope and reopening condition

I searched the local archive, arXiv and web under tolerant identity, uniformity, local privacy, discrete functional estimation, TV estimation and binary channel dominance. Within Issartel's references I also checked [Butucea and Issartel, Theorem 2.4](https://arxiv.org/pdf/2107.03940v2) on power sums, [Butucea, Rohde and Steinberger](https://arxiv.org/pdf/2003.04773v3) on a quadratic density functional, [Duchi and Rogers, Corollaries 3–6](https://arxiv.org/pdf/1902.00582v4) on estimation and [Asoodeh and Zhang, Lemma 2](https://arxiv.org/pdf/2210.13386v4) on testing two specified distributions. None supplies the positive-radius composite test in this model. Reopen on a theorem controlling the normalized private mixtures or estimating TV at this sample scale under the same local constraints. This was a bounded source search and hand comparison. It gives no priority certificate or separate formal verification.
