# Moving the cost between active bases and negative winners

For the [binary join](binary.md) there is a continuous range of asymptotic splits between the two charges, all at the same order of positive cost. This tests whether the obstruction can be assigned to active rows alone after redesign. The example uses the sorting calculation on a tractable cardinality model.

Let $P$ have $T$ rows of length $m$ and dimension $d=T(m+a)-1$ as there. Take **any** set of $k$ rows before seeing any prices. For those rows use the common summand described below. Call the others ordinary rows. All logs are binary. There is one pair and one positive lift with

```math
 b=O(Tm\log m),\qquad b_-=O(km\log m).
```

For **every** edge $e$ of $P$ and **every** positive witness $f$ of $e$, let $`k_0`$ and $`u_0`$ count, respectively, chosen and ordinary rows touched by neither endpoint. Then

```math
 \begin{aligned}
 k_0\log(m!)&\le\log J_e\le O(km\log m),\\[0pt]
 u_0\,[\log(m!)-O(m\log\log(4m))]
   &\le\log\kappa_f\le O((T-k)m\log m).
 \end{aligned}                                                     \qquad (12)
```

All but at most two rows are counted in $`k_0+u_0`$. At $k=0$ there is one projected negative winner per wall. At $k=T$ there is one active basis per positive witness, and many different witnesses. Any fixed fraction strictly between these endpoints gives both logarithms of order $`d\log d`$ in the regime of (8). No sums over different edges are needed. This is an example among redesigned pairs, with no claim of optimal constants. The comparison treats a row as touched whenever its tag is one at either endpoint.

## The two descriptions of a row

Use the ordinary homogeneous sorting lift at mass $`t_i`$ for an ordinary row. It describes $`t_i X`$ where $X$ is the row polytope, including the empty choice. The cone has a homogeneous system and only its origin at mass zero. For a chosen row use the [triangular construction](../uniform-cost/cubes.md) at `fd6169e7a6b0aa6d85106f11cb18bcf1adbe6b0d`, **interpolated with the variable row mass**. The following details show why one copy suffices even when the mass varies.

The row support at prices $w$ is computed by sorting followed by a maximum over all sizes. Write each physical binary comparison as $`\max(a,b)=b+\max(0,a-b)`$. Preserve the individual comparator gates of a fixed sorting network, including both outputs by subtraction. Collect affine wires as linear combinations of input prices and earlier hinge outputs. There are no biases. Append one last hinge taking the positive part of the support, equal to the support since $`0\in X`$. The result is

```math
 z_j=v_j\cdot w+\sum_{h\lt j}A_{jh}r_h,\qquad
 r_j=\max(0,z_j),\qquad r_L=h_X(w),\qquad L=O(m\log m).
```

For a chosen row of mass $`t\in[0,1]`$ use variables $`p_j`$ and output $`\sum_j p_jv_j`$. Impose

```math
 0\le p_j\le V_j=\beta_j+\sum_{h\gt j} A_{hj}p_h,\qquad
 \beta_L=1+t .
```

Starting with $`M_L=2`$, take $`S_j=\sum_{h\gt j}|A_{hj}|M_h`$, $`\beta_j=1+S_j`$, $`M_j=1+2S_j`$ backwards for $`j\lt L`$. Every suffix gives $`1\le V_j\le M_j`$. The slack identity

```math
 \sum_j\beta_j r_j-\sum_j p_j(v_j\cdot w)
 =\sum_j (V_j r_j-p_j z_j)
```

follows by canceling the two sums over pairs of indices. Each right term is nonnegative. Simultaneous equality holds by choosing upper, lower or arbitrary feasible values backwards according to positive, negative or zero sign of $`z_j`$. Conversely every optimizer satisfies all those choices. Thus the row support increases by exactly $`t h_X`$ over its value at mass zero. With $`Q_i`$ the image at zero, the image at $t$ is $`Q_i+tX`$ by equality of supports.

Keep one nonnegative tag weight per row, summing to one. Use these two descriptions at the respective weights, copying the tags to the output. The negative term $Q$ has zero tags and independent chosen row images $`Q_i`$. At every fixed mass vector the positive output is the product of the corresponding scaled rows plus this same $Q$. The union over masses is $P+Q$. This proves the exact identity including ties over masses, with no copying of $`Q_i`$ into other branches. The inequality costs follow from two bounds per triangular variable, nonnegativities and the ordinary sorting lift. Dense hinge coefficients and padded widths may take more bits. For example with $S$ total comparator and signed addition operations per row, expanding the affine wires has integer coefficients of $O(S+1)$ bits by induction on wire sums. The backward bounds then take $`O((S+1)^2)`$ bits each by the displayed recurrence. There are $`O(L^2+L(m+a))`$ dense slots per chosen row plus tag wiring. No small-bit hypothesis on competing lifts is used.

## Negative vertices on the same wall

