# Simultaneous charges on one actual execution

**Strongest incidence result, author candidate.** Count physical labels as in [the replica](records.md). Put $`D=n(n+1)/2`$. Suppose $`G\le n^a`$ for fixed $`a`$, with arbitrary depth, signed affine combinations and reuse, and finite absolute error for all real prices. In the exact graph after zeroing biases, there is **one open region of inputs** and a set $`S`$ of $`\Omega(D)`$ comparisons with the following properties.

* Each comparison in $`S`$ is strict there. All tie at a common nonzero price in its closure. Their slot-gap slopes are linearly independent. Every nonzero combination of them requires $`\Omega(n/\log n)`$ raw comparison rows, even allowing arbitrary real coefficients.
* For **each** $`i\in S`$, at least $`k=\Omega(n/\log n)`$ distinct earlier comparisons **outside** $`S`$ contribute with nonzero total coefficient along active paths to its slot gap. The paths avoid $`S`$ internally. This uses the [normalized graph](adjacent.md#a-charge-that-survives-signed-reconvergence), with a fixed topological order and identical ties resolved to zero. It sums the signed path weights before counting the pair.
* Thus there are $`\Omega(D^{3/2}/\log D)`$ distinct ordered **pairs** of physical labels on one execution. If each earlier label has that relation to at most $`\mu`$ selected comparisons then $`G\ge |S|+k|S|/\mu`$. No bound on $`\mu`$ is assumed in the model. A bound of this order on $`G`$ remains open.

Here a raw row is the input coefficient $`a_i`$ in $`z_i=[a_i\cdot w+\sum_{j\lt i}b_{ij}z_j]_+`$. The slot-gap assertion concerns the actual normalized comparisons. It does not say every positive part selected as a destination has a nonzero coefficient in the final linear readout on this region. The connection to output changes is through valid margins to adjacent winners.

## One bit and two flag lists

We prove a stronger geometric test. Fix $`0\lt\lambda\lt1`$. Given **any** list of at most $`\exp(c'n)`$ linear subspaces $`V`$ of dimension at most $`(1-\lambda)D`$, there is an execution as above with $`\Theta(n^2)`$ independent slot-gap slopes whose span meets each $`V`$ only at zero. The positive constant $`c'`$ depends only on $`\lambda`$. The single-bit specialization below removes the permutation wiring of [paired modes](pairs.md), so the probability estimates can use a linear number of coordinates.

Reserve $`R=\lfloor c n\rfloor`$ left flags, $`R`$ right flags and one bit $`y`$, with $`c=\lambda/10^6`$. The other $`N=n-2R-1`$ bits are data labels. Let $`E`$ be the coordinate space of prices on distinct data pairs. For each $`V`$ take $`K=V^\perp\cap E`$, including also $`K=E`$. Since the codimension of $`E`$ is at most $`n(2R+2)`$, all these spaces have dimension at least $`\lambda n^2/3`$ for large $`n`$.

For each $`K`$ form the symmetric bilinear map $`B`$ on data coordinates whose off-diagonal entries are evaluation of the individual price coordinates in $`K^*`$ and whose diagonal is zero. We require disjoint **banks** of labels and $`R`$ arbitrary binary vectors supported on each bank. Write these $`2R`$ vectors in order as $`f_i`$. Vectors in the same bank may overlap. Require simultaneously in every dual the independence of all $`B(f_i,f_j)`$ with $`i\le j`$.

**Selection.** Split labels independently and fairly. For each map, take a basis of pair entries. Each of the three types (within left, within right, across) retains at least a quarter of the basis in expectation. Changing one label alters a count by at most $`n`$. By [the bounded differences estimate](simultaneous.md#2-a-common-face-for-a-list-of-price-spaces), all three types have rank at least $`\lambda n^2/32`$ simultaneously except for probability $`\exp(-\Omega_\lambda(n))`$ per map.

Choose each new vector by independent fair bits on its assigned bank. As in [the simultaneous selection](simultaneous.md#1-simultaneous-selection-of-disjoint-groups), let $`H_i`$ span all $`B(f_h,e_v)`$ with $`h\le i`$ and any data label $`v`$. In the quotient by the preceding stars the three ranks are still at least $`\lambda n^2/64`$, since all stars together cost at most $`2Rn`$. Require the following in each map.

1. $`B(f_i,f_i)`$ is nonzero modulo $`H_{i-1}`$. Apply [the four-corner estimate](simultaneous.md#two-probability-estimates) on this bank with $`q=n`$, $`\kappa=\lambda/64`$, $`p=1/2`$. Unused coordinates may be omitted.
2. The map $`B(f_i,\cdot)`$ modulo $`H_{i-1}`$ has rank at least $`\lambda n/512`$ on **each** bank. Apply the low-rank span estimate with the same parameters to the entries on the assigned bank by either bank.
3. For each earlier $`h`$, the new $`B(f_h,f_i)`$ extends the independent list starting at $`B(f_h,f_h)`$ modulo $`H_{h-1}`$. After further quotient by that existing list the map on the current bank has rank at least $`\lambda n/512-2R\ge\lambda n/1024`$. Apply the pivot estimate to the fresh fair bits.

Each test fails with probability $`\exp(-\Omega_\lambda(n))`$. Choose $`c'`$ below the minimum of the finitely many positive exponential rates, allowing the polynomial factors in the union bound. Fix a successful draw at each step. Taking the largest first index in a proposed relation gives product independence by condition 3 and the diagonal test.

**Expose the face.** Impose exactly one flag on each side by squared count errors. When flags $`i,j`$ are chosen, give the data the form $`y(f_i+f_j)`$ with $`i`$ on the left and $`j`$ on the right. At a label the activity $`d`$ is linear in the flags and binary for valid flags, since the banks are disjoint. The penalty for its bit $`x`$ is $`x-2xy+dy+2(1-d)x`$. It gives squared disagreement with $`y`$ at $`d=1`$ and forces zero at $`d=0`$. Multiply the flag errors by one plus the absolute coefficient sum of the remaining terms so that invalid flags cannot attain zero. Negate the combined penalty and discard its constant to expose a proper face $`F`$.

For each mode the value at $`y=0`$ on $`E`$ is zero. At $`y=1`$ its reading is

```math
 \tfrac12 B(f_i,f_i)+B(f_i,f_j)+\tfrac12 B(f_j,f_j).
```

Each mixed term occurs in only its own reading. Thus all $`d=R^2`$ readings are independent on **each** $`K`$. If $`A`$ is the span of vertex differences in $`F`$ and $`\pi_E`$ is coordinate restriction of a slope to $`E`$, we have

```math
 \dim\pi_E A=d,\qquad A\cap V\subseteq\ker\pi_E
 \quad\text{for every listed }V.                                        \qquad (5)
```

Indeed the projections are spanned by the $`d`$ data vectors above and each occurs as a difference from a zero mode. Any combination vanishing on $`K`$ has every coefficient zero. No requirement is made on pure flag differences.

## An open cell contains all the required ancestors

Choose $`u`$ exposing exactly $`F`$ and generic in $`A^\perp`$ against all possible conditional gap rows. Choose **any** full-dimensional comparison cell with $`u`$ in its closure, with unique winner $`v`$ on its interior. Such a cell exists by finiteness and continuity. Its closure is a cone of weak linear inequalities obtained by substitution. Ignore identically zero rows. The remaining tight rows at $`u`$ belong to $`A`$ by genericity. In fact they span $`A`$. Any direction annihilating those rows allows short steps of either sign from $`u`$ in this closure. The output there is linear with slope $`v`$. Nonnegative gaps to every vertex of $`F`$ vanish at $`u`$, so their slopes vanish along the direction. This gives the other span inclusion.

This also works after dropping redundant inequalities of this particular cone. In detail, every margin $`v-v'`$ with $`v'`$ a vertex of $`F`$ is nonnegative on the cone, so it belongs to the nonnegative span of the inward rows by finite-dimensional polyhedral duality. Only tight rows can occur with positive coefficient since the margin vanishes at $`u`$. One can select from the union of the rows actually used in such certificates, as the margins span $`A`$. For $`v'\ne v`$ these are comparisons with adjacent winners by [the edge test](adjacent.md#a-charge-that-survives-signed-reconvergence). An individual activation facet may still be hidden in the scalar output.

Select $`S`$ of $`d`$ of the tight gap rows independent after projection to $`E`$. By (5) their span avoids all listed spaces except at zero. This holds for one common open cell and for its actual earlier choices. It is stronger than a separately chosen cell for each label.

**Active paths.** For $`G\le n^a`$, choose the list to include the spans of every subset of at most $`k=\lfloor c'n/(4(a+1)\ln n)\rfloor`$ raw rows. The count is at most $`(G+1)^k`$ by padding with a null symbol, and each dimension is at most $`k\le(1-\lambda)D`$ for large $`n`$. Fix for instance $`\lambda=1/2`$. Let $`d_i`$ be the gap slopes of the chosen open cell. For $`i\in S`$ expand

```math
 d_i=a_i+\sum_{j\lt i} b_{ij}\sigma_j d_j
```

backwards, stopping at the next selected row on each path. Here $`\sigma_j=1`$ precisely when the normalized gap is positive. For scalars $`C_{ih}`$ and $`P_{ij}`$ this yields

```math
 d_i-\sum_{h\in S,\ h\lt i}C_{ih}d_h
    =a_i+\sum_{j\notin S,\ j\lt i}P_{ij}a_j .                             \qquad (6)
```

The left side is nonzero by independence. The right cannot use at most $`k`$ raw rows. At least $`k`$ different $`j`$ therefore have $`P_{ij}\ne0`$, even ignoring zero input rows. Each coefficient is the sum of the products of the actual active edge multipliers along paths from $`j`$ to $`i`$ with no selected internal label. Thus no copies introduced by expansion are counted. The source and destination labels are distinct, and (6) uses the **same** cell throughout. The pair count follows. A variant of (6) for any combination of $`p\le k`$ selected rows with all $`p`$ coefficients nonzero requires at least $`k+1-p`$ nonzero outside coefficients, by the same reasoning.

## A minimum-size graph with quadratic pair count

Let $`m`$ be positive, $`M_{ji}=1/(i+j)`$ for $`1\le i,j\le m`$, and take the support

```math
 H(x,z)=\sum_{j=1}^m\left[z_j+\sum_{i=1}^m M_{ji}[x_i]_+\right]_+ .
```

This is the sum of support functions of pyramids over positive boxes. Its displayed graph has $`2m`$ maxima. Its gradients span $`2m`$ dimensions affinely. The zero gradient occurs, each $`z`$ unit occurs when all $`x_i\lt0`$, and with just one $`z`$ slot winning one can turn on a single $`x_i`$ to gain a nonzero value on that axis. The raw rank bound proves minimality. At a positive $`x`$ and $`z=-Mx`$ the last $`m`$ comparisons tie independently. Increase each $`z`$ slightly for a common open cell. Each last comparison has every first comparison as a direct active ancestor. There are $`m^2`$ pairs.

Even the combination test is strong here. For a nonzero combination involving $`p`$ selected rows the $`z`$ entries have support $`p`$. The $`x`$ entries evaluate a sum of $`p`$ simple fractions with distinct poles and nonzero residues at $`1,\ldots,m`$. The numerator under a common denominator is nonzero of degree at most $`p-1`$, so at least $`m-p+1`$ of these entries survive. The raw input rows are the coordinate units. Thus every nonzero combination uses at least $`m+1`$ raw rows. This tractable control has generally nonbinary slopes. It refutes converting the ordered-pair count and raw-row nonsparsity alone to a comparable gate count. It does not refute a transfer using additional properties of the binary target or the quantifier over all lists.
## Verification

[execution.py](execution.py) checks the rank of 16 one-bit readings on overlapping flags, the local proxy penalty, 128 substitutions in (6) on all binary masks of a six-comparison layout with an exact reconvergence cancellation, and all 923 nonempty square minors of the order-six control matrix. Run `python3 -B execution.py` here with [modes.py](modes.py) alongside. The active-path argument and the one-bit selection are hand proofs. [StarRank.lean](StarRank.lean) covers the dimension estimate used in selection only. This argument specializes [paired modes](pairs.md) to one bit with a cheaper direct placement. The [original single-space packing](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md) at `6331afffdbd52899ec3df4bb5f01e85f8fa2f332` allowed tailoring the readout to just one price space. No novelty or independent verification claim.
