# Sources and verification

[Decision](result.md) · [Across orders](projection.md) · [Challenge laws](laws.md) · [Restricted pools](pool.md)

**TABLE · candidate.** These are structural, nonuniform size implications under eventual polynomial ordinary size for native HALF-CLIQUE and the separately stated supply. The masked supply from ordinary size, independent review and literature priority remain open.

## Shared results used

* [TABLE, guarded copy (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure), [Boolean experiment (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test) and [corrected layout (1)–(2)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) at bbc1b946b supply the two-rail tests. This work uses the positive weight guard and just $g$ marks in the guessed high group. It does not assume the reserve accommodates the old weight.
* [TABLE, (7)–(12)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/transfer.md) at 3015df3b7 goes from one population passing every short challenge to a charged positive answer on that population. The single-order joint-law conclusion uses this conversion after (18). [The earlier menu obstruction](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/menu.md#any-fixed-polynomial-menu) handles sublinear slack and partition copies. The new obstruction (22) works with linear slack directly against the population requirement on an entire weight. The [two-order projection](projection.md) is independent of the partition conversion.
* [TABLE, layout construction](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#place-the-graph-before-choosing-any-weight-or-entry) and [positive matching decoder (13)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) at 09cc567bc give a genuine graph and the optional interface. Its guaranteed agreement on all partial negative masks at the low weight is exactly what is used. The earlier estimate for the reserve in that ticket was corrected at bbc1b946b.
* For comparison, [SYNTH at bcdfa632b](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/result.md#what-is-fixed-before-the-draw) uses a prescribed placement and designated negative masks. Its minimum panel result would not provide (3) on arbitrary lift laws. Here two **fixed** layouts are composed. No hidden placement has to be identified. This comparison gives no independent verdict on that ticket.

## External comparisons

1. [Lipton and Young, Section 3.1, Theorems 2–3](https://arxiv.org/pdf/cs/0205035#page=3), [STOC](https://doi.org/10.1145/195058.195447), describe small strategies and lists for finite games. Treating a word and its challenge as one column gives the usual small-list phenomenon. The greedy proof (17) only needs uniform laws on remaining pairs. It preserves exact rejection by a charged OR on common rails and pays for the guess union.
2. [Sherstov, Theorem 1.1](https://eccc.weizmann.ac.il/report/2007/072/download/#page=3), [Computational Complexity](https://doi.org/10.1007/s00037-009-0285-1), separates product from general distributional tests in communication complexity. The two parties there have distinct inputs. Here there is one signed computation with a fresh erasure, one-sided exact soundness and a restricted set of responses. The direct counting argument (19)–(22) uses none of that communication lower bound.
3. [Mossel, Niles-Weed, Sun and Zadik, v2, Sections 2.2–2.3, (5) and (10)](https://arxiv.org/pdf/2209.11347v2#page=3), also [the published version under a changed title](https://doi.org/10.1002/rsa.70008), use a planted likelihood ratio and a truncated second moment for spread containment. Maximal conditioning also appears in [Lovett's lecture notes, proof of Theorem 2.12 following Lemma 2.13](https://www.ias.edu/sites/default/files/Shachar%20Lovett%20Lecture%20Notes%201.pdf#page=10) and [TABLE (4)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/spread.md#extract-a-short-challenge). We use an elementary untruncated bound at a larger spread parameter. Independent thinner exposures give a **lower bound on the density** at the original rate except on masks of small probability. This yields (11) simultaneously for all payoffs, with one set chosen before the response. A support containment conclusion alone would leave the weight of contained challenges uncontrolled.
4. [Rossman, Servedio and Tan, Definition 4 and Proposition 8.1](https://arxiv.org/pdf/1504.03398#page=25), [JACM](https://doi.org/10.1145/3095799), use random projections and a composition giving a specified input law. In (4) the positive marginal is a conditioned lift and the negative marginal is an independent product given that lift. The proof only needs containment of the paid slots except with small probability, at unrestricted circuit depth.
5. [Ikenmeyer et al., Theorems 1.3 and 4.11](https://arxiv.org/pdf/1711.01904#page=12), [JACM](https://doi.org/10.1145/3320123), relate monotone and hazard-free circuit size by a derivative construction. The present signed circuit only has prescribed soundness on one genuine upper weight and a possibly rare success event under specific partial inputs. It need not implement a stable answer on every partial resolution. Conversely ordinary correctness gives no such stability for a supplied circuit, as (25)–(26) illustrate.

I searched the shared program and local indexes by operation, including random erasures, signed masks, lift laws, conditional challenges, product distributions, projections and planted spread. The local history index flagged stale vectors, so some results were lexical. The offline academic graph reported S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv updates through 2026-12-25, Crossref to arXiv through 2026-07 and selected updates. I checked references and citations under the preprints and publication DOIs in items 1, 3, 4 and 5, including [the conference edition in item 5](https://doi.org/10.1145/3188745.3188912), and the DOI in item 2. I used the ECCC report for item 2 and did not identify an arXiv counterpart. The graph had no outgoing S2AG references for several older records. The preprint and journal records for item 3 have distinct identifiers. The [earlier spread comparison](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/evidence.md#external-statements) includes Frankston et al. The graph resolved arXiv `1910.13433` but missed DOI `10.4007/annals.2021.194.2.2` in this search too. I also checked public sources for related work. These are partial comparisons.

## Reproduction

Set `math_project` to the absolute path of an already compiled Lean 4.19.0 project with the stated Mathlib pin. The [earlier temporary verification loss](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay) did not recur on this ticket. Before direct Lean runs I checked the dependency revision and required compiled imports. I used no Lake or dependency updates.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Prefix Mass Forced Density
do
  for i in $(sed -n 's/^import Mathlib\.//p' "$d/$f.lean" | tr . /)
  do
    test -f "$lib/.lake/build/lib/lean/Mathlib/$i.olean"
  done
done
(
  export LEAN_PATH=$(printf "%s:" "$root"/*/.lake/build/lib/lean)
  cd lean
  lean --version
  for f in Prefix Mass Forced Density
  do
    lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in projection laws pool ordinary
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Verification boundary

All twelve `#print axioms` results used only `propext`, `Classical.choice` and `Quot.sound`. No full circuit theorem or asymptotic assertion is claimed as formal.

| File | Lean checks | Arguments outside these checks |
|---|---|---|
| [Prefix.lean](Prefix.lean) | Equinumerosity of permutation fibres for any two targets of the same size, and the simultaneous containment of two nested prefixes | Disintegration of the lift, binomial mixing and independence across groups |
| [Mass.lean](Mass.lean) | Weighted comparison after subtracting all group deficits, and the common fraction from a mean bound | Exponential estimate for each deficit, circuit soundness and price, iteration count |
| [Forced.lean](Forced.lean) | Product-mask recurrence, forcing as conditioning after clearing denominators, and the full finite mixture identity (13) for arbitrary real payoffs | Core choice, spread of the conditional residual and coupling of independent trials |
| [Density.lean](Density.lean) | The intersection expansion and moment bound at a fixed first residual, lower tail using the two moments, and termwise enlargement (15) | First moment, averaging over the first residual, trial count, asymptotic conversion and the examples |

The Python checks use exact counts and rational weights. [projection.py](projection.py) covers conditional positions, hits, two alternate proofs and 10,662 passing guard cases, including a check of the bias created by conditioning on success first. [laws.py](laws.py) checks 440 small distributions by maximizing the possible violation over all bounded payoffs. It also tests a nontrivial residual with 165,600 possible two-subsets by symmetry. [pool.py](pool.py) checks the actual group counts, overlap thresholds, guessing bounds and point-mass experiment for small parameters. [ordinary.py](ordinary.py) checks the disjunctions and 5,488 guess-size cases of the ordinary-circuit control. These finite checks do not establish the limiting estimates.
