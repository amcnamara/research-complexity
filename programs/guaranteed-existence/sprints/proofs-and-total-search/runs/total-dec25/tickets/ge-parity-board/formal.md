# Lean proofs of both board inequalities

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

## Keeping distinct rows

The following additional modules prove the second assigned statement after comparison with the pinned sources. They follow the independent $`2n`$-position calculation. The proof uses none of the pinned code.

* [Square.lean](Square.lean) proves `square` for any finite family of distinct bijections respecting the available sets. For a fixed reveal order `prefix_bound` partitions the family by its next assigned row. Induction bounds the total weight of all completions by one. For a fixed bijection, `rank_product` removes the earliest position among the owners of one allowed set. Summing over all those owners gives the log factorial of the set size. Swapping two owners in an order proves `rank_mean`, so each owner's mean log available count is $`\phi(a)=\log(a!)/a`$. The logarithm tangent inequality applied to each scaled weight gives the geometric mean bound in the [independent derivation](derivation.md#a-stronger-use-of-the-same-count-at-twice-as-many-rows).
* [Count.lean](Count.lean) uses `assignment` to embed every surviving subset into the injections. `double_pad` embeds each injection paired with a permutation of $n$ extra positions into the allowed bijections. The first $n$ images recover the injection and the last $n$ images recover the permutation. Thus the extension multiplier is $`n!`$. In `response` the source row remains in the zero mask. This is valid because the row indicator is already one on every accepted board. The surviving injections avoid that row. The allowed sets for the upper estimate may include it, so the proof spends up to $D$ cells instead of $`D-n`$. The theorem `profile` picks a term maximizing the absolute response among nonzero coefficients. Its response must be positive in absolute value, which rules out any collision label. For $`M=\sum_W|c_W|`$ it gives some $`1\le a_j\le 2n`$ with $`\sum_j a_j\le D`$ and

```math
2\log(n!)\le \log M+\sum_j\phi(a_j)+n\phi(2n).
```

* [Threshold.lean](Threshold.lean) uses induction and $`\log x\le x-1`$ to bound $`\log(a!)`$ between $`a\log a-a+1`$ and that expression plus $`\log a`$. For $`z=(1+\log a)/a\in[0,1]`$, the tangent inequality for the exponential at zero gives $`\exp z\le1+e z`$. Applying the logarithm tangent bound at $`n/2`$ to $`a\exp z`$ gives `column_cost`. Summing and bounding the dummy positions separately gives `board_threshold`. With $`b=1/2+2e`$ it proves

```math
n^2+2n\le 2D+n\left(\log M+b(1+\log(2n))\right).
```

Finally `polynomial_threshold` has the original board hypotheses, $`m=2n`$, $`n\ge2`$, and $`M\le Bn^k`$ for real $`B\ge1`$ and real $k$. It proves

```math
D\ge\frac{n^2}{2}-K(B,k)n\log n,\qquad
K(B,k)=\frac12\left(k+b+\frac{\log B+b(1+\log 2)}{\log 2}\right).
```

The theorem is finite. Use the same constants on every sufficiently large member of a family. This gives the requested asymptotic with a looser error constant than [the independent hand estimate](derivation.md#uniform-constants-including-narrow-columns). There is no hypothesis on computability of the lists or symmetry of their coefficients. The formal proof bypasses `count_le` and `board_bound` on the second branch. It uses `signed` and the two matching constraints.

## Replay

From the repository root with the sibling Mathlib build, run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-board
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
build=$(mktemp -d)
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)$build"
for file in Exact Square Count Threshold
do
  (cd lean
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true --root="../$d" \
     -o "$build/$file.olean" "../$d/$file.lean")
done
```

All 18 printed declarations across the four modules, including `board_bound` and `polynomial_threshold`, report only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The files are checked individually. No build of unrelated project modules is implied.
