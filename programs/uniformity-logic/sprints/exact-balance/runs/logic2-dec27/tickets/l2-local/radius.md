# The sharp radius for counting successful marks

LOCAL · `logic2-dec27/l2-local` · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Let $`q\ge 2`$ bound the quantifier rank of a fixed first-order sentence $`\theta(E,F)`$ with two reusable variables, equality, adjacency and a unary singleton. Pad the rank bound to two if necessary. The graph is finite, simple, undirected, of maximum degree three, without any order or extra colours. Each evaluation names just one vertex by $F$. All evaluations use the same edges. Write $b$ for the number that succeed.

**Result.** The exact histogram of unmarked induced rooted balls of radius $q$ suffices. Radius $`q-1`$ can fail even for deciding whether this graph is balanced, even together with arbitrarily many fixed capped ball counts at larger radii. For a more economical sufficient description one can discard the outer layer at radius $q$ if one retains the true degrees at distance $`q-1`$. The proof gives the precise global information needed by this rule.

## Common problem for REALIZE

A ball includes its centre and the vertices at distance at most the stated radius, with **every** internal edge. A type is its rooted isomorphism class. No stubs or outside degrees appear in this convention. Put

```math
V_j=1+3\sum_{a=0}^{j-1}2^a=3\cdot2^j-2,\qquad
K=\max\{V_{q-1}+1,V_{q-2}+5\}.
```

The first expression bounds the ball size by counting shortest paths. For any fixed $`R\ge q`$ let $`h_T`$ be the **exact** number of vertices of type $T$ at radius $R$. A larger radius projects to a smaller one by restriction and addition. Write $`N_j`$ for the sum over types with root degree $j$, $`I=N_0`$ for isolates and $`M=N_1+N_2+N_3`$ for the number of vertices of positive degree, called live below. Define

```math
g(h)=(\min(I,3),\min(N_1,K),\min(N_2,K),\min(N_3,K)).
```

There is an effective table of bits $`a_\theta(g,T)`$ such that

```math
 b=\sum_T h_T\,a_\theta(g(h),T). \qquad (1)
```

The last three capped entries tell whether $`M\ge K`$. Below that cutoff they are exact. At or above it, only $`\min(I,2)`$ is needed for scoring a live root and $`\min(I,3)`$ for an isolated root. In either regime the multiplicity multiplying a bit in (1) is exact, including the multiplicity of isolates. For just one sentence, after fixing the capped entries, one may aggregate the exact counts by score.

Define $`\mathcal H_R`$ as the set of nonnegative integer histograms of **one** graph of the stipulated class, allowing disconnected graphs. For input $`1^n`$, reject zero. The common problem is the existence of $`h\in\mathcal H_R`$ satisfying

```math
\sum_T h_T=n,\qquad \sum_T (2a_\theta(g(h),T)-1)h_T=0. \qquad (2)
```

Both implications use the realizing graph itself. Overlap, simplicity and actual identification of vertices are part of membership in $`\mathcal H_R`$. Existence of a graph for each type separately does not imply membership. Disjoint union adds histograms, then one recomputes $g$ and scores the **combined** histogram. In particular crossing an isolate threshold may change old votes.

## Proof with one fewer layer and boundary degrees

Fix the marked root $o$. Write $`B_j`$ for its closed ball and $`r=q-1`$. Retain the vertices in $`B_r`$ and all edges with at least one endpoint in $`B_{r-1}`$. Retain true degrees on the outer layer $`B_r\setminus B_{r-1}`$. The full induced $`B_q`$ determines these data. Distances from $o$ out to $r$ survive, since no shortest path to this depth needs an edge between two outermost points.

Compare graphs with matching retained data and $g$. Isolates require only the following bookkeeping. Match a marked isolate to its mate. The two remaining counts of unmarked isolates agree up to two. A new choice need only agree on equality to one retained variable, and isolates have no edges. Thus zero, one and at least two unmarked isolates suffice. This also proves the smaller cap for a live root.

### The first two choices

