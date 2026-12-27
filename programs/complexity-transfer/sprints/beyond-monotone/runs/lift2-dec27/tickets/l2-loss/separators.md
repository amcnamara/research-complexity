# Changing the source still costs a factor of girth up to a logarithm

**Candidate for the gadget obligation.** Use the [full odd-charge tasks and separate maps](crossing.md), allowing **any connected simple source** $G$ of maximum degree $d$, with $t$ vertices and $`M\ge3`$ addresses. Fix $`d,M,\lambda`$. Keep both small target gadgets, arbitrary host degree, arbitrary Alice map, arbitrary nonlinear functions of the indicated tables for Bob, and the same fixed lists of length at most $`\lambda`$. Write $N$ for host order, $g$ for a girth lower bound and keep $`B_e,S_h,C_w,K,A`$ as there. In particular $K$ counts incidences of source tables in host pairs, and $A$ counts distinct ordered pairs of source vertices co-occurring at a host star, including decoder lists. Put

```math
L=\min(g,\lfloor\log_2(N+1)\rfloor),\qquad
R=(N+K)\frac{\log_2(2+L)}{L}.
```

If $`A\le C N(2+L)^p`$ for fixed $`C,p\ge0`$, then

```math
\mathrm{tw}(G)=O(R),\qquad
\log_2 S(G,M)=O(R), \qquad (5)
```

where $S$ is the minimum number of physical vertices of a binary covering rectangle DAG for the source. Constants can depend on all fixed parameters. The first bound holds uniformly in $`M\ge3`$. The second uses a fixed alphabet. The one outside graph theorem used for (5) is specified below.

On bounded-degree hosts with at most a fixed number of tables per pair, $K,A=O(N)$. Thus for growing girth this **rules out importing a linear exponent from any such source by the size comparison**. On logarithmic-girth hosts the ceiling is $`O(N\log\log N/\log N)`$. The same conclusion holds with constant average table count and the indicated co-occurrence bound. Even under that co-occurrence bound alone, importing a linear exponent requires $`K=\Omega(NL/\log(2+L))`$ when $L$ grows. These are limits on the source certificate. The actual host minimum could be exponentially larger.

## A dispersed step with controlled congestion

Let $U$ have $u$ vertices, edge expansion at least $`\eta\gt0`$, and let $`2\le q=2^J\le u/2`$. There is one distribution of a simple path out of each vertex, allowing an empty path, with these properties.

* The endpoint matrix $P$ is doubly stochastic with entries at most $1/q$.
* Sending one unit from **each** vertex this way gives expected load at most $`D=O(J/\eta)`$ on each undirected edge.

