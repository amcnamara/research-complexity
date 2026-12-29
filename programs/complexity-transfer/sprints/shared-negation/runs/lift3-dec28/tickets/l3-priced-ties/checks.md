# Evidence and boundaries of the comparison

**GUARD · reuse · candidate.** The obstruction is for the restricted uses of paid information in [the query test](queries.md), [the interval relaxation](relax.md) and [the shared receiver](reuse.md). The conditional-price criterion, variable-price vote and cost substitutions are separate implications. There is no independent review of these new claims here.

## Replay

From the checkout root in the workspace with the pinned adjacent Lean packages run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-priced-ties
git diff --exit-code 1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2 -- "$d/../../reports"/{MiddleMasks.lean,middle_masks.py,2026-12-29-044629-masks.md}
for file in corners compare vote ties ../../reports/middle_masks; do python3 -B "$d/$file.py"; done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  for file in Corners Compare Vote Ties ../../reports/MiddleMasks; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
```

The Lean invocation uses version 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and fatal warnings. The comparison of the prior transfer files uses `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. The local Lean declarations all have axiom reports. The reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| File | Local formal coverage | Finite control |
|---|---|---|
| [Corners](Corners.lean) | Four claims on mark insertion, the constrained assignment charge, product error and one normalized duplication | [corners.py](corners.py) checks 4,080 inversion and tail instances and 2,401 mixed moments on 32,768 toy arrays. In 2,097 cases the independent value is strictly too small. Also 32,768 product checks. |
| [Compare](Compare.lean) | Five claims on displacement, width failure, two signs, common ties and sums of complex terms | [compare.py](compare.py) tests 24,720 tie comparisons, 158,764 displacements and 1,375 Chebyshev approximations. In 7,332 cases dropping the open-tail term fails. |
| [Vote](Vote.lean) | Six claims on the thinned mean, parity choices, level lengths, squared bounds, surviving gap and positive carry | [vote.py](vote.py) tests 9,660 thinning cases, 930 compactions, 31,365 schedules and 64,560 carries. Always keeping the odd positions biases 832 examples. |
| [Ties](Ties.lean) | Five claims on the sharp centering bound, adjacent count ratios and choice by a ratio of sums | [ties.py](ties.py) tests 7,986 imbalances, 121 sharp cases, 5,978 adjacent ratios, 590 tails and 2,574 even-cut comparisons. In 243 odd cases the error is at least half the displacement. |
| [Original reduction](../../reports/MiddleMasks.lean) | Eight earlier claims including the guard grid, target preservation, added rows and dimensions | [middle_masks.py](../../reports/middle_masks.py) checks 626,388 configurations, 2,838,301 potentially live guesses, 31,215 blocked with uncontrolled nullity, 74,963 linear maps and 152 short-support estimates. |

These are finite accounting and identity checks. In particular a small toy matrix is **not** an asymptotic instance of the admissible family. The truncation and simultaneous concentration proof, repeated complex Cauchy argument, joint quantifiers on one matrix, tail comparisons, approximation arguments, minimax and sampling proof, physical implementation and resulting powers are hand arguments. The quoted formula theorem and reviewed constructions are explicit inputs. No search procedure, evaluation on a live instance or class separation is supplied.

## What changed locally

