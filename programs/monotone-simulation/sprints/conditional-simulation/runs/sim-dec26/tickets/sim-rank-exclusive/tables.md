# A fixed positive price for unrelated degree cutoffs

**Claim.** Fix a labelled pair. Partition the possible internal degrees of the $`w=v-2`$ remaining labels into $t$ nonempty consecutive bins. Here internal degrees count edges in the graph on those remaining labels only. Record the central bit and the histogram of the $`4t`$ types consisting of the two row bits and the internal degree bin of a remaining label. Every upper cut of a real function of this information that is nondecreasing on the **graph cube** has a positive binary circuit of size $`v^{O(t)}`$. No description of the tables by a uniform algorithm is assumed.

For [the three counts in (5)](proof.md), take the bin boundaries inside $`[1,w-1]`$ from

```math
a_{ij}-1,\quad a_{ij}-2,\quad b_{ij}-1,\quad b_{ij}-2,\quad c_{ij}-2 .
\qquad (13)
```

There are at most six bins. The histogram gives the two degrees, codegree and all three counts. An exclusive neighbor has one external edge to the observed pair, a common neighbor two. For the central edge contribution use the opposite endpoint's full degree. This construction covers unrelated cutoffs and arbitrary upper cuts even when domination of the row and degree bits alone fails, as in [the matching and star example](degrees.md#why-the-second-statistic-matters).

## What a positive witness has to check

Fix a candidate accepted histogram and bit. A witness assigns to every remaining label $i$ its two proposed row bits and a proposed internal degree $`d_i`$ in its bin. It also specifies a total $m$ of internal edges. Require the histogram to be correct, the degrees to be graphical with total $m$, and all proposed one bits including the central bit to be present. On the actual internal graph of degrees $D$ and size $M$ require

```math
D_i\ge d_i,\qquad M-D_i\ge m-d_i .
\qquad (14)
```

Both are positive tests. Count edges incident to $i$ and edges avoiding $i$ separately, always within the internal graph.

These conditions suffice. Realize the proposed degrees with the proposed rows. Keep these rows fixed. Use [the order lemma (12)](degrees.md) to reach the actual internal graph. Each degree-preserving change of realization leaves the observed data unchanged, and edge additions cannot decrease the value. Now add the remaining row and central edges. Thus the actual input passes the cut. This argument accounts for dependence of third-vertex degrees on the two rows. A certificate need not describe a literal subgraph of the input.

## Reducing the graphicality check

Conversely suppose the input passes. Keep the actual rows and bit. In the internal graph, delete an edge whenever both endpoint degrees are strictly above the lower ends of their own bins. This never changes any label's bin. Stop when no such edge remains. Conditions (14) hold since a subgraph was taken. Call a vertex *tight* when its remaining degree equals the lower end of its bin, and *slack* otherwise. All slack vertices now form an independent set.

At any tight vertex let its load be the number of its neighbors in the slack set. We can make these loads differ by at most one within every group of equal tight degree, with no change to any degree or to slack independence. If equal-degree tight vertices $u,v$ have loads differing by at least two with $u$ larger, take a slack neighbor of $u$ missed by $v$. Since $v$ has more tight neighbors, take a tight neighbor of $v$ missed by $u$, distinct from both by excluding their mutual edge from both counts. Exchange the two edges. The sum of squared loads falls strictly. This proves termination. The new realization still satisfies (14), which depends only on degrees and total edge count.

Thus there is a complete witness of the following special form.

* Each of the at most $t$ tight degrees has at most two consecutive loads. Specify the multiplicities by degree and load. At a tight vertex of degree $l$ and load $c$, the degree inside the tight set is $`l-c`$. Check that this tight degree sequence is graphical. Its multiset is determined by the specified multiplicities alone, so inadmissible choices can be omitted nonuniformly, before seeing the input.
* A slack vertex of degree $`d_i`$ has that entire degree into the tight set. It remains to realize a bipartite graph with the prescribed tight loads and slack degrees. This graph and any realizing graph inside the tight set use disjoint pairs. Their union is a valid internal graph on the specified labels. Permutations within the assigned classes cost no gates.

## A constant number of bipartite inequalities at fixed bin count

Sort the tight loads $`c_1\ge\cdots\ge c_a`$. Require equal sums on the two sides and

```math
\sum_{j=1}^k c_j \le \sum_{i\ {\rm slack}}\min(k,d_i).
\qquad (15)
```

Only the final indices of runs of equal loads need to be tested, at most $`2t`$ indices. Between such indices the left side is linear and the right side concave, with equality at zero. This is the [Gale–Ryser criterion as stated in Theorem 2.4](https://arxiv.org/pdf/1507.08212#page=4).

For completeness, necessity follows by counting incident edges at a prefix. For sufficiency take a bipartite graph of maximum size subject to all given degrees as upper bounds. If a tight-side row is deficient, start there and follow missing edges toward the slack side and present edges back. Reaching a deficient column would give an augmenting path. Otherwise let $S$ be the reached rows. Every reached column is full with all its neighbors in $S$. Every unreached column sees every row of $S$. Thus the total from $S$ equals the right side of (15) at $`k=|S|`$, and is strictly less than the sum of the prescribed loads of $S$. That sum is at most the left side, a contradiction. Equal totals then also fill every column.

## A binary gate bound

For each pair build internal incidence and avoidance count tables for all $w$ labels by two positive gates per prefix entry. At most $`4v^5`$ gates suffice per pair. All input-dependent conditions in the following construction are positive wires from those tables or original bits.

Enumerate the central bit, $m$, an accepted type histogram and, for each tight degree, a base load and two multiplicities. Allow zero in either multiplicity. The number of choices is at most $`2v^{7t+2}`$ for $`v\ge4`$. Hardwire the tight graphicality check, the load breakpoints, and consistency of $m$ with half the tight internal degree sum plus the sum of the loads.

For each choice process the $w$ labels in a fixed order. A state is a Boolean wire asserting the existence of a partial assignment with the following totals.

* The $`4t`$ type counts and $`2t`$ tight load multiplicities used so far.
* The slack degree sum and the at most $`2t`$ sums on the right of (15).

Each count has fewer than $v$ possible values and each sum fewer than $`v^2`$. There are at most $`v^{10t+2}`$ states per layer. Start with the zero state gated by the proposed central bit if it is one. A transition chooses the two row bits and a degree $`0\le d_i\lt w`$, which determines its bin and whether it is tight. For a tight label also choose one of the two loads. The at most $`8v`$ choices per state each require only the previous wire, up to two proposed row bits, and (14). OR into the corresponding next state. The changes of the totals depend only on the proposed values. All checks of final multiplicities, equal sums and (15) are restrictions on the accepting state indices. No negated input test is used.

Including the ORs over accepting states and all enumerated choices, a generous upper bound per cut, besides the count tables, is

```math
P_t(v)=256v^{17t+8}.
\qquad (16)
```

Completeness follows from deletion and balancing, soundness from (14) and graphicality. The graph realizations are existence witnesses. The circuit contains only the fixed state transitions, thresholds and Boolean combinations. The one-cutoff [adjacent-threshold proof](adjacent.md) is a separate, smaller implementation in its stated case.
