# Lean proof of the weighted board inequality

[Exact.lean](Exact.lean) proves the first assigned inequality from the masks and pointwise identity. The proof uses a finite difference on all boards. It does not import the original implementation or assume the stated matching response.

## Statement

`BoardReplication.board_bound` takes finite row and column types $R$ and $C$, a nonempty column set of size $n$, a finite index set, and real coefficients. Each mask specifies two disjoint finite sets of cells, the ones $P$ and the zeros $Z$. A Boolean board is the set of its marked cells. The function `value` is the indicator that all of $P$ are marked and none of $Z$ is marked.

* `none` is legal when $P$ fails injectivity in either coordinate. This covers both a repeated column and a repeated row, with any additional literals. The contribution to the charge is zero.
* `some i` is legal when $Z$ contains every cell of row $i$. The function `fee` first computes the total number $d$ of distinct fixed cells from the union of the two masks. Then it computes $`((d-n)/n)^n`$ over the reals, using natural subtraction for the count. Legality ensures $`d\ge n`$.

For any one legal tag per mask, if the signed list equals one on every marked set, the sum of the absolute coefficients times these charges is at least $`n!`$. Apply the theorem to the list after merging. It permits more than one legal tag and requires no uniform rule for choosing among them. It does not need the assumption $`|R|\gt n`$ for the implication.

## Proof map

| Declarations in `BoardReplication` | Checked step |
|---|---|
| `alternating`, `coefficient` | Alternating subset sums extract the coefficient of a positive monomial from its evaluations on subboards. |
| `on_monomial`, `supported` | The resulting functional has the assigned factorial moments and depends only on partial matchings. |
| `linearize`, `add_cell`, `row_value` | On a matching the empty row equals one minus the sum of its cells. The moment cancels unless the other marks cover every column exactly once. |
| `expand`, `signed` | Inclusion and exclusion on arbitrary extra zeros gives a common sign times the exact number of completions. This is the intermediate count needed for the second claim. |
| `count_le`, `arithmetic` | A surviving choice is determined by one cell in each column. Injection into the product of the prescribed fibers and AM–GM give the charge. |
| `price`, `weighted` | The triangle inequality gives the result even for an identity valid just on matching boards, with any collision term vanishing on those boards. |
| `input_price`, `board_bound` | Remove the named row from the zero mask, check the degree adjustment, and apply the estimate with the original pointwise hypothesis. |

The sets $P$ and $Z$ passed to `signed` are the *extra* cells after deleting the source row. In `board_bound` the zero set includes the source. `choices` enumerates the subsets of extra zeros whose union with the required ones is a full matching outside that row. Its cardinality is the count in [equation (1)](derivation.md#signed-refinements-give-an-exact-injection-count). The subsequent relaxation `count_le` loses the distinct-row constraint.

## Replay

From the repository root with the sibling Mathlib build, run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-board
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Exact.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the six printed declarations including `board_bound`. This file proves the weighted inequality. The distinct-row estimate for the stronger bound is a separate step.
