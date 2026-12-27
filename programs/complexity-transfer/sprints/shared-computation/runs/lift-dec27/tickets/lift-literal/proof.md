# The girth cost of literal table entries

**Yes.** On cubic sources with uniform positive edge expansion, two literals or constants per host edge force $`N=\Omega(ng)`$, even when every host selector can inspect the entire address vector. The constant depends only on expansion. [The converse](sharp.md) attains $`N=O_M(ng)`$ for any prescribed integer $`3\le g\le\log_2 n`$, including logarithmic girth, for each fixed $`M\ge3`$.

There is also an exponent bound without source expansion. **Every connected cubic source admitting the map has an ordering with at most $`O(N/g)`$ crossing edges at every prefix.** Its full Index search therefore has a rectangle DAG with at most $`\exp(O_M(N/g))`$ nodes. This caps a lower bound imported by taking preimages. It places no such upper bound on the host problem itself.

## Exact model

Let $G$ be a connected simple cubic source with $n$ edges, $H$ a simple cubic host with $N$ edges and girth $g$. The requested three-edge-connectivity of $G$ can be dropped for the new bounds. Each graph has a public vector of vertex charges with odd total. All parities are over $`\mathbb F_2`$. Alice gets any $`x\in[M]^{E(G)}`$, Bob any $`Y\in\{0,1\}^{E(G)\times[M]}`$, independently. Here $`[M]=\{0,\ldots,M-1\}`$. Output any vertex $v$ with

```math
D_v(x,Y)=c_v+\sum_{e\ni v} Y_{e,x_e}=1.
```

For every host edge $h$, Alice computes one bit $`\sigma_h(x)`$. Bob supplies two fixed entries, each a constant or $`Y_{e,j}+b`$ for one cell and a public bit $b$. The host bit on $h$ is the selected entry. For every pair of inputs and every host vertex $w$, its defect indicator $`d_w`$ must satisfy $`d_w\le D_{\pi(w)}`$ for a fixed vertex map $`\pi`$. The local maps are deterministic, free of communication, with no error or distributional promise. Their computation is free. The input lengths in bits are $`n\lceil\log_2 M\rceil,nM`$ using legal codes, and $`N,2N`$ for the host.

The [earlier girth test at b7347e987](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/girth.md) counted $`D=\sum_e |K_e|`$, where $`K_e`$ contains every selector that can change on varying just $`x_e`$. For three-edge-connected sources its [cycle argument](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/forest.md) gives $`D\ge ng`$ for literals. A global selector can be counted $n$ times. Both [smaller constructions there](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/bypass.md) use richer Bob entries and poorly expanding sources.

The supervisor proposed counting $`B_e`$, the set of host edges offering a cell of source edge $e$ in either slot, and testing the words that one physical path can carry. This is the right resource, since $`\sum_e |B_e|\le 2N`$. The step that removes a logarithmic loss is to restrict the possible endpoints recursively.

## From a row to a path

Fix $x$. A host defect is affine in the free Bob cells. An affine indicator bounded by the nonconstant affine $`D_{\pi(w)}`$ is zero or equals it. Indeed, a nonconstant affine indicator has exactly half the cube as support. Call the equality case **active**. At an active vertex the three selected entries must read exactly the three indicated cells, since all three coefficients are required. At an inactive vertex every cell occurs evenly among the selected entries. Signs do not affect either assertion.

Each source vertex $v$ has an odd number of active preimages in this row. Realize a sole defect at $v$ with constant tables by rooting a spanning tree there. Set non-tree bits to zero and fix each parent edge from the leaves up to satisfy the child. Odd total charge forces the last defect. The host always has an odd number of defects by cancellation. On these tables exactly the active preimages of $v$ fail.

Take any oriented simple source path with edges $`e_1,\ldots,e_L`$, $`L\ge1`$. Retain host edges currently reading a selected cell $`Y_{e_i,x_{e_i}}`$ and mark them by $i$. At an inactive vertex the retained degree is zero or two with equal marks. Active vertices over interior source vertices have degree two with consecutive marks. Active vertices over the two endpoints have degree one, and all others have degree zero. Each type of degree-one vertex has odd count, so one path component joins the two types. Orient it from the first type to the last.

