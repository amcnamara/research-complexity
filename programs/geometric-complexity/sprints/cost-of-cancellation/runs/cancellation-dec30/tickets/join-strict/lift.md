# The offset gap also occurs for positive lifts

Use $`b^+(X)`$ for the minimum number of inequalities of a real polyhedral lift of $X+Q$ over all nonempty polytopes $Q$ in the same space. Allow free equations, arbitrary affine projection and unbounded fibers. Only the positive lift is charged. For $`m=2^k`$ and $`k\ge6`$ one can choose the **same rational polygon** $Y$ satisfying [the graph separations (14)](addition.md) and [their amplification](amplify.md) so that

```math
 k\le b^+(Y)\le2k,\qquad b^+(\Pi Y)\ge2\sqrt{m+1}-4.                \qquad (17)
```

Thus individual positive lift budgets do not even give a polynomial bound on the positive budget after introducing the offset. This uses a joint existence choice from the fixed-fan family in (14). It gives no small budget for the *other* term of a virtual pair for $Y$. The explicit matching star for the base has $m-1$ edges.

## Before the offset

Each vertex of $Y$ can be uniquely exposed while avoiding ties in $Q$. The resulting vertices of $Y+Q$ are distinct since any decomposition of a maximizing sum must maximize in both terms. Each exposed vertex pulls back to a different nonempty face in the lift. There are at most $`2^b`$ such faces for $b$ inequalities even with free equations and unbounded fibers. Indeed the active set at a relative interior point determines the face. Any feasible point satisfying those equalities admits a short continuation through that interior point in the opposite direction, and must therefore be in the face. This gives $`b\ge k`$.

For the upper bound use the complement constructed in (14), whose sum with $Y$ is the hull $`P_m`$ of the points $`(i,i^2)`$ for $`0\le i\lt m`$. Use [the parabolic reflection of Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). From a lift of $`P_h`$ with projected point $(x,z)$ put $c=2h-1$. Add the two inequalities $`0\le a\le c-2x`$ and project to $(x+a,z+ca)$. The endpoint maps are affine, the first retaining each old label $i$ and the second sending it to $c-i$. Every projected point is on the segment between the two endpoint images. Convexity gives the converse inclusion of their hull. This doubles $h$ starting from one, at total cost $2k$.

## After the offset

Fix any $`R=\Pi Y+Q`$. Each vertex $y$ of $Y$ gives an exposed edge of $R$ parallel to $(y,1)$. Indeed the prices with $y$ uniquely optimal and $`t+y\cdot v=0`$ form a relatively open part of that plane. Avoid all hyperplanes of ties between distinct vertices of $Q$ that do not contain the plane. All vertices of the resulting face of $Q$ then differ by multiples of $(y,1)$. Adding this face to the segment from zero to $(y,1)$ gives a nondegenerate exposed segment. Its two ends are vertices of $R$. Normalizing their difference by its last coordinate recovers $y$, including when $Q$ has a parallel edge. No data for $Q$ enter this recovery.

Consider a lift with $b$ inequalities. Map the affine solution space of its equations to the vector of its $b$ slacks. Its affine image $L$ gives the feasible slack set $`L\cap\mathbb R_+^b`$. The projection factors through this map. Indeed any direction killed by the slack map within the equation space would give an entire feasible line through a feasible point and must be killed by projection, since $R$ is bounded.

Let $`d=\dim L\le b`$. Reorder the inequalities to use $d$ independent slack coordinates as variables on $L$. Each of the other $b-d$ coordinates is an affine function of them. Add a linear projection into three dimensions. Its translation cancels in differences. This uses at most

```math
 N=(b-d)(d+1)+3d=(d+1)(b-d+3)-3\le (b+4)^2/4-3
```

real parameters. Each vertex of $R$ is the projection of a slack vertex. To see this, start at a preimage and if the active rows do not span, move along a nonzero direction in their kernel. Both small signs are feasible, so extremality forces the projection to stay constant. In at least one sign another slack must reach zero, since the orthant contains no line. Move to that first contact, increasing active rank. Continue to rank $d$.

Choose $d$ independent zero slacks there. Cramer's rule writes the slack variables over one denominator, with numerator and denominator degrees at most $d$ in the parameters. Multiplying by the projection adds at most one to numerator degrees. For a difference of two such projected vertices the common denominator cancels under normalization, leaving each coordinate of $y$ a ratio of degree at most $2d+1$ in numerator and denominator. Thus each of the $M=m-2$ free lengths, a difference of consecutive first coordinates, has degree at most $4b+2$ in both.

Take the largest integer $b$ with $`(b+4)^2/4-3\lt M`$, padding smaller lifts with vacuous inequalities. There are at most $`(b+1)2^{2bm}`$ lists of choices of $d$ and an ordered pair of bases per vertex of $Y$. A reordering of slack coordinates is already accounted for by the arbitrary parameters and bases. Omit identically singular choices. For each remaining list the parameter count is less than $M$. As in (14), set

```math
 D'=((4b+2)M+2)^M.
```

Clearing denominators in monomials of individual exponents at most $D'$ gives degree at most $(4b+2)MD'$ in the parameters. The dimension bound $`((4b+2)MD'+1)^N\lt(D'+1)^M`$ gives a nonzero rational relation of degree at most $MD'$ in the lengths.

Take the product of these relations and the comparison polynomial of (14). In that grid proof replace the degree bound $K$ by $`K+MD'(b+1)2^{2bm}`$. Its logarithm remains $`O(m^{3/2})`$, so the same bit bound holds. A surviving tuple excludes all such lifts, proving (17). Replacing the point by a segment also retains the lower bound. Expose the pyramid face of the join and take the corresponding face in the added term and its preimage in the lift. This costs only an equation. Project to the pyramid coordinates to obtain an allowed addition there.

## Comparison

The count follows the parameter principle of [Fiorini, Rothvoß and Tiwary, v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5). The closest virtual result is [Black, Hertrich, Kober and Loho, v1, Section 4.2, lower bound for Theorem 1.3](https://arxiv.org/pdf/2610.15909v1#page=14). Their generic polygon argument uses both terms to recover vertex coordinates. Here the base can be enlarged cheaply, with all its edge directions fixed. Taking the pyramid makes the base vertices recoverable as **directions from the positive term alone**, and finite avoidance allows rational input. This proof is independent of any conversion of arbitrary lifts into signed graphs. It supplies no numerical obstruction of this size for the binary correlation family.