Take an open-wall price exposing $e$ exactly. On any untouched row one can prescribe its row prices independently, suppressing its target score with a sufficiently negative tag. Tag prices are interchangeable up to a common shift, since all tags sum to one. Choose arbitrary strict data orders independently on the $`k_0`$ untouched chosen rows. These conditions define nonempty relatively open sets in the wall. Within each choose a generic price so the negative vertex projected perpendicular to $e$ is unique.

Two different input orders in a sorting network must have opposite strict comparisons somewhere. If all comparisons agreed, the same permutation of input wires would sort both, impossible for different strict orders. In the mass-zero triangular description of $`Q_i`$ the differing hinge forces $`p_j=0`$ at one price and $`p_j=V_j\ge1`$ at the other. The whole optimizing lift faces are disjoint. A common optimizing output would make every one of its preimages optimal at both prices. Even a common projected vertex perpendicular to $e$ would have this property for the full negative problem, since both prices are perpendicular to $e$. This proves the first lower bound in (12) while allowing ties at all other hinges. The upper bound follows by counting tight sets in the negative lift.

## The original active bases of this mixed lift

Use coordinates in each ordinary block's linear hull, with its tag obtained from the local masses. The remaining equation couples all blocks by the sum of tags. For each chosen block retain its tag and the free coordinates of the triangular description. This describes the affine hull after the sum equation. Indeed strictly positive row masses permit relative interior points in the ordinary blocks, and all triangular variables can be taken strictly interior. Every variable can vary locally within these affine conditions.

At a relative interior point of the lifted preimage of $f$, at most one side is active for each triangular variable. All such active normals are independent and independent of all other active rows by triangularity in their own variables. The remaining active rows are ordinary block rows and some nonnegativities on chosen tags. Their spans still form a direct sum on restricting to the tag equation. Before restriction they are in disjoint coordinates. A linear combination proportional to the normal of the sum equation must have proportionality zero, by evaluating at the lifted point itself. Each remaining tight row is homogeneous and vanishes there, whereas the sum is one. Thus each active basis consists of the mandatory triangular and active chosen-tag rows and a separate basis in each ordinary block. There are at most $`2^{O((T-k)m\log m)}`$ choices. This proves the upper bound including $k=T$.

For the opposite bound fix **one** price exposing $e$ and $f$ exactly. Keep all row and tag prices fixed except on the $`u_0`$ untouched ordinary rows. Use one tag in a touched row as reference zero. This choice of coordinates is invertible modulo the constant shift and changes no basis count. Write $H$ for the original target support in this normalization. On each varying row impose just

```math
 \text{tag price} + h_X(\text{row price})\le H.
```

The target still exposes a face containing $e$, and the whole negative face is unchanged. At equality we can add every prefix face of this row using the square and odd prices from [the row calculation](binary.md#a-tagged-join-of-rows). Independently chosen tuples yield $`(m!)^{u_0}`$ distinct target faces, at prices all in $`K_f`$. Distinction is recovered from the maximizing words in these rows.

In the lifted preimage of $f$ every such row has mass zero throughout, by the strict loss at the original price and the positive representation at fixed masses. Hence every one of its homogeneous constraints is tight. These normals span the dual of its block's linear hull. A common kernel direction would give a line in the cone, impossible by nonnegative mass and the zero fiber at mass zero. As a result varying the prices of these rows changes only the coordinates of their own normals in **each** active basis, by the direct sum just proved. All other basis inequalities on this slice are constant.

For $`u_0\gt0`$ cut the price slice by a box containing one test point for each tuple in its interior. It has dimension $`j=u_0(m+a)`$. Each covering basis cuts out a polytope in the box with at most $`O(u_0m\log m)+2j`$ inequalities. The equations of the basis span impose no extra inequalities. By the [section face bound](walls.md#pullback-and-counting) with dimension parameter $j+2$, each polytope has at most $`2^{O(u_0m\log\log(4m))}`$ faces. One can homogenize the bounded box intersection by adding a nonnegative scale to apply that bound. On the relative interior of any such face the maximizing target face is constant, since all points still lie in the closed wall and each additional vertex tie is a supporting equality. This proves the second lower bound of (12), also valid trivially at $`u_0=0`$. The argument works separately for each $f$, regardless of how many witnesses there are.

## Paid removal

Deleting each printed $`Q_i`$ leaves the same target. To realize the residual positive description replace its variable-width block by the ordinary sorting block at cost $`O(m\log m)`$ inequalities per changed row with the explicit count wiring. This works for any subset of the chosen rows. Thus the endpoints of (12) are attainable with actual residual cost accounted for. The support of the scalar difference always has the original one-copy sorting graph. Its physical maxima are counted once, irrespective of the number of faces or the choice of $k$. Neither lift redesign nor this example requires charging the support of the removed summand to the scalar difference.
