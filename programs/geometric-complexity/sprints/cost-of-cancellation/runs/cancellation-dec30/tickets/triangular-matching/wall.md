# A physical charge in addition to the rank of the input rows

**Candidate.** Consider any exact homogeneous support graph in [the scalar model](faces.md). Let $r$ be the rank of the raw comparison rows $v_i$, excluding the free output. On **every** full-dimensional open comparison cell, there exists a compatible fractional mask for which the gradients of the strict preactivations with nonnegative backward coefficient have rank $r$.

In particular let $T$ denote the indices persistently tied on such a cell. For at least one mask,

```math
G\ \ge\ r+\left|\,T\cup\{i:\lambda_i\lt0\}\,\right| . \qquad (50)
```

This is an additive bound on distinct physical comparisons. Every lower bound on the negative count that holds for **all** compatible masks on the cell can be added to $r$. The mask in (50) need not work on a different cell. A negative gate that is tied costs only once in the union.

## Why the mask matters

Take $`r_i=(w_i)_+`$ on $d$ independent coordinates, one further hinge $`b=(\sum_i r_i)_+`$, and output $`2b-\sum_i r_i`$. This is the support of the unit cube. On the negative orthant $b$ is tied. Selecting its lower endpoint gives $d$ strictly negative backward coefficients at the first $d$ gates, even though $`G-r=1`$. Its upper endpoint gives all those coefficients positive. In particular (50) would be false for arbitrary compatible masks. The same redundant pair of terms can be applied to a positive sum of hinges in a matching graph.

## Reading the whole rank in one resolution

Fix a price $w$ in the given cell. Let $I$ be the strict indices. For $`i\in I`$ let $`p_i`$ be the linear form obtained by extending the strict magnitude $`|z_i|`$ from the cell. Then $`p_i(w)\gt0`$. The rows $`p_i`$ span exactly the raw row space. Indeed on the cell substitute the fixed strict branches, with tied outputs zero. By triangularity each preactivation is a linear combination of raw rows, and subtracting the earlier activations expresses each raw row in terms of the preactivations. A tied preactivation has zero linear form. Moreover, on **any** price on which all the strict branch choices remain weakly compatible, the same linear expressions give the preactivations, with the tied ones still zero. This follows by induction on the first index where equality could fail. Equivalently these branch choices are possible exactly when $`p_i\ge0`$ for every $`i\in I`$.

