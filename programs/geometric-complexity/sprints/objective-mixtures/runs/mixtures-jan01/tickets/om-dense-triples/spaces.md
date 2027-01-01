# Nearly every pair reading must survive in one space

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author proof. A consequence for arbitrary lifts of the [triple table](reduction.md) at `7eed83d8b141aa6a1b2e6be5794ddeb2d6d6c5ba`. Fixing **one** core is enough throughout. All masks have exactly three further labels.

The [wall test](walls.md) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71` leaves the case of many edge directions. Here each of the tested spaces may contain **arbitrarily many** directions. This gives a rank requirement inside individual exposed faces, and separates direct descriptions from the still open case of general projections.

## Result

Use $N$ available labels and every probability law on their triples. It suffices that on the indicated words the target is a common positive multiple of (1) of the [reduction](reduction.md). Use a fixed negative polytope with all differences of readings affine on the edge frequencies, and let $b$ bound joint nonnegative width on these rows and words. In particular the result applies inside the parity perturbations of [walls, section 1](walls.md#1-keep-the-anchor-and-the-moving-triples-separate), at any positive common scale. The same conclusions hold for a retained face if on all perturbed rows the true support is attained there.

Identify each reading with its pair array, using $`\sum_{i\lt j}w_{ij}=3`$ to include constants. For $`N\ge5`$ this is unique. In an array summing to zero on every triple, comparing two triples exchanging $i,j$ shows the differences of their incident entries sum to zero for any two other indices. Three available indices force all such differences to vanish. Thus the entries are constant and then zero. Denote the dimension by $`p=\binom N2`$.

Suppose $M$ linear subspaces cover the pair arrays of the negative edge directions, **each** of codimension at least $h$. For integer $`m\ge3`$ put $`L=\lceil 2m\ln(4MN^3)\rceil`$. Then

```math
              h\ge 2NL+1 \quad\Longrightarrow\quad
              b\ge \tfrac85\binom m3.                                 \qquad (1)
```

In particular, **one** space has dimension at least
$`p-O(N b^{1/3}\log(2MN))`$. Take $m$ the first integer with the right side of (1) greater than $b$. For $`M=N^{O(1)}`$ and $`b=O(N^2\log N)`$ the deficit is $`O(N^{5/3}\log^{4/3}N)=o(p)`$. For $M=1$ this applies to the affine dimension in pair readings of the whole negative image. For a sum of projected factors, use the span of differences in each summand as one space. One may work in the product lift of the summands since the support separates, with no charge or assumption about the sizes of their edge lists. In particular sums of polynomially many arbitrary real projections each missing a fixed fraction of the pair directions require $`\Omega(N^3/\log^3 N)`$ width.

### A simultaneous choice

Give label $i$ an independent uniform value $`X_i`$ among $`\pm e_1,\ldots,\pm e_m`$ in $`\mathbb R^m`$. Use signed copies of $m$ free bits on the test words. A label with $`-e_j`$ uses the complement of bit $j$. We will require every sign of every basis vector to occur. The tight tests are the triples containing two opposite copies and any third label.

For a reading $E$ vanishing on all these tests the argument of [walls, section 2](walls.md#2-opposite-copies-and-a-necessary-matrix-equality) needs no balance of the block sizes. Opposite entries equal a common $g$ by comparing disjoint pairs. Give $B$ off-diagonal entries $`E_{ij}+g/2`$ and diagonal $`-3g/2`$. Its opposite rows are negatives of one another, with identical rows for copies. Thus for one symmetric $`m\times m`$ matrix $S$,

```math
 B_{ij}=X_i^\top S X_j,\qquad S_{aa}=-3g/2 .
```

We force $`S=0`$ for every surviving edge array in any listed space. This also forces $`g=0`$.

For one space keep the equations of its annihilator whose coefficients sum to zero, losing at most one dimension. They apply directly to the off-diagonal part of $B$. Order pairs $`(i,j)`$ with $`i\gt j`$ lexicographically. Put the equations in echelon form with distinct **last** nonzero pairs, normalized to one. At least $L$ first indices have at least $L$ pivots each. Otherwise there would be fewer than $`2NL`$ pivots. Fix $L$ such indices and $L$ pivots per index. For first index $i$ their equations on $S$ are

```math
 X_i^\top S Y_j + A_j(S)=0,\qquad
 Y_j=X_j+\sum_{l\lt j}c_{jl} X_l ,
