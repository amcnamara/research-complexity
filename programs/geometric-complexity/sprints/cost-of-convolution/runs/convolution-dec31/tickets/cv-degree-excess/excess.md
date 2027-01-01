# Bounded excess does not control boundary degree

For a bounded real lift $`W:B\to Q`$ use **all** marked intersections, the flag convention and the three widths in [the square comparison](../cv-flag-degree/proof.md#thresholds-for-one-description) at `679ccd9ee5112a660f5ec088d2748419fdf56eff`. A member at width $h$ is any nonempty tight face $`B_I`$ with $`|I|\le h`$ and $`W(B_I)\subseteq\partial Q`$. The boundary is relative. The union $`Y_h`$ first covers the boundary after projection at $`h_c`$. Width $`h_f`$ also requires a separate certificate for each maximal flag. Its successive intersections of members must be nonempty with least containing visible faces the successive flag faces. At each step at least one and at most $h$ new rows occur. Width $`h_d`$ asks for nonzero image on $`\widetilde H_{q-1}`$ into the boundary for $`q=\dim Q`$. Fix any field throughout.

**Counterexample at constant excess.** For every integer $`k\ge3`$ the following negative descriptions have only genuine facets and satisfy

```math
 q=2k+2,\qquad a=4k+9\le\mathrm{xc}(Q)+8,\qquad
 h_c=2,\quad h_f=3,\quad h_d=k+1 .
```

Thus no finite function of the allowed excess alone bounds the ratio. Even a ratio bound linear in the excess fails. This example by itself does not decide zero excess.

## One body and two budgets

Group $`x\in[0,1]^{2k}`$ into pairs $`(p_i,r_i)`$ and put $`S=\sum_i(p_i+r_i)`$. The visible body has two more coordinates $v,u$. Its direct description adds five inequalities to the box,

```math
 v,u\ge0,\qquad v,u\ge S-1/4,\qquad v+u\le4k .
```

It is full dimensional. On the cap $`v+u=4k`$ the projection to $x$ is the full cube, taking $`v=u=2k`$. [Fiorini, Kaibel, Pashkovich and Theis, v2, Proposition 5.9](https://arxiv.org/pdf/1111.0444v2#page=19) gives the cube lower bound $`4k`$. In any extension the full preimage of the cap is a proper nonempty face. Imposing its supporting equation makes at least one previously nonconstant row tight throughout that face, which can then be discarded. Thus

```math
 4k+1\le\mathrm{xc}(Q)\le 4k+5 .
```

Each of the facets $`v=0`$ and $`u=0`$ has a description with just $`2k+3`$ inequalities. On the first take $`x\ge0`$, $`S\le1/4`$ and $`0\le u\le4k`$. The second has the same count. They meet in the ridge $`v=u=0`$.

Replace each pair of box coordinates by the four nonnegative cell masses of a two-bit distribution, using one additional coordinate $`z_i`$ and the same four rows per pair. These masses are

```math
 z_i,\quad p_i-z_i,\quad r_i-z_i,\quad 1-p_i-r_i+z_i .
```

Write $`Z=\sum_i z_i`$. Retain both aggregate inequalities and the cap. Replace the two lower bounds at zero by $`V`$ given by $`v\ge Z`$ and $`U`$ given by $`u\ge Z`$. Add four more rows in one hidden coordinate $T$,

```math
 0\le T\le1,\qquad v+T\ge 3Z/2,\qquad u+1-T\ge 3Z/2.
```

The projection forgets $`z,T`$. The inequalities imply the displayed description of $Q$. Conversely take $`z_i=\max(0,p_i+r_i-1)`$. The four masses are nonnegative. If $`S\le1`$ then $`Z=0`$, and if $`S\ge1`$ then $`3Z/2\le3S/4\le S-1/4`$. The first inequality follows from $`p_i+r_i\le2`$ for each pair. Thus **every** $`T\in[0,1]`$ is possible with these masses, giving continuous sections at fixed $T$. The lift is bounded.

Each row can be tight alone. For the cell rows take one zero cell, the other cells positive in that pair, and all other pairs uniform. Put $`v=u=3k/2`$ and $`T=1/2`$, choosing the three positive cells equal. For an interval endpoint or the cap use uniform pairs with $`v=u=3k/2`$ or $`v=u=2k`$, respectively, and keep the other bounds strict. To expose just one aggregate row use uniform pairs, set that height to $`k-1/4`$ and the other to $`3k/2`$, with $`T=1/2`$. For the remaining rows take $`p_i=r_i=2e`$, $`z_i=e`$ with $`0\lt ke\lt1/16`$, and set $`u=1`$. For $V$ take $`v=Z,T=1/2`$. For $`v+T=3Z/2`$ take $`v=5Z/4,T=Z/4`$. Reflect $`(v,u,T)`$ to $`(u,v,1-T)`$ for the other two. All rows can be strict together. This proves the facet assertion.

For the cost comparison take $`C=Q`$ and $`R=2Q`$ in the same space. Use the scaled direct description on the positive side at $`b=4k+5`$. The fixed identity $`R=C+Q`$ preserves all signed real objectives and ties. The total is $`8k+14`$. Relifting the same negative body directly discards the four layer rows, restores the two lower bounds and the original four bounds per pair at equal cost, and leaves the three other rows unchanged. This gives $`8k+10`$ in total with $`h_c=h_f=h_d=1`$. In particular the gap example has **at least four** rows of excess. With full pair redesign the same control $C$ also permits a negative point at zero and the direct positive description at $`4k+5`$ total. No minimum is required in any of these comparisons.

## All flags at short width

Each ordinary visible facet other than $`v=0,u=0`$ has its entire preimage at width at most two. Each box bound is the vanishing of two masses. The aggregate bounds and cap are single rows. For $`v=0`$ take $V$ tight and $`T=0`$. This forces $`Z=0`$ by the first extra lower bound, and gives the whole visible facet at that layer. Use $U$ and $`T=1`$ for $`u=0`$. The same two facets have full preimages at width $`k+1`$, by $V$ or $U$ and all the $`z_i`$ rows. Hence $`h_d\le k+1`$ by the section. The direct identity description used above has its full inverse facets already at width one.

For any maximal flag start at $Q$ and at each step cut the previous visible face by a facet of $Q$ giving the next face. Such a facet exists since the next face is a facet of its predecessor and is the intersection of its containing facets. For ordinary cuts use the full inverse faces. At the first special cut use the specified two-row face. If the other special cut is needed later, use the **same two rows** together with the other lower bound $U$ or $V$. That three-row list is itself eligible and retains the same layer. All cumulative images are exactly the specified faces, since the sections above realize every visible point at the chosen layer. Each strict image change adds a new row. Thus $`h_f\le3`$.

## Why no other short face carries degree

Work in the open part of the boundary with $`x_j\gt0`$ for all coordinates, $`S\lt1/4`$, and $`v,u\lt1/4`$. There $`vu=0`$ and all lifted points have $`Z=0`$. Only the first cell of each pair vanishes. The aggregate rows and cap are strict. Consider **any** tight list of size at most $k$ at such a point.

* With $`v=0,u\gt0`$, eligibility requires $`T=0`$. Otherwise among the noncell rows only $V$ and possibly $`T=1`$ are tight. If $V$ is omitted, raise $v$ slightly, preserving the list. If included, some $`z_i`$ is omitted. Raise it and $v$ by the same sufficiently small amount. This preserves feasibility and every listed equality, while the image enters the interior. For $`u=0,v\gt0`$ the reflected argument requires $`T=1`$.
* On $`v=u=0`$ with $`0\lt T\lt1`$, only $V,U$ can be tight besides the first cells. If neither is listed, raise both heights. Otherwise some $`z_i`$ is omitted. Raise it and both heights together. Again the image enters the interior.

In either perturbation all unlisted upper cell constraints have a strict margin at the original point, and the changed special lower bounds with a strict margin remain feasible. Thus the map from $`Y_k`$ above this open part separates the two sides of the ridge. It uses only $`T=0`$ above $`v=0,u\gt0`$, only $`T=1`$ above $`u=0,v\gt0`$, and only those two layers at the ridge.

Pick one relative interior ridge point in this patch. Local boundary coordinates are $`(x,s)`$ with $`s=u-v`$, where $`u=\max(s,0)`$ and $`v=\max(-s,0)`$. Take a continuous nonnegative bump supported in a small closed ball in this chart, positive at the chosen point and of height less than the margin to the chart boundary. On the inverse image in $`Y_k`$ deform the map by adding the bump times $`1-2T`$ to $s$, interpolating linearly. Leave it unchanged elsewhere. Each side moves away from zero and ridge points with positive bump move to their own side. The final map misses the chosen point. The punctured boundary sphere is contractible, giving $`h_d\gt k`$ over every field.

## Exact local lower tests

At an interior point of the first special facet in the patch, the only possible layer is zero for short lists. The tight rows there are the first cells, $V$, the layer endpoint and $`v+T=3Z/2`$. No single row is eligible there. For $V$ or the last equality raise one free $`z_i`$ and take $`v=Z`$ with $`T=Z/2`$ or $`v=3Z/2`$ with $`T=0`$, respectively. For the first cells or the endpoint simply increase $v$. This proves $`h_c=2`$.

A flag beginning with $`v=0`$ and then the common ridge needs its first two lists to intersect above a relative interior point of that ridge. Indeed the convex intersection image has the ridge as least containing face and therefore meets its relative interior. There $`x_j\gt0`$ and $`S\lt1/4`$. The first list also admits a preimage over the relative interior of $`v=0`$. Interpolating from the common lift toward this preimage gives points on the first list above $`v=0,u\gt0`$ still inside the patch for small positive steps. They must have $`T=0`$. By continuity the common lift is at layer zero as well.

At the ridge at layer zero the possible tight rows are the first cells, $V,U$, the endpoint and $`v+T=3Z/2`$. The **only** eligible list of at most two among them is $V$ with the endpoint. To see this, keep $x$ fixed, turn on one unlisted first cell by a small $`Z\gt0`$, and set $`u=Z`$. If the endpoint is listed use $`T=0,v=3Z/2`$ unless $V$ was also listed. Otherwise take $`v=Z,T=Z/2`$. These interior images preserve every other possible list of length at most two. There is always an unlisted cell since $`k\ge3`$. Thus two such eligible members cannot realize a strict second step. This proves $`h_f=3`$.

This is an author hand argument. The cube comparison is the only nontrivial external budget input. The gap concerns supplied descriptions within a fixed additive allowance. It neither raises the unrestricted correlation floor nor certifies any transfer through full pair redesign.
