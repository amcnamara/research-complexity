# After the slopes themselves cancel

The [earlier count of active sources](windows.md) still used their loading columns. Here those columns need not be known or fixed at all. The penalty is weaker, but applies to the rank of what arrives **after** all substitutions and cancellations. The weight directions and the projected tie directions play different roles.

## Statement for the actual graph

Use the graph, balanced full uniform grid, generic weight patch and supplied record $`T`$ of [equations (1)–(4)](transfer.md), with $`G`$ polynomial. At each order take any $`d=t(q-1)`$ tied equations independent under $`J`$. Choose any individual intervals of length at most $`k`$ ending at the respective labels, as in (29). Write $`S`$ for the selected auxiliary raw slopes, $`F`$ for the matrix of local rows $`f_g`$ in (29), and $`E=S-F`$. Write $`J E`$ for applying $`J`$ to each row, stored again as rows. Define

```math
 \begin{aligned}
 m_u &= \mathop{\mathrm{rank}}(F W_u)
      =\mathop{\mathrm{rank}}(E W_u),\qquad M=\mathbb E m_u,\\[0pt]
 r_u &= \mathop{\mathrm{rank}}[\,E W_u\ \ J E\,],\qquad R=\mathbb E r_u .
 \end{aligned}                                                           \qquad (37)
```

Here $`S W_u=0`$. Thus $`m_u\le r_u\le\mathop{\mathrm{rank}}E\le c_u`$ in the window setting. All of the following uses just the actual matrices $`F`$ and $`S`$ on the point, allowing **arbitrary** real factorizations of $`E`$ that vary with the point. The premises on choosing $`F`$ are essential. In particular one cannot choose $`F=S`$ for free.

For $`1\le b_*\le q`$ the following holds.

```math
 a\log_2\frac{q+1}{b_*+1}\le H(T)+a\log_2(1+M/p)
       +O\left(a+kM+RL+\sqrt{\frac{a kG}{b_*}}\right).                          \qquad (38)
```

In particular

```math
 \begin{aligned}
 H(T)+ kM+R L=O(a)
 \quad\Longrightarrow\quad
 G(1+M/p)&=\Omega\left(\frac{aq}{k}\right).
 \end{aligned}                                                           \qquad (39)
```

At $`H(T)=O(a)`$ and $`G=O(a L)`$, for $`kL=o(q)`$ this forces

```math
 \mathbb E\mathop{\mathrm{rank}}E\ \ge\ R
             = \Omega\left(\frac{a}{k L}\right).                       \qquad (40)
```

Thus counting cost requires nearly quadratic **actual** incoming dimension for polylogarithmic lengths, even allowing each order to minimize it. In the other direction, for polylogarithmic lengths, $`M=O(n\,\mathrm{polylog}\,n)`$ and $`R=O(D/\log n)`$ with $`H(T)=O(D)`$ suffice for $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. The statistic in (37) is on raw slopes of selected ties at one order. It differs from the affine dimension of incoming center values across a part in [the interval price (26)](../interval-entropy/condition.md).

## Pivoting on both sides

Fix the point. Supply $`m_u`$ labels whose local rows evaluated on $`W_u`$ form a basis of the row space of $`F W_u`$. Give their individual starts and local positive bits. By (29) this specifies their **raw** rows, a matrix $`B`$. Also supply $`m_u`$ columns $`A`$ among the $`pq`$ weight coordinates for which $`B W_{u,A}`$ is invertible. Here $`W_{u,A}`$ denotes $`W_u`$ restricted to those columns. These lists cost $`O((1+m_u)L+k m_u)`$ bits including their lengths.

The decoder does not yet know $`W_{u,A}`$. A column $`(l,j)`$ is specified by the $`t`$ indicators $`\mathbf 1\{u_{il}\lt j\}`$ in (1). For each $`l`$ let $`s_l`$ count its columns in $`A`$. At this label all $`s_l`$ indicators for one selector form a monotone word, so the additional cost over all labels is at most

```math
 t\sum_l\lceil\log_2(1+s_l)\rceil\ \le\ a+a\log_2(1+m_u/p).
```

This is where the interleaving matters. Transmitting $`tm_u`$ arbitrary bits could cost much more. Average using concavity.

These data determine a linear map of **all** raw rows, given by

```math
 \Pi(f)= f - f W_{u,A}(B W_{u,A})^{-1}B .                                \qquad (41)
```

It is the identity for $`m_u=0`$. Each local row has $`f_g W_u`$ in the row span of $`B W_u`$. The coefficients are uniquely determined by restricting to $`A`$. Therefore $`\Pi(f_g)W_u=0`$. Nothing about the raw slopes at older gates has been sent.

