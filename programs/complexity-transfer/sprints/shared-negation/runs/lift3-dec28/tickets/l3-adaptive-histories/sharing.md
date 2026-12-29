# Allowing some proof occurrences to share a vertex

The [short proof test](extraction.md) cuts an unfolded tree. The [width test](width.md) identifies all used occurrences of the same physical wire. There is also a tradeoff with **partial** identification. This can retain the advantage of sharing one heavily used old port while allowing some repeated ordinary reads to be separated.

## Cost

Use the [producer experiment](merge.md#common-experiment) with the [matching list and parameter condition](extraction.md#obtaining-a-small-cut-from-short-proofs) of (2). At each required history use one eligible untouched copy and the pruned joint proof obligations. Allow any finite acyclic representation of their high proofs. Each vertex names a physical or virtual producer and proves it by its actual gate rule, with leaves as in the producer theorem. Separate vertices can name the same wire. A vertex can supply many consumers. The physical circuit charge is unchanged.

Assume this representation has a tree decomposition of width $`b_0`$ at most polylogarithmic in $P$. Count source **vertices** of the representation. Suppose there are at most $rn$ ordinary sources for the selected copy and at most $K/256$ sources for the extra ports of the current history. The second count may include just one vertex per added input even with arbitrarily many uses. We may also use the stopped producers from the short proof test, with $p$ arbitrary names and a fixed alphabet of $w$ additional candidates. Count sources and width on the remaining representation. The stops are high leaves there, with proofs having no ordinary read in the selected copy.

Under the coverage and stage hypotheses of [the scaling calculation](scaling.md#consequences-for-one-implementation), including (6), another valid choice of its factor is

```math
 F=R(b_0+1)+p+w/\ell .
```

If a fixed polynomial list of sets of physical names contains a superset of size at most $`b_0+1`$ for each needed bag, one may instead take

```math
 F=R(1+b_0/\ell)+p+w/\ell .
```

The list may be common within the same classes allowed for crossing records. These claims use the enlarged matching list in the sense of designating heavy positions as in (2). No extra exponent restriction (7) is needed here. In return the bound on extra **source vertices** must hold. Even for one vertex per extra port it can cease to follow once the number of stages exceeds $K/(1536k)$. The [width test](width.md) alone is then useful.

## Derivation

Attach a new leaf to a containing bag for each counted source vertex, marking it at that leaf alone. Make the bag tree binary with duplicates as in the width test. Split into connected pieces by the ordinary marks exactly as in [the tree cut](extraction.md#select-one-set-of-pieces), with at most $2rK$ cuts and fewer than $n/K$ ordinary marks per piece. Designate the pieces with marks for earlier extra ports as contaminated. They meet at most $n/256$ ordinary positions.

At each cut retain the bag at **one** of the two incident ends. Call the union of all these bags $B$. Exclude from the choice of endpoints all ordinary positions whose source vertices meet $B$. This loses at most $`2rK(b_0+1)\le n/256`$ positions eventually, since $`K\le n^{1/(256r)}`$ and $`r,b_0`$ are polylogarithmic. Membership of a vertex outside $B$ is confined to a single piece, by connectedness of the bags containing it.

Use $`S_i`$ for the set of pieces receiving marks for ordinary position $i$, and $`h_i`$ for their sum of degrees in the piece tree. The same bounds $`\sum_i |S_i|\le rn`$ and $`\sum_i h_i\le4rn`$ apply. Exclude $`h_i\gt1024r`$ at a cost of at most another $n/256$ positions. Group pieces to load $n/(128r)$ as before, declaring all $`|S_i|\gt16r`$ heavy. After discarding the three excluded sets, the matching has at least $`n/32-3n/256\ge n/64`$ light pairs with disjoint piece sets. Choose the most frequent $`S_i`$ of the second endpoints as in the short proof test. Color these pieces blue and all others red.

Give a representation vertex blue color only if all its containing bags are on the blue side. This keeps every extra port red, since its own mark is on the red side. The surviving split endpoints have their required colors since they avoid $B$. The number of cut edges between blue and red pieces is at most $1024r$. For a crossing in the proof graph the red vertex has a bag on the blue side, since the wire's endpoints occur together. Its bags also meet the red side. Thus it belongs to a bag on a color-changing cut by connectedness. Even when vertices are copied, the crossing name is that vertex's producer or one of its at most two physical children. This gives $`O(r(b_0+1))`$ directed names, or $O(r)$ choices of bags and $`O(r(b_0+1))`$ bits in the fixed-list case. Restore the stopped producers with red proofs, paying only the earlier stopping price. The producer theorem applies to the resulting high certificates. All repeated demands refer to the same original gate rule.

## Why allow partial identification?

For a diagnostic, let $n$ positions be indexed by a square grid. Form a high AND of the positions read in row order and another in column order, each by a sequential chain, then join their outputs. At many points insert clauses using a common previously added port. Unfolding can use that port at every position. Retain one vertex for the port but separate the two occurrences of each position. The two chain proofs with their final AND form a tree apart from this port. Adding the port to every bag of a width-one tree decomposition gives width at most two, two ordinary source vertices per position and one extra source. Identifying all position inputs can change the graph substantially. For example, in the variant with one chain for each row and each column, contracting those chains and their input connections yields a complete bipartite minor because each input vertex links its own row and column. The same contractions can be made on the respective segments of the sequential chains, deleting edges between successive segments. This diagnostic concerns representation of a supplied proof. The proof may simplify, and the example alone gives no decision on both residual signs.
