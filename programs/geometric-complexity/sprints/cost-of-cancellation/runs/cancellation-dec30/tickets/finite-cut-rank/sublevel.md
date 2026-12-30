# Recovering a transverse basis from integer sublevel tests

This is a finite substitute for extending one formal comparison record to an open neighborhood. It does not require correctness between grid points. The witness comes from one polyhedron, which may have empty interior.

## Chart and parameters

Use the price chart [(2)](matching.md#what-is-visible-in-the-prices), with the arrays in [the packing argument](packing.md). Vary $`X\in\mathbb R^p`$ and $`Y\in\mathbb R^d`$ **independently**, with the fixed penalty $`P`$ below. The compensation prices are $`-Y`$, and $`T X=AXC^\top`$ in matrix notation. Let $`f`$ be the target support and $`F`$ the graph output in these coordinates. Write $`u=TX-Y`$. The listed words in the chart imply

```math
f(X,Y)\ \ge\ P+\max(0,\max_j u_j),\qquad
f(X,Y)-P-\frac{\sum_j u_j}{d+1}
\ \ge\ \frac{\|u\|_\infty}{d+1}.                              \qquad (1)
```

Indeed the largest of the $`d+1`$ numbers $`0,u_1,\ldots,u_d`$ exceeds their mean by at least their range divided by $`d+1`$. This lower estimate holds even if another word wins.

Suppose at most $`2^b`$ weak binary branches cover the chart. Each substitutes affine formulas at the $`G`$ physical maxima and uses $`G`$ nonnegative affine slacks. Equalities are included on both sides. The unrestricted choice $`b=G`$ works. Choose an integer $`0\le h\lt d`$, the tolerance $`\epsilon`$ of [packing (1)](packing.md), and integers as follows, with $`b`$ taken integral.

```math
\begin{aligned}
B&=b+\min\{G+h+1,\ \lceil d\log_2(G+h+2)\rceil\},\\[0pt]
J&=1+\lfloor B/(h+1)\rfloor,\qquad V=2^J,\qquad K=4(p+d+1),\\[0pt]
a&=KV,\qquad M=16(d+1)a,\qquad
U=V\left\lceil 2+4(p+d)^2 M/\epsilon\right\rceil,\\[0pt]
P&=2pKU+2dM+1,\qquad R_*=(2m+2)P .
\end{aligned}                                                 \qquad (2)
```

Assume absolute error at most one for integer $`X,Y`$ with $`X\in[K,KU]^p`$ and $`\|TX-Y\|_\infty\le M`$. All their prices are integral and of norm at most $`R_*`$. In fact $`0\le(TX)_j\le pKU`$, so $`|Y_j|\le pKU+M`$. In the penalty expansion the largest pair coefficient in magnitude is at most $`(2m+2)P`$, and neither variable price block overlaps it. The first inequality in (1) is an equality throughout this tube by the penalty and $`pKU+dM\lt P`$.

**Claim.** On one fixed branch there are at least $`d-h-1`$ distinct comparison rows with linearly independent coefficients on $`Y`$ and a single affine map $`X\mapsto J_0 X+c`$ satisfying both conditions below.

* Those substituted gaps vanish identically after substituting $`Y=J_0 X+c`$ as an affine identity.
* At most $`h`$ singular values of $`J_0-T`$ exceed $`\epsilon`$.

The values of this map outside the witnessing points need not be in the branch. This is a claim about the static equations and their joint slopes.

## A branch and its lattice slice

Take the grid

```math
X\in K\{1,\ldots,U\}^p,\qquad
Y=TX+z,\quad z\in K\{0,\ldots,V-1\}^d .
```

All its points satisfy the sublevel condition

```math
F(X,Y)-P-\frac{\sum_j (TX-Y)_j}{d+1}\le 2a                     \qquad (3)
```

because the target is $`P`$ there and $`a\ge1`$. Choose a single branch containing at least $`U^pV^d/2^b`$ grid points. Let $`W`$ be their affine hull. It has codimension at most $`h`$. Indeed in coordinates $`(X,z)`$ a flat of codimension at least $`h+1`$ has at most $`U^pV^d/V^{h+1}`$ grid points by injecting into pivot coordinates, since $`U\ge V`$ and $`V^{h+1}\gt2^B`$. Write $`Q`$ for the intersection of the branch, $`W`$, and (3) with the branch output substituted. This is a convex polyhedron. At least $`U^p/2^b`$ distinct data values $`X`$ occur at the chosen grid points.

For each such $`X`$ the real fiber $`Q_X`$ in the $`Y`$ variables is nonempty and **contained** in $`\|TX-Y\|_\infty\lt M`$. If it reached distance $`M`$ or more, take the segment from its chosen grid point to obtain $`v=(X,Y)\in Q`$ at distance exactly $`M`$. We show this produces a forbidden integer observation.

Choose from the retained grid an affine basis $`v_0,\ldots,v_l`$ of $`W`$. Put $`c_0`$ equal to its barycenter. The midpoint $`(v+c_0)/2`$ has unique affine coordinates $`v_0+\sum_{i=1}^l\alpha_i(v_i-v_0)`$. Round **down** each $`\alpha_i`$ to a multiple of $`1/K`$. All $`v_i`$ have coordinates divisible by $`K`$, since $`T`$ is integral. Thus the new point is integral. It is still a convex combination

```math
\tfrac12 v+\sum_{i=0}^l \lambda_i v_i,\qquad
\lambda_i\ge0,\qquad \sum_i\lambda_i=\tfrac12.
```

Indeed for $`i\ge1`$ the initial weight $`1/(2(l+1))`$ loses less than $`1/K`$, and the weight of $`v_0`$ increases. This uses $`l\le p+d`$ and works for $`l=0`$. The new data are still in $`[K,KU]^p`$. Its transverse distance is between $`(M-a)/2`$ and $`(M+a)/2`$, since the transverse map is linear and all $`v_i`$ have distance at most $`a`$. Thus the promise applies. By (1) its graph value after centering as in (3) is at least $`(M-a)/(2(d+1))-1\gt2a`$, contradicting its membership in $`Q`$. No lower bound on a cell inradius or on the angle of a row has been used.

## One system of active equations

In each nonempty bounded fiber choose a vertex. One exists, for instance by successively maximizing each of the $`d`$ coordinates on the compact fiber and retaining the maximizing face. The active rows on $`Y`$ span dimension $`d`$, since otherwise a nonzero common null direction could be used a little in both signs. Choose $`d`$ independent rows. Available rows come from the $`G`$ slacks, at most $`h`$ defining equations of $`W`$ and one output threshold. At most $`2^{B-b}`$ row sets are possible by (2). One set therefore works at at least $`U^p/2^B`$ distinct $`X`$. Inverting its fixed $`Y`$ coefficient matrix gives the same $`J_0 X+c`$ at all these $`X`$. At least $`d-h-1`$ of the selected rows are gate slacks. Removing their orientation signs preserves independence and affine vanishing.

## Controlling slopes without conditioning the active rows

Write $`E=J_0-T`$. At all retained data points for this basis, $`\|EX+c\|_\infty\le M`$. If $`s=h+1`$ singular values of $`E`$ exceeded $`\epsilon`$, let $`V_0`$ have the corresponding orthonormal right singular vectors as rows. For two retained data points,

```math
\|V_0(X-X')\|_2\le 2\sqrt d\,M/\epsilon .
```

Select $`s`$ columns of $`V_0`$ with largest absolute determinant and call that square submatrix $`C_0`$. Every entry of $`C_0^{-1}V_0`$ has magnitude at most one by column replacement. Since $`V_0V_0^\top=I_s`$, the operator norm of $`C_0^{-1}`$ is at most $`\sqrt{sp}`$. With the other coordinates fixed, the diameter in each selected data coordinate is at most $`2\sqrt{spd}\,M/\epsilon`$. Each such coordinate therefore has at most $`1+2(p+d)^2M/\epsilon`$ possible grid values, strictly less than $`U/V`$. The total number of retained data points would be strictly less than $`U^p/V^s\lt U^p/2^B`$. This contradiction proves the claim.
