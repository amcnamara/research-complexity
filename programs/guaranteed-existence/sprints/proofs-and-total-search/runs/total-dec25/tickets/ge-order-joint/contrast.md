# Two fully specified rows in one term

Here is a second proof of the degree lower bound in [the partition theorem](proof.md) at `96902b28d5d8d06231f20b8dfd878c721840291c`. It also locates the necessary terms. Work on $n$ by $n$ independent cells with $`n\ge2`$. Take any finite signed real list as in (1), with equal consistent cubes merged. A **row term** fixes an all-one row. A **specified row** of a term has every cell fixed, with any combination of values.

**Candidate consequence.** Some nonzero row term has at least two specified rows and touches every row. In particular its degree is at least $3n-2$. At degree cap $3n-2$ the terms of this form have total absolute coefficient at least $n-1$. They then have exactly one fixed cell in every other row. The parallel result for zero columns follows by complementing and transposing.

## Add a second difference inside one row

Write $A(S)$ for the matrix with rows in $S$ all one and the others all zero. For a row $b$ and a set $U$ of columns, turn off the cells in $U$ of row $b$ in this matrix. Call the result $`A_b(S,U)`$. For any function $g$ of a matrix let
```math
C(g)=\sum_S (-1)^{|S|}g(A(S)),
\qquad
D_b(g)=\sum_{U,S}(-1)^{|U|+|S|}g(A_b(S,U)).
\qquad (10)
```
Write $F$ for the sum of row terms with their coefficients, counting each once. On all these test matrices the row neighborhoods are nested. Hence $F$ is one when there is an all-one row and zero otherwise. The full difference of the OR of the row switches gives $C(F)=-1$. This is the [row-constant contrast](../ge-check-fifteen/review.md#first-test-and-a-failed-small-construction) at `4715b6c06a007799cd3e000b13932157c4961b6e`.

For $`U\ne\emptyset`$, row $b$ cannot be full so toggling its switch leaves $F$ unchanged. Its two signs cancel. The empty $U$ then gives $`D_b(F)=C(F)=-1`$ for every $b$.

For each row term with indicator $g$ choose one of its all-one rows $i$. Then $`D_i(g)=C(g)`$ since it vanishes for nonempty $U$ in this test. Summing over $b$ and subtracting the base contrast gives the exact identity
```math
\sum_{W\ \mathrm{row}} c_W
\sum_{b\ne i(W)}D_b(1_W)=1-n .
\qquad (11)
```
For $`b\ne i(W)`$ a nonzero contribution requires every row to be touched, or an unused switch in $S$ cancels. It also requires every cell of $b$ to be read, or an unused switch in $U$ cancels. Thus the term specifies both $i(W)$ and $b$ and touches all other rows, proving the asserted structure and degree.

## Cost in the top layer

For a term meeting those two necessary conditions, the part with $`b\notin S`$ cancels over $U$. In the other part every row except $b$ is tested at a constant. Its switch is forced if the product can hold. Row $b$ is on and fully specified, so $U$ is forced as well. Hence $`|D_b(1_W)|\le1`$. With the cap $3n-2$ there can be just one other specified row, since a third would cost $n-1$ extra cells. The triangle inequality in (11) proves the mass statement. Without a cap the same argument weights each term touching all rows by the number of its specified rows minus one.

This deduction concerns the row sublist, even if it contains cubes that also fix a rectangle. A single product can simultaneously specify several winning rows, so (11) uses only one designated row per product. For the column assertion one makes the separate calculation on the transposed complement.

## Formal coverage

[Lower.lean](Lower.lean) treats a finite indexed list of masks, with arbitrary real weights and any fixed set of cells carrying prescribed truth values. `rowEquation` derives the OR property from legality and equality, `narrowSum` proves the equality of summed and base differences for a term missing the structural requirement, and `forced`, `countWide` and `lower` yield the nonzero term and degree bound. The proof uses the powerset pairing from [the earlier Lean check](../ge-check-fifteen/Rows.lean) at `4715b6c06a007799cd3e000b13932157c4961b6e`. The two differences, summed comparison and two-row requirement are the additional steps. The top-layer mass calculation and the transpose transfer are hand arguments. The single-cell lower bound follows just from legality.

[Priority.lean](Priority.lean) treats the separate [nonnegative priority control](priority.md#positive-coefficients-force-full-priority) at `7d06bd346e71f38dcc100a6db1dab2d7efda5818`. Take the finite index set to be the merged positive support. If two different one-zero-per-row inputs satisfy one product, promote a row on which they differ to all ones in the first input. Both original inputs satisfied the product, so no zero in that row was fixed. The promoted input still satisfies it and has a unique full row. The product cannot fix a full row since it was satisfied before the promotion, or a zero column since it is satisfied afterwards. `mandatory` excludes this under positive weights and unique-row priority. Thus `atMostOne` and `positiveBounds` give $`n^n`$ lower bounds for support and mass. The proof uses only unique-row priority and total equality. It needs no other restrictions on the masks.
