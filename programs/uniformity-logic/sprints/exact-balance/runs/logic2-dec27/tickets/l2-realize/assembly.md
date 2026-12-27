# Realizing exact ball counts by keeping the edges on short cycles

REALIZE · [obligation](../../../../../../OBLIGATIONS.md) · [histogram and failures](obstructions.md) · [replay](glue.py)

**Claim.** Fix $`R\ge1`$. For a finite simple subcubic graph $G$ let $`H_R(G)`$ keep all vertices and exactly the edges lying on some simple cycle of length at most $`g=2R+1`$. For each fixed $k$ the set

```math
\{h_R(G):\mathop{\mathrm{tw}}\nolimits(H_R(G))\le k\}
```

is effectively semilinear. Here $`h_R`$ is the exact histogram of **induced**, uncolored rooted balls. There is a deterministic construction at a prescribed unary size in polynomial time for fixed $R,k$, including one common graph when the vector is feasible. The completed graph may have arbitrary treewidth. An exact balance test from a fixed capped table can be imposed at the same time.

The key reduction, including the constant number of exceptions below, holds **without** a width assumption. It leaves a graph realization problem on edges taking part in short cycles. In particular, a class of inputs supported entirely on tree balls needs no width assumption at all. Every short cycle fits inside a ball at one of its vertices, so the retained graph is then edgeless.

## How to read the two sides of an edge

Use $`B_j(G,x)`$ for the induced ball at a vertex $x$. Write $`V_j=3\cdot2^j-2`$ for its maximum size. Call an edge free if it lies on no cycle of length at most $g$. In any ball of radius at most $R$ containing the edge, it is a bridge. Indeed every nontree edge in a breadth-first tree closes a fundamental cycle of length at most $g$. Every tree edge that is not a bridge is in one such cycle, by its tree cut. The bound accounts for edges joining two boundary vertices.

Keep a spanning subgraph $A$ and remove a subset of free edges. At each removed edge $`e=xy`$ leave an open port at each end. The label at $x$ is the ordered pair

```math
\left(B_{R-1}(G-e,x),B_{R-1}(G-e,y)\right)
```

of rooted types, called outgoing and incoming. The mate carries the reverse pair. Occurrences of ports at one vertex are distinguished locally. All types come from a finite list, with no identities across the two sides.

Here is a finite calculation on any candidate $A$ supplied with such labels. For $`0\le j\le R`$, begin with $`B_j(A,x)`$. At each vertex $u$ at distance $`d\lt j`$ attach one fresh copy of each incoming port type there, truncated to radius $`j-d-1`$, by an edge from $u$ to its root. Optionally skip **one specified port at the center**. Write the resulting rooted graphs as $`U_j(x)`$ and $`U_j(x;p)`$ respectively. Truncating either construction to any smaller radius gives exactly the analogous construction at that radius.

With true labels this computes the ball in $G$ and, when skipping $p$, in $G$ minus the edge at $p$. To see this, delete the removed edges visible in the full ball. The component of $x$ that remains is exactly the ball in $A$. A shortest path to any point of this component cannot leave and return across a bridge. Every deleted edge incident with that component leads to a separate branch. All paths of the remaining length from its far endpoint that avoid that edge stay in the full ball, and cannot return to the center component. Hence the entire induced branch is the stated truncation, with no missing edges between branches. Deleting just an edge at $x$ drops its branch without changing the other distances in range.

Conversely require each port's outgoing label to equal $`U_{R-1}(x;p)`$. Suppose a pairing respects reversal and adds only free edges in the final graph. Then all side labels are correct. Induct on truncation depth from zero. At depth $j$ the actual side ball is the same attachment construction using the true incoming sides through depth at most $`j-1`$, correct by the induction hypothesis at the paired ports. The local outgoing check now gives equality at depth $j$. Finally $`U_R(x)`$ gives the true full ball. This argument applies even when the two ends are connected by some long path in $A$.

## A finite exception bound and a constructive switch

Let $M$ be the number of unordered pairs with repetition of possible side types and set $`K=6V_g`$. The following certificate is necessary and sufficient for an exact histogram $h$.

1. Give a simple subcubic graph $H$ in which every edge lies on a cycle of length at most $g$. Include isolated vertices. Add at most $KM$ specified extra edges to get a simple subcubic $A$ with $`H_R(A)=H`$.
2. Provide port labels on $A$ as above. Degree plus port count is at most three per vertex. Require the outgoing checks and the histogram of $`U_R`$ to be exactly $h$.
3. For each unordered type pair, require equal counts of the two orientations, or even total count in the symmetric case. The resulting number of pairs must be zero or strictly greater than $K$ in each class.

**Necessity.** Start with $`H=H_R(G)`$ and form the true side labels on the other edges. Keep as extra edges all classes containing at most $K$ edges. The labels still needed are unchanged, since each describes the final graph with just its own edge deleted.

**Sufficiency.** Work one class at a time. Put the two orientations on left and right lists, splitting a symmetric class arbitrarily into equal halves. Starting with $A$, maintain simplicity, the degree bound and absence of cycles of length at most $g$ through any added edge. Previously formed pairs in the current class may be switched. The specified extra edges stay fixed.

