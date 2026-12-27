# An algorithm below all positive powers of the logarithm

At size $`n\ge1`$ put $`k=\lceil\log_2(n+1)\rceil`$, the binary digit length of $n$. We want at least $k$ starts of each sign on one labelled simple undirected graph of maximum degree at most $`D(n)`$. The fixed sentence $\theta$ uses only two variables, equality, adjacency and the singleton of the start. Labels cannot be read.

**Result.** For the cap $`D(n)=\lceil\log_2(k+1)\rceil`$ there is one deterministic algorithm polynomial in the unary bound per fixed sentence, both for exact sizes and through the bound. In fact this holds for every nonnegative integer cap computable in polynomial time on unary inputs with $`\max(2,D(n))=k^{o(1)}`$. Caps may oscillate. For a fixed rank bound $`q\ge3`$ an explicit sufficient condition whenever $`D=D(n)\ge3`$ is that eventually

```math
 k\gt V_{q-1}(D),\qquad V_j(D)=1+D\sum_{a=0}^{j-1}(D-1)^a . \qquad (1)
```

The cap is external. A fixed computational description is used at every size. Neither a rate of growth nor the running time exponent needs to be supplied. All algorithms reject zero. For inclusive inspection run the exact test at each positive size through the horizon using that size's own parameters.

## First check the cost of enumerating one ball

Use [the degree review](../logic-check-degree/review.md) at `99dcd500cdd93afb29bfef609abd23738844d0ed` of [the size comparison](../logic-synth-degree/sizes.md) at `19d696ed377e8dfcbc99e6f085cee1feb6da1e44`. Write $M$ for the number of nonisolated vertices, $`I=n-M`$ and

```math
 B=\sum_{a=0}^{q+1}D^a,\qquad K=B+D+2 .
```

All isolates give one answer by symmetry. Hence $`M\ge k`$. For the double logarithm eventually $`k\ge K`$, $`D\ge2`$, $`k\ge3`$ and $`n\ge2Bk+5`$. The small nonisolated case in the review is then impossible. For each $`i=0,1,2,3`$, try all rooted connected graphs of size two through $B$, maximum degree at most $D$, radius at most $`q+1`$ about the root. Test the root with $K$ disjoint edges and $i$ isolates adjoined. Record its possible signs. Accept if for some $i$ both signs occur, or for $`i=3`$ some sign is opposite the isolated answer on just the edges and three isolates. The review proves necessity by taking the induced ball. For sufficiency take $k$ disjoint copies per desired root, using the same capped isolate count, increasing three to $k$ if needed for the isolated sign. Fill remaining space by edges and at most one path on three vertices. The comparison applies separately at every designated start on this shared graph.

Enumerating each size $v$ uses at most $`v2^{\binom v2}`$ rooted edge tables. Testing costs polynomial time in $`B,K,|\theta|`$ by full scans, including table writing. This gives $`2^{O(B^2)}`$ times a polynomial. At $`D=\lceil\log_2(k+1)\rceil`$ we have $`B^2=O_q((1+\log k)^{2(q+1)})=o(k)`$. Thus all this work fits a polynomial in $n$ since $`2^k\le2n`$. Runtime tests suffice. Enumerate directly at $n$ if the displayed size or count conditions fail, which happens only finitely often for this cap. This proof also works for fixed rank with $`D^{2(q+1)}=O(k)`$ and $`D\ge2`$. The logarithmic cap $`D=k`$ fails even $`k\ge K`$. Merely reducing to a ball of polynomial size in $k$ does not bring its edge-table enumeration within the budget.

## Two separate edge components as a finite test

Here is a sharper argument for (1). A **seed** is a finite graph with two distinct named points giving opposite answers when each is used alone as the start. They are either both nonisolated or one is isolated and there are at least three isolates. There must also be two disjoint components each consisting of one edge, avoiding both named points.

Existence of a seed is effectively decidable at a cost depending only on $\theta$. Use a separate singleton predicate for each named point, the four endpoints and, if needed, two additional isolates. They are disjoint. Require the whole neighborhood of each endpoint to be its nominated partner. Require the appropriate statuses and the two opposite answers. All are ordinary two-variable conditions. The singleton predicates are for this auxiliary decision only. To see a computable finite bound, use the [small-model construction with flags](../logic-synth-minority/small.md) at `f38bdbf0abce50027f38075eff4eb6259878de41`. With $s$ flags and $`u\ge1`$ quantified occurrences after normalization in a branch of the test, there are at most $`(s+1)2^u`$ unary truth types. Retain unique types and witnesses for their true bits. For each repeated type make three pools of $u$ representatives. Copy incidences to unique types from original representatives. For other required distinct witnesses use a slot per bit in the next pool cyclically, targeting the first pool from retained points. This avoids conflicting pair prescriptions. Fill remaining pairs by realized bits of the respective types. Self witnesses use the diagonal. Every required bit has its witness and every prohibited witness is still absent. Thus $`C=\max\{(1+4u)(s+1)2^u\}`$, with the maximum taken over the complete products for the finitely many branches, suffices. Take $`C\ge3`$. The rebuilt seed may have large degrees. We only use it when $`D\ge C`$.

### Comparing starts before and after adding components

Fix one actual start $x$. Call a vertex live if nonisolated. The following two conditions suffice to preserve all sentences of rank $q$ after adjoining any disjoint collection of components without isolates.

