# The same edge test on pyramids and the conflict face

Use the [eligible edge test](image.md) after the pair and any replacement have been fixed. First ask whether all negative edges that can tie at the required target faces fit in a short list of spaces with large codimension. If they do, the signed partition and perturbation apply. If they do not, check the depth or a paid deletion separately. The following controls explain why the order matters.

## The reviewed pyramid has an exact label threshold

Use the [review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-images/review.md) at `53165d86392c7de331635872584c185466795409` of the [construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md) at `3f4cf0acfbd04c10782285618089db6f81e4c054`. Take its large case $`n\ge3k+5`$, $`k=O(\log n)`$ and $p=n$. Install this pyramid $T$ once. Its base adds the image of the box $`[-3,3]^D`$ under $`z\mapsto z-\ell(z)e`$ to $`J=3^{k+1}7^{2k+4}`$ polygons. Here $e$ is the first single unit and $`\ell`$ reads the binary integer from the singles. Each polygon is supported on cross products between one fixed block $A$ of $k+1$ row labels and a second block of $2k+4$ labels. The apex is $e$. The reviewed bound charges at most $2D+2+(2p+2)J$ inequalities with polynomial rational encoding.

At every nonzero price $w$ tying two distinct target words the apex loses. Indeed write $`r=w-w(e)\ell`$. For a tied difference $g$ we have $`|\ell(g)|\ge1`$, $`\|g\|_\infty\le1`$ and $`|w(e)|\le |r(g)|\le\|r\|_1`$. Thus $`r\ne0`$ and the base scores at least $`3\|r\|_1`$. Consequently the eligible edge directions all come from the base. They are covered by $D$ lines and $J$ planes, allowing degeneracies. Any such exposed edge is an edge of the base, and in an edge of a sum each nonconstant summand face has the edge direction. This is why testing all apex edges is unnecessary. By (3) of [the test](image.md), some face with $`\Omega(n/\log n)`$ retained bits makes $T$ itself a point.

There is a much cheaper **shallow** restriction for this particular pyramid. Price every single of $A$ at $-1$ and everything else at zero. Retain all other labels. On the target the winners are exactly the words zero on $A$. On the pyramid, the apex loses by the preceding computation. Every polygon ties in its entirety and projects to zero. Each box segment either has a unique winning endpoint or remains a whole segment. Therefore the projected support is a linear form plus a sum of at most $D$ absolute values of linear forms. In fact writing $`g_j=e_j-\ell(e_j)e`$ for the images of the original coordinate units, the contribution at terminal price $v$ is

```math
\sum_{w(g_j)\ne0}3\,\mathrm{sign}(w(g_j))\,v(\pi g_j)
+\sum_{w(g_j)=0}3\,|v(\pi g_j)|.
```

One layer of at most $D$ binary maxima suffices on all real inputs, with $O(D)$ sparse wires and $O(n)$ bits per coefficient. A zero terminal coefficient preserves the full tied segment. Only $k+1$ labels were lost. This shallow behavior survives any exact decomposition removing a portion of $T$ **if one uses the point restriction** instead, since a sum projecting to a point has every component projecting to a point. No such monotonicity of small circuit depth under arbitrary subtraction is assumed.

By contrast the review gives depth $`\Omega(n/\log n)`$ at polynomial comparison budget for the supplied $T$ after **any** allowed chain onto $`C_{n-k}`$, even for unit error on the specified integer box of radius $`12\cdot2^n+6`$. Its exact real consequence also excludes a shallow chain losing fewer labels, since further projection just sets some prices to zero. Thus the least loss for a shallow restriction in this family is $k+1$ asymptotically, for the specified term and polynomial comparison budget. The reviewed direction is a premise. The upper bound uses the location of the mask supports and need not hold for a different pyramid or arbitrary further deep summands. Adding $T$ to both sides of a pair and then deleting it whole at the printed cost eliminates even the original protection.

## A small lift that violates the edge-cover hypothesis

