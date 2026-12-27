# Formal checks of the transfer steps

These lemmas supplement the verification sections in [the graph equivalence](proof.md), [the distance bound](distance.md) and [the uniform minor estimate](minor.md). The titles below identify the mathematical interfaces. They are local checks, with the hypotheses shown in the Lean files.

## Affine functions on the original table cube

[Active.lean](Active.lean) gives the following checks.

* `dichotomy` fixes the row and writes the host defect as $`a+f(Y)`$ and its decoded source defect as $`b+g(Y)`$ for binary linear forms. It takes one source zero $z$ and soundness on all tables at that row. The host defect is zero identically or agrees with the source defect everywhere. For a cubic source there is always a zero, by setting a single addressed cell on that star after fixing all others.
* `fiber` takes the sum of the active multiples of the source defects at a sole-defect input and isolates the sum of active indicators over the specified vertex. The conclusion is the value one modulo two. Existence of the sole-defect word on the connected graph and the public charge parity giving the input sum are hand arguments in [the local calculation](subspace.md#local-calculation).
* `untouched` and `incident` check the simultaneous change of coordinates from [the unused-cell argument](distance.md#maximality-and-substituting-unused-cells). Use the binary field. The entry $`R_{ij}`$ is one exactly when $`i\in T_j`$. Only ignored cells have nonzero rows of $R$. The old difference matrix is $d$, the old slot-zero coefficients are $a$, and $z$ assembles the correcting columns. Use zero corrections and zero substitution columns where no change is needed. The assertion compares both maps on **the same original table** $Y$, after composing the original map with the specified substitution.

Specifically, using the reference selector $`x_{0,h}`$ on the chosen row class, write the new slot-zero and difference coefficients as

```math
a'_h=a_h(I+R)-x_{0,h}z_h,\qquad
d'_h=d_h(I+R)+z_h .
```

For selector pattern $x$ in the class the hypothesis is that every correcting column multiplied by $`x-x_0`$ sums to zero on the given incident edges. On these edges the new selected sum on $Y$ equals the old one on $`Y+RY`$. The argument carries through the entire selected constant $`c_h`$ on each edge. Neither of its two possible slot constants changes. The underlying algebra works over any commutative ring.

## From conserved factors to a physical matching

[Matching.lean](Matching.lean) gives the following checks for [network to matrix](networks.md#conserved-products).

* `pair` and `triple` use binary coordinate vectors of nonzero factors. They prove respectively equality of both factors at a degree-two vertex and existence of a common factor at a degree-three vertex, assuming coordinatewise conservation of their products.
* `rankPairs` extracts a matching of size equal to the rank from the nonzero entries of any finite rectangular matrix over a field. It chooses independent columns and then independent rows on these columns, obtains an invertible square submatrix and extracts a nonzero determinant term.
* `marked` uses marked and unmarked row and column labels. In block notation the first rows and columns are the marked ones. The labels on these two sets must be separately independent. The three vector equations assumed are the left kernel identity on all columns and the right kernel identity on unmarked rows. The omitted right equation on marked rows is unnecessary. The proof extends the coordinate readouts on the independent labels to the whole spaces, giving linear substitutions of marked rows and columns. `deficit` then factors the entire matrix through its unmarked block.

The conclusion is a matching of size at least the matrix rank plus the number of marks. The theorem uses a separate edge relation that must contain the marked pairs and all pairs with a nonzero entry in the unmarked block. This is deliberate. After the [contractions](minor.md#from-subdivided-subgraphs-to-minors), a marked pair can be joined by an even number of edges and have binary coefficient zero.

Assigning vertex types, subdividing and suppressing edges, preserving marks under contractions, and building and opening the networks remain hand proofs. None of the checks establishes a universal girth bound for the rank deficit.

## Replay

Lean 4.19 reports only `propext`, `Classical.choice` and `Quot.sound` or a subset for all the printed theorems. The script below also replays the earlier formal files with the same pinned sibling checkout. The readout and arithmetic checks for the restrictions are detailed in [rounds.md](rounds.md) and the histogram check in [minor.md](minor.md).

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Active Changes Distance Histogram Loss Matching Pivot Rounds
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```
