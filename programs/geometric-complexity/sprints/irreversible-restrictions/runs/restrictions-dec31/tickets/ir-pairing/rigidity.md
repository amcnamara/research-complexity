# How many slack changes survive the shared interval equations?

**[Signed obligation](../../../../../../OBLIGATIONS.md) · structural test.** There is a presentation of **any minimum** where the entire space of simultaneous changes in the canonical two tables injects into one scalar per terminal gate. If the weight of each endpoint is required to agree across the two tables, the space of changes is zero. The two weights at the opposite ends of an interval may differ. The result concerns a choice of presentation and factors. It leaves open choosing a more favorable one.

## Price one actual child

Use the [sprint model](../../../../SPRINT.md). The target is the support of the convex hull of the singles and distinct unordered products of binary labels. Take a minimum parent with $`M=G(m)`$ physical binary maxima. Scale prices to infinity and divide by the scale to remove biases and any bounded all-space error. At one $q$ exposing $F$, with $`P(F)=C_n`$ and $`n=m-k`$, take the derivative on $`P^\top w`$. Keep the winning slot of each strict maximum and one shared comparison per tie. Only maximizing words at $q$ contribute to the support derivative. This gives $`h_n(w)`$ for **all** prices, with all bypasses and fan-out intact. The test also applies before exposure.

Write the current homogeneous graph with $N$ gates as

```math
 z_i(w)=w\cdot v_i+\sum_{j\lt i}a_{ji}r_j(w),\quad
 r_i=[z_i]_+,\quad h_n(w)=w\cdot p+\sum_i c_i r_i(w).              \qquad (1)
```

Here $`[x]_+=\max(0,x)`$. Take one hinge per maximum by subtracting its second slot, keeping that slot in the linear arithmetic. Signed coefficients and unrestricted reuse are essential.

