# The order for counting common neighbors above one degree cutoff

Fix a pair of distinct labels $i,j$ in a simple undirected graph on $v$ vertices, with $`w=v-2\ge4`$ other labels $W$. Write $x$ for the bit of the pair, $S,T$ for the two neighbor sets with the other endpoint excluded, and $`K=S\cap T`$. Let $`d_z`$ denote the full graph degree at $z$. For any fixed integer cutoff $a$, consider

```math
q_a=\sum_{z\in K}[d_z\ge a],\qquad
P_a=(x,|S|,|T|,|K|,|S\cup T|,q_a).
\qquad (1)
```

The ordinary endpoint degrees are $`|S|+x,|T|+x`$. Thus (1) and the data consisting of the bit, the two degrees, the codegree and $`q_a`$ determine one another.

**Claim.** On attainable tuples, coordinatewise comparison in (1) is exactly the existence of two graphs, one contained in the other, realizing the respective tuples at the fixed pair. In particular a real function of these data that is nondecreasing under edge additions is increasing for the order (1). This permits an arbitrary cutoff per summand. All common neighbors in one count use that summand's cutoff.

Necessity follows from monotonicity of all six entries. To see sufficiency, use primes for the larger tuple. By [the two-row placement argument](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/unions.md#the-right-order), place $`S\subseteq S'`$ and $`T\subseteq T'`$. Indeed place the old intersection inside the new one, the old exclusive classes in the corresponding new exclusive classes up to capacity, and both excesses in the remaining intersection. One overflow fits by the relevant row count and two fit by the union count. This leaves $`K\subseteq K'`$. The bit itself can only grow.

For a common neighbor the two fixed rows contribute exactly two to its degree. Thus the remaining question is about degrees in a graph on $W$ at threshold $`r=a-2`$. An old label outside $K$ need not meet any degree requirement in the old graph, even if it belongs to $K'$.

## Nested graphs attaining the threshold counts

For $`2\le r\le w-2`$ there is an increasing sequence of graphs on $W$ with exactly $`0,1,\ldots,w`$ labels of degree at least $r$, in succession. The sets of these labels are nested, so their order of appearance can be prescribed by relabelling.

Take two initially isolated vertices $p,z$. On the remaining $`m=w-2`$ vertices start with all degrees $`r-1`$, except that one may be $`r-2`$ if parity requires. Here is an explicit construction. Arrange them on a cycle. For even target degree $`r-1`$ use the corresponding nearest distances on both sides. For odd target use degree $`r-2`$ this way and add a matching at distance $`\lfloor m/2\rfloor`$. When $m$ is even use opposite pairs. When $m$ is odd that distance gives a cycle since it is coprime to $m$, so alternate around it leaving one vertex unmatched. The new distance was unused since $`r-1\le m-1`$.

There are at least $`r-1`$ vertices of degree exactly $`r-1`$. Do the following in order.

1. Join $p$ to $`r-1`$ of them successively. Each newly reached vertex qualifies, and $p$ stays below threshold.
2. Join $p$ to $z$. Only $p$ newly qualifies.
3. Join $z$ to those same $`r-1`$ vertices. At the last addition $z$ qualifies. Intermediate additions may be skipped when recording the sequence.
4. Each remaining vertex of degree $`r-1`$ can now be promoted by one edge to $p$. The possible short vertex can be promoted by edges to both $p$ and $z$.

This proves the sequence assertion. For $`r=1`$ the feasible numbers are zero and $`2,\ldots,w`$, achieved in order by the empty graph and a growing star. The missing number one is impossible since a nonisolated vertex has a nonisolated neighbor. For $`r=w-1`$ take reversed complements of that chain. The missing number is $`w-1`$, since all but one universal would make the last one universal too.

## Choosing which labels qualify

Put $`q=q_a`$ and $`q'=q'_a`$. We need nested high sets $`J\subseteq J'`$ in $W$ with feasible sizes and

```math
|J\cap K|=q,\qquad |J'\cap K'|=q'.
```

Any such pair is realized by relabelling the corresponding chain. Normally choose $J$ of size $q$ inside $K$ and extend it to size $q'$ inside $K'$. This works at interior thresholds since $`q\le q'`$. For the two exceptional thresholds the adjustments are as follows.

* If $`r=1`$ and $`q=q'=1`$, use one label of $K$ and one outside $K'$ for both sets. The outside label exists by attainability. The same choice for $J'$ works when $`q=0,q'=1`$, taking its first label anywhere in $K'$ and $J$ empty.
* If $`r=1`$ and $`q=1\lt q'`$, include one extra label outside $K$ in $J$. When $`K'\setminus K`$ is nonempty take it there, then extend to $q'$ labels in $K'$. Otherwise take it outside $K'$ and retain it in addition to the $q'$ labels inside. In this last case attainability of the first tuple gives the necessary spare label.
* If $`r=w-1`$, any tuple with $`q=w-1`$ necessarily has $`|K|=w-1`$ by attainability. For either tuple whose count is $`w-1`$, use all of $W$ as its high set. If the old tuple needs this adjustment the new count is $`w-1`$ or $w$, so the two sets are nested.

At $`r\le0`$ or $`r\ge w`$ qualification is constant and the empty graph on $W$ suffices for both tuples. This proves the claim on the full cube. The construction uses only one cutoff at a time. No general assertion about nested realization of several degree histograms follows from this chain.
