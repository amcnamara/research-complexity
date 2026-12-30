# Bounded integer prices can leave zero exceptional width

## Statement and order of choices

Use [the common numerical model](../broken-symmetry/descent.md#the-coefficient-hypothesis) at `99aafda93981300a3951a9304f5c920f38526d2a`. Let $`P\subseteq[-1,1]^D`$ be **any** nonempty polytope. A group acts by coordinate permutations. Prescribe an invariant menu of rays represented by integer vectors of maximum absolute entry at most $`B\ge1`$. Include every positive multiple of each such vector, and zero if desired. Write $W$ for the distinct nonzero representatives normalized to infinity norm one.

There is a single added polytope $H$ such that, on those prices and **all** columns of $X=P+H$, the entire slack has an equivariant nonnegative row factorization of width at most

```math
 1+D\big(2(r+1)^2+3\big),\qquad r=\lfloor\log_2 B\rfloor+1.             \qquad (3)
```

There are **zero** unrestricted products. If $P$ is invariant, $H$ can be invariant. For $W$ in a common grid of denominator $N$, the bound improves to $`O(D\log(2N))`$. One may prescribe the full box of integer prices of height $B$ at once. The addition then works for every subfamily of that box.

This is a result about the actual slacks of a sum on specified rows. It gives no small lift for that sum on **all real directions**. In particular the menu is fixed before choosing the addition. A test allowed to inspect the addition, ask for arbitrarily fine prices, or use the extension equations at other prices has more information.

## Proof

For the empty menu take the zero table. Otherwise write $`h(v)=h_P(v)`$. Choose $L$ as in [the scalar factorization (1)](folds.md) and set $K=LD+D+1$. For each $`v\in W`$ let $`s_v`$ be the average of $`\mathrm{sign}(v_i)e_i`$ over the coordinates attaining $`|v_i|=1`$. Thus $`s_v\cdot v=1`$ and $`s_v\cdot w\le1`$ throughout $W$. Put

```math
 \lambda_v=K-L\|v\|^2-h(v),\qquad p_v=2Lv+\lambda_v s_v,\qquad H=\mathrm{conv}\{p_v:v\in W\}.             \qquad (4)
```

Here the squared norm is Euclidean. Since $`h(v)\le D`$ and $`\|v\|^2\le D`$, every $`\lambda_v`$ is positive. This choice of $`s_v`$ commutes with all coordinate permutations. Thus (4) is invariant whenever $P$ and the menu are.

For a point $`x\in P`$ and any anchor $`v\in W`$ we have

```math
 \begin{aligned} K+L\|w\|^2-w\cdot(x+p_v) &= h(v)-v\cdot x+\lambda_v(1-s_v\cdot w) \\[0pt]
 &\quad +\sum_{i=1}^D \left(L(w_i-v_i)^2-x_i(w_i-v_i)\right). \end{aligned}                                                        \qquad (5)
```

See `gridSlack` in [Grid.lean](Grid.lean). All terms are nonnegative. In a differing coordinate the gap is at least $`1/B^2`$ in absolute value and $`L\gt B^2`$ with the stated choice in (1), or use $`L\gt N`$ on the common grid. At $v=w$ take any $x$ maximizing $w$ on $P$. Thus $`h_X(w)=K+L\|w\|^2`$ and (5) is exactly the support slack. It vanishes precisely for $v=w$ and a maximizing $x$, preserving every tie of $P$.

The first term on the right of (5) needs a single constant row. For the box term use the $2D$ rows of coefficients $`1\pm w_i`$ and distribute $`\lambda_v`$ according to the average defining $`s_v`$. For each scalar term use (1) with row $`w_i`$, center $`v_i`$ and tilt $`x_i`$. Each slot is fixed or indexed by one coordinate and a fixed type. Relabeling coordinates acts on these rows exactly. This verifies (3).

The generator columns $`(x,p_v)`$ are simultaneous throughout. For any point of $X$ choose once a convex combination of such sums representing it and use the same combination of their column factors on every row. Nonunique decompositions are harmless. Undo the row normalization by scaling all row coefficients by the original price norm, and take zero coefficients at zero. This includes unbounded reuse of the same products. There is no requirement to compute the support constants of an arbitrary $P$ efficiently. The existential construction uses the already defined numbers $`h_P(v)`$ and does not furnish a support algorithm.

## What this rules out on the binary display

Take $`P=C_n`$, the binary singles and unordered pair products, $D=n(n+1)/2$. Even a menu containing **all** integer prices with $`\log(2B)=o(\sqrt n)`$ is compatible with $`|J|=o(n^3)`$ and zero exceptional width. Hence no lower bound on that width can follow from the numerical table on such a menu alone, even if the test uses many different orbits, all optimal columns, all translated rows, any submatrices or arbitrary zero-pattern comparisons inside the table.

In particular [the ordered-prefix prices](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` use selectors, payload and integer coefficients of magnitude at most $`2(m^2+1)`$ for $m$ payload bits. For a fixed balanced split size with at least two selectors, all splits, relabelings and order profiles have that same maximum magnitude. The common-grid version costs $`O(D\log D)`$ good slots. This order is necessary for the **whole** table by [counting distinct exposed faces](count.md). Thus even sharp total counting can be paid entirely by the equivariant coefficients on these tests. The full construction (3) also covers polynomially bounded integer perturbations or additional splits without a separate table per split.

[The previous outer control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `aff852ab43671805d238ff7da1cef0db7e3c8d3a` matches a fixed split and neighborhoods of its prefix prices. [The corresponding numerical control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e` gives a small ordinary table for one split. Equation (5) uses a **Minkowski sum**, admits all bounded integer rays in one table, and has equivariant row coefficients. It only concerns the listed rays. In particular this is compatible with the earlier [circle rank estimate](../broken-symmetry/circle.md). For the same summand and sufficiently fine perturbations in an open set, different prices must be able to keep the same added vertex. In (5) distinct normalized menu prices have different optimizing added vertices.

## A fixed full-rank exceptional table with linear width

Add also $`A[-1,1]^D`$ for any fixed invertible real $D$ by $D$ matrix $A$. Keep (5) for the first two summands. For the last summand use a fixed preimage $`z\in[-1,1]^D`$ of its part in each decomposition. With $`u=A^\top w`$ its slack is

```math
 F(w,z)=\sum_i \left([u_i]_+(1-z_i)+[-u_i]_+(1+z_i)\right).
```

These $2D$ products may all be declared unrestricted. The formula works for every real price, independently of the grid height. On the full menu the ordinary rank is $D+1$. Indeed the rows include both signs of every unit price. On columns with all box vertices represented, differences span the $D$ linear price functions by invertibility. One column is outside their span by the positive sum at opposite prices. Even if columns are restricted to the vertices of the total output, every box vertex occurs. Choose a price in its open maximizing cone avoiding ties in the other summands. The resulting output vertex forces that box component in every decomposition. This argument for column existence does not require that the witnessing price be listed as a row.

The box itself may break symmetry. Taking $A$ the identity preserves invariance of the output when $P$ is invariant, and the same ordinary rank and width calculation holds. This checks directly why rank near $D$ cannot by itself force $`\Omega(D\log D)`$ exceptional width.

[Exact replay](grid.py) checks the tilted factorization, a three-dimensional cube with variable normalizers, and every translated order with two selectors and two payload bits. Those checks include all generator columns for each selected added vertex.
