# A single supplied child handles every star

**TRANSFER · stronger adverse result.** We remove the one-interaction failure in [the first shared construction](shared.md). Take one arbitrary pair $`A=C_d+B`$ of total printed size $`l_A+l_B`$. At every Boolean primary, including the boundary and the origin, one common pair realizes [the secondary identity (1)](slices.md) for

* all retained prices when $t=0$,
* every retained price with arbitrary singleton coefficients and arbitrary pair coefficients incident to a common center, together with any $`t\in\mathbb R`$ on **any one** register-retained pair.

The center can be any retained label, need not be the tested bit and may change with the price. All signs, successively exposed ties within each such price space and all negative optimizers are allowed. The combined printed count is at most

```math
       l_A+l_B+O(u^{5/2}/\log u+u^2\log^2 u).                       \qquad (10)
```

At each primary the combined number of rows tight throughout the two optimizer preimages is $`O(u^2/\log u)`$, independent of the child. In particular this works at the same cubic cap whenever the supplied pair leaves room for the stated overhead. This statement assumes the supplied costs. It supplies no physical upper bound. A matching of size two will break this particular construction.

## A common conditional system

Use the [same selection, readout and box](shared.md#selecting-an-entire-graph-inside-one-primary-face), but with an auxiliary retained point $`(\xi,\eta)`$ in **all** coordinates, singles and pairs. The new variable $`\eta_{ij}`$ represents the proposed mean of the product of two distinct retained bits. Set the input $T$ of the block selection system to $`A'+(\xi,\eta)`$ on the positive side and $`B'+(\xi,\eta)`$ on the negative, where $`A'\in A`$ and $`B'\in B`$. Use **the same constraints** below on both sides, with their own variables. Use the resulting proposed $Z$ in [the box (7)](shared.md#a-box-with-an-aggregate-constraint) on the positive side, but the constant zero in its place on the negative. In particular, unobserved register proposals remain constrained on the negative side too. The selection constants and widths are common across sides.

Use the masses $`m_\delta,m_*`$ and singleton vectors $`\xi^\delta,\xi^*`$ of [the earlier branches](shared.md#prescribe-the-possible-counts), with the same residual $`L=m_{-1}+m_1+m_*`$, $`f_j=\xi^1_{y_j}-\xi^{-1}_{y_j}`$. For every ordinary branch $`\delta\in\{-1,0,1\}`$ introduce common pair masses $`\eta^\delta`$ and common proposed products $`Z^\delta_{kb}`$ for every register bit $k$ and retained bit $b$.

For each center $c$ and bit $k$ separately split the ordinary branch into four parts indexed by $`h,s\in\{0,1\}`$. They represent center bit $h$ and register bit $s$. Write $`p_{hs},g_{hs}`$ for their masses and vectors of singleton masses, local to this split. Impose

```math
 \begin{aligned}\space
 &\sum_{h,s}p_{hs}=m_\delta,\quad \sum_{h,s}g_{hs}=\xi^\delta,\space
 \quad 0\le g_{hs,b}\le p_{hs},\quad g_{hs,c}=h p_{hs},\\[0pt]
 &\sum_s g_{1s,b}=\eta^\delta_{cb}\quad (b\ne c),\qquad\space
 \sum_h g_{h1,b}=Z^\delta_{kb}\quad (\text{all } b).\space
 \end{aligned}
```

For each part impose the previous selected-input and allowed-count constraints on $`p=p_{hs}`$, $`g=g_{hs}`$. In detail, introduce $`0\le l_i\le g_{x_i}`$, $`l_i\le\alpha_i`$, $`g_{x_i}-l_i\le1-\alpha_i`$. Use the scaled cardinality-indicating polytope on $l$ with counts $j$ such that $`0\le j-\delta\lt2^r`$ and $`\mathrm{bit}_k(j-\delta)=s`$. The [sorting argument](shared.md#prescribe-the-possible-counts) uses $`O(u\log u)`$ rows including all count restrictions. No conditional count weights are shared between these separate splits. The number of ordinary parts is $`O(dr)`$.

On the guard let $`\eta^*_{ij}`$ lie between $`\max(0,\xi_i^*+\xi_j^*-m_*)`$ and $`\min(\xi_i^*,\xi_j^*)`$ for every pair. Let $`0\le Z^*_{kb}\le\xi_b^*`$ independently. Sum all branch pair masses for $`\eta`$ and all branch products for $Z$. In particular $`0\le Z_{kb}\le\xi_b`$ holds even for a fractional address. The guard uses $`O(d^2+rd)`$ rows. All systems before the active count adjustment already satisfy (10).

## What the two sides optimize

The proof of primary selection is unchanged. At a nonzero primary, $`\alpha=a`$ and residual zero are necessary and sufficient for either side to optimize. True completions exist, the guard vanishes, and each ordinary branch individually has zero average loss. At the origin impose no selection. Let $`D_w`$ be the projection of the auxiliary system to $`(\xi,\eta,Z)`$ at these conditions, before the marker and the interval. At the origin one can use just the guard to realize the full set of permitted pair intervals and all product intervals independently of $`\alpha`$. Indeed each ordinary pair is already between the corresponding scaled guard bounds by its split conditioned on one endpoint, even for a fractional address. Thus these guard intervals summed to mass one are outer bounds too.

At nonzero price fix a center $c$ and a register bit $k$. With binary address the selected $l$ equals the selected part of $g$, zero elsewhere. Within each part of positive mass take a realizing distribution from the allowed-count representation, and fill unselected bits with prescribed means. The mean of the center forces its given bit, whether selected or unselected. Complete $`U=a^\top x-\delta`$. Every word of positive mass wins by the zero average loss. The distribution produced by these parts and branches realizes **all** the singles, all pairs incident to $c$ and all products involving $k$ simultaneously. Conversely a true winning distribution gives every split at once by conditioning, hence is feasible. Therefore this projection of $`D_w`$ is exact. At zero the pair intervals can be realized for a whole star by conditioning on the center, using conditionally independent leaves. If one center value has zero mass, ignore it. For a product with $b$, every value from zero to $`\xi_b`$ can then be attained by setting register bit $k$ randomly when $b=1$. This suffices for the one-product test at zero.

Use $`H_w(v,t)`$ for true support at the secondary price. Denote support in the auxiliary system by $`d_w(v,t)`$, reading just the indicated $`Z_{kb}`$ with $t$. For arbitrary $v,t$ the two support values on the primary faces differ by exactly

```math
         h_{C_d}(v)+d_w(v,t)-d_w(v,0).                          \qquad (11)
```

Indeed the independent child choices give the first term. The marker and available intervals cancel on the two sides, including their extrema in both signs. At zero use the guard to separate any marker choice. At nonzero primary the marker is fixed. All extra contributions cancel at $t=0$ even when the auxiliary system is inexact. On a star the two auxiliary terms are precisely $`H_w(v,t)`$ and $`h_{C_d}(v)`$ because the true retained projection is always $`C_d`$. Equality of support differences for every price in a fixed linear space gives the corresponding sum identity of projected polytopes, hence the full faces for any further prices in that space.

## Keeping the unused branches off the active list

Directly using the split systems can make many inequalities tight, for example when a whole branch has zero mass. The following modification handles every such tie. It can also be applied to other bounded auxiliary systems obeying the same primary value bounds.

Write $`S_+,S_-`$ for the two polytopes just built. Make a common outer polytope $O$ by keeping the marker, block choices and interval readout with the same constants. Allow $T,Z$ in sufficiently large independent centered boxes to contain both systems. Take a box for $T$ first and set the block constants large enough for this entire box in all three systems. Take $`0\le L\le2`$ with $`|f_j|\le L`$ and choose the interval width after bounding all these data. Thus $`S_\pm\subseteq O`$. The same marker proof gives equality of all three primary supports. In $O$ use $T=Z=0$, $L=0$, $f=0$, the given binary address and the exact block witnesses. All off-pattern block inequalities and all interval and display box inequalities have strict slack there. The remaining active count is $`O(u^2/\log u)`$, including every possible residual and address row. At zero any such witness suffices.

For either $`S=S_\pm`$ realize $`(O+S)/2`$ as $`O\cap L_S`$ by [the earlier enlargement](../slq-heights/completion.md#enlarging-a-set-into-the-interior). Work inside the affine hull of $O$ throughout. The midpoint sum spans this hull and $`S\subseteq\mathrm{relint}(L_S)`$. Explicitly take $`c_0`$ interior to the midpoint sum in that hull, and $`L_S`$ the hull of the midpoint sum and $`c_0+(1+\epsilon)(S-c_0)`$. Facets of the sum meeting $S$ are valid on $O$ by equality of support there, and the others remain valid on the dilation for small positive $`\epsilon`$. Every point of $S$ is a proper mixture with $`c_0`$, proving the interior statement. An interval variable $`0\le\lambda\le1`$ for the dilated part gives slices

```math
 \frac{1-\lambda}{2}O+\space
 \left(\frac{1-\lambda}{2}+\lambda(1+\epsilon)\right)S\space
 -\lambda\epsilon c_0 .
```

Scale constants in the lifts and projections, dividing by the scale when positive. At zero scale the homogeneous lift is a recession cone projecting to zero. This uses exactly one system for $S$, two systems for $O$ counting the intersection, and two interval rows. Double the projection of the intersection to realize $`O+S`$. The positive and negative primary and secondary differences are unchanged by adding the same $O$.

At every primary choose a point in $S$ with the exact block witnesses for the maximizing address. As a point of $O$ it has a witness strict off the stated active budget, using the same data and a strictly interior allocation of the interval discrepancies. This adjustment can be made in $S$ itself since it preserves the primary score. Choose the boxes strictly larger than needed. At zero use such a point from any nonzero primary. As an interior point of $`L_S`$ it also has a lift strict on **every** inequality there after turning globally tight rows into equations. To see this, average slack witnesses once, then extend the segment from the average image through the desired point slightly farther in $`L_S`$ and mix the two lifts. Its two witnesses can be coupled by the projection equations. This proves the asserted primary count without any assumption on active rows in the child.

At a secondary price (11) still describes the difference. The full printed cost (10) always bounds the combined active count. More finely one can replace $`l_A+l_B`$ there by the rows tight throughout the two original child optimizer preimages at $v$. To verify this, take any pair of maximizers in $O,S$ at the prescribed sequence. Their midpoint belongs to $O$ and is a maximizer in the midpoint sum. Lift it in $`L_S`$ using $`\lambda=0`$. The $S$ system has positive scale and permits every child optimizer at $v$ because the marker and tested endpoint separate from the child. At zero primary the guard suffices. Thus a child row slack at any such optimizer can remain slack. This upper estimate permits all other overhead rows to be active.

## Two disjoint edges suffice to break it

Select four inputs and use strict penalty, zero output, a spare retained bit $b$ and coefficient one for $`U_0 b`$. Take

```math
     v(X)=-2(x_1-x_2)^2-2(x_3-x_4)^2 .
```

The true maximum is zero. Every word satisfying both equalities has even count and breaking either loses at least two. The true retained maximum is also zero. In the auxiliary system take $b=1$, all other unselected bits zero, and the four selected means equal to $1/2$. Pair masses come from independent fair bits on the two pairs, equal within each pair. This has $v=0$, the largest possible auxiliary score at $t=0$ by the individual pair bounds.

Use just branch zero. For all $`k\gt0`$ use that genuine paired distribution. For the low bit, at a selected center make its pair equal to the same fair bit, but let the **other** pair be opposite fair bits independent of the center. At an unselected center do the same with the first pair equal and the second opposite. Every center sees precisely its required incident means. Each low-bit distribution has odd count, hence all give exactly $`Z_{0j}=\xi_j`$. The high-bit proposals are shared using their own genuine law. Every split is feasible, yet (11) returns one. Thus a single fixed pair handles all stars, including every single interaction and every choice of two incident interactions. Already **two disjoint** interactions escape. This is a counterexample to the construction alone.
