# Finding one-bit interfaces without the layout

Keep the [physical model and full-slice convention](pairs.md) throughout. Here is a larger common escape with joint monotone cost $`O(P^7)`$. It needs **no** small-support hypothesis or hints identifying either side of any cut.

Consider the following class of binary direction spaces on the permission positions. Take a finite tree. At each node use a binary subspace with a coordinate for each incident tree edge and any number of visible positions assigned to this node. Match the two copies of each edge bit, and project onto the visible positions, each owned by exactly one node. At each node either the dimension **or** the codimension may be at most $`d=\lfloor\ell\rfloor`$. Different nodes may use different alternatives. There is no bound on depth and no requirement of uniqueness of the internal bits. This includes direct sums, since a fixed zero edge transmits nothing, whenever the stated local bounds hold. One may also take a forest.

One monotone observation, sufficient on both full closures, has **zero changes** on every fixed-sign chain in this class at fixed detector data. This includes every individually independent path, every translation and both stationary laws even when the projection is feasible at full opening. In fact the path need not stop at the first dependency. For other spaces there is a residual [corank bound](pairs.md#independence-survives). The price includes finding the cuts on the actual data slice. The [six-position example](six.md) has no initial series or parallel pair at all.

## Which cut works

Use the binary lists, common origin and data clips of the [pair test](pairs.md#what-the-circuit-reduces), including its empty and nonbinary cases. At a stage let $K$ be the direction space on the remaining coordinates. A cut $W$ of size at least two, possibly the entire set, qualifies when

```math
 A=\pi_W K,\qquad J=\{a:(a,0)\in K\},\qquad
 \lambda=\dim A-\dim J\le1,\qquad
 \min(\dim A,|W|-\dim A)\le d.
```

In $`(a,0)`$ we write $W$ first. For $`\lambda=0`$ check feasibility on $A$ and put this bit in the running guard, then delete $W$. Otherwise choose any linear functional $f$ on $W$ vanishing on $J$ and nonconstant on $A$. Replace $W$ by the bit $f(a)$ and take the image of $K$. Enable value $b$ exactly when some $`a\in A`$ uses enabled list entries and has $`f(a)=b`$. Two local choices at the same bit differ by an element of $J$, hence extend to exactly the same exterior words. This proves exactness, also for empty lists. At every stage first apply any available [single or pair rule](pairs.md#what-the-circuit-reduces) with fixed tie breaking. Stop if neither a rule nor a cut exists. All choices depend only on data.

If the incoming ambiguous set is independent, so is the new one on live lists. A direction on the new ambiguous set with interface entry one lifts using the difference of two local witnesses, since both bit values were enabled. This difference is supported on old ambiguous positions and has the right bit. For zero use the zero difference. In the zero-interface case just append zero. These lifts preserve any nonzero image. Conversely any failed guard or final empty list rejects. Report exactly the [same guarded vector](pairs.md#what-is-reported-and-charged) using the final space and lists. Its height at fixed data is at most $`1+r_*`$ with the same live-ambiguity convention. At an independent endpoint $`r_*\le n_*-\dim K_*`$ for the final length and space. There are zero changes on one sign if no ambiguity remains. Monotonicity holds because every list map is positive and selected only by data.

## How to find a qualifying side

Obtain a systematic generator, with identity on basis columns $I$ and matrix $M$ on the rest. Form the undirected bipartite graph of $M$ between $I$ and the other positions. Denote its adjacency by $E$. Then

```math
 \dim\pi_W K=|I\cap W|+\mathrm{rank} M[I\setminus W,W\setminus I],\qquad
 \lambda=\mathrm{rank} E[W,\bar W].
```

The first equality eliminates the identity columns. For the second, add the two projection dimensions and subtract $`\dim K`$, using rank-nullity for projection to the exterior. The two cross matrices occupy disjoint row and column blocks after permutation. The dimension and the codimension of a projection can only decrease weakly on shrinking $W$, since one deletion loses at most one dimension.

If there is no crossing edge, try individual connected components. With no singleton rule left, every component has at least two positions. A qualifying union therefore gives a qualifying component. For a nonzero rank-one cut guess just an oriented crossing edge $`uv`$, $`u\in W`$, and another inside vertex $`w\ne u`$. The rank condition is exactly

```math
 E_{ij}=E_{iv}E_{uj}\qquad (i\in W,\ j\notin W).
```

Put an arc $`i\to j`$ when this equality fails. The vertices reachable from $`\{u,w\}`$ must belong to every such $W$. If they omit $v$, they themselves give a rank-one cut, by closure under all arcs and the chosen edge. A qualifying $W$ thus yields a qualifying candidate in this list. The projection dimension is given by the inside identity count plus zero or one, according to the direction of the crossing edge relative to the basis. For a component the addition is zero. Discard invalid guesses. No branch on a list value has been used.

## Why greedy reductions suffice on the whole tree class

Deleting a coordinate by projection or imposing zero there and deleting it preserves the class. Just operate at its owner. Matching and existential projection of the internal bits commute with this change, and neither local dimension nor local codimension can increase. Call either operation a coordinate minor.

The one-bit image used above is itself a coordinate minor up to renaming. Choose information positions for $J$ on $W$, impose zero there and delete them. For each exterior word that previously extended, its possible local parts formed a translate of $J$, so exactly one survives. This representative depends only on the interface bit. It is zero at bit zero and a fixed nonzero vector at bit one. Retain one of its nonzero positions and project away the rest. The no-interface operation is a projection. The pair operations are also minors, by the same argument for the sum and by deletion for identification. The gates still use the full list operations. The minor argument is only for the remaining direction space.

For a nonempty remaining space of positions with no single rule, no coordinate is fixed or free. In any tree representation discard empty trees. A leaf with no visible position either fixes its edge to zero or leaves it unrestricted, allowing shortening or projection at the neighbor. A leaf with one visible position and one tree edge must impose equality. Indeed it cannot fix its visible position or support the visible unit by itself. A nonzero visible value therefore requires edge one, and edge one cannot also allow visible zero. Replace the corresponding neighbor edge position by that visible one. These simplifications keep the local bounds. In a remaining tree with more than one node a leaf now has at least two visible positions. Its interaction with the rest is at most one bit. Its actual projection is obtained from its local space by projecting out the edge either freely or after fixing it to zero. Thus it qualifies. For a one-node tree its whole set qualifies. This proves existence at every nonempty stage. It does not presume that the circuit finds a cut of a particular representation.

## Physical cost

With $`O(P)`$ slots per data slice the following bounds count binary AND and OR gates, including routing by data-dependent indices. Use both signs on data by the weight clips. Compute both polarities of any data-only logic by exchanging AND and OR in the complementary computation. Store live coordinates separately, excluding all inactive slots.

* Each of $`O(P^2)`$ directed edge guesses needs one directed transitive closure in $`O(P^3)`$ gates by allowing intermediate vertices one by one. Reuse it for all $`O(P)`$ choices of $w$. Each resulting set, its cardinality and its inside identity count cost at most $`O(P^2)`$ by unary counting. Compute connected components once. Select one qualifying candidate by a prefix scan and multiplex its bitmap. This costs $`O(P^5)`$ per stage.
* Only for that candidate compute bases of $A,J$, the functional and the image, by binary elimination and selection in $`O(P^3)`$ gates. For dimension at most $d$ enumerate the at most $`2^d\le P`$ local choices, testing feasibility by conjunction of selected raw list flags. For codimension at most $d$ take equations for $A$ and append the bit equation if needed. Keep a table of reachable partial right sides for at most $`d+1`$ equations. Start at zero. At each position the bit zero keeps the state, bit one adds that position's column, each gated by the corresponding enabled flag. OR contributions into each new state. Compare every source-destination pair using the signed data for the column. Even this costs only $`O(P^3(1+\ell))`$ per stage. Inactive positions use a forced zero. Pad with zero equations or zero generators as appropriate. Choose the applicable table by data flags.
* The single and pair steps cost at most cubic per stage. At most $`O(P)`$ stages and $`O(P)`$ weight slices give the asserted $`O(P^7)`$ cost. The data thresholds, guards and output clips of the pair test fit this bound. Its decoder can recompute the chosen cuts from the data and check remaining feasibility using both signs of the reported lists after a second weight search. This stays within the same gate order and $`2\ell+O(1)`$ NOTs. On the class with complete reduction the data search alone suffices. A saving in NOTs for a full decision does not follow from a short vector on this class.
