# Evidence and verification scope

[Decision](result.md) · [First law](law.md) · [Histories](history.md) · [Pair law](pairs.md) · [Depth](depth.md) · [Incidence](incidence.md) · [Outside reads](outside.md) · [Profiles](profiles.md) · [Control](control.md)

## Earlier work and the exact change

* I wrote [TABLE at 9d3a41d80, (9)–(15)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md) and its [one-forest condition (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md). The former charges all negative replies in a history. Its [terminal branches](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md) use few additional priced positives. Its [matching sets (28)–(30)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md) can be different for each entry. The present test requires one forest and permits a different winning entry per graph. My [larger-gap obstruction](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/larger.md) needs sparse matching hardness and a sufficiently large logarithmic gap. Neither is invoked here. I have no independent verification of this new ticket.
* The physical construction uses my earlier [TABLE shift at 74f22e67f, (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously) and the [LIMIT records at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit). A single balanced threshold makes every high datum indispensable after adding the specified number of unrequested spares.
* [LIMIT at a053f751e, (13)–(14)](https://github.com/amcnamara/research-complexity/blob/a053f751e74898b6d0fb8e824bb3616738320878/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path) bounds reached transcript changes by a switching argument. [LIMIT at 9b3394a11](https://github.com/amcnamara/research-complexity/blob/9b3394a11674f9d21d35bb052f8146f355cbbf99/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-depth/result.md#what-the-read-cost-measures) measures adaptive reads for fixed guards. Here the conditional independence is on unused **orientations** before fixing the total counts. One test circuit includes every proof of small block depth after restricting its input cube. There is no assumption that the original computation or its address tests have bounded depth.
* [SYNTH at c7c803965, (10)–(11) and (18)](https://github.com/amcnamara/research-complexity/blob/c7c80396562a122d7daeecb4c1be98ed8f85a1b6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/degrees.md) is compared in [profiles.md](profiles.md). The early incidence comparison was published at `7dec1e54f` before this comparison was requested. The two-switch illustrates the information distinction. This is neither a review of SYNTH's transfer nor a new construction for multiple forests. The [separate visible-layout control](control.md) compares its use of optional links with the [set encoding at the same revision](https://github.com/amcnamara/research-complexity/blob/c7c80396562a122d7daeecb4c1be98ed8f85a1b6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/demand.md#encode-a-set-while-preserving-a-true-graph).

## Primary comparisons

| Source | Scope and status |
|---|---|
| [Hoeffding, JASA 1963, Theorems 1 and 4](https://doi.org/10.1080/01621459.1963.10500830), [Bardenet and Maillard, v2, Proposition 1.2](https://arxiv.org/pdf/1309.4029v2#page=2), [Bernoulli 2015](https://doi.org/10.3150/14-BEJ605) | Published sampling inequality used in (3). The other tails use elementary independent bounded-variable estimates before the conditioning costs. |
| [Rossman, June 21, 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6) | External circuit result for (16)–(19) only. The theorem gives an exponential decision tree depth tail under a product restriction with free probability inverse in a power of the logarithm of size. Its proof displays the dependence on circuit depth. I used the public manuscript and have no separate review or formal verification of this version. |
| [Rossman, CCC 2019, Theorem 3 and circuit consequence](https://drops.dagstuhl.de/storage/00lipics/lipics-vol137-ccc2019/LIPIcs.CCC.2019.1/LIPIcs.CCC.2019.1.pdf#page=3), [Harsha, Molli and Shankar, January 5, 2023, v3](https://arxiv.org/pdf/2212.08397v3#page=1) | Related published criticality result for regular formulas and later general formula result. The circuit estimate suffices here. No small formula is assumed for the proof family. |
| [Jukna and Lingas, STACS 2019, Definition 1.2 and Lemma 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=7), [JCSS 2022](https://doi.org/10.1016/j.jcss.2022.05.003) | Negation width controls extensions of prime implicants in the formal DNF. Here the input is a dense true graph. We compare all actual negative observations with the distinct labels on one winning proof and the depth of its remaining paths. |
| [Li, Wu and Yang, June 11, 2025, v3](https://arxiv.org/abs/2403.03530v3), [related TCS 2026 article](https://doi.org/10.1016/j.tcs.2026.116192) | Their weight is the size of the accepting set of a function. The present law fixes input weight, and (9) counts mismatches in the adaptive answer sequence even at a prefix chosen afterwards. |
| [Gan, Loh and Sudakov, January 9, 2014, v2](https://arxiv.org/abs/1311.4147v2), [journal version 2015](https://doi.org/10.1017/S0963548314000546) | Extremal counts of fixed-size independent sets at given minimum degree are related to the candidate representation. The negative graph here has many isolated vertices. The needed count ratio conditions on specified endpoints and previous misses. Equations (20)–(23) are derived directly. |

**Discovery limits.** I searched the project records and the combined and program indices for partial histories, negative probes, single forests, adaptive read costs, switching, sensitivity, criticality and incidence counts. Some historical vectors were stale. I also searched the offline academic graph by title and identifiers, including both directions of citation lookup for the two sampling references, the CCC paper and related formula preprint, the two negation width versions, fixed-weight query work and fixed-size independent sets. The snapshot reported S2AG CS v2 of November 10, 2026 with citing years since 2020 and abstracts since 2018, Crossref to arXiv through July 2026 and arXiv metadata changes through December 25. Some older identifiers had no corpus match or no local references. A broad criticality text search hit a temporary storage limit. I used narrower title and identifier searches and retrieved the primary theorem directly. The 2017 manuscript had no exact title match in that index. Edition differences, recent citations, independent replication and priority remain unresolved.

## Replay

Use a prebuilt Lean 4.19.0 project and set `math_project` to its absolute root. The shared Mathlib tree had temporarily lost compiled dependencies in an [earlier ticket](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay). For this ticket I checked the pinned revision and required compiled imports before execution, ran Lean directly and checked the revision again. There was no loss of verification here, no Lake run and no dependency change.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Pivot Runs Star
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
  for f in Pivot Runs Star
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in prefix pairs depth incidence profiles control
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Lean coverage

All eight declarations in `ForestTest` passed. The following lists the final `#print axioms` outputs.

| File | Declarations and scope | Axioms |
|---|---|---|
| [Pivot.lean](Pivot.lean) | `pivot` checks survival and forcing under single deletions, `upperWeight` the exact weight, `mismatch` the decomposition into paid, bypassed and unobserved labels. | Each uses `propext`, `Classical.choice` and `Quot.sound`. |
| [Runs.lean](Runs.lean) | `sound`, `survives`, `pivotal` check the budgeted expression semantics in (14) with general leaf predicates. | `sound` and `pivotal` use `propext` only. `survives` uses no axioms. |
| [Star.lean](Star.lean) | `enclose` and `boundary` check the product inequalities and exact factor-16 cutoff in (21) for positive miss count, assuming the displayed probability bounds. | Both use `propext`, `Classical.choice` and `Quot.sound`. |

The placement, random laws, conditioning, transcript arguments, depth and DAG costs, application of criticality, incidence ratios from combinatorial counts, injections, profile comparison and layout decoder remain hand arguments. In particular the external criticality theorem and the whole asymptotic claim have not been formalized here.

### Finite controls on final replay

* [prefix.py](prefix.py) checked 52,838 deletions, 14,484 wrong-gap controls, 49,146 adaptive runs including 45,492 with repeats, 312 binomial rows and 335,922 paid or bypassed cases. In 7,419 small runs some hindsight prefix attained the low test cost used by the script. Equation (7) is a tail bound.
* [pairs.py](pairs.py) checked 6,069 conditional orientation sets, 40,320 role words, 10,080 balanced words, 1,440 swaps, 2,880 projections and six independent-role counts.
* [depth.py](depth.py) compared truncation with 12,333 proof choices on 729 DAGs, 574 with sharing. It also verified the restriction inequality underlying (17) on all 276 Boolean tables of one to three bits with 1,588 tail comparisons.
* [incidence.py](incidence.py) checked 33 direct counts, 2,094 conditional parameter cases, 960 small negative graphs with a large free pool, 4,112 interleaved reply words and 136 forced unread positives. It includes the outside-miss control after (27). An initial example with 64 vertices fell outside the window. With three neighbors forced out by the center and one additional edge from a neighbor, conditional avoidance of that extra endpoint is $`29/60\lt49/100`$. The test retains the failure and uses 20,480 vertices for the bound, counting the unused pool by binomial coefficients.
* [profiles.py](profiles.py) checked 48 incident-edge comparisons on four orders and 16,336 full-star rounding estimates.
* [control.py](control.py) checked 324 weight and bucket margins, 192 role words and 768 fills. In a small containment example, 3,072 decoding tests gave 384 acceptances with no false positive and missed 336 true cases through the chosen label. This tests the danger of granting completeness for arbitrary labels.
