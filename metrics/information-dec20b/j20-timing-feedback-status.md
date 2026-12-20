# One adaptive choice in private Shannon estimation and the cost of announcing it

TIMING · `j20-timing-feedback-status` · 20 December 2026 UTC · start `1633a163d`. External comparison only. Prior exposure included the [noninteractive source search](j20-timing-entropy-status.md) and the assignment outline. The predicted mismatch was uniformity near power one and the direction of the communication charge.

**Decision.** The pilot followed by one binary answer from each fresh user has direct precedents. The sequential lower bound uses established tools, with its large-sample term an immediate consequence of private two-point testing. I found no prior theorem giving the matching uniform Shannon upper bound or the risk as a function of the number of bits sent **to** the fresh users. This is a bounded search. Priority remains open.

## Two separate comparisons

There are $n$ independent observations from an arbitrary law $p$ on $S$ letters, zeros allowed. Each user sees one observation and replies once. At every permitted history and public setting, the probabilities of any report event on any two inputs differ by at most a factor $`e^\alpha`$ in either direction. The referee estimates $`H(p)=-\sum_i p_i\log p_i`$ under worst-law expected squared error. Logs are natural unless marked.

1. [VALUE `15cc9a737`, (1)–(2)](j20-value-entropy-interaction.md), independently [checked at `71a18b664`](j20-check-entropy-interaction.md), takes large $S$, $`0\lt\alpha\lt1`$ and $`N=n\alpha^2\ge S^2\log S`$, with no upper cutoff. In the sequential experiment each user may have the full past transcript and independent public randomness. The upper bound uses just one change of channel after a pilot. Write $`B=S^2/(N\log^3 S)`$. The comparison is

```math
 \mathcal R_{\rm seq}\asymp B+\frac{\log^2 N}{N},
 \qquad
 \mathcal R_{\rm ind}\asymp B+\frac{S\log^2(eN/S)}{N}.
```

