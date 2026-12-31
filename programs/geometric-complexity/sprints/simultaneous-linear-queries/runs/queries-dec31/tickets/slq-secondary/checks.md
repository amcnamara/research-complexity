# Inputs and verification of the secondary test

## Evidence used

* Historical inputs were read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The [earlier register argument](../slq-transfer/transfer.md#provenance-and-formal-boundary) credits RECURSE for [weighted exposure (12)](https://github.com/amcnamara/research-complexity/blob/6644d776ce6a4e392acd92a97d43d1fca6f5bef7/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/path.md), [register (5)](https://github.com/amcnamara/research-complexity/blob/1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/register.md) and [sign iteration (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). The [earlier TRANSFER work](../slq-heights/completion.md) at `1693784553bef3169f2a90c7e5c48f1c7c68c799` supplies the interior enlargement. Its exponential completion bound concerned a particular negative term. Here both sides can have arbitrary input lifts.
* Credit the original [CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) and parallel [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) digit observations, [the supervisor's rectangular refinement](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md) and Keewoo Lee [v2, Lemmas 5.1–5.2, equation (7) and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) for the fixed counts, product pruning and binary extraction. The [one-stage construction](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d` gives explicit addresses and decoding. The [nested construction](../slq-address/proof.md) at `52d3832efddadcbab801a26b948cb0cea38712a3` composes those signed magnitudes, with different parameters. The current proof charges the calculation of the query-dependent bits in a lift. Mere bilinear rank would provide neither these bits nor the reuse over column tiles.
* [The motion proof](motion.md) gives published links for the supervisor's prefix faces at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`, BRIDGE's signed slots at `1b533a15eca718d986455a58eba0139fec062b8c` and the joint continuation count at `276901fd1ba97248bca4a3ee77a43f2ca5226cac`. We change the selector score, restrict to simultaneous changes of two heights and count a common marked space for both models independently. The [quotient and common-certificate tests](deletion.md) were proposed by the supervisor. Their treatment here includes a counterexample to literal additional deletion.

## Closest external comparisons

Hertrich and Loho [v4, Lemma 4.4 and Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=14) ([journal](https://doi.org/10.1137/25M180130X)) give the maximizing-face sum identity and a network-to-virtual-cost comparison. The first supplies the necessary secondary test. It does not say that validity on the chosen price subspaces recovers the full pair. We count signed gates directly only in the separate motion argument and previous transfer.

[Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8) and [Pashkovich, p. 28](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=34) are the sorting and cardinality precedents for [the conditional system](shared.md#prescribe-the-possible-counts). We gave the reverse-comparator proof with count weights and kept separate distributions for the different centers. The reflection for the parabola follows [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). The additional requirement in [the grid proof](grid.md) is a unique binary readout at each integral exposed optimum and a cost bound after sharing that readout across actual column tiles. The [parent source comparison](../slq-transfer/result.md#closest-comparisons-and-scope) explains why binary systematic rigidity, bounded-bit cells and systematic sketches do not give the real common-list claim.

**Priority remains open.** Program and historical comparisons, semantic and title queries, identifier matches, references and citations and public primary texts were checked on 31 December 2026. Terms included extended formulations, cardinality-indicating polytopes, sorting, parabola and reflection relations, common optima and active rows. The academic snapshot used S2AG CS v2 of 10 November, July Crossref-to-arXiv links and arXiv 316 through 29 December. Preprint and DOI checks included `1011.3597` and `10.1007/978-3-642-20807-2_23` and the cyclic polytope `1401.8138` and `10.1007/s00454-015-9682-1`. The latter had no outgoing S2AG references in this search. Older citation lists, editions and thesis links were incomplete. Lee's preprint lacked a resolved local S2AG match in the parent comparison. No priority inference depends on these gaps.

## What was checked

[Motion.lean](Motion.lean) extracts a coordinate basis, proves the finite binomial bound in (9) with cutoff the dimension minus $B$ from the two incidence hypotheses and rank bound, and verifies the kernel allowance. [Reset.lean](Reset.lean) checks the fold step with its equality characterization, forcing the branch, the scalar optimum in (17), the comparison in (13) from quantitative gap and value bounds, and positivity of the two required dual coefficients from (15). The eight axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometric inputs, gate implementations, simultaneous choice of constants, vertex reductions, full lift constructions and asymptotics here remain hand proofs.

Separately, [the one-stage review](../slq-check-query/review.md) distinguishes the simpler quadratic refutation in `Tables.lean`, local tensor and mass arguments in `FixedCounts.lean`, the independent selection from a tile in `Bundle.lean` and conditional finite estimates in `Costs.lean`. The [nested proof record](../slq-address/evidence.md#formal-scope) at the indicated revision states exactly what `Address.lean` composes and bundles from supplied stages. Neither supplies an end-to-end formal rate or a formalization of this reset.

[stress.py](stress.py) uses exact arithmetic and no optimization library.

* It exercises all three sprint controls, including the full two-input alphabet on a dense right-mixed dictionary with a paid offset. The fold check covers 2,046 integer choices and 5,193 quarter-grid transitions.
* It checks 109 feasible half-grid branch records across the selected prices, then makes 32,256 secondary comparisons on the complete $u=2$ grid with a fixed negative term made of negatively scaled words. There are 280,626 tied winners beyond one completion per retained word, counted across prices, and 112 changes of the negative face on replacing the actual price by its canonical representative. It tests the primary class, support preference on the original summands, both signs, unit slices, high bits and zero price. It does not enumerate the fractional vertices of the full lift.
* It verifies the single-interaction and two-edge failures, all five conditional center laws in the latter, 216 distinct joined faces of rank 15 and 16 individual split-row violations. These checks are finite examples.
* At $`u=2^{131072}`$ and $`u=2^{262144}`$ the nested half-width packing has four and five stages respectively and $g=1,3$. The ceilings of the base-two logarithm of the overhead $`6B_{\rm rows}+4`$ in (21) are 294920 and 622600 against cubic exponents 393216 and 786432. The test reserves half the cap for an input or a quarter before the extra split, then checks both sufficient conditions exactly. This is a **parameter test only**. It does not instantiate an input lift or the large tables.

Replay from the checkout root with the pinned Lean toolchain and adjacent Mathlib cache.

```sh
set -e
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-secondary
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Motion Reset; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
