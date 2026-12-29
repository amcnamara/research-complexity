# Four symbols and six remaining positions

For every number of adaptive calls $p$, with the [same access and consistency conventions](adaptive.md#the-finite-game-at-any-length),

```math
\begin{aligned}
A_4(6+p,p)&= C_4(6),\\[0pt]
\min\{21,C_4(7)\}&\le A_4(7+p,p)\le C_4(7).
\end{aligned}
```

No external numerical optimum is needed. Two groups of three positions, each covered by the four constant words, give $`C_4(6)\le16`$. The [earlier comparisons](capacity.md) cover all smaller residual lengths.

## A small table with multiplicity information

Run `python3 -B four.py` here. The [script](four.py) bounds $`s=|X(P)|`$, the number of [whole boxes handled by a list](capacity.md#a-necessary-covering-by-lists). It works under the assumption that the current list length $m$ is strictly less than $`C_4(k)`$, inherited by every smaller list. Each entry `A[m][d][h]` bounds $s$ for a list with at least $d$ varying positions, no digit occurring more than $h$ times in any varying position. Constant positions may be removed.

Take $D=k+3$. Process lengths in increasing order and $d$ from $D$ down to one. At the last entry $d=D$ allow all dimensions at least $D$. At each earlier entry, bound exactly $d$ varying positions and take the maximum with the bound for at least $d+1$. Similarly process $h$ in increasing order, taking the maximum with the preceding bound for smaller multiplicities. Include the all-constant possibility $s=1$ at $d=0$ for nonempty lists. Size one has no varying positions.

In the new case with largest multiplicity $h$, bound a projected list after deleting one digit's rows by its smaller entry at $d-1$ and cap $h$ if more than $h$ rows survive. In that case every other varying column still varies. Otherwise allow the unrestricted dimension and multiplicity for the surviving size. Each projection here deletes an occurring digit from a varying position.

1. Apply the [section formula](capacity.md#counting-in-any-dimension) at a position attaining $h$. Enumerate each nonincreasing partition of $m$ into two to four positive counts starting with $h$. Use three times the child bound on removing the first digit plus the child bound on removing the second, then maximize over the partitions. For exact dimension $d$ also use $`s\le4^d`$, improved to $`4^d-3^d`$ at $d=k$ by the uncovered index. At the single case $`(m,d,h)=(6,4,2)`$ also use the enumeration below.
2. Split at a position with the least fraction of witnesses on full lines. This time the first multiplicity may be **any** value at most $h$. Sort the resulting child bounds as $`b_1,\ldots,b_t`$. Use the smaller of the preceding bound and $`3b_1+b_2`$ as an upper estimate $r$. The [entropy and line counts](fibres.md#the-count-with-a-strict-shortfall) give, for every $`2\le j\le t`$ and $r\ge1$,

```math
s\le\frac{\sum_{i=1}^j b_i}{ju/4+(j-1)(1-u)},\qquad
u=\min\left(1,\frac{\lceil\log_2(r^{512})\rceil}{1024d}\right).
```

Here $u$ upper bounds the least full fraction since $`\log_4 s/d\le\log_2 r/(2d)`$. The numerator of its second argument is the bit length of $`r^{512}-1`$. Decrease $r$ by taking integer parts and minima, repeating up to eight times. Each refinement is valid separately. Maximize over the possible partitions in this second step.

## Direct count for six rows

With exactly four varying columns, six rows and maximum multiplicity two, the maximum is 88. Each column induces a partition of the rows into three or four classes of size at most two. Relabel digits by order of first appearance to obtain 60 possible columns. By permuting rows the first column can be fixed to `001122` or `001123`. Permute the other columns into sorted order, retaining repetitions. These operations preserve the count. The $`2\binom{62}{3}=75640`$ arrays include representatives of every case. For each one, the script forms the union of the six boxes as a bit set on 256 indices. It counts every witness whose box is contained in that union.

## Conclusion

At $k=6$ the largest upper bound through length 15 is $`4056\lt4096`$. Every list shorter than the ordinary optimum is in that range. At $k=7$ the largest upper bound through 20 is $`14245\lt16384`$. The estimate at 21 is 20192 and is inconclusive. Apply the [necessary count for the adaptive game](capacity.md#a-necessary-covering-by-lists) and the ordinary local upper strategy. The finite arithmetic and enumeration are computational. The reduction to these checks is by hand.
