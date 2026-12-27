# The exact cost of finding a fall with two addresses

**MERGE · reuse · candidate.** For the full index lift of a chain on $`n\ge1`$ bits with two addresses per bit, the minimum size of a binary rectangle DAG is $10n-3$ nodes including sinks. Every optimum has $4n$ sinks. Even among optima the maximum number of histories reaching a physical vertex can change by an exponential factor. The argument below charges the extra internal nodes that a count of forced sinks misses.

## Relation and bounds

Alice has $`a\in[m]^n`$. Bob has $n$ independent tables of $m$ bits, meaning that the domain contains every choice of tables. Put $`z_i=b_i[a_i]`$ for $`1\le i\le n`$ and append $`z_0=1`$ and $`z_{n+1}=0`$. The output is **any** $`i\in\{0,\ldots,n\}`$ with $`(z_i,z_{i+1})=(1,0)`$. This is exactly the violated-clause relation for

```math
x_1,\qquad \neg x_i\lor x_{i+1}\quad(1\le i\lt n),\qquad \neg x_n.
```

The input lengths are $`n\lceil\log_2 m\rceil`$ and $nm$ bits with valid addresses. The output label specifies the position only. There is no randomness, distributional promise, error or requirement to find the first fall. We charge all physical nodes of a finite acyclic graph. The source rectangle is the whole product. Each internal rectangle is contained in the union of its two child rectangles. Children can overlap, extend outside the parent and have arbitrarily many incoming edges. Each sink has one output valid on its entire rectangle.

For $`m\ge2`$ let $`N=(n-1)m^2`$ and $L=N+2m$. Write $J$ and $T$ for the numbers of internal vertices and sinks, respectively, after deleting graph-unreachable vertices. Count incoming edges with multiplicity. Put $d=T-L$ and $r=J+1-T$. Then

```math
d\ge0,\qquad r=\sum_{v\ne\mathrm{root}}(\deg^-(v)-1)\ge0,\qquad N\le 2r+3d. \qquad (1)
```

In particular the optimum $S$ satisfies

```math
2L-1+\lceil N/2\rceil\ \le\ S\ \le\ 2L-1+(n-1)m(m-1). \qquad (2)
```

Indeed $`J+T=2L-1+2d+r\ge 2L-1+(N+d)/2`$. At $m=2$ the bounds meet and equality forces $d=0$. For comparison, at $m=1$ Bob alone can select a fall, and $n+1$ distinct answers are forced by single-fall words. A binary tree on Bob's side gives the exact count $2n+1$. The exclusion argument below uses $`m\ge2`$.

## Test pairs and the obstruction at a sibling

An edge $e$ specifies a position $i$ and the addresses at its real endpoints, the elements of $`D_i=\{i,i+1\}\cap[n]`$. Call it interior when $`1\le i\lt n`$. There are $L$ edges, $N$ interior. Say a nonempty sink **fixes** $e$ if it has label $i$ and its rows all have the indicated addresses on $`D_i`$. Each sink fixes at most one edge.

