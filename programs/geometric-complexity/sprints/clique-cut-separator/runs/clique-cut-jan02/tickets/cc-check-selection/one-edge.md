# A direct one-edge proof with two-mask inputs

**First claim confirmed.** This is a separate proof for the stated existential choice of mass. It uses one signed combination of private lifts per block. The [pinned proof](https://github.com/amcnamara/research-complexity/blob/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected/edge.md) uses the earlier multi-block comparison after averaging two-mask inputs. The proof here bypasses its face construction. Both use the [earlier order count](https://github.com/amcnamara/research-complexity/blob/40d790857fd93590e367000b2fee15cab73212bc/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling/order.md#an-order-count).

## A common mass and a forbidden test

Use the raw grid at $`r\ge3`$. For a signed measure on $r$-subsets, use $Y$ for the linear array of pair masses and $u$ for the prescribed affine vector. Total mass equals $`\sum_e Y_e/\binom r2`$ and singleton mass at a label equals its incident sum divided by $`r-1`$. Thus a unit atom $X$ contributes to the unnormalized cut loss on $S$ the number

```math
g(|S\cap X|),\qquad g(j)=1-j+\binom j2.
```

The tight masks are exactly the one-hit and two-hit masks. For every $r$-set $S$ they number

```math
T=r\binom{2r}{r-1}+\binom r2\binom{2r}{r-2}.
```

Set $`K=T+1`$ and $`M_r=KT-1`$. This is positive and below $`2^w`$, since $`T\lt 2^{3r}`$ and $`w\ge\binom{3r}{2}\gt6r`$.

Partition the labels into $`p=r-2`$ data labels, $r$ ordered markers and $`r+2`$ ordered fillers. For subsets $x,y$ of the data labels, extend $x$ to a cut $S$ of size $r$ by the first markers, and $y$ to a mask $A$ of size $r$ by the first fillers. There is a fixed marker $o$ in all these cuts. For every disjoint pair take

```math
Q=K\sum_{X\ \mathrm{tight}}\delta_X-\delta_A .
```

This has mass $`M_r`$ and loss $`-1`$ on $S$. Every edge occurs in some tight mask and is omitted by some tight mask. For inclusion use both endpoints, adjoin a marker of the cut if necessary, and fill from the complement. For omission one hit and enough complement labels suffice. Hence every pair reading is between one and $`M_r-1`$. Use the positive field alone for these integers. These are forbidden binary points. Propose the **same** $`u(Q)`$ in all blocks, which the soundness requirement allows us to test even though $Q$ is signed.

## One signed combination per block

Fix an observed edge $e$. A block with no observed field can be treated as observing any one edge and ignoring it. Classify the tight masks by whether they agree with $A$ on the presence of $e$. Write $R$ for the agreeing class and $C$ for the other, $`n=|R|`$, $`m=|C|`$, and set

```math
a=Kn-1,\qquad b=Km.
```

These are positive with sum $`M_r`$. For a fixed physical edge, there are at most six types indexed by $`|e\cap S|`$ and $`\mathbf 1[e\subseteq A]`$. The two class sizes depend only on the type by permutation symmetry. The observed pattern is fixed within the type since the reading is $a$ or $b$, encoded without cancellations.

Choose a partner $`B\in C`$ fixed by that type and edge. If $`e\subseteq A`$, take $o$ and fill by fillers avoiding $e$. Otherwise include both endpoints of $e$, add $o$ only if neither hits $S$, and fill from unused fillers. In both cases the partner is tight. For any mask $X$ agreeing with $A$ on the edge and any mask $Z$ of the opposite bit use the column

```math
L_{XZ}=a\delta_X+b\delta_Z .
```

Its pair array is integral, has the prescribed observed pattern and is required. It forces this exact measure. In fact any positive mask of another representation must be a clique in the union of the two clique graphs, by zeros of the pair array. If it contains a label outside $X$, all its edges from that label belong to the clique on $Z$, forcing the entire mask to equal $Z$. Otherwise it equals $X$. Total mass and the observed edge force the weights. This is also a consequence of classical neighborliness, as summarized in [Maksimenko, abstract](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper).

At the fixed pattern choose a private lift of each such column with its forced shared vector **once**, before varying the row. In particular the lifts with partner $B$ depend only on the type and first mask. The following identity of full signed measures is the main point.

```math
a\sum_{X\in R,\,Z\in C}L_{XZ}
+m\sum_{X\in R}L_{XB}-nm L_{AB}
=nma\, Q .                                                     \qquad (1)
```

Each $`X\in R`$ has coefficient $`am(a+1)=nmaK`$. Each $`Z\in C`$ gets $`anb=nmaK`$, with the two extra terms at $B$ cancelling. The coefficient at $A$ is $`-nma`$. The signed coefficients on the left sum to $`nma\gt0`$. Divide by that sum and take exactly the same combination of the lifted columns, including their private variables. This gives the desired pair array and affine common vector. Every affine equation remains satisfied. No correctness assumption on an intermediate fractional input is being used.

If this block rejects, one physical inequality has negative slack on the combination. Write $`h(X,Z)\ge0`$ for its slack at a chosen column. For every $`X\in R`$,

```math
nm\,h(A,B)
\gt a\sum_{X'\in R,\,Z\in C}h(X',Z)+m\sum_{X'\in R}h(X',B)
\ge(a+m)h(X,B)\ge nm\,h(X,B),
```

since $`K\ge m`$ and $`m\ge1`$. So one score ranks $A$ strictly above all of $R$. Give every data column whose completed mask agrees with $A$ on $e$ its score against $B$, and all opposite-bit columns score $`-1`$. Every column meeting $x$ once now loses to $y$. This ranking is fixed for the entire type, even though the family of tight masks used to prove the comparison varies with the row.

## Counting the rankings

For a fixed descending ordering on the $`2^p`$ columns, each row can only charge disjoint pairs in its prefix preceding the first one-hit column. Split the order into consecutive blocks of $`2^{\lfloor p/2\rfloor}`$ columns. Each whole block and the rows whose prefixes include it have no one-hit pair. Such a rectangle contains at most $`2^p`$ disjoint pairs by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3).