Take an unused left port at $x$. If an unused right port is at distance at least $g$, including infinite distance, pair them. Otherwise select any unused right port at $y$, allowing $`x=y`$. All unused right ports are close to $x$. At most $`6V_g`$ right ports, counting even those already matched, can have their vertices in the two closed radius-$g$ balls about $x,y$. Thus some **matched** right port at $v$ is outside both. Its present mate at $u$ has distance at least $g$ from both $x,y$.

Delete $uv$ and add $xv$ and $uy$ using the indicated ports. Distances ensure simplicity, including when $`x=y`$. A short cycle using just one new edge would give a forbidden old short path across the two distant sets. One using both either also has such a path or contains a remaining old path from $u$ to $v$. That path has length at least $g$, as $uv$ was free in the current graph. This covers the case of a zero-length path from $x$ to $y$. Every step consumes a pair and preserves the invariant, so the completed graph has $`H_R(G)=H`$. The induction above proves the desired histogram simultaneously at every root.

For fixed $R$ the decoration and the exceptions use a finite alphabet. Given a certificate, direct scans for a far port or donor and bounded-radius searches take $`O_R(n^2)`$ operations on a random-access machine with logarithmic-size words.

## Obtaining a certificate

For fixed $k$ generate only $H$ by finite labeled tree decompositions of width at most $k$. Use one vertex color per complete decoration, including the predicted ball, list of at most three ports and endpoint flags for each of the at most $KM$ extra edges. Each used extra edge has two different uniquely flagged ends. Thus $A$ is definable from $H$ and these colors. Require the first two certificate conditions except histogram totals by a fixed first-order check. This includes the short cycles, simplicity, degree bounds and verification of the local $U$ calculations. Each check looks at a fixed finite pattern or a fixed list of names. Use the colors to report one letter per vertex. Pair counts, histogram entries, total size and any capped balance table are now fixed Presburger constraints on letter counts.

For clarity, a finite tree automaton can carry the bounded-rank first-order type with boundary constants for the bag. Types compose under gluing along named boundary vertices, by playing the fixed-round games separately and agreeing on the named vertices. In particular, one can compute transitions by keeping a finite representative for each reachable type and bag labeling, closing under introduce, edge insertion, forget and binary join until stable. With empty root and leaves and consistent colors, emit a letter **at forget only**. Each vertex has a unique highest occurrence and exactly one such event. Reading transitions as productions now gives a context-free grammar. Parikh's theorem, intersection with the arithmetic constraints and linear projection give effective semilinearity. This uses the [sprint's width argument](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md) on the retained graph.

For a direct construction, convert the fixed grammar on positive yields to binary normal form, retaining witnesses for empty and unit transitions. Index each nonterminal by a vector of $D$ letter counts totaling at most $n$, where $D$ is the fixed alphabet size. Seed terminal entries and combine two entries by vector addition, in increasing order of total. There are $`O((n+1)^{2D})`$ pairs to try per production. At the accepting entries test the remaining fixed count conditions, including the given histogram if prescribed. Recover one derivation with back pointers, restore the omitted constant-size derivations, construct $A$ and complete its ports. A positive derivation of length $n$ in normal form has $`2n-1`$ nodes. Even copying the graphs at every restored node takes only quadratic time for fixed grammar. These are polynomial unary costs after effective, potentially enormous setup depending on the fixed data. No counting of labeled realizations or polynomial bound in the binary length is asserted.

For example, in a square grid of arbitrary size use two adjacent vertices per site, one carrying the two possible horizontal edges and the other the two possible vertical edges. Subdivide every edge into $`g+1`$ edges. The graph remains subcubic, has the grid as a minor and has edgeless $`H_R`$. Thus the retained-width restriction permits graphs outside every constant width bound on the completed graph.

## Tests and scope

Run `python3 -B glue.py` here. For all 12,911 labeled simple subcubic graphs of orders one through six at radii one and two, the replay compares 153,066 reconstructed balls and 146,028 directed sides with direct induced searches using actual vertex names to detect collisions. It tests the cycle cutoff at both consecutive lengths for radii one through five. Two radius-two fixtures with 565 pairs each force a final switch. The symmetric case on 1,695 vertices uses triangles. The asymmetric case on 3,955 vertices uses triangles, squares and one fixed extra edge. Both compare every predicted rooted type against the completed graph up to isomorphism. This exercises the bridge calculation and the construction. The grammar and unbounded claims are hand arguments.

Compare [Fichtenberger, Peng and Sohler, Lemma 8](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.786) on rewiring high-girth graphs for neighborhood approximation, [Alon, Ganguly and Srivastava, Lemma 2.1](https://arxiv.org/pdf/1908.03694#page=5) on pairing trees, and the [earlier girth switch](https://github.com/amcnamara/research-complexity/blob/f5b391a701421a0fd04d93a9d03f9e96a8098b0f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/caps.md). The proposed application combines exact side types, arbitrary retained cycles and a threshold for the **number of edges per type**, preserving all counts at the given size. Priority remains open.

For an infinite spectrum of scaled squares the bounded-width portion just constructed is finite, since every infinite semilinear set of sizes contains an infinite arithmetic progression. Hence this construction alone cannot supply witnesses at all large accepted sizes of the proposed complete sentence. The first unsolved step is the realization of the colored graph $H$ at unrestricted width.
