# What any comparable filling must pay

**Candidate for the filling model.** The long boundary argument in [the installation](common.md#why-a-long-boundary-appears-here) used a connected annulus per pair. Here allow a new triangulation, complex, boundary and affine readings. A resource that survives this change is the area needed to span the prescribed boundary in the **ambient** triangulation, together with the variation of filling costs. A linear bound survives arbitrary Minkowski addition on the correlation endpoint. Preserving the entire triangular dictionary without addition gives a quadratic bound.

## Quantifiers and costs

Take a finite, connected, closed triangulated three-manifold $N$ with $`H_2(N;\mathbb F_2)=0`$, with $T$ tetrahedra. Let $K$ be any subcomplex of its two-skeleton and $b$ any fixed binary boundary admitting a filling there. No star bound, short paths, hyperbolicity, cover action or preferred way of making $K$ is required. Let $P$ be the real hull of the incidence vectors of **all** triangle fillings of $b$ in $K$.

* Let $h$ be the least number of tetrahedra incident collectively to every selected triangle of **some** ambient filling $F$ of $b$. A selected triangle must touch at least one chosen tetrahedron. The minimum ranges over $F$ in the whole triangulation. In particular $`h\le A`$, the least ambient triangle count. One may also use an upper bound from any given ambient witness in the estimates below.
* Fix any strictly positive reference weights on $K$ with minimum $w$. Let $`\Delta`$ be the maximum minus the minimum total weight on all fillings. Unit weights mean ordinary triangle counts. Equal area gives $`\Delta=0`$ for that choice. These reference weights need not be the later exposing prices.
* Set $`g=\max(0,h-1)+\lfloor\Delta/w\rfloor`$. Fix **any** nonempty face of $P$, including $P$ itself, and any real affine map of that face. Neither may depend on the input direction. Call the image $R$. The results permit arbitrary fibers and fractional images.

These are necessary conditions. They do not require finding a smallest ambient witness or a favorable set of reference weights.

| Requirement on this single $R$ | Necessary bound |
|---|---|
| $`R=C_a+Q`$, arbitrary nonempty polytope $Q$ | $`g+\log_2(T+1)\ge a`$ |
| $R$ is exactly the graph reading hull on $G=(V,E)$ | $`g\ge \lvert V\rvert-\alpha(G)`$, where $`\alpha`$ is independence number |
| $`R=C_a`$ | $`g\ge a-1`$ |
| $R$ is the complete perfect matching polytope on even $a$ | $`g\ge\log_2((a-1)!!)-\lfloor a/4\rfloor`$ |

The first line also holds with unit error on the integer price box of radius $`15\cdot4^a`$ for the support difference. The last three lines ask for exact hulls. For the triangular dictionary each row contains the square of a path on $2a-1$ vertices. Partition into consecutive triples and possibly one smaller block. Thus $`\alpha(G)\le a\lceil(2a-1)/3\rceil`$. At equal area we get

```math
A\ \ge\ h\ \ge\ 1+a\left(2a-1-\left\lceil(2a-1)/3\right\rceil\right).
```

This has the same order as the explicit disk in [the construction](common.md). A prescribed boundary bounding a single ambient triangle cannot support such a balanced model, even if that triangle is forbidden in $K$. Counting boundary edges alone would need a further area comparison. In dimension $D=a(a+1)/2$ the full reading bound is of order $D$ and the arbitrary-summand bound forces $`g=\Omega(\sqrt D)`$ for polynomial $T$. This measures geometry, with no asserted gate or inequality lower bound.

## A union of affine images of cubes

Fix $F$ and the $h$ tetrahedra. Extend any allowed filling $f$ by zero on forbidden triangles. The difference $`f\oplus F`$ is a two-cycle and therefore the boundary of a three-chain $s$. Treat $s$ as one potential bit per tetrahedron. For each triangle $t$ with incident tetrahedra $i,j$,

```math
 f_t=F_t\oplus s_i\oplus s_j .
```

Conversely these equations and zero on every forbidden triangle suffice. Complementing all potential bits does not change the filling. When $`h\gt0`$ normalize the first chosen bit to zero and separate the fillings by the other chosen bits. When $h=0$ make one class. There are at most $`2^{\max(0,h-1)}`$ classes.

In a nonempty class, a forbidden triangle outside $F$ enforces equality of its two potentials. A forbidden triangle in $F$ has a fixed end and pins the other end. After the equalities and pins, all remaining components of equal potentials are free and independent. On allowed triangles the entries are now constants, unaries (possibly complemented), and XORs of two different free components. **Every two-variable term is uncomplemented**, since every triangle of $F$ touches a chosen tetrahedron. This is why an ambient witness, even one using forbidden triangles, works.

Make a graph of just the two-variable contacts. Let $r$ be the number of edges of a spanning forest, counting one edge at each forest step regardless of parallel triangles. Two-color the forest. Compare the cost of this coloring and its global complement on the free bits with that of the two constant colorings. All constants and unaries cancel in the difference of sums. Each crossing contact contributes twice its positive weight and all other contacts contribute zero. Thus

```math
2rw \le 2\sum_{\text{crossing }t} w_t\le 2\Delta .
```

Fix all but one free bit in each connected component of the contact graph, using $r$ bits. Each remaining triangle now depends on at most one free bit, so the class splits into at most $`2^r`$ affine images of binary cubes. Taking convex hulls gives at most $`2^g`$ zonotopes (affine images of real cubes) with at most $T$ generators each, whose union has convex hull $P$. Each class describes assignments simultaneously, independently of scores. At a later exposing direction only the best classes contribute, and in each such cube the tied set is a face, again a cube. This proves the same assertion for $R$.

The cut equation is classical. The deductions here use a small set hitting an *external* filling, compare complementary costs and retain all ties through the subsequent arbitrary face and image. Loss of strict positivity matters. If every interaction could have zero weight, an arbitrary number of contacts could cross without contributing to the spread. Allowing a different boundary or a different face per price also loses the common union.

## Arbitrary cancellation on the correlation endpoint

Along an affine line of prices, one affine cube with at most $T$ generators gives an affine baseline plus at most $T$ positive parts of affine functions. It is the upper envelope of at most $T+1$ lines on that parameter interval. Indeed each nonconstant affine test changes sign at most once, and each resulting linear piece extends to a global supporting line. Constant ties need no additional piece. The maximum over the fixed list of cubes is therefore the maximum of at most $`2^g(T+1)`$ lines. This also permits a fixed affine intercept in the score on each filling, affine in its incidence vector.

Write $`Y=\sum_{i=0}^{a-1}2^i x_i`$ on the correlation assignments. Use the direction $u(t)$ given by expanding $`5(2tY-Y^2)`$ into singles and unordered products. For integers $j$ from zero through $`2^a-1`$ the support value is $`5j^2`$ at $t=j$. At $t=j+1/2$ between two consecutive integers both corresponding words tie and the support is $`5(j^2+j)`$. This is below the endpoint average by $5/2$. These directions have integer coefficients (including at half steps) of magnitude at most $`15\cdot4^a`$.

Adding any convex function of $t$, in particular $`h_Q(u(t))`$, can only increase the midpoint gap. If the positive answer minus that convex term approximates $`h_{C_a}`$ within one at these probes, its midpoint gap is still at least $1/2$. One line in the positive envelope cannot attain at two distinct sampled integers. Otherwise the convex envelope is that line on their entire interval, contradicting a consecutive midpoint test. Even allowing tied lines, at least $`2^a`$ are necessary. This proves the first bound. For finite error $e$ on all real prices use scale greater than $4e$ instead of five.

This is the prior [one-dimensional parabolic test](https://github.com/amcnamara/research-complexity/blob/bb5e533ce46c6439ec5c783fd82d2e5d04d83891/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) with consecutive midpoint probes. The new cost here is the number and size of affine cubes forced by a filling. In particular a common addition cannot invalidate the bound on a *positive filling representation*. The price-dependent positive repricing in [the installation](common.md#prices) is unnecessary for this test. It is the fixed affine image of the face that matters.

## Exact tests without addition

The projected cube pieces are centrally symmetric and contained in the target hull. Every target vertex belongs to at least one piece by extremality. If a centrally symmetric set contained in a simplex reaches a vertex, its center has barycentric weight at least $1/2$ there, by reflection. Hence it reaches at most two vertices.

For each edge $uv$ of $G$, the coordinate triple $`(x_u,x_v,x_u\oplus x_v)`$ has four affinely independent states. The corresponding projection of one piece reaches at most two of them. Among the target assignments reached by this piece call a bit varying if both values occur. Whenever a varying bit has a neighbor, its value determines that neighbor. Otherwise three states occur on their edge. A maximal independent subset of the varying vertices consequently determines the assignment. There are at most $`2^{\alpha(G)}`$ assignments in a piece. The $`2^{\lvert V\rvert}`$ assignments are all vertices by their binary singles. This proves the second line and, by taking a complete graph and using the linear product conversion, the third.

For matching, the incident entries at each label project into the simplex of neighbor choices. The union of the matchings attained in one piece has maximum degree two. Its paths have at most one perfect matching each, its odd cycles have none, and its even cycles have two and use at least four vertices. Thus a piece reaches at most $`2^{\lfloor a/4\rfloor}`$ of the $(a-1)!!$ matchings, proving the last line. The control forces order $`a\log a`$ even though matching is tractable. Consequently a large geometric cost cannot itself certify computational hardness.

For an arbitrary addition, symmetry of a piece no longer gives the claimed local simplex constraint. For example, the sum of a triangle and its negative is centrally symmetric and contains the entire triangle translated by any point of the negative triangle. The first line instead counts distinct exposed lines in the actual sum.

## Positive minima without a spread hypothesis

A complementary statement uses a narrower observation rule. Suppose **all and only** the minimum-weight fillings under one strictly positive score are the points used for the observation, before taking convex hull. No bound on $`\Delta`$ is needed. Assume the affine image of their hull is $`C_a`$. With $`k=\max(0,h-1)`$ we have

```math
(3/2)^a\le 2^k(T^2+2T+1).
```

If every winning binary filling itself maps to a correlation word, then $`2^a\le 2^k(T+1)`$. If moreover each output singleton is one triangle or its complement, $T+1$ in this last bound can be replaced by $2a+1$.

Indeed keep the first $k$ pins but omit the forest step. Work in one class containing global minima. Take two minimizing potential sets of free components, recording ones as membership. Intersection and union preserve feasibility. Unaries give the same sum before and after this operation. Every two-variable XOR decreases the sum by two if the ends are oppositely separated by the sets and leaves it unchanged otherwise. No decrease is possible by minimality, so strict positivity excludes every opposite separation. Therefore the minimum sets are closed under intersection and union. Each contact has a common weak order between its endpoint bits on all minima, making its XOR a signed difference there. Thus all filling entries are affine on this family.

A nonempty such finite family is exactly the sets obeying the common pins and implications between bits. For each potentially present bit intersect all sets containing it. These least sets and the common intersection generate every implication-respecting set by union. The unit box with the same implications as inequalities is their convex hull, by thresholding at all levels between zero and one. This costs at most $`T^2+2T`$ inequalities per class. Taking the hull over classes adds one nonnegative scale per class summing to one, with each box scaled by that variable. Zero scale forces the entire corresponding vector to zero. The affine constants are scaled too. [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives the displayed bound.

For binary outputs choose a smallest-by-inclusion potential set per attained word in a class. For any two sets, their two output vectors sum to the sum for their intersection and union by affineness. The sum of two correlation words determines the unordered pair. Singles identify the differing positions, and pair products with a fixed differing position tell which other bits occur with its one. Thus the intersection has one original label, forcing containment by minimality. The chosen sets form a chain of length at most $T+1$. A single triangle changes at most twice on a chain, since each of its two potentials changes at most once. Counting changes across the $a$ singles gives the last assertion. Arbitrary fractional output on the intersection would invalidate that chain argument.

## Boundary of the claim

No assumption says that every pair of small lifts, or every circuit for a support difference, must yield the stated family of fillings at small $h$, small normalized spread and controlled $T$. A count of marked loops does not supply such a transfer. A measurement of the installed dictionary does not compel a scalar computation to reconstruct it. Even at zero spread a connected sheet can have very many triangles, and a short boundary need not have a known short ambient spanning chain.

[Classes.lean](Classes.lean) checks the two-state determination and separation steps, binary crossing identity and integer arithmetic for the spread and midpoint gaps. It does not check the PL representation, ambient cut identity, real polyhedral arguments or the counting conclusions. See [replay and comparisons](result.md) for scope and sources.