Use the following set $`P_e`$ of test pairs. Choose any row with these addresses. Set its selected bits to one through $i$ and zero thereafter. On $`D_i`$ set every unselected bit opposite to the selected bit. Leave the rest free. The pair has just one fall. A sink containing it must fix $e$, since crossing any different address on its scope with this same table would destroy that fall. Following covering children reaches some sink, so every edge is fixed at least once. This is the private-witness count in [TRACE, Forced.bound](https://github.com/amcnamara/research-complexity/blob/22b787595368522983ae5bd815214d7a8cbcd9ad/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-trace/Forced.lean).

Call a sink **unique** if it alone fixes its edge. Its rectangle contains all of $`P_e`$ and every feasible path on any such pair ends there. At most $d$ edges have multiple fixing sinks. Thus at least $N-d$ unique sinks are interior, and at most $2d$ sinks are nonunique, including those fixing no edge.

**Directional exclusion.** For any edge $f$ and any different **interior** edge $e$, some pair of $`P_f`$ has both its row outside the row set and its column outside the column set of every sink fixing $e$.

* At the same position, the patterns differ somewhere. The row disagrees there, and the flipped table entry has the wrong value for $e$.
* At different positions, some real endpoint of $e$ lies outside the scope of $f$. At this endpoint choose the row address different from the one specified by $e$. Set the table bit at the address of $e$ contrary to its required value. This is a free entry for $`P_f`$.

The column conclusion uses validity on the whole sink rectangle. No restriction on other falls of arbitrary inputs has been introduced.

Remove any internal node whose rectangle lies in one child by bypassing it to that child, including at the root. Discard unreachable vertices and repeat. This preserves correctness and never increases $J$ or $T$. Proving (1) on the resulting graph suffices because $2r+3d=2J+T+2-3L$. The reduced root is internal. No child alone covers its parent.

In a reduced binary cover, if one child misses **both** coordinates of a pair in the parent, the other child covers the entire parent. Indeed every pair in the parent's row and column through that pair must lie in the other child. Their rectangular hull is the parent. Thus this situation cannot occur.

## Charging the incoming edges

Mark each unique sink with its edge. Pass a mark up from a vertex to its parent only when this vertex has indegree one. A vertex can have several marks. Every feasible path for a test pair of a mark visits that vertex, by induction from the sink. If a child of indegree one has a mark, all these paths take that particular child edge. In particular two such siblings cannot have a common mark.

Suppose one child is a unique interior sink fixing $e$, with indegree one. The sibling cannot itself be a unique interior sink, even if shared. A test pair for $e$ would miss both coordinates of that sibling at the parent, by directional exclusion. Nor can the sibling have indegree one and carry any mark $f$. It would give $`f\ne e`$ and a test pair for $f$ missing both coordinates of the first child at the parent. These two prohibitions are what pay for routing.

Give each vertex a weight $w$ and each incoming edge to it the same charge $c$. Let $q$ be its indegree.

| Vertex | $w$ | $c$ if $q=1$ | $c$ if $`q\ge2`$ |
|---|---:|---:|---:|
| Unique interior sink | $-2$ | $-2$ | $1$ |
| Unique boundary sink or marked internal vertex | $0$ | $0$ | $2$ |
| All others | $2$ | $2$ | $2$ |

At every internal vertex the two outgoing charges sum to at least its weight. If a charge is $-2$, its parent is marked, and the sibling prohibitions force the other charge to be $2$. A charge of zero also marks the parent. In the remaining case both charges are at least one.

At each nonroot vertex $`qc\le w+4(q-1)`$. In the first row with $`q\ge2`$ this uses $`q\le -2+4(q-1)`$, tight for $q=2$. Sum over physical edges, once at the tail and once at the head. The internal weights cancel, and dropping the nonnegative root weight gives

```math
0\le \sum_{v\ \mathrm{sink}} w(v)+4r
\le -2(N-d)+4d+4r.
```

This proves (1). In particular an incoming edge is paid for once regardless of how many histories reached its tail. No disjointness of the input sets passing through different parents was assumed.

## Two optimal graphs with different multiplicities

Start at any position $k$ with $`1\le k\le n`$. Split by its address using $m-1$ binary Alice nodes, then by the selected bit using $m$ Bob nodes. On zero scan left until a one, and on one scan right until a zero. The first change in that direction gives a legal fall, including a virtual endpoint if necessary.

Each continuation remembers only the previous position's address and the selected bit there, fixed by the direction. Its rectangle restricts that address on Alice's side and the corresponding bit on Bob's side. Split the new address and bit as before. A change goes to a sink fixing both adjacent addresses and their bits. On continuation, drop the old condition and reuse the entry identified by the new address. This enlarges the child and allows all old addresses to meet at one physical node. At a virtual endpoint use a sink with just the last condition. The distance from the start increases, so the graph is acyclic.

The first position needs one entry, each other position $m$ entries. All entries use $2m-1$ internal nodes, and there is one sink for each edge. Thus $J=(1+(n-1)m)(2m-1)$ and $T=L$, giving (2). At $m=2$ all these graphs are optimal.

On a side with $s$ real positions beyond $k$, a change after $j$ further reads has $`m^{j+1}`$ possible address histories, and a virtual endpoint has $`m^{s+1}`$. Every history is feasible since the queried positions are distinct. The terminal at the virtual endpoint with specified final address receives $`m^s`$ histories. Every earlier physical node on that side has at most this many, since at least the last address is retained on entry. Thus the largest multiplicity $H$ and the leaf count $U$ of the unfolded tree are

```math
H=m^{\max(k-1,n-k)},\qquad
U=\sum_{s\ \mathrm{in}\ (k-1,n-k)}
\left(m^{s+1}+\sum_{j=1}^{s}m^{j+1}\right),
```

where both sides count even at equal lengths. The tree has $2U-1$ nodes. At $n=3,m=2$ the end scan already sends two first addresses into the same continuation at the second position and four histories to the same final sink for a fixed last address. The middle scan has peak two. At $m=2$ the end and middle peaks in general are $`2^{n-1}`$ and $`2^{\lfloor n/2\rfloor}`$. These unequal path counts for $`n\ge3`$ rule out a relabelling. Adding descendant counts across branches charges one physical node exponentially often even in an optimal graph. This refutes that accounting rule, without claiming a lower bound on the best tree.

## Checks and scope

Run `python3 replay.py` in this directory. [The replay](replay.py) checks the complete row and column sets, cover inclusions, sink validity, the exclusion tests, the charges and nonempty intersections along every unfolded path. It covers all starts through $n=5$ for $m=2$, and $n=2,3$ for $m=3$. One additional graph on three addresses uses overlapping root children with address sets $`\{1,2\}`$ and $`\{2,3\}`$, counting addresses from one.

| $n$ | $m$ | Start | Nodes | Sinks | $r$ | Peak | Unfolded nodes |
|---:|---:|---|---:|---:|---:|---:|---:|
| 5 | 2 | End | 47 | 20 | 8 | 16 | 187 |
| 5 | 2 | Middle | 47 | 20 | 8 | 4 | 79 |
| 3 | 3 | Middle | 59 | 24 | 12 | 3 | 71 |
| 3 | 3 | Middle, overlap | 60 | 24 | 13 | 4 | 95 |

The [Lean check](verification.md) verifies (1), the exact two-address optimum and the sink count at equality. The middle scan and its path counts are hand arguments. See the [scope test](scopes.md) for a second application. Independent review and priority remain open. The source has a width-two refutation for $`n\ge2`$ by successive unit propagation. This fixed-alphabet result prices sharing on a narrow family. Its test relies on private endpoints and the ability to avoid a second interior address. It supplies no width lifting theorem for general contradictions, no unrestricted circuit bound and no optimality claim for $`m\gt2`$. The next test is whether other relations admit the directional exclusion when several output labels remain legal on every candidate test pair.
