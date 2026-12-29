# Verification of the signed conversion

[Result and scope](result.md) · [Final proof of the bound](rate.md) · [Affine comparison](bases.md)

**Status.** Candidate derivations. The proof needs no external conjecture. No independent review or priority claim is attached. The [mass obligation](../../../../../../OBLIGATIONS.md) remains open for unrestricted completions and other bases.

## Prediction and competing explanations

I worked on the preceding locality-two comparison, the [conditional unary example](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/costs.md) and the [entire unary image](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/result.md), including the block construction. I knew the distinction between arbitrary affine indicators and literal products. Before the new comparisons I predicted the quadratic logarithmic exponent for the exact real mass at polynomial vertex width. The first idea was to group a long sequence of nearly unchanged parity lists under pins into a single product or signed difference, charging only the length of a short constant certificate per fixed-factor reduction in support. Different exits could require different lists. A long conjunction, shared address bits and products of blocks tested this risk.

For overlapping equations I first predicted a bound via a cut between pivot and nonpivot columns. The [rank proof](overlap.md) achieves it. The later prediction that many choices of basis could recover the extra logarithm in the denominator is checked in [the basis count](bases.md). Repeated equations prevent multiplying independent lower bounds. The same clock permits nonlinear tables, so the cut for affine systems did not settle the general comparison.

For the general case I tested two successive families of short certificates after reading the first colours. The distinction between **how many** alternating sums survive and **how large** they are was essential. A cover by a few parity products controls the former. [Counting assignments after fair splits](halving.md) controls the latter with a harmonic loss. [Conditioning the split](occurrence.md) removes that loss under an extra occurrence hypothesis. The final proof at [arbitrary occurrence](rate.md) uses the omission count in a different way. Query bits rarely omitted by the projected covers, then pay for a whole remaining subface by one alternating sum. This avoids a separate cost for every surviving assignment. No claim is made about the weaker abstract hypothesis of a single short constant face after every restriction.

## Formal coverage

The Lean files are independent of one another. At each interface below the interpretation in terms of the common Boolean function and print is by hand.

