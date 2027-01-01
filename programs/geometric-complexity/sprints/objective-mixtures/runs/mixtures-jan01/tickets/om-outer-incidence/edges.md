# One common slack at compulsory edges in every word direction

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Work in [direct pair space](incidence.md#1-which-supports-are-charged) with $k=3r$, $`d=\binom k2`$ and $r$ sufficiently large. The zero target wins throughout. Use the following list $Y$ of slopes.

* Each pair unit has center the uniform average of masks omitting at least one endpoint.
* Each mode $01$ word on a set $V$ of size $`2\le u\le 2r`$ has center the half and half mixture of the uniform laws on masks hitting $V$ once and twice.

There is one refinement costing $`O(d)`$ inequalities that can be added to **any** starting polytope. It preserves admissibility when present. Around every center take a small open patch of actual prices in the relative topology. It includes a relatively open piece of the tight facet, as well as prices of full support. The following hold simultaneously.

1. Generic prices on each tight piece expose edges in the corresponding word direction. One endpoint wins on an open set of mixtures. The other endpoint belongs to some marked facet. The edge requirement itself already holds on every admissible body.
2. Keep **all** open winners of the refined body on the **whole simplex**. Take all marked facets incident to **any** vertex exposed anywhere in any patch, including ties. In the product lift there are choices with **one common coordinate** in every required intersection $`I_F\cap J_z`$ for this sublist. Even after arbitrary changes of lift and supports, its indicator price is $`O(p+p_0+d)`$ for lift sizes $`p,p_0`$ of the refined and starting bodies.
3. Patches can be chosen so that every [direction cover](../om-switch-outer/menu.md) of this sublist alone costs at least $`\mathrm{rank}_+G-1`$, within one of the cost of covering **all** marks by that method. Here $G$ is the unshifted loss matrix. Thus the common coordinate can coexist with the entire exponential standalone cost up to one inequality.
4. Separately, there is an unconditional full joint control of cost $`O(d)`$ on the union of the patches with **all words and all vertices**. It can coexist with the [order blends and pure ridges](incidence.md).

The patches need not cover whole tight facets. The full indicator question on the remaining marks stays open.

## 1. Tight faces and compulsory edges

By [DUAL, section 2](../om-dual-losers/columns.md#2-a-list-of-actual-facet-profiles-suffices) every direct loss slope is a nonnegative combination of $Y$. The identities hold on pair space by spanning. The pure prices tight for $`a\in Y`$ span $`a^\perp`$, including the size $2r$ endpoint. These two facts require no comparison body. The specified center $`b_a`$ is positive on every mask in that tight list, in the sense of its mixing weights. Every word having zero loss there has slope zero or a positive multiple of $a$, by nonnegativity, the span and positivity somewhere for each nonzero slope.

Write $W$ for the cone of pure prices. A generic $w$ of mass one in the relative interior of $`W\cap a^\perp`$ avoids every tie between vertices whose difference is not parallel to $a$. Indeed each such tie cuts a proper affine subset, and the list is finite. Its exposed face has dimension at most one. On an admissible body some open winner $z$ is exposed there by continuity. For small $`t\gt0`$ also $`z-ta`$ belongs to the body by the facet signs at $z$, and it ties. This forces the edge. Only the endpoint with higher pairing on $`w'`$ for $`w'{}^\top a\gt0`$ can win on an open set of mixtures. At the other endpoint, perturb $w$ slightly across the word hyperplane. It now wins strictly, by the finite gaps to vertices off the edge. This is a geometric normal-cone test only. Some incident facet normal must then have negative pairing with $a$, since those normals generate the cone.

## 2. A common lifted summand

Use mass $m$, singles $`p_i`$ and pairs $`w_{ij}`$ as in [incidence](incidence.md). The following are fixed homogeneous, piecewise linear readings. At actual prices $`m=1`$. For each of two choices of a linear reading $`l_i`$, put

```math
 \begin{aligned}
 l_i^-&=100(0.32m-p_i), &l_i^+&=100(p_i-0.35m),\\[0pt]
 c_i&=\min(m,\max(0,l_i)),\\[0pt]
 F&=m-\sum_i\max(0,p_i+c_i-m)+\sum_{i\lt j}\min(w_{ij},c_i,c_j).
 \end{aligned}                                                      \qquad (1)
```

Both $`F^-,F^+`$ are nonnegative on **all** actual mixtures. For a uniform real $`t\in[0,1]`$ consider the word on $`\{i:c_i\ge t\}`$ in mode $01$. Its average loss is $`1-\sum_i p_i c_i+\sum_{i\lt j}w_{ij}\min(c_i,c_j)`$. This is at most $F$ since $`(p_i+c_i-1)_+\le p_i c_i`$ and $`\min(w_{ij},c_i,c_j)\ge w_{ij}\min(c_i,c_j)`$. This averaging proves an inequality without any random resource in the lift. When the $`c_i`$ are binary and the singles and pairs lie in the unit interval, $F$ equals the loss on the indicated set.

In a whole neighborhood of each mode $01$ center, one of the two choices gives exactly its word, with strict clipping thresholds. Indeed the singletons inside and outside are $`3/(2u)`$ and $`(r-3/2)/(3r-u)`$. Use the high choice through size four and the low choice from size five. All singles and pairs at those centers are strictly between zero and one. At a pair center the two distinguished singletons equal $`r/(4r-1)`$, the others $`(r-2r/(4r-1))/(3r-2)`$. The low choice singles out the two labels. For this type we use the pair itself as the loss.

Use one terminal maximum

```math
 T=\max\big(0,-F^-,-F^+,\,(-w_{ij})_{i\lt j}\big).                   \qquad (2)
```

It vanishes on actual mixtures. Around every center, on mass one, $`T=\max(0,-w^\top a)`$ after taking a sufficiently small neighborhood. To check this last equality, the matching term is exact. For mode $01$ centers the other choice may clip the complementary class, or take fractional values. At the center the other choice gives the empty set or the complement, or a subset of the complement under the averaging in (1). It omits every inside label, hence no such set gives a zero slope or a positive multiple of $a$ in mode $01$. Indeed a two-hit mask can miss any subset of the complement of size at most two. A one-hit mask can contain three members of any larger subset of the complement. Thus the other term stays strictly below zero. At a pair center both choices are constant binary nearby, the two-label absence loss and the empty-set loss are positive there, and every other pair has positive reading. Shrink each neighborhood also so that every word slope other than zero and positive multiples of $a$ has strictly positive pairing throughout.

## 3. Confining complete incident cones

Include some extra readings **before** (2). They keep the incident normals within those neighborhoods. Use three types indexed by $s$, namely pairs, high mode $01$ sets and low mode $01$ sets. Use the respective $`c_i`$ from (1). For each type the center pair entry is one of three constants depending on the allowed size $u$ and how many endpoints lie inside. For the two mode $01$ types, at hit count $`j=1,2`$ these three entries in order of decreasing number inside are

```math
 \frac{j(j-1)}{u(u-1)},\qquad
 \frac{j(r-j)}{u(k-u)},\qquad
 \frac{(r-j)(r-j-1)}{(k-u)(k-u-1)} .                                \qquad (3)
```

Average the two lists. For pair centers use the conditional inclusion probabilities under the stated uniform law. These too depend only on the endpoint type.

Let $`q=\sum c_i`$. Interpolate each of the three tabulated values at integer counts, using zero entries at disallowed sizes. At mass one use linear interpolation between consecutive integers. Homogenize with $m$ by writing each interpolant as a linear combination of $m,q$ and $`(q-hm)_+`$ for $`1\le h\le k-1`$ using successive slope differences. Do the same for the indicator of a **disallowed** size, calling its interpolation $L$. Write $`v_2,v_1,v_0`$ for the three interpolated entries. Put

```math
 \begin{aligned}
 C_{ij}={}&\min(v_2,c_i,c_j)+\min(v_0,m-c_i,m-c_j)\\[0pt]
            &+\min(v_1,c_i,m-c_j)+\min(v_1,m-c_i,c_j),\\[0pt]
 D_s={}&\max\big(0,L,\,(\min(c_i,m-c_i))_i,\,(|w_{ij}-C_{ij}|)_{i\lt j}\big),\\[0pt]
 D_*={}&\min_s D_s .
 \end{aligned}                                                       \qquad (4)
```

At mass one the zero set of $`D_*`$ consists exactly of the centers. Indeed every $`c_i`$ for a minimizing type must be zero or one, the count must be allowed, and the table then reproduces every coordinate. The converse follows from strict clipping there. A bounded sublevel on mass one is compact, since $`C_{ij}`$ is bounded. At mass zero $`D_*=\max_{i\lt j}|w_{ij}|`$. Therefore for a sufficiently small $`\eta\gt0`$, every nonzero vector satisfying $`D_*\le\eta m`$ has positive mass and after normalization lies in the chosen neighborhoods. This remains true for arbitrarily small prescribed radii. Use $`(D_*-\eta m)_+`$ as one additional comparison. The patches are the actual prices with $`D_*\lt\eta m`$, separated into their neighborhoods.

**The lift.** Use the [triangular lift](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) on (1), (3)–(4), the additional comparison and finally (2), with minima written by negation. Briefly, for each maximum $`W_i`$ with alternatives $`\phi_{ih}(w)+\sum_{j\lt i} b_{ihj}W_j`$ use nonnegative coordinates $`z_{ih}`$ with

```math
 \sum_h z_{ih}=B_i+\sum_{l\gt i,h} b_{lhi}z_{lh},
 \qquad
 B_i=1+\sum_{l\gt i}(2B_l-1)\max_h |b_{lhi}| .
```

The constants are defined in reverse order. Each total is between one and $`2B_i-1`$, so the lift is nonempty and bounded. Project to the sum of the coefficient vectors of $`\phi_{ih}`$ weighted by $`z_{ih}`$. Call the resulting summand $H$. The charge is the number of alternatives, $`O(d)`$ including the three tables shared over all pairs. Its supporting slack at any $w$ is

```math
 \sum_i B_i W_i-\sum_{i,h}\phi_{ih}(w)z_{ih}
   =\sum_{i,h} z_{ih}\left(W_i-\phi_{ih}(w)-\sum_{j\lt i}b_{ihj}W_j\right).
                                                                         \qquad (5)
```

Equality to zero is attained by placing each total on a maximizing alternative. In particular the terminal total is one. Write $`H_0`$ for the projection with this total assigned to the zero alternative. The other terms can still attain equality, so the support difference of $H$ and $`H_0`$ is exactly $T$.

Take $`P=P_0+\lambda H`$ for arbitrary $`\lambda\gt0`$. In a fixed decomposition of a vertex, each component is optimal everywhere on its cone. Admissibility is preserved as in [traces, section 4](traces.md#4-the-residual-question-after-arbitrary-redesign). At any exposure in a patch the additional comparison has strictly winning zero branch. By (5) any preimage of the exposed component has positive weight there. Thus throughout that vertex cone $`D_*\le\eta m`$. Every nonzero incident normal lies, after normalization, in the neighborhoods. Every marked one has $`T\gt0`$ by sections 1 and 2.

In addition, $P$ has a kink at each generic tight price in a patch, even starting with an arbitrary $`P_0`$. In that neighborhood its support is a convex support function $`h_{P_0}+\lambda h_{H_0}`$ plus $`\lambda\max(0,-w^\top a)`$. The exposed face contains a segment parallel to $a$ by the one-sided derivatives, or by the two terminal choices in (5). Genericity gives the edge. Taking the starting body to be a point proves that the summand itself is full dimensional, since its edge directions include all pair units. The proof for the two endpoints in section 1 now applies.

## 4. All open winners, with one coordinate

Every vertex winning on an open set of actual prices has a preimage with terminal total on zero. Indeed at a strict win use the termwise optimal choices in (5), since $`T=0`$. Choose this preimage once. At **every** listed marked facet use (5) at its normal, scaling by $`\lambda`$ and adding any supporting certificate for the starting lift. The multiplier at the same terminal coordinate is $`\lambda T\gt0`$. This single coordinate therefore lies in every intersection. Fixing that indicator coordinate to one in the box suffices. The [single-shift comparison](incidence.md#1-which-supports-are-charged) transfers this upper bound to every lift and choices with the stated overhead.

Thus a uniform super-counting lower for the refined systems at budgets $`O(D\log D)`$ would have to survive dropping these marked facets, by intersection of indicator lifts. Such refinement is allowed even along an unknown cheap sequence for the full question. One can first pass to physical inputs by the [facet comparison](../../reports/2027-01-01-facet-shrink.md) and then add the same summand to the two bodies. This latter operation preserves all translations and mixture support agreement at the same additive order. One can also add [the earlier sign segments](traces.md). Their proof uses no hypothesis on the other summands, so both removals hold on the same refinement, at the sum of their costs.

## 5. What the direction method would pay

Let $`R=\mathrm{rank}_+G`$. Use pure rows for this definition, since averaging extends an exact factorization. Columns in $Y$ suffice by section 1. For each $a$ take one incident marked normal from its generic edge, negative on $a$. By choosing the neighborhoods small we may make each such normalized normal as close to $`b_a`$ as desired. Indeed its vertex cone contains a point near that center and its entire mass-one section lies in the disjoint neighborhoods, so convexity keeps it in the same one.

Suppose a polyhedron of directions of lift size at most $`R-2`$ could cover these sublists at arbitrarily small radii, allowing new bodies and lifts each time. Choose a direction for each normal, nonnegative on every mask and strictly negative at the normal, and scale to unit Euclidean length after choosing. The resulting matrix of pure evaluations has nonnegative rank at most $`R-1`$, by duality at each pure price, one nonnegative constant and column scaling. This works for unbounded polyhedra.

Pass to a common convergent subsequence of the finitely many unit vectors at fixed $r$. Each limit has zero pairing with its own center and is nonnegative at every pure price. The tight-mask span forces exactly $`a/\lVert a\rVert_2`$. Nonnegative rank at most $`R-1`$ is closed here. Normalize each nonzero left factor to have sum one. Every right factor entry is bounded by the respective column sum. Compactness after zero padding proves the assertion. The limit would have rank at most $`R-1`$, contradicting the definition of $R$. This proves the claimed lower bound for sufficiently fine neighborhoods, uniformly in the starting body.

For the matching upper bound take a factorization $`G=UV`$ of width $R$. Use the cone of directions $b$ with $`(w_A^\top b)_A=Ut`$, $`t\ge0`$. It contains every word slope and works for every marked facet. The exponential estimate for $R$ follows already from [the two conditional layers](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope), where the mode $01$ entries have means one at zero hits and zero at one hit. Only the exponential estimate uses that external inequality.

## 6. Paying the full joint table on the patches

In a **separate** use of the lift add $`D_*-\eta m`$ as an alternative in (2). Denote the resulting polytope and zero-terminal subpolytope by $`P_1,Q_1`$. The support difference is now $`\max(T,D_*-\eta m)`$. It vanishes throughout the patches. Wherever it vanishes at a nonzero facet normal of $`P_1`$, the normal lies in the stated neighborhoods and all word pairings are nonnegative. Thus at every marked facet the difference is positive. One common dilation gives $`Q_1-a_x\subseteq P_1`$ for all words, writing the dilated bodies with the same names. The edge argument ensures full dimension here too. At the designated rows, preimages of every translated vertex in the positive lift against supporting multipliers give the joint table, with losing sums and ties included. This costs $`O(d)`$ total with no original body required.

For the union with [the order control](incidence.md#3-a-cheap-joint-input-on-an-open-set) write its dilated pair as $`P_2,Q_2`$. Take

```math
 P'=P_1+P_2,\qquad Q'=\mathrm{conv}\big((Q_1+P_2)\cup(P_1+Q_2)\big).
```

Every translated point of either branch lies in $`P'`$. Support agrees on either set of rows. Two homogenized copies of the two sum lifts with nonnegative weights summing to one suffice, since zero weight contributes only projected recession directions, which are zero. This gives total cost $`O_L(D\log D)`$ including all extra vertices. Both pairs can receive the earlier common zonotope before or after this operation. Facets and ridges are forced as in [incidence, section 2](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope) when adding it last.

**Boundary of the result.** The local comparison in section 6 can charge prices outside the patches a positive support difference even at actual mixtures. It supplies no full-simplex admissible input. Sections 3–5 instead retain **every** open winner throughout, and drop a list of marks on that refinement. Neither result prices the residual marks at prices in other parts of the same tight facets, or at contacts where additional independent words tie. This is a change of outer body, separate from the [fixed comparison test](../om-dual-losers/contact.md). The comparison is at the [same pin](incidence.md#scope-and-comparison). No comparison preprint premise, public priority claim or independent verdict is used.