Thus for **every** word $`u\in[M]^L`$, extend it arbitrarily to a row. There is a simple oriented host path reading cells $`(e_i,u_i)`$ whose index walk starts at $1$, ends at $L$ and changes by at most one per step. It may pause or turn back.

**Two letters per position.** Even without a forest, fix one oriented host path and three traces on it. At each edge at least two traces agree on the whole cell, by the two slots. Their common index is the majority of the three indices. Consecutive majorities have a trace in common, so this majority walk goes from $1$ to $L$ with unit steps or pauses. At any index it visits, two of the words agree there. No three words can therefore have three different letters at the same position. This proves the supervisor's path prediction, allowing arbitrary revisits. For a forest of fewer than $g$ edges there are fewer than $`4g^2`$ ordered pairs of nonisolated endpoints, with at most one path each. Covering all words would require $`(M/2)^L\lt 4g^2`$.

## Static labels on light edges

Call $e$ **light** if $`|B_e|\lt g`$, and put all other source edges in $Q$. Then $`|Q|\le2N/g`$. For any fixed row, occurrences of a cell $`Y_{e,j}`$ with $`j\ne x_e`$ among the selected entries have even degree everywhere, by the active and inactive rules. If $e$ is light they vanish, since a nonempty even subgraph contains a cycle.

Consequently **at most one slot** of any host edge can read a light edge. Otherwise choose a row avoiding both addresses. This is possible even when they concern the same edge because $`M\ge3`$. Whichever entry is selected would contradict vanishing.

Take a simple path of light source edges. In $`F=\bigcup_i B_{e_i}`$ every physical edge now has a single fixed label $`(i,j)`$, ignoring its sign. Use edge-set notation for this subgraph. Every word still has a path of the kind proved above. The point of static labels is that trimming to disjoint index intervals will now charge disjoint sets of edges.

## Counting paths with fixed labels

Here is the graph lemma separately. A simple graph $F$ of maximum degree three and girth at least $g$ (forests allowed) has $m$ edges, each labelled by a position in $`\{1,\ldots,L\}`$ and a letter in a common alphabet of at least two letters. There are prescribed sets of starts and ends, each with at most $B$ vertices. Suppose **every** word has a simple oriented path from a start to an end with the following properties.

* The indices on its edges start at $1$, finish at $L$ and change by at most one per step.
* Each letter equals the letter of the word at its indicated index.

Write $`s=\lfloor\sqrt L\rfloor`$. We claim

```math
L\ge16,\quad B\le 2^s\quad\Longrightarrow\quad
2^{37}m\ge g(L+s). \qquad (1)
```

**Base and induction.** There must be a cycle, since in a forest there are at most $`B^2\le 2^{2s}\lt 2^L`$ candidate paths. Each fixes its entire word by the index condition. Thus $`m\ge g`$, sufficient when $`s\lt 2^{18}`$ since then $`L\lt2^{36}`$. The bound also holds immediately for $`m\ge gL`$. Assume henceforth $`s\ge2^{18}`$ and $`m\lt gL`$, and use strong induction on $L$.

**Few junctions.** Prune vertices of degree at most one until the 2-core remains. Call its degree-three vertices junctions. The rest of the core has degree two. Let

```math
r=\lfloor(g-3)/10\rfloor,\qquad 8r+2\lt g,\qquad r+1\ge g/12.
```

Choose a maximal set of core vertices at pairwise distance greater than $`2r`$ in the core, taking infinite distance between components. Their radius-$r$ balls are disjoint and have at least $`r+1`$ vertices each. A nonbacktracking walk of length $r$ exists by minimum degree and cannot revisit a vertex by girth. The core has at most $m$ vertices by its minimum degree, so there are at most $`12L`$ centers.

