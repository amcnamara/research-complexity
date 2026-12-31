# Exact completion, with a sharp loss in total storage

**TRANSFER · the same active lists are possible in a genuine pair.** This time we give up the cubic storage cap. For the particular negative term $Q$ of [the first construction](heights.md), the resulting **exponential** order is necessary even if one replaces the entire positive lift. This separates two costs at the level of actual polyhedra. A universal lower bound on primary active rows alone cannot give the proposed quadratic loss. The hypothesis on the number of rows printed in advance matters.

## Enlarging a set into the interior

Let $S\subseteq R$ be nonempty polytopes with $R$ full dimensional, let $`T=(R+S)/2`$, and choose $b$ interior to $T$. There exists $`\epsilon\gt0`$ such that for

```math
 D_\epsilon=b+(1+\epsilon)(S-b),\qquad\space
 L=\mathrm{conv}(T\cup D_\epsilon)
```

we have $`T=R\cap L`$ and $`S\subseteq\mathrm{int}(L)`$.

Indeed $`S\subseteq T\subseteq R`$. Consider each facet of $T$ with outward price $v$.

* If it meets $S$, then $`h_S(v)=h_T(v)=(h_R(v)+h_S(v))/2`$, so the inequality holds on $R$.
* Otherwise $`h_T(v)-h_S(v)\gt0`$. Choose $`\epsilon`$ sufficiently small that $`h_S(v)+\epsilon(h_S(v)-\langle v,b\rangle)\le h_T(v)`$ for every such facet. There are finitely many. Its inequality holds on $L$.

Thus the intersection satisfies every facet inequality. Every $`s\in S`$ is a proper mixture of the corresponding point of $`D_\epsilon`$ and the interior point $b$. Taking a small ball around $b$ proves the interior claim.

## The completed lifts

Use the **uncut** $`R,Q_0,Q`$ of [the common-bound proof](heights.md). Set

```math
 S=Q_0+2C,\qquad T=(R+S)/2=C+Q,\qquad Q=(Q_0+R)/2 .
```

All hypotheses hold. In particular $`0\in C`$, $C$ is full dimensional by zero, singleton and doubleton words, and $`Q_0+2C\subseteq R`$ by the comparison with arbitrary combinations. Keep the original positive lift of $R$ and couple it through its native projection to a lift of $L$. This realizes the **exact** $T$ at every price.

At each primary price $w$ the original bound is still attained at every $`q_*+p`$ with $`p\in C_w`$. These points lie in $S$ since $`C\subseteq2C`$. In the original lift each has a witness strict off the prescribed list. In the added lift each has a witness strict on **all** inequalities after writing identically tight rows as equations. Indeed there is one strict lift point by averaging witnesses, and each interior target is reachable as a proper mixture of its image with another point of $L$ by continuing the segment a little. Couple these witnesses. Thus **the active rows of the entire optimizing preimage are exactly the original list**, with one negative shift serving all correlation winners. A competing nonnegative combination using any new row has strictly larger bound at the same lifted tested price. The negative lift is unchanged. Both costs in active rows are still $`O(u^2\log\log u/\log u)`$.

Here is a printed count needing no assumption on bounded fibers. Write $`l_R,l_0`$ for the numbers of inequalities of the two original lifts of $`R,Q_0`$, and $`l_C`$ for the count of any supplied lift of $C$, for instance $`2^m`$ via the simplex of words. In the hull for $L$ take mixing parameter $`0\le\lambda\le1`$ on $`D_\epsilon`$. Put $`a=(1-\lambda)/2`$ and $`d=a+\lambda(1+\epsilon)`$. The slice is

```math
       aR + d Q_0 + 2d C - \lambda\epsilon b .
```

This follows by collecting the scalings of each convex summand. Use one copy of each lifted system with its constants multiplied by the indicated scale, including constants in equations and projections. For a positive scale divide by it. At zero the homogeneous system is the recession cone of the nonempty lift, projecting linearly to zero by boundedness of its original image. This proves the formula at both endpoints. Only the interval adds two inequalities. The completed positive lift uses at most $`2l_R+l_0+l_C+2`$ rows and the negative lift at most $`l_R+l_0`$.

