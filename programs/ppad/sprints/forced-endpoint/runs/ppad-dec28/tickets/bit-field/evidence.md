# Evidence for the field comparison

[Sharp conversion and decision](costs.md) · [Local maps](family.md) · [Colour certificates](parity.md)

**Status.** Candidate derivation, no independent review or priority claim. The first checkpoint preceded comparisons. It predicted parity on a literal projection, exponential signed mass from an alternating sum, and a possible support gap. The first concern was that an inconsistent history might start a disconnected path. The clock proof rules that out. After testing the first construction I predicted the sharp product-prefix bounds using the same clock. The published graph and coefficient arguments are self-contained.

## What was checked

* [Clock.lean](Clock.lean) covers the base graph as detailed in the [coverage note](family.md#coverage-and-antecedents). The product variant also fits `layer`. At the changed output select `none` when $`y_i=0`$ and `some false` when $`y_i=1`$ to zero the cell or to copy the previous load gated by the previous clock. That specialization and address accounting are hand-checked.
* [Pair.lean](Pair.lean) proves `count` and `weight` for every exact sum of products of arbitrary unary masks on two Boolean words of equal length, with real coefficients. The target is $`(1-\prod_i(-1)^{x_i y_i})/2`$. This is the product-prefix case with no suffix. The proof uses a right inverse of the sign matrix and a signed tensor test. The extra rank slot accounts for the constant in the conversion from a bit to a sign. Both theorems report only `propext`, `Classical.choice` and `Quot.sound`. The link to the printed graph, the finite-field ranks, the suffix multipliers, the XOR expansion, the occurrence costs, the edge and face tests, and the certificate comparison remain hand proofs.
* [check.py](check.py) and [pair_check.py](pair_check.py) each tested 153 descriptions including mixed controls, covering 160,579,584 vertex instances per file with bit-parallel columns. For each prefix type the table projection tests used all data through three pairs. All vertices were checked on all assignments for one and two pairs and on assignments with indices $`0,22,26,37,63`$ in lexicographic order for three pairs, for each allowed prefix length and each graph version. The second script builds the modified tables directly. For its expected path it uses the first script with second input $`x_i\oplus(x_i y_i)`$ on product rows, which makes the expected difference $`x_i y_i`$. This substitution affects only the comparison path. All tested graphs used the original independent data at their printed cells.
* The first script also counts cut edges and nonzero face tests on every subcube through six prefix bits. The second verifies all local rectangles, expansion values, weight pairings and answer matrix ranks modulo two and three for all $`1\le k\le n\le6`$. It checks the two occurrence counts when $`k=n`$. Finite enumeration is a regression check.

## Reproduce from the repository root

The scalar tensor bound imports [Tensor.lean at its checked source revision](https://github.com/amcnamara/research-complexity/blob/e37e47b1ae5987745a06a2876cdfffe3218eeeed/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/Tensor.lean). The sibling math checkout supplies the pinned Mathlib build. Clean temporary object files after the run.

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-field"
base=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof
scratch=$(mktemp -d)
git show e37e47b1ae5987745a06a2876cdfffe3218eeeed:"$base/Tensor.lean" > "$scratch/Tensor.lean"
git show 135468ef792083e013aca77b1e9478cd22faf3a1:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/Cycle.lean > "$scratch/Cycle.lean"
python3 -B "$ev/check.py"
python3 -B "$ev/pair_check.py"
node graph/github_math.cjs "$ev/"*.md
export PATH="$HOME/.elan/bin:$PATH"
lean +leanprover/lean4:v4.19.0 -j 1 "$ev/Clock.lean"
lean +leanprover/lean4:v4.19.0 -t 0 -j 1 -DwarningAsError=true "$scratch/Cycle.lean"
(
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$scratch:$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -DwarningAsError=true -j 1 --root="$scratch" -o "$scratch/Tensor.olean" "$scratch/Tensor.lean"
  lean -t0 -DwarningAsError=true -j 1 --root="$ev" "$ev/Pair.lean"
)
rm "$scratch/Cycle.lean" "$scratch/Tensor.lean" "$scratch/Tensor.olean"
rmdir "$scratch"
```

## Prior comparisons

1. [Basu, Bhatnagar, Gopalan and Lipton, v1, 26 February 2007, Section 6, especially Theorems 6.5 and 6.8](https://arxiv.org/pdf/math/0702773v1#page=16) study real sign representation of parity and inner product by conjunctions of both polarities. [Journal record](https://doi.org/10.1007/s00037-008-0244-2). Their exponential real sign bounds are close precedents. For exact inner product bits, adding the sign-conversion constant to a real support of $t$ gives at most $`t+1`$ sign terms. We count the constant if used and prove the exact bit bound directly by rank. We make no inference from threshold conventions about a free bias.
2. [Chattopadhyay, Dahiya and Lovett, v1, 18 July 2025, Definitions 4.1–4.3](https://arxiv.org/pdf/2507.13963v1#page=20) give generalized sparsity and weight for real polynomials with complements. Compare the [2026 proceedings record](https://doi.org/10.1145/3798129.3800895) and [Liu, v1, 6 August 2026, pp. 2–3](https://arxiv.org/pdf/2608.06256v1#page=2) on approximation of symmetric functions. The present prices are exact, including a field change and a projection into promised graph descriptions. No approximation or search-completeness theorem is imported.
3. The [earlier direct face count](https://github.com/amcnamara/research-complexity/blob/c425aff87648895d4a1a53f07f3f3eb3db34bd78/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/parity.md#a-restriction-count-for-parity) counts strict signs. Here even singleton faces giving zero are discarded and each remaining test sees a matching matrix. The [earlier disjointness test](https://github.com/amcnamara/research-complexity/blob/43d336757055c7b1b705923735faf2d61f464eb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md#one-indicator) already uses $Y$ and the rank-one restriction of each cube. Its target per pair is $`1-x_i y_i`$. The factor for the inner product sign is $`1-2x_i y_i`$, which raises the per-pair pairing from two to three.
4. The [switched count review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) prices terms refining a designated violation in a full-cube identity. Here even terms without any colour guarantee are allowed for the main results. The [comparison with the separate-bit construction](family.md#coverage-and-antecedents) concerns which bits a printed output can read.

5. The [locality-one comparison](costs.md#a-field-independent-check-at-locality-one) credits the published COMM projection. I reran its pinned `Cycle.lean`. Its six printed declarations used only `propext` and `Quot.sound`, plus `Classical.choice` for `others`. The additional printed-cell and mass observations are hand calculations. [Babichenko and Rubinstein, v2, 13 September 2016, Definition 4.5](https://arxiv.org/pdf/1608.06580v2#page=14) already ask for a common first bit with indexed data. Their access model differs from literal sums on local map descriptions. The [concurrent matching construction](https://github.com/amcnamara/research-complexity/blob/b895100b6fab00e7692619db3c9d92bd36090fbc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-trees/matching.md) addresses rank across every common tree. Here a single cut suffices because every term factors across it.

The search used the local and program indexes with semantic matches, the focused public index, scholar title and citation lookups and web checks. Queries included parity conjunctions, subcube sparsity, threshold of ANDs, exact EOL, inner product and generalized weight. The academic snapshot used S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, arXiv release 316 and changes through 25 December 2026. Both directions were queried for the Basu arXiv and journal identifiers, the Chattopadhyay arXiv and proceedings identifiers, and the Liu and Liao arXiv identifiers. I also queried both directions for Babichenko and Rubinstein under arXiv and the proceedings DOI. The local Basu record conflates conference and journal metadata, with four S2AG citing works and no matching references in that subset. Local history and some vectors were marked stale. The journal and conference versions were not compared line by line and recent citation coverage is partial. These checks leave priority open.

## Decision for the proof register

Keep the lower bounds as evidence for `mass`. The matching suffix prevents a low-cost parity completion on the full promise in the fixed literal basis. The unrestricted computational step remains open. A distinct next test is to allow terms that are products of a few **computed** predicates on overlapping coordinates and price their definitions. The present rank proof would need a bound on the rank per resulting term. A single predicate given the whole answer already defeats it.
