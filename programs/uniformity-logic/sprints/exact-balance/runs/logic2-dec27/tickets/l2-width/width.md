# From exact balance to a lower bound on every witness

WIDTH · [Question](../../../../SPRINT.md) · [Grammar bound](grammar.md) · [Square compiler](rows.md) · [Checks and attribution](checks.md)

Fix a two-name first-order sentence $`\theta(E,F)`$ before choosing the size. Work on finite simple undirected graphs of maximum degree at most three. Let $`S_k`$ be the positive sizes of graphs of treewidth at most $k$ in which exactly half the singleton interpretations of $F$ satisfy $`\theta`$. All the interpretations use **one graph**. Write $S$ for the unrestricted spectrum in this degree class. Zero is rejected.

**Candidate bound.** A computable number $`Q_\theta(k)=2^{O_\theta((k+1)\log(k+2))}`$ is given below. For each $k$ and each $`n\in S_k`$,

```math
 n\gt 2^{Q_\theta(k)-3}
 \quad\Longrightarrow\quad
 \exists d\ge1\ \forall j\in\mathbb N,\quad n+jd\in S_k . \qquad (1)
```

In particular suppose $S$ contains no infinite positive-step arithmetic progression. This includes **every subset** of $`\{2cs^2:s\ge1\}`$ for fixed positive integer $c$, since the gaps between successive allowed sizes diverge. For every $`n\in S`$ and every balanced witness $G$ at $n$,

```math
 n\le 2^{Q_\theta(\mathrm{tw}(G))-3},\qquad
 \mathrm{tw}(G)=\Omega_\theta\!\left(\frac{\log\log n}{\log\log\log n}\right)
 \quad\text{along unbounded accepted sizes}. \qquad (2)
```

Indeed put $`L=\log_2\log_2 n`$. The first inequality implies $`L\le C_\theta(k+1)\log_2(k+2)`$ at $`k=\mathrm{tw}(G)`$. If $`k+1\lt L`$, replace the last logarithm by $`\log_2(L+1)`$ to invert. Otherwise the lower bound already holds. The constants are fixed by the sentence. Sparsity only on a selected subsequence of $S$ does not suffice. Once (2) holds, it holds also for any subfamily of the witnesses.

For the actual reviewed square construction, [the common width calculation](rows.md) improves (2) to $`\sqrt{2n/c}+O(1)`$, including for an elementary size predicate. That calculation uses cell geometry unavailable from a bare spectral identity.

## Exactly one letter per vertex

Use one extra colour bit $P$. Replace every atom $F(t)$ by $t=z$ for a fresh variable $z$, renaming bound variables as necessary, and form

```math
 \Phi=\forall z\,(P(z)\leftrightarrow\theta[F(t)\leftarrow(t=z)]) .
```

For any fixed graph this forces one unique colouring. Extra variables and colours are internal to the analysis. No success predicate is supplied to the original sentence. Count colours externally, so the balance condition requires no MSO definition.

Take $K=k+1$ named slots. Use finite rooted terms read from leaves upward. A leaf is empty. Introduce a fresh isolated vertex with a bit at a vacant slot, add an edge between distinct live vertices, forget an occupied slot, or join two terms with identical coloured live slots. At a join take disjoint copies and identify precisely the corresponding live vertices. Disallow repeated edges, inconsistent overlaps and degree overflow. Require an empty root. The occupied slots give bags, of size at most $K$. Every vertex has connected occurrence set, and every edge has a bag with both endpoints.

Conversely root any decomposition of width at most $k$, add empty ends, and resolve branching by copies of a bag at binary joins. Along each edge remove departing vertices before adding entering ones. Assign slots from the root down, retaining slots on overlaps and giving new vertices vacant slots. The connectedness condition allows reuse on disconnected occurrences by **different** vertices. Insert each edge once in a bag containing its endpoints. Copy the colour of each actual vertex everywhere it appears. These finite operations preserve the width and recover the graph.

Emit $G$ or $B$ for the bit on a bottom-up forget. A nonempty connected set of occurrence bags has exactly one bag nearest the root. Its outgoing edge to the parent is the unique forget of that vertex. At joins only live vertices are identified, so already emitted counts add without correction. A repeated forget of the same slot removes different vertices. Charging introductions instead fails already on a three-vertex path. Join two edges with the centre live in both branches and reuse the other slot for the two ends. Mark success by having two distinct neighbours of the singleton, expressible with two names by separately rebinding the other name inside each neighbour test. Two introductions of the successful centre and one per unsuccessful end give an erroneous tie. The actual counts are one and two.

## Counting states without an unspecified logical blowup

Let $p$ be the quantifier rank of $`\Phi`$. Use the following generous constants for the subcubic class.

```math
 D_r=1+3(2^r-1),\qquad
 R_i=(3^i-1)/2,\qquad
 R=R_p,\qquad T=1+pD_{2R+1}.
```

A ball of radius $r$ has at most $`D_r`$ vertices. At the root, the histogram of rooted coloured induced radius-$`R`$ balls, with every count capped at $T$, determines $`\Phi`$. Here is a direct evaluation argument for this choice of constants.

