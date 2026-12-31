# How many columns must a nested lower bound distinguish?

**TRANSFER · [faces](../../../../../../OBLIGATIONS.md) · author obstruction.** This test of the [cubic decision](../../../../SPRINT.md) allows **all translations**. It does not require the lists in [the first obstruction](loss.md). A signed numerical charge on the nested mixed masks below falls short of cubic cost even if every price changes the optimizer and every lift is replaced.

## 1. The proposed charge on physical inequalities

Write $`R=C_n+Q`$, $`D=n(n+1)/2`$ and $a,b$ for real lift sizes of $Q,R$. At each of finitely many stages choose any list of prices and any list of translated points $c+q$, with $`c\in C_n`$ and $`q\in Q`$. Each column has one fixed decomposition. Use the whole price by column rectangle at this stage. Its matrix of support slacks is

```math
 T=H+S,\qquad
 H(w,c+q)=h_{C_n}(w)-w\cdot c,\qquad
 S(w,c+q)=h_Q(w)-w\cdot q .
```

All are nonnegative. Different copies of the same atom may use arbitrarily many translations. Different stages need not use the same columns. One can choose everything after seeing the lifts.

**Ordering assumption.** Every earlier price is tight on every later translated point. For example, select some prices, retain their common winning face and continue on that face, using any points in the current face as the current columns. Priorities on a face can be extended to the original polytope by adding sufficiently large multiples of earlier prices in reverse order, preserving the slacks on the current face. There are only finitely many vertices to check. Alternatively the cross zeros alone suffice, without requiring the columns to enumerate a face. The same assumption holds in a common projection by pulling back prices and choosing fixed decompositions.

A stage charge $W$ is a real matrix, without a sign restriction. Its value is the entrywise inner product $`\langle W,T\rangle`$. It must satisfy

```math
 \langle W,P\rangle\le 1\quad
 \text{for every nonnegative product }P=uv^\top\le T . \qquad (7)
```

