# Tabulating the digit forms of a matrix product

**RIGIDITY · author refutation of [question (1)](../../../../SPRINT.md).** One fixed real linear dictionary of length at most $`u^3`$ serves the entire grid. The largest union of row supports in a query block is

```math
 O\left(u^2\left(\frac{\log\log u}{\log u}\right)^{\log_2(8/7)}\right)=o(u^2).
```

The saving comes from multiplying by **all the digit columns of one query**. In a fast bilinear algorithm a single product can contribute to many outputs and many digits. Tabulate one linear measurement for a tuple of small integer multipliers of that product across adjacent inner blocks. The tuple costs space once. One scalar reading then gives their whole sum.

## Parameters and fixed product identity

For $`2\le u\lt 8^8`$ use all $`u^2`$ coordinates. Otherwise take $`b=2^d`$ the largest power of two satisfying $`b^b\le u`$, so $`b\ge8`$. Put

```math
 g=b/8,\qquad q=\lceil u^{4/b}\rceil,\qquad\space
 m=\lceil u/b\rceil,\qquad p=\lceil u/(bg)\rceil .
```

Use the following exact identity for real $`b\times b`$ matrices, with scalar linear forms $`L_h,R_h`$ and fixed output matrices $`C_h`$,

```math
 A B=\sum_{h=1}^{7^d} L_h(A)R_h(B)C_h . \qquad (2)
```

The forms have integer coefficients of absolute sum at most $b$ each. To specify everything, start at side one with multiplication of the two entries and output coefficient one. At each doubling, label the four quadrants of the left matrix $`A,B,C,D`$ in row order and those of the right $`E,F,G,H`$. Use [Strassen's recursion](https://hello-ai-forum.github.io/pages/ZAF202104/ichiki/Strassen1969.pdf#page=1) (1969, pp. 354–355), in this ordering,

```math
\begin{aligned}
 P_1&=(A+D)(E+H), &P_2&=(C+D)E, &P_3&=A(F-H),\\[0pt]
 P_4&=D(G-E), &P_5&=(A+B)H, &P_6&=(C-A)(E+F),\\[0pt]
 P_7&=(B-D)(G+H).
\end{aligned}
```

The output quadrants in row order are

```math
 P_1+P_4-P_5+P_7,\qquad P_3+P_5,\qquad P_2+P_4,\qquad P_1-P_2+P_3+P_6.
```

Expansion verifies this with the order of every factor preserved. Recurse on each product. Compose each child form with its displayed input and place the child output matrix with the indicated signs in the parent quadrants. This defines the slots $h$ in (2). Each step multiplies their number by seven and at most doubles either coefficient sum. In particular, on digit blocks with entries in $`\{0,\ldots,q-1\}`$, every $`R_h`$ is in the integer interval

```math
 I=[-b(q-1),b(q-1)]\cap\mathbb Z .
```

## The dictionary, selection and decoding

Zero-pad $`W^\top`$ on the bottom and right to size $`mb\times pgb`$. Denote its square blocks of side $b$ by $`A_{i,j,k}`$, with block row $`1\le i\le m`$ and block column $`(j-1)g+k`$ for $`1\le j\le p`$, $`1\le k\le g`$.

**Before seeing any query**, store for each $`i,j,h`$ and each tuple $`t\in I^g`$ the single scalar

```math
 Y_{i,j,h,t}(W)=\sum_{k=1}^{g} t_k L_h(A_{i,j,k}). \qquad (3)
```

Explicitly, the dictionary matrix has entry in position $`(r,s)`$ equal to (3) on the matrix unit $`W=e_r e_s^\top`$. Thus every reading is a real linear measurement of the original unpadded input. Zero or duplicate measurements may be kept.

**For a query** $`a\in\{0,\ldots,u^4-1\}^u`$, write each entry least significant digit first in base $q$ with exactly $b$ digits, allowing leading zeros. This is possible since $`q^b\ge u^4`$. Stack these digit rows and append zero rows to obtain $`X\in\mathbb R^{pgb\times b}`$. Put $`v=(1,q,\ldots,q^{b-1})^\top`$, so $`Xv`$ is the padded query. Label the consecutive square blocks of $X$ by $`X_{j,k}`$ in the same inner order. Select for every $`i,j,h`$ just the entry (3) with tuple

```math
 t(j,h)=\big(R_h(X_{j,1}),\ldots,R_h(X_{j,g})\big).
```

**Decode** block row $i$ by the following linear combination of the selected scalars,

```math
 \begin{aligned}
 \sum_{j,h}Y_{i,j,h,t(j,h)}(W)\,C_h v\space
 &=\sum_{j,k,h} L_h(A_{i,j,k})R_h(X_{j,k}) C_h v\\[0pt]
 &=\sum_{j,k} A_{i,j,k} X_{j,k} v .
 \end{aligned} \qquad (4)
```

Concatenate and take the first $u$ entries. This is exactly $`W^\top a`$ for every real $W$. There is no access to $W$ during selection or decoding except through (3). In the factorization test, flatten the dictionary matrices as rows. The column of the query decoder for a selected index is $`C_h v`$ embedded in block row $i$ and truncated. All unselected columns are zero. Their product with the dictionary is $`a^\top\otimes I_u`$ in row-major order. Invertible mixing of the outputs just left-multiplies this decoder and preserves its nonzero column set. Taking any linear combination of outputs gives the required $`az^\top`$ on this same list.

## Worst case at the cubic cap

Even counting every slot, the common list has length

```math
 S=mp\,7^d\ \le\ \frac{4u^2}{b^2 g}\,7^d\space
   =32u^2(7/8)^d . \qquad (5)
```

Both ceiling estimates use $`bg\le b^2\le u`$. Further,

```math
 |I|=2b(q-1)+1\le (2b+1)u^{4/b}\le b^2 u^{4/b}\le u^{6/b}.
```

The total number of stored scalars, including all tuples for all slots, is at most

```math
 S|I|^g\le 32u^2(7/8)^d u^{3/4}\le u^3 ,
```

since $`u^{1/4}\ge64`$. Finally $d$ tends to infinity with $u$. Maximality gives $`\log u\lt 2b\log(2b)`$ and $`b\le\log_2 u`$, so $`b=\Omega(\log u/\log\log u)`$, proving the stated rate. This is a worst-case bound for every sufficiently large integer length.

## Limits and attribution

A single output still has the coordinate control of $u$ reads. The construction covers the whole grid, well beyond the $`u^2`$-query precomputation control. The independent-list count already saturates at $`3u`$ for large $u$ since $`\binom{u^3}{3u}\ge (u^2/3)^{3u}\ge u^{4u}`$. Each measurement here touches at most $b$ output columns of the original matrix, a growing number. The sprint's $`\Omega(u^2/b)`$ bound for that restriction is consistent with (5). Within a single row block the signed products in (4) cancel unwanted terms. A count per output misses that reuse.

The seven products are classical. So is block tabulation in the Four Russians method. RECURSE's [sign table](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) at `84256cd220b5ec5739d76f49bfd178853459c594` stores whole sign patterns per output. The change here is to tabulate the bounded **right forms** of the digit product across inner blocks, after the rank decomposition. RECURSE's [spectral example](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/mass.md) and [actual-sign test](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-feasible/result.md) were consulted at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. No spectral or circuit realizability hypothesis is used. Priority of the combination is open.

This refutes the proposed quadratic query bound only. It is compatible with both smaller proposed lower bounds. The representation need not arise from physical maxima or a pair of lifts. It gives no upper bound for either cancellation cost and no class conclusion.
