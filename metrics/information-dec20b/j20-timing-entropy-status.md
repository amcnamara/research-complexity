# External status of Issartel’s local entropy question

TIMING · `j20-timing-entropy-status` · 20 December 2026 UTC · start `d150e7c15`. Exposure before the search was the ticket and title of [VALUE’s claim](j20-value-private-entropy.md) at `a619a6778`. The predicted failure of fixed-power estimates was lack of uniform control at the Shannon limit.

**Finding.** I found no earlier or subsequent theorem giving the requested upper bound in the searched literature. The [question in the preprint](https://arxiv.org/pdf/2611.25063v1#page=12) explicitly suggests polynomial estimation. The local channel also has a direct precedent. What appears to remain for a new result is the simultaneous, uniform statistical guarantee. VALUE’s theorem as stated answers that question. [CHECK’s independent review](j20-check-private-entropy.md) at `f0732f528` reports confirmation. This record compares sources and statements only. Priority remains open.

## The comparison that decides coverage

[Issartel v1, Section 1.1, Remark 1 and (2), pp. 3–4](https://arxiv.org/pdf/2611.25063v1#page=3) takes $n$ independent samples from any distribution $p$ on $S$ symbols, allowing zero entries. Each user applies a fixed kernel to their own datum. Reports are conditionally independent. Each event has probability on one input at most $`e^\alpha`$ times its probability on any other. The output spaces can be arbitrary measurable spaces. There is no budget on bits or precision. The risk takes an infimum over such noninteractive mechanisms and decoders of the worst expected squared error over $p$.

Write $`N=n\alpha^2`$ and $`H(p)=-\sum_i p_i\log p_i`$ with natural logs and $`0\log 0=0`$. [Section 4.5, Corollary 3 and following paragraph, pp. 11–12](https://arxiv.org/pdf/2611.25063v1#page=11) give a lower bound by a universal positive constant times

```math
 B(S,N)=\frac{S^2}{N(\log S)^3}
       +\frac{S}{N}\log^2\left(\frac{eN}{S}\right).
```

The open question asks for an upper bound by a universal multiple of this expression. One constant and one threshold $`S_0`$ must work for every $`S\ge S_0`$, $`0\lt\alpha\lt1`$ and $`N\ge S^2\log S`$, with no upper cutoff on $N$. VALUE (1) has precisely these quantifiers. A pilot used inside the decoder after fixed sample splitting does not change the channel seen by later users.

[Issartel, Proposition 1 (13), p. 10](https://arxiv.org/pdf/2611.25063v1#page=10) gives a noninteractive plug-in guarantee from an $S$-dimensional real Laplace report per user. Its upper expression up to constants is $`U=\min\{(\log S)^2,S^2\log^2(e+N)/N\}`$. Take $`\alpha=1/2`$ and round the required sample counts upward.

| Effective sample size before rounding | Dominant term of $B$ | Order of $U$ | Order of $`U/B`$ |
| --- | --- | --- | --- |
| $`S^2\log S`$ | First, $`(\log S)^{-4}`$ | $`\log S`$ | $`(\log S)^5`$ |
| $`e^S`$ | Second, $`S^3 e^{-S}`$ | $`S^4 e^{-S}`$ | $S$ |

These are gaps between guarantees. They do not lower bound the actual error of that estimator. The fixed-alphabet asymptotics after Corollary 2 also allow constants depending on $S$.

## What transfers from previous work

- **Private Shannon estimation.** [Bravo-Hermsdorff et al., NeurIPS 2022, Theorem 5.1, p. 5](https://papers.nips.cc/paper_files/paper/2022/file/62e5721247075dd097023d077d8e22f7-Paper-Conference.pdf#page=5) states additive error $`\varepsilon`$ with probability at least $`1-\delta`$ using $`O(S^2\log(1/\delta)/(\alpha^2\varepsilon^2))`$ samples. [Appendix A of the arXiv version](https://arxiv.org/pdf/2305.07751v1#page=15) invokes private distribution learning and entropy continuity. [Issartel, p. 9, footnote 2](https://arxiv.org/pdf/2611.25063v1#page=9) flags omitted logarithms in that conversion. Even taking the displayed claim at face value, at the first row above its nominal fixed-confidence squared accuracy scales as $`1/\log S`$. The target mean squared error would imply fixed-confidence squared accuracy of order $`1/(\log S)^4`$ by Markov’s inequality. The constant-bit application following Theorem 5.1 concerns constant support. [Asoodeh and Zhang, Corollary 2, p. 10](https://arxiv.org/pdf/2210.13386v4#page=10) gives a Shannon lower bound only.
- **Private powers.** [Butucea and Issartel, Theorems 2.1, 2.3 and 2.4, pp. 7–9](https://arxiv.org/pdf/2107.03940v2#page=7) give noninteractive plug-in and threshold estimates with exponent-dependent controls and a sequentially interactive improvement for $`\gamma\gt1`$. The power sum $`\sum_i p_i^\gamma`$ is one at $`\gamma=1`$. Shannon entropy is its negative derivative there. A bound for fixed powers gives neither a uniform difference quotient bound after division by $`|\gamma-1|`$ nor the error of a growing-degree weighted combination of estimates.
- **Polynomial method.** [Wu and Yang, Theorem 1, p. 3](https://arxiv.org/pdf/1407.0381v3#page=3) give the nonprivate scale $`(S/(n\log S))^2+(\log S)^2/n`$ in the relevant large-sample regime. [Their estimator (21)](https://arxiv.org/pdf/1407.0381v3#page=10) use counts and factorial moments. Replacing $n$ by $N$ cannot supply those observations. [Wihler, Bessire and Stefanov, Proposition 3.1](https://arxiv.org/pdf/1209.2575v4#page=6) supply deterministic Chebyshev coefficients. [Collier and Comminges, Theorems 1–2](https://arxiv.org/pdf/1908.11070v1#page=5) treat a Gaussian sequence with independent noise. Neither controls the combined error of estimating many powers from private vector reports.
- **Report alphabet.** VALUE uses one vector of $S$ signs per sample with independent private tapes and no shared coins, hence $S$ bits and $`2^S`$ possible reports. Encoding plus as one, the stated law $`2^{-S}(1+\beta z_i)`$ for input $i$ has the form of [Wang, Blocki, Li and Jha, USENIX Security 2017, Section 4.3, Theorem 6](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-wang-tianhao.pdf) with unary encoding probabilities $`(1+\beta)/2`$ on the marked coordinate and $`1/2`$ elsewhere, $`\beta=\alpha/4`$. This is the general unary family. [Acharya and Sun, Theorem 1, p. 8](https://arxiv.org/pdf/1905.11888v1#page=8) even allow a one-bit noninteractive report with user-specific kernels for distribution estimation. Their squared Euclidean distribution loss does not directly supply the entropy risk above. Communication optimality remains a separate question.

## Search limits and reopening condition

The [arXiv record](https://arxiv.org/abs/2611.25063) showed v1 of 18 November 2026. On 20 December the [OpenAlex citing-work query](https://api.openalex.org/works?filter=cites:W7237252454) returned zero records. I also screened title metadata from the citing-work queries for [Bravo-Hermsdorff et al.](https://api.openalex.org/works?filter=cites:W7133246511), [Butucea and Issartel](https://api.openalex.org/works?filter=cites:W3213155143), [Asoodeh and Zhang](https://api.openalex.org/works?filter=cites:W4396782890) and [Wu and Yang](https://api.openalex.org/works?filter=cites:W2963608890), 330 distinct returned work IDs across pages, with selected full texts checked above. I searched by title, author, local differential privacy, noninteractive Shannon risk, large alphabets, private power sums, additive functionals and polynomial approximation. The local archive query was `python3.13 -B graph/search_archive.py '"Issartel" "entropy"' --source note --limit 6`.

Indexing lag, alternate records and unindexed manuscripts limit this finding. Reopen for a source proving the uniform upper bound in this experiment or a transfer theorem yielding it directly, including the large-$N$ regime. A result for small $N$, interactive channels or a tight bit cap can have separate value. This check makes no claim about those problems.
