# Transferring the deletion argument to graph orientations

This is a candidate consequence of [the ordering mass argument (40)–(44)](mass.md) at `1364ef00983c603e3b6993c044db6d13605d8f88`. Two features do the work. Every marking is supported on total orders, and the error from deleting an additional mark depends on the ordered group sizes. They allow a transfer to a different set of input bits and violation columns, as well as a direct estimate for partial sources.

## A source or an induced cycle

Let $G$ be a simple undirected graph, with one input bit per edge choosing its orientation. Return a vertex with no incoming edge or a directed cycle induced by its vertices. This is total. Following incoming edges either stops or produces a directed cycle, and any chord in a shortest directed cycle would give a shorter one in one of its two directions. Charge exact real identities on **all** orientations, with both literals on each bit, the indicated violations as columns, and any further literal restrictions. Count the sum of absolute coefficients at arbitrary degree.

Suppose $G$ admits $r$ disjoint nonempty classes with a distinguished vertex in each, satisfying the following conditions.

1. Each class is connected. Each distinguished vertex has a neighbor in every other class.
2. Every remaining vertex outside the classes has a path to their union.

Then the mass of every such identity is at least
```math
2^{(\log_2 r)^2/2-O(\log r\,\log\log r)} .
\qquad (49)
```

Orient edges between classes by a tournament on $r$ labels. Inside each class fix the order by distance from its distinguished vertex, breaking ties in a fixed way, and orient from earlier to later. Orient all edges to the remainder out of the union. Inside the remainder use increasing distance from the union. These choices give every nondistinguished vertex a fixed incoming edge. The source event at a distinguished vertex pulls back to the complete source on its tournament label. Any surviving directed cycle projects, after deleting steps within a class, to a nonempty directed closed walk on the tournament and hence contains a directed cycle there. An inconsistent occurrence, including opposite directions on a repeated pair, contributes zero.

Every input literal has pulled back to a constant or one literal. Thus a nonempty subcube remains a single subcube with degree no larger. The signed functional of (40) has exactly the same peak estimate on **every directed cycle refinement**. In (43) only vanishing on total orders is used, and in (44) a surviving cycle is necessarily internal. The same holds when intersecting with a possible deleted source. Pushing the functional to the graph orientations therefore proves (49), with no factor for the number of cycles and no need to choose a different functional for each input. The projection is deterministic and polynomial in the size of the supplied graph and partition. No claim is made about finding an optimal partition or enumerating the dual efficiently.

### A polynomial formula without triangles

On $`K_{a,b}`$ with $a,b\ge1$, take $r=\min(a,b)$ matched left-right pairs, with the left vertices distinguished. Orient the matching edges from left to right. A directed cycle is induced precisely when it has length four. Write $`x_{ij}=1`$ for the edge from left vertex $i$ to right vertex $j$. The violations are

* an all-one row,
* an all-zero column,
* either alternating pattern on two rows and two columns.

