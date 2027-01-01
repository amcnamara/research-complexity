# Two extra inequalities suffice for an unbounded ratio

For the widths of [the first test](excess.md), **already at excess two**, every local flag can cost two while degree costs $`k+1`$. This time the separation occurs inside **one** visible facet. We give a lower certificate for the direct description and account for the two additional rows explicitly.

## A tight comparison budget

Use integer $`k\ge2`$. Take a height $`0\le v\le2`$ and $k$ triples, with constraints for each $`1\le i\le k`$

```math
 0\le x_i,y_i\le1,\qquad 0\le b_i\le 1+v-x_i-y_i .
```

Take one final triple with

```math
 0\le p,r\le1,\qquad 0\le l\le1/2+v-p .
```

This full-dimensional visible body $Q$ has $`q=3k+4`$. Its direct $`2q`$ rows attain the elementary fooling-set lower bound. Here is the certificate, following the switch method of [Fiorini et al., Proposition 5.9](https://arxiv.org/pdf/1111.0444v2#page=19) and [the published coupled comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/optimal.md) at `f4d450b968727d3f48567df007f1b3cee700d2ac`. The visible body need not be a combinatorial cube.

Order the variables by concatenating $`(y_i,b_i,x_i)`$ for successive triples and ending with $`(r,l,p,v)`$. Use the two interval endpoints as states, with plus at the upper end and minus at zero, **reversing** this assignment for $`y_i`$. Denote by the plus row the slack vanishing at the minus end, and conversely. A zero length interval may have both slacks zero.

For the row of sign $a$ at position $j$ assign sign $a$ through $j$ inclusive and the opposite sign thereafter. Evaluate height and the unit coordinates before the dependent endpoints. The one adjustment is in the column for the plus row of $p$, where we set $`p=1/2`$.

* At height two every choice of endpoints is feasible with both types of dependent intervals of positive length. At height zero the pair $`(x_i,y_i)`$ moves from $`(0,1)`$ through $`(0,0)`$ to $`(1,0)`$ as the plus prefix advances. At its own plus test the $`b_i`$ interval has length one. Before the plus test of $p$ we have $`p=0`$ at height zero, so the plus test of $l$ has length $`1/2`$. The exceptional test has positive $p$ and a zero length $l$ interval.
* Every assigned slack is positive. For $`j\lt j'`$ and equal signs, the later row vanishes at the earlier column. For opposite signs the earlier row vanishes at the later column. The position of $p$ in the exceptional column does not affect those zeros, since the earlier-column rule there only queries the later height and the later-column rule only queries earlier variables. For opposite rows of the **same** variable, at least one cross slack vanishes, including at $p$ by its minus test.

For any description, express each of the tight visible row slacks as a nonnegative combination of lifted slacks by LP duality and choose one lift of every listed point. Each lifted row then contributes a nonnegative rank-one table. One such table cannot cover two assigned entries because at least one cross entry is zero. This proves the lower bound, including free equations, arbitrary real coefficients and unbounded lift fibers.

## The supplied lift

Replace the four unit rows in every triple by the four nonnegativities

```math
 z_i,\quad x_i-z_i,\quad y_i-z_i,\quad 1-x_i-y_i+z_i .
```

Use the analogous four states $`T,p-T,r-T,1-p-r+T`$ in the last triple. Keep the dependent intervals and the upper height bound. Write $`Z=\sum_i z_i/(2k)`$. Replace the lower height row by $`V`$ given by $`v\ge Z`$. Add precisely two rows,

```math
 v+T\ge 2Z,\qquad v+p-T\ge 2Z .
```

The projection retains the original variables. For any visible point take $`z_i=\max(0,x_i+y_i-1)`$. Each is at most $v$ by the corresponding interval, so $`2Z\le v`$. Any feasible last table can be used. The reverse inclusion follows by summing pairs of states and by $`Z\ge0`$. This is a bounded lift. The visible facet $`v=0`$ has a cheaper description than the body. Each earlier triple becomes a simplex with four rows. The last triple uses at most five rows after dropping $`p\le1`$, so this facet costs at most $`4k+5`$.

All rows are genuine facets. Here are points with just one tight row. Unless specified take $`v=3/2`$, all state tables uniform and dependent coordinates at interval midpoints. This default is strictly feasible.

1. For one zero cell use three equal positive cells in the same table. For a dependent endpoint set just its coordinate there. For the height cap set $`v=2`$. Recompute dependent midpoints after changing tables or height.
2. Take all $`x_i=y_i=1/4`$, $`z_i=e`$ for $`0\lt e\lt1/16`$, so $`Z=e/2`$. Take $`p=1/4,r=1/2`$ with the dependent coordinates at interval midpoints. For $V$ use $`v=Z,T=1/8`$. For the first extra row take $`v=3Z/2,T=Z/2`$. For the second use $`T=p-Z/2`$ at that height.

Thus $`a=2q+2`$. For $`C=Q`$, $`R=2Q`$, use the scaled direct positive description of cost $`b=2q`$. All signed real objectives and ties refer to this single identity. The total is $`4q+2`$. Restoring the direct negative lift removes the extra two rows and reverses the equal-count replacements, giving $`4q`$ total with widths one. Full redesign may take just the direct copy of $C$ and a negative point at zero for $`2q`$ rows. This leaves the range $`q\ge2`$ for the negative dimension. These are only comparisons of the stated prices.

## Every flag at width two

Except for $`v=0`$, all defining faces have full preimages at width at most two by the state sums or retained rows. On $`v=0`$, we have $`p\le1/2`$. Two eligible lists cover this facet.

* $V$ tight and $`T=0`$ force $`v=Z=0`$. Their image contains the half with $`r\le1/2`$ since $`p+r\le1`$.
* $V$ tight and $`p-T=0`$ likewise force $`v=Z=0`$. Their image contains the half with $`r\ge1/2`$ since $`r\ge p`$.

The sections with the stated last tables and all $`z_i=0`$ verify these inclusions. To lift any flag take one facet cut per step as in [the first test](excess.md#all-flags-at-short-width). If the special cut occurs, use the half containing the **final vertex**. At any vertex of $`v=0`$, $r$ is zero or one since it is an independent interval coordinate on that facet. Thus the chosen half contains points of the relative interior of every later flag face, including the face at the special cut. Interpolate from the vertex toward a relative interior point by a small positive amount. The full preimage cuts preserve those witnesses. This proves the least-face and strict-increment conditions. The entire inverse of $`v=0`$ uses $V$ and the $k$ zero cells, so $`h_d\le k+1`$ by a continuous section.

## Obstruction inside the facet

Use the relatively open part of $`v=0`$ with every other visible inequality strict. Above it all $`z_i=0`$. If $`0\lt T\lt p`$, both extra rows are strict. Any list of length at most $k$ tight there can be preserved while moving into the interior. If $V$ is absent just raise $v$. If present, some $`z_i`$ is absent. Increase that cell by a sufficiently small amount and $v$ by that amount divided by $`2k`$. The other cells in that triple have positive margins, and **all last table entries**, even any additional zeros, stay fixed. Thus the full $`Y_k`$ above the patch uses only $`T=0`$ or $`T=p`$. Neither single row at those ends suffices either. For $V$ alone one may move the last table to an interior feasible state first. For a single extra equality at $`T=0`$ or $`T=p`$ increase a first cell slightly and put $`v=2Z`$. For all remaining single rows at the patch, increasing $v$ alone works. This proves $`h_c=h_f=2`$.

We can deform the projection on $`Y_k`$ off a point. Write the open patch as $`D\times(0,1)`$ with last coordinate $r$, and choose $`d_0\in D`$. Take a continuous bump $`0\le\beta\le1`$ on $D$, equal to one at $`d_0`$ with compact support in $D$. Interpolate $r$ toward the following target with weight $`\beta(d)`$, keeping all other visible coordinates fixed.

```math
 T=0:\ \min(r,1/3),\qquad
 T=p:\ \max(r,2/3).
```

The two cases are disjoint since $`p\gt0`$ on this patch. On the compact support $p$ is bounded away from zero. Near $`r=0`$ only $`T=0`$ is possible because $`T\le r`$, and near $`r=1`$ only $`T=p`$ is possible since $`p+r-T\le1`$. Thus the deformation is unchanged near the ends and extends continuously by the original projection elsewhere. The final map misses $`(d_0,1/2)`$. Its image on top homology vanishes over every field, proving $`h_d=k+1`$.

This is a restricted hand proof. Two additional genuine facets suffice despite the tight direct budget. It does not imply that either one or zero excess permits the same behavior.
