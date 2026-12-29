# When sharing binary packets helps every receiver

Comparison for the [working draft](../../preprints/MulticastSpanning.pdf), 29 December 2026.

## Which assertion is affected?

The benchmark is the common-intersection redraw in [Tsimbalo, Tassi and Piechocki, IEEE Transactions on Communications 66, 2547–2559 (2018)](https://doi.org/10.1109/TCOMM.2018.2801791). Compare [v3, equations 13–21](https://arxiv.org/pdf/1709.05477v3#page=5) and [Appendix A](https://arxiv.org/pdf/1709.05477v3#page=11).

| Conditioning | What the comparison shows |
|---|---|
| Exact incidence, including all proper subgroup counts | Six pair receivers on four transmissions contradict the lower bounds in Lemmas 3.1–3.2. Conditioning on the four crossing successes makes the two remaining successes incompatible. |
| Reception counts only | The draft proves the inequality in dimension K over the binary field, with a common sufficiently large N independent of K, receiver count and individual counts. A further condition on common size would change the assertion. |
| Independent erasures | Averaging the count-conditioned result implies the corresponding binary large-length part of Theorem 3.1. That averaged assertion was already in the literature. The four-row example says nothing adverse about this average. |

## Reproduction and attribution

All 256 assignments of four binary rows in dimension two give zero shared success. A private pair has six successful ordered assignments out of sixteen. The product of six private success probabilities is 729/262144. The [independent controls](sprints/necessary-information/runs/sb-dec27/tickets/sb-check-counts/control.md) also compute the actual count-conditioned comparison at this size. The proof uses a change of measure by the least successful receiver and a uniform relative log estimate in place of iterated positive correlation.

Searches covered the article title, multicast reliability, correlated rank events, fixed patterns, corrections and errata. The [previous citation review](sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/prior.md) traces the accepted manuscript and DOI. This pass checked v3 and the article record. An author PDF fetch was unreliable. A final typeset-text comparison, later corrections, all fields and a numerical threshold remain open. Do not describe this as a disproof of the averaged multicast theorem.

## Scope of internal review

- [Independent review](../../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-counts/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
