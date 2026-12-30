# What exact optimality and a small excess buy

WILD · [Matching control](blocks.md) · Author argument

The [cube extension bound of Fiorini, Kaibel, Pashkovich and Theis, Proposition 5.9](https://arxiv.org/pdf/1111.0444#page=19) gives the optimum $2N$ even for a combinatorial $N$-cube. For the **ordinary** cube, equality in the uniform rectangle count also determines the possible sections. This gives an exact threshold for postselection. For products of two selector joins a related argument controls all surviving blocks at once. Bounds concern every positive lift in the stated size range, with no bound on equations, coefficient size or fiber diameter.

## The exact answer for the ordinary cube

Split $N=p+q$ bits between two independent matching faces $`C=[0,1]^p`$ and $`Q=[0,1]^q`$ in disjoint coordinates. Each bit uses one independent four-cycle. Choose prices singling out each required negative word, for example signs on its coordinates. Prices on the first coordinates are free. The following hold for **every** lift of the product with $2N$ inequalities.

1. Up to lineality and affine isomorphism the lift is a product of segments and tetrahedra. The bits are partitioned into singles and pairs. Each pair reads out the two binary marginals of its tetrahedron.
2. If $c$ pairs cross the prescribed split, the least mixed dimension on the full table is exactly $c$. Among all sublists of sizes $M,H$ on the two sides, the least attainable dimension is

```math
\max\{0,\lceil\log_2 M\rceil+\lceil\log_2 H\rceil-N+c\}. \qquad (1)
```

Here $`1\le M\le2^p`$ and $`1\le H\le2^q`$. Thus even at the optimum a balanced split can force linear dimension at rates above one half, whereas two half-rate lists can avoid it up to rounding. The obstruction can be realized for any matching of bits by using those simplex factors. Redesigning with all singletons sets $c=0$.

**Proof.** For each signed bit or *literal* $(i,a)$ use the visible slack $`x_i`$ for $a=1$ and $`1-x_i`$ for $a=0$. Fix dual nonnegative representations of all these tight bounds on the equation space by LP duality. Write $`s_j`$ for the lifted slacks and $`J_j`$ for the set of literals whose representations use $`s_j`$ with positive coefficient. At a vertex, $`s_j`$ can be positive only if all literals in $`J_j`$ hold. This is true for every preimage. A contribution to a given row is at most one. For arbitrary simultaneous choices of one preimage per vertex, under a uniform vertex the mean total contribution of a factor with $`h=|J_j|\gt0`$ is at most $`h/2^h\le1/2`$, or zero for inconsistent literals. Total demand is $N$.

Equality forces every factor to have one or two consistent literals, with contribution one to each of its rows at **every** satisfying vertex. It is zero elsewhere. Since the arbitrary choices did not affect total demand, this holds over the entire vertex fibers. The corresponding rectangles partition the ones. A literal is either covered by its singleton or split into two halves by a second bit. In the latter case the halves must be complementary values of that same bit, since two conditions on distinct other bits intersect. If $(i,a)$ pairs with $(j,b)$, swapping their roles shows that $(j,b)$ pairs also with $(i,1-a)$. Applying this to both halves forces the quartet. No other pair can involve either bit.

After rescaling each used slack by its row coefficient it is a state indicator at vertices. For a paired factor the two coefficients coincide by evaluation at a satisfying vertex. The row identities on the full lift now force the nonnegative states for each component to sum to one, with the stated marginals. All tuples of pure states occur at the vertices downstairs. Convexity gives the entire product of simplices in slack coordinates.

To justify using the slack image, restrict the affine slack map to the lift equation space. Every direction in its kernel is a lineality direction through each feasible point. Boundedness of the visible product makes the projection kill it. An affine right inverse on this image, obtained by choosing a linear complement, takes feasible slacks back to feasible points with unchanged projection. Thus choosing the best preimages costs exactly the least mixed dimension in slack space. This observation also applies below without optimality.

Only crossed pairs contribute mixed differences. On any lists these dimensions equal the dimension of the span of

```math
\big((u_i-u'_i)(v_j-v'_j)\big)_{(i,j)\ \mathrm{crossed}},
```

since the state $11$ gives that readout and the other three entries give it up to sign. Put $`d=\lceil\log_2 M\rceil`$ and $`e=\lceil\log_2 H\rceil`$. At least $d$ coordinates can be chosen independent on the first word difference space by the binary projection count. Likewise choose $e$ on the second. At least $d+e-N+c$ edges have both endpoints chosen, because omitting one endpoint breaks at most one edge. On these edges the projected difference spaces are both full. Taking linear combinations independently on either side gives every unit product by bilinearity. For attainment vary bits outside crossed pairs first and then vary crossed coordinates in opposite orders on the two sides. This realizes exactly the unavoidable overlap on subcubes of dimensions $d,e$. Taking subsets of the required sizes cannot increase it. This proves (1).

## A quantitative restriction for every lift

Consider either of the following products of matching faces.

* The split cube just considered, with $N=p+q$ bits.
* Two joins $P$ as in [the construction](blocks.md#a-family-of-matching-faces), $`L\ge2`$, optionally with the segment on the second side. Count $N=2kL$ bit positions plus one if the segment is present. A selector does not count as a bit.

In both cases the optimum is $2N$. Write $m=2N+t$ for any supplied lift. In the join case, one can fix a total of at most $4t$ bit positions across both lists, leaving every selector available, so that **one section on the entire resulting product of lists** has $`g\le27t`$. A bit fixed in selector $s$ restricts only its words. When present the segment counts as a bit and may be fixed by the restriction. If both endpoints survive, one may freely retain either one. For example if $t=o(kL)$, all but a vanishing fraction of blocks retain $k-o(k)$ free positions on each side. A single global span serves the product, with no claim its separate local dimensions add. At $t=0$ all vertex pairs already have an additive section.

For the split cube there is a restriction fixing at most $4t$ bits and, if needed, a further at most $18t$ bits. The remaining deterministically paired bits form a matching. If $c'$ of those pairs cross, the minimum mixed dimension on the restricted full product is between $c'$ and $c'+27t$. One can then fix one endpoint per crossed edge, divided as evenly as possible, to obtain dimension at most $27t$. In particular for $p=q=k$ the two lists can retain at least $`2^{\lfloor k/2\rfloor-22t}`$ words each. All these choices may depend on the supplied lift.

### Counting exceptional factors

Choose the literal duals as above, with literal slacks scaled in the joins to $`x_{si},\lambda_s-x_{si}`$ and their second-side counterparts. A segment has the two ordinary literals. Use the uniform vertex of the whole product. Normalize a literal's contribution by multiplying by $2L$ in a join and by two otherwise, so each row has mean demand one. The total normalized demand is $2N$.

In a cube the capacity of $h$ consistent literals is $`2h/2^h`$. In the join product, among the consistent literals of a factor let $`h_1,h_2`$ be counts in the two joins and $`b\in\{0,1\}`$ the count in the segment. Let $a$ be the number of positive join counts and $`h=h_1+h_2+b`$. Consistency forces one selector within each used join. Capacity is bounded by

```math
\frac{2L(h_1+h_2)+2b}{L^a 2^h}.
```

In either case capacity is at most one. Allow ordinary factors with one or two consistent literals on a single cube, treating the split cube as a single cube, each individual selector block as one cube, and the segment as its own cube. Every other factor has capacity at most $3/4$. Indeed for $`h\ge3`$ use $`2h/2^h`$, for two different joins use $1/L$, and for a join and a segment use $(1+1/L)/2$. Empty and inconsistent supports contribute zero. This proves the optimum by the product upper bound, independently of any general product additivity claim. At most $4t$ factors are exceptional.

Process each exceptional support once. If it contains a still free bit, fix that bit to falsify its literal wherever its selector is active. Where the selector is inactive its slack is already zero. The factor vanishes throughout all retained fibers. If no such bit remains, the factor touches no free literal. This uses $`f\le4t`$ fixes and retains all words on the remaining positions within each selector.

### Why the other factors mostly become deterministic

Keep just the $2N-2f$ free literal rows. Count a factor as incident to its supported free rows if it can be positive over some remaining vertex, using **all** preimages for this test. Give each such incidence weight one for a singleton on these rows or one half for a pair. The column total is at most one. Every free literal has total incident weight at least one. Indeed conditional on the literal holding, singleton support covers at most the whole cylinder, paired support at most half. The surviving pairs involve two different free bits of the same cube. Conditioning here means uniform words on the remaining bits once the selector is fixed.

If the weight is one, the supports are one singleton or two complementary halves exactly as before. The literal dual identity forces each of these slacks, up to its fixed coefficient, to be the indicator of its stated free literals on **every** retained fiber over vertices. In particular any other, fixed literals in the original support cause no ambiguity. A row of greater weight uses at least an additional half. Thus with $E=t+2f$ at most $2E$ rows have greater weight. At least $2N-2f-2E$ distinct factors are determined, by the incidence weight of the weight-one rows. At most $`3E\le27t`$ coordinates remain.

In the join case every determined indicator is a function of one side alone. Use the affine slack section above to conclude. In the split cube fix additionally every bit with a literal of greater weight, at most $`2E\le18t`$ bits. Determined indicators involving a now fixed bit have no mixed part. If both bits of a surviving pair have only weight-one literals, the complementary-halves argument forces the whole quartet, isolated from every other pair. Thus these pairs contribute exactly $c'$ directions on the retained full table. Projection onto them proves the lower bound. The remaining slack coordinates add at most $3E$ by the dimension bound for the kernel of this coordinate projection. Further restriction killing each crossed edge proves the claim.

**Scope.** These are exact endpoint statements on named products. For example, the [indispensable lift](blocks.md#a-lift-with-no-inequality-that-can-be-dropped) has excess $`8k^2-2`$ with the segment. At $`L=\lceil k\log_2 k\rceil`$ the excess is a vanishing fraction of the optimum, yet the full global minimum is still of order the excess on every linear-rate rectangle. The near-optimal conclusion controls one global space and is consistent with that example.

[Capacity.lean](Capacity.lean) verifies the quarter-loss estimate, the undetermined-coordinate estimate using incidence in half units, and the resulting constant 27. For the second, columns with no certifying row are flagged, and incidences in flagged columns get weight two instead of three. Every row still receives at least six. Classification, support, LP identities, the choice of restriction and rank arguments are hand proofs.
