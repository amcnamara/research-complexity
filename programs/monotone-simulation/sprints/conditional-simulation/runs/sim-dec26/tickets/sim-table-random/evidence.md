# Comparisons and reproducible checks

**TABLE · reuse · candidate.** The [decision](result.md) is a structural implication at the fixed HALF-CLIQUE layout. No independent verification or priority claim is made here.

## Dependencies and related records

* [TABLE at bbc1b946b, (40)–(43)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md) fixes the exact experiment. [The guards (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure) and [the hash and local tests (14)–(16)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/blocks.md#proof-and-price) give a charged circuit once there is a good partition. I keep [the corrected dimensions and reverse lift](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) and the [optional decoder at 09cc567bc](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md). The new estimate (3) bypasses the need to control all bad sets with the fractional weights (41). [The earlier (49)–(50)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#boolean-survival-with-expensive-proofs) and [the sharp fractional threshold (51)–(54)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/slack.md) are tested explicitly in [controls.md](controls.md). The addressed pairs in (21)–(25) use [the disjoint address device](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#different-events-on-the-lifts) to test the power of *any* new polynomial guess menu on the same DAG.
* [ROOT at 2b8bef113, two endpoints](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/endpoints.md#separation-at-a-wide-gap) uses closure under biased additions for a circuit lower bound, following [Cavalar, Kumar and Rossman, Theorem 1.3 and Section 2](https://arxiv.org/pdf/2012.03883v2#page=4). [An older density argument at cc8d1ae0a](https://github.com/amcnamara/research-complexity/blob/cc8d1ae0a7ddba8e6369fc359110fc9b38f10039/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/spread.md#balance-the-anchors) conditions on prescribed rows and columns in a permutation problem. In (3) it is the unconditional mass of **failed product erasures** at a lower bias that controls the size of the selected challenge. Its residual law need not have uniform set sizes.

## External statements

* [Frankston, Kahn, Narayanan and Park, Theorem 1.6](https://arxiv.org/pdf/1910.13433#page=3) give the spread containment statement for bounded edge size and a uniform random set of specified size. See also [the Annals version](https://doi.org/10.4007/annals.2021.194.2.2). [Rao, Coding for Sunflowers, Lemma 4](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/Rao_2020_sunflower.pdf#page=2) has the logarithm of the inverse failure probability together with set size, for spread sequences and a uniform set of prescribed cardinality. [Mossel, Niles-Weed, Sun and Zadik, v2, Definition 1.1 and Theorem 1.2](https://arxiv.org/pdf/2209.11347v2#page=2) state the product-set result at constant success for a spread probability law. See [the published version](https://doi.org/10.1002/rsa.70008).
* [Park and Pham, Section 2, minimum fragment and Lemma 2.1](https://arxiv.org/pdf/2203.17207#page=5), also [JAMS 2024](https://doi.org/10.1090/jams/1028), supply the counting idea in (5). Our calculation sums absolute masses under independent erasures and only advances past a level with bounded loss. [Lovett's lecture notes, Theorem 2.12 and Lemma 2.13](https://www.ias.edu/sites/default/files/Shachar%20Lovett%20Lecture%20Notes%201.pdf#page=10) illustrate maximal conditioning and amplification. I treat the spread principle, maximal conditioning and fragment encoding as prior methods. Equations (1)–(6) include the full argument for the bias, failure level and quantifiers needed here.
* [Hendrey, Illingworth, Kamčev and Tan, Theorem 1.3 and Corollary 4.3](https://arxiv.org/pdf/2406.13402#page=3) relate strong colouring to links and to excluded sunflowers with small kernels, for fixed parameters. In this problem the number of colours required inside an edge grows and the hypothesis is a success probability after every small challenge. [Cherkashin, Theorem 1.1 and its proof](https://arxiv.org/pdf/1705.03797#page=3), also [Discrete Mathematics](https://doi.org/10.1016/j.disc.2017.10.030), uses independent uniform hyperedges against all colourings for the panchromatic problem, crediting the method to Erdős. Here the total palette can greatly exceed the size of an edge. The estimate after balancing in (18) and the simultaneous challenge constraint (14) yield a circuit obstruction in that regime. The additional list of possible zero guesses in (25) is a separate constraint.

## Discovery limits

I searched the shared program and historical indexes for fractional certificates, robust sunflowers, spread estimates and conditional failures, then read related arguments at their revisions. The local graph flagged staleness and some searches were lexical. I checked the academic graph for spread lemmas and expectation thresholds, and public sources for product and uniform spread theorems, high success probability, hypergraph colouring and the random-edge construction.

The academic snapshot reported S2AG CS v2 dated 2026-11-10, CS citing years from 2020, abstracts from 2018, arXiv metadata through 2026-12-25, Crossref to arXiv through 2026-07 and selected updates. I checked both citation directions for arXiv `1910.13433`, `2203.17207`, `2209.11347`, `2012.03883` and `1705.03797` and their publication DOIs, for `2406.13402` and its arXiv DOI form, and for [Rao's DOI](https://doi.org/10.19086/da.11887). The Annals DOI and Rao DOI did not resolve in that snapshot, several older records lacked outgoing references and the strong-colouring preprint lacked a local S2AG neighbourhood. I did not identify a separate journal edition for that paper. These checks leave priority open, including for the precise two-rate inequality.

## Replay

Set `math_project` to an absolute path to a compiled Lean 4.19.0 project with Mathlib at the pinned revision. After the [earlier temporary dependency loss](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay) I checked the pin and compiled imports before direct Lean runs. No verification was lost on this ticket. No Lake command, dependency replacement or concurrent restoration was used.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Core Fragment Simultaneous Colour Menu
do
  for i in $(sed -n 's/^import Mathlib\.//p' "$d/$f.lean" | tr . /)
  do
    test -f "$lib/.lake/build/lib/lean/Mathlib/$i.olean"
  done
done
(
  export LEAN_PATH=$(printf '%s:' "$root"/*/.lake/build/lib/lean)
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Core Fragment Simultaneous Colour Menu
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in spread transfer colour menu
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Scope of the checks

All five files passed the final direct Lean replay. All fifteen `#print axioms` results used `propext` and `Quot.sound`. All except `balance` and `binGuess` also used `Classical.choice`.

| Formal file | Verified pieces | Hand arguments still required |
|---|---|---|
| [Core.lean](Core.lean) | `extract` proves the maximisation step of (4), including the size of the core. `fromMean` bounds mass outside failure. | Product containment, conditioning and the use of monotonicity. |
| [Fragment.lean](Fragment.lean) | `decode` recovers the mask and locates its fragment. `thinning` retains every absolute spread inequality. `retry` checks the one-step potential. | Product probability sum, mass retained over levels, coupling and (6). |
| [Simultaneous.lean](Simultaneous.lean) | `cancel` checks the algebra of (9). `fixSample` finds a simultaneous finite draw given the individual failure counts. `labels` checks the logical order at the last OR. | Independent sampling, hash injectivity, honest flags, guarded projection, gate and degree counts. |
| [Colour.lean](Colour.lean) | `balance` checks (18). `completion` counts the fresh demand labels. `hitBound` bounds the weight of a finite union. | Expectation, concentration, random hyperedge existence and signed implementation. |
| [Menu.lean](Menu.lean) | `binGuess` checks the factor in (24). `failDemand` and `rescue` prove the threshold and restoration counts. `disjointPrice` proves disjoint charging. | Address law, compatibility, sizes, population and asymptotic separations. |

The computations below are finite controls. They use no numerical extrapolation for the stated asymptotics.

* [spread.py](spread.py) went through 193 nonempty increasing failure families on one to four labels, 5,134 inclusion tests and 1,543 short-core bounds. It checked 697,316 fragment decodings, 420,984 weight inequalities, 6,642 expected losses, 5,120 retry bounds and 432 rare-event cases.
* [transfer.py](transfer.py) checked 19,800 colour assignments including 8,726 with overlapping erasure failures, 960 product probabilities, 274,410 removal profiles including 91,218 with multiple choices, 5,150 completions, 9,926 clipping exclusions, 624 block budgets and 72 copy bounds.
* [colour.py](colour.py) checked 10,738 balanced minima, 10,336 smoothing moves, 54 ordered prefix bounds and 429 expectations. Four fixed-seed demand lists passed exhaustive tests on 291 challenges and 74,316 colour assignments altogether.
* [menu.py](menu.py) compared 1,792 product masks and 336 challenges, tested 363 address guesses, 1,890 threshold cases, 531 blocked guesses, 168 clustered demands and 110 profiles of disjoint rows.
