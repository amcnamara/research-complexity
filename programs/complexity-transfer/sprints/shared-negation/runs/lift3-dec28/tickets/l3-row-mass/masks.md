# Saving arbitrary masks on fresh regions

**Candidate · circuit.** Retain the [static test](price.md) at `f34a5a71caa62241dd217c8037032368e14e84dd` but remove the individual-row requirement. On a step one can restrict each newly used region to **any** mask. Keep the actual positive and require a strict drop. Grouping several fresh regions into one step is allowed. Denote the worst orientation's best surviving mass for at least $M-H+1$ steps by $`\sigma_H`$. The test fixes the exterior throughout. There is one circuit and an integer $`r\ge2`$ independent of order and law such that for **every** row law and every $`1\le H\le M`$,

```math
 \sigma_H\le O_r\!\left((H/M)^{1/(r-1)}\right).                \qquad (13)
```

Consequently the worst total loss at an individual budget, allowing a law chosen after seeing the circuit and budget, is between $`\frac{1}{r-1}\log_2(M/H)-O_r(1)`$ and $`\log_2(M/H)+O(1)`$ bits. The upper guarantee on loss follows from the row case even if negative witnesses are required. The exact profile (12) still concerns individual rows.

## Programmable filters and their price

Keep the ordered split host, singleton charge, exact closures and physical cost as in [the setting](law.md). Use the same logarithmic regions as in [the guaranteed run](runs.md), with their size constant $C$ chosen first. Their internal edge counts are bounded by $`C_2\ell`$ for a fixed $`C_2`$. Put $`d=\lfloor2\ell\rfloor`$. Choose a fixed $`r\ge2`$ with $`r(d+1)\gt C_2\ell`$. Reduce the fixed $`c\gt0`$ in $`M=\lfloor cP/\ell\rfloor`$ so the exterior has enough distinct internal edges to specify $r$ full reference masks per region, one bit per port per mask. Indeed these need $`O(rM\ell)`$ bits and [the exterior count](price.md#one-circuit-can-bar-a-chosen-row-in-every-region) gives at least $`2v-4|U|`$. The law and miss budget are chosen after this circuit. Only the hostile orientation will depend on them.

For a mask $Z$ on region $i$, let $`S_i(Z)`$ be the affine space of internal binary edge assignments, zero at the boundary, meeting the local affine hulls of the enabled tuple lists. Allow the empty space. A physical row below $Z$ with boundary zero gives a point. One must take care with intersections. We only use

```math
 S_i(Z\cap X)\subseteq S_i(Z)\cap S_i(X).
```

Construct a monotone flag for each programmed $Z$ by the [shared-seed test](plateau.md#a-single-physical-test-for-all-masks) at `ba2a023f313e906ed6f7ff85bfdd636183110104` on this region with boundary zero. At a valid exterior its two guarantees on the current regional input $X$ are as follows.

* A hit supplies a point of $`S_i(X)`$.
* A hit is guaranteed if $`S_i(Z\cap X)`$ is nonempty and its dimension is at least $`\dim S_i(Z)-d`$.

Indeed a uniform point of $`S_i(Z)`$ then belongs to the smaller space with probability at least $`2^{-d}`$. For $`n_i`$ ports, $`(2n_i+1)2^d`$ seeds suffice simultaneously by a union bound over all $`2^{2n_i}`$ pairs. Even with a separate cubic circuit per seed, $`O(rM\ell^4 2^d)=O(P^3\ell^3)`$ binary gates suffice. The exterior carries both signs of the reference, never the signs of the live mask. OR the flags for region $i$, requiring the exterior nonempty condition $A$ in the flag. Empty reference spaces contribute zero on valid program inputs.

Use (11), filling every hit region to the high input with the same exterior conflict guard $E$. Only one extra NOT is used. The negative argument still works. The covering equation at a vertex is affine, hence holds also at the chosen local hull point. Replacing common table entries by constants at the common internal addresses and zero boundary addresses preserves the charge on every tuple in a filled region. Outside the region no enabled tuple sees a change, by the guard. The interior lists need not contain the actual chosen point. Positives stay positive by inclusion. With the reviewed width-seven source, total cost is $`O(P^6)\le P^8`$ and the NOT count is at most $`\lceil\ell\rceil-16`$. For a different source the additive gate bound is $`O(P^3\ell^3)`$ including the extra NOT, subject to fitting the cap. The factor two on word budget preserves a hypothetical $`2^k=o(P)`$.

At the fixed background, if **every** newly saved mask hits at least one reference then the input to the old circuit is unchanged. From each strict step take one representative mask missing all its references. Thus a trajectory with at least $M-H+1$ steps gives an event specifying containment of regional rows in masks on all but at most $h=H-1$ indices. Its probability bounds the actual terminal mass from above. On each specified index every reference flag must miss. We shall bound **all** events of this kind simultaneously. These events need not agree on a unique row where they intersect.

## Recursive choice of the exterior

Fix $`\mu`$ and $H$. For an integer $`b\ge2`$ define $`m_1=H`$ and $`m_j=bm_{j-1}+h`$ for $`j\ge2`$. Consider the following inductive assertion at level $j$. We have

* an event $B$ of original rows, with its unnormalized mass $`\mu(B)`$,
* a set $J$ of at least $`m_j`$ available indices,
* masks $`Z_i`$ for $`i\in J`$ containing the restricted rows of every member of $B$, with $`\dim S_i(Z_i)\lt j(d+1)`$.

Omit zero-mass nodes. With at most $j$ reference slots per available index, the masks can be programmed so every event $D$ specifying row containment on all but at most $h$ indices and missing the programmed tests wherever specified satisfies

```math
 b\,\mu(D\cap B)\le(j-1)\mu(B).                              \qquad (14)
```

The rows counted by the law need not always have zero boundary for a region. In this assertion use events requiring a **regional raw row**, including the boundary zeros. When applying it to actual trajectories those zeros are forced on every surviving original row by the fixed neighboring incidences. There is no edge joining two regions. At the root take $`Z_i`$ full, which contains even the unrestricted projections, and $B$ the whole law. At a child the zero boundary on its available set follows from the selected event.

Program $`Z_i`$ on all of $J$ in the first slot. At $j=1$ a nonempty intersection at a specified index would witness a point of $`S_i(Z_i\cap X_i)`$ with loss at most $d$. At least one such index is specified, so the required miss precludes intersection.

For $`j\ge2`$ consider every event missing just these first-slot tests on its specified indices in $J$. Starting with $B$, remove disjoint parts as follows. While some such event contains more than $`\mu(B)/b`$ of the **remaining** mass, remove its intersection with the remainder as one child. The threshold always uses the original node mass. There are fewer than $b$ children. Record the selected event's masks $`X_i`$ on the specified indices for that child. On each such index in $J$, $`S_i(Z_i\cap X_i)`$ is nonempty because of an actual contained regional row. The miss forces

```math
 \dim S_i(Z_i\cap X_i)\le \dim S_i(Z_i)-d-1\lt (j-1)(d+1).
```

Allocate $`m_{j-1}`$ **distinct** such indices to each child, disjoint between children. This is possible greedily since each child excludes at most $h$ of the indices and $`|J|\ge bm_{j-1}+h`$. Recurse on that child with the intersection masks at these indices and the remaining slots. No slot is used by two children. The entire tree programs **one** exterior before the physical trajectory. No branch of it is chosen at circuit evaluation.

Any event avoiding the finished tests also avoided the parent tests, so its intersection with the leftover part has mass at most $`\mu(B)/b`$. On each child (14) bounds its intersection by $(j-2)/b$ times that child's mass. Add over the disjoint partition to obtain (14). This proves the induction.

At the root $`m_r\le 2Hb^{r-1}`$ by summing the geometric progression. Choose $`b=\lfloor(M/(2H))^{1/(r-1)}\rfloor`$ if this is at least two. Then (14) gives $`\sigma_H\le(r-1)/b`$. Otherwise the bound one suffices for (13). The law can concentrate on a tiny class, choose a different representative at every step or allow a different local mask at every region. The only allocation cost in the proof is the fixed slots times the **number of indices**, even when many nodes are visited while preparing them.

**Limit.** If a later step edits a region already below all its tests, it need not produce a new missed region. More generally the proof applies to any descending trajectory in the static background whose final word misses all programmed tests in at least $M-H+1$ distinct regions. Repeated drops after just a few regions become available are outside this conclusion. No bound on those drops is obtained by counting the references.
