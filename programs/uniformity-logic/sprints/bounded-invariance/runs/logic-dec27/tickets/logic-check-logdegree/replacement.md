# A second certificate for the logarithmic degree test

This is an independent check of the witness-size step in the [pinned upper direction](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/upper.md). I use a direct change of edges on the same universe. It suffices to preserve the answers at a chosen list of starts, including all required starts of both signs. This avoids deciding the existence of a small seed.

Fix the input sentence $`\theta`$ of rank at most $q$, taking $`q\ge2`$. The graph is simple and undirected, and labels are invisible. For a positive size $n$ let $`k=\lceil\log_2(n+1)\rceil`$. Every vertex has degree at most $k$. A live vertex has positive degree. Define

```math
 B=\sum_{j=0}^{q+1} k^j,\qquad A=2kB+4.
```

The sum bounds each ball of radius $q+1$ by counting walks. In particular $A$ is polynomial in the binary length $k$ for fixed $q$.

## Changing the graph simultaneously for all starts

Suppose the graph gives at least $k$ true and $k$ false evaluations with the singleton reset at each start. Mark exactly $k$ points of each sign for the proof. Keep every isolate. If there are at most $A$ live points keep the entire live graph. Otherwise keep the **induced** subgraph on the union of the radius $q+1$ balls of all marked live starts. It contains at most $2kB$ vertices. Every retained live point stays live, since a nonroot keeps a predecessor on a shortest path and a root keeps its neighbors. This argument allows intersecting balls and saturated degrees.

On the remaining live points erase all edges, including edges into the retained subgraph. Make disjoint edges, using one path on three vertices if the number is odd. There are at least five points to fill, hence at least two components. This case has $`k\ge2`$ because $k=1$ implies $n=1$. The replacement has exactly the original size, live set and isolates, and it still meets the cap.

## Why the votes survive

Fix any one of the marked starts $r$, possibly isolated. Use its original balls $`N_i`$ for $`0\le i\le q`$. They agree in both graphs. In fact **all incidences** at a vertex of $`N_q`$ are unchanged because we kept one more layer. At an isolated start this holds by isolation. Say a point is far at level $i$ if live and outside $`N_i`$.

For each $`i\lt q`$ and any point $z$, in each graph there is a far point distinct from and nonadjacent to $z$. In the original, remove the ball and the closed neighborhood of $z$, costing at most $`B+k+1\le A`$ live points. In the replacement take a new component avoiding $z$. This proves the `spare` hypothesis of [Preserve.lean](Preserve.lean) on both sides. Adjacency out of $`N_i`$ stays in $`N_{i+1}`$. These are exactly the geometric assumptions used there.

With $i$ moves remaining, match identical points or two points far at level $i$. Also preserve equality and the edge between the two assigned points. On replacing a variable, only the other point is retained. For a move from $i+1$ to $i$ the responses are as follows.

* A repeated choice repeats its mate. If the retained point is near or isolated, copy the new choice, since every incidence at the retained point agrees.
* If the retained points are far at level $i+1$, a chosen neighbor is live and far at level $i$. Take any neighbor on the other side. A distinct far nonneighbor can use the spare point. A near or isolated choice can be copied, since it is distinct from and nonadjacent to either retained point.

The singleton agrees in every match. The responses work in both directions. `Preserve.compare` inducts through equality, adjacency, the singleton predicate, negation, conjunction and existential rebinding of either name. `Preserve.root` starts both assignments at $r$. For sentences the initial assignments have no effect. Applying this separately at each marked start of the **same** replacement proves both vote bounds. No preservation of the answers at unmarked points is assumed.

## What the nondeterministic verifier needs

Guess an explicit live graph on at most $A$ points, an isolate count, a number of detached edges in binary and a flag for one extra three-vertex path. Include the case of no filler. Require all counts nonnegative, their sum with component sizes exactly $n$, and enforce liveness, simplicity, symmetry and the degree bound on the explicit graph and the components. It is harmless for an explicit component also to be an edge or path.

Evaluate on the explicit graph and path with at most three of the identical edge components and at most three isolates. For any start, reserve its own component if it belongs to either truncated class. A correspondence on components need only remember that reservation and the components of the two variables. On rebinding, at most the reserved component and one other are still in use. Match a new component to a fresh one of the same kind and keep the endpoint correspondence on retained edges. This works both ways at arbitrary rank, including when fewer than three copies were present and all were kept.

Count every explicit point and path point once. If there are $I$ isolates, weight one isolate by $I$ when positive. If there are $e$ detached edges, weight one of their endpoints by $2e$ when positive. Transitivity on these identical components and the preceding correspondence justify the weights. Thus every successful certificate supplies a real graph of size $n$, and the construction supplies a certificate for every yes instance.

The guessed bits, formula tables on the representative graph, scans and binary arithmetic have a computable polynomial bound in $k+1$ per fixed sentence. For instance one may guess an adjacency matrix of side at most $A$, tabulate each subformula for at most the square of the representative size many assignments per start, and scan all possible values on every quantified lookup. Direct tape sweeps add only fixed polynomial overhead. This bound includes computing the rank and writing the certificate. It is the small nondeterministic test needed for the inclusive clock argument in the [review](review.md). The graph construction, multiplicity reduction and costs are hand proofs. The Lean file proves the semantic change lemma under the explicit geometric assumptions.
