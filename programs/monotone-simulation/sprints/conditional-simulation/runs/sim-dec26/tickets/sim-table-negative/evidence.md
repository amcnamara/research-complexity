# Proof comparisons and replay record

[Decision](result.md) · [Two weights](endpoints.md) · [Common copies](slots.md) · [Graph and selector](placement.md) · [Eligible set](eligible.md) · [Opposite reads](overlap.md) · [Matching](lower.md) · [Pools](pools.md) · [Published alternative](published.md) · [Capacity](capacity.md)

## Comparison at the assigned revisions

| Input | What carries over | Changed premise or cost |
|---|---|---|
| [TABLE at be4a0946f, proof rule and (14)](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/proofs.md) and [cutoff (9)–(13)](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/guard.md) | A proof can be counted by **distinct** negative positions. One enabled consistent proof on a first-weight true input can suffice for completeness. | The earlier native safe extension starts from a smaller **no** graph and avoids the negatives of its proof. It does not buy a circuit deciding whether a suitable proof exists. Here we buy whole restrictions of the signed DAG using (1) or (20). The input length changes. Actual proofs see both signs consistently and the reserve gives one no completion of each copy. The bounded-overlap extension (13) spells out the extra charge when the proof is only enabled. |
| [ROOT at 2b8bef113, two mask families](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/pins.md) and [request estimate (1)–(3)](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md) | Make the selected negative inputs genuine and suppress all other negatives, pay the OR of fixed positive copies, permit a different successful proof on every low yes. | ROOT shifts the dense seed weight by removing pins and protects a small witness, with a high-no hypothesis on signed gates for the disclosed-pool argument. We use every positive on the presented native graph if necessary. An absent bit has many unseen locations even after the positives are revealed. A single higher weight of genuine rejection suffices in (20) and (21). No depth of successive request responses or charge per cumulative deletion set is assumed. |
| [NATIVE fixed placements](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md) and [LIMIT layer maps](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) | Transversals, independent spare vertices and an adjustable offset. Local records for a small ordinary circuit give certificate vertices. | Here a data bit can use any one of many links under the same constants. The balanced packing (8) and the split in (19) reserve both kinds of links inside the same set. The number of gates is charged after taking actual copies. No compatible placement is discovered at run time. |
| [LIMIT sparse ceiling](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets) | A hard bounded-degree host fits at a small native order and tests full matching on its actual input bits. | Here the larger source is signed. A greedy distribution and hidden locations force many negative **leaves**, even with positive reads on all the same positions. (21) uses the full reserve in one test without a covering assumption on successful intermediate weights. |

The earlier proof-table and decomposition bounds do not enter (1)–(21). The distinct cost in (2) counts labels on a single proof. Work may be shared across its uses, since the two rails of every physical position are wired once per copy. In (7) the threshold recurrence can use at most $`r(r+1)`$ binary gates plus one AND into the answer, within $`2r^2`$ for $`r\ge2`$. For $`r=1`$ the threshold is a wire or a constant. When $r$ different weights are OR-ed as in (20), the per-copy allowance of one routing OR also covers joining the terms across weights.

## External inputs and attribution

