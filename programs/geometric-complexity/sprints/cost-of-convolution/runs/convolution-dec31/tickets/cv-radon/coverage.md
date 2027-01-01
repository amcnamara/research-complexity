# Which directions can be omitted?

**A sharp negative test on the binary family.** The [relative gap comparison](gaps.md) needs every ordered domain if there are no other located observations beyond its calibration and the coordinate axes. With all widths supplied, exactly one orientation per unordered pair is enough and each pair is still necessary. This is a statement about a specified family of tests. The **number of domains** is exponential, yet a counterexample to omission of even one required domain costs only $`4D+4`$ more rows than any given exact pair. The size of the list gives no such lower bound on a common lift.

## Coverage criterion

Use the [same two-lift model](audit.md) for $`C=C_n`$, $`n\ge2`$, writing $`f=h_R-h_Q`$ for one pair of compact images, fixed before all the observations. Fix a set of unit directions $A$ and a subfamily $I$ of the ordered pairs $`i\ne j`$. They can be arbitrary. Use these requirements.

* On $A$ keep the exact located interval answers. Equivalently $`f=h_C`$ there and at the negatives.
* On every [closed cone](gaps.md#observations-and-cost) $`N_{ij}`$ with $`(i,j)\in I`$, keep $`g_R(x,y)=g_Q(x,y)`$ for every $`x,y\in N_{ij}`$. This is an **oriented** upper-end test. Using the whole interval equality (11) adds the reverse cone as well.
* On **all** the cones, including omitted ones, keep agreement of the two factors on whether any finite list in the cone has a common maximizing point. Every exact pair passes by the common top label and the face identity for sums.
* Keep the known calibration at $`s,t`$ from the [two-bit table](gaps.md#exact-price-theorem), now fixing the reverse gap difference to one and the forward difference to zero. Require $`f(e)=1`$ on every positive coordinate axis of unit length, including pair coordinates. These are specified binary scores. One may also require the entire interval on each axis.
* In a second version require in addition $`f(u)+f(-u)=w_C(u)`$ for every $u$.

Let $`I'=I`$ in the first version and $`I'=I\cup\{(j,i):(i,j)\in I\}`$ with widths. Let $S$ be the unit sphere. **These requirements force the exact answer in every direction if and only if**

```math
 S\ \subseteq\ \overline{A\cup(-A)}\ \cup\space
              \bigcup_{(i,j)\in I'} N_{ij}. \qquad (14)
```

In particular if $A$ is finite or contained in a finite union of proper subspaces, the two versions need respectively $`2^n(2^n-1)`$ and $`2^{n-1}(2^n-1)`$ domains at minimum. Every domain has nonempty interior disjoint from the other closed domains, and such subspaces cannot cover an open patch.

**Sufficiency.** With full widths, vanishing of the gap difference on $`N_{ij}`$ implies its vanishing on $`N_{ji}=-N_{ij}`$. Add the two differences at opposite signs. Their sum is the gap of the width, zero because the top and bottom labels are fixed throughout the cone.

On a cone absent from $`I'`$, every interior unit direction must then be in the indicated closure. Indeed, membership in any other domain would impose a top or bottom tie. The cone is the closure of its interior, by perturbation toward any strict interior point. Continuity and homogeneity give $`f=h_C`$ on the whole cone, including zero. Hence all oriented gap equations hold. The [signed argument](gaps.md#exact-price-theorem) now gives $`f(u)=h_C(u)+d\cdot u`$ at unit calibration, and the positive coordinate tests give $d=0$. The full minimum under (14) is exactly $`V(C)`$.

## A missed patch even with contact information

Suppose (14) fails. Its right side is closed. Inside the open complement take a direction $w$ with unique top and bottom labels $i,j$ and a small closed spherical cap about it contained in that complement and the cone interior. Avoid also the finitely many coordinate and calibration directions, including all signs and the sum in the calibration. This is possible since the finitely many label tie hyperplanes have empty interior and $`D\ge3`$. Choose the cap small enough to be disjoint from its opposite. With widths the opposite cap also misses every listed set. In both versions **neither cap meets the located observations**.

For the adverse test use the clipped box

```math
 P_{a,b}=\{z\in[-1,1]^D:-D+1+b\le\textstyle\sum_k z_k\le D-1+a\},
 \qquad 0\le a,b\lt1.
```

Each copy costs $`2D+2`$ inequalities. Compare $`P_{0,0}`$ with $`P_{a,b}`$ for $`0\lt a\lt1`$, using $b=0$ without widths and $b=a$ with widths.

**Labels and offsets.** All mixed cube corners remain. Each removed corner is replaced by the intersections of its cut with the incident edges. Each such vertex has all coordinates $1$ except one $a$, or all coordinates $-1$ except one $b$. These lists are complete since only one cut can be tight and then at least $D-1$ coordinates are at bounds. All tight row labels and their normals remain fixed. Consequently the maximizing labels, with every tie, are identical at every price.

Write $`q(v)=h_{P_{a,b}}(v)-h_{P_{0,0}}(v)`$. The exact change is

```math
 q(v)=
 \begin{cases}
 a\min_k v_k & v_k\ge0\ \text{for all }k,\\[0pt]
 -b\min_k(-v_k) & v_k\le0\ \text{for all }k,\\[0pt]
 0 & \text{otherwise}.
 \end{cases} \qquad (15)
```

For nonnegative prices the losses $`1-z_k`$ sum to at least $1-a$. The bound on their weighted sum is attained when the entire loss is at a least price. The negative orthant follows by reflection. With both positive and negative entries the entire maximizing cube face is unaffected, since it fixes two opposite coordinate signs. At zero both formulas agree. In the width version (15) is odd.

**Localizing the cuts.** Let $`c=(1,\ldots,1)/\sqrt D`$. Take an invertible map $L$ which stretches $`c^\perp`$ by $M$, leaves $c$ unchanged in this stretch and then rotates $c$ to $w$. A nonzero normal $`v\ge0`$ satisfies $`c\cdot v\ge\lVert v\rVert/\sqrt D`$. Thus the angle between $`L^{-\top}v`$ and $w$ has tangent at most $`\sqrt{D-1}/M`$. With $M$ sufficiently large, the closed positive orthant of normals except zero maps strictly into the chosen cap in direction, and the negative orthant into its opposite. The change $`q(L^\top u)`$ is supported there. Its magnitude for unit $u$ is at most $`a/\sqrt D`$, by the mean of the nonnegative entries on each side and $`c\cdot L^\top u=w\cdot u`$.

**Charge and comparison.** For any supplied exact pair $`R=C+Q`$ compare the two pairs

```math
 (R+LP_{0,0},\ Q+LP_{0,0})
 \quad\text{and}\quad
 (R+LP_{a,b},\ Q+LP_{0,0}).
```

The first is exact. Each displayed presentation has just $`4D+4`$ additional inequalities by products with the two clipped boxes and free affine maps. The second pair differs only in one or two right sides in the positive lift. The argument applies even to a pair of minimum original size. It assumes no bound on that size.

Their negative bodies are identical. Their positive bodies have the same joint face incidences for **all lists of prices**, even across different cones. In a Minkowski sum the intersection of any collection of optimizing faces is nonempty precisely when it is nonempty in each summand, by decomposing a single common point. The two boxes have identical maximizing labels, which proves the assertion. Also the entire exposed sets agree away from the two caps at nonzero normals. In the width version each factor retains all its individual widths.

For the second pair the support difference is $`h_C(u)+q(L^\top u)`$. No located observation or calibration changes. On every required oriented cone the extra term vanishes identically, hence so does its gap there. In the version without widths the reverse cone can itself be required, which is why the second cut was held fixed. All the proposed tests pass.

**Strict failure.** Take $`x=L^{-\top}e_1`$ and $`y=L^{-\top}\sum_{k=2}^D e_k`$ in coordinate order. Both prices and their sum lie in the missed cone interior. The changes there are respectively $0,0,a$. The target is additive on this cone. Thus the second pair violates subadditivity by $a$ and fails even to represent a convex target of any kind. Nevertheless all its directional answers are closed intervals. With widths supplied their lengths equal those of the target. Without that requirement their lengths can only increase. This proves necessity in (14).

## Interpretation and checks

The two comparisons concern different costs. The [fixed-fan separation](caps.md) varies the **target** among valid convex bodies and lower-bounds the minimum under redesign. Here the target stays fixed, one pair is wrong, and even arbitrarily small perturbations in the observations can hide the error. The obstruction applies to exact certification by the listed predicates. It gives neither an unconditional cheap exact pair nor an inequality lower bound proportional to the number of necessary domains. Other observations or restrictions on allowed pairs would need separate tests.

[Coverage.lean](Coverage.lean) checks propagation by opposite widths, the implication from coverage to additivity on every closed cone given regularity, interior uniqueness, continuity and the stated data, and the strict subadditivity violation from the three changes. Use [the pinned invocation](widths.md#verification-boundary) with `Coverage.lean`. The declarations `across`, `coverage` and `missed` print only `propext`, `Classical.choice` and `Quot.sound`. The geometric premises, calibration, cut geometry, localization and count are hand arguments. [Finite checks](cuts.py) using `python3 -B cuts.py` in this directory test $2184$ labeled pairs of vertices in dimensions $2$ through $9$ at $a=1/2$, $`b\in\{0,a\}`$ and $752868$ prescribed combinations of tight rows at the moved vertices. No unknown target endpoints are evaluated. Independent review and priority are open.