There are $ab$ independent bits and $a+b+2\binom a2\binom b2$ violations. On the square the substitution sets $`x_{ii}=1`$ and $`x_{ij}=1_{\{i\to j\}}`$ off the diagonal. It proves (49) on this family although the input graph has no triangles or clique of size three. For the enumeration background, [Knuth, *Parades and Poly-Bernoulli Bijections*, §§7–8, August 2024 revision](https://cs.stanford.edu/~knuth/papers/poly-Bernoulli.pdf#page=9) treats acyclic bipartite orientations and their zero-one matrices. The coefficient comparison here is a deduction using (40).

For the square an elementary alternative is to expand the projected cycle of length four into triangles by querying one chord and splitting into its two orientations. In each orientation one of the two shorter cycles is present. This costs at most two per unit of absolute mass. It gives the same leading lower coefficient and shows why (49) in this instance should not be counted as separate evidence for (40).

### An upper construction and a failure case

For comparison there is an exact signed integer upper bound $`O(a^2b^2 2^a)`$. Complementing and transposing exchanges the two sides, so the exponential can use the smaller dimension. Let
```math
P_i(j)=\prod_{\ell=1}^j x_{i\ell},\qquad P_i(0)=1.
```
First separate the event of an all-one row by taking the earliest one. This gives $`\sum_i P_i(b)\prod_{u\lt i}(1-P_u(b))`$ and leaves the event $`\prod_i(1-P_i(b))`$.

On the latter event choose a row $i$ whose first zero occurs latest, at column $j$, breaking ties by least row. Its disjoint indicator is
```math
P_i(j-1)(1-x_{ij})
\prod_{u\lt i}(1-P_u(j-1))
\prod_{u\gt i}(1-P_u(j)).
```
Split by whether column $j$ is zero or by its first one at row $v$. A zero column is a violation. In the second case $v\ne i$ and $v$ has an earlier zero. Expand the factor for row $v$ by its first zero $\ell\lt j$, using $`1-P_v(s)=\sum_{q=1}^s P_v(q-1)(1-x_{vq})`$. The four cells on rows $i,v$ and columns $\ell,j$ now alternate. Expand the remaining factors literally. Each costs at most two terms. There are at most $ab$ choices of $i,j$, $a+1$ column outcomes and at most $b$ first zeros to expose. Every resulting consistent term is a legal refinement, with sign $+1$ or $-1$ before merging and degree at most $ab$. The argument bounds mass and support even after merging. It gives an explicit generation algorithm in time polynomial per unmerged occurrence with elementary loop overhead.

In particular bounded smaller side gives polynomial cost. At $a=1$ there are just $b+1$ terms from splitting by the first zero or accepting the all-one row. A lower bound depending on the total number of vertices alone would fail. For balanced sides there remains a gap between (49) and this upper construction.

## Partial sources on the graph ordering principle

There is a separate extension on the model of [Mikša and Nordström, JACM 2024, (5.1a)–(5.1d)](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=35). Use a graph on $n$ vertices, both ordered comparison bits per pair, all transitivity, totality and asymmetry clauses, and a requirement that each vertex have a smaller **neighbor**. Restrict the comparison bits to complementary tournament literals. Totality and asymmetry violations vanish, transitivity violations become directed triangles, and the remaining violations require a vertex to beat its neighbors. This restriction preserves unit literal cost. Their Theorem 5.3 is a Polynomial Calculus degree comparison under an expansion hypothesis. Here we charge real mass of static identities and impose a bound on missing neighbors.

Suppose each vertex has at most $`D\le n^\beta`$ nonneighbors besides itself, for fixed $0\le\beta\lt1$. Then the deletion estimate gives
```math
\log_2\sum_W |c_W|
\ge \tfrac12\left(L^2-\log_2^2(D+1)\right)-O(L\log L),
\quad L=\log_2 n.
\qquad (50)
```

Use the measure **before** source deletion in (44). Within any surviving neighbor-source column its center must be in the block since $D\lt m$. For a small supplied block cover $S$ of size $a\le K$ the center is marked, as it has at least $m-1-D\gt K$ required internal wins. In the profile expansion under $`\lambda_S`$, every unmarked neighbor has step zero coefficient zero because it must follow the center. Thus at most $D$ unrestricted labels occur in a nonzero summand, so $`\alpha_0\le D`$ in (31).

Choose an eligible set of minimum size $d$ in (34), or the summand is zero. Equation (38) gives $`2^{k-d}-1\le D`$, including the empty choice by $`m-b_1\ge b_1-1`$. Every smaller set fails, so the first $d$ factors of [the size product in (39)](insertion.md#the-cost-of-one-missing-insertion) give
```math
\prod a_j\ge
a^{-d}2^{k(k+1)/2-(k-d)(k-d+1)/2}.
```
Combining (37) with the same interval norms and the $a!$ orders now bounds the previously vanishing $`\lambda_S(W)`$ term in (43), losing at most $`2^{(\log_2^2(D+1)+\log_2(D+1))/2}`$ in the exponential part. The change of marking and large-cover estimates are unchanged. The same matching sum as in (44) proves (50) by evaluating the identity. In particular maximum complement degree $`n^\beta`$ permits leading coefficient $`(1-\beta^2)/2`$.

There is a short competing derivation of (50). On any required neighbor-source event at $v$, take $A$ consisting of $v$ and its nonneighbors. Multiply the column by the [balanced ordering identity](../ge-check-two/review.md) on $A$ at `56464b631f16faf61c752bee85b0ce4d15356ea7`. Each triangle remains a violation. If $u$ wins $A$, it either beats every remaining label, or loses to some neighbor $w$ of $v$. Split at the first such loss. When $u\ne v$ it exposes $u\to v\to w\to u$, and when $u=v$ it contradicts the given event. Thus the replacement costs at most $`(n+1)2^{\log_2^2(D+1)/2+O(\log(D+2))}`$ with the singleton case immediate. Applying (40) recovers (50). Neither derivation gives a sparse expander degree result.

## Boundary at the pigeonhole principle

The counting rule does not transfer by simply treating the number of hole literals as group size. In the uniform single-pigeon marginal on $q$ holes, forbidding $q/2$ distinct holes for even $q$ leaves mass $1/2$. With the proposed size $a=1+q/2$, even the one-group bound $2/a$ from (37) fails for $q\ge8$. There is no exchangeable earliest label forced among the forbidden holes and a pigeon. This rejects that particular deletion rule. It leaves [the centered row construction](../ge-surplus/proof.md) at `ff573b05e0251c7a2aec81f7e69ba584269912fc` and other ways of measuring the row tests unaffected.

## Verification and priority

[Direct enumeration](matrices.py) builds the signed expansion, merges terms and checks the identity on every matrix for all sixteen shapes with each dimension from one to four. For the four-by-four case the constructed support and absolute mass are both 307 on 65,536 inputs. These are construction costs, with no claim of optimality. The square projection on ten paired labels sends the 4,050 oriented rectangles to 810 contradictions, 720 triangles and 2,520 cycles of length four.

I searched the program and history indexes by graph ordering, acyclic bipartite orientation and alternating matrices, checked academic records and inspected the two primary comparisons above. For the graph ordering paper I checked both reference and citation directions under `arxiv:1505.01358`, `10.1145/3675668` and `10.4230/LIPIcs.CCC.2015.467`. The graph returned 23 S2AG and 25 OpenAlex citing records on the linked article search, no S2AG references there and no match on the conference DOI. For the matrix comparison the academic search included `arxiv:1103.4884`, with three Crossref citing hits and no S2AG identifier there. The local index and dated snapshots are incomplete, particularly for combinatorial enumeration and later versions. The orientation equivalence and the complementary-literal restriction are elementary. Priority of the real coefficient comparisons is open.
