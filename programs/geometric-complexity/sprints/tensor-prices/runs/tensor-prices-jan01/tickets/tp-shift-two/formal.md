# Formal checks of the count comparison

[Counts.lean](Counts.lean) checks the following parts of the [proof](counts.md). This is an author check. All nine `#print axioms` commands return only `propext`, `Classical.choice` and `Quot.sound`.

## Integer counts and real coefficients

* `CountShift.circ` takes the minimum of a residue and its complement. `mix` starts at period one with zero and adds $`(2/3)^j(C_{2^{j+1}}-C_{2^j})`$ in the step from $j$ to $`j+1`$. Collecting coefficients gives $`B_j`$ after $j$ steps.
* `CountShift.root` proves that every nonzero integer difference pays at least one. It uses two possible lifts of a residue when the period doubles. `leaf` checks the exact unit and zero values.
* `coeff_step` and `reserve` prove the coefficient conditions and (2) at all heights. `merge` proves the algebra of (3) with integer difference parity. It takes the old and new mixtures as arguments and assumes that the new one is parity divided by three plus the remaining function. `farConstant` proves nonnegativity of the separated constant under the gap and parity bounds. `farSplit` checks the expansion into a periodic term and four products.

## What the square theorem assumes

`CountTree.Word` is a balanced binary tree with a Boolean at each leaf. `Width` exhibits separate nonnegative real factors on the row and column types with a finite common label type. It compares the actual number of labels to a real upper bound. `telescope` proves the exact cost recurrence. `weightSquare` plugs in the explicit potential and proves a square width of at most

```math
 \big(50b\,2^K+2^K+1\big)^2
```

for any two families of height $K$ words with distinct counts across the two families, at any one shift $`e\le1`$. The root is priced once by the row count, absorbing the shift directly. The decomposition premise is that there is a single $`b\ge0`$ giving the following width at every height $k$ for one merge on two children with $`2^k`$ leaves each.

```math
 b\,2^k(k+1)(9/10)^k
```

Indeed the hand estimate after (4) suffices because $`2^{-3/5}\le2^{-1/5}\lt9/10`$. Lean checks the sum using the exact expression $`b\,2^k(50-(5k+50)(9/10)^k)`$ through height $k$. It also checks restriction, addition, the row-count factorization and tensoring a decomposition on the grouped sides.

The local product construction remains a hand proof. In particular Lean does not derive the folding, residue rectangles, comparator merge, cyclic charts, collection of the mixture coefficients or their combined cost. Padding words, recognizing symmetric cuts, composing Boolean gates and the ordinary rank lower bound are also hand arguments.

## Replay

Run from the repository root, using Lean 4.19.0 and sibling mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-two
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$d/Counts.lean")
```
