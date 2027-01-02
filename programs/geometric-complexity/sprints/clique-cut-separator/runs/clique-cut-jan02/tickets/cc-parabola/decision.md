# What the overlapping intervals force

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. **The tested way to add costs across restrictions fails.** Whether every polynomial lift budget fails on the full partial coloring remains open.

| Evidence | Consequence |
|---|---|
| [One graph layer](star.md) · `83ab5c0837bc9c251a558303b8fbcf9869a4bd9e` | For each graph on $m=2r-2$ leaves, the bits of place value two on a star encode the selected leaves. All other bits can stay fixed for a given selection size. Selecting an edge gives a genuine clique mixture. Every independent selection gives a strictly negative cut. |
| [Completion rank](crossing.md) · `8e0e8a490df74adb630cbaf6ea7848e506cade30` | Even if each affine exclusion chooses its own reflection order, exponentially many exclusions are necessary in the endpoint coordinates. For any real lift of size $s$ and any common choice of preimages on the required words, on each balanced split some inequality slack has minimum real completion rank $`\Omega(m/\log(2ms))`$. The same holds for a left factor of every exact shifted table at every admissible positive shift. |
| [One shared inequality](sharing.md) · `5d09f05c1250829729d63c02bb9a8276b6986461` | Any full witness can be redesigned at $`O(N^2)`$ extra cost so one designated inequality carries all the rank above two on these graph layers. Every other slack has rank at most two after completion on these layers. In the factor case the positive shift may decrease. |

The graph used in the second row is fixed before seeing the lift, is independent of the split, and exists for all sufficiently large sizes. Completion uses only required entries on its chosen layer. Missing values can be filled separately for every physical inequality. A lower bound on their number would need a reason why the same inequality cannot serve many restrictions. The third row rules out such a reason based solely on the forced ranks of this family. It takes the existing full cost as input and does not bound that cost.

The [registered test](../../../../MODEL.md#the-registered-test) keeps all encodings including cancellations and zero, with the gap unconstrained. No assumption is made on auxiliary dimension, precision or extra projected points inside the ambient polygon. The [reviewed grid comparison](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) retains one joint witness over all mixtures, ties, strict losses and the common winner. These arguments make no new claim about the direct cost $B$ or $V$, impose no fixed margin and do not use the historical fixed-scale lemma. The direct target of order $`D^{3/2}`$ up to logarithms remains open.

## Next test and verification

Retire the count of high-rank readings on the star layers as a route to an unrestricted bound. A distinct test would seek restrictions where the same required input participates in incompatible rank demands. Before charging those demands, allow the designer to add any polynomial lift accepting only genuine corners and set all old slacks to zero on its accepted rows. The [simultaneous construction](sharing.md#one-redesign-of-a-full-witness) gives that test on an entire family.

The three notes give replay commands and sources. The nine Lean declarations check local identities, the diagonal count and parts of the upper control. The covering, sampling and global polyhedral arguments remain hand proofs. The exact Python checks are finite. The primary comparisons and search limitations are in [the attribution record](crossing.md#evidence-and-attribution). No independent verdict or priority claim is made.
