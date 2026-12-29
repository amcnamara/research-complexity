# Avoiding several lists of values on the same affine slice

In the application a cell has one signed count $D_i$. A register setting can specify one cell and one proposed value of its count. The choices available at fixed affine readings can cover the inputs jointly, even when no single cell has a short list of all its possible values. We need a simultaneous test.

## One set of coordinates for all translates

Let $H$ be a set of $h$ binary coordinates, and let $`Q\le\mathbb F_2^H`$ have dimension $d$. Identify a subset with its binary mask. There is $`T\subseteq H`$ such that

```math
h\le 8(d+|T|),\qquad
|Y+u|\gt |Y|\quad
(Y\subseteq T,\ 0\ne u\in Q).
\qquad (1)
```

Here $+$ on masks is symmetric difference. We use the argument of [the preceding affine slice bound (9)](../bit-logarithmic-helpers/cells.md#few-values-on-an-affine-slice) at `f1042abec81a545675a1af3423c3d1340807ba59`. If $`h\le8d`$ take $`T=\varnothing`$. Otherwise the uniform average over masks $w$ satisfies

```math
\mathbb E_w\sum_{u\in Q}2^{-|w+u|}
=2^d(3/4)^h\lt2^{-h/4}.
```

The strict inequality follows from $`2^{3/8}(3/4)\lt1`$. Choose a translate with sum below this bound and a minimum-size member $R$ of that translate. Then $`|R|\gt h/4`$ and $`2|R\cap u|\le |u|`$ for every $`u\in Q`$. Delete from $R$ at most $d$ pivot positions distinguishing the projections of $Q$ to $R$. Every nonzero projection loses at least one position. In the remainder $T$ we have $`2|T\cap u|\lt |u|`$ for every nonzero $u$ in $Q$. This also holds for each subset of $T$, proving (1).

Write $`\chi_Y(x)=(-1)^{Y\cdot x}`$. A function of Walsh degree at most $m$ with a nonzero coefficient at some $`Y\subseteq T`$ of size $m$ cannot vanish on any translate of $`Q^\perp`$. Indeed average it times $`\chi_Y`$ there. Only frequencies in $`Y+Q`$ can contribute, since translation by a direction reversing a sign forces its mean to be zero. By (1) only the coefficient at $Y$ remains.

## Simultaneous avoidance

For each index $i$ let

```math
D_i(x)=a_i+\sum_{e\in H_i} w_{ie} x_e,\qquad
H_i\subseteq H,\qquad w_{ie}\in\mathbb R\setminus\{0\}.
```

Each coordinate belongs to at most two supports. If shared, its two coefficients have opposite signs. Allow arbitrary real constants $`a_i`$ and arbitrary finite sets $`F_i\subseteq\mathbb R`$ of sizes $`k_i`$.

**Lemma.** For any $T$ satisfying (1) and any translate of $`Q^\perp`$,

```math
\left(\forall i,\ |T\cap H_i|\ge4k_i\right)
\quad\Longrightarrow\quad
\left(\exists x\text{ in the translate},\ \forall i,\ D_i(x)\notin F_i\right).
\qquad (2)
```

All the lists can depend on the translate. The set $T$ depends only on $Q$. No independence of the counts or of the events of hitting the lists is required.

**Select coordinates with consistent signs.** Ignore rows with $`k_i=0`$. Consider the multigraph on the remaining rows with one edge for each coordinate in $T$ appearing twice among these rows. Take a cut of maximum size, counting parallel edges individually. At every row at least half its incident edges cross the cut, since moving that row alone cannot improve the cut. Keep all crossing coordinates and all coordinates of $T$ appearing just once. This retains at least $`2k_i`$ coordinates of each row. Assign row signs $`s_i\in\{-1,1\}`$ by the sides of the cut. For each retained coordinate the nonzero numbers $`s_i w_{ie}`$ now all have the same sign.

**Assign distinct representatives.** Make one labelled slot for each pair $`(i,c)`$ with $`c\in F_i`$. Each slot takes its row's retained coordinates as neighbours. For any set of slots whose rows are $I$, the number of distinct neighbours is at least

```math
\frac12\sum_{i\in I}2k_i\ge \#\text{ slots in the set}.
```

The factor one half accounts for the two possible incident rows of a coordinate. Hall's theorem gives distinct representatives. Let $Y$ be their image, of size $`m=\sum_i k_i`$.

**Keep a highest-degree coefficient.** Consider

```math
P(x)=\prod_i\prod_{c\in F_i}s_i(D_i(x)-c).
```

Using $`x_e=(1-\chi_{\{e\}})/2`$, the Walsh degree is at most $m$. A contribution to the coefficient at $Y$ must use one singleton sign from every slot, with all these coordinates distinct and in $Y$. A repeated occurrence could only lower the degree. Thus the coefficient is the sum over bijections $`\pi`$ from the slots onto $Y$ of

```math
\prod_{(i,c)}\frac{-s_i w_{i,\pi(i,c)}}{2},
\qquad w_{ie}=0\ \text{off }H_i .
\qquad (3)
```

At least one summand is nonzero by the matching. Every nonzero summand has the same sign by consistency at each retained coordinate and use of the entire set $Y$ exactly once. The coefficient is nonzero. The preceding averaging argument proves (2), including the empty product. We did not drop any variable from $P$ before restricting to the translate. The cut and matching only select the coefficient.

For a single row, the same proof needs just $`|T\cap H_i|\ge k_i`$. In particular if a real linear count on $h$ coordinates with all coefficients nonzero has at most $K$ values on an affine slice of codimension $d$, then $`h\le8(K+d)`$. This recovers the one-row estimate for later use.
