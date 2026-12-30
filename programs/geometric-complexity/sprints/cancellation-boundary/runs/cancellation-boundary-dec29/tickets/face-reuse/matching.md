# Tests of what the old point has to mean

Use the [matching blocks](observations.md#sharp-controls-and-the-effect-of-sharing) on the same kind of host. Each copy is the perfect matching face on six rows with diagonal readings $`(x,y,w)=(x,y,xy)`$. As in the original control, only these three are observed and the old block retains $`x,y`$. The four permutations give four labels and all convex combinations are allowed. All comparisons below concern exposed faces and exact ties, including every class giving a matching label. They use disjoint components and arbitrary even forced padding. On a host of order $`11m/2`$ the number of such blocks must be at most $`\lfloor 11m/12\rfloor`$.

## A common cheap addition merges every sign after deletion

For one block let $P$ be the tetrahedron above and take $Q$ to be its image by

```math
 (x,y,w)\longmapsto(x,y,x+y-w).
```

This reflects the newly visible XOR and fixes both old coordinates. It uses four nonnegative masses summing to one. Add this $Q$ to the two sides of $`P+\{0\}=P`$. The signed score is $`\sigma(2w-x-y)`$. Its pullback on the second component reverses the sign. Hence one component wins on the diagonal of the square and the other on the opposite diagonal. Write $u$ for the first coordinate of the diagonal point and $v$ for that of the other point. The full winning sum is exactly

```math
 (u+v,\ 1+u-v,\ u+\mathbf1_{\{\sigma=1\}}),\qquad 0\le u,v\le1 .
```

Indeed the diagonal point has product and reflected product both equal to $u$. The opposite diagonal has product zero and reflected product one. The signs specify which component takes each point. The two old outputs recover $`u,v`$ by $`(x+y-1)/2,(x-y+1)/2`$ in sum coordinates. In particular every pair of winning matching labels gives a different corner.

Now take the product over $r$ blocks. Before addition the $`2^r`$ projected signed targets have disjoint sets of binary vertices. After addition every sign word has **the same** projected target, a product of diamonds with corners $`(0,1),(1,0),(1,2),(2,1)`$. The old sum is the entire product of squares $`[0,2]^2`$. One old objective, zero, and one fixed affine image give this projected target for every word by taking the two old inputs divided by two as $`u,v`$ in each block. No equations or inequalities are added. The displayed sign translation recovers the full face with all $`4^r`$ pairs of winning labels for each sign word. The common addition costs $4r$ inequalities per copy. All maps use $`O(r)`$ entries, with denominators at most two.

There is no conflict with [the rank bound](observations.md). The point **fed** into this map can lie outside the returned diamond. If an old point must equal its own answer, this re-encoding is unavailable. Counting distinct projected tied faces or summing the old signs' disjoint vertex counts cannot in general price a common lift.

## Faithful recovery of all matching queries

With zero summand, the old projections of all possible local maximizing sets are exactly the nonempty subsets of four corners followed by convex hull. The full square and both diagonals alone are easy with equations. Consider the triangle missing $`(1,1)`$, exposed by $`-w`$. In its old square the value $`1-x-y`$ is nonnegative on the triangle and negative at the missing corner. The segment between $`(1,0)`$ and $`(0,1)`$ has its relative interior inside the open old square. This gives a test of the [additional-inequality theorem](sections.md) in a tractable regime.

For a product of $r$ such triangle queries, the same bound (1) of that theorem holds after any common addition. Use the product of triangles as $C$ and their barycentric coordinates $`1-x-y`$ at $`(0,0)`$ as the test coordinates. On a negative test slot two letters tie. At their strictly positive average both old directions can move. Thus the exceptional-block coefficient in (2) becomes two, and each missed letter costs a factor $`1/2`$ instead of $`2/3`$. The affine direction space here is already the entire old space. The other steps carry over verbatim with these stronger bounds. In particular one faithful piece needs $`k\ge r`$.

This one-piece price is sharp on the entire $`15^r`$ family of projected matching ties at zero addition. Use one shared orthant $`z\ge0`$ of dimension $r$ linked by equations. In each triangle block, complement the two old coordinates as needed to send the missing corner to $`(1,1)`$. Call the resulting coordinates $`X,Y`$. Set $`z_i=1-X-Y`$. For a segment or point impose its affine hull in the square, which gives exactly that segment or point. For all such cases and the full square fix $`z_i=0`$. This works with one zero old price. Binary winning labels are retained separately by the two singles. For the full **new** face including all product means, the [four-mass control](observations.md#sharp-controls-and-the-effect-of-sharing) gives $4r$ shared inequalities. An arbitrary product mean is not specified by old means on a fully tied square.

## A single old face used as storage

There is a direct failure of the faithful inequality bound for the very same triangle tests if the output can be replaced. Use $3r$ matching blocks. In each triple take an active block with arbitrary new score, a second block pinned at $`(0,0,0)`$ by $`-x-y`$ and a last block pinned there by $`-ix-jy`$ with $`i,j\in\{1,2\}`$. Add the segment from zero to $`(1,-1,0)`$ in each last block only. It uses two bounds on one variable. Its winning parameter $`t\in[0,1]`$ is zero, one or unrestricted according to the sign of $`j-i`$. The target includes all three blocks, also after the price restrictions.

Take the whole old sum as the sole old face. The first two squares in a triple give four independent coordinates $`A,B,C,D`$ in $`[0,1]`$. Impose $`A+B+C+D=1`$. They now represent the active block's four masses in order $`00,01,10,11`$. Read the **new** outputs as

```math
 (C+D,B+D,D),\qquad(0,0,0),\qquad(t,-t,0),
```

where $t$ is the last block's old first coordinate divided by two. Its range is all of $`[0,1]`$ independently of the four masses, since this last old block is a square plus the segment. This is a common affine map of a common section. Add the maximizing equation, equivalently zero each disallowed mass and fix $t$ if required. All combinations of winning labels and all mixtures result. The test uses one old price and **zero** additional inequalities with linear equations of constant coefficient size in the mask version. To obtain a mask from supplied scores one compares four local values per active block. All $`15^r3^r`$ combinations occur. For the faithful lower test restrict the active masks to the triangles above. The additional fixed outputs and segment factors do not interfere. Expose a vertex of each extra factor in the target and apply the same argument on the active blocks with the other coordinates fixed.

Thus for this growing matching family even one old price, common sections and one projection can realize all ties while breaking the lower bound for preserving the old point. The [different bound on the full mixed display](projections.md) uses a property absent from this control, a large correlation face on retained coordinates. These are tests of proposed implications between models. None of the constructions gives an unrestricted three-interaction formulation.

## Replay

[matching.py](matching.py) checks the two maximizing sets and all tied sums for the reflected tetrahedron, and all 45 mask and endpoint cases of the storage comparison. [blocks.py](blocks.py) also checks the four triangle sections and simplex mixtures on a quarter grid. Product counts beyond a single triple follow by independence, with no enumeration of all large products.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse
python3 -B "$d/matching.py"
```
