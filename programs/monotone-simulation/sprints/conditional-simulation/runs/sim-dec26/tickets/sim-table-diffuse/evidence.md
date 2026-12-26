# Prior results, verification and scope

[Decision](result.md) · [Threshold](threshold.md) · [Native examples](sharp.md) · [Mixtures](mixed.md) · [Weighted transfer](weighted.md) · [Adaptive test](challenges.md) · [Lower bound](obstruction.md) · [Family redesign](redesign.md)

## What was already known in this project

* [TABLE at 74f22e67f, after (8)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/eligible.md#applying-the-packing) already gives equivalence with **changed exponents** by selecting one dyadic bin. I worked on that proof. This is a continuation. Here (2) retains the full support requirement and (3) is an exact test for an implication from mass alone. Equations (5)–(7) give matching orders for fixed syntax with the same freedom to optimize proofs. Neither the dyadic test nor these examples furnish the extra hypothesis from ordinary HC size.
* [The fixed set and single-gap construction (19)–(21)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/endpoints.md) supplies the template geometry, masks and previous obstruction. [Its wiring](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/slots.md#one-wired-copy) and [the hard matching law (9)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution) enter the current proof. The new issues are simultaneous masses in the geometry, survival under unequal atom sizes, and the order of the law, input and proof choices. For each candidate set there can be a different low true graph where every proof costs much more on that set than a cheapest proof under the common law.
* [NATIVE at 0ae8955d5](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) gives the binary selector used in (16), including all activity flags, the zero mask and threshold table. [LIMIT at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) gives the ordinary circuit records for the optional extension to other increasing targets.
* [LIMIT at 4dfaefff9](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence) is used only for a comparison of rates in (23). The matched middle statement concerns every starting weight, with a new circuit allowed per start and one polynomial size bound. I have not independently reviewed its randomized-circuit equivalence.

## External comparisons

| Primary source | What is used or differs |
|---|---|
| [Jukna and Lingas, STACS 2019, Definition 1.2 and Lemma 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=7), [journal version, 2022](https://doi.org/10.1016/j.jcss.2022.05.003) | The classical negation-width argument pays for positive subcircuits covering terms extending prime implicants. Here the selected term is on a dense input at a larger order. It may use all the positive filler. The distinct negative labels are priced by one nonuniform law, with rejection tested at specific weights. |
| [Kardeş, v1, November 30, 2026, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) | The ordinary premise supplies the fixed two-layer positive base in (7) and (9). The degree in the cited construction depends on the width. The growing result in (16) has an extra structural premise. |
| [Lipton and Young, v1, Theorems 1–2](https://arxiv.org/pdf/cs/0205035v1#page=3), [STOC 1994](https://doi.org/10.1145/195058.195447) | Only classical finite minimax, stated there as Theorem 1, is needed in (8) and (9). Small uniform multisets of actions with additive error do not enforce one set of distinct physical labels at the specified mass. |
| [Harvey and Olver, v1, Section 3.2, Claim 3.4 and Corollary 3.5](https://arxiv.org/pdf/1307.2274v1#page=6), [SODA 2014](https://doi.org/10.1137/1.9781611973402.69) | The product bound and concavity in (10) are the standard rounding argument on a fixed-cardinality polytope, applied to fractional proof marginals. |
| [Hsu, Roth and Ullman, v2, Definition 2.11 and Algorithm 2](https://arxiv.org/pdf/1211.0877v2#page=9), [STOC 2013](https://doi.org/10.1145/2488608.2488651) | Capping by a common rescaling is a standard Bregman projection. Their algorithm updates an unprojected measure. Equations (17) and (18) give the short direct proof for a linear discount of the current projected law, with the graph chosen before the response. |
| [Cslib Frontier, December 25, 2026, degree-three lower bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L80-L97) and [project host audit at e93b98658](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) | I consulted the pinned declaration of the external input for (19)–(21). Only existence at large side lengths and the all-pairs promise are used. No uniform construction is assumed. I did not rebuild this theorem or establish review of the underlying preprint. |

**Discovery limits.** I searched the shared combined and program indices under negation width, diffuse laws, thresholds, signed requests and fractional certificates. Some historical vectors were stale. I used the academic graph for title searches and checked both citation directions for the STACS and journal DOIs, Kardeş's preprint, and the preprint and DOI pairs for Lipton–Young, Harvey–Olver and Hsu–Roth–Ullman. Several older reference lists were empty and the Kardeş record had no resolved S2AG corpus ID. Coverage reported S2AG CS v2 of November 10, 2026, citing years since 2020 and abstracts since 2018, Crossref to arXiv through July 2026 and arXiv metadata changes through December 25. I used public primary texts to compare statements. This is a partial search. Publication priority, differences across editions and possible unindexed results remain open.

## Replay

Run from the repository root with `math_project` an absolute path to a **built** Lean 4.19.0 project, Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The shared dependency had been temporarily unavailable during the [earlier verification](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay). In this ticket the pinned revision and required compiled imports were present before use. I ran Lean directly, without Lake or dependency updates. No pending loss of verification of these three files was observed.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Prefix Reserve Clip
do
  for i in $(sed -n 's/^import Mathlib\.//p' "$d/$f.lean" | tr '.' '/')
  do
    test -f "$lib/.lake/build/lib/lean/Mathlib/$i.olean"
  done
done
(
  export LEAN_PATH=$(printf '%s:' "$root"/*/.lake/build/lib/lean)
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Prefix Reserve Clip
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in prefix examples weighted challenges
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal scope

Every printed declaration below reported exactly `propext`, `Classical.choice` and `Quot.sound` on the final run.

| File | Checked declarations | Scope |
|---|---|---|
| [Prefix.lean](Prefix.lean) | `headMass`, `tailAtom`, `commonPrefix` | The head and individual tail estimates and the simultaneous finite implication (2) on sorted real weights extended by zeros. |
| [Reserve.lean](Reserve.lean) | `reserve`, `hits` | Recursive bound for avoiding a fixed request set under weighted sampling without replacement and the sum inequality for the disjoint conditional collision sets in (14). |
| [Clip.lean](Clip.lean) | `clippedOne`, `clipped` | The one-coordinate estimate and (18) for any positive normalized and rescaled laws satisfying the clipping rule, against every capped competitor. |

The certificate and graph layouts, proof interpretation, mask and selector accounting, conditional independence, averaging, minimax identities, rounding, sharpness, repeated-game argument beyond (18), matching application and asymptotic transfers are hand arguments. None of the finite tests proves the asymptotic claims. This handback is a candidate for separate review.

### Finite controls

* [prefix.py](prefix.py) checked 187 sorted grid laws, 18,623 sets, 3,927 budget and minimum-size cases and 1,950 capped tail examples with rational arithmetic.
* [examples.py](examples.py) tested 1,230 low true graphs on six vertices and 1,259,520 submasks of their genuine negative rails. It checked the fallback on 5,005 upper graphs, 984 encoded graphs at 64 vertices, 1,407 feasible forbidden indices over four orders and 741 opposite rounding steps. Random and prefix choices alone covered 29 of 36 marker blocks. Adding targeted sets exercised all 36. The small submask test uses the explicit triangle disjunction. The larger test verifies the planted clique and decoder directly.
* [weighted.py](weighted.py) checked 18,100 order and shift inequalities, 2,200 small weighted splits, 777 ordered reserve paths and 751 avoidance cases, plus 7,920 hidden draws across 1,344 exposures. It tests conditional numerical estimates. It does not instantiate the large asymptotic circuit.
* [challenges.py](challenges.py) compared pure and mixed replies in an abstract block model and exercised a concentrated tail with 24 plays, 528 responses and 154 binding rescalings. It also checked 306 large-integer dimensions and 46,038 threshold subset controls. An initial test used floating division on integer endpoints, breaking exact normalization. The final test uses fractions there as well.
