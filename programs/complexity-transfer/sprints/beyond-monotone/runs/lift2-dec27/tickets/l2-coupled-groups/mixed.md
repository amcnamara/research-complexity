# Switching projections on the row side

A **single comparison** as in [the selector test](selector.md#the-first-loss) can be challenged even if each positive row chooses its projection independently, all negative columns can go anywhere on the host, and each input position can offer a fixed list of answers. In this result only the positive rows must be **in** the indicated cubes. The cubes can overlap in any way. In particular there is no need to identify the projection from its input or to assume that private maps or decoders have small circuits.

## Statement

Use a monotone integer statistic $T$ on the host cube and parameters $`W_0,L,r`$ with $`W_0\lt rL`$, $`L,r\ge1`$. Put $`J=\min\{r-1,\lfloor T/L\rfloor\}`$. A cube here fixes any subset of coordinates and leaves the others free. Let $`\mathcal Q`$ be a family of $`N\ge1`$ cubes, on each of which $T$ equals the number of free ones plus a cube-dependent constant, and is at most $`W_0`$. This includes every group image by (1) since each source port goes to one distinct host position.

Consider any connected simple binary search source of order $t$ and maximum degree $D$, any odd charge, and the **full** independent address and table product. Use arbitrary maps $A(x)$ of rows into the host positive set inside $`\bigcup\mathcal Q`$ and $B(y)$ of columns into the host negative set. At every host position there is a fixed list of at most $`\ell\ge1`$ source vertices. Whenever $`A_p(x)=1`$ and $`B_p(y)=0`$, some vertex on the list must be defective for this pair. This includes an ordinary wire substitution with one label per position. Promised signs ensure that some directed difference exists on every pair. If

```math
 \max_y J(B(y))\le\min_x J(A(x)),
 \qquad\text{then}\qquad
 t=O_{D,\ell}(L+\log N).                                      \qquad (5)
```

Indeed, $`O_{D,\ell}(L+\log N)`$ bounds the number of vertices even if one merely requires a directed difference per pair in place of both legal signs. Thus (5) uses no hypothesis about how expensive it is to find a defect on a list.

For polynomially many layouts, fixed degree and fixed lists, (2) gives $`t=O(\log v)`$. Even after trying different cubes at each positive input there is no such comparison on a source of log monotone cost $`\Omega(v/r)`$. One can tabulate the rows of the source or the conjunctions of one bits of their **host images**. A directed difference defeats every such term on each column, so the monotone costs are at most $`O((P+2^D t)2^{Dt/2})`$, polynomial in $v$. For the source itself the tabulation extends to its whole promise by monotonicity. Even $r$ such prices sum to a polynomial. This is a bound on separate or specified tasks. It does not give a selector of tasks from arbitrary inputs.

## Keep many distinct possible defects in one row cube

The one-vertex case is immediate, so take $`D\ge1`$. Put $`q=\ell+1`$. Pack $`d\ge \lfloor t/(Dq+1)\rfloor`$ disjoint connected vertex sets each with exactly $q$ vertices. To see this, root a spanning tree, remove the subtree at a deepest vertex with at least $q$ descendants counting itself, and keep any connected $q$ vertices of that subtree. Each removal costs at most $1+D(q-1)$ vertices. The remaining tree has fewer than $q$ vertices at termination. More precisely $`t\le(1+D(q-1))d+q-1`$. We can use this last inequality alone.

For each set $j$ choose a tree on it and a column $`y_j`$ with slopes one on that tree and zero elsewhere. Choose its effective demand to be a singleton there. This means adding to both table entries on each edge a fixed bit whose boundary is the difference of the actual charge and this singleton, possible on a spanning tree by even total. Now a path from the singleton to a chosen vertex of the set, encoded by the row bits on its tree, leaves precisely that vertex defective. Other choices on disjoint sets do not affect this column. Fix all remaining addresses to zero. This produces $`q^d`$ rows indexed by independent letters in $[q]$ with **one** possible answer per column and row.

Assign each such row to any one cube containing its image. A largest class has density at least $1/N$. Sample $q$ independent uniform rows in the whole letter product with replacement. All samples land in this class with probability at least $`N^{-q}`$. Call a coordinate complete if its letters in the samples are all distinct. The number $S$ of complete coordinates is binomial with parameters $d,p$, where $`p=q!/q^q`$. In particular

```math
 \Pr[S\le pd/2]\le 2^{pd/2}\mathbb E[2^{-S}]
 =2^{pd/2}(1-p/2)^d
 \le \exp(-(1-\ln 2)pd/2).
```

If the last bound is at least $`N^{-q}`$ then $`d=O_\ell(\log N)`$ and we are done. Otherwise fix samples in that one cube with $`s\gt pd/2`$ complete coordinates. This selection is external to the circuit.

## Restore the row union except for the missing positions

Write $`A_i`$ for the $q$ sampled host words, using their sets of ones. Put $`U=\bigcup_i A_i`$. For each complete coordinate $j$ set

```math
 D_j=U\setminus B(y_j),\qquad K=\bigcup_j D_j,\qquad R_i=U\setminus A_i .
```

Every $`D_j`$ is nonempty. If a position in $`D_j`$ belonged to all $`A_i`$, its list would have to contain all $q$ distinct unique answers at this column, impossible. Thus $`K\subseteq\bigcup_i R_i`$. A position belongs to at most $`\ell`$ of the $`D_j`$, since a row using it would require one answer from each of those disjoint vertex sets. In particular

```math
 s\le\sum_j |D_j|\le\ell|K|,\qquad |K|\le\sum_i |R_i|.         \qquad (6)
```

The union $U$ lies in the same cube as the samples. Removing $`D_j`$ preserves every fixed one, by the missing-row property. Thus $`U\setminus D_j`$ is also in that cube and lies below $`B(y_j)`$. It need not be a supplied image. By monotonicity and (4),

```math
 |R_i|-|D_j|=T(U\setminus D_j)-T(A_i)\le L-1
 \quad\text{for every }i,j .                                   \qquad (7)
```

This use of the cube is why even a column at a saturated score outside all the layouts is allowed. Sum (7) and use (6) to obtain $`s|K|\le q(\ell|K|+s(L-1))`$. As $`s\le\ell|K|`$ and $`|K|\gt0`$, we have $`s\le q\ell L`$. This finishes (5).

[Misses.lean](Misses.lean) checks the exclusion of a common one by distinct answers, the double count from the pointwise incidence hypotheses and the bin comparison including saturation. The packing, path choices, cube hypothesis and sampling argument are by hand.

## Boundary of the inference

The [earlier list bound](https://github.com/amcnamara/research-complexity/blob/671aa12fd69a6f01f092dc7b6f9e114830e77aae/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/lists.md) uses global Hamming weight and an unrestricted row domain. The host rank here counts connections, so its width can be smaller by order $`\log v`$ on these layouts. The retained rows need not support any nontrivial product in their cube. The proof also permits the entire family to be selected after seeing the network, provided the uniform bound $`W_0`$ holds. With a prefix of length $a$ replace $L$ by $`L2^{k-a}`$. At $`t=\Omega(g^2)`$ and $N$ polynomial, this still requires $`k-a\ge\log g-O(1)`$.

Allowing a separate layout per row with no bound on $N$, adding arbitrary positive ports outside every cube, letting each pair consult different rank thresholds, and using decoders with unbounded answer sets are different tests. None of (5)–(7) constrains a general method that uses the continuation to change the comparison.