In the large case $`M\ge K`$, there is a live point outside $`B_r`$ and there are at least five live points outside $`B_{r-1}`$ on each side. In the small case take the exact degree counts. For now if $`q\ge3`$ assume at least five live points outside $`B_{q-3}`$ in this small case. The assumption is simultaneous, since the interiors match. For $`q=2`$ it is unnecessary.

For the first quantified variable copy a point of $`B_r`$ by the correspondence, and match a live point outside $`B_r`$ to one outside the other ball. **In the small case choose the same degree** there. This is possible by subtracting the matched ball's true degree counts. Isolates follow the convention above.

When the next quantifier is evaluated, only one name can be retained. Call its point $x$. If both names have still not occurred, one may fill the unused name with the first point before this step. A repeat uses the same mate. For a choice in $`B_{r-1}`$ use the correspondence. All required incidences are present, and an outside point beyond radius $r$ cannot touch this smaller ball.

For a distinct live choice outside $`B_{r-1}`$, let $L$ count all live points there and let $d$ count neighbours of $x$ there. For $`x\in B_r`$ the number $d$ is its true degree minus the number of its neighbours in $`B_{r-1}`$. For $`x\notin B_r`$ it is its entire degree. An adjacent choice exists exactly for $`d\gt0`$. A distinct nonadjacent choice exists exactly for

```math
 L\gt d+\mathbf 1\{x\text{ is live outside } B_{r-1}\}. \qquad (3)
```

In the small case the quantities agree. In the large case the right side is at most four and $`L\ge5`$. For an outside $x$ beyond $r$, positivity of $d$ agrees by live status. This proves that in the large case each outermost vertex needs only one bit recording whether it has any neighbour outside $`B_{r-1}`$. Edges within that outermost layer can contribute to this bit.

### Later choices

After two choices, with $`i=q-2`$ quantifiers still available, each current point matches by the correspondence in $`B_i`$ or is outside that ball on both sides with matching live status. Equality and adjacency of the pair agree. The invariant weakens when $i$ decreases. In a move from $`i+1`$ to $i$, now $`0\le i\le q-3`$, retain one point and preserve this invariant as follows.

* Copy a repeat, an isolate as above, or a choice in $`B_i`$. A retained point outside $`B_{i+1}`$ cannot touch $`B_i`$.
* For a live neighbour outside $`B_i`$, if the retained point is in $`B_{i+1}`$, copy the actual neighbour. Its distance is at most $`i+2\le r`$ and the edge has an endpoint at distance at most $`r-1`$. Otherwise any neighbour of the retained point's mate works. It is live and outside $`B_i`$.
* For a distinct nonadjacent live choice outside $`B_i`$, at least five live points are available outside that ball. The mate and its neighbours exclude at most four.

These replies work in both directions. The invariant preserves the singleton and all atoms. Induction through Boolean operations and quantification now gives agreement on every sentence of rank at most $q$. The first choice has no previously assigned free name. This is why a correspondence for every pair of boundary vertices is unnecessary.

### When the reserve fails

It remains to treat $`q\ge3`$, $`M\lt K`$, with at most four live vertices outside $`B_{q-3}`$. We know the degree multiset of the unseen live vertices by subtraction.

* If there is no vertex at distance $r$, all unseen vertices lie in other components. A simple graph without isolates on at most four vertices is determined up to isomorphism by its degree multiset. With four vertices and two edges it is a matching. With three edges it is a path or a star, distinguished by degree. With four or more edges use complements with at most two edges, where the only choice at two edges is disjoint or adjacent. The smaller orders are immediate.
* If distance $r$ occurs, at least one live point at distance $`r-1=q-2`$ already uses one of the four positions. Thus at most three live vertices remain at distance at least $r$, including infinite distance. All unknown edges among live vertices lie within this set. Match its unseen vertices by degree, keep the boundary correspondence, and subtract the known edges to the interior from each degree. On at most three named vertices these residual degrees uniquely fix the edges. With three vertices, for instance, twice the first edge indicator equals the sum of its endpoint degrees minus the third degree.

Thus the live parts agree up to isomorphism preserving the root when live. Match an isolated root separately. Apply the isolate rule as before. This completes the proof of (1). This last argument uses degree three through the bound four on a failed reserve.

