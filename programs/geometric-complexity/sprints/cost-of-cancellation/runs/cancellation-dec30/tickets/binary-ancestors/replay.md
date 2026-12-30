# Reproducing the evidence

Start with [the construction](control.md) and [the arbitrary redesign proof](redesign.md). See [scope and prior work](comparison.md) for the decision they address. All files are in this ticket directory.

## Commands

From the repository root with the checkout's pinned Lean toolchain and the adjacent mathlib build used in this run, execute

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/binary-ancestors
python3 -B "$t/checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Masks.lean"
)
node graph/github_math.cjs "$t/"*.md
node --test graph/test_markdown_math.cjs
```

Local versions were Python 3.14.0, Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Node 25.2.1. Python uses only the standard library with assertions enabled.

## Finite controls

[checks.py](checks.py) uses $`r=3`$, $`m=7`$ and the seven distinct nonzero binary columns. This small deterministic test has different proportions from the asymptotic sampling argument. It exhausts the following cases.

* The minimum real combination support is four on independent coordinates and five in the full raw basis. Integer elimination tests every possible column deletion up to the first loss of row rank. Repeated neighborhoods have minimum support one. The full and stopped path sums agree on at least two positive transitions per comparison, with a separate example of cancellation.
* All 128 nonzero-coordinate sign patterns at the simultaneous tie give the predicted simplex. Three fixed test spaces hit 8, 16 and 20 masks respectively. These counts check a forced-bit example, the effect of one pure independent direction, and a two-coordinate projection.
* All 1,024 strict sign records realize the expected scalar gradient. The inverse triangular map also prescribes one tying comparison at a time. Among 5,120 single switches, 2,688 change the winner and 2,432 leave it unchanged. Both endpoints or the sole remaining vertex are checked against all 152 indicators. The [spanning tree](tree.md) adds 1, 1, 1, 1, 3, 5, 12, 17, 38 and 72 vertices in reverse order, giving 151 edges.
* The [balanced and reoriented graphs](limits.md) give 3,072 sign and order tests of the two-level tournament and 7,168 support tests over relative sign changes, sequential switch records and nonempty comparison subsets. Changing the direction of a relative sign flip just negates that column, preserving the support count.
* All 59,049 prices in $`\{-1,0,1\}^{10}`$ agree in value and **all winning indicators** between the case decomposition and direct enumeration filtered by graph edges.

The repeated-neighborhood check exposed an early elimination error from iterating over an obsolete row after a pivot. The checked version reads each entry from the updated row. All reported counts use the corrected version. A plane through the origin in three dimensions contains at most three of the seven nonzero columns, by projection onto two coordinates. A coordinate hyperplane attains three. This separately gives the first minimum of four.

## Formal boundary

[Masks.lean](Masks.lean) proves `BinaryAncestors.pivots`, `BinaryAncestors.oneClass` and `BinaryAncestors.countMasks`. Lean reports precisely `propext`, `Classical.choice` and `Quot.sound` for each. The abstract input is a finite-dimensional real space with two linear forms at each bit. The theorem bounds any family whose masks each admit a common solution distinguishing the two options on at least the specified number of coordinates. See [the counting application](redesign.md) for how the nonzero solutions supply that premise.

The construction, random matrix existence, affine and circuit applications, [integer price list](prices.md), graph-geometric obstruction and asymptotic estimates are author hand proofs. The finite controls do not establish those general results. No independent verification or priority claim is attached.
