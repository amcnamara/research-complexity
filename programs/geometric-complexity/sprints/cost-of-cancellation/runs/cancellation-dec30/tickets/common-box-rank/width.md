# How far can the switch price move?

For the original wiring, the local theorem holds on a wider open set than the one using only $0\le u\le m$. Write

```math
h=\log_2 p,\qquad r=h+1,\qquad J_0=\min(m,66r^3).
```

In [the neighborhood theorem](neighborhoods.md) replace the near-switch inequality by $`2J_0|\mu|\lt\gamma`$ and keep the same empty side. The global identity for a convex outer set in [the extension](outer.md) still holds with this wider agreement. In particular for $`\|z/\gamma-\rho\|_\infty\le 1/J_0`$ the two sets cover every $\mu\le0$, using $`s_{c,k}\le k\gamma/J_0`$. The width here is in the normalized coefficient $\mu/\gamma$. The scale $`1/r^3`$ is sharp up to constants for the **prefix step** on the full array box. It is not a lower bound against other positive lifts outside the box.

## One inserted entry

Use [the parent's allocation](../dense-orders/result.md) with one copy per incidence, one extra for an endpoint, and minimum path length two. A prepared record reads $u$ as the sum of the copy counts of all true signals because every third flag is bound and padding is zero. Compare two prepared subsets of one diagonal differing by one entry.

Only the two leaf-to-root paths and the selector, slack and selector product signals need be considered. This includes the change from empty. The number of possibly changed signals is at most

```math
2+2\sum_{j=1}^h(3j+1)+3r+r^2/2\le5r^2 .
```

A count or moment residual meeting a changed signal is on one of the two paths. At height $j$ each affected block contributes at most $`((4j)^2+(7j)^2)/2`$ pairs from these two residuals. For the remaining terms one can charge every pair from the parent's bound for the selector, slack, products, variance and height, at most $`14r^2+r^3`$. The number of affected pair incidences is at most twice the number of pairs. Including the minimum lengths and endpoints, the change is at most

```math
10r^2+2+2\left(65\sum_{j=1}^h j^2+14r^2+r^3\right)
\le 66r^3 ,
```

since $`\sum j^2\le r^3/3`$ and $r\ge2$. This gives $`|u_S-u_{S\setminus\{e\}}|\le J_0`$. The extra tag comparisons in the lift still use the **full** shift bound $m$ because two competing prefixes can differ in many entries.

Replace the margin $`m|\mu|`$ by $`J_0|\mu|`$ only in the single-entry test. For wrong records use the original bound $`B\ge2+(p+2)r_0`$ with $`r_0\ge d+m`$ since the old readings include the array and all bits. It dominates $d(p+1)+1/2+m/2$, so strict exclusion remains valid. In the outer extension use height losses $`|u_S-u'|/(2J_0)`$ at $u'=4k,m$ and cutoff $`\delta=\gamma/(2J_0)`$. Increase $C$ to at least $m$ so the low box still covers the modified points at negative height price. Only the cutoff and its two height losses change in that proof. Equation (1) there and the continuity argument apply with the same linear trend. Thus the new test has the same cost.

For a radius in the unsheared display take a center $`(a-z_0,1,\lambda_0)`$ with $`\|z_0\|_\infty\le p+1`$ and $`\lambda_0\in\{0,\lambda_*\}`$. All raw prices within maximum distance

```math
\varepsilon=\frac{1}{16(d+J_0)(1+\|a\|_\infty+\lambda_*+p+2)}
```

lie in the open sets. In fact $\gamma\ge1-\varepsilon\gt1/2$, and the normalized array differs from $`z_0`$ by at most $`2\varepsilon(1+\|a\|_\infty+p+1)\lt1/(2d)`$. The normalized switch coefficient differs from $`\lambda_0-\lambda_*`$ by at most $`2\varepsilon(1+\lambda_*)\lt1/(2J_0)`$. At the old center the empty-side inequality is still strict since $H(k)/k\le(p+1)/2$ and $`\lambda_*=2L^3`$. This is an inverse polynomial radius in the actual coordinates.

## Failure at the same order in the full box

For large powers of two set $`a_0=p/2-1`$, take the two positions

```math
A=(a_0,a_0),\qquad B'=(a_0+1,a_0-1)
```

on the diagonal $c=p-2$, and write $`u_A,u_{B'},u_{AB'}`$ for the three nonempty tags. We claim

```math
u_A=\Theta(h^3),\qquad
u_A-u_{B'}=\Omega(h^3),\qquad
|u_{AB'}-u_A|=O(h^2).                                       \qquad (1)
```

At each height $1\le j\lt h$ the relative position of $`a_0`$ in its block is $`2^j-1`$. Thus each singleton moment on the two sides of $A$ has its lowest $j$ digits set. Each such digit has at least $2j-1$ copies from its pairs with the other moment digits of the same block. These pairs occur with positive coefficient in the square defining that block and, if present, with positive coefficient in the parent's square. They cannot cancel. The first upper bound follows already from the one-entry estimate against empty.

For $B'$ the left position has relative offset zero, and the right has offset $`2^j-2`$ in the very same right block as for $A$. The right moment therefore only loses a digit. The lost left moments alone have weight at least $`\sum_{j=1}^{h-1}j(2j-1)`$. For $AB'$ the two left entries are in separate blocks at these heights, with the added left moment zero. In the shared right block the new moment is $`2^{j+1}-3`$. Its bits differ from $`2^j-1`$ in at most two places, including at $j=1$.

Here are the remaining costs for these comparisons. A nonroot count or moment digit at height $j$ has $O(j+1)$ copies since only its own and its parent's count and moment residuals can use it. Only constantly many count digits per height change, as each affected count is zero, one or two. Hence the extra cost over nonroot blocks is $`O(\sum_{j=1}^{h-1}(j+1))=O(h^2)`$, including the at most two changed right moment digits per height in the pair comparison. The leaves have bounded degree. Root moment and slack digits have $O(h)$ copies each by their residuals and the root moment products with the selector. Of the root count digits only constantly many change, each with at most $`O(h^2)`$ copies including all products with selector pairs. The selector and its pair digits stay fixed for these nonempty sets. These estimates prove (1).

Set $\gamma=1$, $`\mu=2/u_A`$ and

```math
z_{B'}=5/2,\qquad
z_A=5/2+\min(1/4,(u_A-u_{B'})/u_A),\qquad
z_e=p+1/2\quad(e\ne A,B').
```

The singleton $A$ scores at least $1/4$ and beats the cheaper singleton $B'$ by the chosen gap. Adding $B'$ to $A$ changes the score by $`-1/2+2(u_{AB'}-u_A)/u_A\lt0`$ eventually. Any prepared set with an outside entry loses. For size one or two its score is at most $3-(p+1/2)+\mu m$. At sizes $3\le k\le p$ use $H(k)-(k-2)(p+1/2)+\mu m$. This convex quadratic is bounded above by the larger endpoint value, negative for all large $p$ since $\mu m=o(p)$. Wrong records also lose by the separation bound. Thus the unique winner is a nonprefix at positive switch displacement $`\Theta(1/h^3)`$. This sequence lies in the full array box. No claim about a matching asymptotic upper limit inside the smaller rank boxes follows.

## A separate failure at a rank center

[The finite check](boundary.py) uses $p=8$, $\gamma=1$, $\mu=1/4$ and exact ranks. Sort the central diagonal by increasing first coordinate except for putting $(0,7)$ next to last and $(3,4)$ last. On the other diagonals use increasing first coordinate. Omitting $(3,4)$ gives the size-seven prefix with $u=884$. Omitting $(0,7)$ instead gives $u=904$ and rank loss one. The latter scores $225$, the former $221$. The check finds the former best among all $65$ prefixes including empty and the latter the unique winner among all $750$ prepared records. Strict exclusion of other generators again follows from $B$ and $\mu m\le m/2$. This is why a constant array-price radius must not silently be used for the aggregate too.
