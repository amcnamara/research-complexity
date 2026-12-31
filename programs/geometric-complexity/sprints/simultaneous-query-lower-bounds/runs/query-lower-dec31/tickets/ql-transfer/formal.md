# Formal coverage and the dimension argument

**Author checks.** The source for the opening claim is the [registered transfer](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md) at the starting revision. The new [square conversion](square.md) first appeared at `e38652111f42ba2a8229b6b4c452e8ddd9762020`. They have distinct verification scopes.

## Singleton recovery

[Transfer.lean](Transfer.lean) uses functions on Boolean words with signs $`1,-1`$. For an arbitrary real linear map $A$ from coefficients to vector tables, `signDrop` proves

```math
 \mathrm{rank}((I-P_1)A)
  +\dim\{W:(x\mapsto W^\top x)\in\mathrm{im}(A)\}
   =\mathrm{rank}(A).
```

The sign flip, Fourier normalization, left inverse on matrices and kernel identity are included. `realize` chooses a linear coefficient map for the whole recovered space, and `converse` proves the dimension inequality given any factorization on a subspace. For the application take coefficient space $`\mathbb R^L`$ and let $A$ send its standard basis to the response functions. Evaluation at a word uses just the coordinates with nonzero vectors. In reverse put zero vectors outside the given common list. This last support bookkeeping is by hand.

Strict inequality in the converse can occur even with two nonzero readings. Use $`m=2,j=1`$, matrices $`W=(w,w)^\top`$, and both readings equal to $w$. Apply coefficients $`x_1,x_2`$. Their span contains two independent singleton functions although the data space is one-dimensional. On a full square there is no room for such excess. No rank of a projection alone replaces the rank drop.

`cheapExtensions` starts from any nonnegative cost on subsets, with mean at most $b$. It proves the existence of a coordinate set of at least half the size such that every pattern extends at cost at most $`2b`$. It uses Mathlib's `Finset.card_le_card_shatterer`. Its application to data with zeros outside the chosen rows is by hand.

## Why only half the ambient dimension is needed

Here is an alternative proof of [equation (3)](square.md) that works without inner products. Let $`E_i`$ run through a finite nonempty family of $d$-dimensional subspaces of a real $N$-space. Suppose every proper nonzero $W$ can be moved by a linear bijection permuting the family with multiplicities. Then for all $W$,

```math
 \sum_i\big(N\dim(W\cap E_i)-d\dim W\big)\le 0 . \qquad (4)
```

Call the left side $f(W)$. It satisfies $`f(U)+f(W)\le f(U+W)+f(U\cap W)`$. Indeed intersection with $`E_i`$ distributes over intersection and contains the corresponding sum when applied to a sum. Apply the dimension formula. Choose a maximizer of largest dimension, possible since the scores are bounded integers. If a symmetry moves it, the image is another maximizer of the same dimension. The sum must maximize too, contradicting the dimension choice. Thus the maximizing space is zero or the whole space and its score is zero. The use of a largest maximizing space is related to the [weighted intersection argument of SPAN, step 1](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/overlap.md).

Until the accumulated sum has dimension $`N/2`$, (4) supplies a copy intersecting it in dimension at most $`d/2`$. Thus $p$ with $`pd\ge N`$ suffices. [Growth.lean](Growth.lean) proves (4) in `average` and the resulting finite selection in `half` given `Moves`, the stated symmetry condition.

To discharge that premise by hand, use all pairs of signed row and column permutations as indices, retaining duplicates in the orbit of the padded space. Composition permutes the indices. A nonzero space invariant under every pair contains a matrix with a nonzero entry. Subtract its image under a flip of that row, then subtract the column-flipped image of the difference. Only four times that entry remains. Permutations and rescaling give every matrix unit. Thus there is no proper nonzero invariant space.

The row filtration, common output projection, cancellation of omitted rows, padding and final cost counts in (1) remain hand arguments. These files do not prove a lower bound or constitute an independent review.

## Replay

From the repository root with the adjacent Mathlib build, both files pass Lean 4.19.0 at trust zero with warnings as errors. The seven axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

```sh
set -e
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-transfer
node graph/github_math.cjs "$t/square.md" "$t/formal.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Transfer Growth; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean"
done
```
