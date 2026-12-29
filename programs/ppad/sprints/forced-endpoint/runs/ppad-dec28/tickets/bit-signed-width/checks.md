# What changed and how to check it

[Main proof](proof.md) · [Matrix lemma](cap.md) · [Finite tests](check.py)

## Baseline, prediction and prior work

I wrote the [parent result](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#sharing-and-the-need-for-decomposability) and had seen the mixed-tree comparison below. The parent already takes absolute values of the products at the first qualifying gate, with a possibly different cut per gate. For that decomposition it gives

```math
 (1-\mathrm{TV}(U,Q))^2
 \le \Gamma\left(1-\alpha+\alpha(3/4)^{\lceil 2(k+1)/3\rceil}L\right).
```

That baseline and the large cancelling pair example were known at the outset. Before new comparisons I predicted a tradeoff charging each physical gate once and testing whether one could count **only illegal recombinations**, even after merging gates with the same split. An initial idea was to subsample indices and delete failures of diagonal dominance. The two-coordinate argument in [the matrix proof](cap.md) gives a direct estimate with no sampling loss at that step.

* The closest comparison I found is Marosi's December 2026 working manuscript, [interaction cut](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex) and [mixed trees, proof and final paragraph](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex). It already uses marked balance, a recursive boundary construction, descent through a heavier factor, and a signed estimate using the sum of product norms. That law has bounded log interactions. The zeros of the present target are essential to the illegal-word interpretation. Our recursion charges a vertex cover of crossing edges, and we rederive the steps we need.
* [De Colnet and Mengel, v1, Theorem 2 and Lemmas 13–15](https://arxiv.org/pdf/2110.13014v1#page=8) ([KR 2021](https://doi.org/10.24963/kr.2021/20)) use rank and product decompositions for structured circuits. Our argument applies different cuts to signed summands and prices their off-support values. See the [parent comparison](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/checks.md#which-steps-are-inherited) for the prior copied-pair, conditional affinity and treewidth arguments.
* [The matrix comparison](cap.md#comparison-and-verification) identifies the trace estimate, sparsity bound and two-coordinate precedent. The related [PaperLib statement](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/Matrix/ApproximateRankBounds.lean#L426) was indexed under Lean 4.36.0. We use a direct projection proof on the local 4.19.0 pin. Compare the trace swap for idempotents in the [earlier project file](https://github.com/amcnamara/research-complexity/blob/dd2d67efa602a9e95870a793a1356442b2aa784f/lean/OddBlockInTheThreeCopyAssignment.lean). There is no dependency on either formalization.

The candidate advance is the paired cap and the resulting restriction to small, localized charges after same-cut addition, including the test of whether each half contributes to legal labels. On a given decomposition the clipped charge can be arbitrarily smaller than the full norm. The marked-balance proof uses a different stopping rule and can give a smaller exponent than the parent. The claims about a particular charge refer to the specified rule.

For comparison on the parent's own products, (7) also applies with $`s=\lceil 2(k+1)/3\rceil`$ when the cut criterion is **only** splitting that many stars. Indeed, the [parent parse selection](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#sharing-and-the-need-for-decomposability) stops at the first such occurrence in preorder. Eligibility is fixed by scope and all earlier visits are outside this occurrence. Thus every subparse can be substituted and the outside terms added by physical gate even with real signs. Steps (5)–(12) only require the split stars. This variant has no claim of balance on one common marked set. Its absolute charges must be measured on these regrouped products.

I searched the programs and historical indexes, lexical and semantic matches for signed mass, cut rank and cancellation, public libraries for diagonal dominance and trace bounds, and the offline academic graph for structured circuits, perturbed identity matrices and rank versus sparsity. I sampled both reference and citation directions under arXiv `2110.13014`, `1607.04842` and their published identifiers, and under the Alon and Motzkin–Straus DOIs. I also checked web and primary texts. The historical index warned of staleness. The academic graph includes S2AG CS v2 from 10 November 2026 with restricted years and fields, arXiv release 316 with selected updates through 25 December, and July 2026 Crossref to arXiv links. Older records, manuscript updates, unmatched versions and coverage of citations are incomplete. The working manuscript comparison uses the linked indexed revision. Priority remains unresolved.

## Replay

From the repository root run the [Lean commands](cap.md#comparison-and-verification) and the following checks.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/check.py
node graph/github_math.cjs programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/*.md
node --test graph/test_markdown_math.cjs
```

The standard-library Python checks use rational arithmetic. The graph of centres is the three-vertex path for the label tests. They use all 64 enabled endpoints and the disabled head, with the source removed. The [parent tests](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/checks.md) separately check the actual maps for both colours.

| Test | Cases | What was checked |
|---|---:|---|
| Two by two matrices | 7,203 | All four entries from a signed seven-value alphabet and three choices of credit, with an extra sharpness test at ratio $`2^{60}`$. |
| Splits and stratum pins | 1,536 | Three balanced centre splits up to orientation, all placements of the two copy and four auxiliary bits, both phases and every selector word. Check disjoint rows and columns, equal block sizes, legality and the selector average. There are 48 cuts with a doubly marked edge. |
| Local exchanges | 28,160 | Ordered exchanges differing only on selected successful marks, with multiplicities across cuts and mark subsets. Check illegality and distance to enabled labels. |
| Signed sums | 60 | Exact law, one-tenth noise on an illegal point and a single legal point. Cross two second splits, two shapes of first term and five signed scales. Check ranks, allocations, sampled bounds in expectation, total variation, negative mass and both credited halves. |

For the last test, one split isolates the first centre. The first summand is a scaled point or a scaled rectangle including illegal words. The second is the residual on a different split, either moving a fixed colour bit or isolating another centre. These are explicit two-row matrices after dropping empty rows. At an illegal point charged by both cuts on the exact instance, the combined charge saturates at $`2/65`$ even at scale $`2^{60}`$ in atom units. The useful contribution test (12) halves this charge. The single-endpoint law has error $`64/65`$.

**Formal boundary.** [Cap.lean](Cap.lean) and [Transfer.lean](Transfer.lean) cover (1), (2) and the weighted sum over any finite list of samples of varying sizes. In `aggregate` take one index per split, stratum and outcome of the representative draw. Its multiplier is the probability of that draw within that stratum times the target mass of a diagonal block. The three sums in the Lean conclusion become $T$, $`\alpha\sum_j r_j\mathbb E_y 2^{-h_j(y)}`$ and $B$ in (7) by the row and column count. Projected samples give the same implication for (12). The identification of these sums, credit allocations, gate and graph arguments, projection choice, localization, interpretation of cancellation and resource consequences remain hand proofs. The parent has separate formal checks for map classification and the selector moment. No independent review of this ticket is claimed.

## Next decision

An unrestricted size lower bound would require controlling cancellation on **many** illegal labels simultaneously. One test is whether the distinct splits of a small circuit can supply the opposite signs on that many recombinations while both halves keep legal credit. A family of low-cost signed representations meeting that requirement would separate size from the capped cost. Even a size lower bound there would leave the conversion from a forced colour to a broad endpoint law unproved.