* [Counted exteriors](../l3-counted-exteriors/result.md) at `63b00d385075cd58aa711ce6c6d967675db74e4c` gives the two extreme sign laws, concentration on small assignments, the displacement cost, a partition comparison and paid trial routing. The marginal estimate by itself gives no control of a product in which each factor can read almost the entire input. Here the joint moment estimate and a second concentration step give that control. The exterior remains a free choice **after** the laws.
* [Dispersion](../l3-distinguishing-span/dispersion.md) at `78af04988c394aacc113a1a3e5aae390815cff9f` uses a common base, conditional reversals, and a bounded adaptive raw tree after freezing a signal vector. The present criterion allows a threshold of signals each reading an entire complementary block union and all raw inputs again. It requires the stated representation of the receiving calculation. The two tests are different.
* [Image decisions](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` give the earlier trial. The [subsequent width review](../l3-review-width/review.md) at `799403e877bde559ed06c6eb1d52d21765f54b8e` covers the faster label changes used in (32). The [joint exact price](../l3-shared-amplification/result.md) and [fixed producer](../l3-common-laws/laws.md) are separately identified in [the transfer](transfer.md#endpoints-and-scope). Their cheaper joint or internal prices do not establish the hypothesized conditional margin at the single-test price. Our comparison neither revises their arguments nor gives them a review verdict.

## Primary comparisons

**Moments and cylinders.** Özen's [Main Theorem 1.1](https://www.m-hikari.com/ija/ija-2017/ija-1-4-2017/p/ozenIJA1-4-2017.pdf#page=2) computes covariance of two inverse field-size powers of submatrix ranks. The earlier [Özen and Klyachko publication](https://doi.org/10.1016/j.ffa.2009.03.002) is a related lead whose complete text was unavailable in this check. Here the functions are centered events involving a mark and exact nullities at **many** overlapping masks. Equation (3) counts dependencies between lists of basis vectors. The argument to (6) uses the classical cylinder Cauchy calculation, compare [Lee and Shraibman, Lemma 13](https://arxiv.org/pdf/0712.4279#page=13) and [Chattopadhyay and Ada, proof of Lemma 4.2](https://arxiv.org/pdf/0801.3624#page=9). Our distribution becomes product on the blocks after conditioning the counts and remaining pattern. The proof separately pays for the conditional density and for choosing all the blocks after fixing the matrix.

**Query approximation.** The outside ingredient in (21) is [Theorem 2 of the read-many formula paper](https://arxiv.org/pdf/1112.0548#page=5), including the [formula evaluation bound](https://arxiv.org/pdf/1005.1601) for the square root of formula size. It applies to AND, OR and NOT formulas, with repeated inputs and unbounded fan-in AND and OR. [Beals et al., Lemma 4.2](https://arxiv.org/pdf/quant-ph/9802049#page=5) gives the multilinear probability polynomial. The path estimate in this ticket also needs coefficient control, correlation under the two slice laws and complementary answers for an approximate traversal. The elementary threshold, OR and AND arguments are independent of this literature input.

**One vote.** [Ben-David and Blais, Theorem 7.1](https://cs.uwaterloo.ca/%7Eeblais/assets/pdf/minimax.pdf#page=45) give one distribution hard across biases for randomized circuits, with a squared bias dependence up to logarithmic factors. Their section counts one plus gate count in expectation and allows unbounded fan-in. Here the two laws prescribe opposing conditional populations. We use finite minimax on normalized deterministic tests and ask for one exact positive binary circuit. For a linear leading price we use the random odd/even compression described by [Karnin, Lang and Liberty, pages 3 and 6](https://arxiv.org/pdf/1603.05346#page=3), credited there to [Agarwal et al.](https://doi.org/10.1145/2500128). Direct access to the original mergeable summaries text was unresolved. Our levels have fixed group lengths chosen to bound the **sum of all gates** and the squared increments simultaneously. The weighted carry method is related to [Beimel and Weinreb, Figure 2 and Theorem 2.5](https://www.cs.bgu.ac.il/%7Ebeimel/Papers/monoCCC.pdf#page=5). Keeping a power of two on the final compacted sum injects its many bits at just one carry level. This accounts for the free raw wire convention. The rate centering and the two displaced tails in (23)–(28) are additional conditions specific to clipping.

## Search boundary

Searches used the published program records and cumulative semantic index, including terms for separated rank moments, overlapping submatrices, cylinder intersections, multiplicity of raw bypasses, unequal price, weighted votes, compactors and approximate degree. I checked the underlying local arguments above against the cited revisions. The graph is a discovery tool. It reported a stale local shard and stale DOI vectors, with vector support on only some collections. I supplemented those searches with the offline academic graph and direct paper checks.

The academic snapshot reports S2AG CS v2 of 10 November 2026, CS-to-CS edges with citing year from 2020 and abstracts from 2018, Crossref to arXiv of July 2026 and arXiv metadata through 25 December 2026. For replay use `python3 -B graph/ontology.py scholar cite ID --direction both --limit 2` with the following groups of identifiers. Results are samples of the two directions. Several reference lists are empty.

* For rank covariance use `doi:10.12988/ija.2017.728` and `doi:10.1016/j.ffa.2009.03.002`. The first had no resolved hit. For cylinders use `arxiv:0712.4279`, `doi:10.1007/s00037-009-0276-2`, `arxiv:0801.3624` and `doi:10.48550/arxiv.0801.3624`. The latter pair identifies a preprint.
* For formulas use `arxiv:1112.0548`, `doi:10.1007/978-3-642-33090-2_30`, `arxiv:1005.1601`, `doi:10.1137/1.9781611973082.44`, `arxiv:quant-ph/9802049` and `doi:10.1145/502090.502097`. The last DOI was not resolved in the graph. The lemma locator is for the accessible preprint.
* For the minimax comparison use `arxiv:2002.10802`, `doi:10.1109/focs46700.2020.00045` and `doi:10.1145/3626514`. The preprint maps to the extended abstract in the offline graph. The journal DOI returned a Crossref reference but no S2AG identifier. The theorem locator is for the linked full manuscript.
* For sorting and compaction use `arxiv:1603.05346`, `doi:10.1109/focs.2016.17`, `doi:10.1145/2213556.2213562` and `doi:10.1145/2500128`. For weighted thresholds use `doi:10.1109/ccc.2005.12` and the related `doi:10.1016/j.ipl.2005.09.008`. The proof uses the positive carry calculation given here. I have not reconciled theorem numbering across versions.

The specific uniform comparison for separated mask events and the single physical vote are presented as candidate deductions. Neither search coverage nor successful replay establishes priority.
