# Evidence for the proof-policy comparison

[Decision](result.md) · [Two games](alternatives.md) · [Relabelling limit](veto.md) · [Counting](count.md) · [Weak witness](weak.md) · [Star forest](forest.md) · [Exponents](reach.md) · [Larger gap](larger.md) · [Matching price sets](matching.md)

## Dependencies and changes

* I worked on [TABLE at d3730bf6a, (8)–(9)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/mixed.md) and its [family transfer (23)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/redesign.md). Those supply the order of choices and the common-law implication. Here (9)–(15) derive the weak policy from ordinary size, (28)–(30) allow every price set to be a matching, and (5)–(8) preserve a common-law obstruction under all sound ORs of edge permutations and negative masks. I have no independent verification of these new arguments.
* [TABLE at 74f22e67f, placement (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously), [hidden slots](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/slots.md) and [the hard law (9)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution) are earlier work of mine. Here (18)–(20) hide both values of each live bit under one graph law across indices. The law in (26) also precedes the choice of a fixed price set within the forest.
* [LIMIT at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) supplies the verifier records and [NATIVE at 0ae8955d5](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) the charged selector in (22). Here forest centers are mandatory singleton parts, leaving the actual labelled edges available for the threshold inputs.
* The rate comparison uses [LIMIT at 4dfaefff9, assertion 2](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence) with $`\alpha=1/2`$. [CHECK at 3cd1c978f](https://github.com/amcnamara/research-complexity/blob/3cd1c978f8542a63697ecc99d231979922bb6c51/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-raw/review.md) confirms the forward implication from the separate randomized shallow-guard premise at `4b8c94fe1a20272c0f9f31ad64899180ee2e0e98`. Its scope excludes the converse and the present constructions. No randomized premise is obtained here.
* [SHARE at 62fc78c07](https://github.com/amcnamara/research-complexity/blob/62fc78c07b5e827464c493b0d465d5fe7df6962e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/rigidity.md) recovers an invariant graph family from a count at the clique weight. In (8) an arbitrary edge bijection must preserve the true family at a higher weight, from which we recover incidence. The [GLOBAL obstruction at f158767e5](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/result.md) and [redesign at d68c9ac7a](https://github.com/amcnamara/research-complexity/blob/d68c9ac7a5ce0ba8d709dccd7eebb2311368992a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/result.md) concern positive full-cube score cuts. Their representation and premise differ from the two-rail proof test here.

## External comparison

| Source | Use and scope |
|---|---|
| [Stockmeyer, STOC 1983](https://doi.org/10.1145/800061.808740), [SIAM Journal on Computing 1985](https://doi.org/10.1137/0214060), [Trevisan, Stanford CS254, Lecture 7, Theorem 1](https://lucatrevisan.github.io/cs254-14/lecture07.pdf#page=1) | Approximate counting by random tests for nonempty sets is classical. In (10) we give the elementary constant-factor case, fix the maps simultaneously over all histories and pay for the existential tests using larger native HC sizes. The restriction to the actual negative replies in (12) and terminal gates (13) is a separate step. |
| [Ramras and Donovan, SIAM Journal on Discrete Mathematics, 2011](https://doi.org/10.1137/090765596), [Ganesan, v1, introduction](https://arxiv.org/pdf/1412.5055v1#page=2) | Once incidence is recovered, permuting the edges is the classical Johnson graph automorphism problem with subset size two and $`V\gt4`$. The star proof is included in full. The dense-layer extension argument precedes this step. |
| [Jukna and Lingas, STACS 2019, Definition 1.2 and Lemma 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=7), [JCSS 2022](https://doi.org/10.1016/j.jcss.2022.05.003) | Negation width and positive subcircuits for terms extending prime implicants provide a related comparison. Here a selected proof may use positive filler on an arbitrary dense true word. The order of the graph law, proof and priced labels matters. |
| [Kardeş, November 30, 2026, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) | The positive fixed-width construction has a degree depending on width. The present weak witness uses only the ordinary premise even at growing widths. The positive conclusion (22) uses an additional list hypothesis. |
| [Cslib Frontier at 377e003c, degree-three matching lower bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L80-L97), [host audit at e93b98658](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) | External input only for the separate larger-gap comparison and full-cube limitation. I consulted the pinned declaration. I did not rebuild that proof. The matching price sets in (28)–(30) use only elementary counting. |

**Search limits.** I searched the combined and program evidence, including semantic results, for proof policies, negative requests, approximate counting of candidates, clique permutations, automorphisms and matching restrictions. Some historical vectors were stale. I checked the offline academic graph by title, references and citations using the Stockmeyer publication identifiers, Johnson graph paper and related preprint, STACS and JCSS identifiers and the Kardeş preprint. The snapshot reported S2AG CS v2 of November 10, 2026 with citing years since 2020 and abstracts since 2018, Crossref to arXiv through July 2026 and arXiv metadata changes through December 25. Some older reference lists were empty. The Kardeş preprint had no resolved corpus identifier. Public statements and the linked expositions supplement the index. Older full texts, edition differences and recent citations have incomplete coverage. Priority remains open.

## Replay and coverage

Run from the checkout root with `math_project` set to the absolute root of a prebuilt Lean 4.19.0 project at the Mathlib revision below. The shared dependency was temporarily unavailable during [earlier verification](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay). For this ticket the required compiled imports were present at the pinned revision when used. I ran Lean directly without Lake or dependency changes. There is no pending loss of verification of these files.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Forced History Plant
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
  for f in Forced History Plant
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in weak plant bounds veto matching
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal statements

All seven declarations passed. The `#print axioms` output for `Policy.agree` lists only `propext` and `Quot.sound`. Each of the other six additionally uses `Classical.choice`.

| File | Declarations in `Policy` | What they check |
|---|---|---|
| [Forced.lean](Forced.lean) | `omitted`, `forcedMass` | A cardinality bound on omitted absent labels and the mass lower bound given forced heavy labels, the tail cap and sufficient total absent mass. |
| [History.lean](History.lean) | `agree`, `decay` | Equality of histories on restricted rails when the next address depends only on the history and all actual negative answers are paid. The logarithmic decay estimate for counts before successive negative answers. |
| [Plant.lean](Plant.lean) | `planted`, `joint`, `collect` | The finite sum for (18), the product lower bound and the sum over graph-dependent winners given a reference good mass and the conditional success bounds. |

The compilation to circuits, identification of the proof labels, graph geometry, minimax arguments, concentration, conditioning, mask and selector prices, asymptotic exponents, application of matching hardness and implications across lengths are hand arguments. The finite controls below check special cases.

### Executed controls

* [weak.py](weak.py) checked 1,072 affine moment and threshold cases, 1,152 toy histories, 129,024 branch rows across sets and 34,278 residual tails. Of 51,072 true rows, 13,691 required the fallback in this test. Explicit toy term families suffice for these controls.
* [plant.py](plant.py) checked 94,648 single-group draws, 44,046 density cases including 2,207 null fibers, 1,225 adaptive two-group cases, 1,536 small records and 1,704 reserve completions after masking.
* [bounds.py](bounds.py) tested 18 mixed lists with 54 marked sets and 10,572 reserve miss estimates. Of 198 illustrative large-integer occupancy examples, 97 cleared the tail margin and 101 stayed below. My first test expected all of them to clear it. The corrected test checks the exact crossover $`p\log_2 N\gt320(r/\log_2 N)^3`$ for those choices. The claim is asymptotic.
* [veto.py](veto.py) tested 990 thinning bounds, 863,158 minterm extensions, 738 edge pair counts, two controls outside the claimed range, 41 heavy-edge controls and 24 cyclic averages. An initial counting test with clique order three attempted an invalid negative lower index for the four-endpoint count. The corrected test uses zero there.
* [matching.py](matching.py) enumerated 23 uniform matching laws and 286,658 labelled subsets, tested 21,460 sparse inclusion bounds and checked the dense four-vertex control in (29).
