# Charging the interior of a Hall cut

**Claim.** In the [binary distance test](distance.md) assume also maximum degree three. With $`m\ge1`$, $`u=h/m`$, $`X=16(1+3u)`$ and $`s=\lceil64au\log_2 X\rceil`$,

```math
D\le512 u\log_2 X\log_2 s .
\qquad (2)
```

This replaces the linear dependence on a repetition cap in (1) by a logarithmic one. In particular, with **unrestricted** repetitions,

```math
D=O\!\left(\frac{h}{m}\log_2^2(2+h/m)\right).
\qquad (3)
```

Indeed $`u\ge1`$ since a matching on a one-choice word must meet every group. Retain at least half the groups whose total list length per group is at most $`6h/m`$, pinning the other groups high. The available graph is unchanged, and (2) on the retained groups gives (3).

## What the record reveals

Use the cuts $`U_i`$ and fixed matching for every binary word from [the first proof](distance.md#a-cut-for-each-group). Start by splitting all blocks along these cuts as before, now with threshold $s$ in place of $D$. Record the set of used interblock edges. In each word their number is at most

```math
4ah/s \le m/(16\log_2 X).
\qquad (4)
```

Afterwards we refine the partition adaptively. At every step the compatible words are those giving exactly the record so far. Delete the endpoints of recorded edges. In each residual block **every** compatible word has an internal perfect matching. A bit is free if both choices occur among compatible words. All blocks are initially live. As the partition is refined, some pieces are retired permanently. A retired piece has diameter less than $D$ in the available graph before endpoint deletion. In particular no such piece can contain ends of both names of the same group.

Suppose bit $i$ is free. No recorded edge belongs to that group, hence none leaves $`U_i`$. The remaining left excess in $`U_i`$ is at least $`\delta_i\gt0`$. No retired block can contribute positive left excess to this sum. If it did, each compatible matching would have to use an edge leaving $`U_i`$ internally to that block, forcing both names to have ends there. Consequently a live residual block $B$ has positive left excess on $`B\cap U_i`$. It has equal positive right excess on $`B\setminus U_i`$. At least one of these two sides has size at most $s$ by the initial splits and subsequent refinement.

Call the chosen small side $S$. Orient edges in $B$ from the shore with positive excess in $S$ to the other shore. Thus we reverse all orientations when choosing the complement side. In either convention each edge leaving $S$ within $B$ is marked by group $i$. Let $`d(T)`$ denote the number on the source shore minus the number on the target shore in $T$. In particular $`\delta=d(S)\ge1`$.

## Two words bound all used entrances to a middle band

On $S$ use the distance from the set of ends of $`x_i`$ in the whole available graph, truncated at $D$ including infinite distances. The levels at the ends of any edge differ by at most one. All edges leaving $S$ under choice $`x_i`$ start at level zero, and under choice $`y_i`$ at level $D$.

For $`0\le j\lt D`$ let $`T_j`$ contain levels through $j$ in $S$. Write $`E_j`$ for the **number of available edges** from $`T_j`$ to its complement in $S$, counting both directions. For a compatible matching $M$ restricted to $B$, let $`f_M(T)`$ and $`r_M(T)`$ count used edges leaving and entering $S$ at vertices of $`T\subseteq S`$, respectively. Let $`p_M(j)`$ be the signed number of used edges from $`T_j`$ to $`S\setminus T_j`$, subtracting those going the other way. Counting matched endpoints gives

```math
\begin{aligned}
d(T_j)&=p_M(j)+f_M(T_j)-r_M(T_j),\\[0pt]
\delta&=f_M(S)-r_M(S).
\end{aligned}
```

Take **any** compatible matchings $`M_x,M_y`$ for opposite choices. The other bits need not agree. We have $`f_{M_x}(T_j)=f_{M_x}(S)`$ and $`f_{M_y}(T_j)=0`$. Substitution yields

```math
2E_j\ \ge\ p_{M_y}(j)-p_{M_x}(j)
=\delta+r_{M_y}(T_j)+r_{M_x}(S\setminus T_j).
\qquad (5)
```

Thus every level occurs, since each $`E_j`$ is positive and only edges between consecutive levels can contribute. For a band $`A=T_l\setminus T_k`$ with $`0\le k\lt l\lt D`$, no available edge is directed from $A$ out of $S$ within $B$. The number of used edges entering from outside $S$ in any compatible word is at most $`2E_k`$ for choice $`x_i`$, by comparison with some $`y_i`$ word, and at most $`2E_l`$ for choice $`y_i`$. Including the two cuts inside $S$, at most $`3(E_k+E_l)`$ used edges separate $A$ from $`B\setminus A`$. This pays for incoming edges whose identities need not be fixed across witnesses.

## Choosing and retiring a band

Assume $`D\ge8\log_2 s`$, as smaller $D$ already satisfies (2). Write $`L=\log_2 s`$, $`R=\lfloor D/4\rfloor\ge D/8`$ and $`\lambda=16L/D`$. For nested sets starting nonempty and growing for $R$ steps within at most $s$ vertices, some step has growth factor at most $`2^{L/R}\le1+\lambda`$. The inequality uses $`2^z\le1+z`$ for $`0\le z\le1`$.

Start at level $`\lfloor D/2\rfloor`$ and grow the interval by one level at both ends at each step. Use the band **before** the indicated slow step. It avoids both endpoint levels. The two added levels have at most $`\lambda |A|`$ vertices in total. By maximum degree three, $`E_k+E_l\le3\lambda|A|`$. So the matching pays at most $`9\lambda |A|`$ edges to separate this band.

Partition the graph induced by $A$ into pieces of diameter less than $D$. In the graph still to be partitioned, take a ball about any remaining vertex, growing from radius zero for $R$ steps. Remove the ball just before a slow step. It has diameter at most $`2R\lt D`$, and at most $`3\lambda`$ times its size in edges to the rest by the same growth estimate. Continue until empty. This adds at most $`3\lambda |A|`$ crossing edges, even counting unused ones.

Refine the live block by separating these pieces from each other and the remainder. Record exactly the new crossing edges used in the matching. Retire the pieces and leave the remainder live. Previously deleted endpoints can stay in the remainder of their original block, since their matched edges have already been recorded. Each step retires at least one new vertex. The total number added to any record is at most

```math
12\lambda\sum |A|\le 384 h L/D.
\qquad (6)
```

## Why adaptivity costs no order information

Fix all tie breaks and the original word witnesses in advance. At each node the current family of words determines whether any bit is free, and, if so, the bit, block, band and refinement. The node asks for the intersection of its new crossing set with the matching. An edge queried earlier can never be a new crossing, whether the answer was positive or negative. Given the **unordered union** of positive answers one can therefore simulate the tree from the root, intersecting with the current query set, restricting the family of words and continuing. The process must terminate and a terminal family contains a single word. In particular every record decodes exactly one word. There is no running-time claim.

Use the [binomial count](distance.md#counting) on (4) and (6). We obtain

```math
m\le m/8+m/16+384 h L(\log_2 X)/D .
```

This proves (2) and hence (3). The method prices used crossings at every refinement, even if they change with the choices in other groups.
