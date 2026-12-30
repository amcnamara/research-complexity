# One outer lift on open neighborhoods of every split

**Separate tradeoff.** Let $n\ge5$, $m\ge2$, $t=n-m\ge1$. A single zonotope $Q$ with $2n^2$ lift inequalities and a single polytope $T$ with $O(n^3)$ lift inequalities satisfy $C_n+Q\subseteq T$ and

```math
 F_T(w)=F_{C_n}(w)+F_Q(w)
```

throughout the union of **all** open $\ell_1$ balls of radius four around the ordered-prefix centers in these sizes, with the same assertion on all positive scalings. Here $F$ denotes the full maximizing face. Thus the sum of the slacks, on every column simultaneously, has nonnegative rank $O(n^3)$ on this union. At the centers alone [the smaller cost](prefix.md) is enough. No full identity outside the tested neighborhoods follows.

The proof combines the [price-cone argument](cone.md) with [RED's strengthened branches](../expanded-probes/intersection.md#open-radius-four-at-the-original-order-of-cost) at `303343aae`. The latter already give this radius at cost $O(tn^2)$ per split with zero summand. Here the number of splits is exponential. The additional step is to make dual certificates for all of them fit in one cone using the signs of fixed linear readings. This is a size bound on a family of outer relaxations.

## Signs with slack

For $w$ let $`c_i=-\sum_{j\ne i}w_{ij}`$ and use all $n^2$ readings $`a_{ij}=2c_i-c_j`$, including $i=j$. At a unit center, every selector has

```math
 c_i=C=2(t-1)(m^2+1)+m^2
```

and every payload has $c_i\le U=t(2m-1)-2(m-1)$. Here $C\ge10$ and $C-2U\ge10$. Indeed the second difference equals $(2t-1)m^2-4(t-1)m+4t-6$, increasing for $m\ge2$ and increasing in $t$. At $(t,m)=(3,2),(2,3),(1,4)$ it is respectively $10,17,14$. Each reading changes by less than eight in the indicated ball since every edge coefficient has magnitude at most two. For a selector all readings in its row are greater than two. For a payload at least one reading is less than minus two.

Use $`H=A^\top[-1,1]^{n^2}`$ for these readings $Aw$, and $`z=\sum_{ij}z_{ij}`$ with $`z_{ij}\ge\pm a_{ij}`$. In the cone take $\lambda\ge0$ and

```math
 \begin{aligned}
 0\le s_i\le\lambda,\quad \lambda\le\sum_i s_i\le(n-2)\lambda,\qquad
 s_i&\le z_{ij}+a_{ij}\quad\text{for every }j,\\[0pt]
 \lambda-s_i&\le\sum_j(z_{ij}-a_{ij}).
 \end{aligned}
```

At exact height all $`z_{ij}=|a_{ij}|`$. If a reading in row $i$ is nonpositive then $s_i=0$. Otherwise $s_i=\lambda$. Thus every exact-height point of positive scale gives a valid split. The sign margins show that all the desired prices pass at their stated scale. Also impose $`|w_e|\le(2n^2+6)\lambda`$ on every coordinate including singles. At scale zero this forces $w=0$. Call the support bound $\beta\ge0$.

## Fixed matrices for the branches

At scale one put $\sigma_i=s_i$. To verify validity on exact signs, we describe the following sets for binary $\sigma$. Each has a formulation

```math
 U_l=\{x:\exists v,\ L_l(x,v)\le b_l+D_l\sigma\}
```

of $O(n^2)$ inequalities, fixed matrix, and right sides affine in $\sigma$. The index $l$ ranges over one branch per possible selector, one zero branch and one branch for all counts at least two. The coordinates $x$ include singles and pairs, initially in the unit cube. Throughout, selector and payload refer to $\sigma$. Require each payload pair to be at most both its singles.

* In branch $i$, if label $i$ is a selector, set the selector vector to the unit vector there, all selector pairs to zero, its cross entries to the corresponding payload singles and every other cross entry to zero. If label $i$ is a payload this branch consists of the origin.
* In the zero branch, set selector singles, selector pairs and all cross entries to zero.
* In the last branch use $Y$ for selector pairs, $Z$ for cross entries, $y$ for selector singles and $x'$ for payload singles. Impose $\sum y\ge2$, $\sum y-2\sum Y\le0$ and $\sum Z\ge2\sum x'$.

All local conditions cost a constant per coordinate by bounding each required violation by a fixed constant times the number of false role conditions. Split cross conditions by orientation. In the three sums use one copy per entry and role, constrained to equal the entry for the corresponding roles and zero otherwise, by the same rule. For example a copy for an oriented selector-payload pair is in $[0,1]$, at most $\sigma_i$ and $1-\sigma_j$, differs from the original by at most $1-\sigma_i+\sigma_j$, and vanishes on any false condition. This proves the asserted fixed-matrix form including both orientations. The matrix and coefficients are bounded integers, with $O(n^2)$ variables and nonzeros per branch.

Every true word belongs to some branch. At a center of the designated split the last branch has selector contribution at most zero and remaining score at most $(m-2)\sum x'\le m(m-2)$, by summing the payload pair bounds and using the cross condition. Thus it loses by at least $2m+1\ge5$. The other branches have binary generators by common thresholding of the payload coordinates. A false binary generator misses a nonempty set $E$ of payload pairs relative to its true completion. Its central deficit from that completion is $`2|E|`$. To win after perturbation would require at least $`2|E|`$ of perturbation on those coordinates and at least $`2|E|`$ elsewhere to catch an empty prefix (also zero there). Hence the convex hull of the branches has exactly the true support on the stated open balls. This repeats the radius argument with a relaxed last branch.

## Passing the bounds through one price cone

For each branch require a nonnegative vector of dual variables $\eta_l$ satisfying

```math
 L_l^\top\eta_l=(w,0),\qquad b_l^\top\eta_l+
 \sum_{a,i}(D_l)_{ai}\,v_{lai}\le\beta.
```

Use variables $`v_{lai}`$ only for nonzero coefficients. For a common constant $K$ impose

```math
 0\le\eta_{la}\le K\lambda,\qquad
 0\le v_{lai}\le\eta_{la},\qquad
 v_{lai}\le K s_i,\qquad
 v_{lai}\ge\eta_{la}-K(\lambda-s_i).
```

At positive scale and exact height $`v_{lai}=\eta_{la}(s_i/\lambda)`$. Thus by weak duality $\beta$ certifies the score bound in each branch for that split, hence on all words. A branch can be empty when there is only one selector. Its emptiness does not affect validity.

For inclusion of the desired tests we need bounded witnesses also for the empty branch. At unit scale $`|w_e|\le 2n^2+6`$ and $`0\le\beta=h_{C_n}(w)\le D(2n^2+6)`$. For any nonempty branch strong LP duality gives the certificate. For the empty last branch use the cube bounds to represent $(w,0)$, then add a nonnegative multiple of a Farkas infeasibility certificate with negative right side. In either case add a nonnegative slack to the bound to get standard-form equations. Any feasible nonnegative linear system admits a solution on independent columns by eliminating dependence on its support. A nonsingular minor and the determinant bound now give a common $K$ with $O(n^2\log(2n))$ bits for all unit prices and all binary $\sigma$. The matrices have $O(n^2)$ rows per system and polynomially bounded integral entries. The argument only uses bounded real right sides. Scale these witnesses linearly.

This proves admissibility with $O(n^3)$ inequalities and variables. [The scale lemma](cone.md#proof-from-prices-to-factors) gives $Q=M H$ and the outer lift $T$ (boxed if necessary), with polynomial-bit scale sufficient. Equality of supports on the open test set gives equality of faces there. Indeed at any interior direction $w$, the right derivative of the support along any fixed direction $v$ is $`h_{F(w)}(v)`$ by retaining the finitely many winners. Agreement in all directions identifies the whole face, including all ties. At radius four continuity only gives the value. We do not assert sharpness for this new lift.

The [parity menu tests](conflict.md) can be adjoined on the ambient coordinates by adding the corresponding zonotope and intersecting the two enlarged outer sets as in [the sum rule](cone.md#using-several-absolute-values). This retains the neighborhood equality and the menu support comparisons at the same cubic order. The new readings can be nonzero on the conflict exposing direction. The earlier claim about a whole negative summand tying there concerned the simpler central construction.