Use the fixed spaces spanned by $`L'_i`$ in each pair of successive tiles of length $`k`$ as in (29), including just the first tile at the start. Their dimensions sum to at most $`2G`$ and each is at most $`2k`$. Each $`f_g`$ belongs to the space for its end tile. Apply $`\Pi`$ to these spaces. The resulting spaces are fixed by the supplied information and have no higher dimensions. They give (9) with deficit at most $`r_u`$. Indeed for any coefficient row $`z`$ with $`z E W_u=0`$ and $`z(J E)=0`$ we have

```math
 z F W_u=0,\qquad \Pi(zF)=zF,\qquad J(zF)=J(zS).
```

These $`z`$ form a subspace of dimension $`d-r_u`$. The last images have that same dimension by independence of the chosen projected ties. Each is a combination of projected individually corrected rows, **each** of which lies in its own full kernel. Merely knowing the combinations vanish would not give (9).

Apply [the sharper fractional price (34)](bits.md) to these corrected spaces with $`\bar h\ge d-R`$. Since $`pd/(q+1)=a-2a/(q+1)`$, replacing that left side by $`a\log_2((q+1)/(b_*+1))`$ costs at most $`O(a+R L)`$. This proves (38). Round $`\max\{1,kG/a\}`$ up to $`b_*`$. Above $`q`$ the conclusion in (39) already follows. Otherwise (38) requires $`b_*=\Omega(q/(1+M/p))`$. Since $`G=\Omega(a L)`$ by the original record count, rounding changes this choice by at most a constant factor for large sizes. This proves (39).

For (40), if $`R\ge a/(k L)`$ there is nothing to show. Otherwise $`k M+RL=O(a)`$, so (39) and $`G=O(a L)`$ require $`1+M/p=\Omega(q/(kL))`$. Absorb the one using $`kL=o(q)`$ and recall $`R\ge M`$. These two cases give a uniform lower bound for every selection rule.

## Even allowing arbitrary local coefficients

Consider the following further variation. Given $`T`$ let there be an arbitrary fixed list of spaces of raw rows of total dimension at most $`G`$ and dimension at most $`k`$ each. At each order let every $`f_g`$ be an arbitrary element of **any** space in the list. Its coefficients need not be discrete, describable by local signs or even the actual outcome of an interval computation. Keep the same condition on $`S`$. Define $`E=S-F`$ and (37) as before.

The following weaker implication is uniform under this relaxation.

```math
 H(T)+k M L+R L=O(a)
 \quad\Longrightarrow\quad
 G(1+k M/p)=\Omega(aq/k).                                                 \qquad (42)
```

Indeed select $`m_u`$ local rows whose weight restrictions are independent and span. Supply only their **space indices**, skipping zero spaces. The sum of the selected spaces has dimension at most $`k m_u`$. Its basis is determined from these indices and $`T`$. From that basis choose raw rows $`B`$ whose weight restrictions are a basis of the restriction of this whole sum. Specify their indices and an invertible column choice as in (41). This uses $`O((1+k m_u)L)`$ bits before the indicators, and the indicators cost at most $`a+a\log_2(1+k m_u/p)`$ bits. Every $`f_g W_u`$ still belongs to the span of $`B W_u`$, so (41) works on each $`f_g`$ individually. The same deficit $`r_u`$ suffices. Now apply (34) and round as before. At counting cost and $`H(T)=O(a)`$ this forces $`R=\Omega(a/(k^2 L))`$ when $`kL=o(q)`$, by splitting at that rank exactly as for (40).

For example one can allow all linear combinations of the most recent $`k`$ raw rows at an end label, chosen independently on each order, using the two-tile spaces with constant factors. No analogous claim holds here with an arbitrary new *space* per end and order at zero information cost. The proof also explains the role of $`J E`$. The choice $`F=0`$ always has $`M=0`$ and leaves the required $`d`$ projected equations entirely in $`E`$. Testing only the older slopes restricted to the price patch would miss them.

## Local checks

[Slopes.lean](Slopes.lean) verifies recovery through a supplied left inverse on the restricted pivot image (`pivotRecovery`). It verifies the loss bound for arbitrary finite-dimensional coefficient space, any linear correction factoring through $`W_u`$ and the joint error rank in (37) (`projectedLoss`). It assumes the true ties and their independence.

[slopes.py](slopes.py) uses exact rational arithmetic on all orders at $`(t,p,q)=(2,2,3)`$ and $`(3,2,2)`$ with several signed test matrices per order. It corrects rows using only the pivot restrictions, with their columns specified by transition counts. All 4,196 cases satisfy the kernel and projected dimension claims. In 1,512 cases there are zero weight pivots. In 1,387 cases the joint rank exceeds weight rank. In 1,167 cases there are more projected directions after correction than guaranteed. These are checks of the algebra, without asserting that the test matrices arise in a small graph.