Use the [reviewed triangular elimination](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a`. In its single last displacement convention appending the output hinge can cost one. For this test distribute the output coefficients directly. For sides $`\epsilon\in\{-,+\}`$ use

```math
\begin{aligned}
 b_i^-&=b_i,\qquad b_i^+=b_i+c_i,\qquad p^-=0,\quad p^+=p,\\[0pt]
 0\le t_i&\le U_i^\epsilon(t)=b_i^\epsilon+\sum_{j\gt i}a_{ij}t_j,\qquad
 \pi^\epsilon(t)=p^\epsilon+\sum_i v_i t_i .
\end{aligned}                                                     \qquad (2)
```

Choose $b$ backwards large enough that both widths are strictly above one on **every** feasible suffix. At each step later intervals are bounded, so this leaves open room. Common $a,v$ give the same recursion (1) and the supports are $`w\cdot p^\epsilon+\sum_i b_i^\epsilon r_i`$. Indeed elimination of $`t_i`$ adds $`U_i^\epsilon r_i`$ before the later coordinates are eliminated. Subtraction gives exactly (1). Thus we have paid $N$ maxima including the output calculation, with $`4N`$ inequalities in the two lifts. Conversely any such common triangular pair with arbitrary constant lists and translations computes its difference with at most $N$ maxima. The minimum dimension in this relaxed convention equals the physical minimum, allowing dimension zero for a linear function.

This conversion also works directly on the exposed parent pair. At $q$, a positive gap sets $`t_i=U_i^\epsilon`$ and a negative gap sets $`t_i=0`$ on the entire lifted face. Substitute these equations, updating earlier widths and the two image maps, then project. Both substitutions use the same linear coefficients on the two sides. The constants and translations may differ. Every remaining suffix extends by the fixed choices, so the strict width bounds persist. Equivalently one can differentiate first and choose fresh padding after simplification. Do not count a strict gate twice.

## The canonical tables

Let $Y,X$ be the images of the minus and plus systems, so $`X=C_n+Y`$. Use [the simultaneous operation, (11)](../ir-contraction/reweight.md#one-common-table-one-count) at `71f485bfa4c307030fe8b4e699ac855a0fdf1631`. Take the rows $W$ to be facet normals of the full-dimensional $X$ and the columns $j$ its vertices. For each column take a price exposing just that vertex. Choose $`s_i(j)=1`$ for positive $`z_i`$, zero otherwise, including persistent ties. Use the following matched lift points and endpoint slacks, writing $`U_i^\epsilon(j)`$ for the width at that point.

```math
 l_{ij}^\epsilon=t_{ij}^\epsilon=s_i(j)U_i^\epsilon(j),\qquad
 u_{ij}^\epsilon=(1-s_i(j))U_i^\epsilon(j).
```

Write $`x_j^\epsilon`$ for their images. The choices are consistent on each open vertex cone. Indeed the full maximizing preimage determines the signs by strict widths and backward substitution. On the closed cone all its prescribed endpoints remain optimal on both sides. Both multiplier functions below are linear there, by forward substitution with the chosen mask, including on its boundary.

```math
 \mu_{iL}=[-z_i]_+=r_i-z_i,\qquad \mu_{iU}=r_i .
```

The slack of $`x_j^\epsilon`$ at any $w$ is $`\sum_i(\mu_{iL}(w)l_{ij}^\epsilon+\mu_{iU}(w)u_{ij}^\epsilon)`$ by (1)–(2). At rows $W$ these are feasible optimal multipliers and the indicated products are precisely the individual inequality terms. This choice works with dependent projection columns and nonunique lift points.

A **move** $d$ is an additive change from unit weights on the $`4N`$ products, one scalar $`d_{iL}^\epsilon`$ or $`d_{iU}^\epsilon`$ per product. In the kernel of (11) the two slack changes are the same matrix $`b_*\mathbf1^\top-WZ`$. This is a vector space. An actual reweighting additionally requires $`1+d\ge0`$ componentwise.

## An exact test for the kernel

Assume the $`r_i`$ are independent modulo the raw linear functions. This holds at a minimum. In a nontrivial relation, substitute for the last gate with a nonzero coefficient using only earlier gates and raw prices. Such substitutions are also available in the derivative. They are separately credited in $`M-N`$ if used before this test. Independence makes every hinge take both strict signs at its input, since either single weak sign would give a dependence.

Write $`d_{i,1}^\epsilon=d_{iL}^\epsilon`$ and $`d_{i,0}^\epsilon=d_{iU}^\epsilon`$. The index is the endpoint *chosen*, so the weight here is on the slack of the other endpoint. A move belongs to the kernel if and only if there are constants $`\delta_i`$, the same on both sides and at all columns, with

```math
 d_{i,s_i(j)}^\epsilon U_i^\epsilon(j)
   =\delta_i+\sum_{h\gt i}a_{ih}s_h(j)d_{h,1}^\epsilon U_h^\epsilon(j)
       \qquad(i,j,\epsilon).                                     \qquad (3)
```

**Necessity.** Expand the change in one column by (1). Its value as a function of $w$ is

```math
 \sum_i r_i(w)
 \left(d_{i,s_i(j)}^\epsilon U_i^\epsilon(j)
       -\sum_{h\gt i}a_{ih} d_{h,1}^\epsilon t_{hj}^\epsilon\right)
 - w\cdot\sum_i v_i d_{i,1}^\epsilon t_{ij}^\epsilon .               \qquad (4)
```

Differences between columns agree with a raw linear form on $W$, and the two sides agree at each column on $W$. These statements extend to all prices by linearity on each old vertex cone and generation by its incident facet normals. Independence now forces the coefficients in parentheses to coincide over all columns and sides.

**Sufficiency.** Given (3), backward substitution gives the same value of $`d_{i,s_i(j)}^\epsilon U_i^\epsilon(j)`$ on both sides, including when $`s_i(j)=0`$. The last vector in (4) therefore agrees on both sides for each $j$. Equation (4) gives the required common affine slack change, with the common support shift $`\sum_i\delta_i r_i`$ evaluated on $W$. This direction needs no independence.

Two consequences matter for deletion.

1. New marked slacks are $`l'=(1+d_L)l`$ and $`u'=(1+d_U)u`$ entry by entry. They satisfy $`l'_{ij}+u'_{ij}=b_i^\epsilon+\delta_i+\sum_{h\gt i}a_{ih}l'_{hj}`$. The new column images use $`t'=l'`$ with the same projection. This verifies widths on the **marked points only**. The new supports do equal $`w\cdot p^\epsilon+\sum_i(b_i^\epsilon+\delta_i)r_i`$ everywhere. The new slack formula is nonnegative for every $w$ and zero at an old winning column, by the old product zeros. Recovering these two supports with the old $N$ hinges is always possible. The signed output coefficients $c$ have not changed.
2. If a weight vanishes on both sides at one endpoint, the corresponding marked widths before reweighting must agree at every column using that slack. In particular erasing **all four** terms at $i$ requires $`U_i^+(j)-U_i^-(j)=0`$ for every $j$. These differences obey the backward recursion with constants $c$ and represent the coefficients propagated back through the chosen slots. Dropping just one of four rows implies no such conclusion.

## A cost-free choice of presentation

Start with independent hinges and remove gates with no path to the output. The following change preserves (1) as a scalar, the number of maxima until any dead gates are discarded, and independence modulo raw. It uses no slack changes yet.

On a common dense open set of prices with fixed signs on each cell, mark bit one for a strict positive and zero otherwise. In particular both bits occur for every gate. If $`a_{ij}\ne0`$ and bit $j$ is a function of bit $i$, the two bits agree or are complementary. Either $`r_i`$ or $`r_i-z_i=[-z_i]_+`$ is a nonnegative signal $`p_*`$ vanishing on either desired bit class of $j$. Both expressions use the old single maximum.

* For $`a_{ij}\gt0`$ use the orientation vanishing when bit $j$ is one and set $`z'_j=z_j-a_{ij}p_*`$. The hinge $`r_j`$ is unchanged.
* For $`a_{ij}\lt0`$ use the orientation vanishing when bit $j$ is zero and make the same change. Then $`r'_j=r_j-a_{ij}p_*`$. Substitute $`r_j=r'_j+a_{ij}p_*`$ at every subsequent use including the final readout.

In both cases the bit of $j$ stays the same on the dense open set. The identities extend everywhere by continuity. The hinge change is unit triangular modulo raw. Since $`p_*`$ has coefficient one on $`r_i`$ and otherwise uses only earlier gates and raw prices, this removes the edge. Process sources $i$ **decreasing**, and for each source process users $j$ **increasing**. Only earlier sources or later users of this source can acquire new edges. No processed edge is disturbed. Discard any dead gates. Every remaining direct user varies within some bit class of its source.

Now choose fresh padding in (2). Each marked bit pattern on the open set occurs at a listed vertex of the new pair. To see this, take a generic price in its open cell. The signs may have refined old ties but the selected bits there are unchanged. Conversely the interiors of the new vertex cones meet the dense open set. In particular the bit variation just obtained is available on the listed columns.

For a nonterminal $i$ let $h$ be the first later gate with $`a_{ih}\ne0`$. Take columns $x,y$ with equal bit $i$ and different bit $h$. In $`U_i^\epsilon(x)-U_i^\epsilon(y)`$ the coefficient of the free parameter $`b_h`$ is $`a_{ih}(s_h(x)-s_h(y))\ne0`$. Later widths do not use $`b_h`$ and there is no intermediate direct user. The pattern list is independent of strict padding by the sign rule. Avoid finitely many proper hyperplanes in the open set of strict paddings. Then for **each nonterminal**, on **each side**, some equal-bit columns have unequal widths.

## Rigidity

Call a gate terminal if it has no later user. After trimming, each terminal has $`c_i\ne0`$. In the presentation just chosen,

```math
 \dim\ker T\ \le\ \#\{\text{terminal gates}\},\qquad
 \ker T\cap\{d_{iE}^-=d_{iE}^+\ \text{for all } i,E\}=\{0\}.      \qquad (5)
```

Here $T$ is exactly the map of [the two-table test](../ir-contraction/reweight.md#one-common-table-one-count) for the given canonical products. Indeed, map a kernel vector to the list of its $`\delta_i`$ at terminals. This map is linear by (3). If the list vanishes, work backwards in (3). With all later changes zero, $`d_{i,s_i(j)}^\epsilon U_i^\epsilon(j)=\delta_i`$. At a nonterminal, comparing equal-bit columns of unequal width makes that bit's weight change zero, hence $`\delta_i=0`$ too. At a terminal the shift is already zero. Both bits occur and widths are positive, proving every change zero. This gives injectivity. If weights match across sides, the terminal widths differ by $`c_i\ne0`$, so (3) forces all terminal shifts zero. This proves the second assertion.

For a derivative the statement applies **after** the paid simplifications and cost-free presentation change, with fresh padding. Even a true minimum admits this normalization without losing a gate. Thus no argument can demand a nontrivial motion with synchronized weights at every such presentation. Independent changes may still be possible. The dimension bound in (5) alone does not upper bound how many weights can simultaneously hit zero at a boundary point. A designer can also change the padding, lifts, marked preimages or dual certificates.

[Rigidity.lean](Rigidity.lean) checks `removeEdge` for the two orientations, `collect` for the expansion (4) with weighted slacks, and `determined` for the backward injectivity step on one side. The common cone argument, preservation under repeated edge removal, choice of padding, independence and use of the terminal shifts are hand proofs.
