# Scattered exclusions and swaps inside one graph

**WIDTH · sharing · candidate.** Fix $`c\gt0`$ and $`0\lt\delta\lt1/2`$. In the [balanced image test](entropy.md) suppose a predicate forbids all edges in a mask, an arbitrary subset of the row-column array. A permutation passes if it avoids the mask. Let the library have at most $`k^c`$ predicates. Each mask may use **all** rows and columns, with degree at most $`k^{1/2-\delta}`$ on both sides.

Consider lists that can be ordered so that the part of each mask already covered by earlier masks is covered by at most $`\lfloor(\log_2 k)^{1/4}\rfloor`$ of those earlier masks. This includes disjoint masks, lists with few intersections per mask in a suitable order, and arbitrarily many overlaps that are already accounted for by a few earlier tests. No limit is placed on the number of lists. Choosing them independently for every positive and using all perfect matching implications, the worst list needed still has length

```math
 \Omega_{c,\delta}(k\log_2\log_2 k/\log_2 k).
 \qquad (1)
```

This addresses a different case from [arbitrary overlapping rectangles](rectangles.md). In particular there is no required product structure on the excluded pairs. A more general obstruction below concerns even signed real combinations of masks, or the error of approximating a graph by such combinations. It does **not** exclude all unions of masks or arbitrary predicate libraries.

## Many exchanges survive in a graph of low description cost

Let $`\pi`$ be uniform. Fix a family of at most $`2^{Ck}`$ bipartite graphs on the array, $`0\le C=O(\log\log k)`$. Write $`L=\log_2 k`$ and set

```math
 \epsilon=2^{-4(C+2)},\qquad
 \lambda=\epsilon^4/128,\qquad \tau=\lambda/64 .
```

Except with probability at most $`2^{-k}`$ for large $k$, **every** graph $A$ in this family containing $`\pi`$ admits at least $`\tau k^2`$ unordered swaps of $`\pi`$. That is, at least that many pairs $`i\ne j`$ have both $`(i,\pi(j))`$ and $`(j,\pi(i))`$ in $A$. These swaps need only stay in the graph. If it relaxes arbitrary predicates, the swaps need not themselves pass those predicates.

To prove this, make an auxiliary graph on the edges of $A$, joining opposite corners of complete rectangles of two distinct rows and two distinct columns in $A$. For any set $U$ of at least $`\epsilon k^2`$ vertices, some vertex in its induced graph has degree at least $`\epsilon^4 k^2/2`$. Indeed the number of ordered rectangles allowing repeated rows and columns *entirely inside* $U$ is at least $`\epsilon^4 k^4`$. Sum squares of common-neighbour counts over ordered row pairs, applying Cauchy-Schwarz first to these counts and then to the column degrees. At most $`2k^3`$ rectangles have repetitions. Each remaining ordered rectangle gives a distinct ordered adjacent pair of opposite corners. Divide by $`|U|\le k^2`$ and use $`\epsilon^{-1}=L^{O(1)}`$.

Suppose the $k$ edges of $`\pi`$ induce fewer than $`\tau k^2`$ adjacencies. Discard those of induced degree greater than $`\lambda k`$, fewer than $`k/32`$ of them. Call the rest $P$. Start with $`U=A`$ and run the following deterministic procedure with membership queries to $P$.

1. While $`|U|\ge\epsilon k^2`$, take the first maximum-degree vertex in the auxiliary graph on $U$ in a fixed order.
2. If it belongs to $P$, record it and remove it and its current neighbours. Otherwise just remove the vertex.

There are at most $`2\epsilon^{-4}`$ records. Each recorded step removes at most $`\lambda k+1`$ members of $P$. At termination at least $`k/2`$ permutation edges remain in $U$. The recorded vertices alone let one reconstruct $U$ by replay, since they are exactly the yes answers. Thus there are at most $`2^{O(\epsilon^{-4}\log k)}`$ possible residual sets per graph.

