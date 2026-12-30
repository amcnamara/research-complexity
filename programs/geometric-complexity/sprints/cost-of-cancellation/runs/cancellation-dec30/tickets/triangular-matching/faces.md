# What actually moves under the common projection?

**BUILD · candidate for [signed](../../../../../../OBLIGATIONS.md).** I use [the two strict triangular lifts](../uniform-cost/cubes.md) at `4448b49025b64b90868e8493df51e546f64e0346`. The benchmark is the perfect matching polytope $P$ of the complete graph on an even $N\ge4$ vertices. Each edge receives its own real price. Write $M$ for a perfect matching or its incidence vector. Write $F_T(w)$ for **all** maximizers in a polytope $T$. The arguments in the first three sections work for any nonempty polytope.

## Cost and translation

Let $G(P)$ be the minimum number of physical binary maxima computing support on all real prices with unrestricted real signed affine operations, fan-out, depth and redesign. The graph is fixed before the price. There is one scalar output and no oracle, randomness or free nonlinear processing. The same minimum applies with arbitrary finite uniform absolute error. Divide the graph on $tw$ by $t$ and let $t$ tend to positive infinity. This deletes biases at every gate and gives exact support. Translations and positive scalar dilations of $P$ cost no maxima.

Write $k(P-p)$ for the smallest positive dimension of the lifts in the pin with $R=Q+(P-p)$. Their common linear projection is $`\pi(t)=\sum_i t_i v_i`$. For both lifts,

```math
0\le t_i\le U_i=b_i+\sum_{j\gt i} A_{ji} t_j,\qquad U_i\ge1\ \text{on every feasible suffix}.
```

Only $`b_k`$ changes, from one to two. Inclusion forces $p\in P$. For such a shift the pin gives $`G(P)\le k(P-p)\le G(P)+1`$. In fact

```math
k(P-p)=G(P)+1\quad\text{if }p\text{ is not a vertex of }P. \qquad (1)
```

Indeed the difference is the final hinge $`r_k=(z_k)_+`$ in the recurrence below. If $p$ lies strictly between two distinct points of $P$, support of $P-p$ is positive off the hyperplane orthogonal to their difference. There $`z_k=r_k`$, hence everywhere by continuity. Outputting $`z_k`$ saves exactly the final comparison in **every** presentation. Conversely append a hinge on the nonnegative translated support and use the pin's backward padding. Thus the ordinary inequality count of **each supplied lift** is $2k$, for a graph using the common $k$ comparisons only once, with one dispensable under (1).

For matching, take the average of all matchings, with entry $`1/(N-1)`$ on every edge by symmetry. For integer data one can instead use $`(N-1)P-\mathbf 1`$. The physical minimum $G$ is unchanged. Subtracting a single known matching also gives integer data, with only the two-sided bound above. The final comparison can matter at a vertex. For $`P=[0,1]`$ shifted by zero, $k=G=1$, using the interval itself in the first lift. No conclusion about equality for all matching vertex shifts is needed.

## All prices and the two fans

Write a homogeneous scalar graph, after collecting affine operations between physical comparisons, as

```math
z_i(w)=v_i\cdot w+\sum_{j\lt i}A_{ij}r_j(w),\qquad r_i(w)=(z_i(w))_+,\qquad h_P(w)=v_0\cdot w+\sum_i c_i r_i(w).
```

Use $`\max(a,b)=b+(a-b)_+`$ once per gate. In a shifted triangular presentation take $`c=e_k`$ and $`v_0=p`$. In fact expanding and cancelling the triangular double sum gives

```math
\sum_i b_i r_i(w)-w\cdot\pi(t)=\sum_i\big((U_i-t_i)r_i(w)+t_i(-z_i(w))_+\big).
```

All summands are nonnegative. To optimize, choose $`t_i=s_i U_i`$ backwards, with $`s_i=1`$ at a positive preactivation, zero at a negative one and **any** fraction in $[0,1]$ at zero. This exhausts both lift faces. Strict widths let one recover the entire sign pattern from a maximizing lift face. The full preimage of a maximizing image face inside its lift is exactly that lift face. Thus the equivalence of prices by exposed face is identical for both images, even with a noninjective projection, persistent ties and lineality.

