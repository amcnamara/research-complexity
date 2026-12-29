# Verification and scope

**PRIOR · self-checks only.** These tests cover components of the hand argument. There is no independent verdict on this combination.

## Replay

From the checkout using Lean 4.19.0 and prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at the indicated package path, run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-deficient-relations
for file in colors small switches fibers count intersect tables supports
do
    python3 -B "$d/$file.py"
done
node graph/github_math.cjs "$d"/*.md
(
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    cd lean
    for file in Cut Merge Local Fiber Switch Count Image
    do
        "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
    done
)
node --test graph/test_markdown_math.cjs
```

## Formal coverage

All seven Lean files passed with warning errors enabled. In the table $A$ denotes `propext` and `Quot.sound`, and $B$ adds `Classical.choice`. These are the full reports from `#print axioms` grouped by set.

| File | Checked step | Axioms |
|---|---|---|
| [Cut.lean](Cut.lean) | Codimension of the intersection, rank bound for successive readings with injective last reading, incidence calculation with a single loss | `pure_loss` and `crossing` use $B$, `terminals` uses $A$ |
| [Merge.lean](Merge.lean) | Digit at an isolated bucket, exact conjunction given coverage and a common injective pair, one-bit clipping | `exact_digit` and `intersection` use none, `clipped` uses $A$ |
| [Local.lean](Local.lean) | Collapse of a short sum, one-bit extension from closure of equations, contradiction from disjoint pairs | `collapse` and `separated` use $A$, `one_more` uses $B$ |
| [Fiber.lean](Fiber.lean) | Dimension correction for two projections assuming the first kernel count, score and growth arithmetic | `join` uses $B$, `score` and `step` use $A$ |
| [Switch.lean](Switch.lean) | Strict kernel shrink by a separated update and numerical slack after sparse changes | `shrink` uses $B$, `sparse_loss` uses $A$ |
| [Count.lean](Count.lean) | Local slack plus rank and hidden dimension, product of powers, joint cut budget | `slack` uses $B$, `product_count` uses `propext`, `cost` uses $A$ |
| [Image.lean](Image.lean) | Existence of an image attaining the full count threshold and the arithmetic of a conservative rank estimate | `some_map` uses $B$, `guard` uses $A$ |

The state gluing, rank interpretations, existence and spacing of graphs and samples, support preservation, counting of gates, reach of the guards, local distributions, asymptotics and conversion to the full closures are hand deductions. No imported Lean result about the placed host is inferred from these small files.

## Finite adverse tests

* [tables.py](tables.py) tested two nonempty lists on three parallel binary links in all 65,025 cases, of which 62,463 were feasible. Across two shifts it found 2,850 odd cases. At 120,058 shifted tests with at most two live states on each side the intersections were exact. In 1,867 cases an individual map reported a possible odd witness that the intersection removed. A first control using the even plane missed this effect. The retained plane equates the last two bits. The replay also checks 992 cut and subspace combinations on the complete three-by-three bipartite graph. These use the earlier two-loss inequality and compare the surviving rank to the whole-space projection. The one-loss inequality uses the separate proof in [rank.md](rank.md).
* [supports.py](supports.py) tested all 65,536 masks on a four-cycle. Counts for a short row, the incidence criterion and affine feasibility were 26,440, 28,152 and 35,049 respectively. The two-site cutoff marked 5,800 masks including 3,152 with short rows. That cutoff is too small even for a forced path on three sites. With the corrected cutoff three, 824 masks were marked, including 368 with short rows, and all 4,386 forced cases passed. Each cutoff tested 524,288 single additions. This retains the failure of the smaller cutoff.
* [colors.py](colors.py) checked all 512 graphs of type size two. Exactly 192, 288 and 32 had kernel sizes four, eight and sixteen. One tested minimum balanced crossing was four. On a complete three-by-three example 262,144 choices of wire shifts and further permissions gave 5,760 failures and 190,848 repairs of incompatible shifts. It compares feasible check sums to the four possible slope choices.
* [small.py](small.py) uses a nine-coordinate Latin incidence system. An impossible two-bit query has consistent answers over all 130 scopes of size at most three with 333 one-bit projection checks. There are four homogeneous solutions, and three seed values suffice and are necessary for the displayed two-known propagation. This is a finite control for the relations, without an inference about large-set expansion.
* [switches.py](switches.py) verifies both new kernels for every eligible exchange at type size two. It checks 9,216 pairs of extra solutions on 320 graphs, 36,864 successful increments with multiplicity, 1,440 distinct directed switches and 576 two-bit queries on the minimal kernels. It separately checks the differing-pair argument on 20,856 pairs of binary columns. This size has no widely separated neighborhoods. Spacing is proved in [switch.md](switch.md).
* [fibers.py](fibers.py) compares the joined summary with direct external projection of two three-bit hulls. For one or two common bits and no further cut it found 2,359 and 1,983 feasible pairs of distinct hull choices, with a positive net dimension correction in 720 and 528. With one common bit and one further cut it found 2,359 feasible pairs and 240 positive corrections. Both root cases verify the maximum over all submasks on 65,536 masks and 524,288 increments each. There were 2,640 and 6,400 feasible masks, with both lists of size at least two, having an infeasible immediate predecessor.
* [count.py](count.py) checks the improved tree count on all 65,536 tuples of four three-coordinate binary direction spaces. There were 8,996 with both the invisible and the annihilator dimensions positive, and 47,637 with a rank saving when reading just exterior parity. It checks the fiber sizes and final rank directly by enumerating the internal and external assignments.
* [intersect.py](intersect.py) checks the two orders of aggregation in the [compressed count](dimension.md). Across 448 merges, 215 had positive dimension. In all 215 a single destination could lose pairs. In 424 cases intersection corrected a collision in some destination. The largest final image size was exact throughout. The overflow test on two-bit coordinate projections worked on all 16 subspaces of three bits.

These are semantic control calculations. They do not enumerate the enormous fixed physical family or measure its asymptotic gates. The parity equations and the guard scores are tested separately.