[Issartel, Section 1.1, Remark 1](https://arxiv.org/pdf/2611.25063v1#page=3) fixes independent channels. [Corollary 3 and the question following it](https://arxiv.org/pdf/2611.25063v1#page=12) supply the independent lower bound. The matching [independent upper bound](j20-value-private-entropy.md) is separate project work. Minimizing over histories can reduce risk, so that corollary alone cannot lower bound the sequential experiment. For polynomial $N$ the common term dominates. The sequential second term meets $B$ at $`\log N\asymp S/(\log S)^{3/2}`$. At $`\log N\asymp S`$ the total risk ratio has order $S$.

2. [VALUE `46945a662`, (1)](j20-value-entropy-broadcast.md) fixes $`\alpha=1/2`$, $`\log N\asymp S`$ and $`d=S-1`$. The first batch uses independent channels given an independent free public tape. The referee retains the replies and broadcasts **one** message from a fixed set of size at most $`2^h`$. Fresh users have their preassigned identities, tape and this message only, with private randomization. No extra scheduling signal is allowed. The cap counts the message once, regardless of the number of recipients. Uplink lengths are unrestricted. The claimed order is

```math
 \mathcal R_h\asymp\frac{\log^2 N}{N}\left(1+d\,2^{-2h/d}\right).
```

For example, $`h=(d/4)\log_2 d`$ up to rounding leaves a factor of order $`\sqrt d`$ over free history. Reaching constant-factor sequential risk requires $`(d/2)\log_2 d`$ bits up to an additive $`O(d)`$. The sequential construction uses $S$ signs per ordinary user and one sign per reserved user. One bit in the latter reply says nothing about how many bits were available to choose its mean. The zero-bit broadcast model permits public coins. The broadcast record handles that endpoint separately.

## What already follows from published bounds

[Duchi, Jordan and Wainwright, Section 2.2](https://arxiv.org/pdf/1604.02390v2#page=5) allow a conditional kernel for every previous transcript. [Proposition 1, (8) and the remark below](https://arxiv.org/pdf/1604.02390v2#page=8) give a two-point test with $`e^\alpha-1`$ in place of $`\alpha`$ over the full range. Independent public randomness can be conditioned on since the same two alternatives work for every setting.

Take two binary laws with second-letter probabilities $t$ and $`2t`$, where $`t=1/(16\sqrt N)`$. Their TV distance is $t$. Their entropy difference is at least $`t\log((1-2t)/(2t))`$ by the binary entropy derivative. At half this last separation the testing factor in (8) is at least $`1-2(e^\alpha-1)\sqrt n\,t\ge3/4`$. Thus squared loss immediately yields $`\Omega(\log^2 N/N)`$. The same substitution with [nondecreasing indicator loss](https://arxiv.org/pdf/1604.02390v2#page=4) forces probability at least $`3/8`$ of absolute error at least half that separation on one law. Both supports have size two. [Rohde and Steinberger, Corollary 3.1](https://arxiv.org/pdf/1805.01422v2#page=11) also give a TV modulus lower bound for sequential channels in their Euclidean report setting. [Asoodeh and Zhang, Corollary 2](https://arxiv.org/pdf/2210.13386v4#page=10) display a Shannon lower bound with a squared logarithm of alphabet size.

This resolves a potentially misleading overlap. [Bravo-Hermsdorff et al., Theorem 5.1](https://papers.nips.cc/paper_files/paper/2022/file/62e5721247075dd097023d077d8e22f7-Paper-Conference.pdf#page=5) nominally gives fixed-confidence squared accuracy of order $`S^2/N`$. At $`\log N\asymp S`$ that expression coincides with the sequential risk scale. However, at fixed support two and fixed failure probability $`1/4`$, the stated sample scaling would give absolute error $`O(1/\sqrt N)`$, contradicting the preceding test for arbitrarily large $N$. [Issartel, p. 9, footnote 2](https://arxiv.org/pdf/2611.25063v1#page=9) specifically flags missing logarithms in the [entropy continuity step](https://arxiv.org/pdf/2305.07751v1#page=15). The displayed guarantee therefore cannot serve as a uniform antecedent. The [interactive tree setting](https://arxiv.org/pdf/2305.07751v1#page=2) uses bounded local supports, measures bits from users and permits arbitrary broadcasts.

For the term $B$, [Issartel, Proposition 2](https://arxiv.org/pdf/2611.25063v1#page=18) assumes a product of affine channels. [Lemma D.1](https://arxiv.org/pdf/2611.25063v1#page=30) supplies the entropy approximation input. [Kairouz, Oh and Viswanath, discussion after Theorem 3.9](https://arxiv.org/pdf/1407.1546v2#page=14) give binary randomized-response domination. VALUE explicitly uses this kind of comparison one varying pair at a time to recover a product experiment despite history dependence. This credits the ingredients without identifying an arbitrary adaptive transcript with an independent one.

## Closest precedents for the adaptive choice

- [Butucea and Issartel, Section 2.5 and Theorem 2.4](https://arxiv.org/pdf/2107.03940v2#page=9) split the sample, use vector Laplace reports, then elicit one binary reply per new user using an estimated power of that user's cell probability. The uniform quadratic bound for $`\sum_i p_i^\gamma`$ scales as $`N^{-(\gamma-1)}+N^{-1}`$ with constants depending on fixed $`\gamma\gt1`$ and a factor two in sample convention. Substituting $`\gamma=1`$ gives the constant functional. Taking $`\gamma=1+1/\log N`$ already leaves the first displayed term equal to $`e^{-1}`$ before division by the squared difference-quotient step. This estimate provides neither the cancellation needed for a Shannon derivative nor a feedback bit count. This comparison of guarantees makes no lower claim on the actual error of the power estimator.
- [Berrett and Butucea, pp. 8–9, Theorem 3](https://arxiv.org/pdf/2005.12601v1#page=8) also use binary replies with a pilot-dependent clipped direction for discrete identity testing. [Butucea, Rohde and Steinberger, Section 4, Theorem 4.1](https://arxiv.org/pdf/2003.04773v3#page=15) establish an interactive gain for an integrated squared density over smoothness classes. [Steinberger, Theorem 4.12](https://arxiv.org/pdf/2301.10600v3#page=22) gives regular local asymptotic efficiency of a two-step likelihood procedure for a scalar parameter under differentiability and consistency conditions. A scalar output functional on the full growing simplex still has nuisance parameters and a singular derivative at zero.

The distinctive upper guarantee left by these comparisons is simultaneous control of the small-cell approximation error and the pilot-dependent linear query for Shannon entropy, even when $`\log N`$ grows faster than any fixed power of $`\log S`$. Merely choosing the second channel once is established practice.

## What the published bit bounds charge

[Barnes, Chen and Özgür, interactive models, (9)](https://arxiv.org/pdf/2005.10783v1#page=10) condition on all prior reports when summing Fisher information. Their [Corollary 2](https://arxiv.org/pdf/2005.10783v1#page=12) controls squared Euclidean error for the probability vector. A lower bound on estimating that vector cannot by itself lower bound the loss of one scalar functional.

[Acharya et al., Definition 1 and (1)](https://arxiv.org/pdf/2010.06562v6#page=5) cap the output alphabet of each player while allowing past messages in the channel input. [Chen and Özgür, Section 3.1 and Remark 3.1](https://arxiv.org/pdf/2402.01895v2#page=6) bound each client's message or total writes by that client on a public blackboard. Even when replies are broadcast in these models, the next client can see the entire history. A shared random string independent of samples also cannot be counted as the data-dependent message. The missing comparison is a bound retaining the number of possible second-batch designs **after** the first reports, while allowing arbitrary reply lengths and letting the decoder keep the pilot. In particular the endpoint guarantees alone do not imply the intermediate $`2^{-2h/d}`$ dependence.

## Search boundary

I checked the [Issartel version record](https://arxiv.org/abs/2611.25063), the local archive and the earlier entropy citation search, including primary texts above. Additional OpenAlex citing-work searches covered [Barnes et al.](https://api.openalex.org/works?filter=cites:W3028490536), [Chen and Özgür](https://api.openalex.org/works?filter=cites:W4401692571), [quadratic functionals](https://api.openalex.org/works?filter=cites:W3012252387) and [interaction in local privacy](https://api.openalex.org/works?filter=cites:W2931007377). I screened titles and searched for sequential Shannon risk, adaptive linear queries, interaction, limited feedback, downlink cost, server broadcasts and pilot quantization. The [Issartel citing-work query](https://api.openalex.org/works?filter=cites:W7237252454) returned no records at search time. Coverage can lag recent results.

Reopen on a uniform sequential Shannon bound matching both terms, or a theorem that limits a single data-dependent broadcast with free uplinks and the same scalar loss. This record compares statements and direct substitutions. It adds no estimator or independent proof review. The cited check for the sequential result does not cover the broadcast claim.