For a fixed residual set, the probability of at least $`k/2`$ matches there is at most $`(4e\epsilon)^{k/2}`$ by choosing the edges and using the reciprocal falling factorial, as in [the area estimate](entropy.md#from-all-pairs-to-actual-matches). Multiply by the number of residual sets and $`2^{Ck}`$. Since $`\log_2(4e)\lt4`$ and $`\epsilon^{-4}\log k=o(k)`$, this proves the claim.

## A signed count that can see unused edges

Take $X$ uniform among the half-sets independently of $`\pi`$, set $`Z=\pi X`$ and let $`x_i`$ be $1$ on $X$ and $`-1`$ elsewhere. For real arrays define

```math
 T(B,D)=\sum_{i\ne j} x_i x_j B_{i,\pi(j)}D_{j,\pi(i)} .
```

This is symmetric and bilinear. Its absolute value is at most $`\lVert B\rVert_F\lVert D\rVert_F`$ by Cauchy-Schwarz for the Frobenius norms. If $A$ is a graph as above containing $`\pi`$ and **all** its perfect matchings take $X$ to $Z$, both edges for a swap can be present only when $`x_i=x_j`$. Therefore, simultaneously for all such graphs,

```math
 T(A,A)\ge 2\tau k^2 .
 \qquad (2)
```

A single permitted edge need not have the desired colour. This is why using one copy of $A$ in an ordinary signed sum would not suffice.

## Pairs of sparse masks after a random permutation

Fix any dictionary of at most $`2^{b L^{5/4}}`$ masks for constant $b$, each of area at most $`a kL`$ for constant $a$ and degree at most $`d=k^{1/2-\delta}`$ on both sides. Let $J$ be the all-ones array. With probability tending to one, for all dictionary members $`B,D`$ simultaneously,

```math
 \begin{aligned}
 |T(J,J)| &= k,\\[0pt]
 |T(B,J)| &\le O_{a,b,\delta}(k^{1-\delta} L^{5/8}),\\[0pt]
 |T(B,D)| &\le O_{a,b,\delta}(L^{15/8}).
 \end{aligned}
 \qquad (3)
```

The first line follows from balance. To prove the other two, regard each ordered summand with nonzero coefficient as a directed edge on the $k$ row indices. Opposite directions may both occur. Ignore loops throughout.

For the last line first expose only $`\pi`$. The out-degree at $i$ in the directed graph for $`B,D`$ is bounded by the number of indices in column $`\pi(i)`$ of $D$ whose images lie in row $i$ of $B$. Conditional on $`\pi(i)`$ and omitting $i$, there are at most $d$ candidates and at most $d$ target columns. For $`r=O(L^{1/4})`$ the chance of at least $r$ successes is at most

```math
 \binom{\lfloor d\rfloor}{r}(2d/k)^r
 \le (2k^{-2\delta})^r.
```

The in-degree bound interchanges the two masks. Taking $`r=\lceil c_1 L^{1/4}\rceil`$ with a sufficiently large fixed $`c_1`$ gives maximum undirected degree counting repetitions $`O(L^{1/4})`$ simultaneously over all pairs and vertices, by a union bound.

No matching of vertex-disjoint directed edges in any of these graphs has more than $`O(L^2)`$ edges, with probability tending to one. Indeed, for $`m=\lceil c_2 L^2\rceil`$ the probability of one such matching for a fixed pair is bounded by

```math
 \frac{(|B|\,|D|)^m}{m!\,(k)_{2m}}
 \ \le\ \left(\frac{4e a^2 L^2}{m}\right)^m .
```

Here $`(k)_s=k(k-1)\cdots(k-s+1)`$ and the sizes count ones. To specify an ordered edge $`i\to j`$ choose a cell in $B$ and one in $D$. These specify the two rows and the two required images in reverse order. Ignore choices with repeated rows or columns. Each matching was counted in $`m!`$ orders. For sufficiently large $`c_2`$ the displayed probability beats the size of the dictionary squared.

Fix $`\pi`$ satisfying both conclusions. Greedy edge colouring splits each multigraph of maximum degree $`\Delta`$ into at most $`2\Delta`$ matchings, since at most $`2(\Delta-1)`$ previous edges conflict with the next one. On a matching of size $u$ the products $`x_i x_j`$ would be independent fair signs before conditioning on balance. Their sum has two-sided tail at most $`2\exp(-t^2/(2u))`$ at threshold $t$ by the exponential moment bound. Balancing costs a factor at most $`k+1`$. With a large enough constant, the bound $`O(\sqrt u L^{5/8})`$ thus holds simultaneously for all these nonempty matchings, even after a union bound over pairs and colours. This yields $`O(L^{1/4} L L^{5/8})`$ in the last line of (3). For $`B,J`$ use at most $`4d`$ matchings, each of size at most $k$, and the same sign bound. This proves all of (3).

## Consequence for signed descriptions

Combining (2) and (3) gives a useful statement even for a **different** library of arbitrary predicates. Fix any family of at most $`2^{Ck}`$ graph descriptions as above, and independently of the draw fix any dictionary as in (3). Consider a graph from the family containing $`\pi`$ whose perfect matchings all take $X$ to $Z$. For *any* real coefficients set

```math
 R=J-\sum_B w_B B,\qquad u=\sum_B |w_B|,\qquad r=\lVert A-R\rVert_F .
```

With probability tending to one, simultaneously for all such choices,

```math
 2\tau k^2
 \ \le\ r(2k+r)+k+O_{a,b,\delta}\left(u k^{1-\delta}L^{5/8}+u^2 L^{15/8}\right).
 \qquad (4)
```

In fact $`|T(A,A)-T(R,R)|\le r(\lVert A\rVert_F+\lVert R\rVert_F)\le r(2k+r)`$, and bilinearity gives the other terms. There is no union bound over coefficient vectors. At constant $C$ and $`r=o(k)`$ this forces $`u=\Omega(k/L^{15/16})`$. For instance, in any putative polynomial library with $`O(k/L)`$ tests per list, associate a graph to each successful list and datum by any fixed rule. It must contain all edges of all permutations compatible with the list and have only sound perfect matchings. There are only $`2^{O(k)}`$ such graphs. Even if allowed to choose the best such relaxation for approximation in advance for each list and datum, (4) applies. For a binary approximation, $`r=o(k)`$ allows errors on $`o(k^2)`$ positions. The bound measures coefficients in a prescribed sparse dictionary. A single arbitrary predicate need have no inexpensive expansion in that dictionary.

## Applying the estimate to ordered overlaps

For any fixed mask $M$, a random permutation avoids it with probability at most $`\exp(-|M|/(2k))`$. Here is a direct entropy proof using natural logarithms. If avoiding permutations exist, take one uniformly and expose it in independent uniform row order. At a step with $n$ columns left let $f$ be the number of forbidden columns still present in that row. The conditional entropy is bounded on average by the expectation of $`\ln(n-f)\le\ln n-f/k`$. For any fixed avoiding permutation, each forbidden cell has its column still present when its row is exposed with probability $`1/2`$ over the order, since that column is assigned to a different row. Summing the entropy inequalities gives the claimed probability by comparison with $`\ln(k!)`$. Thus with probability tending to one, **all** passing masks in the polynomial library have area at most $`a kL`$ for $`a=2(c+5)`$.

Build a fixed dictionary out of the library masks this small by taking each minus the union of any at most $`\lfloor L^{1/4}\rfloor`$ others. It satisfies (3) for some constant $b$ since subtraction never increases degree or area. For a list in the specified order its union is the **disjoint** sum of the newly covered portions. Each portion is a dictionary member by the overlap hypothesis. Thus its graph of permitted pairs is an exact $R$ with $`u\le p`$ for a list of length at most $p$. This graph contains all possible matchings consistent with those masks and has no other perfect matchings.

Take $`w=pL/k`$, assuming $`w\le\log_2 L`$ since otherwise (1) already holds. With $`s\le k^c`$ library members, $`s\ge1`$, we can use $`C=p\log_2(2s)/k\le(c+1)w`$ for the graphs by padding lists. If all positives have such lists, on a draw meeting the simultaneous estimates equation (4) gives

```math
 2^{-16(c+1)w-44}
 \ \le\ 2\tau
 \ \le\ O_{c,\delta}\left((1+w)^2 L^{-1/8}\right).
```

Here $`2\tau=2^{-16 C-44}`$ and the linear term after division by $`k^2`$ is $`O(w k^{-\delta}L^{-3/8})`$. Taking logs proves (1). Allowing a list chosen separately for each positive was essential throughout.

For arbitrary overlapping masks, replacing their union by their sum changes the quadratic count. For example, even repeating just one forbidden edge twice gives it value $`-1`$ in $J$ minus the sum, instead of zero. The argument requires a bound on the cost of correcting the overlaps, or on the error in (4). The ordered hypothesis supplies one sufficient bound. It is absent from the original question.