The fan of $P$ can be coarser. For a fixed maximizing pair the two summands of a Minkowski sum must maximize separately. Hence the sum face determines each summand face. The reverse assertion for just $P$ would lose changes of $Q$. At a given price the precise recovery rule is

```math
F_P(w)-p=\{x:x+F_Q(w)\subseteq F_R(w)\}.
```

Indeed $`F_R(w)=F_Q(w)+(F_P(w)-p)`$. Containment implies all support inequalities of the right summand by subtracting the support of the nonempty compact first summand in every test direction. Arbitrary point differences of the two faces need not pass this test.

## Resolutions and a signed identity

Use one choice $`s_i`$ per physical comparison for every path. Set

```math
\lambda_i=c_i+\sum_{j\gt i}A_{ji}d_j,\qquad d_i=s_i\lambda_i,\qquad x=v_0+\sum_i d_i v_i. \qquad (2)
```

For the triangular lifts use the same fractions in both. Then $`\lambda_i=U_i^{R}-U_i^{Q}`$ and $`d_i=t_i^{R}-t_i^{Q}`$ at the two recursively selected suffixes. A negative $`\lambda_i`$ means that moving the final facet out shrinks that interval. Both endpoints of the smaller interval remain feasible for the local width constraint.

For **any** real vector $d$ defining $x$ by (2), take $`\lambda=c+A^{\mathsf T}d`$, without requiring the mask equation. At every fresh price $u$,

```math
h_P(u)-u\cdot x=\sum_i \big((\lambda_i-d_i)(z_i(u))_+ +d_i(-z_i(u))_+\big). \qquad (3)
```

This follows by summing $`\lambda_i r_i(u)-d_i z_i(u)`$. It applies also to two unrelated lift points with the prescribed projected difference and to convex combinations. With a compatible mask at $w$ the right side vanishes at $u=w$. Membership in $P$ requires nonnegativity at **every** $u$.

For each full-dimensional open linearity cell of the graph, keep strict signs and allow all persistent ties. Substituting any fixed compatible fractions is exact throughout the cell. Thus $x$ is the unique winning vertex there, independently of those fractions. For each $w$, the convex hull of the $x$ from incident full-dimensional cells is exactly $F_P(w)$. One inclusion follows by continuity. For the other, perturb towards a price uniquely exposing a prescribed vertex of the face, then avoid the finitely many cell boundaries while retaining that unique winner. A subsequence uses a single cell. This also handles $w=0$. It justifies taking one witness per vertex across **all** rows in (3), even for a comparison whose zero set has interior. Arbitrary pointwise choices on an exceptional tie can still give extraneous $x$.

## A matching failure test

In $`K_4`$ let the three perfect matchings be $`M_0=01,23`$, $`M_1=02,13`$ and $`M_2=03,12`$, where each comma separates two edges. Take $`p=M_0`$, $`x=w\cdot(M_1-M_0)`$, $`y=w\cdot(M_2-M_0)`$, $`a=w_{01}-w_{23}`$. Use the five preactivations

```math
(a,\ a,\ x,\ y-r_3,\ r_1-r_2+r_3+r_4)
```

with offsets $`(1,3,4,1,b_5)`$. Indeed the widths are $`(1+t_5,3-t_5,4-t_4+t_5,1+t_5,b_5)`$, always at least one. The final hinge is $`\max(0,x,y)`$. At $x=2,y=0$ changing the sign of $a$ changes both image faces while the same matching wins. At $a=0$, take $`s_1=1,s_2=0`$ with all other comparisons strict. The resulting point after translation back is $`M_1+e_{01}-e_{23}`$, outside $P$. Both lift points optimize, even with the same fractions across the two lifts. The first two signs cannot split on a nearby open cell. At $a\ne0$ and these $x,y$, the second width still contracts by one. Removing the duplicate pair computes the same support. Width contraction in one supplied graph alone proves nothing about the minimum.

[Replay the exact finite checks](faces.py) with `python3 -B faces.py` in this directory. They enumerate endpoint faces and synchronized masks, including all ties, on a grid in these three price coordinates. Fractional coverage and the statements for arbitrary graphs are the hand arguments above.
