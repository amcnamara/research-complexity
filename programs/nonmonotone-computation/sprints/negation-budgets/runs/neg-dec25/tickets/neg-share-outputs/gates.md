# Nearly quadratic preprocessing is necessary and sufficient

Count gates $K$ in the preprocessing alone and separately charge [the signed list (1)](elimination.md). For either polynomial list cost, **all** deterministic implementations, at any fixed error $`0\le\epsilon\lt 1`$, need

```math
K\ge n^{2-o(1)}. \qquad (12)
```

The [last-record construction](elimination.md) pays $`O(n^2)`$ gates for exact equality. Here is also an $`O(n^2\log n)`$ gate upper bound at error $`1/3`$, **simultaneously** with the triple-log bit budget of [the scale construction](scales.md), polynomial support and optimal-order mass. This replaces the large counting DAG used there. The table defining the columns still has polynomial size and remains outside preprocessing.

## The graph of comparisons read by gates

Remove any raw output wires or constants supplied as helpers by direct substitution into the columns. This preserves the raw violation and cannot increase either cost. Form a graph on the $n$ labels using each comparison ever read directly at a gate input. It has $`E\le2K`$ edges, regardless of the number of outputs, since all fan-in is at most two.

Use the [Caro–Wei permutation argument, (2)](https://arxiv.org/pdf/1803.00786v1#page=2). In a random vertex order take vertices preceding all their neighbors. These are independent and their expected number is $`\sum_v 1/(1+\deg v)\ge n^2/(n+2E)`$ by Cauchy–Schwarz. Keep such an independent set as the free leading block and place all other vertices in a transitive tail. All helper values are then constant. As in [the demotion proof](conjunctions.md), either cost bounds the corresponding unassisted cost at the size $`m\ge n^2/(n+4K)`$ of this block.

For polynomial cost, [the uniform-error bound recalled with (2)](elimination.md) gives $`m\le n^{o(1)}`$ and thus (12). At zero error the stronger $`m\le 2^{O(\sqrt{\log n})}`$ follows from (2), giving $`K\ge n^2 2^{-O(\sqrt{\log n})}`$. No amount of sharing or free access to comparisons **within columns** avoids paying for the observations in the shared DAG.

## Symmetric weights

Take the same stars and probes as in [equation (6)](scales.md). For an oriented triangle now select a uniformly random ordered pair of **distinct** vertices $`(v,u)`$ among all six possibilities, test two independent probes of $v$ and one of $u$, and require all three cycle edges. Put $`q_v=1/(d_v+1)`$ and write $`\mathcal C`$ for the set of cyclic triples in the tournament, ignoring their orientation when indexing this sum. The new mean count per row is

```math
\mu_*=b+\frac16\sum_{T\in\mathcal C}\sum_{v,u\in T,\ v\ne u} q_v^2 q_u,
\qquad
1/432\le\mu_*\le 1+2H_n^2. \qquad (13)
```

The three pair choices with $u$ beating $v$ already give half of the old triangle contribution. They contribute at most $`H_n/3`$ by (6). For the reverse direction $v$ beats $u$ and the remaining vertex must beat $v$, leaving at most $`d_v`$ possibilities. Their sum before the factor $`1/6`$ is at most

```math
\sum_{v,u} d_v q_v^2 q_u\le \left(\sum_v q_v\right)^2\le4H_n^2 .
```

This proves (13), including the winner term $b$. The larger upper endpoint still uses only $`O(\log\log n)`$ geometric scales.

## Compute the mean to fixed relative accuracy

Use $`B=64n`$ and integer weights $`p_v=\lceil B/(d_v+1)\rceil`$. Let $`\widehat\mu`$ denote the same sum with $`q_v`$ replaced by $`p_v/B`$. Since $`q_v\ge1/n`$,

```math
\mu_*\le\widehat\mu\le(65/64)^3\mu_*\le(17/16)\mu_* .
```

To evaluate the numerator let $`S_j(A)=\sum_{u\in A}p_u^j`$ for $`j=1,2,3`$ and $`D(A)=S_1(A)S_2(A)-S_3(A)`$. Write $`O_v`$ for the vertices beaten by $v$ and $V$ for the whole vertex set. Then

```math
\begin{aligned}
6B^3(\widehat\mu-b)
={}& (n-2)D(V)\\[0pt]
 &-\sum_v\left[
 (|O_v|-1)\big(p_v^2 S_1(O_v)+p_v S_2(O_v)\big)+D(O_v)
 \right]. \qquad (14)
\end{aligned}
```

Indeed $`D(A)`$ sums $`p_i^2 p_j`$ over ordered distinct pairs. Each pair belongs to $`n-2`$ triples. As in [the unweighted count by Beineke and Harary](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4B8382F669E504C8D0EA4A38C99BE647/S0008439500054825a.pdf/div-class-title-the-maximum-number-of-strongly-connected-subtournaments-span-class-sup-span-div.pdf#page=3), subtract every transitive triple once at its unique local winner $v$. Pairs including $v$ have $`|O_v|-1`$ choices of the other loser. Pairs omitting $v$ give $`D(O_v)`$. For an empty set of losers the bracket is zero.

Counts, weights, their three powers and all intermediate integers need only $`O(\log n)`$ bits. For each vertex add its loss indicators. A truth table for each possible loss count at that vertex uses $`O(n\log n)`$ gates for comparisons against fixed integers and ORs of the matching positions to generate all weight bits and their powers. Gate each neighbor's three powers by its comparison and add across neighbors. This uses $`O(n^2\log n)`$ gates in total. The $`O(n)`$ remaining products cost $`O(n\log^2 n)`$ by ordinary binary multiplication. Signed differences, finding $b$ and comparisons with the thresholds below fit the same overall budget. All additions, products, fan-in reductions and complements use the original Boolean basis.

## Fixed table and output rounding

Use $`D_*=2^{24}(n^2+1)`$ independent rows. For any fixed tournament the count $Z$ has mean $`z=D_*\mu_*`$ and independent indicators as before. At $`0\lt t\le1`$ the exponential moment of either sign of $`Z-z`$ is at most $`\exp(zt^2)`$ since $`e^{\pm t}-1\mp t\le t^2`$ by the power series and $`e\lt 3`$. Take $`t=1/32`$. The probability of $`|Z-z|\gt z/16`$ is at most $`2\exp(-z/1024)`$. Since $`z/1024\ge n^2+1`$, fix a single table simultaneously good on all tournaments by a union bound.

Use levels $`\lambda_j=(4/3)^j/512`$ for integers $`j\ge0`$ up through the last level at most $`2(1+2H_n^2)`$. The DAG exposes the index of the largest level $`\lambda\le\widehat\mu`$. Compare the integer total in (14) including the winner correction against precomputed integer thresholds obtained by rounding $`6B^3\lambda_j`$ up. This and encoding the answer take $`O(\log n\log\log n)`$ further gates. There are $`O(\log\log n)`$ levels, hence at most $`\log_2\log_2\log_2 n+O(1)`$ bits.

The table is **never evaluated inside the DAG**. Gate each raw column in it by each level code and give the copy coefficient $`4/(5D_*\lambda_j)`$. On the graph,

```math
\frac{12}{17}=\frac45\frac{15}{17}
\le \frac{4 Z}{5D_*\lambda}
\le\frac45\frac{17}{16}\frac43=\frac{17}{15}.
```

These endpoints lie inside $`[2/3,4/3]`$. There are $`O(n^5\log\log n)`$ terms before merging and the total mass is $`O(n^3)`$ since $`\sum_{j\ge0}1/\lambda_j=2048`$. All coefficients are nonnegative. This proves the simultaneous upper claim. [Finite replay](symmetric.py) compares both versions of (14) against explicit sums and checks the interval calculation on every orientation through six labels.
