# Removing shared readings can destroy the same outputs many times

**SPAN · author calculation.** Fix one dictionary and one list per query as in [the brief](../../../../SPRINT.md). A deletion can cost all $u$ outputs of each of $u$ independent queries while costing exactly $u$ dimensions in their combined span. The factor $u$ is sharp among independent queries with full loss in the common quotient for each one. It occurs even for unique shortest lists. A second example realizes almost this factor on the subquadratic lists of [CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md), also obtained by [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md). This tests a lower-bound step. It gives neither a new query scheme nor an independent review.

## The rank that can be charged

Take any nonempty family of lists $`S_i`$ for queries $`a_i`$. Write $`E_i=\{a_i z^\top:z\in\mathbb R^u\}`$, with $`E_i`$ contained in the span of list $`S_i`$. Delete indices $J$. Let $`R_i`$ be the span of surviving readings in list $i$, $`R=\sum_i R_i`$ and $`E=\sum_i E_i`$. Put $`\ell(F,B)=\dim((F+B)/B)`$. Then

```math
\ell(E,R)\le \dim\mathrm{span}\{D_j:j\in J\cap\bigcup_i S_i\}
            \le |J|.
```

Indeed all the target images in the quotient are in the image of these deleted readings. This holds for dependent readings and arbitrary cancellation. The sum of individual losses can exceed this rank. For independent queries the exact excess over the **joint loss** is

```math
 \sum_i\ell(E_i,R_i)-\ell(E,R)
   =\dim(E\cap R)-\sum_i\dim(E_i\cap R_i).                         \qquad (2)
```

Each loss subtracts the dimension already in the corresponding survivor space. The $`E_i`$ form a direct sum by independence, as one sees column by column. This proves (2). The excess vanishes precisely when every surviving combination of demands splits into demands already supplied by their own survivors. Merely replacing $`R_i`$ by $R$ in every summand need not suffice. The images themselves may coincide.

For example let $`F_i(z)=a_i z^\top`$. Suppose there is a common linear map $g$ with $`F_i(z)-g(z)\in R_i`$ for all $i,z$, and a linear map $p$ killing $R$ with $`p\circ g`$ injective. All the maps agree with $g$ in the common quotient, where its image has dimension $u$. Thus each local loss, each loss with the larger survivor space $R$, and the joint loss all equal $u$. The ratio of summed to joint loss equals the number of queries, at most $u$ for independent ones.

## Shortest lists in a dense basis

Let $`H=I+\mathbf1\mathbf1^\top`$, and store $`(He_j)(He_k)^\top`$ for all ordered pairs. These $`u^2`$ dense matrices form a basis since $H$ is invertible. For $`a=Hb`$, the coefficient matrix of $`az^\top`$ is $`b(H^{-1}z)^\top`$. Thus the unique shortest list uses every $k$ for each nonzero $`b_j`$, and no other index.

Take $`b=(1,x)`$ for all binary tails $x$. These are legal queries after multiplication by $H$, since the entries are at most $`u+1`$. Delete the $u$ indices with $`j=1`$. Use $`g(z)=(He_1)z^\top`$ and let $p$ apply $`H^{-1}`$ on the left and zero out all but the first row. The preceding test applies. The zero tail and the unit tails give $u$ independent queries. The whole family has $`2^{u-1}`$ different lists, exceeding the elementary tabulation allowance for large $u$. This example has quadratic worst cost.

## The same obstruction on fast lists

Use the fast branch of CONSTRUCT, equations (2)–(4) at the revision linked above. Its row tiles have width $`h=tg=\Theta((\log u/\log\log u)^2)=o(u)`$, including a first full tile for all sufficiently large $u$. Fix a nonzero first tile $c$ and let the other coordinates vary freely over the grid. In that tile the **entire** choice for each leaf is determined by $c$. Delete those selected indices for all column tiles. With CONSTRUCT's notation the deleted set has $`Q7^m`$ labeled readings. Other row tiles have no entries there, and their own selected readings produce the remaining rows exactly by the same multiplication identity.

Use $`g(z)=(c,0)z^\top`$ and let $p$ retain just the first tile of rows. This proves joint loss exactly $u$ for $`(u^4)^{u-h}`$ queries, including $`u-h+1`$ independent ones obtained with zero and unit tails. Even summing only over those independent queries overcharges the **number of deleted indices** by a factor

```math
 \frac{(u-h+1)u}{Q7^m}=\Theta\!\left(\frac{u}{t^{\log_2 7-1}}\right).
```

Dependencies inside the selected tile cannot fix the count. An invertible right multiplication preserves every dimension above. For the dense common-offset variant, take $c$ nonconstant and keep the extra offset reading. Subtract it to restore every surviving matrix. Within the first tile project away the all-ones column direction in row space, so $p$ kills the offset and still separates $`cz^\top`$. The joint loss is unchanged.

## Checks and scope

[Loss.lean](Loss.lean) proves the rank accounting for one quotient and the common-image lemma for any nonempty family, including dependent targets. The tile hypotheses and (2) are applied by hand. Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0.

[tiles.py](tiles.py) uses $`u=16`$, two binary digits, two bundled rows per scalar input row and the exact leaf ranges. This specializes the identity on the four-symbol subgrid. It includes a coordinate fallback for all other queries and adds one shared offset of entry four to every stored matrix, charging that offset once too. The resulting 1,953 readings are all dense and fit below 4,096. The check tests every tile value on both outputs and exact rational ranks for 13 independent queries. Each dependent table list has 225 labels. The union has 513, the deletion has 56, local losses sum to 208 and joint loss is 16. This finite test does not simulate the asymptotic parameter choice.

Reproduce from the root with the pinned toolchain and adjacent Mathlib build.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span
python3 -B "$d/tiles.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Loss.lean")
node graph/github_math.cjs "$d/loss.md"
```

A lower bound based on repeated losses must force independent residual images or price the right side of (2). The high dimensional span of the original family alone supplies neither. No claim about the minimum over dictionaries, cancellation costs, priority or complexity classes follows from this example.
