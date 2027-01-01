# Decision and replay for the fixed comparison body

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · candidate.** The unrestricted dichotomy is open. I improve the upper bound on the joint price and separate one natural restriction from a general payment on the same actual sublists. The comparison body is unchanged throughout.

## Result to check first

At `273db730e75cc3bf685405d9e400549708b6bf67`, [centers](centers.md) gives

```math
         2p+\lambda,\quad B(n)
                      \ \le\ \exp(O(n^{1/4}\log(n+2))).
```

Here $p$ counts the supplied flags lift and $`\lambda`$ counts signed dimensions on the old supports plus nonnegative generators paying all excess. One physical negative polytope, its whole lift, and one nonnegative factorization work on every actual mixture and every paired column. There is no bound on coefficients, dilution or bit lengths of the final real factors. No success probability or approximation is left in the payment. The finite bit cost concerns the tests used to build it. $`B(n)\le V(C_n)`$ gives no corresponding upper bound on $`V(C_n)`$.

The [previous bound](../tp-escape-plane/plane.md) had exponent $`O(n^{1/3}\log n)`$. The [joint review](../tp-check-joint/review.md) at `53f6538e6` concerns that claim. The [grid review](../tp-check-grid/review.md) and [support review](../tp-check-shrink/review.md) also concern their own pins. **None is an independent check of this new exponent.**

The suggested adverse test is a mixture with positive weights at many widely separated scales. A single approximate reference law followed by removal of all small atoms would lose exact boundary behavior. The center argument instead preserves every real violating word at zero allowance. At a genuine input one retained matrix bounds the hit count on squares for at least half the as-yet unpaid mass. The same low degree is used again with the retained inequalities. Only the grid separation scale determines when to stop. Review should check these points in order.

