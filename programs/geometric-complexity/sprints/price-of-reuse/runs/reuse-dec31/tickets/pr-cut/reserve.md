# Which physical rows can any optimal dual use?

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author proof.** The union of possible multiplier supports can constrain every split. It has a geometric characterization up to a constant factor in total presentation cost. It can also count rows that have zero slack on **all** eligible end columns. The distinction persists on true polytopes under scaled padding. Separately, the strict-witness construction from [the two box tests](box.md) at `db75feea2094370ff123a59523a974062a385861` extends to exponentially many paths specified by a branching restriction.

## 1. An all-price criterion

Let $P$ be a nonempty polytope of affine dimension $d_P$ and let $`\mathcal W`$ be any family of prices. Work in its affine hull, using minima. For a real lift with free equations and affine projection, count a position if **some** optimal dual at **some** price in $`\mathcal W`$ has a positive multiplier there. Keep the positions distinct even if several rows have the same coefficients. Equations do not count. For an inner polytope $`K\subseteq P`$ write $`S_K`$ for the matrix of all facet slacks of $P$ **whose facets meet** $K$, evaluated on **all vertices of** $P$. An empty row list has rank zero.

* If a width $b$ lift has at most $r$ counted positions, there is a nonempty $`K\subseteq P`$ of extension complexity at most $b$ meeting every $`\mathcal W`$ minimizing face, with $`\mathrm{rank}_+(S_K)\le r`$.
* Conversely, given such a $K$, there is a lift of the **same** $P$ with at most $r$ counted positions and width at most

```math
           \mathrm{xc}(P)+\mathrm{xc}(K)+2d_P+2+r.                   \qquad (21)
```

Here and below take a nonempty price list. For an empty list one can take an interior point and keep the original presentation. In the other direction only the rank and contact conditions are needed for (21). Given a budget $`b\ge\mathrm{xc}(P)`$, with $`\mathrm{xc}(K),r\le b`$ and $`d_P\ge1`$, the bound is at most $`5b`$ since a $`d_P`$-polytope requires at least $`d_P+1`$ inequalities. For instance its full slack matrix has ordinary rank $`d_P+1`$ by affine spanning and boundedness. A point needs no inequalities. No construction or bit-complexity bound is needed.

### Necessity

At one price, a row is counted exactly when its slack $z$ vanishes on the full lifted optimum. The forward implication follows from the optimal gap identity. For the reverse write $g$ for the gap as a function on the lift. The image $`(g,z)`$ is a polyhedron in the nonnegative quadrant containing the origin, with $`g=0`$ implying $`z=0`$. Thus $`z\le Cg`$ for some finite $C$. Indeed among finitely many point and ray generators, no ray with zero first coordinate can have a positive second coordinate, since it could be added at the origin. Take the maximum ratio over generators of positive first coordinate and zero. For sufficiently small $`\epsilon\gt0`$, $`g-\epsilon z`$ is nonnegative, attaining zero. LP duality expresses this affine gap by nonnegative multipliers and equation terms on the original lift. Adding back $`\epsilon z`$ gives a dual for the original price using that row. This includes unbounded fibers.

Let $H$ be the counted positions. For each sampled optimal face and each row outside $H$ there exists an optimal preimage strict on that row. Average these witnesses on that face. There are only finitely many distinct faces even for infinitely many prices. Raise the lower bound on every slack outside $H$ to one sufficiently small common positive number. This replaces inequalities and preserves a witness on every sampled face. The new projection is $K$. At a facet of $P$ meeting $K$, use a lifted point of contact satisfying these tightened bounds. All optimal duals for that facet on the original lift must vanish off $H$. Evaluate one such dual per facet on one fixed lift of every vertex of $P$. This factors $`S_K`$ through at most $r$ positions.

### Sufficiency

