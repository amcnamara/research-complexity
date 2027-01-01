# Counting pairs of triples across a common price face

Independent CHECK for [faces](../../../../../../OBLIGATIONS.md) of [DENSE, packing](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/packing.md) at `20f8ae21b027cb5bf68c565b9d1777a9215ffd75`.

## Separate verdicts

**Both statements are confirmed with a repair.** The first line of the pinned equation (6) is false in general. The [pinned Lean normalization](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/Packing.lean) takes that line as a hypothesis. Doubling the fixed background for the actual mixed comparison laws recovers the needed inequality. This changes a test in the proof and requires no further assumption on the body.

Work in the $`p=\binom N2`$ pair coordinates. Prices are expectations of the three-edge indicators $`t_e`$ under arbitrary probability laws on triples. For each vertex of the given nonempty polytope $R$, its closed cell consists of the prices in this hull at which it maximizes the linear reading. A new price is a nonpure vertex of such a closed cell. Use real lift inequalities, free equations and the full contact count $H$. For one labeling by constants or signed bits and one common winner, count signed patterns on three different bits up to simultaneous reversal. Each pattern may use its own law with positive mass on the pattern and all remaining mass on triples always mixed. Maximize over labelings and winners, with ties and copies allowed.

Assume $`\mathrm{xc}(R),H(R)\le C N^2\log N`$ for fixed $C$. Write $`t=\sqrt{\ln N}`$ and $`E=\exp(t)`$. For all sufficiently large $N$ the following hold.

1. **Lists.** At least $`N^4/(2304 E^{124})`$ unordered pairs of distinct triples are needed if every new price has all the edges of both members of some listed pair positive. The two triples need only be present in the graph of positive coordinates.
2. **Directions.** For at least $`N^4/(2304 E^{124})`$ distinct unordered pairs, their direction set admits no cover by $`\lfloor\exp(E)\rfloor`$ linear spaces each of ambient codimension at least $`\lceil N^2/E\rceil`$. Count a direction when **the same edge** wins at a new price with a representation giving both triples positive mass, has opposite strict readings on them, and wins at some price with positive pairwise distinct coordinates. The second price may differ from the first.

Neither result assumes a bound on the support size. In the second statement the new price may lie off the segment between the two pure prices.

**Independence.** Before the single pin I froze tests for incidental triangles, unequal representations, order-only comparisons, extremality under projection, reuse of one physical edge and aggregation of pair-dependent covers. I disclosed all 21 earlier reviews, including the original-cell theorem, signed placements, the parity trade, contacts and rank costs. This was a fresh test with prior exposure. I used the exact pinned files. Among the 47 digests, `check.py` and `order.md` changed at the later checkout `814157292`. The paragraphs defining the fixed triple prices and contacts and all proof files used below were unchanged. The verdict starts at the stipulated triple family and uses no reduction to it.

## The failed estimate

