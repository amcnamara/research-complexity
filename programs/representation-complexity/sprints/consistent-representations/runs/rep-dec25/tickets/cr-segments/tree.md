# Testing a fixed rooted tree on all segments at once

For the [pinned construction](https://github.com/amcnamara/research-complexity/blob/850215e34d5b103389e823bb9ff09d8edbd87c6b/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/purification.md) I count intersecting slot hulls by a tree identity and count bad masks by deleting a selected slot. I then join bounds on individual slots by row interpolation. This checks the simultaneous quantifier in the [terminal rotation test](rotation.md).

## One normalized copy

Use $`k,t,b,d,\epsilon`$ as in that test. Put

```math
 H=2k,\quad R=Ht^2,\quad m=2H(4k+1)R^2,\quad
 S=k(t+1),\quad \ell=36b,\quad s_k=2+Hm(1+\ell).
```

Give the three branches distinct two-bit headers, each with probability $`1/3`$. Group $m$ slots together for each of the $H$ groups. A slot has one selector and $\ell$ payload leaves. The header and selectors are the controls. In the signal branch alternate groups with quotas one and $t$ for the probe and the list in each layer. Use uniform independent subsets of the indicated sizes. The $S$ selected slots in chronological order have the rotation law. All other payloads are zero. In check branch $j$ for $`j=0,1`$, selectors are zero. Duplicate independent fair bits across adjacent payload pairs starting at parity $j$ in the list of payload leaves alone. Set unpaired bits to zero.

These prescriptions normalize with constant real purification bond. In the signal, the eight choices of incoming bit, outgoing bit and flag each select a scalar entry of a product of nine-dimensional rotations. Midpoint offsets and bit increments factor into plane rotations, reversing order and sign for the transpose. Use their direct sum within each layer, merge at its endpoints and emit the flag locally. Scale by $`2^{-S\ell/2}/\sqrt Z`$ once. For each flag word the path sum is coherent, giving precisely the square in $F$ after squaring. A count through $t$ and a current-slot bit direct the transitions. A skipped slot checks zeros, passes its state through and fixes the flag. Enforce each group quota, charge amplitude $`\binom m{q}^{-1/2}`$ for quota $q$, then reset the count. Thus valid masks have unique counter paths and equal squared weights. In each check branch choose the first bit of a pair at amplitude $`1/\sqrt2`$, then check equality across any intervening selector. The clock specifies when to carry that bit. The header gates these direct sums at amplitude $`1/\sqrt3`$. Bond $`144(t+1)+8`$ and binary local flags suffice.

## Two hypotheses from the same control law

Use [the amplification statement](https://github.com/amcnamara/research-complexity/blob/850215e34d5b103389e823bb9ff09d8edbd87c6b/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md#statement) with

```math
 W^t\le d,\qquad \alpha=\ln(6/5),\qquad \beta=\epsilon^2/6 .
```

For a fixed nontrivial split of payload leaves at least one chronological adjacency crosses. On its check branch the entrywise probability root matrix has a factor $`I_2/\sqrt2`$ across this cut. All other factors have Frobenius norm one. On the other two branches the operator norm is at most one, so the **mean square** is at most $`5/6`$.

Fix next an arbitrary subcubic payload tree, with terminal output a further leaf of dimension at most $W$, before drawing controls. Entries may be optimized after seeing them. If an edge separates more than $`4k`$ chronological adjacencies, one check puts more than $`2k`$ independent pairs across it. The candidate amplitude matrix, including output on the side containing that leaf, has rank at most $W$. Its normalized squared affinity is at most $`W2^{-2k}\le1/2`$. Indeed place its phases on the target root matrix, bounding the resulting operator norm by that of the nonnegative matrix. With a vector output, instead distribute each root entry in its candidate unit direction on the output leg, using any unit vector at zeros. For any column vector grouped by right input the triangle inequality bounds the image by the root matrix on the corresponding vector of group norms. Project onto the amplitude column space and use Frobenius Cauchy–Schwarz. This proves the bound in either case. The resulting mean squared affinity is at most $`5/6\le e^{-\beta}`$.

## Sparse intersections and descendant branches

Suppose every edge separates at most $`4k`$ adjacencies. Root at the output leaf. For each slot take the minimal connected hull of its payload leaves. Write $`L_v,L_e`$ for the numbers of hulls using vertex $v$ and edge $e$. Every hull crossing an edge supplies at least one crossed adjacency internal to that slot. Thus $`L_e\le4k`$. Each hull at an internal vertex uses at least two incident edges, so $`L_v\le6k`$ there and at the leaves too.

Two hulls intersect in the empty set or a tree. Counting vertices minus edges in all nonempty intersections gives the number of intersecting unordered pairs exactly as

```math
 \sum_v\binom{L_v}2-\sum_e\binom{L_e}2
 \ \le\ (6k-1)\sum_v(L_v-L_{e(v)})=(6k-1)Hm ,
```

where $`e(v)`$ is the edge to the parent with load zero by convention at the root. Each difference counts hulls starting at that vertex. The probability of selecting any prescribed pair is at most $`t^2/m^2`$, also for two slots of the same group by sampling without replacement. Thus intersections cost at most $`6kHt^2/m`$ in probability.

For disjoint selected hulls, a slot's top has a parent edge toward the terminal. Below the hull, call a child edge leaving it occupied if it leads to another selected slot. A slot with at least two occupied child edges is bad. Delete that slot from the mask and represent each remaining slot by its first payload leaf. Each remaining hull lies entirely in one component outside the deleted hull by connectedness and disjointness. Hence two representatives in distinct occupied child branches have their lowest common ancestor in the deleted hull. The union of paths from the output to all $`S-1`$ representatives has at most $`S-2`$ binary branch vertices, even after allowing long unary chains.

For each partial mask this leaves at most $`6k(S-2)`$ candidates for the deletion. If the deleted group had quota $q$, the ratio of partial to complete mask counts is $`\binom m{q-1}/\binom mq=q/(m-q+1)`$. Sum over groups and add the intersection cost. Total failure is at most

```math
 6kHt^2/m+6k(S-2)S/(m-t+1)=O_t(1/k).
```

In this counting argument partial masks run over **all** choices with that reduced quota. There is no independence assumption after rejecting intersections. At least half the signal masks therefore pass for large $k$.

## Single-slot ranks imply simultaneous segment ranks

Fix one passing mask. The signal law is supported on zero inactive payloads. Restrict the candidate to this event. Its contribution to affinity is the conditional affinity times the square root of its event probability, and zero if that probability is zero. Otherwise normalize the single restricted amplitude by that scalar. No averaging over assignments to discarded tree leaves is required.

A selected slot consists, among the remaining variable leaves, of the descendants of its top **minus at most one descendant subtree**. Indeed a foreign leaf below the top must exit by the unique occupied child edge, if any. No selected leaf of this slot uses that exit. The parent edge and the possible lower edge consequently isolate the slot in the restricted tensor, with the output always on the complementary side. Expanding these two indices gives row span of dimension at most $`W^2`$ including the output coordinate. There is no requirement on internal ordering within the hull.

For disjoint variable sets with assignments $x,y$ write the amplitude as $`f(x,y)`$ valued in a vector space of functions of **all** remaining assignments and output. If the separate ranks are $u,v$, choose actual pivot rows for each. For some scalar coefficients depending only on the displayed arguments,

```math
 f(x,y)=\sum_{i=1}^u c_i(x) f(x_i,y)
       =\sum_{i=1}^u\sum_{j=1}^v c_i(x)b_j(y) f(x_i,y_j).
```

[Segments.rows and Segments.join](Segments.lean) verify this rank step over any field. Iteration gives rank at most $`W^{2h}`$ for **every** union of $h$ selected slots. The individual bounds hold before choosing a segment. In particular all nested segments of length $`h\le t`$ in all layers have rank at most $`d^2`$ on the same normalized amplitude. Its output dimension is at most $`W\le d`$. This directly supplies the rotation test's hypotheses.

On the restricted law, TV exceeds $\epsilon$, so squared affinity is at most $`1-\epsilon^2`$ by Cauchy–Schwarz on the sum and difference of probability roots. The good signal event has probability at least $`1/6`$ under the target. Taking the supremum over entries for each control preserves the uniform non-strict bound. The second mean square is therefore at most $`1-\epsilon^2/6\le e^{-\beta}`$.

## Why the output belongs in the count

Take three cherries joined at a degree-three center. Their leaf pairs are $`(a,x),(b,y),(c,o)`$, where $o$ is the output. Use width at most two. Each cherry enforces equality of its two bits, with a scalar connection to the center. The normalized tensor is $`2^{-3/2}\mathbf 1_{a=x}\mathbf 1_{b=y}\mathbf 1_{c=o}`$. Regard $`a,b,c`$ as one slot. Omitting the output from the list of destinations would count just two exits. For fixed $o$ the row rank against $`x,y`$ is four. Against $`x,y,o`$ it is eight. The pinned argument counts the third edge and excludes this configuration. Extra leaves of other slots can be attached with constant factors by subdividing their branches.
