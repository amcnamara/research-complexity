# A small control with all K3 pins must violate graph homomorphism preservation

**Decision on [transfer](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/OBLIGATIONS.md), candidate.** Fix either value of any named coordinate and count positives at every remaining Hamming weight. Requiring all these counts to match K3 defeats the [padding construction](https://github.com/amcnamara/research-complexity/blob/f392324934a6ce12e8f5139ae5482f4c1592a691/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-layers/result.md). There is further rigidity even if the rest of the function is redesigned.

* If the graph inputs enter through a single Boolean value, their ballot must retain the full local HALF-CLIQUE profile and every local pin. Every retained subtree ballot also has its original local profile and pins. This is [a polynomial reconstruction](recovery.md) independent of circuit size. It implies exact recovery of the graph ballot if it preserves homomorphisms.
* **Without any ballot assumption**, a polynomial-size positive control must fail homomorphism preservation on a set of graph sections whose probability we bound below. The bound below only needs the sum of the graph pivotal polynomials. It applies even when the graph interacts with the tree throughout the circuit.
* A separate [limit on reductions](packing.md#a-general-certificate-ceiling-for-the-coloring-requirement) comes from the number of sound negative certificates. Replacing absence of a clique by the stronger promise of a coloring puts these reductions below the disjoint-copy capacity attainable for exact HALF-CLIQUE.

A control is one increasing Boolean function on the original labeled cube. Count every physical binary AND and OR and unary NOT including input negations once. Depth, fan-out and redesign are unrestricted. Constants and wires are free. The circuit must be correct on the whole cube of its own output. The result excludes classes of controls before comparing any certificate prices. It leaves open an arbitrary label-sensitive small control with larger signed costs. No increase of the current K3 NOT budget follows.

The [signed comparison](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#two-prices-with-and-without-semantic-certificates) minimizes the number of nonzero terms and the sum of absolute coefficients separately in exact real sums for either output color. It allows merging and cancellation, either requiring each term to force that color or allowing arbitrary cubes. A small positive control matching the pins and exceeding these costs would defeat lower bounds nondecreasing in the costs at fixed data. The exclusion here applies regardless of those costs, including when terms can use shared gate tests. It supplies a necessary condition on such a counterexample. It does not turn signed prices into circuit lower bounds.

## A quantitative test on the actual graph coordinates

Use the [fixed parameters](recovery.md#why-one-graph-bit-suffices-even-with-a-redesigned-context). There are $`Q=\binom{w}{2}`$ graph bits $Z$, with $`w=\lfloor\sqrt{n/8}\rfloor`$, two seed branches on $`r=2m(2^j-1)`$ bits in total and padding. The root takes majority of the two branch bits and the indicator of a $`k=\lceil w/2\rceil`$ clique. By [equation (1)](recovery.md#the-observations) the control ignores all the padding. Call its section at tree assignment $x$ the graph function $`F_x`$.

A graph homomorphism is a vertex map sending every edge to an edge, between simple graphs on the same $w$ vertices here. Preservation means that an accepted graph can only map to another accepted graph. This includes vertex permutations, edge additions and identification of nonadjacent vertices. Mere relabeling symmetry is weaker.

**Theorem.** At each sufficiently large length there is a common bit bias
```math
1-16/w\le p\le1-1/(8w)
```
depending only on the target. Under this independent bias the tree assignments $x$ satisfying at least one of the following conditions have total probability at least
```math
\eta=\frac{(16w)^{-jm}}{32w}=2^{-o(w)} . \qquad (8)
```

1. Some accepted graph maps to a rejected graph in $`F_x`$.
2. For some integer $`w/67\lt t\le w-w/2048`$, $`F_x`$ accepts all graphs containing a $t$-clique and rejects all $`(t-1)`$-colorable graphs.

For **any** such control computed with size $s$ and at most $q$ NOTs, even one section satisfying condition 2 gives
```math
\log_2(s+2)=\Omega\!\left(\max\{\log w,(w/2^q)^{1/4}\}\right)
```
by [the separator argument (5)](packing.md). With the additional sparse matching premise the exponent term becomes $`w/2^q`$ by [the two-vertex projection (6)](packing.md#a-literal-projection-with-two-vertices-per-flag). In particular a polynomial-size positive control must violate preservation on tree assignments of mass at least $`\eta`$. The same conclusion holds at polynomial size when $`w/2^q=\omega((\log w)^4)`$, or $`\omega(\log w)`$ with the extra premise. This is an existence and mass statement at one bias. It gives no constant fraction guarantee at uniform bias.

### Finding an influential bias

Write $C$ for the graph mean as in (4). At the lower endpoint the union bound gives
```math
C(1-16/w)\le 2^w \exp\!\left(-16\binom{k}{2}/w\right)\lt1/4
```
eventually, since $`\binom{k}{2}\ge w^2/10`$. At the upper endpoint the expected number of missing edges is at most $`w/16`$. With probability at least $`7/8`$ there are fewer than $`w/2`$ missing edges. Deleting one endpoint per missing edge then leaves a clique of size at least $k$. The mean value theorem supplies a bias in the stated interval with $`C'(p)\ge w/32`$.

In a branch $`T_{j-1}`$, a single path fixes the branch to either desired value by setting the local seed at every visited node, including the leaf, to that value on all its inputs. This fixes $jm$ bits. The local seed and chosen child outvote the other child. The two branches thus disagree with probability at least
```math
p^{jm}(1-p)^{jm}\ge(16w)^{-jm},
```
by forcing the first to one and the second to zero. Since $m$ is polylogarithmic and $`j=O(\log n)`$, $`jm\log w=o(w)`$.

Only a disagreement makes a graph edge pivotal in K3. The control has exactly the same $`G_Z`$ from (1). Draw a tree assignment, a full graph and an independent uniformly chosen edge. Write $`G^-`$ and $`G^+`$ for the graphs with that edge fixed absent and present respectively. On the control,
```math
\Pr[\,F_x(G^-)=0,\ F_x(G^+)=1\,]
=\frac{G_Z(p)}{Q}
=\frac{\Pr[\,\text{branches disagree}\,]\,C'(p)}{Q}
\ge 2\eta. \qquad (9)
```
The sampled value at the chosen edge is immaterial. Monotonicity makes the signed difference of conditional means exactly a crossing probability.

### Most sampled graphs suffice

Let $Y$ be the number of missing edges. By independence,
```math
\Pr[\,Y\gt32w\,]\le2^{-32w}(1+(1-p))^Q\le2^{-32w}e^{8w}.
```
On the complement of this bad event, $`G^-`$ misses at most $`32w+1`$ edges. It contains a clique of size at least $`w^2/(w+2(32w+1))\ge w/67`$. Indeed in a random ordering take each vertex preceding all its nonneighbors. This is a clique. Its expected size is the sum of reciprocals of one plus the missing degrees, giving the bound by Cauchy–Schwarz.

The missing edges also contain a matching of size at least $`w/1024`$ except with exponentially small probability. Otherwise the endpoints of a maximal matching cover all missing edges and can be enlarged to a set of size $`d=\lfloor w/512\rfloor`$. Its complement is a clique. The union bound gives
```math
\binom{w}{d}p^{\binom{w-d}{2}}
\le \exp\!\left(\frac{w\ln(512e)}{512}-\frac{w}{20}\right)
```
for large $w$, since $`d\ln(ew/d)`$ is increasing up to $w$. Forcing the sampled edge present destroys at most one edge of this matching. Using a separate color per remaining pair and per singleton shows $`G^+`$ is colorable with at most $`w-w/2048`$ colors eventually.

The two exceptional probabilities together are $`e^{-\Omega(w)}\lt\eta`$. No independence from pivotality is assumed. By subtraction in (9) the good pivotal events have probability at least $`\eta`$.

### A cut in the clique sizes

Fix any good pivotal event. If the section preserves homomorphisms, let $t$ be the smallest integer such that it accepts every graph with a $t$-clique. This exists at or below the number of colors of $`G^+`$. A coloring maps $`G^+`$ into any clique of that size. Rejection of $`G^-`$ forces $`t\gt w/67`$. If any $`(t-1)`$-colorable graph were accepted, it would similarly map into every graph with a $`(t-1)`$-clique, contradicting minimality. Thus the section satisfies condition 2. Otherwise condition 1 holds. Projecting the events to tree assignments can only increase probability. This proves (8).

If the control is vertex-relabeling invariant in every section, a failure in condition 1 can be witnessed by **one fold**. Identify two nonadjacent vertices, unite their neighbor sets and leave the vacated vertex isolated. Any homomorphism factors into such folds of its fibers followed by a permutation and edge additions. Only a fold can decrease an increasing invariant output. This is one test for proposed alternatives to the previous control.

## Two further checks on interpretation

**Whole-layer thresholds cannot repair the previous construction.** On each global layer the pins give the count and the sum of each named bit over accepted words. If a control is a linear threshold on this layer, even with coefficients specific to it, summing the separating affine form forces word agreement there. Indeed the total signed discrepancy weighted by the form is zero, whereas each disagreement contributes strictly positively after moving the cut off the finite set of scores. This is the standard [Chow uniqueness argument](https://www1.cs.columbia.edu/~rocco/Public/stoc08-full.pdf#page=1) restricted to a layer.

Fix opposite branch paths as in (9), and set $`e=\binom{k}{2}`$. Let $u$ count the missing edges of a complete balanced $`(k-1)`$-partite graph on $w$ vertices, so $`u=O(w)`$. On **every** graph weight from $e$ through $`Q-u`$ both HC colors occur, by extending a clique or deleting edges from this partite graph. Each color has the same per-edge centroid there by transitivity, excluding a threshold. The remaining outside bits can take any weight from zero to $`n-Q-2jm`$. Thus no matched control can be threshold on even one entire global layer in
```math
[\,jm+e,\ n-jm-u\,].
```

**Homomorphism preservation is a genuine extra condition.** Permute the graph edge positions so that the preimage of one clique edge set consists of $e$ edges of a bipartite graph. This is possible since $`e\le\lfloor w^2/4\rfloor`$. Graph edge transitivity gives identical local pin polynomials, so using the permuted ballot in the unchanged K3 host preserves every named pin. On any branch disagreement an accepted bipartite graph maps to a single edge with isolates, which is rejected for $`k\ge3`$. No separator threshold exists on these sections, since one edge already defeats threshold two and bipartite acceptance defeats every larger one. This counterexample is as costly as K3 under input renaming. The pins do not force an arbitrary control to obey the graph condition.

**Remaining decision.** A cheap counterexample to an increasing translation of exact signed support or coefficient mass would have to evade both the [local reconstruction](recovery.md) where applicable and the unconditional section test (8). The price comparison for such general controls remains open. A distinct next test is to allow arbitrary mixing of tree and graph bits with each graph section invariant only under permutations of vertices. Determine whether preserving the named pins permits the required fold failures on the mass in (8). See [source checks and replay](checks.md) for the verification boundary.