## Why this negative term prevents cheap completion

Write $`j=m-2u-r=\Omega(u)`$ and project onto all singles and pairs on the $j$ spare bits. On **every** primary optimizing face the projection of $`C_w`$ is $`C_j`$. The projection of $`Q_w`$ is a box. Indeed the spare coordinates occur only in independent box bounds of $R$, $`Q_0`$ projects to zero and $w$ vanishes on these coordinates. Thus the projection of $`T_w`$ is the sum of $`C_j`$ and this box.

We recall the rectangle argument of [Kaibel and Weltge, v6, Lemmas 1–2 and Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=2), using the [earlier FACE account for free equations and unbounded fibers](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md#iteration-and-the-exact-inequality-count). The [preprint record](https://arxiv.org/abs/1307.3543v6) notes a correction to the rectangle definition in the [journal edition](https://doi.org/10.1007/s00454-014-9655-9). We spell out the common winner needed here.

For every nonempty $`A\subseteq[j]`$ give price one to singles in $A$ and $-2$ to pairs inside $A$, zero elsewhere. One box point maximizes them **all**, upper on singles and lower on pairs. Translate each correlation word $X$ by this point. At that column the slack of row $A$ for the projected sum equals $`(1-|A\cap X|)^2`$, since the correlation score is $`2k-k^2`$ for $`k=|A\cap X|`$ with maximum one.

Take any lift of the projected sum. Pick one preimage per translated word and take for each lift inequality the rectangle of rows on whose whole maximizing preimage it is tight and columns at whose chosen preimage it is slack. Such rectangles avoid singleton intersections. They cover disjoint pairs with nonempty row since the rows tight everywhere on a maximizing face cut out that face. Otherwise one could move from a relative interior maximizer a little away from the worse point, keeping feasibility and improving the value. Include the empty row in each rectangle. Each column has some slack inequality, or a ray from that point through a point of different projection would remain feasible, contradicting boundedness of the projection.

For completeness a rectangle avoiding singleton intersections covers at most $`2^j`$ disjoint pairs. Split each family into $`\mathcal A_0,\mathcal A_1`$ and $`\mathcal B_0,\mathcal B_1`$ according to absence or presence of the last bit and strip it off. The rectangles

```math
 (\mathcal A_0\cup\mathcal A_1)\times\mathcal B_0,\qquad\space
 \mathcal A_0\times(\mathcal B_0\cup\mathcal B_1)
```

still avoid singleton intersections. Together their counts of disjoint pairs, with multiplicity, dominate the old count. A stripped disjoint pair can occur with last-bit patterns $00,10,01$, but never with both $10$ and $01$ since then $11$ would be a forbidden singleton intersection. The pattern $00$ contributes to both new rectangles, and each other possible pattern has a corresponding new rectangle. Induct from one pair at length zero.

Consequently if $N$ is the number of inequalities in **any** lift of $T$ and $`I_w`$ its rows tight throughout the primary optimizer preimage, then

```math
       N-|I_w|\ \ge\ (3/2)^j .                                 \qquad (11)
```

Indeed expose by one equation, convert the rows in $`I_w`$ to equations, project and cover $`3^j`$ disjoint pairs. Thus this fixed $Q$ forces exponentially many **remaining** rows despite the small primary activation of the completed lift. Together with the printed construction, this gives $`2^{\Theta(u)}`$ total cost for this choice with $m$ in the given range.

The common-winner premise concerns only secondary directions on one projected face. In general if $J$ points of its projected negative term suffice to hit all these maximizing faces, assign each nonempty row to one such point and use the corresponding translated columns separately for each class. The same count gives $`J(N-|I_w|)\ge(3/2)^j`$. A general negative term can have many incompatible winners. This is precisely where the exponential argument loses its force for unrestricted pairs.
