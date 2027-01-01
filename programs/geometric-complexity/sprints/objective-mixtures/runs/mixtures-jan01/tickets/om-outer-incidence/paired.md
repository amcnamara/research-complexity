# Simultaneous dependencies in the two cones at an actual contact

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Work at the [one prescribed pure facet](anchor.md) with any local indicator lift. For almost every disjoint pair in the test below, a matrix made from its **actual contact** can be subtracted from a positive sum of **single-hit contacts**, leaving an entrywise nonnegative matrix. Yet the difference lies outside the cone of nonnegative sums of feasible contact products. Even an arbitrarily small positive subtraction has this property.

This persists simultaneously inside smaller faces of both cones. In $`\Omega(r/\log r)`$ successive stages for polynomial budgets we can drop an independent dependency among extreme rays **on each side at once**, by fixing just two indicator bits per stage. With a third bit we can also force the same list of single hits to give linearly independent vectors on both sides. All supporting certificates and preimages can be chosen freely up front. The obstruction survives every choice of outer body in the question.

The stronger test uses only two-mask contacts and translations. A [small pair](tangents.md) realizes all of it. The resulting dependencies by themselves leave the global indicator price open.

## 1. The two cones and the contacts

Use the notation and [coupling](conditional.md#1-fixed-choices-and-the-quantitative-statement) of the earlier conditional obstruction. At the anchor $A$ write $`F=P^{w_A}`$. Keep its $p$ live outer inequalities, with slack $s$. Let $h$ be the local indicator lift size and $`H=h+3p`$. The coupled domain $X$ includes the chosen preimages of all required vertices, the indicator lift and the outer lift, with $`\delta t_i\le s_i\le M t_i`$ for fixed positive constants. Its physical image avoids every ridge marked by a prescribed word. These are the two cones.

* $`U=\{y\in\mathbb R^p:y\ge0,\ y\perp K\}`$, where $K$ is the kernel of the physical map on the linear space of outer slack changes. Each such multiplier makes $`y^\top s`$ a well-defined nonnegative affine slack on $F$.
* $D$ is the cone of the $H$ homogenized slacks of $X$ and one extra coordinate $`\ell`$ for nonnegative mass. Impose all homogenized equations. Denote its vectors by $x$ and their outer slack subvector by $`s(x)`$. A positive-mass vector gives a point of $X$ after normalization. Mass zero gives a recession direction with $`s(x)=0`$ by the coupling and bounded indicators.

Both cones are intersections of linear subspaces with nonnegative orthants, also after taking faces. For $D$ take the linear image of the space of homogeneous solutions **before** imposing nonnegativity on the slack and mass coordinates. This treats unbounded fibers and ignores lineality with zero slack change.

Take the $`m=r-1`$ test labels, pure directions $`v_B`$ and pinned slopes $`b_V`$ of [conditional, section 1](conditional.md#1-fixed-choices-and-the-quantitative-statement), indexed by $`B,V\subseteq[m]`$. The hit count is $`|B\cap V|`$ and $`v_B^\top b_V=g(|B\cap V|)`$ with $`g(j)=(j-1)(j-2)/2`$. Fix any slack change $`d_V`$ with physical change $`-b_V`$. Existence follows from the [steps at the anchor](anchor.md#1-there-is-always-a-facet). For a rank-one matrix $`y x^\top`$ define two linear readings, extended by linearity to matrices,

```math
        L(y x^\top)=y^\top s(x),\qquad
        R_V(y x^\top)=y^\top d_V\,\ell(x).
```

For all $`y\in U,\ x\in D`$,

```math
            L(y x^\top)\ge0,\qquad
            L(y x^\top)=0\ \Longrightarrow\ R_V(y x^\top)\ge0 .        \qquad (1)
```

Indeed at positive mass the normalized point of $X$ permits a small physical step along $`-b_V`$ inside $F$ by avoidance of all marked ridges. The lifted step can differ from the scaled $`d_V`$ by any kernel element. Multiplication by $y$ removes that ambiguity. A nonnegative sum of products satisfying zero total $L$ therefore also has nonnegative $`R_V`$.

For every $B$ choose **any** required vertex $`z_B`$ winning at $`v_B`$ over $F$, possible by the [support restriction](anchor.md#1-there-is-always-a-facet). Take its designated lift $`x_B\in D`$ of mass one. Choose any supporting multiplier $`y_B\in U`$ for the slack of $`v_B`$ over $F$. Then

```math
       T_B=y_B x_B^\top,\quad L(T_B)=0,\quad
       R_V(T_B)=g(|B\cap V|) .                                         \qquad (2)
```

These same choices are used for every subsequent restriction. In particular one never needs a common preimage of translated vertices.

## 2. A strict difference inside all the tested faces

Fix any family of $N$ subsets of the rows $B$, called cells, before looking for exceptions. For every disjoint pair $`B_0,V`$ outside a fraction at most

```math
                    p(H+1)N(2/3)^m ,                                   \qquad (3)
```

the following holds in every cell $E$ containing $`B_0`$. Write $`S_E=\{B\in E:|B\cap V|=1\}`$. Then

```math
            \mathrm{supp}(T_{B_0})\subseteq
                    \bigcup_{B\in S_E}\mathrm{supp}(T_B) .              \qquad (4)
```

For a fixed cell and coordinate pair, take the rows there positive at the pair and all columns $V$ having no single hit against these rows. This is a rectangle avoiding single hits, hence covers at most $`2^m`$ disjoint pairs by [the last-bit argument](conditional.md#3-proof-by-allowing-the-step-length-to-vary). The stated many rectangles suffice for every failure of (4). The denominator is $`3^m`$. Extra finite lists of nonnegative observations on the contacts can be included at their own number of rectangles per cell.

Choose arbitrary strictly positive weights $`\alpha_B`$. For all sufficiently small $`\epsilon\gt0`$ the matrix

```math
           M_E=\sum_{B\in S_E}\alpha_B T_B-\epsilon T_{B_0}             \qquad (5)
```

is entrywise nonnegative, with no change in the support of the positive sum. The same $`\epsilon`$ works across all cells and all surviving pairs by finiteness. One may even subtract the sum over all surviving misses in the cell for this $V$, after decreasing $`\epsilon`$ once, giving matrices additive across subdivisions. For the rest use just the displayed subtraction.

Let $`U_E,D_E`$ be the minimal faces containing respectively the $`y_B,x_B`$ for $`B\in S_E`$. These faces just impose the common coordinate zeros. By (4) they also contain $`y_{B_0},x_{B_0}`$. Indeed the latter vectors are nonzero by (2). Every column of (5) belongs to $`U_E`$ and every transposed row to $`D_E`$, by the linear subspaces and nonnegativity. Yet

```math
                  L(M_E)=0,\qquad R_V(M_E)=-\epsilon .                 \qquad (6)
```

By (1) the matrix cannot be a nonnegative sum of products from even the original two cones. In the language of [Aubrun, Lami, Palazuelos and Plávala, v3, Theorem A](https://arxiv.org/pdf/1911.09663v3#page=4), it belongs to the maximal tensor cone of the two faces and lies outside their minimal tensor cone. In fact for orthant sections every nonnegative functional on a cone is a nonnegative combination of coordinate functionals on its span, by duality. This proves the maximal-cone assertion directly. The cited theorem characterizes when **some** such matrix exists. Here the signed difference must use the supplied contacts, the same observations and the separating reading of an actual pinned word.

The single-hit prices in $`S_E`$ cannot have a common maximizing point on $F$. If they did, a winner at their positive average from the required list would be such a point as well, by support agreement. A short step there along $`-b_V`$ stays in $F$ and preserves all their equalities. By (4) the $`v_{B_0}`$ slack vanishes both before and after the step, which contradicts its strictly positive change.

## 3. A simultaneous drop on both sides

Use all cells fixing any $q$ or fewer of the $p$ original indicator bits of $`z_B`$, so $`N\le\sum_{j\le q}2^j\binom pj`$. For polynomial $`p,h`$, taking $`q=\lfloor c r/\log_2 r\rfloor`$ with small enough constant $`c\gt0`$ depending on the degree bound makes (3) exponentially small. In what follows keep one surviving disjoint pair, with subscripts $0$ for its data.

Call an extreme ray dependent if it lies in the linear span of the other extreme rays. In each of $`U_E,D_E`$ split off all remaining rays as one-dimensional direct summands. Indeed any linear relation has zero coefficient at each of those rays. The cone is the direct sum of their nonnegative spans and the cone generated by the dependent rays. Projections onto these summands are positive, meaning that they map the cone into itself.

**Retain just the dependent parts** of (5) on both sides. This gives a matrix $`M'`$ whose columns and transposed rows lie in the respective dependent parts. To check the projection on the left, every column remains in the first cone so the matrix stays entrywise nonnegative. Every new row is in the linear space of the second cone, hence in that cone. The same argument on the right preserves membership of the columns in the first dependent part, which is a face by the direct sum. Each discarded term with a one-dimensional factor is a nonnegative product of cone vectors, by the same column and row argument. The functional $L$ is nonnegative on all these pieces and on the remainder, since it sums entries. Thus all have value zero. Each discarded term has nonnegative $`R_V`$ by (1), so

```math
                  L(M')=0,\qquad R_V(M')\le-\epsilon .                 \qquad (7)
```

Let $u$ be the mass column of $`M'`$. Thus $`u^\top d_V\lt0`$. In particular $`u^\top s(x_0)\gt0`$ by (1).

* Some coordinate $i$ with $`s_i(x_0)\gt0`$ is positive in $u$, hence on a dependent ray of $`U_E`$.
* Some outer slack coordinate $j$ with $`s_j(x_0)=0`$ is positive on a dependent ray of $`D_E`$. Otherwise every row of $`M'`$ has outer slack support contained in the support of $`s(x_0)`$. At positive mass the physical point of such a row must be $`z_0`$. Indeed a functional exposing just this vertex has a supporting certificate on $F$, vanishing on $`s(x_0)`$ and thus on those slacks. At zero mass the outer slacks vanish. Replace every row's outer slacks by its mass times $`s(x_0)`$. Their differences are in $K$.

For the last replacement, the matrix of differences has all rows in $K$ and all columns in $`K^\perp`$, since each old column and $u$ belong to $U$. Its trace vanishes. For example, left multiplication by orthogonal projection onto $`K^\perp`$ fixes it, and right multiplication kills it, so use cyclicity of trace. Consequently $`L(M')=u^\top s(x_0)\gt0`$, contradicting (7). This proves the second bullet even if the lifted slacks over a vertex differ.

Fix the next two bits to $`t_i=1,\ t_j=0`$. In the new cell each single-hit certificate has coordinate $i$ zero by contact. Every new preimage has outer coordinate $j$ zero by the coupling. Both faces decrease properly and **each loses a dependent extreme ray**. Thus on both sides

```math
          \#\{\text{extreme rays of the face}\}-\dim(\text{face})
```

drops by at least one. For a proper subface the dropped rays span the quotient of the two linear spans. A dropped dependent ray can be omitted from that spanning set. At the final cell (7) still requires dependent rays on both sides. The initial excesses are therefore at least $`1+\lfloor q/2\rfloor`$ simultaneously. All choices of the next two bits may depend on the cell and the surviving pair. The list in (3) already included their outcomes.

## 4. The same hits can force rank on both sides

At a step as in section 3 choose a single hit $`B'`$ in the current cell with $`y_{B',i}\gt0`$. This is possible by the definition of $`U_E`$. Since $`s_i(x_0)\gt0`$, $`z_0`$ loses at $`v_{B'}`$. In particular $`z_{B'}\ne z_0`$. Some outer slack $`j'`$ vanishes at $`x_0`$ and is positive at $`x_{B'}`$, by the vertex certificate in section 3. In addition to the two restrictions there, fix $`t_{j'}=0`$.

Repeat for $`l=\lfloor q/3\rfloor`$ steps. The chosen hits in order followed by the original miss have independent $y$ vectors **and** independent $x$ vectors. In each list the coordinate selected for the hit, $i$ or $`j'`$ respectively, vanishes on every later vector, including that of the miss. The last vector in either list is nonzero. This proves the assertions by triangularity.

In particular for generic positive weights the matrix (5) in the starting cell has ordinary rank at least $`l+1`$. Indeed specialize to weight one on the chosen hits and zero on the others. The two independent lists and nonzero diagonal coefficients give this rank for any nonzero subtraction. Some minor is therefore a nonzero polynomial in the weights and the subtraction size. It stays nonzero generically even inside the open range ensuring positivity on the specified support. This can hold simultaneously for the finitely many surviving pairs. This last rank estimate concerns a choice of weights. The sign and face assertions apply to **all** strictly positive weights.

## 5. Limit of the two-sided test

The proof used full-mixture support to get the required $`z_B`$ and in the common-optimizer observation at the end of section 2. For the matrix and dependency assertions alone it suffices that the designated vertices supply support at the $`v_B`$, lie in the inner projection and permit the indicated translations together with the whole inner projection.

This distinction matters even along the exact contact examples. Take the [open version at rank two](tangents.md#5-open-sets-approaching-all-the-contacts) with total lift cost $`O(d)`$, where here $`d=\binom{3r}2`$. For each $B$ approach $`w_A+a v_B`$ with $`a\gt0`$ small, by adding a still smaller positive multiple of the uniform price. The sum before the last addition has rank at most two. After addition we have an open set of contacts, so the exposed vertices there belong to the inner body. Choose a strict winner nearby. By finite gaps it lies on the pure facet and maximizes $`v_B`$ on that facet. This works for all $B$ on the same pair. The pure facet has codimension one by the [tight slope span](anchor.md#1-there-is-always-a-facet) and the available translations there.

Keep just the vertices won on the open contact neighborhoods. All avoid every marked facet by translation. Their indicator lift costs $`O(d)`$ for the supplied outer lift by the [single-shift comparison](incidence.md#1-which-supports-are-charged), and restricts to the anchor by the local face equations. Thus **both** long dependency chains and the high ranks under the stated choices occur at linear cost in pair dimension on this restricted list. This also tests against a common summand creating the [large ridge lists](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope).

The missing implication is a lower bound on charged inequalities from interaction across **all** further mixture contacts in the same lift. Counting these dependencies at pure derivative rows cannot supply it. The argument at the [same comparison pin](incidence.md#scope-and-comparison) uses no general objective or external lower-bound premise. It concerns a different issue from the [fixed direction cover](../om-switch-outer/menu.md). Formal and priority status are separate from the author proof.
