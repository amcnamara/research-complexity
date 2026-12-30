# Every vertex can win on every open wall

**Counterexample to a universal fraction saving.** Let $`n\ge4`$ and $`D=n(n+1)/2`$. Write $`p(x)`$ for the singles and pair products of a binary word and $`C_n`$ for their hull. For the [wall count](polarity.md) $`J_e(Q)`$, write $`M(a,n)`$ for the maximum over all negative images $Q$ with $a$ inequalities or fewer of $`\min_e J_e(Q)`$. Write $`S(a,k)`$ for the maximum vertex count of an affine image of dimension **at most** $k$ with this same lift budget. Require nonempty bounded images in both definitions. Then

```math
 S(a,D-5)\ \le\ M(a,n)\ \le\ S(a,D-1).                          \qquad (6)
```

The same inequalities hold if both maxima are restricted to simple bounded extensions. The lower bound uses one fixed readout for **all** edges. In particular $`S(a,D)\le M(a,n+1)`$. Up to increasing the target by one bit, a bound on the least count would already bound the whole shadow problem.

Moreover, for **every** $`m\ge D`$ a simple $m$-polytope with $2m$ facets admits a full-dimensional image $H$ in $`\mathbb R^D`$ with

```math
 J_e(H)=f_0(H)=2^m\quad\text{for every edge }e.                  \qquad (7)
```

This holds on a nonempty open set of linear maps of rank $D$. The lift itself has exactly $`2^m`$ vertices. Thus no guaranteed saving over the *actual* vertex count is possible, even among maps avoiding finitely many specified proper algebraic degeneracies. This says nothing about the probability under a particular distribution of maps. In particular at $`m=\lceil cD\log_2 D\rceil`$ the worst-case per-row exponent for the least count is at least $1/2$. The [upper estimate](polarity.md) gives $`\gamma+o(1)`$. Equality with the cyclic upper bound is not claimed.

## Five price features

Consider the two integer labels on words with indices starting at zero,

```math
 A(x)=\sum_i 2^i x_i,\qquad B(x)=\sum_i 4^i x_i.
```

No three label points are collinear. If words first differ at $j$, the nonzero label differences have respective exact powers of two $j$ and $2j$ dividing them. Thus the exponent of two in the slope is $j$. For three different words, at their first nonconstant position two agree and one differs. The agreeing pair first differ later, so the slopes cannot all be equal.

For words $x,y$, the negative square of the affine line equation through their two labels vanishes only there and is strictly negative on all other words. On the display this score, after dropping its constant, belongs to the fixed linear space $L$ spanned by the prices for

```math
 A,\ B,\ A^2,\ AB,\ B^2,
```

since a bit squares to itself. Thus each pair is an edge and $`L\cap U_e`$ is nonempty for every edge. Moreover $`L\not\subset W_e`$, since $A$ separates the endpoints. Put $`V=L^\perp`$. Orthogonal projection $`W_e\to V`$ is onto. Indeed one can correct a vector in $V$ by a multiple of the price of $A$ to make it orthogonal to the edge. The correction vanishes on $V$.

Embed any shadow of dimension at most $`D-5`$ into $V$ by an affine injection on its span. Fix a vertex and a strict exposing objective in $V$. Lift the objective to $`W_e`$ as just described and add a sufficiently small positive multiple of this lift to a price in $`L\cap U_e`$. The target still exposes precisely $e$, and on the shadow the added price selects exactly the chosen vertex. Every vertex survives projection onto $`W_e`$ and wins there, proving the lower estimate in (6). The upper one follows by composing the given output with that projection. Neither bound assumes that the map from the lift itself is injective on vertices.

## A full-dimensional rational control

To keep the coefficients small, it suffices to use the labels on the **first four bits**. Denote the unit vector of pair $i,j$ by $`E_{ij}`$ and of single $j$ by $`E_j`$. Set

```math
 v=8E_{03}-6E_{13}+E_{23},\qquad u=8E_{01}-6E_{02}+E_{03}.
```

The local five prices annihilate both vectors. Indeed for $`p_i=(2^i,4^i)`$ we have $`8p_i-6p_{i+1}+p_{i+2}=0`$. Each pair coefficient of a quadratic in the labels is a symmetric bilinear form on the corresponding $`p_i,p_j`$.

Fix $`e=[p(x),p(y)]`$, put $`\Delta=p(x)-p(y)`$, and take $j$ the first differing position. Construct an integer price $`w_e`$ with gap at least one to all remaining words.

* If $`j\lt4`$, start with the negative squared determinant of the two differences of label points of the four-bit prefixes, based at $x$ and evaluated at $y$ and the tested prefix. This enforces exactly one of the two prefixes. Treat all later positions $`i\ge4`$ as below.
* If $`j\ge4`$, start with zero and treat **all** positions except $j$ as below.
* For each position under treatment with $`x_i=y_i`$, subtract one for a mismatch. Where they differ, subtract one for violating $`z_i\mathbin{\mathrm{XOR}}z_j=x_i\mathbin{\mathrm{XOR}}x_j`$ on the test word $z$. These are affine scores on the display. Their pair terms always involve an outside position. Drop all constants.

