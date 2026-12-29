# Scope and verification of the unary separation

[Exact prices](costs.md) · [Endpoint construction](graph.md) · [Limit of entirely promised images](projection.md)

**Status.** Candidate for [the mass obligation](../../../../../../OBLIGATIONS.md). No independent review. No priority claim. The proof is structural and uses no conjecture about computational hardness.

## Predictions and tests

I worked on the [earlier locality-two separation](https://github.com/amcnamara/research-complexity/blob/ca0aa9ca53c04272e536e068cd5583031e4e2cd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-field/costs.md). Before this comparison I also knew the unary cyclic disjointness example and the matching comparison. The starting prediction was that the affine structure would obstruct an efficient full inner product projection. I expected that a restricted promise could still give exponential mass, with a product mixing the two sets of printed cells the main danger.

The first agreement test used the prefix inner product and an independent disjointness block. The predicted minima were the smaller of the two prices for each measure. I then predicted that unary copies plus a possible return to the root could make disagreements mixed inside the graph itself. The construction uses separate node and buffer coordinates, and copies the root buffer into the colour. The proof checks every selected branch, including branches outside the computation from the root. In the mass argument the direct signed tensor on the prefix violates a cube inequality at $`s=r=2`$. The two deleted points repair it at every size.

A further prediction concerned equality in the universal bound when the whole literal image is promised. A common point and private variables for all parity terms would create a parity face. Combining that test with the short unary traces gives the [quantified saving](projection.md) for such images. It concerns the exact sharp bound. It leaves room for smaller exponential separations on entirely promised images.

## What the checks establish

* [Graph replay](graph.md#verification) covers the unary records, endpoint types, the Lean fixed-point argument and the source. The proof uses the [cyclic path](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md) and its pinned Lean file. The [three-step affine calculation](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) supplies the cases for the separate projection obstruction.
* [Transfer.lean](Transfer.lean) checks `diagonal` for arbitrary fields and factored terms subject to the two prescribed sets of entries. The prefix can vary with the row in the failure matrix. It also proves `rectangle`, `products` and `tensor_step`. With $`a,b`$ the row weights for zero and one and $`c,e`$ the corresponding column weights, $`u=ae,v=bc,q=ae+bc-be`$ are the two off-diagonal weights and the signed sum. The formal product invariant includes $`u+v-1\le q`$. This directly yields the two-point deletion bound on products and also controls the suffix test. The argument permits each local mask weight in $`[0,1]`$.
* `scale` checks the prefix rescaling given the two unscaled totals and the normalization. `mass` proves the final lower bound for any real list of product terms from its two exactness hypotheses, the normalization of the suffix distribution and the three cube bounds. Exactness on mixed rows is absent from the hypotheses. All six printed declarations in this file use only `propext`, `Classical.choice` and `Quot.sound`. The matrix indexing and prefix rank, tensor factorization of cube sums, support locations, counts, coefficient identities, application of these lemmas to the printed family and the total-image obstruction remain hand arguments.
* [price_check.py](price_check.py) checks the two integer expansions, ranks of both total functions modulo two and three, and the signed inequalities in exact arithmetic. For $`1\le s\le4,1\le r\le6`$ it computes sums on all $`9^s`$ prefix and $`9^r`$ suffix cubes by repeatedly adjoining a wildcard to the two fixed settings of a bit. It then tests every pair of distinct sum **values**, retaining the two correlated sums for each part. This covers all $`9^{s+r}`$ product cubes for each parameter pair. The largest absolute pairing was one in every case. The uncorrected example gives $`5/3`$. The displayed minima use the proved formulas.
* [projection_check.py](projection_check.py) checks the intersection and parity-face alternatives on 190,116 lists as [specified here](projection.md#why-every-sharp-xor-expansion-would-give-such-a-restriction). All finite tests are regression checks.

Run the [graph commands](graph.md#verification) separately. For the other checks, from the repository root with the sibling math checkout and its built Mathlib dependency, run

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap"
python3 -B "$ev/price_check.py"
python3 -B "$ev/projection_check.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/Transfer.lean"
)
```

## Comparisons and coverage

* [Babichenko and Rubinstein, v2, 13 September 2016, Definitions 4.3 and 4.5](https://arxiv.org/pdf/1608.06580v2#page=12) already consider a common first bit with a different access model, including indexed data. [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) treat exact search with a source and hardness at some fixed locality. The theorem does not supply colour agreement. [Lee, 16 December 2026, abstract](https://zenodo.org/records/25293698/files/Main.pdf#page=1) states a polynomial upper bound for unary exact search. The local PDF extraction also shows a related topological trace argument in Lemma 3.4. Neither a search bound nor a complexity classification gives these flat representation costs.
* [Basu, Bhatnagar, Gopalan and Lipton, v1, 26 February 2007, Theorem 6.8 and Proposition 6.9](https://arxiv.org/pdf/math/0702773v1#page=18) concern sign representation of inner product with conjunctions. [Chattopadhyay, Dahiya and Lovett, v1, 18 July 2025, Definitions 4.1–4.3](https://arxiv.org/pdf/2507.13963v1#page=20) give generalized sparsity and weight with complemented variables. Here the exact bit is required on two sets of rows, and every conjunction may mix the two blocks. The [earlier indicator test](https://github.com/amcnamara/research-complexity/blob/43d336757055c7b1b705923735faf2d61f464eb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md#one-indicator) provides the one-pair array for disjointness. The agreement construction, common diagonal restriction, balancing and coupling of the two tests are deductions in this ticket.

Searches covered local history, the published program index, public semantic and full-text search, scholar lookups and current primary sources. Terms included agreement, disjointness, exact and approximate representations, signed subcube sums, generalized weight and monochromatic parity restrictions. The academic snapshot used S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, and arXiv release 316 with updates through 25 December. The S2AG subset limits citing years to 2020 onward and abstracts to 2018 onward. I sampled references and citing papers in both directions under the linked arXiv identifiers and the [Basu journal](https://doi.org/10.1007/s00037-008-0244-2), [Chattopadhyay proceedings](https://doi.org/10.1145/3798129.3800895), [Babichenko proceedings](https://doi.org/10.1145/3055399.3055407) and [journal](https://doi.org/10.1016/j.geb.2020.07.005) identifiers. I also queried the Liao arXiv DOI and both Lee Zenodo identifiers. Local history and some vectors were flagged stale. The Basu metadata mixes editions. The Babichenko journal and December sources lack usable S2AG matches. The Lee PDF evidence came from the local extraction. I did not compare all editions line by line or verify the later proceedings for the December work. Citation samples were capped at three per source. Priority remains open.

## Decision

Retain the sharp unary separation for exact flat sums. The first missing transfer is a polynomially priced representation for every efficient separator on all promised descriptions. Even a linear Boolean circuit on this family defeats a purely local flattening argument. A distinct next question is whether the exponential **rate** survives on an entirely promised literal image of polynomial length, where the full-intersection test excludes exact equality. The additive saving proved here leaves that rate undecided.