```

where $`A_j`$ uses only labels preceding $i$. We use two estimates.

1. For each such $i$ the $L$ displayed vectors $`Y_j`$ fail to span with probability at most $`m\exp(-L/(2m))`$. Expose them in order of $j$. At current codimension $d$, at least $d$ coordinate vectors are outside the span. For each, at least one choice of its sign stays outside after adding any already fixed shift. Thus the expected codimension after the next pivot is at most $`(1-1/(2m))d`$. This also allows arbitrary previously exposed nonpivot labels.
2. Just before exposing $`X_i`$ let $K$ be the space of symmetric forms left by the earlier selected rows. If the displayed $`Y_j`$ span, the expected rank imposed on $K$ by this row is at least $`\dim K/(2m)`$. Indeed subtract the maps for the two signs of $`e_a`$. Their difference has rank equal to that of $`S\mapsto e_a^\top S`$ on $K$ since the $`Y_j`$ span. The sum of the two ranks is at least the rank of the difference. Summing over $a$ gives at least $`\dim K`$, since all rows together determine $S$.

For the second estimate track the remaining dimension **set to zero on any span failure so far**, and keep it zero thereafter. This avoids conditioning on future good events. Its final expectation is at most $`m^2\exp(-L/(2m))`$. By the first estimate and a union bound, the probability of any span failure or a nonzero final kernel for one space is at most $`(Nm+m^2)\exp(-L/(2m))`$. Failure of any required sign to occur costs at most $`2m\exp(-N/(2m))`$. Since $`h\le p`$ implies $`N\ge4L`$, the total over all spaces and signs is below one.

Fix a successful assignment and a generic positive law on its tight triples. Every edge of the winning face is an edge of the polytope. Its comparison vanishes on every tight triple by genericity, so its reading is zero on **all** triples by the preceding proof. Edge directions span the face differences. Thus every winning vertex has identical readings on the test domain. At a sufficiently small further perturbation towards any triple, strict losers stay out and the same vertex still wins. The four signed triples per three free bits give exactly [the cubic rectangle charge](walls.md#the-cubic-charge). This proves (1).

The pivot argument adapts [DENSE, full subset cube lemma](../om-dense/slices.md#full-subset-cube-lemma) at `a4924be07c4d0befe6fe2b622407ff9c2311602f`. The larger masks used by [successive restrictions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) at `a15027aa27475cf4b7aa00504922400ba2805579` and [DESCENT](../om-descent/descent.md) at `4aef676d788d393b28c8f868f1b17cd30f6bee69` are unavailable. Only signed copies and tight triples were used here. [GLUE's fiber](../om-glue/fiber.md) at `4f6187b95cd22cefb5a2e85ec5b94e7d43295898` constrains observations by a specified projected moment map. Here even the individual spaces covering the edge directions can be arbitrary.
## A consequence after projection

Even this triple family excludes counting-order descriptions **directly in the space of readings**. More precisely, restrict an arbitrary negative lift with $a$ inequalities to its map into pair readings on a fixed core and $`6m`$ outsiders, for $m$ the largest power of two with $`6m\le2r+3`$. On the space of feasible point differences let $H$ be the dimension of the **slack changes** whose projected reading is zero. Free equation coordinates contributing no slack change do not enter $H$. If $`b=O(k^2\log k)`$, then

```math
          a\big(H+k^{5/3}\log^{4/3} k\big)=\Omega(k^4).               \qquad (2)
```

Thus with $`H=0`$ the required $a$ is at least $`\Omega(k^{7/3}/\log^{4/3}k)`$. With $`a=O(k^2\log k)`$ the lift must have $`H=\Omega(k^2/\log k)`$. This last bound also holds on the indices common to two selected sets of active inequalities, as specified below. These are necessary conditions even if the original lift was for the larger union. The direct conclusion concerns the actual pair space of the restriction. Extra ambient coordinates invisible there count toward the hidden space.

**Face spaces.** We adapt the [SWITCH signed matches](../om-switch/intersections.md#1-signed-matches-define-disjoint-spaces-of-changes) at `8a3ab0c9cbda7b7aab9a5485105c301ad301b9f8`, checking the identification with only triples. Split the outsiders into three banks $X,Y,Z$ of $m$ positions with a plus and minus label each. Let $P$ be cyclic shift with one minus sign at wrap, so $`P^m=-I`$. For each $`0\le j\lt m`$ let the signs on the positive labels in the banks be $`x,y,P^j x`$ with $x,y$ free sign vectors, using opposite signs on their negatives. Convert signs to binary word bits. Take a generic positive average of all triples containing an opposite pair of these functions. Denote its negative winning face by $`F_j`$, and by $`E_j`$ the space of readings vanishing on all these triples.

As in the proof above $`E_j`$ has dimension at most $`1+\binom{2m}2`$. Off-diagonal entries of the form on the $`2m`$ independent bits and one scalar suffice. The reading differences on $`F_j`$ lie in $`E_j`$ by genericity. Conversely their span has dimension at least

```math
             \binom{2m}2-O(m b^{1/3}\log(2m)).
