# A cubic ceiling when negative weights have components of size at most four

For $n\ge3$ let $C_n=2\binom n3$. Use real signed weights $y$ on tournaments without a minimum (no vertex beats all others), zero elsewhere. For each oriented triangle and each conjunction of further edge literals, require the absolute mass on the resulting subcube to be at most one. If **each tournament of negative weight** has all strongly connected components of size at most four, then

```math
\sum_x y_x \le (1+243\cdot9\cdot4) C_n .
```

There is no restriction on positive support or on the degree of refinements. The scale is sharp up to a constant by taking unit mass per oriented leading triangle with a transitive tail. Even a strict constant-factor gain is possible under this restriction. The only negative term of the [earlier twelve-label construction](../ge-order/block.md) at `1981fcd8949e85b0d3b4e19561d25d4c64607431` uses two successive three-cycles, and ordered tails create only singleton components.

## The certificate

For a cyclic triple $T$ in a tournament let an outsider be *mixed* if it beats some but not all of $T$. Every mixed outsider belongs to the component of $T$ because there are paths both ways. Write $A_i(R)$ for the indicator that vertex $i$ of $T$ beats every member of a set $R$ of outsiders, and $A_T(R)$ for the indicator that all three do. Let $E$ be the set of all outsiders. Sum the following over the cycles actually present.

```math
B=\frac13\sum_T\sum_{i\in T} A_i(E),\qquad
D=\sum_T\sum_{i,j\in T}
\mathbb E\big[(A_i(R)-A_T(R))(A_j(S)-A_T(S))\big].
```

The pair is ordered and may repeat. Choose $p$ uniformly in $[0,1]$. Independently put each outsider into red $R$, blue $S$, or neither, with probabilities $p/2,p/2,1-p$. The integrand is nonnegative and requires a mixed outsider in **each** of the two disjoint sets. This is the change from the single-subset comparison proposed in the assignment. A strong four can give one mixed outsider, but never two.

Every summand of $B$ includes the triangle indicator. Expanding each product for $D$ yields four allowed refinements with signs. The distribution is a finite mixture after integration. With $m=n-3$ outsiders and $a$ of them colored red or blue, a particular coloring has probability

```math
2^{-a}\int_0^1 p^a(1-p)^{m-a}\,dp
=\frac1{2^a(m+1)\binom ma}.
```

The equality follows by integration by parts. Thus $F=B+243D$ has total absolute coefficient sum at most the claimed bound. Before merging it uses at most $C_n(3+36\cdot3^{n-3})$ terms of degree at most $3+3(n-3)$, with rational weights of $O(n)$ bits. Expanding by colorings takes polynomial time per term. Small total real mass here does not require small support.

## Equality on permitted negative inputs

Each summand counted before division by three in $B$ is an incidence of a vertex of indegree one with a directed triangle. Such a vertex $v$ has a unique predecessor $w$ (so $w\to v$). Its triangle count equals the indegree of $w$, one for each $t\to w$, because $v\to t$. Consequently $3B$ is the sum of these predecessor indegrees over all vertices of indegree one.

Components of a tournament form a total order, with all edges forward between components. Indeed edges both ways would merge two components and a cycle in the quotient would likewise merge its vertices. The leading component has size three or four under our restriction, as a singleton would be a minimum and two vertices cannot form a nontrivial strong component. All later vertices have indegree at least three. A leading cycle gives $3B=3$. In a strong four the indegrees are $1,1,2,2$ since they sum to six and lie between one and two. Of the two vertices of indegree one, one loses to the other and that other loses to a vertex of indegree two. Again $3B=3$. Every cycle has at most one mixed outsider, so $D=0$. Thus $F=1$.

## Domination on every minimum-free tournament

Let $\delta$ be the least indegree.

**Case $\delta=1$.** Two or more vertices of indegree one give $3B\ge3$. For exactly two, they cannot each be the other's predecessor. If there is a unique such vertex $v$ with predecessor $w$, only indegree two at $w$ needs attention. Larger indegrees already suffice. Label the two predecessors of $w$ as $t,u$ with $t\to u$. Vertex $t$ loses to $v$ and has at least one further predecessor $x$ outside these four. On the cycle formed by $v,t,w$, the outsiders $u,x$ are both beaten by $v$ and beat $w,t$ respectively. Putting $u$ in red and $x$ in blue triggers the pair $v,v$ regardless of other colors. Its probability is $1/12$.

**Case $\delta\ge2$.** Choose a vertex $v$ of indegree $\delta$. Write $A$ for its predecessors and $H$ for its outneighbors. Choose $w\in A$ whose number $a$ of wins within $A$ is at least the average $(\delta-1)/2$. Let $Q$ consist of the vertices in $H$ beating $w$, and put $`b=|Q|`$. Since the indegree of $w$ is $\delta-1-a+b$, we have $b\ge a+1$ and $\delta\le 2b-1$. For every $t\in Q$ we have the cycle $v\to t\to w\to v$.

If $b\ge3$, use the pair $v,v$. Require exactly one red and one blue in $`Q\setminus\{t\}`$ and no other colors there or in $`A\setminus\{w\}`$. This suffices since both colored vertices beat $w$, and $v$ beats every outsider outside $A$. The probability per cycle is

```math
\frac{(b-1)(b-2)}4\int_0^1 p^2 (1-p)^{b+\delta-4}\,dp
=\frac{(b-1)(b-2)}{2(b+\delta-3)(b+\delta-2)(b+\delta-1)}
\ge\frac1{243 b}.
```

Here $(b-1)(b-2)\ge 2b^2/9$ and each of the last three factors is at most $3b$. Sum over the $b$ distinct cycles.

If $b=2$, then $a=1$ and $\delta\le3$. Use $v,w$ on either cycle. Put the other member of $Q$ in red and the unique member of $A$ beaten by $w$ in blue. The two outsiders are mixed. Require all other outside predecessors of $v$ or $w$ to be uncolored. Each vertex has at most two outside predecessors, one already assigned a color, so at most two more blank positions are required. The probability is at least $`\int_0^1 p^2(1-p)^2\,dp/4=1/120`$.

These cases give $F\ge1$ everywhere on the domain. Thus $y_x\le y_x F(x)$ for either sign. Sum and use the absolute column bounds. This is a majorant exact on the permitted negative support. On unrestricted inputs pointwise equality need not hold.

## Replay and boundary

[Four-label component check](four.py) enumerates one representative of each vertex orbit through six labels, colors the outsiders directly, and checks the majorant and required equality. It tests 1, 2, 8 and 44 minimum-free orbits respectively. The proof above is independent of the enumeration.

This addresses the restricted sign question in the real dual of the [Potechin–Zhang ordering model, ICALP 2024, Appendix C](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). A five-vertex regular component already defeats the vanishing argument. Both outsiders can be mixed on the same triangle. That failure alone would not establish growth.
