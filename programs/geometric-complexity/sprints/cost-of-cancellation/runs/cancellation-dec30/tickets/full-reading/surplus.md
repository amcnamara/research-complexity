# From simultaneous strictness back to physical size

**QUERY · additional author result.** Use the [same cost model](strict.md). For any full-dimensional support in dimension $d$, let $s$ be its minimum worst number of strict comparisons. Then $s=d+j$ with $`j\ge0`$, and the minimum total number of physical binary maxima satisfies

```math
s\le G\le d+2^j(2^j-1).
```

**If $`j\le1`$, then $G=s$.** Both conclusions also hold for the two minima $`S^+,G^+`$ over arbitrary added polytopes. Apply the argument to a summand attaining $`S^+`$ in the same space. For a non-full-dimensional target take coordinates in its affine hull. The comparisons at the dimension bound in [the matching proof](matching.md) are the case $j=0$. In particular any list of independently priced supports with strict minima at most one above their respective dimensions has an **exact physical direct sum** by (2). This applies also with one arbitrary additional block by choosing it last in (2). No claim that all circuits with the same strict cost have the minimum physical size is needed.

## Independent preactivation coordinates

Use a homogeneous graph attaining $s$ and normalize as in (3). In topological order mark as pivots the $d$ tests whose raw row increases the span. Make the **actual differences just before these comparisons** the coordinates $`z_1,\ldots,z_d`$. This change is bijective. The original $d$ independent raw readings are linear coordinates. At pivot $i$ its new preactivation is its raw reading plus a function only of the preceding raw readings. Every intervening nonpivot uses a raw row in their span. Successively subtracting these earlier contributions recovers the raw readings from arbitrary $z$. Both maps are continuous. This change of coordinates is only for the proof. The graph still uses its original inputs.

Consequently each nonpivot test is a signed linear combination of earlier pivot values $`z_i`$, their positive parts and the positive parts of previous nonpivot tests. Indeed each earlier raw pivot reading can be written as $`z_i`$ minus the earlier positive-part terms. In a fixed open orthant of the new coordinates the first two types are linear. On this orthant every pivot is strict, so at most $j$ nonpivots are strict at any point. By continuity the latter bound holds also on the coordinate hyperplanes.

## Counting original nonpivot gates

Call a nonpivot visible on an orthant if it is strict somewhere in that open orthant. For one orthant, form a tree of the nonpivot comparisons. Substitute earlier signs, keeping only nonempty open branches. Skip a test if its resulting linear form vanishes identically. Otherwise keep the node and branch on its strict signs, even if just one strict sign is possible. All paths have length at most $j$. Every visible nonpivot occurs at some node. Indeed its strict set is open and meets the dense union of the open branches, since only finitely many proper hyperplanes are excluded. Thus at most $`2^j-1`$ distinct nonpivots are visible per orthant. The tree bounds the number of original indices from above. Repeated occurrences of one index never add to that count.

Conversely each nonpivot that is not globally tied is visible on at least $`2^{d-j}`$ orthants. Choose an open branch reaching it strictly, and stop there. The list of at most $j$ strict forms on this branch becomes a single linear map on the chosen orthant. Skipped tests are the zero form, since they vanished on open sets. The vector of values at a witness is a nonnegative combination of the signed coordinate columns of the map, with coefficients the absolute coordinate values. It can be represented by at most $j$ of those columns. For completeness, whenever the used columns are dependent, subtract a multiple of a nonzero dependence oriented to have a positive entry. Take the least ratio of a current coefficient to a positive dependence entry. This preserves nonnegativity and the represented vector, eliminating at least one column.

The compressed point is in the **closed** orthant. The prescribed signs of the strict forms are unchanged and the skipped forms are still zero. The pivot formulas agree at zero from either side. Induction on the actual comparisons therefore gives the same nonzero test value at that point. By continuity it remains nonzero in every open orthant agreeing on its at most $j$ nonzero coordinates, at some point close enough to the compressed one. This proves the visibility bound. Counting pairs of orthants and visible original indices in both ways gives at most $`2^j(2^j-1)`$ nonpivots after dropping globally tied gates. This also covers $`j\gt d`$ with a weaker numerical lower bound on visibility.

## Why one extra is exact

Suppose $j=1$. At most two nonpivots remain by the count. If there are two, write their preactivations in the free pivot coordinates as

```math
A(z)=\sum_i a_i(z_i),\qquad
B(z)=\sum_i b_i(z_i)+\lambda (A(z))_+.
```

The one-variable terms are linear on each half-axis and vanish at zero. Some coefficients are zero because a pivot can be later than a given test. There is no input where $A$ and $B$ are both nonzero.

If $A$ depends on just one coordinate, its positive part is another two-slope homogeneous function of that coordinate, hence a linear combination of that pivot preactivation and its positive part. Both are available **before** this nonpivot test. Replace it by an affine operation, preserving all other wires, and obtain the claimed size bound.

Otherwise $A$ depends on at least two coordinates. On each coordinate axis, $B$ vanishes wherever $A$ is nonzero. Where $A$ is zero on that axis, perturb a different coordinate on which $A$ depends to make $A$ nonzero arbitrarily nearby. By continuity $B$ vanishes on the whole axis. Now consider any $z$ with $A(z)=0$. If some $`a_i(z_i)`$ is nonzero, slightly varying that coordinate within its open half-axis makes $A$ nonzero, so $B(z)=0$. If every $`a_i(z_i)=0`$, then $B(z)$ is the sum of the axis values $`B(z_i e_i)`$, again zero. This would make the second nonpivot globally tied. The alternatives prove $`G\le d+1`$.

**Failure of the naive extension.** Even with $j=2$ as an allowance on a given graph, deleting globally tied comparisons need not suffice to achieve $d+2$ gates. For two independent optional matching edges take $`r_i=(w_i)_+`$, then $`a=r_1-r_2`$, $`u=a_+`$, $`v=(u)_+`$ and $`z=(u-a)_+`$. Return $`r_1+r_2+v+z-2u+a=r_1+r_2`$. All five tests are strict somewhere. Only four can be strict together since $v$ and $z$ have disjoint strict sets. This illustrates a pruning failure. The target itself has a two-gate graph. Whether **minimum** physical and strict counts separate at surplus two remains open here.

This argument concerns only one full-input signed graph. The near-dimension estimate has no useful upper-bound content when $j$ is already of order $`d\log d`$. It does not license summing costs of arbitrary face restrictions.
