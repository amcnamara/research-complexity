# Charging the absence of a common maximizing point

**Decision on the pin test.** A large list of mutually incompatible contacts can occur on **one** inexpensive convex body. Even looking arbitrarily close to every selector of the [width test](widths.md) can fail. At inverse-polynomial angular resolution, disjoint maximizing faces across all these tests can be imposed at an additional total cost of $`O(D\log D)`$ rows. The exact located interval answers of any supplied pair are preserved in every direction. This attacks a lower-bound premise about witnesses. It gives no upper bound on the original minimum.

Use the real two-lift model of the [audit](audit.md). Put $`\widehat x=x/\lVert x\rVert_2`$ for nonzero vectors and use Euclidean chord distance on the unit sphere. For a polytope $K$ write $`F_K(x)`$ for the **whole** exposed face. A point common to several exposed faces of the visible body has a preimage maximizing all the same prices in any lift, and conversely. No rule selecting optimizers is given.

## The cost of disjoint faces at one resolution

For $`D\ge2`$ and $`0\lt\eta\le1/2`$, require

```math
 F_K(x)\cap F_K(y)=\varnothing
 \quad\text{if}\quad
 \lVert x\rVert=\lVert y\rVert=1,\quad \lVert x-y\rVert\ge\eta . \qquad (5)
```

Let $`S_\eta(C)`$ be the minimum total inequality count for $R=C+Q$ with (5) required of **both** bodies. The minimum includes complete redesign. Then

```math
 \max\{V(C),2(D-1)\log_2(1/\eta)\}
 \ \le\ S_\eta(C)\ \le\ V(C)+O(D\log(2/\eta)). \qquad (6)
```

