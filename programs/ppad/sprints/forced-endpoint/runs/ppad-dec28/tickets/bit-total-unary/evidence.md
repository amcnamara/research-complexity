# Verification of the total unary comparison

[Result](result.md) · [Conversion](conversion.md) · [Block construction](blocks.md) · [Fixed error](error.md)

**Status.** Candidate derivations. No independent replication or claim of priority. The mathematics uses no external conjecture. The [proof register](../../../../../../OBLIGATIONS.md) asks about signed representations of the answer after grouping colours. This evidence decides the growth question on entire literal images. It leaves both arbitrary unions of images and unrestricted computation outside the conversion.

## Prediction record and adverse tests

I worked on [the locality-two argument](https://github.com/amcnamara/research-complexity/blob/ca0aa9ca53c04272e536e068cd5583031e4e2cd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-field/costs.md) and [the earlier unary comparison](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/projection.md). Before the new comparisons I knew the affine argument, the disjointness clock, the top intersection saving and the mixed agreement construction. I predicted a subexponential upper bound using short constant faces after restriction, with a long conjunction and products of small blocks as adverse tests.

The first argument compared the number of untouched products with the number of surviving touched products on a constant face. A shorter replacement of the untouched part would contradict minimality. This gives a drop of at least $`1/(3h)`$ of the residual minimum on one branch when the face costs at most $h$ bits. Indeed each of the $h$ bits accounts for at most both polarity counts among touched terms and one further polarity count among survivors. The later telescope improves that fraction to $`1/(2h)`$. It controls the entire list under repetition. The first coefficient saving alone would have left the exponential rate undecided.

After identifying the affine dictionary I predicted word equality as a control, then independent parity equations selected by visible addresses with the full block prices. The two-bit block case is equality up to complementation. A long XOR across independent nonconstant blocks would expose a long parity face by leaving an edge of change in each block. The successful construction instead conjoins the block conditions, making one failure sufficient for a short constant face. The exponent at fixed error was a subsequent prediction. The support argument was developed after comparison with the restriction literature.

## What was formally checked

* [Conversion.lean](Conversion.lean) proves `positive`, including the final unit-cost list. See [its hypotheses and verification](conversion.md#verification).
* [Unary.lean](Unary.lean) imports that proof and the [pinned affine lemmas](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/Affine.lean). `Records` means that at each setting at most $w$ raw bits determine one whole specified record as a unary function of a fixed coordinate. The witness bits and the name may vary with the setting. `Colour` imposes the three source conditions and equality of the target with the colour of every genuine nonzero endpoint for **every** setting. `one_face` checks all three cases, including a possible disconnected source. `short` preserves the hypotheses under any sequence of pins. `price` concludes the power bound for any parity list and $`s\lt2^\ell`$, using the same raw coordinates.
* [BlockCycle.lean](BlockCycle.lean) imports the [pinned cycle proof](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/Cycle.lean). `source`, `tails`, `heads` and `other` check the complete mutual graph on the three active blocks for any fixed test on addresses. The cyclic word length is the Lean index plus one.
* [Edges.lean](Edges.lean) checks `crossings` and `lower`. Each block edge is sampled by choosing a coordinate and a whole word, overwriting that coordinate with each possible bit in turn. This counts each undirected edge twice. A product changes on at most $`2^d`$ of $`d2^d`$ samples. The proof sums the candidate over a product of edges in the binary field and then uses natural-number counts.
* All printed declarations, including the imported ones, use only subsets of `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. Interpreting the binary serialization, pulling printed and raw terms back and forth, ignoring zero padding, the parity expansion upper bound, alternating real witness, affine prices, fixed-error arguments and asymptotic substitutions are hand proofs.

## Finite checks

[cube_check.py](cube_check.py) checks the local inequalities on all truth tables through four variables, as [detailed here](conversion.md#verification).

[block_check.py](block_check.py) prints and decodes all 2,282 assignments with $`1\le r\le4, 1\le d\le5, rd\le10`$. It compares the full print with the expected individual name-bit flips. For the 58 assignments having $`m\le15`$ it enumerates all vertices as possible tails. Otherwise it checks that the predecessor forces all non-clock bits to zero, then tests every remaining possible tail. For $`1\le r,d\le4, rd\le8`$ it checks all 14,898 ternary cubes across the tested sizes against the real witness, the edge count and the conditional averages. It verifies survival counts through block width 64, with direct partial assignments through width eight. It checks 84 square-node formulas and 63 normalized Chebyshev examples in exact arithmetic. These checks cannot replace the proofs for growing families.

## Replay

Use the repository root and the sibling math checkout with its built dependencies. The commands use fresh local object files for the two imports from earlier tickets and the conversion.

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary"
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition
scratch=$(mktemp -d)
git show 135468ef792083e013aca77b1e9478cd22faf3a1:"$base/Cycle.lean" > "$scratch/Cycle.lean"
(
  cd lean
  export PATH="$HOME/.elan/bin:$PATH" LEAN_PATH="$scratch"
  lean -t0 -j 1 -DwarningAsError=true --root="$scratch" -o "$scratch/Cycle.olean" "$scratch/Cycle.lean"
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/BlockCycle.lean"
)
python3 -B "$ev/cube_check.py"
python3 -B "$ev/block_check.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  git -C "$ev" show 6579feed7ae7e5db0e347673b9cee6129c5e1043:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/Affine.lean > "$scratch/Affine.lean"
  export LEAN_PATH="$scratch:$LEAN_PATH"
  lean -t0 -j 1 -DwarningAsError=true --root="$scratch" -o "$scratch/Affine.olean" "$scratch/Affine.lean"
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" -o "$scratch/Conversion.olean" "$ev/Conversion.lean"
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/Unary.lean"
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/Edges.lean"
)
rm "$scratch/Cycle.lean" "$scratch/Cycle.olean" "$scratch/Affine.lean" "$scratch/Affine.olean" "$scratch/Conversion.olean"
rmdir "$scratch"
```

## Attribution and limits of the search

* The [conversion comparisons](conversion.md#scope-and-precedents) identify the antecedents for the frequent-variable argument and the rank-to-size count. I checked Lemma 4.6 of [Knop et al., v2](https://arxiv.org/pdf/2010.08994v2#page=14) and Proposition 2.5 of [Dahiya and Mahajan, 2021](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.15/LIPIcs.FSTTCS.2021.15.pdf#page=5), with the latter attributing the bound to [Ehrenfeucht and Haussler, 1989](https://doi.org/10.1016/0890-5401(89)90001-1). The cancellation estimate for an optimized binary-field list with complemented literals is the extra input here. The [earlier restriction count](https://github.com/amcnamara/research-complexity/blob/c425aff87648895d4a1a53f07f3f3eb3db34bd78/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/parity.md#a-restriction-count-for-parity) counts faces for a strict sign test. The present edge products test a binary identity on the full product.
* The [MASS comparison](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md#models) permits all affine systems, even of high codimension, one per term. [Its unary argument](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md) addresses full-domain prices. Our affine comparison evaluates the same face as the literal prices. In particular the product of odd parity conditions is already one legal affine test.
* [Chattopadhyay, Dahiya and Lovett, 18 July 2025, Definitions 4.1–4.3](https://arxiv.org/pdf/2507.13963v1#page=20) concern real products with both polarities. Their [restriction-tree work](https://doi.org/10.1145/3798129.3800895) has a distinct title and broader results in the later record. [Liu, 6 August 2026, Theorem 2.5 and Lemma 3.2](https://arxiv.org/pdf/2608.06256v1#page=6) explicitly gives an approximate-degree transfer for mass and support using ternary restrictions. The block argument uses conditional means and a fixed number of free bits per block. Its OR estimates use square interpolation and Chebyshev, with the [specific precedents](error.md) cited at those steps. No novelty is claimed for the general degree method or the coefficient-sampling argument.
* [Liao, Sotiraki and Zampetakis, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) concern exact search at some fixed locality. [Lee, 16 December 2026, abstract](https://zenodo.org/records/25293698/files/Main.pdf#page=1) reports unary tractability. These search statements do not price representations on a single literal image.

Searches covered the local and published program indexes, public semantic and full-text leads, the offline academic graph and current primary sources. Terms included decision tree rank, small certificates, sparsity, hitting sets, exclusive sums of products, parity block products, restriction trees, signed subcube weight and dual polynomials for OR. The S2AG CS v2 snapshot is dated 10 November 2026, citing years from 2020 and abstracts from 2018. Crossref to arXiv was dated July 2026, arXiv release 316 with additions through 25 December. Local history was flagged stale.

I queried references and citations, capped at five per source, under the arXiv and proceedings identifiers for [Knop et al.](https://doi.org/10.1145/3406325.3450999) and [Dahiya and Mahajan](https://arxiv.org/abs/2209.12877), also the latter [journal DOI](https://doi.org/10.1016/j.tcs.2023.114177). Other queries covered the two Chattopadhyay records separately, the Špalek, Liu and Liao arXiv identifiers and associated arXiv DOIs, both Lee Zenodo identifiers, and the Ehrenfeucht–Haussler and [Nisan–Szegedy](https://doi.org/10.1007/BF01263419) journal records. The two Chattopadhyay titles resolve separately locally. The Dahiya journal record and December sources lack usable S2AG matches. I could check the later restriction-tree abstract but did not compare all proceedings and journal proofs. The December comparison uses the earlier primary reading, including a local PDF extraction for Lee. Coverage of older logic synthesis and recent citing works is partial. Priority remains open.