Keep $m=t-1$ free bits and set the others to zero. Let $`L=\binom n2-\binom m2\ge2`$ count the pair coordinates not internal to these $m$ bits. On those coordinates alone take a pyramid $P$ with apex zero and base the cube with first coordinate one and the others in $[0,1]$. All other coordinates vanish. The lift $`0\le z_1\le1`$, $`0\le z_i\le z_1`$ has $2L$ inequalities. This is the elementary [cube-pyramid control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859`, placed to test eligibility.

For each binary base vertex $a$, price these pairs by $`w_i=2a_i-1`$ for $`i\gt1`$ and $`w_1=-\sum_{i\gt1}a_i`$. Give each discarded single price $-(2L+1)$ and all remaining coordinates zero. The target exposes exactly the fixed signed partition above, with all discarded labels in the reference block. The positive pair contribution on any word is at most $L-1$. The base has unique winner $a$ at score zero, so $P$ exposes the whole edge $[0,a]$. Reducing $`w_1`$ by one keeps the target face and makes the apex unique.

These $`2^{L-1}`$ eligible directions require at least $`2^{L-1-D+c}`$ spaces of codimension at least $c$, because an $s$-dimensional subspace has at most $`2^s`$ binary points by an injective coordinate projection. For $`t=O(\log n)`$ this is exponential in $c$ when $c$ dominates $`n+\log^2 n`$. Yet $P$ has the exact support $`\max(0,w_1+\sum_{i\gt1}\max(0,w_i))`$, only two layers with $L$ binary maxima. It can be placed in the shallow term, or removed whole when it is a printed common addition. This defeats inferring the cover for the supplied term from polynomial lift size, even for edges visible at the same target face. It gives no cheap positive lift of correlation.

## What the conflict projection keeps

Use the [conflict face, equation (5)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de`. With $g$ payload blocks of $r$ labels carrying a graph $H$ and $a$ selectors, $`gr+a\le n`$, price each within-block edge, cross-block payload pair and selector pair at $-1$, everything else zero. Call this price $`u_0`$. Project to the payload times selector coordinates by $`P_0`$. A maximizing word chooses at most one independent payload set in one block and at most one selector. Conversely all these choices win, including no selection. Thus

```math
P_0F_{C_n}(u_0)=\mathrm{conv}\bigcup_{i,j}\iota_{ij}\mathrm{STAB}(H).
```

Here $`\iota_{ij}`$ embeds the independent-set hull in slot $(i,j)$ with zeros elsewhere. Use **one** $`A_0=P_0F_Q(u_0)`$ and one positive image throughout. Restricting and projecting the identity costs just an equation and the coordinate copies. These statements use no rank bound from the earlier ticket.

* In the original small-block regime $`r=O(\log n\log\log n)`$ the displayed target has at most $`1+ga\,2^r`$ vertices. Whole faces and affine images cannot increase this number. Thus $`m\le r+\log_2(ga+1)`$ for any subsequent image $`C_m`$. Even if the negative face has enormously many optimizers, this projection cannot supply a polynomial number of retained bits. Forgetting the projection can change the question when unused labels remain free.
* For $r$ polynomially large and $H$ of bounded degree $`\Delta`$, before the projection one can keep a fixed independent set of at least $`r/(\Delta+1)`$ labels in a single block. Indeed a greedy coloring uses at most $`\Delta+1`$ colors. Price all other singles negatively as a secondary exposure and keep the whole principal block on those labels. This gives a complete correlation image, so (3) tests the **resulting** negative image. The required pair coordinates need not remain after $`P_0`$.

### A projected conflict face with many independent tests

Even **after** $`P_0`$, the following choice of $H$ forces a simultaneous condition on the edge directions of $`A_0`$. Fix $`s\ge2`$ and $`r=4\binom s2`$. Make a clique of four local bit patterns for each unordered pair of $s$ bits. For each bit order the incident pairs and between consecutive pairs join patterns disagreeing on the bit. Each vertex has degree at most $`3+2\cdot2\cdot2=11`$. The all-ones objective on this graph has maximum $`\binom s2`$, and all winners choose one pattern per pair with consistent bits by transitivity. Every bit word occurs. The winning hull is affinely isomorphic to $`C_s`$, since the four indicators on pair $i,j$ are

```math
1-x_i-x_j+x_{ij},\quad x_i-x_{ij},\quad x_j-x_{ij},\quad x_{ij}
```

in the order $00,10,01,11$. The inverse sums the two appropriate entries on one incident pair for each bit and reads each $11$ entry. This local construction is used only as a structural face identity. [Maksimenko, Theorem 5](https://arxiv.org/pdf/1408.0948v2#page=5) already embeds $`C_s`$ as a stable-set face on $s(s+1)$ labels. The number of labels here is not an improvement.

For each slot $l$ put this all-ones objective in just that slot. Since the maximum is positive it singles out the copy above, with direction space $`U_l`$ of dimension $`D_s=s(s+1)/2`$. Choose a perturbation preserving that entire target face and avoiding every edge of $`A_0`$ outside $`U_l`$ by the same hyperplane argument as in (4). Thus the resulting **whole** negative face has all differences in $`U_l`$, by edge connectivity. On this space the linear part of the inverse just described is injective. Its application, with consistent translation on the positive side, gives an identity for $`C_s`$. Every edge in that new negative polytope corresponds to an edge of $`A_0`$ inside $`U_l`$. No sharing of slot coordinates is presumed in the lift.

Consequently if $b$ is the original positive inequality budget, $`2\le t\lt s+1`$ and $`b\lt(3/2)^{t-1}`$, each slot has its own probability law as in (6) of [the edge test](image.md), carried by actual edge lines of $`A_0`$ inside $`U_l`$. Codimensions for that law are measured **in** $`U_l`$. This is a demand on the same polytope across $ga$ separate secondary prices. In particular, for any cover of the edges of $`A_0`$ by $`J\ge1`$ linear spaces $`V_j`$, set

```math
k=\left\lceil 16t\log(8Jt^2)\right\rceil .
```

Equation (3) forces in every slot some $j$ with $`\dim(V_j\cap U_l)\gt D_s-128(s+1)k`$. Otherwise the restricted spaces pass (3) and expose a point, a contradiction. Since the $`U_l`$ are in disjoint coordinate blocks,

```math
\sum_{j=1}^J\dim V_j\ \gt\ ga\left(D_s-128(s+1)k\right).
```

For polynomial $J,b$ take $`t=\lfloor\log_{3/2} b\rfloor+2`$ and $`s\ge n^\alpha`$ for fixed $`\alpha\gt0`$ with $`gr+a\le n`$. Each slot then needs one space containing all but $`O(s\log^2 n)`$ dimensions of $`U_l`$ in the sense of intersection dimension. For instance $`s=\lfloor n^{1/4}\rfloor`$, $`a=\lfloor n/2\rfloor`$, $`g=\lfloor(n-a)/r\rfloor`$ give an order $`n^2`$ total dimension requirement. The per-slot condition is stronger than adding dimensions. Many lines or small spaces may span the whole display and still fail it. It is no direct sum theorem for inequalities.

The price $`u_0`$ and slot objectives have $`O(n^2)`$ entries of size at most one. The pattern graph and readouts have $O(r)$ nonzeros with constant coefficients. All later face choices use equations, including a perturbation as in [the price bound](image.md). In slot coordinates an integer basis spanning $`U_l^\perp`$ with polynomial bit lengths follows by elimination on the displayed constant-entry map. Use a multiplier larger than the sum norm of all perturbations to preserve the integer gap of the slot objective. There are at most $`2^q`$ edges to avoid when $Q$ has $q$ lift inequalities, since the equations and projections preserve that budget. Thus the polynomial bit bound persists. A chain acts on both terms at each step. If a single normal is desired, pull prices back by transpose and combine lexicographically with successively dominant multipliers on the finitely many vertices. For polynomial printed rational lifts, the determinant bounds on vertex heights bound each nonzero gap below by an inverse exponential in polynomially many bits, and the number of stages here is constant.

## Small checks

Run `python3 -B checks.py` here. It checks 2,187 star coefficient and offset specializations, two quotients with four successful sign choices each and two in common, and 32 tied cuts. For $n=5,8$ it tests all 5 and 28 choices of the reviewed row block. It checks vanishing on the generating cross units, covering 36,015 and 29,647,548 mask choices with repetitions by linearity. It tests the box readout on singles and 256 eligible rays on the second pyramid. For $s=3$ and four slots the 177 conflict images give eight top words per slot with total direction dimension 24. The replay is finite evidence only.
