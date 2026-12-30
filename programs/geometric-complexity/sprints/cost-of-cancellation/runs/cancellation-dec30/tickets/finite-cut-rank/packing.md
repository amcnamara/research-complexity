# Quantitative avoidance of the raw rows

Use the parameters of [the two-bank test, equations (9)–(10)](../ordered-residuals/cuts.md#avoid-the-raw-spans) at `73ab94fe21d7abd7bf255eb951a7734bb458527d`. Set

```math
m=\lfloor n/3\rfloor,\quad t=q=\lfloor m/64\rfloor,\quad
p=m^2,\quad d=tq,\quad H=\lfloor p/4\rfloor .
```

Identify matrices with vectors by listing entries and use Euclidean norms. For any fixed polynomial-size list of real subspaces $`R\subset\mathbb R^p`$ of dimension at most $`H`$, there are binary arrays $`A,C`$ of sizes $`t\times m,q\times m`$ such that the map

```math
T:X\longmapsto AXC^\top
```

has the following property simultaneously for every listed $`R`$. Write $`\Pi_R`$ for orthogonal projection to $`R^\perp`$. For each integer $`0\le h\lt d`$ at most $`h`$ singular values of $`\Pi_R T^\top`$ are at most

```math
\epsilon=2^{-\lceil16d/(h+1)\rceil}.                          \qquad (1)
```

The list can depend on the graph and order. Choose the arrays once, before choosing any branch. The departure from (10) is the **size** of the angles needed for finite inputs. Exact disjointness with an uncontrolled smallest angle would be insufficient.

## A norm estimate on binary vectors

Let $`L`$ be any linear map from $`\mathbb R^m`$ to a Euclidean space with squared operator norm at most $`m`$. Suppose at each of the first $`l`$ greedy steps one can choose a new column whose distance to the span of the preceding ones has square at least $`b`$. Use unit Gram–Schmidt vectors $`g_1,\ldots,g_l`$ for these columns. For uniform binary $`u`$, first expose the other bits, then those of the selected columns **in reverse order**. At step $`i`$ the scalar $`\langle g_i,Lu\rangle`$ has two possible values differing by at least $`\sqrt b`$. All as yet unrevealed columns are orthogonal to $`g_i`$. Therefore with conditional probability at least $`1/2`$ its absolute value is at least $`\sqrt b/2`$. If $`Z`$ counts successes, iterated conditioning gives $`\mathbb E 2^{-Z}\le(3/4)^l`$. Hence except with probability at most $`(2^{1/3}3/4)^l`$,

```math
\|Lu\|^2\ge lb/12.                                             \qquad (2)
```

To check the greedy hypothesis, after $`j`$ choices, the sum of squared residual column norms is at least $`\|L\|_F^2-jm`$, by the operator bound on each of $`j`$ orthonormal output directions. The $`j`$ chosen columns give zero residual, so the largest remaining squared residual is at least $`(\|L\|_F^2-jm)/(m-j)`$.

## Projected products in order

Draw the rows $`a_i^\top,c_j^\top`$ of $`A,C`$ independently with fair bits. For each $`R`$ and $`i`$, condition on preceding left rows, and project away

```math
R+\sum_{s\lt i}\{a_s v^\top:v\in\mathbb R^m\}.
```

Denote the projection onto the orthogonal complement by $`P_i`$. Apply (2) to the map $`u\mapsto(P_i(u e_b^\top))_{b=1}^m`$. Its squared operator norm is at most $`m`$, and its squared Frobenius norm is the rank of $`P_i`$, at least $`(47/64)m^2`$. For $`j\lt\lfloor m/2\rfloor`$ the residual bound is at least $`4m/9`$. Consequently, except with probability $`e^{-\Omega(m)}`$, the map $`L_i:v\mapsto P_i(a_i v^\top)`$ has

```math
\|L_i\|_F^2\ge\lfloor m/2\rfloor (4m/9)/12\ge m^2/55
```

for large $`m`$. Its squared operator norm is at most $`m`$.

After exposing all left rows, draw the right rows in order. At $`j`$ project the output of $`L_i`$ further off the span of $`L_i c_l`$ for $`l\lt j`$. The remaining squared Frobenius norm is at least $`m^2/55-qm\ge m^2/512`$. In (2) take $`l=\lfloor m/1024\rfloor`$, $`b=m/1024`$ by the residual bound. The squared length at $`c_j`$ is at least $`(m/4096)^2`$ for large $`m`$, except with probability $`e^{-\Omega(m)}`$. Both stages permit a union bound over the polynomial list and row indices. In particular a simultaneous success exists.

The columns of $`\Pi_R T^\top`$ are the projected products $`a_i c_j^\top`$ in lexicographic order. The projections in the last paragraph remove at least the preceding products and $`R`$. Thus every Gram–Schmidt length is at least $`m/4096`$. The product of the $`d`$ singular values is at least $`(m/4096)^d`$, and their sum of squares is at most $`dm^2`$. If $`s=h+1`$ of them were at most $`\epsilon`$, the product would be at most

```math
\epsilon^s m^{d-s}\left(\frac{d}{d-s}\right)^{(d-s)/2}
\le 2^{-16d}m^{d-s}e^{s/2}
\lt (m/4096)^d ,
```

by the arithmetic-geometric mean inequality with the empty product interpreted as one. This proves (1).
