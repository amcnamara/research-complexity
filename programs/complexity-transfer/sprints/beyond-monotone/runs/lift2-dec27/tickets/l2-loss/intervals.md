# Full girth cost when the same pairs are reused

Here is a sharpening of [the crossed-table bound](crossing.md). It applies to both gadgets, including inner product with widely separated tables, and arbitrary host degree. It counts **distinct pairs in the source** after a small deletion. Multiplicities and decoder lists disappear from this parameter.

Let the source be simple with $t$ vertices, maximum degree $D$ and edge expansion at least $`\rho\gt0`$. Take the full model, $`M\ge3`$, arbitrary separate Alice map, nonlinear Bob pairs with supports $`S_h`$ and fixed lists of length at most $`\lambda`$. Write $`K=\sum_h |S_h|`$ as before and $`\ell=\min(g,\lfloor\log_2(t+1)\rfloor)`$ for a host girth lower bound $g$. Choose **any** set $Q$ of at most $`\rho t/32`$ source edges. For a host vertex $w$ put

```math
T_w=\bigcup_{h\ni w}\{\text{endpoints of edges in }S_h\setminus Q\},
\qquad
A_*=\left|\bigcup_w T_w\times T_w\right|.
```

For fixed $`D,\rho,\lambda`$ and sufficiently large $t$,

```math
K\log_2(2+A_*/t)=\Omega(t\ell). \qquad (7)
```

In particular, if only $O(t)$ distinct pairs remain, $`K=\Omega(t\ell)`$. Bounded average table count per host edge and bounded host degree then give $`N=\Omega(t\ell)`$. This includes pairs prescribed by any bounded-degree auxiliary graph on the source vertices, regardless of their original distances. It also allows all co-occurrences involving a small fixed set of source **edges** to be discarded by putting them in $Q$. The hypothesis pertains to the whole star, including pairs from different incident wires. It can fail for arbitrarily rewired bounded-table maps.

## Keep the walk but collapse intervals

As in [the pruning step](crossing.md#separating-the-times-in-a-walk), $`K=\Omega(t)`$ by moving defects along unused edges. Thus we may take $`\ell`$ large, $`K\lt t\ell`$, and $`F=2+A_*/t\lt 2^{\ell/4}`$. Delete $Q$ and all edges with $`|B_e|\ge\ell`$. If the latter have cardinality at least $`\rho t/32`$ we are done. Otherwise the same pruning leaves a subgraph $U$ of order $`u\gt t/2`$ and expansion at least $`\rho/4`$.

Use the stationary walk on $U$ with transition probability $1/(2D)$ along each edge and the rest on the diagonal. Its $j$-step point probabilities are at most $`1/u+\theta^j`$, where $`\theta=1-\rho^2/(64D^2)`$. Indeed subtract a median from a mean-zero vector and take the positive and negative parts separately. For either part $f$, level cuts of $`f^2`$ give $`\sum_{ab\in E(U)}|f(a)^2-f(b)^2|\ge (\rho/4)\sum_v f(v)^2`$. Apply Cauchy–Schwarz and $`\sum_{ab\in E(U)}(f(a)+f(b))^2\le 2D\sum_v f(v)^2`$. The two energies sum to at most the original energy and the two squared norms sum to at least the original squared norm. This bounds the Laplacian gap below by $`\rho^2/(32D)`$. The walk is symmetric with nonnegative spectrum by laziness, giving the stated estimate.

Choose $`a=\lceil C\log_2 F\rceil`$ and a walk of $`T=8(\ell+1)a`$ steps. Relate equal vertices and those paired in $`A_*`$. For every related pair of times $`i\lt j`$ at distance at least $a$, erase all unit intervals between them. The expected number erased is at most

```math
(T+1)(1+A_*/u)\left(T^2/u+\sum_{j\ge a} j\theta^j\right).
```

Indeed the earlier endpoint is uniform, so the probability bound at lag $j$ is $`(1+A_*/u)(1/u+\theta^j)`$. Even counting repeated erasures in the estimate suffices. The displayed expectation is at most $T/32$ for $C$ sufficiently large and then $`\ell`$ sufficiently large, since $`T=O(\ell^2)`$, $`u\gt(2^\ell-1)/2`$ and the series tail is exponentially small in $a$.

For decoder contacts use a different test. A host vertex is relevant if an incident support meets $E(U)$. Relate every pair on its list and each list member to every endpoint in its incident supports restricted to $E(U)$, in both orders. Include equality. The relation on $U$ has size $`O_\lambda(u+K)`$ since there are at most $2K$ relevant vertices and the restricted endpoint counts sum to at most $4K$. The probability of a contact involving time zero or $T$ at lag at least $T/8$ is at most

```math
O_\lambda\big((1+K/u)T(1/u+\theta^{T/8})\big)=o(1).
```

As before, the union of host edges reading traversed source edges has size $`m\le\ell T`$ and expectation at most $TK/(D u)$. Take a realization with at most $T/4$ erasures, no forbidden decoder contacts and $`m\le4TK/(D u)`$. Such a realization exists by the two expectation bounds and the contact estimate.

## Index by the remaining intervals

Let $b(i)$ count unerased unit intervals preceding time $i$. Then $b(0)=0$, $`b(T)\ge3T/4`$ and related times have $b$-values differing by less than $a$. Label each host edge in the union by the first contributing departure $i$ as in the crossed-table proof, now using the index

```math
\max\left(1,\min\left(2\ell+1,\,1+\left\lfloor\frac{b(i)-T/8}{a}\right\rfloor\right)\right).
```

Contributions on incident edges give related times, so these indices differ by at most one. A list containing the initial vertex allows contributions only before $T/8$, giving index one. A list containing the final vertex allows contributions only after $7T/8$, where $`b(i)\ge5T/8`$, giving index $`2\ell+1`$. The two types cannot coincide at a relevant vertex.

For even index $2j$ every contribution, including the first on each of its source edges, has

```math
T/8+(2j-1)a\ \le\ b(i)\ \lt\ T/8+(2j+1)a.
```

These intervals are disjoint and fall strictly between $T/8$ and $5T/8$. Thus the actual times are separated from the endpoints by at least $T/8$. At every host edge reading one of these contributing source edges, neither incident list can contain an endpoint of the walk. Use the same ternary word assignment by first departure, with these new intervals. The crossed-table lemma applies at every test.

An irrelevant vertex cannot be defective on either flat word. Keeping all outside data and the row fixed, one could move that word's sole defect throughout $U$ without changing the incident host bits, forcing its list to contain all $u$ vertices. Hence ignoring decoder coincidences at irrelevant vertices loses no defects. Odd parity again yields the required switching paths. Since $`2m\le2\ell T\le2^{\lfloor\sqrt\ell\rfloor}`$ for large $`\ell`$, the [edge count](crossing.md#counting-the-physical-edges) gives $`\ell^2\le2^{37}m=O(\ell a K/t)`$. This proves (7).

**Limit of a different test.** Trying several random rows that switch on a common path does not immediately prove the full bound without the pair hypothesis. The [shared-table example](projection.md#failure-of-a-broader-counting-step) permits every one of many private labels to override the same common label. Even conditional on the common address hit in each of $r$ independent rows, the probability some private label overrides it in all rows is $`1-(1-3^{-r})^s`$ for $s$ private labels. Controlling this uniformly on a long path requires growing $r$. A count depending only on a shorter interval of walk times still needs to explain how to ignore untraversed labels in nonlinear evaluations and how to determine the continuation when both choices can involve unseen data. I have no such uniform argument. This limitation leaves (7) and the separate [subcubic two-address bound](projection.md) intact.
