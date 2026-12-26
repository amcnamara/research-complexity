# Sources, checks and remaining premises

[Decision](result.md) · [Crossing](counts.md) · [Decoder](decoder.md) · [Subsets](subsets.md) · [One outside](fiber.md) · [Selection](outside.md)

## Earlier work and attribution

* This is a continuation of my [TABLE one-forest criterion at 9d3a41d80, (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md) and [matching history and depth tests at 5d4f7863c](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/result.md). The [visible-role filling](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/control.md) can expose enough information for one sound positive branch on the support of two specific laws. The present crossing fixes all outside bits, allows arbitrary depth and compares the number of positive counts after suppressing all unused priced negatives. The local test (19)–(22) uses a different layout and keeps the successful fraction even for an entry chosen for just one subfamily. The earlier [larger-gap obstruction](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/larger.md) changes the promise and imports a hardness theorem. Neither change enters here.
* The placements use [LIMIT at 392ace1af, local records](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) and [TABLE at 74f22e67f, (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously). The conditional cost of choosing descriptions is repeated use of [the ordinary projection at 9d3a41d80](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#a-fixed-circuit-for-approximate-sizes). The [LIMIT equivalence at 4dfaefff9, assertion 2](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence) compares positive bands with a signed-advantage law. Here the quantified laws are of true words on a single outside and the sampled event is a cheap proof.
* The message argument is the classical fooling-set method, e.g. [communication complexity notes, Section 2.1.1, Lemma 2.5](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/lectures/l02.pdf#page=1). The extra issue is that a crossed word can have the wrong weight and need only be accepted with a partial mask. Equations (1)–(4) handle both constraints. The binomial deviations in (16)–(17) follow from the exponential moment of a sum of independent indicators. For mean $`\mu`$ the half-mean tail is at most $`2^{\mu/2}\exp(-\mu/2)\le\exp(-\mu/8)`$ by applying Markov to two raised to the negative sum.
* The classical question of detection by subset counts already has order $`m/\log m`$. See [Lindström, 1965, Section 1](https://doi.org/10.4153/CMB-1965-034-2) for the binary detecting-set formulation and [Cantor and Mills, 1966, Section 4, Lemma 3](https://doi.org/10.4153/CJM-1966-007-2) for the doubling and parity argument underlying (7). I claim no priority for ordinary reconstruction, the order of the detecting bound or the binary variant in (7). The additional guarantee here is a polynomial positive inverse from unary count thresholds on an entire growing interval, with arbitrary behavior at wrong candidate subtotals.
* [Rawat, Papailiopoulos, Dimakis and Vishwanath, introduction](https://arxiv.org/pdf/1402.2011#page=1) study disjoint recovery sets in storage codes. The disjointness here applies to the **rows of source bits** in the other parts of the lines. One line need not identify the target when its neighborhood total is underestimated. Equation (12) instead uses their joint loss of credit. [Brightwell, Kierstead, Kostochka and Trotter, Theorem 1.11](https://trotter.math.gatech.edu/papers/94.pdf#page=4) separate close incomparable levels by linear extensions. A linear extension can have an exponential range and need not be an unweighted subset count. Its existence gives no binary gate price for positive recovery from (8).
* [Valiant, 1986, abstract](https://doi.org/10.1137/0215037) concerns simulation for slice functions. Equation (9) uses known weight only locally. [Kardeş, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464#page=10) give the fixed-width argument and fixed savings. The decoder here recovers **positive input bits**, leaving all negative prices of the original entry intact. It gives no replacement for the entire function on a growing interval starting from ordinary size alone.

## Coverage

I used the shared semantic index for detecting matrices, subset tests, partial rails, fixed price sets, balanced lifts and outside selectors, then inspected the cited program arguments. I searched the offline academic index for determining collections, detecting matrices, coin weighing, suborders of the Boolean lattice and monotone simulation. The snapshot reported S2AG CS v2 dated 2026-11-10 with CS citing years from 2020 and abstracts from 2018, arXiv metadata through 2026-12-25, Crossref to arXiv through 2026-07, and selected updates.

I checked both citation directions on the Cantor–Mills, Lindström, Valiant and Boolean-suborder DOIs, arXiv `2612.00464`, `1402.2011` and its [published identifier](https://doi.org/10.1109/TIT.2016.2524510), and both identifiers for [the resolving-set comparison](https://arxiv.org/abs/2012.00396) and [its publication](https://doi.org/10.1016/j.dam.2021.11.016). The two classical detecting papers and the order paper did not resolve there. The two availability records were separate, the recent negation preprint lacked a resolved citation neighborhood, and some older records had no outgoing edges. I searched current public sources on quantitative group testing, recursive detecting matrices, disjoint recovery sets, order embeddings and positive simulation and consulted the primary statements linked above. The search is partial, especially for other names or editions of old coding results. **Priority is open.** This is a candidate argument with no independent verification here.

## Replay

Use a precompiled Lean 4.19.0 project and set `math_project` to its absolute root. The shared Mathlib dependency [had previously lost compiled imports](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay). I checked the pinned revision and required compiled imports before running Lean directly. There was no verification loss in this ticket, no Lake invocation and no dependency change.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Cross Score Mass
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
  for f in Cross Score Mass
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in cross decoder subsets fiber outside
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal scope

The final direct Lean replay passed. All ten `#print axioms` results reported exactly `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked | Remaining input |
|---|---|---|
| [Cross.lean](Cross.lean) | `extend` restores the exact upper weight. `deficit` finds the empty pair. `capacity` proves the message injection. | Partial evaluation monotonicity, crossing for count transcripts, upper soundness and the layout. |
| [Score.lean](Score.lean) | `recover`, `signs`, `full`, `lost` and `decode` check the row arithmetic, exact complements and recovery despite arbitrary incorrect guesses. | The recursion and its price, disjoint placement, exact-subtotal tests and implementation of threshold scores as a positive circuit. |
| [Mass.lean](Mass.lean) | `relative` checks the conditional loss by lift. `extract` extracts one fixed draw from the averaged bound. | Uniform marked-position law, conditional survival and sound restrictions. |

The asymptotic estimates, graph constructions, greedy coverage, ordinary selector and transfers between size statements are hand arguments.

## Finite controls

* [cross.py](cross.py) checked 501,346 extensions, including 322,070 strict deficits, 158,216 identical adaptive transcripts and 48,768 layout margins. There were 7,555 cases where equal left contributions alone did not protect the adaptive answers. This is why (4) counts two sides for adaptive sets.
* [decoder.py](decoder.py) checked 1,022 ordinary reconstructions, 18,172 line neighborhoods, 112,128 scores, 112,017 interval bit tests and 11,808 cases with arbitrary lower guesses. With one fewer line, 75 abstract credit patterns tied the reduced threshold for an absent bit. The small row truth tables are finite controls only.
* [subsets.py](subsets.py) counted 207,483 placements, 15 tail controls and 5,501 conditional orientation classes. It tested 233,807 domination witnesses and 6,927 fully covered weight records.
* [fiber.py](fiber.py) checked 174 lift fibers, 366 exact reserve completions, 280,719 conditional mask cases including 1,410 in the half-loss regime, and 28,560 finite averages including 1,944 tight ones.
* [outside.py](outside.py) checked 65,808 prefix selections and 25,600 rail evaluations, including 11,200 with an unset pair and 1,024 with a repeated intermediate predecessor.
