# Compressing arbitrary transcript witnesses

Use the [same square and exterior](cone.md). Suppose $q$ prescribed vertex colours and a list of $k$ distinct full faces with their signs are jointly realizable, **with no further full faces**. There is no restriction on cancellations, loops or the rest of the labels. Put $`P=\lceil\log_2(H+1)\rceil`$. There is a realization whose colour circuit has bounded fan-in gate count and printed length respectively
```math
G=O((q+k+1)(k+1)P),\qquad O(G\log(G+1)).
```

In particular for one positive, **every possible transcript and face** has a witness of $`O((q+1)P)`$ gates. Thus at query budget $q$ one may impose this circuit bound on instances without changing which deterministic vertex-colour readers of that budget are correct. For any error, fix the input causing it, then compress its transcript and signed faces. Induction over the queries gives the same error. This also preserves the input to an exact signed-indicator polynomial on that leaf. It does not preserve an arbitrary circuit description, and makes no simultaneous claim for different random coins.

The [closed-walk characterization](winding.md#a-criterion-using-closed-walks) gave a table extension. The new step is to include the corners of the prescribed faces before replacing all walks by a single ordinary geodesic per ordered pair. We first give the exact feasibility statement, including for several signs.

## Cut and lift conventions

Write a face as $`(a,b,j)`$ with cell lower left $`(a,b)`$ and $`j=0`$ for its lower left half or $`j=1`$ for its upper right half. Draw its horizontal ray to the right from its barycentre. Set $t$ on each directed edge to the signed sum of ray crossings, counting an upward crossing positively. For this ray alone an upward vertical from $`(x,b)`$ counts if $`x\ge a+1`$, and the upward diagonal from the same point counts if $`x\ge a+1+j`$. No other upward edges count. Thus around a counterclockwise triangle $t$ sums to its prescribed sign, zero elsewhere. See `circulation` in [Corners.lean](Corners.lean). Give a walk $R$ cost
```math
c(R)=|R|-3t(R).
```

An integer lift $h$ satisfies $`h(v)-h(u)\le1-3t(u,v)`$ on both directions of every edge. Its residue modulo three gives the colour. Indeed the unique directed increment in $`\{-1,0,1\}`$ is then $`h(v)-h(u)+3t(u,v)`$. Hence the signed full faces are exactly as required. Conversely, subtract three times $t$ from the increments of a realizing grid. All face sums vanish, so this difference integrates on the square to such an $h$. Fix $`h(0,0)=1`$. The magnitude of the lift is $`O(H+k)`$ since there is a monotone path of length at most $`2H`$ crossing each ray at most once.

Use as **anchors** all exterior vertices, the $q$ supplied vertices and the three corners of every prescribed face. Require heights congruent to every supplied colour and the exterior. Heights of otherwise unspecified corners are also included in the witness. The total signed sum must be one by the exterior. The exterior heights are then forced. On the left use one through height three and zero thereafter. At positive horizontal coordinates use two along the bottom and minus one along the top. On the right use
```math
2-3\sum_{(a,b,j):\,b\lt y}\sigma_{abj},
```
where $`\sigma_{abj}`$ is the prescribed sign.

## One path per ordered pair suffices

For vertices $u,v$ let $`R_{uv}`$ be the following canonical shortest path. Describe it from the lower endpoint $`(x,y)`$ to the upper $`(z,w)`$ and reverse it for downward traversal. Equal heights use a horizontal segment. When $`z\ge x`$ go vertically and then horizontally. Otherwise take as many upward diagonals as possible, followed by any remaining vertical or horizontal steps. Its length is
```math
\max(|x-z|,|y-w|,|x+y-z-w|).
```

**Criterion.** Realizability is equivalent to the existence of the stated anchor heights with
```math
h(v)-h(u)\le c(R_{uv})
```
for all ordered anchor pairs. For such heights a realization is given at every grid point by
```math
h_*(v)=\min_{u\text{ anchor}}\{h(u)+c(R_{uv})\}.
```

Necessity follows by summing along paths. For sufficiency, first suppose some walk between anchors violates the inequality with its own cost. Choose a violating walk with fewest edges. It has no interior anchor, since splitting there gives a shorter violation on at least one piece. Consider two consecutive steps on it, among the six lattice directions in circular order
```math
(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1).
```

Opposite steps cancel. Two distinct nonopposite directions other than circular neighbours or equal directions give a one-edge shortcut across a triangle. That triangle cannot be prescribed since its middle vertex would be an interior anchor. Thus either shortening would preserve the crossing sum and contradict minimality.

Two neighbouring directions can be interchanged. The other order stays within the coordinate rectangle spanned by the two-step endpoints. The two routes bound a rhombus of two triangles. Their common diagonal joins the old and new intermediate vertices. Thus neither triangle can be prescribed. The cost is unchanged, so the new walk is also a shortest violation and has no interior anchor. This justifies every repeated interchange. The direction and rectangle facts appear in `turns` and `box` in [Corners.lean](Corners.lean).

A walk left with these properties uses at most two neighbouring directions. Otherwise merge equal consecutive directions into runs. At the first appearance of a third direction the last three distinct consecutive runs have directions $`e,f,g`$ where $e$ and $g$ are the different neighbours of $f$. Interchanging adjacent steps moves an $e$ through the run of $f$ until it meets $g$, giving a shortcut. With at most two neighbouring directions, the walk is a geodesic and interchanges can put it into the specified canonical order. This contradicts the anchor checks.

Thus **all** walks between anchors satisfy their inequalities. No negative-cost cycle exists, since one could travel to it from an anchor, repeat it and return to the anchor. Take the minimum of $`h(u)+c(R)`$ over all walks from anchors to $v$. This extends the anchor heights and satisfies the edge inequalities by appending one edge. Among minimizers take a walk with fewest edges. It has no interior anchor, since one could restart there using the anchor inequality. Shortcuts and interchanges therefore apply exactly as above. Its canonical order is also minimizing. This proves the formula even though an individual pair's canonical path need not minimize adjusted cost over all walks between those fixed endpoints.

## Accounting for the exterior without listing it

The crossing sum along a canonical path can be evaluated using one constant-size list of comparisons per ray on $`O(P)`$-bit integers. In the upward direction first require $`y\le b\lt w`$. For $`z\ge x`$ require $`x\ge a+1`$. For $`z\lt x`$ require
```math
z\ge a+1\quad\text{or}\quad x+y\ge a+b+1+j .
```
This follows by evaluating the horizontal coordinate at height $b$, as checked by `ray` in [Corners.lean](Corners.lean).

With one endpoint fixed and the other moving by integer coordinate along one exterior side, the chosen height, all ray tests, the order of the endpoints and the affine piece of the distance change description at only $`O(k+1)`$ breakpoints. More precisely the height and ray tests are step functions and the distance is the maximum of six affine forms. Each comparison is affine in the moving coordinate with bounded integer coefficient. Include the side endpoints and the two integer neighbours on each side of every breakpoint, clipped to the side. An affine function on each interval has an extremum in this list. The candidate coordinates themselves can be formed from the fixed endpoint, face data and $H$ with $`O(P)`$ gates each using fixed-coefficient arithmetic and rounding. This works with a variable input vertex as the fixed endpoint at evaluation time.

Consequently the formula needs only $`O(q+k+1)`$ candidates, including interior anchors and corners. Each costs $`O((k+1)P)`$ gates for ray comparisons, signed summation, height and distance. A tournament minimum and reduction modulo three fit the same total bound. All ray data and interior heights are constants of $`O(P)`$ bits each since $`k\le2H^2`$. This proves the claimed gate and printing bounds.

The feasibility checks can likewise be reduced to $`O((q+k+1)^2)`$ inequalities after fixing the sites and signs. For interior to exterior pairs in either direction use the same breakpoints. For two exterior sides, first vary one endpoint. The inequalities selecting the six distance forms and the ray comparisons have coefficients in $`\{0,1,-1\}`$ on the moving variable if distance pieces are compared via the signs and order of the two displacements and their sum. Thus the candidate coordinates are clipped integer affine functions of the other endpoint coordinate. Substitution into the cost gives $`O(k+1)`$ breakpoints for each candidate, with bounded integer coefficients. Take integer neighbours again. This gives $`O((k+1)^2)`$ tests per pair of sides. In the single-positive case this is an $`O((q+1)P)`$-bit existence witness with $`O((q+1)^2)`$ path inequalities. The statement only characterizes feasibility at a fixed transcript.

## Tests and comparison

[Replay](corners.py) starts with given synthetic tables, integrates their heights and checks the canonical formula. It covers all 19,683 colourings of a three-by-three vertex grid, with arbitrary exterior, and 216 further tables with the specified exterior. In 10,602 and 118 cases respectively there are multiple full faces. The new table changes in 1,728 and 192 cases respectively while preserving the observations and the entire signed face set. There are also 27,000 direct comparisons with individual ray crossings and 288 checks of exterior minima in both directions at $`H=1152,2304`$ with lists of one, three and seven signs. The last test concerns arithmetic only, without assuming arbitrary lists realizable. The global path straightening, extension and circuit estimates are hand proofs. [Corners.lean](Corners.lean) checks the identified local and scalar assertions.

[Bang, Dvořák, Heath and Lidický, arXiv:2303.05583v1, Theorem 4](https://arxiv.org/pdf/2303.05583v1#page=3) treat extending an arbitrary precoloured subset to a proper three-colouring on an orientable surface, using flow duality. [Dvořák and Pekárek, arXiv:1909.12015v1, Theorem 3](https://arxiv.org/pdf/1909.12015v1#page=3) treat precoloured cycles on two faces. These are antecedents for extension with topological constraints. Here equal colours on neighbouring vertices are allowed and the positions and signs of exactly the full triangles are part of the target. The circuit bound concerns representation by the number of observations and faces. Priority remains open.