An ordinary random walk can cost the inverse **square** of expansion in the mixing estimate. Linear dependence here is useful because the cut ratio we test can vanish. We include the argument. The metric ingredient is the strong local embedding idea of [*Local Embeddings of Metric Spaces*, Definition 1 and Theorem 2](https://www.cs.bgu.ac.il/~neimano/local29.pdf#page=3). The use of distance to random subsets goes back to Bourgain. No priority is claimed for the metric or routing statement.

Give edges arbitrary nonnegative lengths $`l_e`$ and use shortest-path distances $`\delta`$, possibly zero between distinct points. Write $`r_j(v)`$ for distance to the $`2^j`$-th nearest vertex, including $v$ itself. In particular $`r_0=0`$. We first prove

```math
\sum_v r_J(v)\le O(J/\eta)\sum_e l_e . \qquad (6)
```

For $`1\le j\le J`$ choose each vertex independently with probability $`2^{-j}`$ and let $`f_j`$ measure distance to this random subset, using the zero function if empty. For an ordered pair $a,b$, put $`s_j(v)=\min(r_j(v),\delta(a,b)/3)`$ for $v=a,b$. If $`s_j(a)\gt s_{j-1}(b)`$ then the open ball about $a$ of the former radius has fewer than $`2^j`$ vertices, while the closed ball about $b$ of the latter radius contains at least $`2^{j-1}`$. Indeed the latter radius was not truncated. These balls are disjoint. The event that the subset misses the former and meets the latter has probability at least $`c=(1-e^{-1/2})/4`$, so

```math
\mathbb E|f_j(a)-f_j(b)|\ge c(s_j(a)-s_{j-1}(b)).
```

This also holds when the right side is nonpositive. Average with the reverse bound and telescope over $j$ to get at least $`c(s_J(a)+s_J(b))/2`$ in the sum of expectations. For each $a$, at least $u/2$ choices of $b$ satisfy $`\delta(a,b)\ge r_J(a)`$, giving $`s_J(a)\ge r_J(a)/3`$.

Conversely, for any real 1-Lipschitz $f$ its ordered-pair sum of absolute differences is at most $`(2u/\eta)\sum_e l_e`$. Integrate over level cuts. At each threshold a cut of size $h$ on the smaller shore separates at most $2uh$ ordered pairs and crosses at least $`\eta h`$ edges. Each edge contributes over a length at most $`l_e`$. Applying this to each $`f_j`$ proves (6), including ties and zero lengths.

Consider vertices in order of nondecreasing $`r_J`$. Select $v$ as a center if it is farther than $`4r_J(v)`$ from **every** earlier center. Assign each vertex to its nearest selected center with fixed tie order. Its distance is at most $`4r_J(v)`$. Distinct centers are separated by more than four times the larger of their radii. Thus every center keeps its entire closed ball of radius $`r_J`$ and every part has size at least $q$. Shuffle uniformly inside each part, routing ordered pairs by simple shortest paths. This is doubly stochastic, with entries at most $1/q$. Its length cost is at most $`8\sum_v r_J(v)`$ by the triangle inequality and the two uniform marginals.

Now apply finite minimax. The length player chooses an edge, so mixed strategies are lengths summing to one. The other player chooses a partition with sizes at least $q$ and one simple path per ordered pair inside each part, using the uniform shuffle just described. The payoff is load on the chosen edge. By (6) against every length mixture there is a pure response of cost $`O(J/\eta)`$. Thus one mixture of responses bounds every edge load by $D$ simultaneously. It retains the endpoint conditions by convexity. This proves the step lemma.

## All subgraphs admit small balanced separations

Every source vertex can be the only defect. Since the host always has a defect, this gives $`t\le\lambda N`$. For bounded $L$ take a separation using all vertices, so assume $L$ sufficiently large. Consider any subgraph $F$ of $G$ of order $w$. If $`w\le R`$, again use all its vertices. Otherwise let $b$ be the minimum number of edges crossing a cut of $F$ with both shores of size at least $w/3$. We show $b=O(R)$. We may take $`b\gt R`$ and put $`\beta=b/w`$.

Delete from $F$ all edges $e$ with $`|B_e|\ge L`$. There are at most $`K/L\lt b/4`$ for large $L$. While possible discard a shore of size at most half of the current order with boundary smaller than $`\beta/4`$ times its size. At the first crossing of $w/3$ discarded vertices the discarded union has size at most $2w/3$. Its original boundary would be below $`b/4+(\beta/4)(2w/3)\lt b`$, impossible. We obtain $U$ of order $`u\gt 2w/3`$ and expansion at least $`\beta/4`$. Only its surviving edges will vary. The two sole-defect words below are on the **original connected source**, even if $F$ is disconnected.

Take a power of two $`L^{p+14}\le q\lt 2L^{p+14}`$. It is at most $u/2$ since $`u\gt 2R/3`$ and $`N\ge 2^L-1`$. The step lemma gives $`D=O(\log(2+L)/\beta)=O(L)`$ using $`w\le\lambda N`$. Start uniformly in $U$ and concatenate $2L+4$ steps indexed $`0,\ldots,2L+3`$, drawing each path independently given its start. Include the start even of an empty path. Each step starts uniformly in the marginal distribution.

Relate two vertices of $U$ if equal or if they appear in some common $`C_y`$ at a host vertex $y$. There are at most $u+A$ related ordered pairs. For any two steps whose indices differ by at least two, the probability of any related pair of visited vertices is at most

```math
\frac{(u+A)(1+dD)^2}{u q}.
```

Indeed, under unit mass per start the total mass visiting any given vertex is at most $1+dD$ by counting starts and incident edges. For the earlier step divide by $u$. Conditional on its entire path, the later step starts with mass at most $1/q$ at each point because there is at least one intervening full transition. This gives the other factor. Taking a union over step pairs costs $o(1)$, since $`1+A/u=O(L^{p+1})`$.

Write $Z$ for total traversals of source edges with multiplicity and $m$ for the number of distinct host edges in the union of $`B_e`$ over these traversals. By edge loads,

```math
\mathbb E Z\le(2L+4)dD/2,\qquad
\mathbb E m\le(2L+4)DK/u.
```

Choose a realization avoiding all forbidden pairs with both costs at most four times their bounds, by Markov and a union bound. Since each used $`B_e`$ has size below $L$, we have $`m\le LZ=O(L^3)`$. Its starting and finishing vertices $a,b'$ are distinct, and no decoder list contains both.

### Applying the ternary tests without double counting

Fix a word with sole defect $a$. Toggle the parity of traversals on each source edge to obtain a word with sole defect $b'$. For a host edge in the union, give it the index of the **first step** traversing any member of $`S_h`$, clamped to $[1,2L+1]$. All contributing step numbers at the same or incident host edges differ by at most one, because the corresponding source endpoints belong to the same host-star set. Indices therefore cannot skip. Edges at a host vertex listing $a$ can only receive contributions from steps zero and one. Edges at a host vertex listing $b'$ can only receive contributions from steps $2L+2$ and $2L+3$.

At index $2j$, $`1\le j\le L`$, **all** traversals of relevant source edges lie in steps $2j,2j+1$. These are separated from both end steps by at least two. Consequently for each differing source edge read there, no endpoint anywhere on its $`B_e`$ lists either defect. Also $`B_e`$ is a forest by girth. Use [the crossed edits](crossing.md#two-flat-words-and-a-crossed-table) to limit that host edge to at most two possible letters on rows constant on its differing coordinates. For every ternary word assign source addresses by the first step on each edge, using letter $j$ in steps $2j,2j+1$ and arbitrary addresses elsewhere. Repeated traversals never require two addresses. As in [the path construction](crossing.md#every-ternary-word-yields-a-path), the switching difference contains a simple path from index one to $2L+1$ respecting the tests, by odd parity at the two disjoint classes of possible defects.

The [physical edge lemma](crossing.md#counting-the-physical-edges) applies with girth lower bound $L$ and at most $`2m\le 2^{\lfloor\sqrt L\rfloor}`$ available endpoints on either side. Thus

```math
L^2\le 2^{37}m\le O(LDK/u)
 \le O\!\left(\frac{L K\log(2+L)}{b}\right).
```

This proves $`b=O(K\log(2+L)/L)`$ in the case $`b\gt R`$, finishing the middle-cut estimate. A cut of size $b$ gives a balanced separation of order at most $b$ by adding all crossing endpoints of the first shore to the second. Hence **every** subgraph has a balanced separation of order $O(R)$. By [Dvořák and Norin, Theorem 1](https://arxiv.org/pdf/1408.3869v2#page=2), treewidth is at most fifteen times this uniform bound. This proves the first part of (5).

## The source itself has a small shared DAG

Here is the [tree decomposition descent](https://github.com/amcnamara/research-complexity/blob/47ee422b08686f3ae55820d3e2f07ce96348306b/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component/upper.md) with arbitrary degree bound $d$ and $M$ addresses. For treewidth $k$, the following coarse count suffices.

```math
S(G,M)\le (3t-2)M^{d(k+1)} .
```

Root a decomposition and give each vertex one leaf attached to a bag containing it. Resolve multiple children by binary trees of copies of the bag, trim to the labelled leaves and suppress one-child nodes. At every binary split with children $X,Y$ viewed as sets of descendant leaves, all edges joining distinct parts among $X,Y$ and the outside touch the splitting bag. Indeed take a bag covering the edge. The path to that bag from at least one endpoint's attached leaf passes through the split. Connectedness of the bags containing that endpoint gives the claim. Hence at most $d(k+1)$ edges join different parts.

At a node $Z$ use one state for each Alice assignment on the boundary edges leaving $Z$. Require that assignment on Alice's side, and on Bob's side require that the sum modulo two of its selected boundary values and the public charges in $Z$ be one. This is a rectangle with odd defect count in $Z$. The root is full. A singleton state gives a correct sink. At an internal state learn Alice's addresses on edges joining $X$ and $Y$ by a binary tree. Bob now knows which child has odd defect count, so its state covers that pair. Use both child states directly as successors, forgetting all other information. Reuse is valid even across enlarged rectangles.

With $h$ old boundary edges and $i$ newly exposed edges, there are $`M^h`$ states, each needing at most $`2M^i-1`$ internal nodes including the binary choice of child. Here $`h+i\le d(k+1)`$. There are $t-1$ splits and $t$ leaves with at most $`M^d`$ states each, giving the count, also valid at $t=1$. Since $`\log t=O(R)`$ this proves (5).

For comparison, a pullback of a host DAG costs a factor of at most $`2^{1+d\lambda(\lceil\log_2 M\rceil+1)}`$ for the list checks, or exactly one for a single fixed answer. Every sink is expanded once. Thus (5) caps the lower bound obtainable from the **unrestricted source minimum** by this inequality. It gives no bound on proofs exploiting extra structure of the pulled-back DAGs. It also does not cover arbitrary Bob maps, growing lists, or a different source problem. The walk, metric argument, use of the treewidth theorem and DAG count are hand deductions pending independent review.
