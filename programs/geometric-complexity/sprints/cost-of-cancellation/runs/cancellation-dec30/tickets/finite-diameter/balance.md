# A local obstruction in the row factors

**Author theorem.** Keep the [projected table (1) and radius convention](mesh.md). Work on one finite menu $`w_1,\ldots,w_m`$. Assume that the projected generators $X$ span $U$, as they do for the allocation test because the binary singles and pairs affinely span the original space. Indeed the zero word and singleton words give the singles, and a two-label word then supplies its pair. Translating by a winner and projecting preserve the spanning assertion.

Choose the $r$ nonnegative factors on the row side only, writing the row vectors as $`f_i\in\mathbb R_+^r`$. Put

```math
 L=\mathrm{span}\{f_i\},\qquad k=\dim L,\qquad K=L\cap\mathbb R_+^r .
```

Require a linear map $\pi$ on $L$ with $`\pi f_i=w_i`$. This is necessary. A linear dependence of the $`f_i`$ annihilates the differences of columns $(x,z)$ and $(0,z)$ at any common translate. Hence the same dependence holds among the prices by spanning. The map is then unique. No bound or normalization is imposed on its coefficients.

Let $R(f)$ be the least radius attained by any addition and column factors with these precise rows, or infinity if none work. The following criterion eliminates both the addition and the column factors. It measures how much projected price change is needed to expose a true word loss in a decomposition of the **same lifted total**.

## Balanced decompositions

For each group $i$ choose $`\beta_i\ge0`$ and finitely many $`u_{ij}\in K`$. An empty sum is allowed. Require

```math
 \sum_{i,j}u_{ij}=\sum_i\beta_i f_i .
```

Define

```math
 a_i=\sum_j u_{ij}-\beta_i f_i,\qquad
 H=\sum_{i,j}h(\pi u_{ij}),\qquad
 T=\sum_i\|\pi a_i\|_1 .                                             \qquad (6)
```

Here $`h(v)=\max_{x\in X}v\cdot x\ge0`$ because $0\in X$. A projected direction in this test need not be a menu price. Only the original table is prescribed. For the allocation application one can equivalently take any single word per term, use its linear evaluation and require the inequality for all choices of those words.

**Exact radius test.** For any $R\ge0$,

```math
 R(f)\le R\quad\Longleftrightarrow\quad
 H\le R T\quad\text{for every balanced decomposition}.               \qquad (7)
```

It suffices to check at most $k+1$ nonempty groups, each with at most $k$ vectors on extreme rays of $K$. In particular a positive numerator with $T=0$ excludes these rows at any radius. For a fixed menu the minimum over arbitrary redesign is obtained by minimizing $R(f)$ over **all** such row lists. If finite, the minimum exists by the bounded-list compactness argument of [the mesh theorem](mesh.md), applied at each of the finitely many prices.

## Derivation

First, a witness in the radius box is equivalent to one functional $`b\in L^*`$ and points $`z_i`$ in that box satisfying

```math
 b(u)\ge h(\pi u)+z_i\cdot\pi u\quad(u\in K,\ 1\le i\le m),
 \qquad b(f_i)\le w_i\cdot z_i.                                      \qquad (8)
```

For necessity choose a maximizing $`z_i`$ per row. The values $`b(f_i)=h_Q(w_i)`$ extend linearly. Indeed for a fixed $z$ they are the row evaluations on the column $(0,z)$ plus $`w_i\cdot z`$. For any generator $x$ and chosen point $`z_i`$, the restriction of its column vector to $L$ is the functional

```math
 u\longmapsto b(u)-\pi u\cdot(x+z_i).
```

This follows by evaluating on the spanning list of rows. It is nonnegative on $K$, proving (8). Summing (8) over a balanced decomposition and using $`\sum_i a_i=0`$ immediately yields $`H\le -\sum_i z_i\cdot\pi a_i\le RT`$.

Conversely (8) forces $`b(f_i)=\max_j w_i\cdot z_j=w_i\cdot z_i`$. Each of the displayed column functionals is nonnegative on $K$ and therefore is the restriction of a nonnegative vector in $`\mathbb R^r`$ by Farkas' lemma applied to the coordinate inequalities on $L$. Fix one such vector per pair. Take $`Q=\mathrm{conv}\{z_i\}`$ and interpolate its columns once per point. This gives the exact entries at all rows, with one charge per coordinate. The argument also covers nonunique optimizing points.

To eliminate $`b,z_i`$, take one representative $`v_j`$ of each extreme ray of the pointed polyhedral cone $K$. The inequalities in (8) need only those representatives by subadditivity and positive homogeneity of $h$. Form the array

```math
 \left((b(v_j)-z_i\cdot\pi v_j)_{ij},\quad
         (w_i\cdot z_i-b(f_i))_i\right).
```

Its range for free $b$ and boxed $`z_i`$, minus the nonnegative orthant, is a closed polyhedron by linear projection. We want this set to contain the array with entries $`h(\pi v_j)`$ and zero, respectively. If it does not, strict separation gives nonnegative multipliers $`c_{ij},\beta_i`$ with finite supremum on that polyhedron, strictly below the evaluation on the desired array. Finiteness on free $b$ means exactly the balance identity for $`u_{ij}=c_{ij}v_j`$. The supremum over the boxes is then $RT$, while the desired array evaluates to $H$. This proves (7) including equality at the least feasible radius.