```

Indeed move a single sufficiently small fraction towards any distribution on triples of the positive $X,Y$ labels. The vertices of $`F_j`$ retain all actual maxima by strict gaps outside that face. All the target words on those $`2m`$ labels survive, at that fraction of their original scale. The readings of differences on the perturbed rows scale by the same fraction because the starting differences vanish. Apply (1) with a single space equal to the span of these restricted differences. Therefore in $`E_j`$ the deficit in dimension of the realized span is at most $`e=O(k^{5/3}\log^{4/3}k)`$, counting the scalar as well.

Consider the fixed space $W$ of edge arrays supported on $XY$ and $ZY$ cross pairs. At a cross pair put the entry of the respective matrix $U,V$ times the two literal signs (plus or minus). The two matrices are arbitrary of size $`m\times m`$, so $`\dim W=2p_0`$ for $`p_0=m^2`$. Then

```math
                   W\cap E_j=G_j=\{(U,V):V=P^j U\}.
```

Indeed the tight triples containing an $X$ and its opposite in $Z$, plus a positive $Y$, require exactly those relations. They suffice because each opposite pair has zero internal reading and opposite readings to every third label. For $`i\ne j`$ the graphs $`G_i,G_j`$ are transverse. A nonzero column fixed by $`P^{|j-i|}`$ would be fixed by $`P^m=-I`$ since $`\gcd(|j-i|,2m)`$ divides $m$ and $`P^{2m}=I`$.

**Charging actual inequalities.** In the space of slack differences $L$ of the lift, denote by $R$ the linear projection to readings of differences. It is well defined because an equation direction with zero slack change gives a line in the lift, which has zero image by boundedness. In particular this argument permits unbounded fibers. For each $j$ let $`I_j`$ consist of the inequalities tight throughout the preimage face of $`F_j`$. The differences of points on that face span exactly the directions in $L$ vanishing on $`I_j`$. Indeed at a relative interior point small moves of either sign are feasible for these directions. They remain on the face since their average is optimal.

Thus there is a subspace $`T_j`$ of those slack changes projecting injectively into $`G_j`$, of dimension at least $`p_0-e`$. This follows by intersecting the realized span in $`E_j`$ with $`G_j`$ and taking a linear section. Put $`M=\sum_j T_j`$, $`K=M\cap\ker R`$ and $`l=p_0-2e`$. Then $`2p_0-2e\le\dim R(M)\le 2p_0`$. On $M$ the coordinates indexed by $`I_j`$ have rank at least $l$, since their kernel maps into $`G_j`$. Keep any $l$ independent indices $`B_j`$ there, for sufficiently large $k$.

For $`C_{ij}=B_i\cap B_j`$ with $`i\ne j`$ the projected coordinate rank on $M$ is exactly $`|C_{ij}|`$. These coordinates vanish on $`T_i+T_j`$, a space of dimension at least $`2p_0-2e`$ projecting injectively. Therefore

```math
 |C_{ij}|\le\dim \mathrm{pr}_{C_{ij}}K+2e\le H+2e .
```

Counting multiplicities of actual indices by Cauchy gives
$`(ml)^2\le a(ml+m(m-1)(H+2e))`$, which implies (2). Replacing $H$ by the maximum of the displayed common-coordinate ranks leaves the bound valid. No rank of distinct tests was added without charging shared indices.

This obstruction is specific to the triple decision. It leaves projections with large reused kernels open, as well as the optimal price between quadratic and cubic for arbitrary bodies. No claim about the separate unrestricted lower-bound investigation follows.
