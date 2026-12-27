# Arbitrarily long blank scans with guesses

**UPDATE · candidate hand argument.** Starting at a blank cell a machine may guess how long to walk before advancing a bit. There need not be a finite set of destinations. The displacement of a fixed read-only portion can nevertheless be changed within a suitable arithmetic progression, with a bounded amount of room at each end. This permits a comparison across different positions on one accepted word.

## Walks with fixed letters

Fix the $Q$ states of the local machine and the $L$ bits of a clean unit cut just after its last advance. Assume all its reads are blank. Form a directed multigraph with

```math
V=(L+1)Q,\qquad A=2QV+2Q^2+1,\qquad K=3A.
```

There is a vertex for each pair of input offset and state. From offsets below $L$ use every legal transition on the current bit and blank work symbol that leaves the blank unchanged. Its edge advances the offset by zero or one and has weight in $`\{-1,0,1\}`$ equal to the work step. There are no edges from offset $L$. The weight of a walk is its displacement. Every simple directed cycle has length at most $Q$, since the input offset cannot decrease.

A walk from the initial vertex of the unit to the prescribed final vertex gives legal local choices from any starting position for which the translated walk stays on blanks. It never tests the following input symbol. We will also use walks between intermediate vertices of this very graph.

## Large displacements

Suppose there is a walk of displacement $`d\ge A`$ between two given vertices. There is an integer $`1\le p\le Q`$ such that for every $`e\ge A`$ with $`e\equiv d\pmod p`$, a walk exists between the same vertices with displacement $e$ and all partial sums in

```math
[-A,e+A].
```

Delete simple closed subwalks successively until the remaining walk is simple. That remainder has weight at most $`V-1`$. Some deleted simple cycle therefore has positive weight $p$, at most $Q$. It can be based at a vertex visited on the original walk. Deletions can expose a cycle that was not consecutive on the original walk. Its edges still form a legal cycle of the graph.

Split the **original** walk at one occurrence of that base vertex. Shorten each piece while preserving its endpoints and weight modulo $p$. This takes fewer than $`pV`$ edges per piece by deleting repetitions of a vertex with the same cumulative residue within that piece. Call the resulting total weight $a$. Then $`a\equiv d\pmod p`$ and $`a\lt 2pV\lt A`$. Between the two shortened pieces insert $`(e-a)/p`$ copies of the positive cycle. The partial sums during the two pieces are within $`pV`$ of the start and end respectively. The cycle bases increase from the end of the first piece to the start of the last, and a cycle strays at most $Q$ from its own base. This proves the bound. Reflect all weights to get the negative version.

## Small displacements

For $`|d|\lt A`$ retain the exact displacement. We can realize it with partial sums in

```math
[\min(0,d)-K,\ \max(0,d)+K].
\qquad (1)
```

If the original walk stays in this interval, keep it. Otherwise suppose first it reaches a height $`y\gt\max(0,d)+K`$. Split there. The prefix and suffix have displacements $y$ and $`d-y`$ of opposite signs and both have magnitude at least $A$. Obtain periods $p$ and $q$ from the large displacement argument on the two pieces. Choose $z$ with

```math
\max(0,d)+A\le z\lt \max(0,d)+A+pq,
\qquad z\equiv y\pmod {pq}.
```

Replace the two pieces by walks of displacements $z$ and $`d-z`$, respectively. Both magnitudes qualify and both congruences hold. The joined walk has the right endpoint vertex and displacement, with partial sums between $`\min(0,d)-A`$ and $`z+A\le\max(0,d)+3A`$. A downward excursion uses reflection. This proves (1) in all cases. No bound on the length of the original path is involved.

## Exchange across all blank gaps

Call a work site protected if its distance from a site ever changed on the entire path is at most $K$. On an initially blank tape there are at most $`(2K+1)W`$ protected sites for $W$ changes. Consider all units whose footprints, **including the two cuts**, lie within one component of the complement. Such units are clean. Every site in the interval between their endpoints, extended by $K$ on both sides, is permanently blank. In particular the extensions may use some protected sites but can never reach a changed one.

Classify each such unit by its entry and exit control states and one of the following fields.

* For $`|d|\lt A`$, give $d$ exactly.
* For $`|d|\ge A`$, give the sign, one witnessing period $p$ and the residue of $`|d|`$ modulo $p$.

The total number of classes across the **whole path**, including different components, is at most

```math
R=Q^2\left(2A-1+Q(Q+1)\right).
```

Take a donor from any nonempty class. Use its $L$ input bits at a receiving unit in that class. For a small displacement apply (1) to the donor. For a large displacement apply the donor's progression with the **receiver's** displacement. Either way the new path starts and ends in the receiver's exact work positions and states and stays inside the indicated permanently blank interval. Its number of pauses can differ. The tape is unchanged. There is no dependence on the next bit, and the step before a unit is either absent or the previous unit's last advance.

Set aside one donor per class and independently substitute it or do nothing at every remaining unit. Each replacement preserves its two cuts and the work tape. The distinct unit words give different input words for every choice of replacements. If there are at most $`2^H`$ accepted words at this length, the number of these units is therefore at most $`R+H`$. The case of no changes anywhere uses this argument on the entire line.

Only a path in the original transition relation is required for a substitution. A loop through the same control state on a held bit is legal, and the chosen path need not have appreciable probability. A free initial advice tape could invalidate permanent blankness.
