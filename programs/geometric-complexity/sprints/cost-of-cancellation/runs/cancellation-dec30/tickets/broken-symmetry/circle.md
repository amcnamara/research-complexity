# A rank threshold for exceptions on the binary image

## Statement

Let $`C_n`$ be the convex hull of the singles and unordered pair products of $n$ bits in dimension $D=n(n+1)/2$. Let $`X=C_n+H`$ for an **arbitrary** polytope $H$ in this display. Test the positive system after any redesign. Assume [the fixed-column slack identity (1)](descent.md#the-coefficient-hypothesis) on the prices below and all their label translates. Thus $J$ has equivariant nonnegative **row coefficients**. The columns are free and the nonnegative exceptional part $F$ has real rank $r$ in the common table. In particular $e$ unrestricted nonnegative slots suffice for the rank hypothesis $`r\le e`$. No symmetry of $X$, $H$, $F$ or the column choices is required.

Suppose $`n\ge16`$ and $`|J|\lt\binom n3`$. Use [the support reduction and (4)](descent.md#3-spend-the-original-pair-multiplicity), with $T$ slots over each unordered label pair. For all integers $`m\ge3`$, $`d\ge2`$ with $`s=md\le n`$,

```math
 \boxed{\displaystyle \binom m2(d-1)^2\le r+m\big(d+(d-1)^2\big)T.}                  \qquad (13)
```

In particular **any fixed fractional deficit** $`r\le(1-\epsilon)D`$ for $`\epsilon\gt0`$ forces $`|J|=\Omega_\epsilon(n^3)`$. The other case $`|J|\ge\binom n3`$ already pays this. This includes every lift in the model with $`e\le(1-\epsilon)D`$. A subcubic system must pay exceptional rank at least $(1-o(1))D$. There is no inference that an unrestricted lift admits the coefficient hypothesis with few exceptions.

The point of the test is to vary a whole open set of prices **after** fixing the summand, while preserving a high-dimensional tied face of the target. One can spend the entire exceptional rank just once on differences of columns on that face. The remaining equations need only be transported as homogeneous scalar identities. No signed group operation has to preserve nonnegative witnesses.

## 1. Independent prices preserving the same columns

Arrange $s$ labels in $m$ groups of $d$ labels on a circle, with group indices in $`\mathbb Z/m\mathbb Z`$. Write $`N_i`$ for the number of selected bits in group $i$. Price by the following expression, dropping constants and reducing the square of each bit,

```math
 -\sum_i (N_i-1)^2+\sum_{i\lt j} t_{\rho(i,j)}N_iN_j,\qquad \rho(i,j)=\min(|i-j|,m-|i-j|).                                      \qquad (14)
```

Use representatives from zero through $m-1$ and independent parameters $`|t_\ell|\lt 1/(4D)`$ for $`1\le\ell\le\lfloor m/2\rfloor`$. The resulting price $w(t)$ has single entries one, internal pair entries $-2$ and cross entries $`t_{\rho(i,j)}`$. Unused labels have zero prices throughout. The whole perturbation has magnitude at most $1/4$ on words. Thus all and only words with one bit in each group maximize the price, ignoring unused bits. Fix unused bits to zero.

There is a nonempty open set $U$ of parameters where **one vertex** $h$ of $H$ is optimal. The finitely many closed sets of parameters maximizing at each vertex cover the open box. Equivalently, avoid ties between affine functions that are distinct on this box, allowing persistent ties. Choose the columns $x=y+h$ for all the indicated binary points $y$, extending to nonvertices as in (1). These columns are fixed on **all** rows, including translates where $h$ need not be optimal. For every $`t\in U`$ every term in (1) on these columns is tight at $w(t)$, meaning its nonnegative contribution is zero.

Fix a reference label in each group. Take the four alternating words varying one selected label from reference to nonreference in each of two different groups, with references elsewhere. The corresponding column combination has coefficients summing to zero. Its output change is the two-by-two contrast on this group pair and is zero elsewhere, including all singles. Every such contrast has zero incident sum at each label. They are independent by the cells with neither end a reference. We have a space of formal column changes of dimension

```math
 M=\binom m2(d-1)^2
```

on which the output is injective. The added vertex cancels.

## 2. Preserve the exceptional column and the incident sums

Consider each orbit $o$ of slots with two-label support. Write $`a_o(t,f)`$ for its coefficient at $w(t)$ over a pair $f$ of selected labels. It depends only on the distance of their groups, including distance zero. Indeed the permutations within groups and dihedral motions of the circle are transitive on ordered placements of each type. Even motions suffice, correcting parity inside a third group. To compare any two slots in the orbit on the same type, first transport one to the other by a label permutation. Adjust the motion preserving $w(t)$ to have the **same parity** as this transport and to agree on both source labels. The two maps then differ by an even permutation fixing the support pointwise, which fixes the slot. This covers orientations, parity copies and labels outside the circle.

Let $`Z_o(x,f)`$ sum the column values of these slots over $f$. There are at most $T$ such orbits since each orbit meets every pair. Use $`\Delta`$ for a formal column change. On the space above impose

```math
 \Delta F=0,\qquad \sum_{f\ni u}\Delta Z_o(f)=0\quad\text{for each selected label }u\text{ and orbit }o,            \qquad (15)
```

where the sums are internal to the $s$ labels. The first condition is zero as a column vector on the **whole price family**, including every translate. It costs at most $r$ dimensions even if $U$ is infinite, since the columns were fixed. The second costs at most $sT$. Write $K$ for the remaining space. Thus $`\dim K\ge M-r-sT`$.

## 3. An edge reading on every surviving change

Fix $`\Delta\in K`$ and $`t\in U`$. In (1) take this change of columns at each row $g w(t)$ for $g$ an even permutation of the $s$ labels. Constants vanish, and the exceptional term vanishes by (15). Move the output term to the same side as the good terms. The dependence on $g$ now occurs only in

```math
 \sum_f w(t)_{g^{-1}f}\Delta x_f+ \sum_o\sum_f a_o(t,g^{-1}f)\Delta Z_o(f),                           \qquad (16)
```

so this expression is constant in $g$. Every other slot has at most one selected support label. Its coefficient is unchanged because the price stabilizer, fixing the outside, can match the action of $g$ on its support by an even permutation. Single and outside output changes already vanish. Transport in (16) is of **coefficients**. The column values have never been permuted.

Here is the conditional average used to isolate one edge $`f=\{u,v\}`$. In each sum let $B$ denote the price or coefficient array and $z$ the corresponding change. The incident sum of $B$ is constant across labels and that of $z$ is zero. Subtract the all-edge mean $`\bar B`$ from $B$, leaving the sum unchanged. Both arrays now have zero incident sums and zero total. For either array with value $a$ at $f$, its sum on each of the two stars excluding $f$ is $-a$, and the sum on disjoint edges is $a$.

The full even average gives zero. Average instead over the even permutations fixing $u,v$ individually. They act transitively on each star and on disjoint edges since $`s\ge6`$. With $`a=B_f-\bar B`$ and $`z_f`$ the change, the conditional contribution is

```math
 a z_f\left(1+\frac{2}{s-2}+\frac{1}{\binom{s-2}2}\right) =\frac{s-1}{s-3}a z_f .
```

Both averages of (16) agree. Divide out the common nonzero factor. At the original price $w(t)$ tightness gives $`a_o(t,f)\Delta Z_o(f)=0`$ separately for each $o,f$. Denote the internal **all-pair** means of $w(t)$ and $`a_o(t,\cdot)`$ by $`\mu(t)`$ and $`\alpha_o(t)`$. We obtain

```math
 \big(w(t)_f-\mu(t)\big)\Delta x_f =\sum_o\alpha_o(t)\Delta Z_o(f)\qquad(t\in U,\ \Delta\in K).        \qquad (17)
```

The right side uses **the same functions** at every edge. The price on the left is the actual pair entry, with no contribution from any single. The finite algebra for this step is in [Circle.lean](Circle.lean), `edgeAverage` and `readMean`.

## 4. Count the distances that still vary

Call distance $`\ell\ge1`$ live if some edge $f$ between groups at that distance has $`\Delta x_f\ne0`$ for some $`\Delta\in K`$. Choose one such change and edge per live distance. By (17) each corresponding function $`t_\ell-\mu(t)`$ lies in the span of the at most $T$ functions $`\alpha_o(t)`$, with coefficients fixed on the entire open set.

These centered price functions can all be varied independently. Write

```math
 \mu(t)=-\frac{2(d-1)}{s-1}+\sum_{\ell}\lambda_\ell t_\ell,\qquad \sum_\ell\lambda_\ell=\frac{s-d}{s-1}\lt1.
```

Indeed every label has $d-1$ within-group neighbors and $s-d$ other neighbors. A vector in the kernel of the linear part of $`t\mapsto t-\mu(t)\mathbf1`$ must be constant and then zero. Around one point of $U$, take small parameter steps changing a single centered price at a time. Differences of the vectors of means $`(\alpha_o)_o`$ under these steps have a nonzero diagonal and zero off the diagonal when paired with the selected changes in (17). Thus at most $T$ distances are live, as in `distanceCost` in [Circle.lean](Circle.lean). No continuity of the factorization is needed.

Each distance accounts for at most $m$ unordered group pairs, including when $m$ is even. Each pair has at most $`(d-1)^2`$ independent changes. Output injectivity on $K$ gives

```math
 M-r-sT\le\dim K\le m(d-1)^2T ,
```

which proves (13).

## Rates, transfer and adverse tests

Fix $`0\lt\epsilon\le1`$. For $d$ a sufficiently large constant depending only on $`\epsilon`$ and $`m=\lfloor n/d\rfloor`$, the ratio $M/D$ tends to $`(1-1/d)^2\gt1-\epsilon/2`$. Thus if $`r\le(1-\epsilon)D`$, inequality (13) forces $`T=\Omega_\epsilon(n)`$ and (4) proves the cubic bound. More quantitatively, let $`g=D-r\gt0`$ and suppose $`g/n^{3/2}\to\infty`$. Then $`D-M=O(nd+n^2/d)`$ from the floor and the omitted within-group and reference cells. Choose $`d=\lceil Cn^2/g\rceil`$ for a sufficiently large absolute $C$. Now $nd=o(g)$ and $`M-r\ge g/2`$ eventually, giving

```math
 |J|=\Omega(g^2/n).
```

This also holds when $`|J|\ge\binom n3`$. For example $`g\gg n^{3/2}\sqrt{\log n}`$ with diverging ratio beats the counting scale.

The same proof transfers to a binary image if the displayed prices and their orbits exist, the one-per-group words are optimal throughout the open box, and their four-word changes give the indicated cross entries with no other contribution to (16). This can also be used after projection provided the shared numerical system has the claimed action on the pulled-back rows. All dimensions and counts refer to that tested display. The group test for $`C_n`$ itself uses no conjecture about the fully symmetric case.

*The first obstruction to extending this argument to trees* is visible in (14). In a general edge pricing, ties of binary words can preserve whole rectangles while the prices on their group pairs vary independently. A forest has a greedy rank on each strict price prefix. For instance take $m$ groups, unit price within groups and strictly decreasing positive prices by cyclic distance starting at distance one. The first distance already connects the groups, so no maximizing tree uses a larger distance. This removes the large space of changes used in (15). The [tree bounds](descent.md) and [loss test](robust.md) have different hypotheses.

*Why a dimension threshold occurs.* In a fully unrestricted slack table for a full-dimensional polytope in $D$ coordinates the entire slack can have rank $D+1$ by the affine formula, with $J$ empty. The rank of that remainder alone gives no small nonnegative factorization. In particular, (13) makes no assertion of a cheap unrestricted lift or a subcubic construction for the binary image. The [vanishing relative fraction example](addition.md) concerns trees.

**Dependence and comparison.** The [prior cyclic matching proof](../tree-complement-prior/matchings.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0` and [the one-vacant-label test](../../reports/2026-12-30-073827-cyclic-correlation.md) at `e3c9943744eddfaa5173a2f32b5439d9a664d48d` derive permutations on witnesses with exact equations. Here the rank payment precedes the group calculation. Only averages of scalar equalities are taken. The [ordinary correlation bound of Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)) is exponential and allows unrestricted lifts of the target alone. An arbitrary added slack can spoil its required zeros. In (14) only the original prices on one local open set need common zeros. At relabeled prices the added summand may behave arbitrarily.
