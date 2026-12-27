# Source comparison and limits of the search

**Validity and priority are separate.** The source already states the desired bound in full. The question is whether it holds under the specified averaging and which arguments can establish it. The results here supply sufficient hypotheses and an independent analysis of the inference. I found no published correction or alternative proof resolving the entire question. This is a search result only. Priority of the restricted proofs is unresolved.

## Exact statement and the gap

I used [Tsimbalo, Tassi and Piechocki, arXiv:1709.05477v3](https://arxiv.org/abs/1709.05477v3), last revised 31 January 2018. The [Bristol institutional record](https://research-information.bris.ac.uk/en/publications/reliability-of-multicast-under-random-linear-network-coding/) identifies the journal version in IEEE Transactions on Communications, volume 66, pages 2547–2559, [DOI 10.1109/TCOMM.2018.2801791](https://doi.org/10.1109/TCOMM.2018.2801791). I checked the same theorem number and equation in the [accepted manuscript, PDF page 6](https://research-information.bris.ac.uk/ws/portalfiles/portal/145875536/Andrea_Tassi_Reliability_of_Multicast_under_Random_Linear_Network_Coding.pdf#page=6). The version used for mathematical locators below is the requested preprint. I did not check every line of the typeset journal version.

* [Pages 4–5, (13)–(16)](https://arxiv.org/pdf/1709.05477v3#page=4) fix the numbers of receptions of different incidence types. Lemma 3.1 bounds simultaneous full rank by the product of marginals. Lemma 3.2 first conditions on the rank of the common rows. Both lower bounds fail for [the fixed six-pair pattern](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails) at `ac8651399a47642063aac504e54cbd8fb1a58969`.
* [Appendix A, page 11, (42)–(45) and the subsequent iteration](https://arxiv.org/pdf/1709.05477v3#page=11) need a conditional correlation step. Unconditional pairwise comparisons do not license arbitrary further conditioning. Given success for the first four pairs in lexicographic order, the two remaining tests each pass with conditional probability $1/2$ and cannot pass together. The [fixed-pattern proof here](flags.md) uses unconditional two-recipient comparisons only where no third test depends on the value being split.
* [Theorem 3.1, pages 5–6, (17)–(21)](https://arxiv.org/pdf/1709.05477v3#page=5) is the non-systematic, erasure-averaged assertion. Its probabilities of erasure are $\epsilon_j=1-p_j$ in this ticket. The mask counting in (18)–(19) retains the common count. The [independent inversion](fibers.md) recovers that count exactly. Replacing the fixed-pattern probability by the conditional redraw before summing calls on the failed lemma. A failure at one pattern gives no sign after summing. For the very counts in the obstruction, averaging even at common count zero reverses the sign. No claim is made here about the systematic transmission formula.

## Other primary comparisons

[The Decoding Success Probability of Sparse Random Linear Network Coding for Multicast, Section II](https://arxiv.org/pdf/2010.05555#page=3) formulates the recovery probability at a receiver. [Exact Decoding Probability of Sparse Random Linear Network Coding for Reliable Multicast, PDF page 10](https://arxiv.org/pdf/2108.11659#page=10) concerns a single matrix rank probability. Neither calculation at those locators supplies a simultaneous bound conditional on a shared matrix. [On Vector Random Linear Network Coding in Wireless Broadcasts, Sections 2–3](https://www.mdpi.com/1099-4300/27/6/559) studies a broadcast with initial original packets and completion delay. A single-receiver delay estimate does not compare these two joint probabilities at fixed $N$.

For the [counting step](promotion.md), the distinction is between ordinary log-concavity of one sequence and a comparison with an **extra prescribed vector**. [Cao, Chen, Li and Wu, Theorem 3.2](https://arxiv.org/pdf/2601.03809#page=6) compare complementary independent-set partitions in a single matroid. Here one side gets an extra vector and the other does not. [Correlation bounds for fields and matroids, Theorems 5 and 6](https://arxiv.org/pdf/1806.02675#page=3) distinguish an approximate pair inequality from a stronger bound with two free elements. Also, [Zhao and Zhou, Theorem 1.3](https://arxiv.org/pdf/2611.15512#page=3) concerns the Rayleigh inequalities for two distinct elements at positive weights and rank or corank at most three. The coefficient and adjacent-size comparisons used in this ticket have different quantifiers. [Explicit rank-three failures](obstruction.md) disallow the general extension proposed here. They do not challenge those published statements.

The product, conditioning and covariance proofs use elementary inequalities including Jensen, arithmetic-geometric mean, the finite character identities and positive correlation of increasing functions on independent bits. The [responses note](responses.md) gives the bit induction. None of those background principles is a priority claim.

## Search record

I searched the [shared academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and the published program and paper indexes, including semantic searches on network coding and on spanning-set correlation. Search terms included the target title and identifiers, multicast, full rank of correlated random matrices, random linear network coding, negative correlation, matroid independent counts, free extensions and Dowling's conjecture. I checked web results for the theorem number, errata, corrections, improved bounds and later citations, and looked at primary statements rather than relying on search snippets. The local graph used S2AG CS v2 of 10 November 2026, arXiv release 316 through 25 December 2026 and July 2026 Crossref links to arXiv. The S2AG slice restricts both endpoints to CS, citing years to 2020 or later and abstracts to 2018 or later.

The following are discovery counts from `graph/ontology.py scholar cite` with both directions requested. A missing identifier or edge is not evidence of nonexistence.

| Identifier | S2AG citing records | S2AG references |
|---|---|---|
| `arxiv:1709.05477` | 24 | 0 |
| `doi:10.1109/TCOMM.2018.2801791` | unresolved | unresolved |
| `arxiv:2010.05555` | 5 | 18 |
| `arxiv:2108.11659` | 2 | 19 |
| `doi:10.3390/e27060559` | 3 | 25 |
| `arxiv:2601.03809` and `arxiv:2611.15512` | no S2AG identifier | no S2AG identifier |

The DOI and preprint paths were checked separately for the target. Partial journal access, the missing DOI match, incomplete citation links and the restricted snapshots leave other corrections or prior arguments possible. The assigned primary claim is still open here beyond the proved cases.
