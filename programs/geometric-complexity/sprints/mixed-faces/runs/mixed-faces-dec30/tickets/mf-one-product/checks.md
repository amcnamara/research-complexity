# Scope, checks and next decision

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** At $p=m$ use one real lift for all the [specified tests](../../../../SPRINT.md), requiring the full face in each case. One choice of atom preimages precedes every test. At each slot and label we allow arbitrary functions of the other word times affine coordinates in either direction, plus one extra separated product. All signs are free in this expression for the actual nonnegative slack. All joint reading coefficients can vary with the test. We count physical inequalities once, including unused ones, and allow free equations, affine output and unbounded fibers. Random choices in the proof are only averages.

The main conclusions in order of use are as follows.

* [The reduction and local nullity test](product.md) at `fc6a7e9680a3b7717bbcb89d72cb18fce681d139` and [the basis test](basis.md) at `25891bb870e5fe6e1bd26f7b11b52e6cb829e096` apply to different functions at every slot. At $`O(pm^{3/2})`$ width the surviving opposite factors must have mean nullity $`\Omega(m^{3/2})`$ and weighted mean expansion length $`\Omega(m/\log^2 m)`$ on both banks on more than half the test and label pairs. Constants may depend on the width constant.
* [The group bound](groups.md) and [the separating example](example.md) are at `0bd85ddc9462af0d2bd1c932d7fe7ab26656ae6f`. On those same pairs even grouping basis directions by their joint support must cost $`\Omega(m^2)`$ in (22), a factor of order at least $`\sqrt m`$ above the available support sum. Cubic width follows if on a fixed positive fraction of pairs either the support sum is at least $d/32$ or one bank admits a bounded ratio. The example passes the indicated earlier numerical tests yet cannot realize the local reading. It gives no upper construction.
* The [paired construction, §1](../mf-red/paired.md) at `8d6aef0cda9519b38b63a5a01118a93526c5f044` provides the matching order in the cubic regimes. Its section has slacks affine in either bank separately. At a fixed label its slacks are linear combinations of constants, bank singles and cross products of the two banks. Every nonzero slack there has one projection density at least one half, so the rank requirement in (6) already gives $`s\ge d/2`$. The one-product question with no further restrictions remains open. Nothing here transfers the new lower bounds to arbitrary optimizing translations or to signed computations.

## Reproduction

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-one-product
python3 -B "$d/replay.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Product Groups; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d/"*.md
```

[Product.lean](Product.lean) at `1ab0a5afdea94ced256c46c08ad1020c8b026752` and [Groups.lean](Groups.lean) at `c0a0242458422c968e60f494ea624768f06fa4df` pass Lean 4.19.0. Every displayed `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Statement checked |
|---|---|
| `rare` | Pointwise factorization (7) assuming the vanishing rows and both interpolation properties |
| `activeNullity` | The rank inequality of (9) for a decoder map whose image lies in the kernel of the opposite-factor map |
| `twoBanks` | Weighted double count from (19) and (20) to (16) |
| `sumBound` | Subadditivity of dimension for a finite sum of subspaces |
| `patternLoss` | The single-pattern dimension estimate before (26), given the tensor dimension, kernel bound, inclusion and bad-image bound |
| `groupPrice` | Conversion of each good group's contribution in (26) to the summands in (22), assuming the two squared weight bounds, rank bound and (25) |

The face-to-decoder implication, choice of interpolants, identification of the maps, entropy estimates, probability and calculus bounds, construction of the common bad space, width average and general example proof are hand arguments. No independent check of this ticket is claimed.

[The Python replay](replay.py) at the same revision as `Groups.lean` uses integers and rational inequalities.

* On four bits it checks all 256 entries of a signed cancellation in (7). Adding a second product at an existing positive entry preserves the support and raises rank from one to two.
* The four-bit version of (27) has 32 independent products, total projection cost 30 and nullity 12 modulo affine functions on every nonzero word in each direction. All 7,280 choices of four factors in a single class on a single bank were independent. This miniature tests the algebra outside the asymptotic threshold.
* For $`r=128,256,1024`$ only the scalar inequalities were replayed. Using $`2^{-m}\le 1/m`$ gives respective group cost upper bounds 8,385,536, 67,101,696 and 4,294,930,432, all below $d/20$. No large cube was enumerated.

## Comparison and priority

[The two-orientation proof](../mf-shared-digits/sharing.md) at `7dea004bd238359770962210aa54e295094fad47` rules out any surviving rare slack without the extra product. [The unrestricted sampling proof](../mf-intersect/sampling.md) at `cdd3c3f6353e5db272c9edadddfe1bf158bccc1b` and [the fiber count](../mf-relations/fibers.md) at `312c26196cfc328a4e949d5b01f1c120347a36c2` supply the scale and the entropy method. The additional conditions here use contractions of the **actual** factors and the supports of whole groups of directions. They do not presume a common low-dimensional signal list.

* [Kalachev and Panteleev, Lemma 6](https://arxiv.org/pdf/2206.09973v3#page=11), 10 August 2023, treats supported elements in a sum of tensor spaces over a finite field. The [prior comparison in §4](../mf-shared-digits/sharing.md#4-prior-work-and-coverage) records the search coverage for that input. Here the residual after two real interpolations can be a different rank-one function in every slot.
* [Lovitz and Petrov, following Theorem 28, p. 22](https://doi.org/10.1017/fms.2023.20), also [preprint v2, p. 28](https://arxiv.org/pdf/2103.15633v2#page=28), discuss Sylvester's matrix rank inequality in the two-factor case. The linear algebra in (9) is the elementary rank-nullity case of this inequality. The use here selects partners by arbitrary signed evaluations and pays for repeated deletions in a common output quotient.
* [Natarajan Ramamoorthy and Rashtchian, Lemma 14, p. 17](https://arxiv.org/pdf/1910.11921v1#page=17), [ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.35), sample cells for binary outer-product queries in the systematic linear data structure model. In (12) the probabilities vary with the actual pair frequencies. The one-product restriction and the cost of physical inequalities shared across labels enter separately. No external rank or sampling theorem is needed as a premise.

I searched the program, semantic and academic indexes for sparse product dictionaries, rank-one tensors, support and subspace dimensions, entropy, grouping and linear data structures. The snapshots cover arXiv 316 through 29 December 2026, partial S2AG CS v2 dated 10 November 2026 and Crossref to arXiv dated July 2026. Both `2103.15633` and `10.1017/fms.2023.20` give the same three Crossref citations and one reference, with no S2AG corpus match. For `1910.11921` the index gives 12 S2AG citations, no indexed references and no Crossref citations. The proceedings DOI did not resolve locally. I checked the primary sources online. The searches leave priority open.

## Test for reopening

On a single cheap pair seek a family satisfying (24) with total in (22) smaller than $d/20$, using the extra $d/8$ deletions if useful. A specific next case is several overlapping spans of functions supported on rare sets, with pairwise intersections of small dimension but no direct sum. Determine whether signed combinations can remove the repeated directions at small total loss. Merely choosing a basis in each span independently need not define dual coordinates on their sum. Conversely, any proposed local list that survives must still supply one common decoder across labels at every test and enforce all mixtures in a single lift.