1. The penalty and additive accuracy in [the center construction](centers.md#constructing-the-next-matrix-or-certifying-acceptance) have to preserve **every** actual violation, including threshold equalities. Only the small second moments are rounded. No average over simultaneous decreases is used.
2. The negative error of the cap has to be bounded for each previously paid mask under **every** later query. The interpolation estimate uses only the proof coefficients of [the hit identity](../tp-escape-plane/hit.md) at `1bc52e44d`. The signed gap and all rational matrix data have the indicated bit costs.
3. All the initial readings through the last positive round are tested on a successful copy. The [wire calculation](wires.md) at `cf4cdcf12` charges one demand per slot and at most two nonnegative excess terms per gate, with the exact two-product displacement on old slots. It uses [the grid](../tp-escape-residual/grid.md#statement) at `aacbdcb52`, [the forced bits](../../reports/2027-01-01-forced-bits.md#one-outer-body) and [the initial block transfer](../../reports/2027-01-01-patches.md#one-fixed-outer-body-from-all-initial-blocks) at `8bd9ff454`. The physical conclusion uses the specified inner body argument including every unmarked row, every extra vertex, all ties and all strict losers.

## What changes under restrictions

| Evidence | Decision | Boundary |
|---|---|---|
| [One face](face.md) at `f07d6d668` | Polynomial cost is equivalent on the retained winners and one row per offending relative facet, with slots tied at a single center. | The smaller lists still have unrestricted cone cost. |
| [Tilted layers](neighborhood.md) at `805d36b61` | A polynomial change works across entire neighborhoods on which an interval scheme is expensive. | The three sufficient sign conditions can fail together. |
| [Interval proofs](intervals.md) at `185c06abb` | The indicated sparse mask and full word degree lists with separate interval guarantees require $`\exp(\Omega(r^{1/3}\log r))`$. | A global test can use constraints across intervals. |
| [Places](places.md) at `50bd0d435` | Even with integer decoded coordinates, polynomial lift cost requires $`\Omega(r^2)`$ protected bits at each stated internal place in either sign. | All those bits are supplied in the original binary test. |
| [Responses](responses.md) at `dc3053537` | Some translated responses require superpolynomial positive semidefinite rank in the winner and word indices. | A physical column may depend arbitrarily on both. |
| [Ordering](order.md) at `c988d6d71` | A single law-dependent permutation admits a fourth-root square proof on all prescribed slices. | No cheap supplier is assumed in the unrestricted result. |
| [Multiplier](multiplier.md) at `bc381aaec` | On actual sublists, the rank of a common word multiplier plus the nonnegative rank of the excess is $`\exp(\Omega(r^{1/3}))`$ or greater. | The unrestricted cone need not pay the rank of this quotient. |
| [Span recovery](spans.md) at `ba1121648` | One polynomial change on all marked rows works for a choice of those very winners, and for the stated identifiable spans. | The joint lower test already uses equal weights. The upper test covers arbitrary weights in the family. |
| [Rank](rank.md) at `30ead38db` | For moment rank at most $h$ and all segments to uniform, cost is $`k^{O(1)}\exp(O(h^{1/4}\log(h+2)))`$, including open perturbations. | At general rank this still allows superpolynomial cost. |

A useful threshold for another test is the factor $8l$ in the retained ellipsoid, where $l$ counts effective moment directions including the constant. This factor gives a count cap on the order of $`\sqrt l`$ and the proof uses square degree on the order of $`l^{1/4}`$. A constant bound in the required directions would suffice for polynomial cost by this argument. The [marked facet test](cap.md) shows the linear loss is necessary for uniform domination over inputs, even for arbitrary allowed centers. A better argument could exploit the absence of actual violations specifically on genuine inputs. A lower bound must also allow decreasing the slots in different ways, since the multiplier restriction fails on the polynomial example.

## Formal and finite checks

The Lean toolchain is 4.19.0 at `6caaee842e94` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All 30 printed declarations passed with trust zero and warnings as errors. The reported axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Flags.lean](Flags.lean) checks nine steps including shared wire demand, projection, the two anchors and cap arithmetic. [flags.py](flags.py) checks 510 wire payments, 33,024 word projections, 3,582 mask projections and further finite face and interval cases.
* [Centers.lean](Centers.lean) checks nine steps including the threshold arithmetic, scalar consequence of determinant expansion, localization, sums of errors, weighted halving and the ordering identity. [centers.py](centers.py) checks 3,072 signed grid readings, 192 surviving violations, three matrix updates, 1,152 tensor evaluations, 99 interpolation tests and 546 residual steps, including deliberately unequal weights.
* [Matching.lean](Matching.lean) checks six statements including cross intersections and the exponent controlling repeated color requirements. [matching.py](matching.py) checks 12,288 marked signs, 6,561 colorings, 1,296 ordered pairs of a nontrivial matching, inclusion moments and threshold rounding.
* [spans.py](spans.py) checks 480 prefix patterns, the dual product identity, five independent coordinate product examples and 729 recovered projector entries. [Rank.lean](Rank.lean) checks six statements including the score on a two-exchange ball and the scalar floor and projection error bounds. [rank.py](rank.py) checks 140 compressed moments against direct uniform expectation, three ball spans, 56 positive scores and 486 projector entries with and without a dominant uniform background.
* [cap.py](cap.py) checks 160 word formulas, five large parameter choices and 21,143 pair incidences across 373 lines for the uniform domination limitation.

The geometric transfers, interval symmetrization, full spectral and determinant arguments, the cap identity, rectangle estimate, bit theorem, matrix constructions, asymptotic bounds and compilation to one physical lift rely on the indicated hand proofs and external results. The finite checks run specified small examples. They do not build an optimizer or verify the general inequalities by computation.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags
for name in Flags Centers Matching Rank; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean") || exit 1
done
for name in flags centers matching spans rank cap; do
  python3 -B "$d/$name.py" || exit 1
done
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```


## Source comparisons and coverage

Priority remains open. The claims to compare are the reuse of successive retained matrices on one negative word test, the extension to low moment rank and uniform segments, and the joint rank obstruction with the matching and coloring argument. No new general semidefinite optimization or design theorem is required.

* [de Klerk and Vallentin, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2) state the rational feasible-point estimate with Frobenius radii used in the proof. The explicit rational interior point and mesh in the present test are required. Symmetry of the instance is not assumed. [Bortolotti and coauthors](https://arxiv.org/abs/2509.06928) discuss bit size in symmetric Archimedean formulations, a different premise.
* Determinant growth and variance control are classical in experimental design. Compare [Kiefer and Wolfowitz](https://doi.org/10.4153/CJM-1960-030-4) and [Wynn's sequential design abstract](https://doi.org/10.1214/aoms/1177696809). Here the added object is a regularized second moment of a feasible functional of one stage, the score includes an allowance penalty and the consequence is a matrix of constraints used at **later** stages. The finite determinant estimate is proved directly. I did not verify all the historical design editions.
* For symmetric quadratic square degree compare [Kaniewski, Lee and de Wolf, Theorem 14](https://homepages.cwi.nl/~rdewolf/publ/qc/query_expectation-arxiv.pdf#page=9), [Lee, Prakash, de Wolf and Yuen, Theorem 1.1](https://arxiv.org/pdf/1601.02311#page=3), and [Kurpisz, Potechin and Wirth, Theorem 1](https://arxiv.org/pdf/2107.04100#page=3). The use of an ambient count cap on squares is from the [earlier proof here](../tp-escape-plane/hit.md). We obtain such caps from the evolving geometry. The positive semidefinite obstruction needs [Lee, Raghavendra and Steurer, Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17) with its quantitative dependence, as opposed to a constant fixed separately for each function.
* The support comparison is related to [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=19), [Gál, Lemma 3.3 and Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Gal-span-programs.pdf#page=4) and [de Oliveira Oliveira and Pudlák, Section 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.3/LIPIcs.CCC.2017.3.pdf#page=4). For cone lifts compare [Gouveia, Parrilo and Thomas](https://arxiv.org/abs/1111.3164). The physical costs here come from the particular pair of lists, including unmarked rows via the original slack terms.
* The [single-place calculation](places.md) uses [Sinha, Theorem 1.3](https://arxiv.org/pdf/1711.10145#page=4) with the stated sparsity condition. Compare the mixed-integer framework of [Cevallos, Weltge and Zenklusen](https://arxiv.org/abs/1712.02176). Our rounding uses the affine span of the required witnesses under a particular partial integrality condition. The [multiplier lemma](multiplier.md#two-tables-with-very-different-ratios) uses the rectangle case of [Braun, Fiorini, Pokutta and Steurer, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10). [Sergeev](https://arxiv.org/abs/2607.27014) considers the covering and partition ranks for unique disjointness. In our lemma the comparison is between two matrices, with a variable common multiplier and no upper bounds away from the one-hit pattern.
* [Kueng and Tropp, Theorem II](https://arxiv.org/pdf/1907.13603#page=5) address the exact binary decomposition problem under their Schur independence assumption. [Kolomvakis and Gillis, Section 3](https://orbi.umons.ac.be/bitstream/20.500.12907/45473/1/30%20Robust%20Binary%20Component%20Decompositions.pdf#page=3) consider additive noise in asymmetric decomposition. In the current argument the perturbations are constrained by a generating cone and short comparisons. [The rank bound](rank.md) avoids individual component recovery altogether.

On 1 January 2027 I searched the program index and cumulative semantic history by operation, including anchored normal cones, binary separators, extension complexity, determinant and ellipsoid moment tests, cardinality caps, common multipliers, disjointness and projected moment rank. The cumulative local graph warned that it was stale. I checked the relevant program files directly, including the [threshold comparison](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/blocks.md), [layers](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md), [deletion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md), and the in-sprint dependencies linked above. The scoped program index was updated after each publication.

Offline `scholar find` queries covered symmetric quadratic squares, moment matrices, optimal design and ellipsoids, Hadamard quotients and nonnegative ranks, and binary component decomposition. Citation and reference searches with `scholar cite --all` included the following pairs of identifiers where available.

| Preprint | Published or alternate identifier |
|---|---|
| `1411.7280` | `10.1007/978-3-662-47672-7_62` |
| `1601.02311` | `10.4230/LIPIcs.CCC.2016.17` |
| `2107.04100` | `10.4230/LIPIcs.ICALP.2021.90` |
| `1411.6317` | `10.1145/2746539.2746599` |
| `1507.03549` | `10.1137/15M103114X` |
| `1111.3164` | `10.1287/moor.1120.0575` |
| `1711.10145` | `10.1137/1.9781611975031.104` |
| `1204.0957` | `10.1287/moor.2014.0694` |
| `1907.13603` | `10.1137/19M1278612` |
| `1712.02176`, `2509.06928`, `2607.27014` | Unresolved alternate editions |
| Other searches | `10.1109/ICASSP49357.2023.10096739`, `10.4153/CJM-1960-030-4`, `10.1214/aoms/1177696809`, `10.1007/s00037-020-00196-6`, `10.1145/3337787`, `10.4230/LIPIcs.CCC.2017.3`, `10.1007/s000370100001` |

The graph reported S2AG CS v2 on 10 November 2026 with CS-to-CS citations from 2020 and abstracts from 2018, Crossref to arXiv in July 2026, arXiv metadata through 29 December 2026 and selected later updates. The rectangle paper also had an OpenAlex supplement dated 30 December 2026. The design papers and the binary component journal identifier were absent in these lookups. Some conference and preprint entries were unlinked, including the 2016 and 2017 CCC editions above. Web checks of primary statements and related abstracts supplement those hits. Neither graph coverage nor this author's verification establishes novelty or an independent verdict.
