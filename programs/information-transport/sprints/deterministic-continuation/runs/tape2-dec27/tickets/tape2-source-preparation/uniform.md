# Joint replay with fast preparation under the original law

**Candidate theorem.** Keep the [parameters, observation and exact model](cost.md#parameters-and-observations), in particular $`F=0^B`$, $`0\lt\mu\lt1/8`$ fixed rational and the original planted field suffix. There are **eight fixed uniform deterministic readers** with the following guarantees on every sufficiently large even exponent $n$.

* On **all** suffixes each reader completes the read and controlling marker reports in $`o(BQ)`$ steps from blank, including all earlier batch guesses, preparation and holds. Every computation continues to one exact full-domain decision. The cost of that continuation is additional.
* Outside a common set of original YES seed probability at most $`2^{-\Omega_\mu(q^3/m)}`$, **every** suffix change of distance between $1$ and $33Z$ disagrees on the observed quantities for at least one reader. They are the departure tile on each suffix advance and the list at each tile boundary of rightward marker crossings in two dedicated states. There is no restriction on how many work tiles can change together, or where their replacement data came from.
* The descriptions precede all positive constants $`c_i`$ and all bounded width multiples $`w_i`$. The time through the reports is below $`c_i BQ`$ separately on each reader. Compare through that step horizon from the start or through halt if earlier. Use the fixed, padded paths for the data passes, arithmetic and window trips of the [original readers](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#local-storage). The location of an advance inside a prescribed report window is selected by the piece being reported. The same controlling observations are present through the corresponding move horizon or halt. Tile partitions may be chosen separately for each reader and pair, with maximum width $`w_iD`$ and the same partition within a pair.

Consequently for **every** joint law retaining the original planted marginal and supported on genuine opposite labels within the radius, the sum of these eight replay failure probabilities is at least $`1-2^{-\Omega_\mu(q^3/m)}`$. This rules out even individual replay errors tending to zero, including the proposed exponentially small errors in $Q$. It holds in any growing list eventually containing the eight readers. In fact, for these readers the seed mass admitting even one jointly matching nearby NO is $`2^{-\Theta_\mu(q^3/m)}`$, as shown in [the two-sided estimate](exceptions.md). This is the mass on which replay could help, whereas a replay argument with tiny error would need success on almost the entire mass. No input is deleted, resampled or conditioned in the conclusion.

The distinction from the [previous pointwise result](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/checks.md) is important. The time guarantee here is uniform over all words of the target length. The joint exclusion is proved for a large set of references. A separate [sufficient condition for pointwise exclusion](#what-remains) is much smaller than the original table requirement.

## Two ways of grouping the same rows

Use the [graph from a short string](table.md), on a left set of size $M$ and a right set of size $`M'`$, with the $K$ traversals indexed from zero. Write $`\phi_t(x)`$ for the right partner of left site $x$ in traversal $t$. This injection takes the left block $u$ increasingly into the right block $`u+t\bmod K`$. All copies will use the same graph. For now assume its small-set property.

A complete block of input for this construction, called a group below, has length

```math
T_*=K^2 M^2 H=(KM^2)U\le Q^{15}.
```

Indeed $`K=Q/(As)`$, $H=Qs$ and $`M\le Q^6`$. All factors are powers of two. Since $`Q^{16}\mathrm{poly}(n)=o(B)`$, the suffix consists of an even number of these groups eventually. Enumerate rows of $H$ bits inside a group in lexicographic order on

```math
(t,i,x,y)\in [K]\times[K]\times[M]\times[M],\qquad [u]=\{0,\ldots,u-1\}.
```

Use four layouts, each with a reader for each parity of the group number starting at zero. Set $`j=i+t\bmod K`$. Assign the row to the sites in the table. The last column gives the order of the physical zones in the work strip for that group, comparing tuples lexicographically.

| Layout | Copy of the graph | Vertex within that copy | Zone order |
|---|---|---|---|
| First left | $`(i,y)`$ | $x$ | $`(i,x,y)`$ |
| First right | $`(i,y)`$ | $`\phi_t(x)`$ | $`(i,\phi_t(x),y)`$ |
| Second left | $`(j,x)`$ | $y$ | $`(j,x,y)`$ |
| Second right | $`(j,x)`$ | $`\phi_t(y)`$ | $`(j,x,\phi_t(y))`$ |

The left layouts have $`KM^2`$ zones each and the right layouts $`KMM'`$ each. Within a traversal there is at most one row at each site. For fixed $`(i,y)`$ the first pair sees exactly the graph edges $`(t,x)`$. For fixed $`(j,x)`$ the second pair sees exactly $`(t,y)`$, since $i$ is then determined by $`j,t`$. One first copy and one second copy have **exactly one** common row. Their labels fix $`i,y,j,x`$ and hence $`t=j-i\bmod K`$. The cyclic index gives the one-row intersection used below. Merely taking copies indexed by $x$ and $y$ would leave all $K$ traversals in that intersection.

## Excluding a small common change

At every site use both the $p$ row moments per column and the $a$ bit moments from [the priced construction](cost.md#exposing-two-kinds-of-checks). Allocate the report windows in the following group whenever present. They take $`o(T_*)`$ letters altogether. Only the last checked group without a successor needs row reports at the marker. All checked groups use the marker for the additional bit reports.

Suppose the description is the same for both runs and the two records agree on all eight readers. For each changed group apply the two moment implications. Every incident site sees at least $p+1$ changed rows and at least $a+1$ changed bits. A copy containing any changed row must therefore have more than $`V_0`$ incident sites, by [the graph property](table.md#statement). The changed rows cover at most two sites each in this copy. Thus at least $`V_0/2`$ rows change in it and at least

```math
V_0(a+1)/2
```

bits change in it. Counts on the two sides may charge the same bit twice. No change in a different copy is included in this lower bound.

Take a first copy with a changed row. Each of its changed rows meets a **different** second copy, by the one-row intersections. Each of those second copies has the bit lower bound, and the second copies partition the rows. The total distance in this group is therefore at least

```math
\frac{V_0^2(a+1)}4
  \ge \frac{Q^{17/8}}{16q^{12}}
  \gt 33Z \qquad (7)
```

eventually, since $`V_0\ge Q^{9/16}/2`$, $`a+1\gt Q/q^{12}`$ and $`Z\lt2^{18}Q^2`$. This contradicts the allowed distance. This multiplication is a count of **input differences** in disjoint sets. It never adds movements of distinct executions.

## How the description is obtained and protected

Use exactly the first $`\lambda`$ letters of the target suffix for the description of [the graph](table.md#ordered-lifts-and-a-bounded-amount-of-independence). Here $`\lambda=O(Q^{9/16}\,\mathrm{poly}(n))=o(Q)`$. All are in the first field chunk and use distinct coordinates of the original fair seed. They are jointly uniform under the given marginal, even though many of those bits recur elsewhere. The statement about the graph only depends on these first letters. No independence of the rest of the suffix is assumed. As the same graph is used everywhere, its failure probability is paid once. The [estimate allowing failed levels](exceptions.md#discarding-a-failed-level) sharpens the first-failure bound of the graph calculation.

Before that predicted batch, reserve a gap of at least $gD$ cells separate from every site. Take the first $`\lambda`$ letters once into storage by the gap. On the full target length use the two dedicated marker states to report those bits in order in rightward trips through this gap, returning in neutral states. Use only neutral states there at all other times. In particular no trip reporting any other value sends a signal through this gap. An internal tile boundary eventually exists for every prescribed width. Thus record 2 already forces the two descriptions to agree. This works before assuming anything about the other input's graph, including which sites it activates. The location and spacing of this first gap are independent of its contents.

For purposes of the rest of the prescribed input schedule, replace the first $`\lambda`$ bits by zero **locally**. Pad the start of the first row of the first group on the checking readers without additional input advances. On the other readers omit those same advances in the first unchecked copy. No window is assigned to the first group. The actual bits are saved, and they are reinserted for full-domain decision. The size test $`\lambda\lt Q\le H`$ eventually holds. On agreement the padded positions were equal already, so padding loses no change in (7).

Each reader treats the initial string as ordinary input data on every word. There is no random tape and no promise test. Each possible description leads to a correct retention and decision procedure. In particular a candidate word cannot evade the comparison by changing the description after seeing the reference.

## Sweep order and instruction count

Left and right zones have the [same storage and separation](cost.md#pricing-the-whole-batch) as before. For a traversal $t$ use the following scans.

1. First left uses a single forward sweep.
2. First right scans consecutive $i$ strips. Within one strip, process the right blocks $t$ through $K-1$, then $0$ through $t-1$. Implement each part by a full forward pass with skips and a return. The increasing injection within each block pair visits the active right sites in the required order of $x$. At each such site process all $y$ consecutively. Moving to the next strip after a return costs at most one extra strip length.
3. Second left scans the outer $j$ strips cyclically from $t$, thereby taking $i$ in increasing order. Within a strip it consumes $`x,y`$ in increasing order.
4. Second right uses the same outer rotation. For a fixed $`j,x`$ use a separate pair of forward passes with skips and returns through this $y$ strip's right blocks, as in step 2. This consumes its rows in the required order of $y$.

For the outer rotation one may do two complete sweeps with returns, processing a given $j$ strip during just one and passing over it during the other. The inner passes are local to their own disjoint strips. Thus the **sum** of the strip lengths traversed per traversal is bounded by a constant times the whole layout length. No pass over an entire layout is required for each inner strip. These are nested loops of fixed depth. Start and end marks, skip bits, activity flags and the final-pass instructions are computed in preparation. Use one pointer per site or strip entrance for each of the boundedly many types of visits. Advance an instruction pointer at its designated pass, using neutral states on returns. One can also pad to a fixed number of full local passes with activity set to zero on the inactive part. This takes $`O(K)`$ instruction bits per site. Looking up and updating those pointers within a zone is covered by a scan of the zone. Advance the local traversal index once per traversal even on inactive sites. Keep their missing raw slots padded with zeros. No counter of size depending on $n$ travels in finite control.

The number of sites of any one reader per group is at most $`2KM^2=2T_*/U`$. Thus the costs for traversals and windows from the [priced estimates](cost.md#exposing-two-kinds-of-checks) still apply. For the **one** terminal group the bit-by-bit row report is at most

```math
O_\mu(KM^2(g+1)D(1+p\lceil H/q\rceil q))
   =O_\mu(Q^{16}\,\mathrm{poly}(n))=o(BQ).
```

The all-site bit reports still satisfy (3). The description gap takes $`O_\mu((1+\lambda)(g+1)D)`$ steps plus a sweep back to the gap. Crossing several gaps on a repositioning sweep uses neutral states. These bounds include the count of all copied letters, skips, padded slots, holds and returns.

## Generating and placing every instruction

Use the [successive batch schedule](cost.md#pricing-the-whole-batch) without advice. On a prefix ending just before a predicted batch take the same preparatory steps for every suffix, then advance off the prefix into the protected input portion. After the $`\lambda`$ advances keep the next input letter on hold while installing the remaining strips. This work is charged to the new batch. Even the time **before** these holds is included. Nothing here assumes the target length is known. Any premature marker leads to exact reconstruction of the length and stored letters, retaining a partially received description if necessary. All tests involving only lengths and fit can be made before the first advance of the new batch.

For the additional field of size $`2^{8q}`$, trying all monic candidates and monic possible factors through degree $4q$ costs at most $`O(Q^{12}\,\mathrm{poly}(n))`$ steps per prediction on short registers. The smaller fields used for the moments are already priced. All these choices are deterministic. Only the current moduli and parameters are transmitted with the description.

Carry the description along the fresh strip, copying each bit across the growing zone by a return trip if necessary. A length-$`\lambda`$ region on a separate track and a mark for the next bit suffice. The travel to move past a zone is $`O((1+\lambda)(g+1)D\,\mathrm{poly}(n))`$ steps. Staging, moving or duplicating the short registers is included. Keep one copy at the initial gap. Placing across the copy regions and returning to the start also fits the same per-cell bound. At a site one has the description, the site index and all integer parameters locally. Compute its pass instructions for every $t$. Evaluate inverses by the digit computation in [the local rule](table.md#local-computation). All tests of outer and inner rotation, strip location and left indices use simple binary operations. One may recompute even the same inverse separately for every site in a run of $y$ positions.

For an explicit loose implementation, keep the mask being written in a stretch of $`O(K)`$ cells with the description and arithmetic nearby. Evaluate a single traversal by scans of this stretch and the description, moving the short register as needed. At most $`O((K+\lambda+1)(1+\lambda)\,\mathrm{poly}(n))`$ steps suffice, even with a round trip per coefficient across both regions. There are $K$ traversals per site. All scratch can be cleared before extending the strip. In particular $`K+\lambda=O(Q)`$ eventually, and the total installation time at this prediction is bounded by

```math
O_\mu\!\left(
 Q^{12}\mathrm{poly}(n)
 +B(1+\lambda)(g+1)\,\mathrm{poly}(n)
 +(B/U)K(K+\lambda+1)(1+\lambda)\,\mathrm{poly}(n)\right)
 =o(BQ). \qquad (8)
```

The last two terms are at most $`O_\mu(B Q^{9/16}\mathrm{poly}(n))`$. This uses the number of sites over **all** groups. The computation never searches over descriptions and never checks the small-set property. It works even at lengths or on inputs where the graph is poor. Use ordinary copies at small failing parameter tests. At each earlier complete predicted batch before the target apply the same time bound to its own first letters, however atypical, and skip its terminal reports if the marker is absent. Histories are shared through advancing off $F$. The [geometric sum](cost.md#exposing-two-kinds-of-checks) bounds the entire past by $`o(BQ)`$ as well.

The work used through the reports has span $`O_\mu((g+1)B)`$ including the reserve, scratch and earlier batches. Head displacements and symbol changes are separately bounded by the total steps just counted. A mandatory fast reporting phase imposes no corresponding upper bound on the subsequent decision. The exact fallback and time charge through halt are as in [the cost analysis](cost.md#exposing-two-kinds-of-checks). It has no further input advances and never uses the dedicated signal states. One may use the order $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$ upper bound there.

## What remains

The obstruction already defeats a proposed common law requiring the specified simultaneous replay. It does not preclude a common law charging both actual verdicts with different records. A reader seeing a different report need not reach a fast verdict. This argument changes no MCSP time exponent.

For the stronger **every-reference** version it now suffices to compute one successful description in $`o(BQ)`$ steps on the one work tape for each intended length, with the same upper envelope on previous guesses. For example $`O(Q^{16}\,\mathrm{poly}(n))`$ steps per prediction is enough. In that case generate it before the read, keep the binary string for distribution, omit the special input gap and use all positions normally. Alternatively supply a deterministic rule for the smaller graph property at $`V_0`$, with the local mask costs in (8). These are sufficient conditions. Neither the probability bound nor the earlier exponential search supplies such a deterministic choice. The [exceptional descriptions](exceptions.md#an-exception-with-genuine-nearby-nos) include ones for which a fixed digit string supports many block pairs and actual NOs survive both observations.