* [Jukna and Lingas, STACS 2019, Definition 1.2, Lemmas 2.2–2.3 and 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=6) and [JCSS 2022, pages 90–105](https://doi.org/10.1016/j.jcss.2022.05.003) are the published precedents on bounded negation width. The joint OR of positive restrictions is classical. Their reduction uses terms extending the prime implicants of the computed function. Our proof is selected at a **dense layer** of a larger instance and can read unrelated positive filler. The bound is local to a set, can depend on the presented word, and is combined with a specific rejection promise. There is no claim to the general restriction argument.
* [Kardeş, preprint v1, November 30, 2026, Lemma 4.1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=8) gives a compatibility graph and the fixed-saving baseline. The short example (14) uses the fixed two-layer construction under the ordinary premise. Neither the positive implication nor the matching test needs the preprint for the new proof. The final selector uses [the explicit NATIVE accounting](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md).
* The sparse lower bound in (9)–(12) and (21) is an **external formal input**. I checked the [pinned Lean statement at 377e003c](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107) against [the prior host audit](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build record](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). It concerns existence of an eventually hard family, with the host chosen before the circuit. I have not rebuilt that dependency or established publication review for note 000153. The alternative (15) uses [Cavalar, Kumar and Rossman, Theorem 2.19, v2, August 5, 2022](https://arxiv.org/pdf/2012.03883v2#page=12), [published version](https://doi.org/10.1007/s00453-022-01000-3). The use of rounded parameters and the new reduction are specified separately there.
* [Bollobás, On generalized graphs (1965), lemma on page 448](https://web.vu.lt/mif/s.jukna/EC_Book_2nd/Bollobas.pdf#page=2), [DOI](https://doi.org/10.1007/BF01904851), is the set-pair precedent for (16). We give the permutation proof and use the count for an address prediction question. The crossing calculation in (12) is a bounded-differences argument supplied in full.

**Discovery scope.** I searched the project graph and original Git records under negative proof, negation width, masks, hidden positions, permutation concentration and set pairs. Semantic search had stale vectors for some historical collections. The offline academic graph reported S2AG CS v2 of November 10, 2026, Crossref to arXiv through July 2026, and arXiv changes through December 25. Its CS citations since 2020 and abstracts since 2018 have limited coverage. I checked references and citations for both Jukna–Lingas DOIs, the CKR preprint and DOI, and the Kardeş preprint, and checked public primary statements. A broad set-pair title query reached a local resource limit. A restricted retry and the 1965 DOI lookup gave no usable local match, so I used the original paper and the later proof linked in [capacity.md](capacity.md). Preprint index gaps, edition differences, subsequent developments and literature priority remain open. This submission is not an independent review.

## Replay

Run from the checkout root with `math_project` set to a **built** Lean 4.19.0 project whose Mathlib revision is `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The replay reads the installed files without invoking dependency management.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for i in Data/Finset/Card Data/Fintype/BigOperators Data/Fintype/Pi \
  Algebra/BigOperators/Group/Finset/Piecewise Algebra/Order/BigOperators/Group/Finset \
  Algebra/BigOperators/Ring/Finset Tactic/Linarith
do
  test -f "$lib/.lake/build/lib/lean/Mathlib/$i.olean"
done
(
  export LEAN_PATH=$(printf '%s:' "$root"/*/.lake/build/lib/lean)
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Rails Hidden Common
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in circuits layouts controls
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The shared Mathlib configuration became unavailable during verification at 12:30 UTC on December 26. The pinned revision was back before its compiled files. Verification of the final counting lemmas was temporarily incomplete. After confirming the required compiled imports were present at 12:34 UTC I reran the checks against the pinned build, using the read-only procedure above. The temporary failure provides no theorem evidence.

### Printed Lean dependencies

| File | Declarations | Printed axioms |
|---|---|---|
| [Rails.lean](Rails.lean) | `sound`, `preserve` | None |
| [Rails.lean](Rails.lean) | `fillExists` | `propext`, `Classical.choice`, `Quot.sound` |
| [Hidden.lean](Hidden.lean) | `twice`, `one`, `total`, `invisible`, `keep`, `across` | `propext`, `Classical.choice`, `Quot.sound` |
| [Common.lean](Common.lean) | `mem_left`, `shrink` | `propext`, `Quot.sound` |
| [Common.lean](Common.lean) | `step`, `covering`, `sampler`, `hard` | `propext`, `Classical.choice`, `Quot.sound` |

The first file proves domination and preservation for a monotone two-rail predicate and cardinal availability of filler. The second uses a slot exchange involution, then bounds the eligible mass by twice the accepting mass and sums over inputs. Its request set for a present label or ineligible case is empty. The third proves finite covering from rational miss bounds and the dual existence of a hard subset from a list obstruction. For the hard-subset implication one can round the success fraction down to a reciprocal power of two, increasing the sufficient list length by at most a factor of two. The exact real-valued estimates in the text are hand arguments. The circuit interpretations, geometric layouts, mask and selector costs, hard input applications, concentration, prediction and asymptotics remain hand arguments.

### Finite tests

* [circuits.py](circuits.py) instantiated 11,726 binary copies and 93,808 old input rows, with 13,676 low cases and 50,946 additional conditional placement rows. Its synthetic signed terms use both exposed positive addresses and unseen negative requests. It compares cyclic reserve sets with the required marginal counts. It exhibits false positives on leaking a negative into a retained positive, losing the reserve, testing the original weight instead of the retained one and dropping (7). The initial three-slot two-positive control left too much possible weight to expose the latter defect. A two-slot case allowing two deleted bits per mask exposes it.
* [layouts.py](layouts.py) checked 78,848 small graphs on certificate parts and 144 expanded graphs at two levels of spare filling. It exercises stars, full and partial bipartite sets, matching and native HC certificates, 12 cyclic and three star packing controls with scaled constants, 19,745 capacity orders, 18,152 split and singleton margins, six direct edge-pair counts and 330 large-integer gap roundings. The graph checks use basic clique enumeration on the small unpadded parts.
* [controls.py](controls.py) exhausts the two small native low layers for the proof examples, with 10,010 graphs, 8,440 true and six distinct forced overrides. It checks 80 pivotal and revealing pairs, the permutation calculation on 720 orders and the conditional prediction bound for 320 rational laws. These controls do not supply asymptotic lower bounds.
