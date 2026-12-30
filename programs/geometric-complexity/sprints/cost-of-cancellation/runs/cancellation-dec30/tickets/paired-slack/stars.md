# A common factorization for many edges at once

The [one-edge example](edges.md) also admits a cheap test for mixtures with **no** common endpoint. Fix the selector and payload split, and a bipartition $L,R$ of the payload. Give each right label $j$ a nonnegative integer capacity $d_j\le m$, and put $`d=\sum_{j\in R}d_j`$. Allow **all** bipartite graphs here of left degree at most one and right degree at most $d_j$. In particular this includes every partial matching for unit capacities and all star forests in this layout subject to the chosen bounds.

Use weight one per present edge. For each selector independently, designate one endpoint of every present edge, with no further restriction. Let $`b_{ia}`$ count how many times label $a$ was designated at selector $i$. Give the target the price

```math
 (m+1)(1-(u-1)^2)
 +\sum_{l\in L,j\in R}\gamma_{lj}x_l x_j
 -\sum_{i,a} b_{ia} y_i x_a ,
```

where $\gamma$ is the edge indicator and $u$ the selector count. All these designations are consistent with orders, since the graph is a forest. The support is $m+1$. The case $u=1$ follows term by term. For other counts there are at most $m$ edges. A single selector and empty payload attain the bound.

**Claim.** One negative zonotope and the paired table on **all** columns each cost $O(m^2+t(m+d))$ inequalities or factors, respectively, under the one-column convention. This is quadratic for a balanced split with $d=O(m)$, even for the family of all partial matchings and all choices at every selector. The prices are different from the ordinary prefix centers. For unit capacities the one-edge subfamily across the bipartition already has nonnegative rank $`\Omega(t|L||R|)`$ without the summand. Indeed the proof of (12) uses only the distinct edge characters and uniform edge sampling, so it applies with just those edges. The selector penalty has no effect on its chosen columns.

## Proof

Include all positive scalings, with scale $\lambda$ read from the first selector price divided by $m+1$. Fix the other prices and bound as in the display, now with the penalty and bound multiplied by $\lambda$. Regard $\gamma,b$ as the scaled edge and endpoint counts read directly from the corresponding coordinates. Constrain $\gamma$ between zero and $\lambda$, with its prescribed degree upper bounds times $\lambda$. Require $`0\le b_{il}\le\sum_j\gamma_{lj}`$ on the left and $`0\le b_{ij}\le\sum_l\gamma_{lj}`$ on the right.

Use the [absolute value criterion](cone.md#using-several-absolute-values). For each variable $v$ required to be an integer between zero and $h$ at unit scale, use the $h$ linear readings

```math
 a_s=2v-(2s-1)\lambda,\qquad 1\le s\le h .
```

For each impose $z_s\ge\pm a_s$ and $z_s\ge\lambda$ in the price cone. Use the sum of all such $z_s$ as the height. At equality with the zonotope support, the open intervals $((s-1)\lambda,s\lambda)$ are forbidden. Take $h=1$ for each edge and each left count and $h=d_j$ for each right count. This uses $`|L||R|+t(|L|+d)`$ readings.

It remains to ensure simultaneous consistency with the same graph. Number the right labels starting at zero, and put $c_j=(m+1)^j$. For every left label define $`v_l=\sum_j c_j\gamma_{lj}`$. With $K=(m+1)^m$ impose

```math
 0\le f_{il}\le v_l,\qquad
 f_{il}\le K b_{il},\qquad
 f_{il}\ge v_l-K(\lambda-b_{il}).
```

Impose just **one equation per selector**

```math
 \sum_l f_{il}+\sum_j c_j b_{ij}=\sum_l v_l .
```

At positive scale and exact height, divide by $\lambda$. Each left label has at most one neighbor. The normalized $`f_{il}`$ is its neighbor's weight $c_j$ if the left label is designated, and zero otherwise. Equivalently

```math
 \sum_j c_j(b_{ij}/\lambda)=\sum_l(v_l-f_{il})/\lambda.
```

On the right each present edge contributes its right label's weight precisely when its left endpoint was not designated. All multiplicities on either side are integers between zero and $m$. Uniqueness of expansion in base $m+1$ therefore forces the required right counts, even for ties and zero degrees. Conversely the designated endpoints on an actual row supply all witnesses. At zero scale all prices vanish. This checks admissibility.

There are $O(m^2+t(m+d))$ inequalities before and after applying the criterion, with free equations. Shared sums use that order of nonzeros plus the selector penalty coordinates (or a linear readout for their common value). The powers have $O(m\log(2m))$ bits, and the common scale can have polynomial bit length. The argument does not extend to arbitrary fractional endpoint counts by continuity. Already with three right labels a nonzero change proportional to $(m+1,-(m+2),1)$ leaves both the weighted sum and the total fixed. On three matched edges with one right designation at the middle label and none at the others, a small positive multiple keeps the perturbed counts in the unit interval but fails endpoint consistency. This is a failure of this particular digit check. It does not exclude another common relaxation.