This is the [self-scaled test](weights.md#source-and-status). Any fractional packing on the positive support with at most one unit of mass per all-positive rectangle gives such a charge by dividing the entry masses by the corresponding positive slacks and setting zero weights elsewhere.

Why add the values? In any one physical lift fix a preimage of each point and a dual optimum per price. The gap is the sum over inequalities of a nonnegative multiplier times a nonnegative slack. This holds on the whole matrix including the cross entries, by LP duality with affine outputs and free equations, also for unbounded fibers. A product positive inside two stages would be positive on an earlier row and later column. Thus it can contribute inside at most one stage. Condition (7) would give a lower bound on $b$ by adding all the values. Requiring this sum to reach $`c_0D^{3/2}`$ for an absolute $`c_0\gt0`$ is the step tested here.

## 2. Necessary diversity after discarding translations

For a nonnegative matrix, count distinct nonzero column rays, identifying positive multiples. Suppose the **raw** blocks $`H_t`$ have at most $K$ such rays each. There is no bound on the number of columns or rays of $`S_t,T_t`$. For $`K=O(n)`$ the following statements hold.

* If each raw block can be scaled by positive row and column factors to a zero-one matrix, every sum of charges is at most $`a+O(n^3/\log n)`$. More precisely the excess above $a$ is at most $`O((D+1)K/\log(2K))`$ for $`K\ge1`$. Thus cubic excess requires $`K=\Omega(n\log n)`$ somewhere along the chain.
* The same necessary diversity holds for fractional support packing with arbitrary numerical entries, now counting distinct nonempty **raw supports** instead of rays.
* With unrestricted real values and signed charges, [the numerical argument](weights.md) gives $`a+o(n^3)`$ using Pór's vector subsequence theorem. Cubic excess thus requires $`K=\omega(n)`$. The first two conclusions do not depend on that theorem.

Here the subcubic hypothesis enters specifically at $`a=o(n^3)`$. Even adding a separate charge calculated on $Q$ alone bounded by $a$ gives at most $`2a+o(n^3)`$, which cannot force the desired contradiction. This is a limitation of these certificates. It gives no estimate from above on the true $b$.

**Application.** In the [two-bank prefix experiment](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion/prefix.md) at one target per stage, suppose the unshifted gap on the chosen atoms is a positive row scale times

```math
 [\,x_{i}=u_j,\ y_{k}=u_j\mathbin{\mathrm{xor}}e\,].
```

Rows can change the mask, parity and all other coefficients consistent with that reading. All eligible backgrounds, either bank first, give at most $4p$ raw column types, one for each label and ordered bit pair. The same bound holds with arbitrary nonnegative readings determined by that triple, using the numerical conclusion. The test positions, label sets and coordinate choices may change between stages. If raw columns are mixtures of the same types with common nonnegative coefficients across rows, the argument for rays still works by the splitting observation below.

The [reviewed cubic bound](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) uses a global overlap calculation on many incomparable tests. Its unequal earlier masks and eligibility sets need not satisfy the ordering assumption. Our result rules out replacing that calculation with disjoint charges justified just by successive exposure. In particular, treating different branches of a tree as disjoint steps of a single chain needs an additional proof.

## 3. Separate the two costs

Earlier zeros of $T$ force zeros of both $H$ and $S$. Each product of the actual $a$-inequality lift of $Q$ can therefore contribute in at most one diagonal block. There it is dominated by $S$ and hence by $T$. Thus

```math
 \sum_t \langle W_t,S_t\rangle\le a,\qquad
 \sum_t r_t\le D+1,\qquad r_t=\mathrm{rank}(H_t). \qquad (8)
```

For the rank inequality take an invertible minor of size $`r_t`$ in each diagonal block. Together they give a block triangular minor with nonzero determinant of the full raw matrix, since all earlier by later blocks vanish. That matrix has rank at most $D+1$ from the constant and $D$ coordinates. No rank of a matrix of *individual* lift slacks is used. This is why hidden variables and alternative preimages do not affect (8).

Every product dominated by $`H_t`$ is also dominated by $`T_t`$. Consequently (7) applies directly to the raw charge. For one global charge on $`[S\mid T]`$ the same reasoning applies if positive weights on the correlation part are confined to the chosen diagonal rectangles and the earlier raw rows vanish on the later raw columns. A test product on one raw block can be extended by zero. Each factor of the $Q$ lift, with its column function repeated on the translated columns, is a single product dominated by the whole matrix, so its **global** charge is at most one even without cross zeros on $Q$. Negative off-block weights on the raw part can only decrease its contribution. This variant requires disjoint row sets and disjoint column sets for the raw blocks.

**Splitting observation.** If $H=AB$ with $`B\ge0`$ and $A$ made of representative columns of $H$, then
$`\langle W,H\rangle=\langle WB^\top,A\rangle`$. For a test product $`P\le A`$, the product $`PB\le H`$ verifies (7) on $A$ with the new weights. Thus one can retain only the representative rays. More generally this works for any chosen nonnegative representatives of rank at most that of $H$ which generate the given columns conically. In the mixture application use representatives from the given columns or their span.

## 4. Binary masks and fractional packings

At rank $r$ a binary matrix has at most $`2^r`$ distinct columns by projection onto $r$ independent rows. Weight tests are invariant under positive row and column scaling, using inverse scaling on weights. Each single column has charge at most one by (7). Thus a nonzero binary block contributes at most $`\min(K,2^r)`$. This is $`O(rK/\log(2K))`$ uniformly. Indeed if $`r\ge(\log K)/2`$ use $K$, and otherwise use $`\sqrt K`$. Summing (8) proves the first conclusion.

For a fractional packing on $T$, on the raw part its masses become the old masses times $H/T$ at positive entries, zero elsewhere. Every raw positive rectangle was positive in $T$, so this is a packing on $H$. Combine columns with identical support by summing their masses since a rectangle can be expanded to all the copies. Use one original column for their common support, which cannot increase rank.

Here is the rank estimate for any such packing on $K$ columns of rank at most $`r\ge1`$. A column has mass at most one. Fix $`0\lt\delta\le1`$, and put $`B=8/\delta`$. There are at most $`B^r`$ columns of mass at least $\delta$. Otherwise among subspaces spanned by these heavy columns maximize

```math
 \frac{\#\{\text{heavy columns in }U\}}{B^{\dim U}} .
```

The maximum exceeds one. Its numerator $N$ exceeds $B$ since heavy columns are nonzero. Any row nonzero somewhere on this set vanishes on at most $N/B$ of its columns. Indeed these zeros lie in a proper subspace of $U$, and one can take their span to test maximality.

Select these $N$ columns independently with probability $`B/(2N)`$. Retain rows positive on all selected columns. Each positive entry among the $N$ belongs to the resulting rectangle with probability at least $`B/(4N)`$ by conditioning on selecting its column and union bounding the selected zeros. Its expected mass is at least $`B\delta/4=2`$, a contradiction.

Hence the $j$-th largest mass is at most $`8j^{-1/r}`$. For $`r\ge2`$ integration bounds the sum by $`16K^{1-1/r}`$. This is $`O(rK/\log(2K))`$ by $`x\exp(-x)\le1`$ with $`x=(\ln K)/r`$. For rank one all positive entries already form a rectangle. Equation (8) finishes the support result.

**Boundary.** The required zeros are at the level of support prices and actual points. A hidden inequality can vanish on future subfaces without any corresponding price equality. Pricing its use by a test which is valid only for a particular lift, or charging overlapping masks through additional relations between their multipliers, is outside (7)–(8). Positive off-block weights, many different raw column patterns, or changing the eligible columns with the price inside a block also require a different argument.