## Why exact radius and exact multiplicities matter

Let $`D_j(x)`$ express distance at most $j$ from the singleton. Start with $`D_0(x)=F(x)`$ and at each step take the disjunction of the previous test and existence of a neighbour passing it. Use the other name locally with shadowing. This gives rank $j$. Consider the sentence

```math
\exists x\bigl(D_{q-1}(x)\land\neg D_{q-2}(x)\land
\exists y\,(E(x,y)\land\neg D_{q-2}(y))\bigr). \qquad (4)
```

It has rank $q$. In a path component it succeeds exactly when the marked vertex has an endpoint at distance at least $q$. There are no edges within a layer. In particular the end roots of paths on $q$ and $`q+1`$ vertices in **one** graph have identical induced radius-$`q-1`$ balls and opposite answers.

Use $`P_s`$ for a path on $s$ vertices. Compare

```math
 A=P_{2q-1}\sqcup P_{2q+1},\qquad C=P_{2q}\sqcup P_{2q}.
```

Their exact radius-$`q-1`$ histograms coincide. Each path has one vertex at each distance zero through $`q-2`$ from each end, all distinct. The remaining vertices have the full centred path as their ball, with equal total multiplicity on both sides. In $A$ just the middle point of the shorter path fails (4). In $C$ all succeed. Adjoin $2q$ isolated **edges** to each. Both graphs now have $8q$ vertices. The scores are $`4q-1`$ and $4q$, so only the second graph is balanced.

Even supplementing the common smaller histogram with fixed capped type counts of **any** radii fails. Add to each graph identical copies of the balanced graph

```math
 A\sqcup C\sqcup(4q-1)P_2.
```

Here multiplication means disjoint copies. Each copy has $`16q-2`$ vertices and $`8q-1`$ successes. Every component of either original comparison occurs in it. Taking at least the largest cap in copies saturates every occurring type on both sides, regardless of radius. The smaller exact histograms still agree, and the one-vote difference persists. This proves sharpness for the statistic on supplied graphs, including arbitrarily large graphs in the large regime. It also excludes degree-decorated radius $`q-2`$, which the induced radius $`q-1`$ determines. Both graphs occur at the very same yes size, so this argument gives no lower bound for the size-only question.

## Costs and scope

One explicit procedure lists all connected subcubic rooted graphs of radius at most $q$ about the designated point as types. They are balls of themselves. In the large regime evaluate each type by itself with $K$ disjoint edges and the required capped isolates adjoined. For an isolated root use an isolate as the mark and count it among those isolates. In the small regime list graphs on fewer than $K$ live vertices with no isolates, allowing the empty live part. Append zero through three isolates and record all observed keys and bits. Truncating the isolates preserves every answer at a retained root and loses no type of answer. Unused keys may be filled arbitrarily.

Writing $`S=V_q+2K+3`$, crude adjacency-table enumeration and rooted permutations take $`2^{O(S^2)}`$ times a polynomial in $`S+|\theta|`$, including construction, labelling and ordinary subformula evaluation on the finite representatives. This is an effective setup bound. With bounded-degree adjacency lists, visiting and canonically labelling one ball per vertex then adding exact counts takes $`O_\theta(n+1)`$ word operations after setup, using words of $`O_\theta(\log(n+2))`$ bits. For example, store the supplied lists and use a fixed number of counters and temporary vertex names for fixed $`\theta`$. Even simulating each lookup by a complete tape scan has polynomial unary bit cost.

For $m$ types at radius $R$ there are at most $`(n+1)^m`$ trial histograms, using $`O(m\log(n+2))`$ bits per vector. Equations (1) and (2) require only additions, comparisons and sign changes after the lookup. A polynomial unary test of joint realization at this fixed radius would suffice. No cost bound for that test follows from the count. For $`n\ge2K`$ every balanced graph is in the large regime, since isolates all agree and must number at most half. Thus one can omit the small regime altogether for that tail of (2).

[Prior comparisons and the initial prediction](sources.md) distinguish the general locality argument from the specific radius and counting bounds. No independent review or priority determination is claimed.