For the last fact, in a family of disjoint pairs with all one-hit crossings excluded, project away one coordinate separately on pairs with the row bit zero and on pairs with the column bit zero. Each projected family still excludes one-hit crossings. A fixed projection can have only the lifts $`00,01,10`$. The last two cannot coexist since they cross at exactly one position. Two lifts therefore contribute to both projected families, and one lift to at least one. Induction gives the bound.

The partial block costs at most one block length per row. One order thus charges at most $`3\cdot2^{3p/2}`$ pairs including rows with no competitor. There are at most six orders per inequality. Equation-only blocks cannot reject the proposed lift. If every forbidden input fails at every common vector, the $`3^p`$ disjoint pairs must all be charged, giving

```math
18\sum_j s_j\ \ge\ (3/2^{3/2})^{r-2}.
```

The count concerns the proposed common vector for each pair. Even if some input arrays coincide, soundness applies at each such vector. Unbounded fibers and arbitrary precision do not affect (1).

## Why the mass quantifier matters

This is one mass chosen for all blocks, independent of the proposed separator. A bound for **every** mass would fail. At mass one a polynomial system can require $`0\le M\le1`$ for the decoded total mass $M$ and $`0\le Y_{ij}\le H_i\le M`$ for all ordered distinct labels, with $`H_i`$ the decoded singleton masses. Every nonzero integral accepted array must have $`M=1`$, every incident label has $`H_i=1`$, and their sum is $r$. Thus all pairs of those $r$ labels occur and the array is genuine. Zero and all required inputs at mass one pass. This uses no raw observation and a constant common vector.

## Verification

[OneEdge.lean](OneEdge.lean) checks two-clique support, the affine coordinate identity (1), positivity, free equations and extraction of a common ordering. The partner choice, interpretation of the lifted coordinates and prefix count are hand arguments. [one_edge.py](one_edge.py) checks 3,537 disjoint pair and edge cases at $`r=3,4,5`$, including the fixed partner, affine constant, an extra mask statistic and all one-hit competitors. Exhaustive order counts at these three data sizes give maxima 3, 8 and 20. The finite checks show the mechanism, without extrapolating a lower bound from small sizes.
