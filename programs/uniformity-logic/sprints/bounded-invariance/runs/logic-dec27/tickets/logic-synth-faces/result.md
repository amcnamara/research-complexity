# Every positive sublinear threshold admits both inspectors

**Candidate under symmetry, with a comparison for proof.** Fix any positive integer-valued threshold $f$ computable in polynomial time on unary inputs with $`f(n)=o(n)`$. One deterministic algorithm, polynomial in the unary size per fixed sentence, decides both of the following problems. The sentence is ordinary two-variable first-order logic over equality, adjacency and a first-vertex singleton. The graph must be connected, planar, simple, undirected, bipartite and everywhere of degree three. Neither a bipartition nor an embedding is visible.

* At prescribed size $n$, is there **one** such graph on which at least $`f(n)`$ different first vertices give each truth value?
* Through bound $N$, is there a successful positive size $`n\le N`$, using the threshold at that size?

Both reject input zero. The exact answer on odd orders is always negative. On even orders it is **eventually constant**, with a computable eventual bit independent of $f$. For a given $f$, there is a computable bound on the onset as a function of the sentence exactly when $`f(n)/n`$ tends to zero with a computable modulus on even orders. The [late-exception construction](late.md) gives a fixed polynomial-time unary $f$ for which no such bound exists.

## A finite test for the eventual bit

For quantifier rank $q$ use $`r=q+1`$ and $`B=\sum_{i=0}^r3^i`$. A rooted ball includes the induced edges. Call a sign available if some class graph of size at most $`8B`$ has a first vertex giving this sign, at least five vertices outside its ball of radius $q$, and an edge with **both** ends outside its ball of radius $r$. These conditions are decidable by finite enumeration. Let $P$ mean that both signs are available, possibly on different small graphs.

The [face construction](faces.md) yields a pointwise statement stronger than an eventual one. For every integer $`k\ge1`$ and even $n$ with

```math
 n\ge16Bk+12 ,
```

existence at size $n$ with at least $k$ starts of each sign is equivalent to $P$.

**Necessity.** In a graph of size at least $`B+5`$, every root has a proper ball of radius $r$ and at least five vertices outside radius $q$. Take a root of each sign. Complete each of the two induced balls separately with punctured cubes, preserving all its distances and edges through $r$. At least seven new vertices lie beyond that radius, including two adjacent vertices. The two-name comparison preserves the root's truth. Each completion has size at most $`8B`$. Thus necessity actually holds from $`B+5`$ onward, regardless of the value of $k$.

**Sufficiency.** Take $k$ separate copies of each available witness. Use only the specified exterior edges and their replacements for successive joins. The total order is even and at most $`16Bk`$. The even remainder of at least twelve is an available filler. Join it once more along an exterior edge. No protected ball changes and the final size ensures the supply of distant points. The two sets of designated roots are disjoint, so this one connected graph supplies both lower bounds. Other vertices can have either sign.

## Algorithm and costs

For a positive even input compute $`k=f(n)`$. If $`2k\gt n`$ reject. If $`n\ge16Bk+12`$ use $P$. Otherwise enumerate at size $n$, evaluating the sentence at every vertex on each candidate and counting the two signs. This decision uses the given value of $f$, with no monotonicity test, search for an onset, or advice. The through-bound version loops over positive sizes up to the input using this same rule.

For an explicit enumeration at size $v$, try all $`2^{\binom v2}`$ symmetric loopless labelled tables, test degrees, connectedness and two-colorability, and test planarity. Even trying the two cyclic orders at every vertex of a cubic graph suffices for this last test. Follow directed incidences around the faces and require the connected rotation system to have Euler characteristic two. Thickening vertices and edges and capping the boundary circles gives the orientable surface for that rotation, which is a sphere exactly in this case. The rotations certify membership only. For each first vertex, subformula tables over pairs of elements evaluate the two-name formula by ranging a quantified name over all elements while retaining at most one other. All these tests, ball searches and counts take polynomial time in $v$ and sentence length per table and rotation, even charging scans of the tables.

Parsing the description, computing $B$, and enumerating through $`8B`$ cost a computable function of the sentence alone. Computing $f$ and its full output, comparing binary integers and reading or writing unary lengths are charged. For fixed sentence, sublinearity gives $`32B f(n)\lt n`$ eventually. For $`n\ge24`$ this implies the displayed packing bound. Only finitely many sizes ever reach the unrestricted enumeration branch for this description. Their maximum cost is a finite constant, even when the algorithm cannot compute a bound for the last such size in advance. Summing the pointwise costs and even writing each unary input anew is polynomial in $`N+1`$ for fixed description. The return is a single bit.

Inclusive inspection also permits a computable preprocessing bound for each fixed promised $f$. If $P$ is false, exhaust just the sizes below $`B+5`$. If $P$ is true, enumerate in order to the first success, guaranteed to exist. This total procedure returns the first size or emptiness and can count its own steps. Compare its output with the unary bound. In particular a threshold dip can make the first success earlier than the packing test predicts.

## Exceptions and the exact-half comparison

For example, take the two-name test that every point lies within distance four of the singleton, obtained by four neighborhood extensions. On the fourteen-vertex graph made by joining two punctured cubes, the two vertices opposite the deleted ones have eccentricity five and the other twelve have eccentricity four. Indeed their distances between the two halves are minima of routes through corresponding weight-one vertices when the deleted corners are $000$. Within a half the distances are at most three. Between halves, a route of length at most four exists unless both vertices are $111$. Take $`f(14)=1`$, $`f(n)=n`$ at all other positive orders through 46, and one thereafter. A radius-four ball has at most $`1+3+6+12+24=46`$ vertices. Thus the only successful size is fourteen, even though the eventual bit is negative.

The first broken step in the [bounded-degree transfer](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md) is extension within the class. Trimming loses cubicity and separate copies with arbitrary padding lose connectivity. The face criterion and exterior joins repair those steps. For exact half the sufficiency proof fails at a different point. It controls only the designated vertices. On [an explicit family](late.md) every sublinear threshold eventually succeeds at even sizes while fewer than half the vertices can be true on any input graph. The decision is to use sublinear tests as the algorithmic comparison for the pending exact-half investigation. This result alone gives no verdict on hardness of exact half, proof-system existence or a separation of complexity classes.

[Evidence, source comparison and replay](evidence.md)