Assign each vertex to a nearest center, breaking ties by the same order everywhere. A shortest path to that center stays in its part, by the triangle inequality and tie rule. Each part therefore has a spanning tree of depth at most $`2r`$. Any extra edge in a part creates a cycle of length at most $`4r+1`$. Two edges between the same pair of parts would give a cycle of length at most $`8r+2`$. Both are impossible. Thus for the core $C$ the number of junctions is

```math
J=2(|E(C)|-|V(C)|)\le 2\binom{12L}{2}\le (12L)^2.
```

The number of directed chains from junction to junction through core vertices of degree two is at most $`3J`$. Choose the first outgoing edge and continue uniquely, allowing return to the starting junction. Components of the core consisting just of a cycle have no such chains.

**Exclude the ends.** The peeled vertices form trees each attached to the core by at most one edge. A cycle or a path between two attachments would have survived pruning. A simple path avoiding all junctions lies in a component of the graph with junctions removed, each such component a tree or unicyclic. Hence there are at most $`2B^2`$ such paths with the prescribed endpoints.

For a path meeting a junction, consider the prefix up to and including its first junction vertex. For each start there are at most two possible prefixes. From outside the core the route to it is forced, and within it only the first direction can be chosen. A simple path cannot leave the core and come back. Starting on a junction gives the empty prefix. The reversed suffix after the last junction has the same bound per end.

Put $`k=4s`$. Each trace avoiding junctions fixes its first $k$ letters. Each prefix reaching index $k$ also fixes those letters, because no index can be skipped. Thus fewer than $`2^k`$ choices are excluded by these two tests together, since $`2B^2+2B\lt2^k`$. Choose a surviving first block of $k$ letters. Similarly avoid the at most $`2B`$ final blocks fixed by reversed suffixes reaching $`L-k+1`$. These blocks are disjoint. For **every** extension of the two choices, every witnessing path now has each edge with index between $`k+1`$ and $`L-k`$ on a complete directed chain between its first and last junctions. At a core vertex of degree two, taking an attached tree edge before the last junction would prevent reaching it.

**Pass to any inner interval.** Fix $`k\lt p\lt q\le L-k`$. Extend any word on $`[p,q]`$ using the chosen ends and arbitrary other letters. Take the first edge of index $q$ in the trace and the last edge of index $p$ preceding it. Between these two the indices are strictly inside the interval, by unit steps. Keep both chosen edges and the intervening path.

The first $q$ is necessarily the first $q$ of its directed chain. The chosen $p$ is the last $p$ before the first $q$ of **its own** directed chain, using the end of that chain if it contains no $q$. Indeed, the whole chain was traversed. A previous $q$ there is impossible and a later $p$ there before the stopping point would contradict the choice. These offsets depend only on the fixed directed chain and interval, even if the two chosen edges lie on different chains. Thus for all words together the initial tails and final heads come from two sets each of size at most $`3J\le 1000L^2`$. There is no factor $g$ in this bound.

Restrict to the edges labelled in this interval, shifting indices to start at one. We obtain the same hypotheses on the shorter word, with these new endpoint sets. No static edge belongs to two disjoint intervals.

**Paying for the discarded positions.** The middle has length at least $`s^2-8s`$. Pack $s$ disjoint intervals of length $`b=s-8`$ in it. The cheapest subgraph has $`m'`$ edges with $`s m'\le m`$. Put $`u=\lfloor\sqrt b\rfloor\ge256`$. Its endpoint budget suffices, since $`s+1\le (2u)^2`$, $`L\lt(s+1)^2`$, and

```math
1000L^2\le 2^{18}u^8\le 2^u .
```

For the last inequality take $`j=\lfloor\log_2 u\rfloor\ge8`$ and use $`18+8(j+1)\le2^j`$ by induction on $j$. Now $`16\le b\lt L`$ and $`L+s\le s(s+3)\le s(b+u)`$. Applying induction to that cheapest interval gives

```math
g(L+s)\le s g(b+u)\le 2^{37}s m'\le 2^{37}m.
```