Use the nonnegative factorization of $`S_K`$ to make a lift of an outer polyhedron containing $P$ of size at most $r$, imposing all touching facet inequalities. As in [the factor equations (17)](box.md#actual-physical-inequalities), set their affine slacks equal to the left matrix times nonnegative variables. The right columns lift all vertices. This is the elementary direction of [Braun et al., v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). The outer polyhedron may be unbounded.

In coordinates on the affine hull let $U$ be its centered unit cube. Every other facet has strictly positive minimum slack on compact $K$. Choose $`\epsilon\gt0`$ small enough that $`K+\epsilon U`$ still satisfies all these other facets. Form

```math
                   J=\mathrm{conv}(P\cup(K+\epsilon U)).
```

Use the [Balas convex hull formulation as stated by Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1), 2 November 2017. It applies to the two nonempty bounded projected bodies. To see the accounting with unrestricted lift fibers, take their lifts with homogenizing weights $`\theta,1-\theta\ge0`$, scaling all right sides and affine constants by the respective weights. Add the outputs. Positive weights give scaled feasible outputs. At zero weight a recession vector projects to zero since that projected body is bounded. This costs at most $`\mathrm{xc}(P)+\mathrm{xc}(K)+2d_P+2`$. Discard universally tight inequality rows in this block by making them equations.

Intersect the two presentations by identifying their outputs. The intersection projects onto $P$ since together they impose all its facets and both contain it. Every sampled price has an optimizer $`q\in K`$. This point lies in the relative interior of $J$. There is a preimage of $q$ strict on **all** remaining inequalities in the second block. Indeed average one strict witness per row first. Give the average a small positive weight and correct its output back to $q$ using a point of $J$ on the other side of $q$. Combine this lift with any first-block preimage over $q$. Every optimal dual at the sampled price must be zero on the second block, proving (21). In particular there is no assumption on which preimages will actually be used in subsequent tests.

For the negative lift in [the sprint](../../../../SPRINT.md), a bound of $r$ on these positions for **all eligible starts** makes the cut with all sources cost at most $`Br`$ for any split. If the original negative width is $b$ and $`r\le b`$, the replacement costs at most $`5b`$ under the preceding premises. In the other direction a cut on diagonal payments need not control all these positions. The next example gives a specific reason.

## 2. Genuine exposures whose payments disappear

Use the actual box $Z$ from [the calibrated example](box.md#2-every-register-price-with-a-missing-direction), the genuine positive body $`Z+C_n`$ and the true padded negative body

```math
          P=(1+\lambda)Z+\lambda C_n,\qquad \lambda=n^9 .
```

No cheap-pair premise is made. Choose a prefix of $`t-1`$ empty masks. Every payload price $w$ at the final stage inherits zeros on every bit of every earlier target register. The box varies only in its weight-two singles and certain pairs involving the weight-one bits. Let $z$ be one earlier register bit of weight at least four, and use the remaining such bits $`x_i`$ as labels. Their number $`q=(t-1)(r-2)-1`$ is linear in $n$ for large $n$, where $r$ here is the register length. On this bank the box projects to zero. For each subset $A$ take the linearized price

```math
                 u_A=\left(z-\sum_{i\in A}x_i\right)^2 .
```

The entire winning face at $w$ lies in the zero face of every $`u_A`$. So does every sibling terminal point with that prefix. These facts hold after summing the two bodies and are unaffected by the free choice of the remaining coordinates. In an arbitrary lift choose one optimal multiplier vector for each $`u_A`$. Every row in their union vanishes on **all** the sibling preimages. It is counted at $w$ by Section 1. But its product is zero on every comparison at this prefix, no matter how the dual at $w$ is chosen.

There are at least $`(3/2)^q`$ rows in that union. Take target words with $`z=1`$, bank subset $J$ and other bits zero, multiplied by $`\lambda`$ with box endpoint zero. Their losses are $`\lambda(1-|A\cap J|)^2`$. Each rank-one term has hit-free support and covers at most $`2^q`$ disjoint entries by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). All $`3^q`$ disjoint entries are positive. Thus replacing the set of possible payers by the set of possible multipliers alone can count exponentially many positions that earn nothing on the selected siblings. The example has exponential true cost, so it does not disprove the requested implication at the polynomial cap.


## 3. Strictness on a branching set of register paths

Return to [the polynomial outer test](box.md#3-a-cut-that-persists-after-scaled-padding-on-prescribed-paths). Keep its notation and explicit missing objective. Use the extension of the sampled factorization in [JOINT's branching calculation](../pr-joint/branching.md) at `a9da4d55c86911efaf788f5bfebdb8fd2827bfe5` as an author input. For each stage fix a subcube of masks by prescribing bits outside at most $s$ free indices. Say a mask departs when it violates a prescribed bit. Fix $`1\le k\le t`$. Before constructing the lift choose these subcubes and this threshold. Sample every basis row with at most $`k-1`$ departures **strictly before** its current stage. This includes all siblings on every path with at most $`k-1`$ departures in total, regardless of future masks.

Set $`U_0=2^r-1`$, $`K_0=2d+2U_0+1`$, $`G_0=2(d+U_0+1)^2`$, and increase the box segment length to at least $`\max(64(d+1)^2,3t(dK_0+G_0))`$. This changes no inequality count. Since each sample row has at most $k$ departures including the current one, JOINT (4) gives width $`O((1+k)n^2+tsn)`$ on the sampled rows, with every word at every box endpoint and all payload orders. Keep one such block. Use the full $`b_0`$ block from (16) on the others as before. The bases, output bounds and extra point are as in (17). We show that **every** dual at a sampled price in this presentation is zero on all $`b_0`$ positions. The correction costs at most $`8td+1+2t`$ further inequalities.

### A geometric explanation

For the correction alone the following observation suffices. Suppose an auxiliary polytope contains a winning output for each sampled price, all these outputs have the required sampled-block preimages, and every other basis row has strictly positive gap throughout the auxiliary polytope. For a row $w$ in the other block let $`Y_w`$ be the sum of its left coefficients. Subtract $`\delta Y_w`$ from its affine gap on the auxiliary polytope for one common sufficiently small $`\delta\gt0`$. This residual is nonnegative there. Duality expresses it on that polytope's lift using nonnegative multipliers and a nonnegative constant. A common correction list of width at most the auxiliary width plus one suffices. Set all $`b_0`$ positions to $`\delta`$ on the special winning witnesses and use those correction coordinates. They need not be used on the ordinary columns. This observation needs a polytope separating the two lists on these witnesses, not a containment of the entire target sum in that polytope.

For example let $`s_{ji}`$ be box coordinates. For $`j=1,\ldots,t`$ take $`1=\theta_0\ge\theta_1\ge\cdots\ge\theta_t=0`$ and $`e_j\ge0`$ with $`\sum_j e_j\le k-1`$. Impose

```math
 |s_{ji}-1/2|\le\theta_{j-1}/2,\qquad
 |s_{ji}-P_{ji}|\le e_j+1-\theta_j
       \quad\text{on fixed bits for the second inequality}.
```

The first inequality applies on all bits. Project to the corresponding box point with zero target. At any sampled stage $h$ match the chosen masks through $h$, take suffix coordinates one half, $`\theta_j=[j\lt h]`$ and $`e_j`$ the earlier departure indicators. These are winning witnesses. To win any other row at stage $g$ one would have to match the prior masks and use binary endpoints through $g$. This forces $`\theta_j=1`$ for $`j\lt g`$ and a unit cost in $`e_j`$ at each prior departure. There are at least $k$ of them. Thus the other rows have strictly positive gap throughout. This gives a correction of order $`td`$ even without the following explicit entries.

### Direct correction entries

Use exactly the special columns just described. Denote earlier column departures by $`b_j`$ for $`j\lt h`$. For an unsampled row at stage $g$, take $k$ of its prior departure indices as a set $J$ and mark one differing fixed bit at each. In the notation of [the strict witness calculation](box.md#a-strict-witness-for-each-sampled-optimum) the raw box weights are $`W_{wji}`$ and the cost of setting the large block strictly positive is $`R_w=\delta Y_w`$. Take $`2R_w\le W_{wji}`$ on every visited bit. Each $`(j,i)`$ has two row-bit orientations and four column cases, namely $`j\lt h`$ with $`b_j=0`$, $`j\lt h`$ with $`b_j=1`$, $`j=h`$ and $`j\gt h`$. This takes $`8td`$ products for the box losses. Modify row coefficients as follows.

* On a marked bit in $J$, in the first case lower its coefficient by $`R_w`$. The box mismatch there is one. In the last case lower it by $`2R_w`$. The mismatch there is one half.
* At stage $g$ on bit one in the last case also lower its coefficient by $`2R_w`$. This stage lies outside $J$.

The total deducted in units of $`R_w`$ is

```math
 k-\sum_{j\in J,\ j\lt h}b_j-[h\in J]+[h\lt g].
```

Keep one unit and return the surplus

```math
 \left(k-1-\sum_{j\lt h}b_j\right)
      +\sum_{j\notin J,\ j\lt h}b_j+[h\lt g,\ h\notin J].             \qquad (22)
```

The identity follows from $`J\subseteq[g-1]`$ and also holds as a payment equality when $`R_w=0`$. All three parts are nonnegative. Multiply by the row coefficient $`R_w`$. The first term uses one column function. The second uses one per $j$ with column value $`[j\lt h]b_j`$ and row test $`j\notin J`$. The last uses one per $j$ with column value $`[h=j]`$ and row test $`j\lt g,j\notin J`$. This accounts for $`1+2t`$ products. Zero out these correction functions on all ordinary preimages and the extra point, and their row coefficients on sampled rows. Equation (17) holds and strictness forces zero multipliers on the large block for every sampled price. As in the earlier construction any previous weights at least two are allowed.

### Resulting cut and failure

Use $`Q^*=Z+n^9\widehat R`$, $`R^*=(1+n^9)\widehat R`$ in the product and scaled presentations. For any path in the indicated family and any choices of witnesses, including [DESIGN's averages](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`, take $`X=[I]`$ and let $H$ include the cube rows, sampled block, corrections, output bounds and extra-point row. All excluded products are zero. Every split has selection value at most

```math
                        B|H|=O(B((1+k)n^2+tsn)).
```

With $`s=\lfloor\log_2^2 n\rfloor`$ free indices at every stage and $`k=\lfloor\log_2 n\rfloor`$, this single lift covers at least $`2^{st}`$ paths and all their siblings. The recipient set has size $`O(D\log D)`$. The ratio to $`IL`$ tends to zero for the sprint's $`L=\Theta(n/\log n)`$ and $`B=o(n/\log^3 n)`$. The same holds at $`L=\Theta(d^2)`$ for $`B=o(n^2/\log^2 n)`$. The total number of inequalities, including the large block and the scaled copy, is $`O(n^3/\log n)`$. None are free. The number of these paths gives no lower bound on their probability under the mask law. The path family was chosen before the presentation. The unrestricted tester may leave it.

The enlarged segment length preserves the missing objective from [Section 2 of the box test](box.md#2-every-register-price-with-a-missing-direction). The minimum of $`x_1-x_{1,2}`$ on $`Z+C_n`$ is zero, while $`\widehat R`$ includes the unit pair vector with value minus one. Hence the scaled minimum differs too. The true exposures in Section 2 above make particularly clear why suppressing every untested facet can fail. This is a counterexample to the sampled implication with a prescribed branching family. The full model still requires controlling the actually available products, across adaptively chosen paths, and enforcing every price.

**Verification and prior work.** [Reserve.lean](Reserve.lean) checks finite summation of a generator bound, the affine residual inequality, the strictness implication and the integer surplus identity. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](reserve.py) checks 3,104 bit-column corrections and 8,322 flag choices. The geometric equivalence, activation example, asymptotics and JOINT transfer are hand arguments without independent review.

I searched for touching facets, local extension complexity and the union of two polytopes in the program, semantic paper and academic indexes with [the stated coverage](cut.md#5-checks-and-attribution). I inspected the primary Theorem 1 texts cited above, including the finite-formulation hypotheses, and checked references and citations for [1711.00891](https://arxiv.org/abs/1711.00891) and [the journal DOI](https://doi.org/10.1007/s10107-018-01358-9), with the 30 December OpenAlex supplement. The S2AG reference slice was empty. The union formulation is classical. No priority claim is made for the additional criterion.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/reserve.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Reserve.lean")
node graph/github_math.cjs "$d/reserve.md"
```