* [Faces.lean](Faces.lean) proves `FaceCost.square` for every integer-valued function. The recursively normalized quantity in [the cost comparison](faces.md) obeys the three-child recursion by grouping the tests at the first bit. The conclusion counts additions of signed literal products of unit magnitude. Collecting equal terms can only decrease the price.
* [Hit.lean](Hit.lean) proves `one_term`, `cover` and `two_ranks`. The [formal hypotheses](cover.md) cover two successive certificate conditions and a fixed binary sum. The choice of a slice preserving a nonzero integer alternating sum is checked within this file. In the application a failed clause certifies the first value, then a failed clause of the second conjunction certifies the opposite value conditional on passing the first. Interpreting each surviving summand as a literal product makes all its named pins compulsory. Summands may conflict on free coordinates.
* [Prune.lean](Prune.lean) proves `Pruning.build` and `Pruning.sound`. A mask specifies bits by `some` and omits them by `none`. Distinct indices may repeat a mask. For the [pruning lemma](rate.md#a-pruning-lemma) take the natural stopping budget $`\lfloor m\rfloor`$ and the rational omission fraction $`\lfloor j\rfloor/(\lfloor m\rfloor+1)\le j/m`$. Each larger remaining set has at least $`\lfloor m\rfloor+1`$ bits and each mask omits at most $`\lfloor j\rfloor`$ of them. Here $m$ denotes the local stopping threshold. The formal score on a subset of the outside bits is instantiated by summing over that subset and the retained set $Y$ with sign $`(-1)^{\text{number of ones on free bits}}`$, as a rational. Splitting a free outside bit gives the required difference law. When the outside subset is empty, the score is the inner alternating sum on $Y$, subject to the projected mask cover. The child bound can be the maximum over **all** such scores with at most the stopping budget of free outside bits. The change to the other alternating sign convention affects only an overall sign per face.

The six printed declarations report only `propext`, `Classical.choice` and `Quot.sound`. The test count, probabilistic selection, projected cover, recursion across scales, asymptotic estimates, affine comparison, graph reduction and interpretation of binary records remain hand proofs. The Lean files do not certify the final theorem end to end.

## Finite checks

* [overlap_check.py](overlap_check.py) checks six printed images on all 84 settings and 4,707 matrices with 12,129 pivot choices. See [the graph checks](overlap.md#finite-checks) for the treatment of padding and possible tails.
* [basis_check.py](basis_check.py) checks 1,825 matrices, 12,277 pivot choices and 104,050 masks in the [basis estimate](bases.md#finite-checks).
* [face_check.py](face_check.py) tests reconstruction on all 65,814 truth tables through four bits. The [smaller tests](halving.md#small-checks) include 332,168 active faces counted with multiplicity, 184,517 parent sets, and 27,832 ordered pairs of functions with clauses of width at most two.
* [prune_check.py](prune_check.py) takes every truth table through three bits, a reproducible parity list and every split into inner and outside bits. It uses the single-conjunction version of the cover and half the outside dimension rounded down as stopping budget. Across 2,122 projections there are 2,256 splits and 373 discarded leaves. Of 4,005 retained leaves, 2,149 include at least one setting with zero inner sum. It tests support inclusion, vanishing of discarded regions, the squared count and the absolute-sum bound using exact arithmetic. Separately it checks the numerical scale estimates on 960 parameter triples with logarithmic parameter a multiple of four from 8 to 324. These small tests do not simulate the asymptotic random choice.

## Replay

Run from the repository root with the sibling math checkout and built dependencies.

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-rate"
for file in overlap_check basis_check face_check prune_check; do
  python3 -B "$ev/$file.py"
done
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for file in Faces Hit Prune; do
    lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/$file.lean"
  done
)
```

## Comparisons and priority

* The [three successor values](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) give the graph identity. [The earlier partition](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/conversion.md#scope-and-precedents) uses a frequent variable and the positions of marked branches. [Knop, Lovett, McGuire and Yuan, v2, Lemma 4.6](https://arxiv.org/pdf/2010.08994v2#page=14) use frequent variables in real monomial support. [Dahiya and Mahajan, FSTTCS 2021, Proposition 2.5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.15/LIPIcs.FSTTCS.2021.15.pdf#page=5) give the classical decision tree rank and size comparison. Here the frequency concerns omissions from a family covering possible nonzero inner sums. The retained leaves need not have constant answers.
* [Chattopadhyay, Dahiya and Lovett, v1, Definitions 4.1–4.3](https://arxiv.org/pdf/2507.13963v1#page=20) specify generalized real sparsity and weight. Their [later restriction-tree work](https://doi.org/10.1145/3798129.3800895) has a closer comparison. In [ECCC TR25-172, Corollaries 3.20–3.21](https://eccc.weizmann.ac.il/report/2025/172/download/#page=20), real generalized sparsity or weight $`w`$ yields a two-sided max-degree restriction tree of depth $`\Omega(\log w/\log n)`$ on $n$ variables. I checked those statements through the indexed report text. The full report server was unavailable on direct access. A nonzero real top difference need not be odd. For example on the full cube parity has absolute alternating sum $`2^{n-1}`$, even for $`n\ge2`$. Our argument covers all nonzero integer sums via smaller binary monomials and bounds their magnitudes separately.
* [Liu, v1, Theorem 2.5 and Lemmas 3.1–3.2](https://arxiv.org/pdf/2608.06256v1#page=6) transfer restriction estimates to approximate degree and weight bounds. Our input is exact support over the binary field under two successive clause tests. Our output is an actual integer representation on the same variables. The argument gives no estimate in terms of approximate binary agreement.
* [Haeupler, Saha and Srinivasan, v5, Theorem 2.1](https://arxiv.org/pdf/1001.1231v5#page=6) supplies the probability comparison in the optional [bounded-occurrence argument](occurrence.md), also proved there directly. The final estimate uses just elementary averaging and union bounds for the random choice.
* The [affine dictionary](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md#models) allows a whole system as one test. The [full unary comparison](https://github.com/amcnamara/research-complexity/blob/9f3ad14148821d84f471e571108702cde540d124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-accuracy/result.md#gain-over-symmetric-signed-weights) also permits a free offset and prices one representation across the entire promised domain. Its comparison of symmetric weights and signed corrections addresses a different question. The present improvement is the reduction in **exact literal mass** as a function of parity support on each single image.

I searched published program records, local history, semantic and public indexes and the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) for exclusive sums of products, signed subcubes, alternating sums, decision tree rank, lifting, restriction trees and sparsity of conjunctions of clauses. The local history index reported staleness. S2AG CS v2 was dated 10 November 2026, with citing years from 2020 and abstracts from 2018. Crossref to arXiv was dated July 2026 and arXiv release 316 had additions through 25 December.

Reference and citing searches were capped at four per direction. They included the Knop [proceedings](https://doi.org/10.1145/3406325.3450999) and preprint, the Dahiya–Mahajan [preprint](https://arxiv.org/abs/2209.12877), [conference](https://doi.org/10.4230/LIPIcs.FSTTCS.2021.15) and [journal](https://doi.org/10.1016/j.tcs.2023.114177) records, the two Chattopadhyay titles, the Liu preprint and arXiv DOI, and the Haeupler preprint and [journal](https://doi.org/10.1145/2049697.2049702) identifiers. The two Chattopadhyay titles resolve separately in the local graph. The Dahiya journal record was unresolved there and several reference or citation lists were empty. The coverage of older logic synthesis, recent citations and alternate versions is incomplete. Priority remains open.