**Lower bound.** The sets of unit normals attaining their maximum at each vertex cover the sphere. Each has diameter less than $`\eta`$ by (5). Project onto the first $D-1$ coordinates. The unit ball is covered, and each projected set lies in a ball of radius $`\eta`$ about any of its members. Volume gives at least $`\eta^{-(D-1)}`$ vertices. A lift with $s$ rows has at most $`2^s`$ nonempty exposed faces by their sets of identically tight rows, as in the [face argument](widths.md#a-patch-and-two-actual-faces-of-each-lift). The preimage faces of the vertices are all distinct, even with unbounded fibers. Apply this to each side.

**Upper bound for the extra requirement.** The external input is [Ben-Tal and Nemirovski, author manuscript of 30 May 1999, pp. 2–3, Theorem 1.1](https://www2.isye.gatech.edu/~nemirovs/ApprLor_fin.pdf#page=3) ([journal](https://doi.org/10.1287/moor.26.2.193.10561)). For $`0\lt\epsilon\le1`$ their approximation to the Lorentz cone with $D$ vector coordinates has the sum of auxiliary dimension and row count bounded by an absolute constant times $`D\ln(2/\epsilon)`$. At height one, a free equation here, the projected polytope $Z$ satisfies $`B_2\subseteq Z\subseteq(1+\epsilon)B_2`$. Take $`\epsilon=\eta^2/16`$. For the two unit normals in (5),

```math
 h_Z(x)+h_Z(y)-h_Z(x+y)
 \ \ge\ 2-(1+\epsilon)\sqrt{4-\eta^2}
 \ \ge\ \eta^2/8 .
```

Use $`\sqrt{4-\eta^2}\le 2-\eta^2/4`$. The left side is the least sum of the two nonnegative support deficits at a common point. Thus (5) holds. Dilation makes this gap exceed any fixed additive tolerance at unchanged row count. The ball comparison is used to prove an exact inequality.

The deficit sum is additive under Minkowski addition. Equivalently, if a point maximizes two directions in a sum, **any** decomposition of that point maximizes both directions in each factor. Adding $Z$ to both bodies of any supplied pair thus enforces (5) while leaving the support difference, including at opposite signs and ties, unchanged. Products with the two lifts charge the rows of $Z$ twice. This proves (6). For a control with $C=Z$ itself, every redesigned positive body already satisfies (5), while $C$ has the stated short lift.

## Arbitrarily close directions near all pins

For $`D=n(n+1)/2`$ with $`n\ge2`$, label coordinates by singles and pairs. Let $`e_i`$ denote a singleton basis vector. Define

```math
 a_*=-\sum_{i=1}^n e_i,\qquad
 \mathcal U=\{u\in\{-1,0,1\}^{D}:a_*\cdot u=1\},\qquad
 \pi_u x=x-(x\cdot\widehat u)\widehat u .
```

This includes every relabeling of the selector in (2). Strengthen (5) by requiring disjointness also whenever, for **any** $`u\in\mathcal U`$,

```math
 \pi_u x,\pi_u y\ne0,\qquad
 \left\lVert\widehat{\pi_u x}-\widehat{\pi_u y}\right\rVert\ge\eta .
 \qquad (7)
```

Here $x,y$ are still unit normals. Their distance can approach zero at any rate. For one pair satisfying the original exact observations, the additional cost to enforce (5) and (7) on **both** sides is at most $`O(D\log(D/\eta))`$, uniformly over the whole family. This is an upper bound on the surcharge alone. We verify it on the published [grid control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/ball.md) at `50fa874865ef8077a4c3aaa862cedafe09b83886`.

### What the supplied control costs and exposes

Fix **one** singleton index $g$. Apply a linear change of coordinates to the control with $N=D-1$, unit positive pivot, grid bound one and $`M=2^p\gt\sqrt N`$. Send the pivot axis to $`a_*`$ and the other axes to the coordinate vectors $`e_i`$ for $`i\ne g`$, now also indexing pairs. This is invertible because the missing coordinate of $`a_*`$ is $-1$. Each $`u\in\mathcal U`$ has pivot price one and other prices $`u_i`$. There is no copy indexed by $u$ or by which bit is being pinned.

Call this polytope $T$. The cited control gives, for a translation $`z_u`$,

```math
 \begin{aligned}
 F_T(u)&=z_u+G_u B,\qquad
 G_u t=\sum_{i\ne g}t_i(e_i-u_i a_*),\\[0pt]
 \sqrt{1-e}\,B_2&\subseteq B\subseteq B_2,\qquad e=N/(4M^2).
 \end{aligned} \qquad (8)
```

For verification, the center and signed endpoint tables in that proof have unit-pivot scores $`2jd-j^2`$ and $`2jd-j^2\pm(d-j)`$ at coordinate price $d$, with $`j\in\{-1,0,1\}`$. At integer $d$ in the grid both supports are $`d^2`$. Neighbor ties of signed endpoints repeat the same geometric point. Thus each coordinate contributes a center and an interval with half-vector $`e_i-u_i a_*`$ scaled by its weight. All permitted weights tie. The weight constraint uses the increasing piecewise linear interpolation of the square on mesh $1/M$. Its error on a cell $[l,r]$ is $`(t-l)(r-t)\in[0,1/(4M^2)]`$. Taking the least weights $`|t_i|`$ for the intervals gives exactly the inclusions in (8).

The [published row count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/ball.md#lift-and-bit-costs) is $`N(2p+2+3\cdot4+2)+1=N(2p+16)+1`$ here. This counts a square interpolation table per weight, three copies of the three-sample polygon per coordinate, both nonnegative sign weights and the aggregate inequality. The bounded scaled factors collapse at zero weight. Compare [Bogomolov et al. v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) with $`2^p+1`$ samples and three samples respectively. Only real row counts are used.

**Uniform neighborhood.** If $`v\perp u`$ has norm one and $`0\lt t\le1/(8\sqrt D)`$, the pivot price at $u+tv$ stays positive. Dividing the prices by it changes each nonpivot entry by at most

```math
 t(1+\sqrt D)/(1-t\sqrt D)\le2/7\lt1/2.
```

The center score is $`d^2-(d-j)^2`$ and the endpoint score is $`d^2+1/4-(d-(j\pm1/2))^2`$ at the new coordinate price $d$. Within that distance of the old integer, the winning center is still the old one. Every winning signed endpoint is an old winning endpoint, including at a grid boundary. For any maximizing mixture each positively weighted term must maximize individually. All weight choices were eligible at the old price. Consequently

```math
 F_T(u+tv)=F_{F_T(u)}(v). \qquad (9)
```

Inclusion from left to right follows by the preceding check and constancy of the base price on its face. Equality follows because all maximizers of $v$ on the old face then have the same perturbed price. No gap of an unknown input body is used.

### Conditioning and the joint test

On $`u^\perp`$, $`G_u^\top`$ has the uniform bounds

```math
 \frac{\lVert v\rVert}{\sqrt D}
 \ \le\ \lVert G_u^\top v\rVert
 \ \le\ (D+1)\lVert v\rVert .
```

Indeed $`G_u^\top v`$ deletes coordinate $g$ from $`y=v-(a_*\cdot v)u`$. This vector is orthogonal to $`a_*`$, so the deleted entry is minus the sum of the other singleton entries. Cauchy–Schwarz bounds the norm loss by a factor $`\sqrt n\le\sqrt D`$. Orthogonality of $v,u$ gives $`\lVert y\rVert\ge\lVert v\rVert`$, and $`\lVert a_*\rVert,\lVert u\rVert\le\sqrt D`$ give the upper bound.

Write $`\rho=1/(16D)`$ and $`\delta=\eta/(2\sqrt D(D+1))`$. Choose the least power of two $`M\ge4\sqrt D/\delta`$. Then $`p=O(\log(D/\eta))`$. For nonzero vectors $s,t$, the triangle and reverse triangle inequalities give

```math
 \lVert\widehat s-\widehat t\rVert
 \le\frac{2\lVert s-t\rVert}{\max(\lVert s\rVert,\lVert t\rVert)} .
 \qquad (10)
```

Apply this to the inverse of $`G_u^\top`$ on its image, evaluated at two normalized image directions. Unit tangent vectors at distance at least $`\eta`$ give normalized images at distance at least $`\delta`$. Two such image directions cannot have a common maximizer on $B$. If unit normals $c,d$ attained their maxima at the same $z$, then $`\lVert z\rVert\le1`$ and $`(c+d)\cdot z\ge 2\sqrt{1-e}`$. Thus $`\lVert c-d\rVert^2=4-\lVert c+d\rVert^2\le4e\lt\delta^2`$. By (8) and (9), disjointness holds on $T$ for positive perturbations of $u$ within the stated neighborhood, even at different radii. Reflection in the origin gives the same assertion for $-T$ at $-u$.

To check every pair in (7), take the body $Z$ from (6) at resolution $`\rho\eta/2`$. Use the one fixed common addition $`Z+T+(-T)`$.

* If either projected norm is at least $`\rho`$, (10) and orthogonal contraction give $`\lVert x-y\rVert\ge\rho\eta/2`$. The $Z$ term suffices.
* If both norms are below $`\rho`$ and the axial signs differ, $`\lVert x-y\rVert\ge2\sqrt{1-\rho^2}`$ and the same term suffices.
* Otherwise, with a common sign $`\sigma`$, each normal is a positive multiple of $`\sigma u+t v`$ with $v$ its unit projected direction and

```math
 0\lt t=\frac{\lVert u\rVert\,\lVert\pi_u x\rVert}
                 {\sqrt{1-\lVert\pi_u x\rVert^2}}
 \le 2\sqrt D\,\rho=\frac{1}{8\sqrt D}
```

for $x$, and analogously for $y$. The appropriate signed copy of $T$ suffices by (9). No claim of separation from the axial normal itself is made when the projection is zero.

Thus (5) and (7) hold on that addition, which costs two copies of the stated grid price and one ball comparison per side. They persist on both enlarged visible bodies under arbitrary re-lifting. This proves the asserted surcharge for the best pair constrained by (5) and (7), since the comparison applies to any supplied admissible pair. No direction-dependent additions or endpoint values were used.

## The specific implication that fails

For a nonzero integer price of entry magnitude at most $H$, distinct oriented rays in that box have chord separation at least $`1/(DH^2)`$. For nonparallel vectors a nonzero two-coordinate minor has absolute value at least one, so the sine of the angle is at least the reciprocal product of their norms. Chord distance dominates that sine. Opposite rays have distance two.

In particular take $H=2$ for all the [original and moved rows](../../../../../../CONTROL.md#controls-for-the-first-review) at `992bb80a75c7a56a9dd0028b4c80212d6e4aaed1`. Merge duplicate rays. For one fixed pin the $`2^{n-1}-1`$ nonempty subsets have distinct positive entries on incident pairs and hence distinct rays. A single point of either enlarged body can cover at most one of these directions. This holds simultaneously across all pins, not just a fixed subset list. Moreover at any selector $u$ from (2), the perturbations $`L^\top v`$ are orthogonal to $u$, and $`L^\top`$ is an isometry. The same disjointness holds for separated unit directions on each of $`L(F_K(u))`$ and $`L(F_K(-u))`$ for the enlarged bodies $K$, by (8) and the face-of-a-sum identity. It persists on $`H_K`$ of (2) as well. In particular moving the test infinitesimally close to the selector supplies no common maximizing point for separated tangents.

The extra total is $`O(D\log D)`$ at any inverse-polynomial resolution and polynomial for $`\log(1/\eta)`$ polynomial. The uniform lower bound in (6) concerns all unit normals, not just the integer box. A lower bound that counts the incompatible directions as independent rows, or requires a small direct cover on **every** pair of comparable cost, fails this test. The [earlier projected cube](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem) already defeated one unpinned list. Here the same adverse condition extends to arbitrarily close directions at every indicated pin.

The minimum without the extra requirements could discard the common addition. Nothing forces the disjointness on all negative bodies after changing the pair. A proof needing **some** affordable redesign with many common contacts, a test at still finer scales, or a bound on the price of evasion after removing common summands remains open. The argument makes no assertion that a low-cost pair for correlation exists.

## Verification

The ball projection bound is an external theorem. The grid row and face checks, the coordinate change and the application to (7) are hand arguments. [Contact.lean](Contact.lean) checks the unequal-radius inequality, normalized-image distortion from norm bounds, and the common-contact bound in an inner product space. Use the [same Lean invocation](widths.md#verification-boundary) with `Contact.lean`. The three declarations `radii`, `directions` and `common` printed only `propext`, `Classical.choice` and `Quot.sound`. With `python3 -B contact.py`, the [finite controls](contact.py) check $306$ prescribed integer-grid endpoint comparisons and $18612$ tangent inequalities including the missing-coordinate case through $n=9$. They do not verify the universal quantifiers. No independent verdict or priority determination.