* Smaller-radius histograms follow by truncating types, summing and capping. Keep the induced union of radius-$`R_i`$ balls about the chosen vertices, with their positions, when $i$ further nested quantifiers remain. For Boolean operations keep this information, and evaluate atoms on the positions.
* For a quantifier put $`r=R_{i-1}`$, so $`R_i=3r+1`$. Each candidate within $2r+1$ of an old position and its entire $`r`$-ball are visible. Their distances in this range are correct because shortest paths lie in the stored union. Enumerate these candidates directly.
* Farther candidates have $`r`$-balls disjoint and nonadjacent to all old $`r`$-balls. For each type, compare the capped global count with its count among the near candidates. The latter is at most $`pD_{2r+1}\lt T`$, so strict excess is exactly the condition that a far candidate exists. Adjoin one disjoint representative per available type. Recurse on the shrunken old balls with each possible choice. This yields the truth of the quantifier and also handles the first choice when no old positions exist.

At a partial term let $U$ be its live set. Store

1. the induced coloured graph within distance $2R$ of $U$, with the current slot map, up to isomorphism preserving slots and bits,
2. the capped histogram of radius-$`R`$ types centred **strictly farther** than $R$ from $U$.

These are sufficient even when counts have saturated. Introducing an isolated vertex adds one component to the stored graph. Adding a live edge and gluing at a join leave each old distance to the live set unchanged. A new path to the live set must reach it before using a new edge or entering the other part. Thus join the stored graphs exactly on the slots and add the histograms with capping. Old far balls cannot acquire any new vertex or edge within their radius. Repeated live edges and the degrees of live vertices are visible since $`p\ge1`$. On forgetting, the live set shrinks. Recompute the smaller $2R$ region inside the old one. All newly far centres were previously within $R$, so their entire $R$-balls are still in the **old** stored graph. Add their types to the histogram before pruning. No capped count is ever decremented. At the empty root the histogram covers every vertex. Illegal operations have no transition.

For $`D=D_R`$, take $H$ and $N$ and the state bound as follows.

```math
 H=(D+1)^2\,2^D(D+1)^{3D},\qquad N=KD_{2R},\qquad
 Q_\theta(k)=(N+1)^{1+K+3N}\,2^N(T+1)^H .
```

For $H$, overcount by naming at most $D$ vertices, recording the size, root, bits and three neighbour entries per vertex with blank allowed. For the partial graph use at most $N$ vertices, record the size and $K$ entries for the slot map, and allow one capped counter per possible type. This proves the claimed growth. Effective construction can enumerate reachable summaries starting from the empty leaf and closing under the operations, using finite isomorphism tests. Even enumerating permutations on two stored regions of size $`O_\theta(K)`$ and trying all pairs of states fits $`2^{O_\theta(K\log(K+1))}`$ time for fixed sentence. The rank-dependent setup can be enormous.

## Applying the grammar bound

Regard states as grammar variables and transitions as rules from the parent to the ordered children with the indicated forget letter. Allow precisely the accepting states as starts. Conversely each production retains an operation witness, so a derivation builds an accepted term. The grammar state includes live colours. Thus its $`q\le Q_\theta(k)`$ states satisfy the second [threshold theorem](grammar.md). Every balanced derivation exceeding the cutoff starts a positive-step progression in this same grammar. This proves (1) and (2).

The qualitative argument in the [opening control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) also works. Parikh images give effective semilinearity of the two counts. Intersect with the diagonal, project to the sum and remove zero. A unary semilinear set is ultimately periodic. An extra fixed MSO graph condition can be enforced by taking a product with a tree automaton. Indeed vertices are represented by their unique forget events, a bag occurrence is linked to its forget by a same-slot path without a vacancy, and edges are witnessed at edge operations. These tests are MSO-definable on finite terms, as path membership is definable by closure under parent steps. Edge quantification, if used, can refer to the unique edge events. Translate the fixed condition and use the usual Boolean and projection construction on finite tree automata, checking singleton tracks for individual variables. The grammar bound uses the **product** state count. The displayed elementary estimate uses the first-order test and degree cap alone. No analogous regularity follows for an arbitrary external restriction.

## Decision boundary

At fixed width the counts up to any supplied $n$ can also be computed by a finite monotone iteration. There are at most $`q(n+1)^2`$ state and pair entries. Each full pass tests at most $`O(J(n+1)^4)`$ child combinations for $J$ productions. Use at most one more pass than the entry count, with logarithmic-size count coordinates. Even linear scans for table access cost polynomial time in unary size at fixed grammar. This addresses existence **at the restricted width**. For a square spectrum each fixed width eventually rejects all accepted sizes of the unrestricted problem.

There is no premise that an arbitrary deterministic algorithm on $`1^n`$ must build a graph, decompose one or enumerate feasible count vectors. The [waiting machine](rows.md#the-decision-control) defeats such a charge. Park the width approach for decision unless a separate implication survives this control. General realization of overlapping neighbourhoods at a prescribed size remains open.