1. Some live vertex is outside the radius $`(q-1)`$ ball about $x$.
2. For each vertex $z$ some live vertex outside the radius $`(q-2)`$ ball about $x$ is distinct from and nonadjacent to $z$.

These conditions hold also in the enlarged graph. In the second test a newly added $z$ can use an old remote vertex. Distances across components are infinite. Match the entire old root component and all isolates by identity. With $i$ further quantifiers allowed, also match any two live vertices that are both farther than $i$ from the respective root. As $i$ decreases the relation weakens. Start with the first choice of a variable. The identity matches the root component and isolates. Any remaining choice can be met by condition 1 with $`i=q-1`$.

For a later move with $`i+1`$ quantifiers left only one point is retained. Preserve equality by repeating it, if requested. Copy any chosen isolate or point within radius $i$ by identity. A retained point outside radius $`i+1`$ cannot be adjacent or equal to a point within radius $i$. For a live choice outside radius $i$ adjacent to a retained point within radius $`i+1`$, copy it in the common component. If the retained point is farther away, its mate is live and any neighbor is live and outside radius $i$. Finally a distinct nonadjacent live choice outside radius $i$ can use condition 2 since $`i\le q-2`$. All replies work both directions. Equality, adjacency and the singleton agree. Induction through Boolean operations and quantification gives the comparison. [Lift.lean](Lift.lean) proves the two-way refinement for these choices under the stated matching and space hypotheses.

For $`D\ge3`$ and $`q\ge3`$, $`M\gt V_{q-1}(D)`$ suffices. At depth $`j\ge1`$ the number of new vertices is at most $`D(D-1)^{j-1}`$ by following shortest paths without immediate reversal. Condition 1 follows at once. For condition 2 discard the radius $`(q-2)`$ ball and a closed neighborhood. Their union has size at most $`V_{q-2}(D)+D+1\le V_{q-1}(D)`$ because $`D(D-1)^{q-2}\ge D+1`$.

### Necessity and sufficiency

* With $`M\gt V_{q-1}(D)`$ and $`k\ge3`$, select one start of each sign, using only live starts if possible. If one sign needs an isolated start there are at least $k$ isolates. Adjoin two edge components. The comparison applies to each selected start separately, giving a seed.
* Given a seed of size at most $C$, use $k$ copies of its live subgraph and keep its isolates once. If one sign relies on isolates, add $k$ more. The original selected live point in each copy keeps its answer, since the two separate edge components of that copy witness both conditions. At an isolated start they do so as well. Changing an isolate count of at least three preserves all answers. After excluding a possible isolated start, at least two indistinguishable isolates remain to match either equality or distinctness from the single retained variable. Arbitrary additional live components preserve the answers by the comparison. For $`D\ge C`$ and $`n\ge k(C+1)+2`$ all copies fit, with at least two positions left over for the edge and path filling described above.

Take $q$ to be at least three and at least the actual rank. For $`D\lt C`$ use the reviewed exact algorithm with cap $D$ held constant throughout its auxiliary comparison. There are only finitely many such caps, so the maximum of their per-description polynomial bounds is polynomial. For $`D\ge C`$ use the seed bit when (1) and the size and count tests hold. Otherwise use direct enumeration. Under (1) the latter branch runs only finitely often per fixed description. The seed enumeration, control arithmetic, all exceptional searches and input writing count toward total time. This proves the assertion. For every cap tending to infinity under (1), the exact answer eventually equals the same computable seed bit.

## Where the argument stops

For $`r\ge1`$ let $`\theta_r`$ assert that the start is live and every live point is within distance $r$ of it. Its rank is $`r+1`$, using $r$ iterated neighbor operations on $F$ under a single universal quantifier. A seed cannot exist since the remote edges would prevent any positive answer.

Take the graph of $r$-tuples from $b$ letters, adjacent if they differ in exactly one coordinate. It has diameter $r$, degree $`r(b-1)`$ and $`k=b^r`$ vertices. At $`k\ge4`$ add isolates to size $`n=2^{k-1}`$. Exactly $k$ starts pass, and at least $k$ fail. This works at degree of order $`k^{1/r}`$, matching the exponent in (1) for $`q=r+1\ge3`$. With $`r=1`$ the clique of size $k$ works even at degree $`k-1`$. Removing or adding a single isolate changes neither the pattern nor its votes while there are many isolates, but crossing a power of two changes $k$. The sparse case therefore cannot simply be discarded at $`D=k`$. This is a limit of the copying argument, with no time lower bound implied.

## Checks

[lift.py](lift.py) compares all one-name refinements through $`q-1`$ rounds after the free first choice, using the [pinned refinement implementation](../logic-synth-degree/local.py). Over all simple labelled graphs through six vertices with vertex zero as root, ranks two through four give 101,601 tests. Both conditions held in 26,778. All preserved the sets of refinements on adding two detached edges. Another 517 checks through five vertices copied the live part three times, added five live points and enlarged already abundant isolate sets. The isolated root next to a four-clique defeats condition 2 alone. The center of a three-arm subdivided star defeats condition 1 alone. Both actually change rank-three answers. Ten tuple-graph controls check the diameter obstruction, using three representative isolates. Integer size tests cover ranks three through thirteen.

Lean 4.19.0 checks `RootedLift.View.step` and `RootedLift.firstMoves` using `propext`, `Classical.choice` and `Quot.sound`. The interpretation as arbitrary formulas, elementary volume bound, finite model construction and time analysis are hand proofs.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree
python3 -B "$p/lift.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Lift.lean")
```
