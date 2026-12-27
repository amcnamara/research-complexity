# A second ceiling using the full two-address game

There is also an obstruction **without** an expander hypothesis on the blocks or a product restriction in AND. It matters when $r$ grows too slowly for an order comparison via a minor inside each block. It is a bound on actual source complexity. It does not rule out the presence of many easy blocks.

Use the [same binary maps and decoder](witness.md), with fixed $`\lambda,D,\Delta`$ and connected source graphs. Write $`T_i`$ for the deterministic communication depth of **full two-address** vertex search on $`G_i`$ in either direction. Fix one of the [locally sparse hosts](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties), with $`B(H)=O(v/\log_2 v)`$. Let $m=v/r$, $`L=\log_2(2r)`$ and $`1\le r\le v`$. Then

```math
\begin{aligned}
\min_i T_i &=
 O\left(\log_2(2m)+\sqrt m+\frac{m}{L}\right)
 &&\text{for OR},\\[0pt]
\min_i T_i &=
 O\left(\log_2(2m)+\frac{m}{\sqrt L}\right)
 &&\text{for AND}.
\end{aligned} \qquad (12)
```

In particular for $`r,m\to\infty`$ **both** are $o(m)$. These bounds use no external lifting or minor theorem. The same upper bounds hold for the minimum log size of a zero-NOT separator plus one, since a depth $`T_i`$ tree has at most $`2^{T_i+1}-1`$ nodes and can be converted by the [rectangle comparison](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/residual.md#the-measure-extracted-by-the-restriction) with bounded overhead per node.

## Residual graph and OR

For any $R$ edge-disjoint pieces, at least three quarters have at most $`2\Delta v/R`$ edges by the degree bound. On such a piece $U$, every nontrivial component has order $`s\le 4\Delta v/R`$ and at most $`1+C_\Delta s/\log_2(2v/s)`$ edges off a tree by local sparsity. When $`R\ge(4\Delta)^2`$, $`\log_2(2v/s)\ge\frac12\log_2(2R)`$. For smaller $R$ use the edge count. Thus

```math
j(U)=O_\Delta\left(1+\frac{v}{R\log_2(2R)}\right). \qquad (13)
```

Write $`n_*=\min_i n_i`$. In the OR case use (6) of [the finite bound](witness.md). Apply (13) at $R=r$ and also avoid the fewer than one quarter of indices above four times each of the averages for $`h_i`$ and $`K_i`$. Some block gives

```math
\min_i T_i=O\left(\log_2(2m)+\frac{m}{L}+\frac{m}{n_*}\right).
\qquad (14)
```

Here $B(H)/r=O(m/L)$ and (5) bounds the sum of the idle costs. When $`n_*\ge\sqrt m`$ this suffices. Otherwise Alice can send her row of the smallest block and Bob can send the answer, at cost $`O_D(n_*)`$. This proves the OR assertion.

## AND with no loss of columns

The product restriction in (6) cannot by itself give an upper bound on the full two-address depth. Instead let $X$ be a changing set of **joint** Alice rows, starting with the whole product. At $`x\in X`$ the common host selector word is $s(x)$. Set $`p_h=[s_h|_X]`$ modulo constant functions, and keep the active edges where this class is nonzero. For the separate Bob column $y$ of block $i$ write $q(y)$ for the host slopes and $`d_w(x,y)`$ for the original host defect bit.

Maintain a marked scalar space $V$ satisfying (4) of [the splitting lemma](split.md#maintaining-a-marked-space) with these first factors. Start with the zero space. Shrinking $X$ projects the space to the remaining active edges. Equation (4) persists by restriction of functions. Intersections of coordinate readouts and the old first factors count lost marks exactly as in that lemma.

Use deficiency $`\delta`$ equal to the negative binary logarithm of the density of $X$ in the initial product. Choose

```math
R=\lceil r/\sqrt L\rceil
```

rounds. In each round select any block with $`K_i\le4\lambda m`$ and projected deficiency $`\delta_i\le 4\delta/r`$. Such a block exists because $`\sum_i K_i\le\lambda v`$ and $`\sum_i\delta_i\le\delta`$. The latter holds because $X$ is contained in the product of its projections. When $`\delta=0`$ every projection is full. Repeated selection is allowed. In particular this argument never assumes independent surviving blocks.

**First operation.** On all edges incident to the $`K_i`$ possible terminal vertices, fix the common selectors to a most frequent joint pattern in $X$. This adds at most $`\Delta K_i`$ to the deficiency. Project $V$ and repair until marked. In a repair of rank $j$ in the splitting proof, fix all selectors on the indicated set $S$ to a most frequent joint pattern instead of taking a formal quotient. There are at most $`2^j`$ patterns since the span modulo constants has dimension $j$. This costs at most $j$ deficiency and loses at least $j+1$ dimensions, as before.

**All columns.** Every $q(y)$ now conserves on the surviving coordinates. At terminals the incident selectors are fixed. At any other vertex $`d_w(x,y)`$ was zero throughout the pre-round set, by the decoder. Taking differences of that identity gives conservation. Adjoin any missing projected direction, one at a time with repairs, until the marked space contains every projected $q(y)$. This finishes the round.

For the accounting, the first operation is a deletion with no added vector, and each addition is followed by its own repairs. The [same disjoint lost-mark argument](split.md#accounting-per-operation) yields at most $2B(H)$ additions and at most $B(H)$ total repair cost. This part uses no direct sum of input spaces. Thus in every round the **pre-round** deficiency of the chosen projection satisfies

```math
\delta_i\le \frac{4}{r}\left(4\Delta\lambda m R+B(H)\right).
\qquad (15)
```

## Recovering an unrestricted input tree

Use $X,A,V$ as at the start of one round. Let $U$ be all edges discarded that round, and $`q^1,\ldots,q^d`$ the full slopes chosen for additions. On $`A\setminus U`$, each $q(y)$ agrees with $`z+\sum_j c_j q^j`$ for some $`z\in V`$, with $z,c$ chosen from $y$ alone. This is the same projection of generators as in (3). Fix any public $`x_0\in X`$. On the **old** set $X$, put $`p'_h(x)=s_h(x)+s_h(x_0)`$. The actual defect is

```math
d_w(x,y)=d_w(x_0,y)+
 \sum_{h\in U:\ h\ni w}p'_h(x)
 \left(q_h(y)+z_h+\sum_j c_j q^j_h\right)
 +\sum_j c_j \sum_{h\ni w} p'_h(x)q^j_h .
```

Extend $z$ by zero. The new terms for $z$ vanish by the old conservation law. The changes outside $A$ were already zero. This identity applies even to rows removed by the first operation. Bob sends the $d$ coefficients, enabling the [protocol for (8)](witness.md#constructing-a-transcript). For any Alice row in the **pre-round projection** choose a private extension in $X$. The depth on this projection against all Bob inputs is at most

```math
d+j(U)+O_{\Delta,D,\lambda}(\log_2(2m)).
```

To restore every Alice row, let $`a=|E(G_i)|`$. Uniform independent XOR translates of the projection cover the cube with positive probability using $`\lceil 2^{\delta_i}(a+1)\rceil`$ translates. The expected number missed is at most $`2^a\exp(-(a+1))\lt1`$. Fix a cover. Alice sends the index of a translate containing her row and shifts her row back. Bob swaps the two cells on exactly the shifted coordinates, preserving every selected bit. The extra cost is at most $`\delta_i+\log_2(a+1)+2`$ bits. By (5), $`n_i\le\lambda K_i`$ so $`a=O_{D,\lambda}(m)`$. No sampling enters the resulting protocol.

The $R$ rounds discard disjoint sets. Choose one meeting (13) with $`d\le8B(H)/R`$ by averaging. Its full depth is therefore

```math
O\left(\log_2(2m)+\frac{mR}{r}+
 \frac{B(H)}{r}+\frac{B(H)}{R}+\frac{v}{R\log_2(2R)}\right)
=O\left(\log_2(2m)+\frac{m}{\sqrt L}\right).
```

Indeed $`r/\sqrt L\le R\le2r/\sqrt L`$ and $`\log_2(2R)\ge L/2`$. This proves (12). The square root here comes from charging a whole block of incident selectors each round. The argument leaves open the optimal AND rate without a product restriction.
