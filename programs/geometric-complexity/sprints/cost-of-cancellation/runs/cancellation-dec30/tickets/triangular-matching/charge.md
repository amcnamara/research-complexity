# Scalar work and the cost of the control

Fix the complete perfect matching polytope $P$ on even $N\ge4$ labels. Write $`D=\binom N2`$ and $`g=G(P)`$ for the minimum number of physical binary maxima, allowing real affine operations, arbitrary reuse and scalar output on all real prices. Bounded absolute error on all real prices has the same minimum. Do not infer a scalar graph from an arbitrary real virtual lift. The two triangular lifts have the common projection and strict widths of [the pin](../uniform-cost/cubes.md).

## Actual lower bound in physical units

The following is a corollary of the [strict comparison argument](../full-reading/strict.md) and [pivot calculation](../full-reading/matching.md) at `be5e385b5db12c3df9905b8ddaeacc1cdb9859bc`. The latter treats ordinary matching including the empty matching. Use perfect matching here.

```math
g\ge D-N+\lfloor N/6\rfloor. \qquad (37)
```

The affine dimension is $d=D-N$. Degree equations have rank $N$ since vertex potentials summing to zero on every pair must vanish. Differences of matchings include every alternating quadrangle by completing its complement, and these span the degree kernel by [the quadrangle calculation](individual.md#independent-switches-on-one-path).

Expose a product of $`q=\lfloor N/6\rfloor`$ perfect matching polytopes on disjoint $`K_{3,3}`$ graphs by forbidding other edges, keeping a fixed pairing on the unused even set. Each block has dimension four and at least nine facets. Indeed the six permutation matrices satisfy the row and column equations. Their only affine dependence up to scale is the sum of the three even permutations equaling the sum of the three odd ones. A vanishing linear combination makes the two coefficients at every matrix entry opposite, and every even and odd pair of permutations agrees in exactly one entry. Thus the matrices have linear rank five, affine dimension four. Deleting the two using a specified entry leaves four affinely independent matrices defining a facet at zero on that entry, different for each entry.

For clarity, in the affine hull of a full-dimensional $d$-polytope the raw rows of the homogeneous comparisons must span $d$ dimensions. Otherwise the graph is linear on a line of positive target width. A row independent of its predecessors is strict off finitely many proper hyperplanes by substituting the earlier choices. If the worst simultaneous strict count is only $d$, every dependent comparison must therefore be identically tied. Delete those hinges. All sign patterns of the $d$ remaining hinges are attainable by prescribing their preactivations successively in the independent raw coordinates. At a single tie with all other signs fixed, convexity forces the change of derivative from zero to the backward coefficient to be nonnegative. Thus every attainable vertex has nonnegative endpoint coefficients. Clipping as in [the local slack calculation](ancestors.md#local-slack-on-a-face) gives an ordinary description in the $d$ independent gradient coordinates with inequalities

```math
0\le d_i'\le c_i+\sum_{j\gt i} A_{ji}d_j'.
```

Indeed each vertex is represented by such a vector, and (3) puts every such vector inside the support inequalities. The map from the $d$ gradient coordinates is invertible up to translation. Hence at most $2d$ facets are possible. Nine facets in dimension four force at least five strict comparisons somewhere in each block.

For a face of dimension $4q$, the prices constant on the face have dimension $d-4q$ in the dual of the affine hull. Restrict the raw rows to this space and choose a generic price exposing the face, making at least $d-4q$ comparisons strict. At each strict gate the directional derivative takes the winning slot. At a tie it compares the two derivatives. The derivative graph thus computes the entire face support and retains only the tied comparisons. For the product, use directions supported in the first block to make five more strict. The derivative on the remaining blocks computes the remaining sum by independence, so repeat. Every new strict comparison was previously tied and survives a sufficiently small perturbation. This exhibits $`d-4q+5q`$ distinct comparisons at a single price. Removing biases by scaling suffices for the finite-error version.

## One moving facet and redesign

From [the exact translation rule](faces.md#cost-and-translation) the minimum dimension for the shift by the average matching is $g+1$. To keep integral coordinates use $`(N-1)P-\mathbf1`$, with the same real minimum. Shifting by a single known matching costs between $g$ and $g+1$ in triangular dimension. To return to the original scalar value add the linear score of the shift and undo any positive scaling. Each lift has $2k$ inequalities at dimension $k$, with $k$ common hinge evaluations and no second copy of that work. For an unshifted polytope that does not contain zero, the nested form cannot apply directly.

If all links and the readout coefficients in the collected hinge graph are nonnegative, the ordinary rank argument costs at most $2G$ inequalities. More generally it suffices to have **one** nonnegative backward resolution for a representative of every vertex, all rows using that representative. Thus [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) already forces exponential size in that model. In the signed model (37) remains a polynomial lower bound. Neither the number of lists in (30) nor the two-index incidence counts may be added to (37). The same comparisons can participate in all those tests.

## What crosses strictly

In the [finite lower bound (31)](restriction.md), consider all prices of the test, including prices where the matching is unique but the circuit ties. Fix the following policy at comparisons that see at most one strict sign throughout the finite test. At a tie choose the same endpoint as that sign, and choose either endpoint if there is no strict sign. These comparisons cannot contribute to (27) under this policy, since the opposing row factor then vanishes throughout the test. Consequently the full count (31) can be required on comparisons that actually take **both strict signs somewhere on the test**, with arbitrary compatible choices on the latter comparisons. An arbitrary policy at a one-sided gate could give a negative leg at its zero. That is why the policy qualification matters.

In a globally minimum graph for the exact real support, a gate seeing at most one strict sign on the entire space could be replaced by the corresponding slot, including on ties. Thus every comparison left in such a graph has both signs somewhere on the space. Neither argument requires its preactivation to be strict at the particular negative witness. A globally crossing comparison, a negative endpoint with a strictly opposing row, and a comparison whose backward coefficient changes sign are three distinct conditions.

## A strict common opposing price at twice minimum cost

Start with a minimum graph for this matching support. Choose one edge $e$, and let

```math
x(w)=h_P(w)-N w_e,\quad r_1=(x)_+,\quad r_j=(x+r_{j-1})_+\quad (2\le j\le L).
```

Take $L=g$ and add $`(\sum_{j=2}^L j)r_1-\sum_{j=2}^L r_j`$ to the original output, reusing the original support wire. Since $`r_j=j(x)_+`$, this is exactly neutral on every price. The graph costs $2g$ maxima, with at most one more to obtain the shifted triangular form. This strengthens the adverse [repeated hinge example](../uniform-cost/result.md#what-remains) for the purpose of testing incidence.

Fix any uniquely winning matching. Translate its price along $\mathbf 1$, the all-ones vector. The winner is unchanged and $`x(w+t\mathbf1)=x(w)-tN/2`$. Hence choose $w,u$ on that line with $x(w)=1$ and $x(u)=-1$. The two prices have the **same** unique winner. At $w$ the new comparisons are all strictly on, with $`\lambda_j=-(L-j+1)`$ for $`2\le j\le L`$ in the chain. At $u$ all their preactivations are $-1$. Thus every one of those $L-1$ contractions meets a strictly opposing factor at the same $u$ with magnitude at least one. The target slack is zero. Positive contributions compensate them exactly. Shifting by the average matching keeps the last hinge strictly on at these uniquely winning prices, because the average puts positive weight on losing vertices.

Each new preactivation has gradient span of dimension at least $D-N$. Indeed translating prices as above reaches $x\gt0$ for every winning vertex without changing the winner. The preactivation there has gradient $`j(M-N\mathbf e_e)`$ for hinge $j$. Taking differences over $M$ gives the degree kernel. The chain alone supplies $`L(L-1)/2`$ distinct proper ancestor incidences into these contracting gates. Even demanding strict switches, one common opponent and high individual rank therefore permits $`\Theta(g^2)`$ incidence with only $2g$ comparisons. This is a counterexample for supplied graphs within a factor of two of minimum. Deleting the neutral chain recovers the minimum graph. It does not settle the best incidence possible **at** minimum size.

## Separate upper-bound premises

Neither premise below is used in the lower bounds. Both are used only as **alternative external statements** giving polynomial signed graphs for this established tractable control. No proof audit of either compiler is claimed.

* **V3.** [Kolman, Koreček and Tiwary, arXiv:2612.21167v1, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) directly include perfect matching and exact real objectives. The complete family is nonempty, integral, has polynomially many coordinates and is uniformly specified. The constructive theorem applies with polynomial-time integer value evaluation and a polynomial clock.
* **V4.** [Black, Hertrich, Kober, Loho and Stargalla, Hexagon:2612.00451v1, Theorem 1.1 and Corollaries 1.2–1.4](https://hexagonmath.org/pdf/2612.00451v1#page=4) apply separately. Support is continuous positively homogeneous piecewise linear, with integral gradients in $`\{0,1\}^D`$. The bound on their coordinate bits is explicit. The uniform case uses integer evaluation in $`\mathrm{FP}`$ in the [stated binary convention](https://hexagonmath.org/pdf/2612.00451v1#page=7). The output circuit is exact on all real prices. The numeric identifier belongs to Hexagon.

For both checks the integer-value input follows, for example, from [Duan, Pettie and Su, v6, Theorem 4.3 and the parameter choice](https://arxiv.org/pdf/1411.1919v6#page=19) ([journal](https://doi.org/10.1145/3155301)). Make weights positive by adding one plus their maximum absolute value to each edge, subtracting the added constant times $N/2$ from the optimum. The shift uses at most a constant extra number of bits. Values on signed $s$-bit inputs have $`O(s+\log N)`$ bits, and polynomial time in input bits suffices here. [Barez, Hexagon:2611.01434v1, Corollaries 1.4 and 1.6](https://hexagonmath.org/pdf/2611.01434v1#page=2) is a further direct preprint comparison.

Under V3 or independently under V4, there are polynomial-size binary maximum, addition and subtraction circuits with uniform construction. All additions, subtractions and the integer scale and translation can be implemented with polynomial total length. The [pinned padding and bit argument](../uniform-cost/cubes.md#encoding-and-quantitative-limits) then supply explicitly encoded integral lifts. The real physical minimum $g$ counts no coefficient bits. Existence of a polynomial upper bound under these premises says nothing about its tight exponent.

[Exact checks](charge.py) verify the nine distinct block facets, the chain identities at length $20$, the opposite signs at the same winner and the gradient ranks over all $3,15,105$ perfect matchings on $4,6,8$ labels respectively. The fixed length only tests the identities. The factor of two in the argument uses $L=g$.
