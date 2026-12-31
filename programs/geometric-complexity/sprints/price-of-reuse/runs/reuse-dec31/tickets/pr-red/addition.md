# What can another summand buy?

**RED · author result for the [two diagonal tests](../../../../SPRINT.md).** Suppose a stress already limits the best score on every allowed comparison to $p$. Give the selector another common summand, chosen adaptively and with a lift of $c$ inequalities. The new ceiling is $`p+c`$ for each test, even if the added coordinates have enormous scale. This statement requires the old ceiling on the **component comparisons**. A change of encoding that drops that premise can matter.

## A sum of loss tables

Use any nonnegative square table $A$ on a finite index set. For nonnegative weights $y$ write

```math
 m_A=\sum_e y_e A_{ee},\qquad
 d_A=\sum_{e,f} y_e y_f\min\{A_{ee}A_{ff},A_{ef}A_{fe}\}.
```

Let $`E(A)`$ be the least nonnegative $p$ with $`m_A^2\le p d_A`$ for all $y$. This is exactly the best reciprocal energy in (2). For $`m_A\gt0`$ take probabilities $`x_e=y_e A_{ee}/m_A`$. Conversely divide probabilities by the positive diagonals. Zero diagonals can be dropped because they affect neither sum. When all vanish take the score to be zero.

Let $`P(A)`$ be the supremum of $`m_A`$ under the constraints

```math
 \sum_e y_e u_e v_e\le1
 \quad \text{for all } u,v\ge0\text{ with }u_e v_f\le A_{ef}\text{ for all }e,f.
```

This is (3) with $`x_e=y_e A_{ee}`$. A nonnegative matrix of rank at most one has such a product presentation, by choosing a positive pivot in the nonzero case. Zero diagonals contribute nothing. Extending a product by zero outside any principal subtable preserves domination.

**Addition lemma.** For either $`J=E`$ or $`J=P`$, and arbitrary nonnegative tables on the same indices,

```math
 J(A+B)\le J(A)+J(B).                                             \qquad (4)
```

For packing, every product tested for either summand is tested for the sum. The same $y$ is feasible for each, and the mass splits. For energy, each of the two arguments of the minimum for the sum is at least the sum of the corresponding arguments for the summands. Thus $`d_{A+B}\ge d_A+d_B`$. Cauchy gives

```math
 (m_A+m_B)^2
 \le\left(\sqrt{E(A)d_A}+\sqrt{E(B)d_B}\right)^2
 \le (E(A)+E(B))(d_A+d_B).
```

A single nonnegative product has both scores at most one. The two products in the minimum coincide and the table itself is a permitted test. Hence a sum of $c$ nonnegative products has both scores at most $c$. Disjoint singleton diagonal supports give equality in (4).

Two related rules will be useful.

* If $`0\le B\le A`$ and $`A_{ee}\le \lambda B_{ee}`$ for every $e$, then $`P(A)\le\lambda P(B)`$ and $`E(A)\le\lambda^2 E(B)`$ for $`\lambda\ge1`$. Indeed the mass increases by at most that factor, and the denominator cannot decrease. Packing tests for $B$ are still available.
* When dividing the **indices** into classes, each score is at most the sum of its scores on the principal classes. Use zero extension for packing. Use the nonnegativity of the omitted terms in $d$ and Cauchy across classes for energy. Thus an unbounded improvement over a ceiling on one class must already occur on its complement if that ceiling is of benchmark order.

## Adding after the choice of stress

Write $`K'=K+Z`$ and $`R'=K'+C_n`$ for a further common addition. Split every selected column of $`K'`$ once as $`q_e+z_e`$. A minimizer necessarily minimizes on both summands, and this statement iterates on successive faces. On **all** crosses the loss is the sum of the loss tables on those same columns. The table for $Z$ is a sum of at most $c$ nonnegative products, one per inequality of any fixed lift of $Z$. Indeed minimization is attained and finite on its polytope. LP duality on the lift expresses loss at every feasible point as optimal nonnegative multipliers times slacks. Free equations, unbounded fibers and later replacement of the two final lifts do not change this identity. Choose one representative above each $`z_e`$ across prices.

If every possible component table on $K$ has score at most $p$, (4) gives the promised $`p+c`$. It suffices to cover the negative comparisons on $K$ **without** demanding a positive payer on the old lift. Actual positive witnesses on the new pair can change. Inferring a component switch with the same old payer would add an unsupported premise. When a product construction supplies the new lifts the added cost on the two sides together is $`2c`$. If a different redesign is used, (4) still charges the specified $c$ in the ceiling. It does not imply that $c$ distinct rows remain physically identifiable in that redesign.

A face and projection chosen in common preserve the conclusion whenever the old bound holds there. One can restrict the extra lift by equations and compose affine outputs at no extra inequality cost. When pooling several restrictions, use the original lifted columns with whole prices and all crosses. Separate estimates on unrelated restrictions need their own accounting.

## Checks and boundaries

The all-ones table and identity of order $k$ have both scores one and $k$, respectively. Use the table itself as a product in the first case and the singleton diagonal products in the second. For diagonal one and off-diagonal $`1/k`$ the uniform reciprocal energy is $`k/(1+(k-1)/k^2)\ge k/2`$. For the three-cycle of the brief all pair ratios equal one. Every dominated product has diagonal product at most $`\varepsilon^3`$ by the forward cycle, hence diagonal sum at most $`2+\varepsilon`$. This allows the uniform packing weights of the brief. These are table checks only. For a point $Q$, every negative score vanishes, leaving the positive cost.

[Addition.lean](Addition.lean) proves the finite-table packing and energy bound implications, including the unnormalized kernel inequality. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The normalization, inequalities for classes and geometry are hand arguments. [Exact controls](tables.py) check the examples and 26,244 weighted sums of two-by-two tables. No independent verdict or priority claim. The two starting tests are from the sprint. This calculation concerns the effect of nonnegative addition on their optima.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-red
python3 -B "$d/tables.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Addition.lean")
```
