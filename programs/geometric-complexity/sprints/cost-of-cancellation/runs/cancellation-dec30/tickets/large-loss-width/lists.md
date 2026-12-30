# How much loss can prescribed low-dimensional directions protect?

This is a barrier for a class of additions. It counts covering spaces for edge directions. A general lift with few inequalities can have many more edge directions than inequalities.

Use the [cut chart and order of choices](walls.md). Fix $n,m$ with $`4\le m\le n`$, $k=n-m$. Suppose all edge directions of $Z$ are covered by a fixed list of $J$ linear subspaces of dimension at most $d$ each, $d\ge1$. A sum of $J$ arbitrary terms of dimension at most $d$ has this property, since on an exposed edge some summand varies and its whole exposed face is parallel to the edge. No bound on the number of vertices of any term is needed. All prices below are common exposures of $`C_n`$ and $Z$. No correction is made.

## Cost of a single surviving coordinate

If all $m$-bit images must have positive width in all directions then

```math
J\,2^{d-1}\ge 2^k.                                                  \qquad (1)
```

Fix the $k$ extra bits arbitrarily and retain the first $m$ bits. The signed group of the root has size $k+1$ and consists of the root and all fixed labels. For a given retained label $i$, the vector of entries of a target displacement across the edges from this group to $i$ is the change in $x_i$ times

```math
(1,\sigma_1,\ldots,\sigma_k),\qquad \sigma_j\in\{-1,1\}.
```

All $`2^k`$ choices occur, since an extra bit set to one complements the distance. Expose the face fixing the extra bits, then avoid all outside negative vertex differences by a generic perturbation within the target annihilator. All remaining displacements of $Z$ are target directions. If $x_i$ varies in the exposed negative face, some edge there changes it by connectivity. This is an edge of the original $Z$.

The projection of each listed space onto the displayed coordinates contains at most $`2^{d-1}`$ displayed vectors. Indeed a space of dimension $d'$ has an injective projection onto $d'$ coordinates, and so contains at most $`2^{d'}`$ sign vectors. Count opposite vectors together. Every pattern must be covered, proving (1). A zero-width direction also defeats any orthogonal-pair requirement.

## A sparse non-coordinate image against two-row protection

Use $r$ from [walls (2)](walls.md) and assume $`k\ge3r+1`$. For the two-row test it is necessary that

```math
2r J\,2^{d-1}\ \ge\ 2^{k-3r-1}.                                   \qquad (2)
```

Reserve $r$ digits for the signed reading in [walls (3)](walls.md), two product digits per position, and the single guard bit used there. These are now ordinary separate Boolean labels. Impose the same signed-digit, product and guard constraints by the target penalties. Pin the remaining $`k-3r-1`$ extra bits independently. For any such pins the only source words surviving are the $`2^m+1`$ specified completions. The guard sends one word to the interior average, all others to the terminal generators.

Apply the pattern count to **each of the** $2r$ product bits using the same root group. Although each bit now obeys additional equations, every displacement still obeys the sign identity on its root column. If (2) fails, one pin pattern is excluded for every product bit simultaneously by the union bound. Make the final generic perturbation in the annihilator of the constrained target face. Thus every product coordinate is constant on the negative face. Equation (4) of [walls](walls.md) transfers to its displacements, giving a common optimizer for the two distinct centers. The very same point on all words gives zero conditional defect. The guard can be omitted to save one bit if principal selection suffices.

## Dispersed signed groups

For comparison split the $n+1$ labels as evenly as possible into $m+1$ groups with independent signs. Denote the minimum group size by $h$. For two fixed groups of sizes $a,b$, the array of signs on their cross edges is uniform over $`2^{a+b-1}`$ endpoint-product patterns, since the only redundancy is simultaneous reversal. The projection of one covering space contains at most $`2^d`$ of them. A nonzero target displacement displays a nonzero multiple of one full cross pattern. Thus if

```math
J \binom{m+1}{2} 2^{d-2h+1}\lt1 ,
```

some signed grouping followed by the same generic exposure leaves **just a point** on $Z$. Representatives can be switched to positive signs, preserving all direction spaces. For $`m=\lceil n^{3/4}\rceil`$, $`h=\Theta(n^{1/4})`$. This full collapse uses a smaller exponent in the number of allowed spaces than (1) or (2). Those bounds can instead reach losses just above logarithmic by targeting very few output coordinates.

The [shift construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` and the [subspace-cover argument](../shallow-image/blocks.md) at `d1590b31f0558a074dacc464f062b0b431822a9e` already eliminate lists in larger-loss regimes. The cost in (1) and (2) comes from concentrating the spare labels and requiring only particular readings to freeze.

For polynomial $J$ and $`d=O(\log n)`$ both protections therefore fail for $`k=\omega(\log n)`$, even before removal. Conversely the [sampled polygon construction](../adaptive-triples/blocker.md) at `533cfc3f80189817932e08fedcceeac7f95e59f4` uses $`O(2^{3k}n^3)`$ terms of dimension at most two and polynomial-size lifts for each when the logarithm of the piece budget grows polynomially. It gives both tests through $`k=O(\log n)`$ with nonuniform advice. Its binary width threshold may be increased by $2n$ as a factor to obtain the desired cut width, by the inverse transform norm bound. Thus the order of admissible loss for polynomial lists in this class is sharp, conditionally on that prior author construction for the positive direction. This comparison makes no uniform sampling claim.