All mask freedom on the cell lies in $`s\in[0,1]^T`$. The backward coefficients $`\lambda_i(s)`$ are continuous by [(2)](faces.md#resolutions-and-a-signed-identity). Assume for contradiction that the strict indices with $`\lambda_i(s)\ge0`$ always fail to span. In particular $r\gt0$.

### A continuous direction towards a wall using only negative indices

For each $`J\subseteq I`$ for which the rows outside $J$ in $I$ fail to span, choose a vector $`v_J`$ annihilated by those outside rows but not by all rows in $I$. Choose one strictly positive linear combination $\ell$ of all $`p_i`$ that is nonzero on every one of these finitely many vectors. Each forbidden coefficient choice is a proper hyperplane. Orient the vectors so $`\ell(v_J)\lt0`$.

Sum over these $J$ and set

```math
v(s)=\sum_J v_J\prod_{i\in J}(-\lambda_i(s))_+,\qquad
u(s)=\frac{v(s)}{\max_{i\in I}(-p_i(v(s))/p_i(w))}.
```

The full set of strict negative indices at $s$ is an eligible $J$ with positive product. Hence $`\ell(v(s))\lt0`$, the denominator is strictly positive and $u$ is continuous. Every strict index with $`\lambda_i(s)\ge0`$ is outside each contributing $J$. Its row annihilates $u(s)$.

At $`w+u(s)`$ all $`p_i`$ are nonnegative, at least one vanishes, and each strict index with nonnegative coefficient keeps its original positive magnitude. By continuity and compactness choose a **single** $`\epsilon\gt0`$ small enough that at

```math
w'(s)=w+(1+\epsilon)u(s)
```

all those nonnegative-coefficient strict comparisons still have their original signs. Indeed the continuous image of the mask cube at the wall is compact, $u$ is bounded and the unchanged magnitudes are bounded below by the smallest original strict magnitude. At least one formerly strict comparison now has the opposite strict sign. Otherwise all original strict choices would still be weakly compatible, contradicting a negative value of a linear form $`p_i(w'(s))`$ at an index attaining the denominator. Every such reversal has $`\lambda_i(s)\lt0`$.

### Aligning every original tie at once

Use the continuous self-map of the tie cube given by

```math
s_i\longmapsto\max(0,\min(1,s_i+z_i(w'(s))))\qquad (i\in T).
```

By [Brouwer's fixed point theorem for a cube, Theorem 2.2 in the linked notes](https://chekuri.web.engr.illinois.edu/teaching/spring2008/Lectures/scribed/Notes3.pdf#page=5) there is a fixed point. For no ties use the unique empty vector. At a fixed point every originally tied slot is compatible with the **new** price as well. Indeed a positive preactivation forces fraction one and a negative one forces zero.

Use the signed slack identity [(3)](faces.md#resolutions-and-a-signed-identity) with this mask at $w$ and row price $`w'(s)`$. The represented point is the true winner because the source cell is open. The original ties contribute zero. Every original strict comparison keeping its sign or becoming tied contributes zero. Each strict reversal contributes its strictly negative coefficient times the new positive magnitude. There is at least one reversal. This contradicts nonnegative slack. Thus some mask has the required spanning property, proving (50).

This argument uses the freedom to choose a **single joint** tie resolution. Choosing each fraction to optimize a different backward coefficient would not prove the assertion. [Gagneux et al., v2, Proposition 6.3](https://arxiv.org/pdf/2501.03017v2#page=12) tests nonnegativity at isolated switches. The simultaneous wall here may switch several comparisons and the original ties may persist on an open set.

## A prescribed direction can be retained by that basis

Fix any nonnegative linear combination $a$ of the strict magnitude rows $`p_i`$. One may choose the mask and a full basis among its strict nonnegative-coefficient rows so that $a$ is in the **nonnegative cone of that basis**. A different $a$ may require a different mask.

First suppose $a$ belongs to none of the cones generated by the strict nonnegative-coefficient rows of a compatible mask. For every $`J\subseteq I`$ such that $a$ is outside the cone generated by the rows of $`I\setminus J`$, separate $a$ from this closed finitely generated cone. This gives a direction $`v_J`$ with $`a(v_J)\lt0`$ and $`p_i(v_J)\ge0`$ for all $`i\in I\setminus J`$. Use exactly these sets and directions in the sum defining $v(s)$. The strict negative set of each mask is eligible, so $`a(v(s))\lt0`$. Some $`p_i(v(s))`$ is negative since $a$ is a nonnegative combination of all the rows. At each nonnegative-coefficient strict index the magnitude at the wall is at least its original value. This is all that uniform preservation and the fixed-point argument need. The same contradiction proves coverage by the cones.

For $a$ outside every proper span of a subset of the rows, remove linear dependencies from the nonnegative representation until it uses independent rows. In each dependence orient a coefficient positively and subtract the largest multiple keeping all coefficients nonnegative. At least one coefficient disappears. The resulting set must be a full basis by the choice of $a$. Such generic vectors are dense in the original cone relative to its span, since it has nonempty relative interior. Only finitely many bases occur, each generating a closed cone. Their union therefore contains the remaining directions too. For a basis obtained by closure one may keep any mask that realized that basis with nonnegative coefficients. This corollary also works in rank zero with the empty basis.

## What the charge yields

The rank is at least the dimension of the support polytope because a direction annihilating all raw rows has zero width. For complete perfect matching and polynomial $G$, [the open-cell consequence of (38)](coverage.md#the-probability-of-a-complete-path) gives

```math
G\ge r+\Omega\left(\frac{N\log\log N}{\log^2 N}\right),\qquad r\ge D-N . \qquad (51)
```

At the minimum possible rank the separate [block argument (37)](charge.md#actual-lower-bound-in-physical-units) gives a larger additive term. These two surplus charges **cannot be summed** without proving disjointness. Formula (51) controls the excess over the actual input rank even for presentations that read lineality directions. For finite uniform absolute error on all real prices take the homogeneous limit first. No such conclusion for arbitrary graphs tested only on finite prices follows from this proof.

For the triangular pair with one moving facet the raw rank equals $`\dim Q=\dim R`$ because the two preimages are full dimensional. Under a nonvertex shift the final preactivation equals the translated support everywhere by [(1)](faces.md#cost-and-translation). Its raw row is already in the span of the earlier rows. Indeed on their annihilator the translated support is linear and nonnegative on both signs, hence zero. Delete that final hinge before applying (50). It is strictly active on all open cells with a unique winner. This saves its unit separately, giving $`k\ge1+\dim Q+\Omega(N\log\log N/\log^2 N)`$ at polynomial size. For a vertex shift the same rank charge applies directly to the full graph without the extra one.

At a boundary price every vertex of its exposed face has some incident full-dimensional cell realizing it. The spanning mask for that cell is compatible at the boundary too, with the same backward coefficients and at most $G-r$ negative ones. Its strict rows on the cell may of course be tied at the boundary. The face itself is recovered by convex hull as in [the common projection argument](faces.md#resolutions-and-a-signed-identity). This extension makes no assertion about every pointwise mask at such a tie.

The physical improvement furnished by (50) is one unit per forced contracting gate outside a full basis at the selected resolution. It gives no second unit for each use of that basis by a later contraction. It does not convert the near-cubic incidence of [(47)](product.md) into a near-cubic count of maxima.

[Wall.lean](Wall.lean) checks the fixed-point alignment and the final slack implication assuming the cube fixed-point principle, continuity of the test preactivations and the slack inequalities. Its printed declaration uses `propext`, `Classical.choice` and `Quot.sound`. Use [the Lean command](ancestors.md#limits) with `Wall.lean`. Construction of the price family, the rank argument, Brouwer's theorem itself and the consequences for matching are outside this formal check.