## Small witnesses and actual local tables

Suppose $H\gt RT$. Associate to group $i$ its vector in $L\times\mathbb R$ with entries $`a_i`$ and $`H_i-R\|\pi a_i\|_1`$, where $`H_i`$ is its contribution to $H$. Their sum has first entry zero and strictly positive last entry. Preserve this sum by a nonnegative combination of at most $k+1$ of the vectors. This is conic Carathéodory, or just subtract a multiple of a dependence until a coefficient first vanishes. Rescale each retained group by its new nonnegative coefficient. Within a group, keep $`\sum_j u_{ij}`$ fixed and maximize the linear numerator on the ray coefficients. The coefficients are bounded by the sum of the coordinates of this fixed vector when the rays have unit coordinate sum. At an extreme optimum the used rays are independent, so at most $k$ are needed. This proves the sparsity claims.

**Local test using only genuine menus.** Fix any basis of $k$ rows from the proposed list. Then

```math
 R(f)=\max_{|J|\le k+1} R\left(f\text{ restricted to the basis and rows in }J\right).
                                                                         \qquad (9)
```

Keep $U$ and its box fixed. The local additions and column vectors on the right may be redesigned **independently**. The row vectors remain the prescribed ones. Restriction gives one direction. For any failed radius, add the basis to the at most $k+1$ groups in a violating test. The restricted rows have the same $L,K,\pi$, so the very same violation excludes this radius on that subtable. This proves the reverse direction. In particular the local menu has at most $2r+1$ prices. One cannot first choose new row vectors independently for each such subtable and infer a common radius by (9).

## A necessary collapse of angles after redesign

Suppose the given rows work at some finite radius but fail at $R\gt0$. Let $`D_X=\max_{x\in X}\|x\|_2`$. There is a matrix of at most $`(k+1)^2`$ **linearly independent unit columns** whose least singular value obeys

```math
 0\lt \sigma_{\min}\lt (k+1)D_X/R .                                  \qquad (10)
```

The columns have a specified geometric meaning. Use one shared copy of $L$ and a separate copy of $U$ per selected group, in the direct sum $`L\oplus U^{\oplus s}`$ with $s\le k+1$. For a group $i$ send $v$ to the vector with $v$ in the shared $L$ component, $\pi v$ in its group component and zero in all other components. Use the extreme rays in that group and $`-f_i`$, normalized **after** this map, omitting zero vectors.

Indeed take a sparse violation above. The combination with the rescaled nonnegative coefficients has shared component zero and group components $`\pi a_i`$. Assign each ray column the reward $h(\pi v)$ divided by its original mapped norm, and each negative row column reward zero. Each reward is at most $`D_X`$, and the total reward with these coefficients is $H$. Keeping the combination fixed, increase or preserve reward and discard dependent columns. To see that this is possible, orient a dependence to give nondecreasing reward and move until some coefficient vanishes. If the oriented direction is nonnegative with positive reward it gives a balanced violation at $T=0$, contrary to finite feasibility. If a nonnegative direction has zero reward, reverse it to obtain a negative entry.

For the resulting matrix $M$ and positive coefficient list $c$, therefore,

```math
 \sigma_{\min}(M)\|c\|_2\le\|Mc\|_2\le T,\qquad
 RT\lt H\le (k+1)D_X\|c\|_2 .
```

This proves (10). It holds in any positive diagonal scaling of the row coordinates, by repeating the argument on that list. The angle condition by itself is one-way. The **reward and balance** in (7) are essential for sufficiency. This use of a small bad subsystem is related to [Peña, Vera and Zuluaga, v2, Proposition 1](https://arxiv.org/pdf/1905.02894v2#page=5) on Hoffman constants. Here the loss is fixed by the target, and all the group columns must balance exactly in their shared component.

## Consequence on the fractional box

At the [subcubic budget (4)](mesh.md) fix the size. Suppose the continuum requires greater width. By (2), **for every successful row design** on every sufficiently fine $\eta$-net there is a common constant $c\gt0$ independent of that design such that all three conclusions below hold.

1. At radius $`c\eta^{-\alpha}`$, (7) fails already on at most $r+1$ groups. Scaling to $H=1$ makes the total projected imbalance $`O(\eta^\alpha)`$.
2. On at most $2r+1$ genuine rows no choice of addition or columns works at that radius with these row vectors. Yet by the finite-menu estimate in the same note each such subtable has a bounded-radius solution at this budget **with fresh row vectors**, uniformly in the mesh.
3. Independent columns as in (10) have least singular value $`O(\eta^\alpha)`$. In particular, keeping all the indicated independent sets conditioned even to within a subpower of inverse resolution on just one sequence would force a continuum solution.

All these statements keep one physical factor list across all word columns. The local comparison in item 2 identifies what must degenerate beyond any obstruction on bounded-cardinality menus with arbitrary rows. Conversely, if at every resolution there is one row list on a net for which all the small anchored menus in (9) have uniformly subpower radius, the full width is at most the same budget. The existence of such lists for the full fractional family is open here.
