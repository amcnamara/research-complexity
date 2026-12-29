# The price of composing two one-way protocols

Comparison for the [working draft](../../preprints/CommunicationChains.pdf), 29 December 2026.

## Scope of the comparison

The price is the worst, over legal finite tasks with fractional weight at most W, of the best larger message length in the redesigned chain. Public coins and fixed length caps are part of the result. The upper bound needs a factored promise. The lower example hides the placement even from the final reader.

## Methods and earlier questions

- [Du, Mitzenmacher, Woodruff and Yang, Theorem 3.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) compare protocols with different numbers of players. Here at fixed reader input the allowed supplier and observer pairs form a complete product. A promise that couples those two parties cannot be substituted directly.
- [Sağlam and Tardos, Theorem 2](https://arxiv.org/pdf/1304.1217v1) lower-bound one-round exists-equal. A hidden placement can be described in the second message, so a one-round lower bound by itself leaves open the optimal chain.
- [Chen, Papadimitriou and Peng, Lemma 3.4](https://arxiv.org/pdf/2204.10830v1) give a one-cell distributional comparison at asymmetric budgets. The present lower bound optimizes the larger message while controlling the weight of the first relation. The independent comparison [details the differences](sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/comparison.md).
- The synchronization uses the Block–Novikoff mistake bound as presented by [Freund and Schapire, Theorem 1](https://cseweb.ucsd.edu/~yfreund/papers/LargeMarginsUsingPerceptron.pdf). The use of a common prediction table across all observers is the application. The earlier [return argument](sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md) supplies the auxiliary transcript.
- [Hons, Theorem 2](https://arxiv.org/pdf/2502.20461v2#page=2) supplies a dimension comparison in the near-boundary estimate. The unit-weight transition is a separate statement from the growing-weight exact-second theorem. See the [threshold comparison](sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/comparison.md).

## Search limits

Searched one-way chains, separate cuts, product promises, asymmetric indexing, hidden placement and randomized sparse disjointness. Classical mask, selection and dimension inequalities are credited as inputs. Verify exact promise and message visibility before any claim of priority. The growing-weight result with noisy second message remains outside this paper.

## Scope of internal review

- [Upper bound](../../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-scale/review.md)
- [Placement lower bound](../../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-placement/review.md)
- [Critical error](../../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-unit/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
