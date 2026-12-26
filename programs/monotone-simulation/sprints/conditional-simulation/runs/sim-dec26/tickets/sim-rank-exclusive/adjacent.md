# Positive tables for one labelled cutoff under graph monotonicity

Fix one labelled pair and a degree cutoff $a$ that may vary with the pair and the test. At the pair allow **both** whole-neighborhood counts and the common-neighbor count at $a$, together with the degrees, bit and codegree. The other endpoint may be included or excluded in either whole-neighborhood count. We give a positive implementation of every upper cut of a real map of these statistics which is nondecreasing when graph edges are added. A coordinatewise assumption on the displayed statistics is unnecessary here.

## The hidden degree test

Let $W$ be the $`w=v-2`$ labels outside the pair. At each $`z\in W`$ record its two row bits $x,y$ and the two bits

```math
[g_z\ge r],\qquad [g_z\ge r+1],\qquad r=a-2,
\qquad (9)
```

where $`g_z`$ is its degree inside $W$. These four bits give a type ordered by coordinatewise comparison. Record also the central bit separately. All these bits are positive. The histogram of types together with the central bit determines the observed statistics. At a common neighbor qualification uses the first degree bit. At an exclusive neighbor it uses the second. At an absent label neither is needed. The contribution of the opposite endpoint, if counted, follows from the central bit and the row lengths.

**Claim.** If the central bit grows weakly and the labels outside the pair can be bijectively matched so all four type bits grow weakly, the summand cannot decrease. The claim is on attained histograms.

First relabel the other vertices according to the matching. This does not change the pair value. Add any missing row or central edges to reach the two new rows, leaving the old internal graph unchanged. This is a graph increase. Now the required qualification threshold on every label is fixed. Use $r$ at common neighbors and $`r+1`$ at exclusive neighbors, and choose $r$ for absent labels too. By (9) the set of qualifying labels only grows between the old and new internal graphs at these fixed thresholds. The lemma below connects the two qualifying sets by comparisons witnessed by nested internal graphs. With the rows fixed, each qualifying set determines a single value. Thus graph monotonicity proves the claim even when a comparison uses a different realization of an intermediate set.

## Two adjacent thresholds

Let $`w\ge8`$. Give each label of $W$ a fixed threshold in $`\{r,r+1\}`$ for its degree in the simple graph on $W$. If $`A\subseteq B`$ are two attainable sets of labels meeting their thresholds, increasing values that depend only on the qualifying set satisfy $`f(A)\le f(B)`$. It suffices to realize a chain of qualifying sets from $A$ to $B$, with each consecutive comparison witnessed by some two nested graphs. The witnesses at a common intermediate set may differ.

Complementation replaces threshold $l$ by $`w-l`$, flips qualification and reverses inclusion. Thus we may assume $`r\le(w-1)/2`$. For $`r\lt0`$ all flags are constant. For $`r=0`$ only the nonisolated status of threshold-one vertices matters. For the application one can use the second bit of (9) at **every** label and take cliques on the two nested sets of nonisolated labels. More generally, for the lemma, if the required threshold-one set has size at least two take its clique. For a singleton use one edge to a threshold-zero label, which exists by attainability. Keep that edge in the larger graph and add the clique on the larger required set. An empty requirement can start with no edges. These constructions do not give any unintended threshold-one qualifications.

For $`r=1`$ all thresholds are one or two. A set of size at least three can be made high by its clique. To grow into such a set, start with any realization of the smaller set and add that clique. For an empty smaller set take the empty graph. The remaining strict comparison is from a singleton $x$ to a pair $`x,y`$. Write $`t_x,t_y`$ for their thresholds. Vertices outside the pair can supply edges to the pair while staying low only if their threshold is two, and each such vertex can supply one edge.

* If $`t_y=1`$, start with $`t_x`$ such distinct outside neighbors of $x$, available by attainability of the singleton, and then add $xy$.
* If $`t_y=2`$, start with $xy$ and $`t_x-1`$ outside neighbors of $x$. Give $y$ a further distinct outside neighbor. The pair's attainability guarantees at least $`(t_x-1)+(t_y-1)=t_x`$ such labels, even if its original realization did not use $xy$.

For $`2\le r\le(w-1)/2`$ we realize every single addition to the qualifying set. Force all desired high degrees to be at least $`r+1`$ and all others to be at most $`r-1`$. Let $k$ be the old high set size, let $y$ be the new label, and put $`l=k+1`$.

**Case $`k\le r-1`$.** Place the clique on the $l$ labels. Give each of the first $k$ labels $`r+2-l`$ further distinct neighbors outside the clique. Then do the same for $y$. The degree of $y$ before its turn is $`k\le r-1`$. Use successive cyclic segments of a fixed order on the outside set to distribute the requests, continuing at the next unused position modulo the list size. No vertex requests more than $`w-l`$ distinct neighbors, and outside loads differ by at most one. The capacity bound is

```math
l(r+2-l)\le (w-l)(r-1).
```

Indeed this is equivalent to $`l(2r+1-l)\le w(r-1)`$. The left side is at most $`r(r+1)`$. For $`r\ge3`$ use $`w\ge2r`$, and for $`r=2`$ use $`w\ge8`$.

**Case $`k=r`$.** Place the clique on the $l$ labels except one edge from $y$ to the old set. Give the old label on the missing edge two outside neighbors and each other old label one. Now $y$ has degree $`r-1`$. Insert the missing edge and one outside edge from $y$. The same cyclic allocation works since the outside set has size at least two and

```math
r+2\le (w-r-1)(r-1).
```

For $`r=2`$ use $`w\ge8`$, and for $`r\ge3`$ use $`w\ge2r+1`$.

**Case $`k\ge r+1`$.** Starting with any realization of the smaller set, add the clique on the enlarged set. It gives each member degree at least $`r+1`$. No outside degree changes. The preceding cases realize all intermediate sets up to size $`r+1`$, and cliques realize all larger sets. This proves the lemma.

## Turning the order into gates

There are at most twelve types because the degree bits in (9) are nested. Test domination of a fixed histogram by testing, for each upward closed set of types, that its population is at least the prescribed population. These conditions suffice by Hall's marriage theorem. Make the old copies the left side and the actual labels the right side, joining to any dominating type. The neighbors of any set of left copies are exactly the right labels in the upward closure of its types, where the prescribed count is at least the number of chosen copies. Necessity follows by matching.

Each upward closed membership test is an OR over at most twelve ANDs of at most four positive bits, by listing types below the observed type. The population thresholds and the central bit now implement each histogram comparison. OR over all accepted attained histograms to compute an upper cut. The actual histogram witnesses acceptance, and the claim proves soundness everywhere. The pricing depends only on the fixed type count. This is a new argument beyond [the previous single common count](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/order.md), since a matched label can move between exclusive and common status.