For a nonnegative mass vector $`\lambda`$ let $`W(\lambda)=\sum_e\lambda_e t_e`$, $h$ be the support function of $R$, and $`h[\lambda]=\sum_e\lambda_e h(t_e)`$. Mass is the sum of price coordinates divided by three. All tests can therefore be normalized. Identify unit masses with their triples in sums. In the [pinned section 2](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/packing.md#2-a-fixed-divisor-for-each-remaining-block) put

```math
 r_q(v)=q\cdot W(J+v)-h[J]-\phi(t_v),\qquad
 \delta_J=h[J]-q\cdot W(J)\ge0 .
```

Here $J$ is the fixed background, $`t_0`$ denotes the starting triple, and $`\phi`$ is the subtracted linear reading. Below $M$ bounds the residual pure heights on the remaining labels and $`D_*`$ is the greatest cumulative saving from an initial part of the chain of parity trades. For a winner $q$ at $`W(J+t_0+\mu)`$ one gets

```math
 r_q(t_0)+\mathbb E_\mu r_q
  = h(W(J+t_0+\mu))-h[J]-\phi(W(t_0+\mu))-\delta_J .
```

Equation (5) gives the desired lower bound **minus** $`\delta_J`$. The assertion for arbitrary laws already fails when the unit law is concentrated at $`t_0`$. This makes the sum at most $`2(M-D_*)`$ by (4), strictly below $`-2M-D_*`$ when $`D_*\gt4M`$.

### A losing background even for the mixed laws

Here is a counterexample to that proof step in the pure-cell regime. Use three banks and give height one to a matching of triples, zero to every other triple. Write $`h_e`$ for the prescribed heights. Realize them by the inequalities $`q\cdot t_e\le h_e`$ cut by a sufficiently large box. Each individual bound is attained by adjusting its three edges and making the others sufficiently negative. Before the box, the support at each price is the minimal decomposition cost by linear duality. The feasible region is pointed since all triple indicators span pair space for $`N\ge5`$. Indeed subtracting two triangle equations with two common labels makes the differences of corresponding edge entries sum to zero in every pair, hence vanish, then a constant array annihilating triples is zero. The box can contain all vertices and zero, preserving all these support values. Equality of the optimum with the decomposition cost implies that every winner achieves every pure height in an optimal decomposition by nonnegativity of the deficits. Thus the closed cells have only pure vertices.

Use $`L\gt4`$ disjoint boxes with two labels $`a_i,b_i`$ in each bank. In box $i$ give height one only to $`(a_i,b_i,b_i)`$, called its spike. The three tuple positions refer to distinct banks. The other spike is the reserved old all-one triple $`t_1`$. Start at a disjoint old all-zero triple $`t_0`$. In each box enter through $`(a_i,a_i,a_i)`$ and exit through $`(b_i,b_i,b_i)`$. The connector into each box has discrepancy zero and each box has discrepancy one. These boxes are valid greedy choices since disjoint spikes in an octahedron must be opposite corners, which cancel. After removal $`M=1`$ and $`\phi=0`$ using $`t_0`$ as reference. Thus $`D_*=h[J]=L`$.

Full parity conversion of $`J+t_0`$ gives a decomposition of cost zero since every spike in the chain is a fixed even atom. Every mixed comparison law below uses only old triples of height zero, since $`t_1`$ is monochromatic. Hence zero is a winner of the single-copy test, and both residuals are $`-L`$. This disproves the claimed bound for that winner even on the comparison laws. This example concerns the intermediate lemma only. The two asymptotic cost hypotheses are unnecessary there.

## Repair of the common table

Here and below the same argument applies to a tripartite restriction of a projected edge body. Use $B$ complete tripartite blocks of size $k$ per side. Assume their physical edges are disjoint and every triangle in their union belongs to a block. Any restriction obtained by setting other coordinates to zero is a face of the price hull, by nonnegativity. Its cells are faces of the original cells.

Suppose the cells on the restriction have only pure vertices. For any price in a cell, decompose into pure vertices of that cell. Its winner attains all their heights. Thus $`h(W)=\min_{W(\lambda)=W}h[\lambda]`$ over nonnegative decompositions, by subadditivity and homogeneity. Every decomposition is supported on block triangles and recovers each block's price separately by restricting to its edges. Consequently

```math
 h\left(\sum_i W_i\right)=\sum_i h(W_i)
```

for arbitrary nonnegative prices from the separate blocks. A single winner on the sum wins at every summand. This holds even when physical labels are shared.

### Chain and residuals within a block

For completeness, the following checks specify the use of [the earlier cell argument](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#2-a-discrepancy-on-eight-triples).

* On a two-by-two-by-two box the four even corners and four odd corners have identical total price. The discrepancy is the even height sum minus the odd one. Repeated coordinates give zero with multiplicity. After subtracting the discrepancy against a fixed reference, the remaining pure height is a sum of pair functions by expansion, giving $`\phi`$. The residual on the current banks is bounded in absolute value by their largest absolute discrepancy $M$.
* Take $`L=131072`$. Greedily remove $L$ maximizing boxes, orienting each for positive discrepancy $`M_i`$, or stop at zero. Check for zero once more after removal. For large $k$, at least $`k/2`$ labels per side remain even after reserving two triples. At zero, the remaining heights are linear. Every decomposition of a positive average over the remaining triples stays there by edge support. Pure interpolation then forces each winner to attain every one of these heights.
* Otherwise $`M_i\ge M\gt0`$. Each step has an existing input, an opposite tuple of fresh labels and three other even atoms added to $J$. Conversion to the four odd corners permits any odd output as next input. Alternate connectors and the selected boxes, starting at $`t_0`$. A connector uses the next even input as opposite tuple and output. Write $`d_i`$ for the signed step drops and $`D_*`$ for the largest prefix sum including the empty prefix.
* To check the gain, order the boxes uniformly and choose each even input and odd output independently uniformly in its parity class. For a connector between boxes, mixed terms have unchanged means from uniform full corners since all two-coordinate marginals agree. Endpoint means cost $`(M_i+M_j)/8`$ for boxes $i,j$. The full-corner discrepancies cancel in expectation by reversal of the order. Each box is incident at most twice. The initial connector loses at most the gain of its destination box since $`t_0`$ was available when that box was chosen. Therefore some order and choices have $`D_*\ge(3/4-1/L)\sum_i M_i\ge(3L/4-1)M`$.

For any $q$, pure bounds and conversion of the best prefix on $`J+t_0`$ give $`r_q(v)\le M`$ on the remaining triples and $`r_q(t_0)\le M-D_*`$.

### Two copies of the background

Color the old labels with $`t_0`$ all zero and a disjoint $`t_1`$ all one. Take **only** a unit law $`\mu`$ on mixed old triples. Use the actual price

```math
                         W(2J+t_0+\mu). \qquad (A)
```

In any decomposition peel steps in reverse. After later steps are peeled, all edges incident to a fresh label are within that step's box. Thus the atoms using fresh labels are among its seven noninput corners. If the all-fresh corner has mass $`z_i`$, each two-fresh corner has mass $`2-z_i`$ from the corresponding fresh pair. Each one-fresh corner has mass $`z_i`$ from a fresh-to-old pair. Replace the seven corners by two copies of the three fixed atoms plus $`z_i`$ units of input. The price is preserved and the change in cost is $`z_i d_i`$. Set the two fixed copies aside. For successive steps the mass just inserted is part of the preceding odd output, so $`z_{i+1}\le z_i`$, including when the output shares two input labels.

The local bound is now two. The **restored** decomposition at the end has price $`W(t_0+\mu)`$ and at least $`z_1`$ units of $`t_0`$. Every decomposition of this price has monochromatic mass exactly one. It equals total mass minus half the edge mass across the chosen cut, since mixed triples cross twice. This proves $`z_1\le1`$. Writing $`P_j=\sum_{i\le j}d_i`$ and adding a terminal zero gives

```math
      \sum_i z_i d_i=\sum_j (z_j-z_{j+1})P_j\le D_* .
```

The restored cost is at least $`\phi(W(t_0+\mu))-2M`$. Adding back the fixed costs and undoing the changes proves

```math
 h(W(2J+t_0+\mu))\ge 2h[J]+\phi(W(t_0+\mu))-2M-D_* .
```

Here interpolation is used for (A). For **every** winner of (A), subtracting the first two terms on the right now gives exactly the sum of the two residuals. The individual upper bounds therefore imply

```math
 \begin{aligned}
 r_q(t_0)+\mathbb E_\mu r_q&\ge-2M-D_*,\\[0pt]
 \mathbb E_\mu r_q&\ge-3M,\qquad
 \mathbb E_\mu |r_q|\le 5M,\qquad
 D_*\le M-r_q(t_0)\le D_*+4M .
 \end{aligned} \qquad (B)
```

The absolute bound uses $`|r_q|\le2M-r_q`$. The mixed-law requirement is essential to this repair. There is no restriction on arbitrary laws in the statements under review.

### One charge for all blocks

If at least half of the blocks stopped at zero, the support identity gives one simultaneous winner on at least $`B(k/2)^3/2`$ distinct pure triples. Assigning a distinct positive free bit to each physical label counts all of them in $H$.

Otherwise in each positive block keep $`n=\lfloor k/2\rfloor`$ further labels per side. Index columns by independent binary colorings of these **occurrences** across blocks. Shared labels may have different colors in separate laws because these colors only index the tests. Rows are the test triples in their respective blocks. In each block and column form a list per row.

* For a mixed row include itself.
* For an all-one row include the six nonendpoint corners between it and $`t_0`$.
* For an all-zero row use the six nonendpoint corners to $`t_1`$ and the six from $`t_1`$ to $`t_0`$.

Pad to twelve by a mixed corner of the reserved tuples. The uniform law on the concatenation is mixed. For each column $x$ take a simultaneous winner $`q_x`$ of (A) across the blocks by additivity. The table entry for row $v$ in its own block is

```math
                           S(v,x)=\frac{M-r_{q_x}(v)}{D_*}.
```

Each row is a fixed nonnegative affine reading of the same body since the divisor depends only on the block. With $a$ lift inequalities choose one preimage for each column. Linear duality expresses each reading as a nonnegative combination of the same slacks plus a nonnegative constant. The minimum is attained because the image is a polytope. Equation residuals vanish and unbounded fibers cause no loss. This gives at most $`a+1`$ nonnegative products for the whole table.

For monochromatic rows the absolute difference between the residual at the row and at $`t_0`$ is bounded by the sum of absolute residuals on the list. This follows by alternating the eight corners for a pair reading with a constant term, twice for an all-zero row. For a mixed row its own residual occurs. By (B) the mean absolute error from the monochromatic indicator in each block and column is at most $`(4M+12\cdot5M)/D_*\lt1/1024`$.

I checked [the rectangle argument](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#6-why-mean-error-suffices) on this combined index set. With $V$ entries and mean error at most $`\epsilon=1/1024`$, the ones occupy a quarter of the entries. Discard products putting more than $`1/64`$ of their mass on mixed entries. The remaining mass is at least $`(1/4-65\epsilon)V`$. For each retained product, normalized row and column distributions are independent. Rows with mixed probability at most $`1/16`$ carry at least three quarters of the row mass. On their $l$ used color variables take a spanning forest of the graph of pairs in these rows. Its $d$ edges satisfy $`d\ge 2l/3`$, since each component has at least three variables. Each edge disagrees with probability at most $`1/16`$. At least half the column mass has at most $`d/8`$ disagreements.

Under uniform columns the disagreement bits are independent fair bits, by adjoining one root color per component. The uniform fraction with at most $`d/8`$ disagreements is at most $`(2^{1/8}\cdot3/4)^d\le(7/8)^d`$ by the moment of two to the negative disagreement count. There are at most $`l^3`$ such rows, even across blocks. Thus a rectangle of size at most an absolute constant times the column count carries at least $`3/8`$ of the product mass. On the union of these rectangles compare to the indicator once. The union contains at least $`(3/8)(1/4-65\epsilon)V`$ table mass and has area at least that amount minus $`\epsilon V`$, more than $`V/16`$. The number of products is therefore at least a constant times the total row count. In either case,

```math
             \max\{1+\mathrm{xc}(R),H(R)\}\ge c B k^3              \qquad (C)
```

for an absolute $`c\gt0`$ and all large $k$. This argument charges overlapping uses of slacks just once.

## Counting after arbitrary marked pairs are removed

Use three banks of $u$ labels, $`N/E^5\le u\le N/3`$. The following estimates use the original $N$ in the cost cap, including after projection. Put $`F=E^8`$, $`k=\lceil F E^{16}\rceil`$, $`d=\lfloor u/(3k)\rfloor`$. For large $N$, $`d\ge u/(6k)`$.

The elementary progression construction gives a set $`A\subseteq[1,d]`$ of size at least $`d/F`$ without proper three-term arithmetic progressions. Take $`l=\lfloor\sqrt{\ln d}\rfloor`$, $`b=\lfloor d^{1/l}/2\rfloor`$, digits below $b$ in base $`2b`$. A common squared norm class has size at least $`b^l/(1+lb^2)`$. No carries occur in a sum of two words and distinct vectors on the same sphere have a midpoint of smaller norm. Add one to the encoded integers. The count follows since $`b\ge d^{1/l}/4`$ and $`1+lb^2\le2l\exp(4\sqrt{\ln d})`$ eventually, so the loss is at most $`\exp(8\sqrt{\ln d})\le F`$.

On $`3d`$ positions per bank use triangles $`(x,x+a,x+2a)`$ with $`1\le x\le d`$, $`a\in A`$. Any two coordinates determine the triangle. Any triangle in the edge union has both successive differences and half the long difference in $A$, so all three agree. Replacing each position by $k$ labels gives $`B=d|A|`$ edge-disjoint blocks and no other triangles. Unused labels are isolated. Each pair has at most $k$ completions. The size bounds are

```math
        u^2\le36 Bk^2F,\qquad Bk^3\ge N^2 E^6/36 .              \qquad (D)
```

Mark $T$ distinct pairs covering every new cell vertex in the tripartite price domain by positive edges. Permute labels independently in the three banks. For each pair of distinct triples hold back **one bank where they differ**. Given the other two banks, each triple has at most $k$ completions. The two held-back images are an ordered pair without replacement, so the survival probability is at most $`k^2/(u(u-1))\le2k^2/u^2`$. This includes two shared labels.

For each surviving mark delete one block containing its first triangle in a fixed ordering. Each triangle belongs to just one block. Deletion creates no new triangles. The remaining price face can have no new cell vertex since that vertex would also be a vertex before restriction, with a surviving mark on its positive edges. This argument does not infer the availability of any marked atom in a representation.

By (C) and (D), fewer than half the blocks can remain at any placement for all sufficiently large $N$, since $`E^6/\log N\to\infty`$. Thus at least half as many marks as blocks must survive, allowing repeated deletion of a block. Averaging gives $`B u^2\le4T k^2`$. Using $`k\le2 F E^{16}`$,

```math
       N^4\le u^4 E^{20}\le144 T k^4 F E^{20}
           \le2304 T F^5 E^{84}=2304 T E^{124}.                \qquad (E)
```

For the first verdict take $`u=\lfloor N/3\rfloor`$. Marks that do not cross the banks cannot cover a vertex on this face. The rest satisfy the argument just given.

## From the conditioned cells to physical directions

Call a pair covered if its direction set admits the proposed cover. Fix one such cover for **each** covered pair before choosing any labels. Use

```math
 u=\lfloor N/E^4\rfloor,\quad m=3u,\quad
 M_0=\lceil N^6\exp(E)\rceil,\quad
 L_0=\lceil2m\ln(64 M_0 N^3)\rceil,\quad D=\lceil N^2/E\rceil .
```

There are at most $`M_0`$ spaces in total. Eventually $`u\ge N/E^5`$ and $`\ln(64 M_0 N^3)\le \ln128+9\ln N+E\le 2E`$. Hence $`L_0\le4mE+1`$, $`L_0 E^3\le13N`$ and $`2NL_0+1\le D`$. Also $`N/(2m)\ge E^4/6`$ dominates $`\log N`$.

### One placement for every cover

I checked [the simultaneous argument](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/fiber.md#2-a-placement-that-also-meets-the-frequency-constraints) at these parameters. Assign each physical label independently uniformly to a signed basis vector $`X_i=\pm e_a`$ on $m$ bits. The chance that any sign misses either half of the labels is at most $`4m\exp(-\lfloor N/2\rfloor/(2m))=o(1)`$. This ensures two copies per sign on success.

A direction vanishing on every tight triple then has entries $`X_i^\top S X_j-g/2`$ for a symmetric matrix $S$ with diagonal $`-3g/2`$. Indeed opposite pairs have one common value $g$ by summing the two tight equations using another disjoint pair and reversing roles. Overlapping pairs can be compared via a third block. Two identical copies have value $`-2g`$ by adjoining an opposite. Between different bits the entry shifted by $`g/2`$ changes sign on replacing one endpoint by an opposite. This proves the [copy identity](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/erasure.md#3-a-small-space-of-invisible-changes) used here.

In the annihilator of each candidate space keep equations whose coefficients sum to zero, losing at most one dimension. Last pivots in lexicographic order of $`(i,j)`$, $`i\gt j`$, number at least $`2NL_0`$. At least $`L_0`$ first indices have at least $`L_0`$ pivots each by counting. Select these rows and pivots in advance. The constant shift vanishes. For one selected row the equations on matrices are

```math
 X_i^\top S Y_j+C_j(S)=0,\qquad
 Y_j=X_j+\sum_{a\lt j}c_{ja}X_a ,
```

where $`C_j`$ uses labels preceding $i$. At codimension $r$ of the growing span of the $`Y_j`$, at least $r$ coordinate vectors are outside. At least one sign of each stays outside after the already exposed translation. Thus the expected final codimension $`d_i`$ is at most $`m\rho^{L_0}`$, where $`\rho=1-1/(2m)`$.

My check retains incomplete spans. Before drawing $`X_i`$, the remaining matrix space has dimension $f$. In the common kernel of the $`2m`$ possible equation maps, subtracting opposite maps shows every row of $S$ annihilates the span of the $`Y_j`$. Common nullity is at most $`m d_i`$. The stacked map has rank at least $`f-m d_i`$, bounded above by the sum of the ranks of the individual maps. Thus conditional mean remaining dimension is at most $`\rho f+d_i/2`$. Starting from dimension at most $`m^2`$, iterate without conditioning on future success. The sum of the expected residual dimensions bounds the probability of any nonzero survivor among the listed spaces by

```math
            M_0(m^2+L_0m/2)\rho^{L_0}
          \le \frac{m^2+L_0m/2}{64N^3}\lt 1/4 .
```

This uses $`\rho^{L_0}\le 1/(64 M_0 N^3)`$ and $`L_0,m\le N`$. With the sign bound this gives a placement where the annihilator of the entire tight list meets **every** proposed space only at zero. This uses no restriction on a factorization. The [earlier formal check of conditional averages](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-excess/Signed.lean) checks the rank and iteration steps for a single space.

### A direct exposing functional

Split the $m$ bits into three banks of $u$ and absorb their fixed orientations into the signs. Call a triple aligned if it uses one bit in each bank with all three relative signs equal. The price hull on tight and aligned triples is an exposed face. A direct edge score proving this is as follows.

| Endpoints | Weight |
| --- | --- |
| Opposite copies of one bit | $-2$ |
| Same sign of one bit | $4$ |
| Different bits of one bank | $1$ |
| Different banks, same sign | $0$ |
| Different banks, opposite signs | $2$ |

An opposite pair has weights to any third label summing to two. Without an opposite pair every edge has nonnegative weight, and three zeros require alignment. Thus minimizing this score exposes exactly the claimed face.

On this face sum physical cross-bank edge entries with sign products into their corresponding bit pairs. Tight atoms project to zero and aligned atoms to their ordinary bit-triple prices. Write $`a(y)`$ for the projected edge sum divided by three and $`\pi y`$ for the projection normalized by $`a(y)`$ when positive. Every representation has this aligned mass.

### A global vertex and the same winning edge

Take a generic positive law $`\mu`$ on the full tight list. The winning face $G$ agrees on all tight readings, by avoiding proper tie hyperplanes for vertex pairs with different readings. Moreover each physical pair is in at least two tight triples. At most one of these contains a second specified pair. Thus the law can simultaneously have all pair coordinates positive and pairwise distinct.

Project $G$ to the edges on one positive representative per bit, obtaining $Q$. One free face equation and projection give $`\mathrm{xc}(Q)\le\mathrm{xc}(R)`$. For any common contacts of $Q$ substitute the new labels into the old bits, retain one preimage of the common winner in $G$, and mix each law separately at small positive weight into $`\mu`$. The old tight list remains tight. All vertices outside $G$ have strict initial deficits. Therefore $`H(Q)\le H(R)`$. By the copy identity, differences of points of $G$ agree on all aligned representatives of each bit triple. At a physical price $y$ in the exposed face their comparison is exactly the comparison at $`\pi y`$ times $`a(y)`$ when this mass is positive.

Take **any** new vertex $b$ of a tripartite cell of $Q$. Choose a vertex $q$ of $G$ over its defining winning vertex, possible since the preimage of that vertex is a face. Intersect the global cell of $q$ with the exposed price face. Each vertex of this intersection is a global cell vertex. Mix the representative price of $b$ into $`\mu`$ at sufficiently small positive weight, so $q$ still wins. Decompose the mixture in vertices of the intersection. Project and normalize, multiplying coefficients by aligned masses and discarding zero weights. All resulting prices lie in the defining cell of $b$ by comparisons in $G$. Extremality forces each positively weighted projection to equal $b$. Pick one such vertex $y$. It is new since a pure price with positive aligned mass projects to a pure price.

Let $`G'`$ be the subface of $G$ winning at the representative reading of $b$. All of it wins at $y$ by comparison to $q$. Mix a sufficiently small positive amount of $y$ into $`\mu`$. This exposes precisely $`G'`$ in $R$, preserving positivity and all strict coordinate orders of $`\mu`$.

Fix any representation of $y$. It uses at least two different aligned bit triples. If every pair of winners in $`G'`$ agreed on every supported aligned reading, move a small projected mass between two distinct supported bit triples in either direction. The winners would stay tied and all other vertices of $G$ would keep strict deficits. The two different prices would belong to the same conditioned cell with midpoint $b$, impossible. Hence a supported reading varies, and by connectivity of the vertex graph of $`G'`$ some actual edge of $R$ in that face changes the reading. Its average change at $y$ is zero, its tight readings vanish and it changes on at least one supported atom. Thus there are two positive-mass atoms of opposite strict signs, necessarily projecting to distinct triples. This verifies the [local crossing argument](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/local.md#3-an-actual-crossing-edge-with-both-contacts) without a sparsity assumption.

That physical pair must fail its cover test because the edge direction is nonzero in the tight annihilator and has **both** required contacts. Its projected pair marks $b$ by actual positive masses. Mark one such projected pair for each new tripartite vertex of $Q$. Under the single placement and orientations, any physical pair used has only one projected pair. Applying (E) to the distinct marks proves the second verdict.

## Verification and boundaries

[Background controls](background.py) use heights scaled by four. With six boxes, all 64 test colorings and 17,296 physical triples per coloring were checked. At the zero winner the original normalization predicts more than one on all 384 mixed entries. The doubled test has explicit winning arrays and matching upper certificates by conversion. All 512 rows have absolute error $`M/D_*`$ there. A separate calculation checks all 262,144 step gains at full length, giving prefix gain 524,288. The finite array test uses a short chain. The proof above covers arbitrary heights and length.

[Support and direction controls](controls.py) check the frozen adverse cases.

* Triangles $`\{0,1,3\},\{0,2,4\},\{1,2,5\}`$ have union containing $`\{0,1,2\}`$. The private apex edges force every atom in the uniform price, leaving no mass for $`\{0,1,2\}`$. Extra disjoint triples extend this example to arbitrary length. To see a new vertex, take the body spanned convexly by one coordinate unit per private edge, one per atom. On the price face exposing these atoms, the equal-weight price is the unique tie of all named coordinates and a vertex of each winner cell. The face is obtained by zeroing outside edges, then maximizing the sum of the named coordinates. The test uses lengths 3, 4, 8 and 35. Every switching edge here compares two coordinates, so none can win at a strictly ordered price.
* The six-label parity trade gives disjoint representations of one price, with all eight atoms possible together after averaging. On three banks of size 24 the progression-free example checks all 9,120 ordered pairs of distinct surviving triangles in seven equality types. Introducing a progression gives 32 unintended triangles.
* On nine bits with two copies of each sign, distinct powers of two on the 1,188 tight atoms order all 630 physical pairs strictly. Adding any one triple to twice this unnormalized law preserves the order. A body whose winner depends only on the strict order therefore has a common winner for all 336 signed patterns. The same reasoning gives cubic contacts as the number of bits grows, defeating that proposed counterexample.
* For a positive control use three arrays indexed by a position in each bank. Each reads the sign product between the first two banks at its own position, zero elsewhere. At the mean of three disjoint aligned atoms at these positions, their readings tie. Each individual price gives a different unit reading vector. The supporting price triangle is a face by edge support, so this tie is a new vertex, off each two-atom segment. Adding the mean at sufficiently small weight to the tight price retains the tie and gives strictly ordered positive coordinates. The latter mixture lies between two other prices with the same tie, so it is not a cell vertex.

**Formal coverage.** [Background](Background.lean) checks the missing term, failure at a repeated start, reverse step identities, restored mass bound, prefix accounting, repaired estimate from the cost recurrence and absolute mean. [Relabel](Relabel.lean) checks the last-bank count, incidence double count, deletions and conversion of projected counts. [Exposure](Exposure.lean) checks the integer score on signed copies, extraction of a normalized vertex using a linear functional uniquely maximizing there, and strict signs on distinct types. [Scales](Scales.lean) checks (D)–(E) and room for the extra pivot equation from the rounded scale bounds.

All 23 local axiom reports and the 28 replayed reports from [Packing](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/Packing.lean), [Cells](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/Cells.lean) and [Local](https://github.com/amcnamara/research-complexity/blob/20f8ae21b027cb5bf68c565b9d1777a9215ffd75/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/Local.lean) used only subsets of `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0, trust zero, warnings fatal. The original finite scripts also passed, including 3,003 prefix cases and 65,536 joint entries. Their passing does not prove the single-background implication. The geometric construction and interpretation, selection of disjoint boxes, incidence of fresh edges, simultaneous probability argument, lift and rectangle arguments, logarithmic estimates and overall assembly remain hand proofs.

### Replay

Run from the repository root with the adjacent Mathlib build available.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing
python3 -B "$d/background.py"
python3 -B "$d/controls.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Background Relabel Exposure Scales; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
p=20f8ae21b027cb5bf68c565b9d1777a9215ffd75:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/
python3 -B - "$p" <<'PY'
import sys, subprocess, types
def pinned(f):
    return compile(subprocess.check_output(["git","show",sys.argv[1]+f+".py"]),f+".py","exec")
cells = sys.modules["cells"] = types.ModuleType("cells")
exec(pinned("cells"),vars(cells))
for f in ("packing","cells","local"):
    exec(pinned(f),{"__name__":"__main__"})
PY
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Packing Cells Local; do
    git show "${p}$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
```

### Prior work and scope

The graph construction uses the sphere argument of [Behrend, 1946, pp. 331–332](https://pmc.ncbi.nlm.nih.gov/articles/instance/1078964/pdf/pnas01693-0039.pdf) and the triangle construction of [Ruzsa and Szemerédi, 1978, pp. 939–945](https://www.renyi.hu/~szemered/pub.html). I checked the former paper, the latter bibliographic entry and [Schacht, proof of Corollary 4.4, pp. 12–13](https://www.math.uni-hamburg.de/home/schacht/lehre/WiSe17/GT2/SzRL.pdf#page=12) for a related tripartite construction. The graph estimates used here are proved above. The geometric issue is the common cost across blocks on the same physical lift.

I compared shared program, historical and public semantic results for triple prices, packed faces, triangle constructions and nonnegative rank. The historical index warned it was stale. One full-text query reached the temporary-storage limit. I used title searches for the proceedings and related works. The academic snapshots included arXiv through 2026-12-29, S2AG CS v2 dated 2026-11-10 with citing years from 2020, and Crossref to arXiv dated 2026-07. The proceedings title did not resolve. [Behrend's DOI](https://doi.org/10.1073/pnas.32.12.331) had no S2AG identifier. The [conference record for the related induced matching exposition](https://doi.org/10.1109/CCC.2001.933891) had 14 S2AG citing entries and no reference edges. Crossref had no linked references for either DOI. No matching preprints were identified for these originals. Coverage of other editions and priority remain open.

No conjectural external premise is used. The challenge to the pinned normalization is separate from the two confirmed statements. The multiplicity of directions or contacts still gives no further charge for reusing the same inequalities at different crossings. No other consequence of the parent ticket is reviewed.
