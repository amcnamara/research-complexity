# Two ways to use the faces of the supplied comparison lift

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [model and adverse tests](menu.md) · author argument. Take the [comparison body](../om-switch-local/local.md) with [all its retained comparisons](../om-switch-local/checks.md) as fixed outer $H$, for $`r\ge3`$. The geometric inputs here and in [the prefix test](prefixes.md) are at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`.

Write $Z$ for the vertices exposed on relatively open regions of the actual mixture simplex. They realize the support everywhere by closure, since distinct readings differ off a proper hyperplane. The [exposed-list argument (1)](../../reports/2027-01-01-exposed-list.md) gives admissibility under V4. The whole normal cone of each retained vertex satisfies all word signs by affinity of the successful residuals and the retained guards, with integer signs fixed at one true point. Hence $Z$ avoids every facet marked by $`y^\top a_x\lt0`$ for some direct word $x$, where $y$ is its outer normal.

For any nonempty $`Z'\subseteq Z`$ write $a$ for the minimum cost of a polytope $`Z'\subseteq Q\subseteq H`$ disjoint from every marked facet. This is exactly the required translation condition at **some** finite common dilation. For the forward direction take each marked facet's positive minimum slack on the compact $Q$ and bound every outward movement divided by this slack. Take $`\gamma\ge1`$ above all these ratios. Conversely, equality at any marked facet precludes its outward translation for every finite scale. This is the [facet test](../../reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column). The ticket asks about $Z'=Z$.

## 1. Exact cost on gate choices

Let $g$ count the binary maxima in the comparison lift. After splitting differences and substituting linear gates as in [the local review](../om-check-local/review.md#keeping-every-comparison-on-the-region), each branch has a linear input term and nonnegative coefficients $`m_{ibj}`$ on earlier convex maxima. A lift of the sum of all maxima has a variable $`s_{ib}\ge0`$ per gate and branch $`b\in\{0,1\}`$ with

```math
       s_{j0}+s_{j1}=1+\sum_{i\gt j,b}m_{ibj}s_{ib}.                \qquad (1)
```

Reverse substitution bounds each total between one and a finite $M$. Denote the projection by $`\pi`$. The gap at any facet normal equals the sum of each $`s_{ib}`$ times the gap of that branch below the true maximum, by (1). Thus **every** preimage of an exposed point uses only maximizing branches. Conversely any allocation satisfying this restriction is optimal. At an open winner choose one deterministic pattern by taking one maximizing branch per gate at a strict exposure and allocating all the gate's mass to it, in reverse order. Fix this choice once per vertex, even when gates tie.

Identify a fractional pattern with a point in the $g$-cube, writing $`p_{i1}=p_i`$, $`p_{i0}=1-p_i`$. Each marked facet forbids a face of this cube. It sets $`p_{ib}=0`$ on every strictly losing branch, leaving ties free. Let $c$ be the minimum lift cost of a polytope in the cube containing the chosen patterns for $Z'$ and avoiding all these faces. Then

```math
                     c\le a+6g,\qquad a\le c+4g.                     \qquad (2)
```

* From $Q$, take the projection onto $p$ of the cube, (1), $`\pi(s)\in Q`$ and $`s_{ib}\le M p_{ib}`$. This costs at most $`a+6g`$ and retains the chosen patterns. A point on a forbidden face would project through $s$ to a point of $Q$ on that marked facet.
* From a qualifying cube polytope take (1) together with $`s_{ib}\ge p_{ib}`$ and project to $`\pi(s)`$. The chosen preimages are still possible since each total is at least one. If the projection touches a marked facet, the losing branches have zero flow, forcing their probabilities to zero. This is a forbidden pattern even when the other coordinates are fractional.

These arguments use only equations for the links between projected variables. All images in question are bounded and the new lifts may have unbounded fibers. Thus (2) survives arbitrary redesign and any ties inside the comparison graph. It is an explicit cube version of [the shifted intersection test (3)–(4)](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone), using both directions of the bound on each gate's mass. Avoiding only the binary corners of a forbidden face would be insufficient.

## 2. Forcing a zero of an intermediate signal

The following device supplies a different sufficient construction. It permits comparison of the **values** of retained signals even when many branches tie. Suppose $f$ is one of the globally nonnegative signals used below, a difference $`h_{K^+}-h_{K^-}`$ of convex parts. Each part is linear plus a nonnegative linear combination of the same $g$ convex maxima. This includes a difference of two retained signals by exchanging parts. We impose a condition with variable $`0\le p\le1`$ and point $`q\in H`$.

* It should be feasible at $p=0$ everywhere, and at $p=1$ at a retained vertex on whose full normal cone $f$ is zero.
* If $`p\gt0`$ and $q$ is exposed by a marked facet normal $y$, it should force $f(y)=0$.

Choose fixed $`\eta\gt0`$ so small that subtracting $`\eta h_{K^+}`$ from $`h_H`$ leaves nonnegative coefficients on the convex maxima, plus a linear term. This is the support of a translated polytope $J$. All three bodies $`K^+,K^-,J`$ have lifts of at most $2g$ inequalities each. In (1) replace the individual unit sources by the appropriate nonnegative coefficients and translate the projection. Impose

```math
 q=j+\eta(u+v),\qquad j\in J,\quad u\in pK^+\cap pK^-,
 \quad v\in(1-p)K^+.                                              \qquad (3)
```

Homogenization by the indicated coefficients is linear, costing at most $8g$ inequalities. At scale zero the projected recession cone is zero by boundedness, and zero is feasible. Thus the first endpoint $p=0$ is free, since $`H=J+\eta K^+`$.

If $f$ vanishes on a full vertex cone, the two convex parts have a common gradient there. Indeed both are linear on that cone, by the zero convexity gaps in the comparison sum. A maximizing point of either body at an interior direction realizes its linear functional throughout the cone, since a linear nonnegative difference vanishing at that interior direction vanishes identically. The gradients therefore agree and are the same point of both bodies. At that interior direction decompose the unique exposed vertex of $H$ as the maximizing sum from $J$ and $`\eta K^+`$. This proves feasibility with $p=1$.

Finally, equality at any support of $H$ in (3) requires $`y^\top u=p h_{K^+}(y)\le p h_{K^-}(y)`$. Nonnegativity of $f$ and positive $p$ give the claimed zero. Each use has its own preimages linked by the **same point** $q$. Repeating (3) does not remove summands repeatedly from $H$.

Apply (3) to a bit signal $`0\le t\le A`$ with weight $1-p$, and to $A-t$ with weight $p$. At a touching normal with $`A\gt0`$, the bit probability is forced to be binary, with $t=Ap$. Where $A=0$ there is no restriction on $p$. This distinction is used in [the charged subfamily](prefixes.md).

## Checks

[The fixture](fibers.py) verifies (1) and (2)'s branch implications at 189 allocations and directions, including 61 maximizing allocations. The three displayed gates have support $`m+\max(0,2m)+\max(0,-w_3)`$ with $`m=\max(0,-w_1)`$ on the box control with the first slot enlarged. It includes the two lower facet normals and their sum as incidence tests. [Faces.lean](Faces.lean) checks the finite zero-gap implication, the two implications at a branch, the scalar equality for (3), integrality at positive scale and [the midpoint test](fibers.md#a-common-midpoint-defeats-the-affine-inference). All five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometry and cost bounds are hand proofs. The estimates give no polynomial upper bound for $c$ on the full list.