The two winners are exactly $x,y$ since the choice of bit $j$ determines everything. We have $`w_e\cdot v=w_e\cdot u=0`$. For $`0\le t\le1`$ define

```math
 P_{ij'}=E_{ij'}-\frac{\Delta_{ij'}}{\Delta_j}E_j,\qquad
 w(t)=128w_e-P_{01}+16tP_{23}.                                    \qquad (8)
```

Here $`\Delta_j=\pm1`$. Both corrections preserve the tie and together have norm at most 34 in sum norm, so the gap stays positive. On $`(v,u)`$ the price gives $`(16t,-8)`$. Also $`\lVert w(t)\rVert_1\le2^{33}n`$. Indeed the two local label sums are 15 and 85. Before squaring, the determinant has sum of absolute coefficients including the constant at most $`4\cdot15\cdot85=5100`$. The external penalties add at most $4n$ after constants are dropped. Thus $`128(5100^2+4n)+34`$ suffices.

### Producing the vertices

Use the Klee–Minty variant in [Gärtner, Helbling, Ota and Takahashi, v1, Definition 5 and Section 4.3, Lemma 12](https://arxiv.org/pdf/1308.2495v1#page=6). Their full planar shadow is prior. Here a parabola gives convenient margins. Take $`\epsilon=1/4`$, $`z_0=0`$ and

```math
 \epsilon z_{i-1}\le z_i\le1-\epsilon z_{i-1}\quad (1\le i\le m).
```

Every coordinate lies in the unit interval and each interval has positive length. Each vertex chooses exactly one bound per coordinate. Conversely every such choice gives a vertex by triangular independence, and the point with all coordinates $1/2$ is strict. Each row defines a facet by choosing only its equality and keeping every other interval strict. Thus the lift is simple. At a vertex, $`z_m`$ determines the preceding value and branch recursively, since the two ranges are disjoint. These $`2^m`$ distinct values are multiples of $`1/L_0`$ for $`L_0=4^{m-1}`$.

Define linear forms $`h_0=0`$ and $`h_i=\epsilon^2 h_{i-1}+z_i-\epsilon z_{i-1}`$. On either interval endpoint $`z_i^2-z_i=\epsilon^2 z_{i-1}^2-\epsilon z_{i-1}`$, so $`h_i=z_i^2`$ at every vertex. At the price (8) the image $`v z_m+u h_m`$ scores

```math
 16t z_m-8 z_m^2=8t^2-8(z_m-t)^2 .
```

At $t$ equal to any vertex's last coordinate, that vertex wins by at least $`8/L_0^2`$ over every other lift vertex.

### Restoring full dimension

Let $`B_0`$ place the first $`D-2`$ lift coordinates in the $`D-2`$ output coordinates other than pairs $`01,23`$, putting zero in those pairs. Use the common output

```math
 H=\{2^{5m+40}(v z_m+u h_m)+B_0z : z\text{ in the cube above}\}.     \qquad (9)
```

The last two columns span $v,u$, since $`h_m`$ has coefficient $`\epsilon^2-\epsilon\ne0`$ on $`z_{m-1}`$. The remaining unit directions span a complement since $v,u$ are independent on $`01,23`$. This proves rank $D$. The perturbation in any score difference has absolute value at most $`2^{33}n`$, strictly smaller than $`8\cdot 2^{5m+40}/L_0^2`$. Every strict witness survives, proving (7). Finitely many strict inequalities and a nonzero minor persist under small changes of the map, including general-position choices.

The large scale in (9) is permitted. Even with a requirement of bounded integer entries, one may introduce the $`h_i`$ by equations after clearing denominators and double the two final forms $`5m+40`$ times by equations. This uses $`O(m)`$ variables, equations and nonzeros, $`2m`$ inequalities and $`O(m\log(2m))`$ sparse indexed bits. The recurrence and placements can be printed in polynomial time. These are coefficients of a negative control only. No construction of a small positive lift for correlation is implied.

## Adding the control to a redesigned pair

Given any exact pair $`C_n+Q_0=R_0`$, pass to $`Q_0+H,R_0+H`$. Product lifts add $`2m`$ inequalities on **each** side. A product of simple bounded extensions is simple. Every exposed face is the full sum of the exposed faces at that price.

On a fixed open wall, perturb each strict witness for $H$ within the wall to avoid ties between distinct projected vertices of $`Q_0`$. The unique projected sum vertices for different winners of $H$ are distinct. Otherwise a different decomposition of the same sum would also maximize at the first price, contradicting uniqueness for projected $H$. Hence the new count is at least $`2^m`$ on every wall. For example adding one segment parallel to one target edge costs two further inequalities. At that wall every projected winner now has a whole segment of maximizing preimages in the displayed polytope. The count retains that tie as one projected vertex.

Deleting the explicit factor from the displayed **product** descriptions merely recovers the original budgets. Its inexpensive lift by itself gives no bound on residual costs inside arbitrary new descriptions. Likewise there is no addition of charges across walls or repeated uses of a physical maximum. This example concerns the global least count. A generic map may expose just a point at any prescribed nonzero higher-face price, so it need not defeat a test localized at such a price.