This proves (1). The square-root term in the induction pays for both discarded ends at every scale.

## Size and the transferable exponent

Let $P$ be the length in edges of a longest simple path after deleting $Q$ from $G$, allowing zero. Then $`P=O(N/g)`$. To see this, use (1) with all host vertices as possible starts and ends, so $`B\le N`$. If $`P\ge16`$ and $`N\le 2^{\lfloor\sqrt P\rfloor}`$, this gives the bound directly. Otherwise $`P=O(1+\log^2 N)`$. A cubic graph has $`g=O(\log N)`$ since nonbacktracking paths from one vertex up to depth $`\lfloor(g-1)/2\rfloor`$ have distinct ends, by girth. Hence $`gP=O(1+\log^3 N)=O(N)`$ in this case as well.

Run depth-first search in each component of $`G-Q`$, one after another. Order all $`t=2n/3`$ vertices by completion. Immediately after any prefix has finished, there is no edge of $`G-Q`$ from a finished vertex to an undiscovered one. The stack lies on one simple path of this graph. Thus the maximum number $W$ of original edges across a prefix cut satisfies

```math
W\le |Q|+3(P+1)=O(N/g).
```

For edge expansion at least $`\rho\gt0`$, the prefix of length $`t/2`$ has at least $`\rho t/2=\rho n/3`$ crossing edges. This proves $`N=\Omega_\rho(ng)`$.

**An upper bound on the source problem.** A rooted rectangle DAG has a full-product root. Each internal rectangle is covered by its two children, which may overlap and extend outside it. Each sink gives one vertex correct throughout its rectangle. Count all nodes including reused nodes once and include sinks.

For the prefix $S$ store the addresses and selected Bob bits of the crossing edges $`\delta(S)`$ only. Each state is the full rectangle fixing those addresses and corresponding cells. Keep just states satisfying

```math
\sum_{v\in S}c_v=\sum_{e\in\delta(S)}Y_{e,x_e}.
```

This holds at the empty prefix. At the next vertex expose the addresses of its new outgoing edges by binary Alice splits, then the selected cells by binary Bob splits. All other incident values are already fixed. If the star fails, end there with this answer. Otherwise add its satisfied equation to the displayed identity. Each incoming edge cancels and each outgoing edge enters, giving exactly the next invariant. Redirect to the full rectangle of that next state, forgetting every closed edge. This can enlarge the child and remains sound because the identity is determined by its stored data. No state at the full prefix satisfies the identity, by odd total charge. Steps without splits can be contracted, and unreachable nodes discarded.

The cost is at most $`O_M(t(2M)^W)`$ since at most three new edges are exposed at once. Every source vertex has an active witness in any one row, so $`t\le |V(H)|`$. Since $`g=O(\log N)`$, the logarithm of the source cost is $`O_M(N/g)`$ even with no expansion assumption.

Pulling a host DAG back along separate maps gives a source DAG of at most the same cost. Preimages are rectangles, covers pull back, and every nonempty sink is correct by the decoder. Empty preimages and single-child steps can be removed. Therefore the maximum exponent available from the **source minimum** in this argument is $`O_M(N/g)`$. This obstruction is specific to this kind of reduction. It leaves open larger direct host lower bounds and reductions with different Bob entries or terminal rules.

## Verification boundary

[Traces.lean](Traces.lean) proves the majority argument (`two_letters`), interval extraction (`extract`), both endpoint offsets for walks aligned on an entire directed chain (`start_unique` and `end_unique`), the child budget (`endpoint_budget`) and the strong induction (`path_cost`). The last takes the forest lower bound and existence of a cheap child with the indicated parameters as hypotheses. All six declarations use only `propext`, `Quot.sound` and, except for `end_unique`, `Classical.choice`. The graph decomposition, its instantiation of those hypotheses, the reduction, DFS and protocol are hand proofs. See [the converse and checks](sharp.md) for sharpness, prior comparisons, remaining premises and replay. Independent review is open.
