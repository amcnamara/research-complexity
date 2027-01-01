# What tight row budgets imply on the comparison bodies

Use the full family, widths and row prices of [the excess test](excess.md). All statements below are for bounded real negative lifts, with arbitrary free equations. We use the ordinary extension budget $`\mathrm{xc}`$, allowing unbounded fibers in its definition. The [same-cost bounded representative argument](https://arxiv.org/pdf/1111.0444v2#page=2) removes lineality and uses a sufficiently high equality slice on any remaining recession cone. This preserves the visible body and the row allowance. Widths refer to the representative in use.

## Two checks for arbitrary lifts

For a facet $F$ of $Q$ the rows tight throughout its full inverse face can all be deleted upon restricting to that face by a free supporting equality. Thus at most $`a-\mathrm{xc}(F)`$ rows are tight there. Taken together they expose the full inverse face. They give

```math
 h_d\le a-\min_F\mathrm{xc}(F) .
```

For a simple lift with exactly its facet rows, $`h_c=h_f=h_d`$. Indeed, some eligible member must have image meeting the relative interior of each facet $F$. By supporting at that point its image is contained in $F$. Its codimension is at most the length of the list in a simple lift. Thus the containing full inverse face also has codimension at most that length and can be exposed by that many independent active rows. The whole inverse boundary admits a section by interpolation on a triangulation. Here and below $`h_c\le h_f\le h_d`$ uses the [forward flag implication](../cv-cohomology/flags.md) at `9cf0960e80673312176e19eb4d8f5050a5e858ec`.

A different sufficient condition is that $Q$ be simplicial and the vertices of the lift map bijectively onto its vertices. The full inverse face of a simplex facet then has exactly the lifts of those vertices as vertices, and is itself a simplex. A face inside it mapping to a point of the relative interior must contain all those vertices. Again coverage already gives full inverse facets.

## A control with inexpensive facets

Let $`Q=\mathrm{conv}\{\pm e_i:1\le i\le q\}`$ be the ordinary cross-polytope, $`q\ge2`$. Each facet is a simplex at cost $q$ and the known body budget is $`2q`$. Therefore the first check alone permits width $q$ at zero excess. In fact **every bounded minimum lift has ratio one**, with widths determined by its pairing of coordinates.

The comparison uses [Fiorini, Kaibel, Pashkovich and Theis, Proposition 5.9 and its second proof](https://arxiv.org/pdf/1111.0444v2#page=21) and the equality argument in [paired-columns/rigidity.md](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/rigidity.md) at `f4d450b968727d3f48567df007f1b3cee700d2ac`. Here the roles of the literals and the words are reversed. We detail the passage to the entire lifted body because the width uses its actual faces.

For $`\sigma\in\{-1,1\}^q`$, express the tight facet slack $`(1+\sigma\cdot W(b))/2`$ by a nonnegative combination of the lifted slacks $`s_j(b)`$ on the affine hull. This is affine Farkas duality, with no positive constant since the bound is attained. Choose one preimage of each signed vertex. Let $`L_j`$ be the signed vertices at which the chosen preimage has positive slack in row $j$. A coefficient of that row can be positive only when the sign word agrees with every signed vertex in $`L_j`$. Each contribution is at most one since the table entries are zeros and ones.

For a uniform sign word, summing over signed vertices gives demand $q$. A row with $`l=|L_j|`$ contributes at most $`l/2^l\le1/2`$ in expectation, with zero for inconsistent signs. This proves the lower budget independently. The $`2q`$-coordinate probability simplex on the signed vertices has that many inequalities and the required image.

At equality each support has one or two consistent literals. Each factor supplies one to **every** entry of its rectangle, with every agreeing word present. The rectangles partition the ones. For a literal these are either its full cylinder or two halves using complementary signs of another coordinate. Two halves using different coordinates intersect. If a pair occurs, applying the same rule to each literal forces the whole quartet. Hence we have a partition of the coordinates into singletons and pairs. Within each factor the nonzero coefficients on agreeing words are equal by evaluation on one chosen preimage. Absorb this coefficient into its slack.

Write $`z_{A,\omega}`$ for these rescaled rows by block $A$ and sign pattern $`\omega`$. On the entire lift the identities are

```math
 \sum_A z_{A,\sigma|_A}=(1+\sigma\cdot W(b))/2 .
```

Taking a mixed difference in the two signs of any pair shows that its four states have zero alternating sum. Consequently each block table is $`\lambda_A+\sum_{i\in A}\mu_i\sigma_i`$ with $`\lambda_A\ge\sum_{i\in A}|\mu_i|`$ by nonnegativity. The means sum to $`1/2`$ and $`2\mu_i=W_i(b)`$. Each table is therefore a nonnegative combination of literal indicators with total coefficient $`2\lambda_A`$. Give weight $`2|\mu_i|`$ to the sign of a nonzero $`\mu_i`$ and split the remaining weight equally between opposite signs of any one index in that block. Across blocks the weights sum to one. The literal indicators supported only on their own block are precisely the slack vectors of the chosen preimages. Thus the entire slack image is their convex hull. Boundedness makes the affine slack map injective on the affine hull, since a nonzero direction in its kernel would give a line.

With $r$ pairs there are $`q-r`$ blocks. For each sign word it suffices to zero its one designated state in each block to get the full inverse facet. Conversely a shorter list misses a block entirely. The midpoint of the lifts of opposite literals in that block satisfies the list and projects to the origin. Therefore

```math
 h_c=h_f=h_d=q-r .
```

The signed simplex and the joins of paired squares and remaining segments realize the alternatives at the same $`2q`$ rows. In the join use a nonnegative mass per block, summing to one, and scale each block by its mass. The two segment bounds or four square bounds already imply nonnegative mass. The square here is the two-dimensional cross-polytope. The visible image is the convex hull of all signed coordinate vertices. Replacing the simplex by such a join changes the common width without separating the thresholds.

Even without equality, each of the $`2^q`$ visible facets needs a distinct list for a relative interior point. For $`h=h_c`$ the binomial theorem gives

```math
 2^q\le\sum_{j=0}^h\binom aj\le 4^h(5/4)^a .
```

For $`a\le3q`$ this forces $`h\ge q\log_2(128/125)/2`$. Together with $`h_d\le a-q`$ it gives a constant ratio for $`t\le q`$. For $`t\gt q`$ use $`h_d\le q+t\lt2t`$. This proves the proposed order on this family, even with arbitrary rows. The uniform average above is counting only.

## Cube and chain comparisons

For an ordinary cube the inverse facet check already gives $`h_d\le2+t`$ by Proposition 5.9. At $`2q`$ rows the [published classification](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/rigidity.md) gives a product of segments and tetrahedra. Each paired marginal costs two rows to set to an endpoint, each singleton one. These are simple lifts. If a paired coordinate occurs no single facet maps onto that endpoint facet, so the three widths are two. Without pairs they are one. The mixed dimension considered there may vary even at zero excess.

For [the two chain lifts](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/optimal.md) at the same `f4d450b968727d3f48567df007f1b3cee700d2ac`, use the whole displayed product as the negative body. The reported fooling set certifies $`a=2N+3s_0=18k^2-10k`$ for either description. For this width check only the displayed descriptions are needed. Every link bound and every unpaired signed bound is still an actual row. Each paired signed bound is a sum of two state slacks. Thus every full inverse facet costs at most two. At a point with just one paired visible coordinate at an endpoint one can take every other signed coordinate zero and all link heights three. Every other visible inequality is strict. One zero state alone never forces this endpoint, since one can move to an interior marginal while keeping that state zero and all link inequalities strict. In fact a single state can vanish with all means zero by supporting the other diagonal. Thus coverage costs two in the coupled description and one in the direct one. The large difference in the mixed-direction statistic produces no flag versus degree gap here. This conclusion does not classify every minimum chain lift.

All these controls can be priced with $`C=Q`$, $`R=2Q`$ and a scaled copy of the stated direct or simplex description on the positive side. This adds $`b=2q`$ for the cube and cross-polytope, or $`b=18k^2-10k`$ for the chains. One pair handles every signed real objective and every tie. No comparison here forces an obstruction after the two visible bodies and both lifts are allowed to change.
