# A sharper count of the positive lift's price regions

For the [sparse display](mask.md) and the [affine version before restriction](raw.md), the positive count can be strengthened. Write $K=tm$, $`p=m^2+1`$, $n=t+m$ with $t,m\ge2$, and $\varphi=(1+\sqrt5)/2$. Under the [real-box guarantee](shell.md#robust-positive-cost) at `084933fdef79b1e48a22a18367f074687817c469` with $b$ inequalities on the positive side,

```math
 (m!)^t \le 2\varphi^{b+1}\binom bK .\qquad (1)
```

In particular **every exact pair** has this property. For a balanced split, the resulting lower bound is

```math
 b\ \ge\ \left(\frac{1}{4\log_2\varphi}-o(1)\right)n^2\log_2 n .
 \qquad (2)
```

The constant is approximately $0.3601$. The [elementary antichain proof](count.md#incomparable-tight-sets) needs no upper bound theorem. Estimate (1) is an additional asymptotic improvement and can be weaker at small sizes.

With a separate input from [RED's finite grid](../grid-faces/grid.md) at `b37d31479d0fbc27503e867c00a34bcfa20c00ab`, (2) holds even for unit error on **integer** prices of a specified polynomial magnitude, with arbitrary real coefficients in the lifts and no Lipschitz premise. There one replaces $\binom bK$ in (1) by $`\max_{0\le j\le K}\binom bj`$. The grid input is an author candidate, outside the real-box proof. The finite result in [RED's support-call comparison](../grid-faces/calls.md#consequences-for-representations) used $`3^b`$ for a single positive call, counting nested incidences. Here the lift supplies a special cover by affine regions with few defining comparisons per region.

## A cover preserving the original value

Consider a fixed nonempty polyhedron given by $b$ inequalities and any number of linear equations, with positive value

```math
 H(\theta)=\max_{y\in V}\{\alpha(y)+\theta\cdot\beta(y)\}
```

for affine $\alpha,\beta$ and $`\theta\in\mathbb R^K`$. Assume this maximum is finite on the price domain being tested. This includes any fixed projection and any affine restriction of its prices.

**Reduction to a bounded polytope.** Every finite maximum is attained and its full optimizer set is a face. The tight-set argument in [the real-box proof](shell.md#robust-positive-cost) gives finitely many such faces even for a continuum of prices. Choose one witness per face. In the equality space divide out the common kernel of the linear parts of all inequalities by taking an affine complement. This does not change any tested value. A finite objective annihilates this lineality, so the witnesses can be moved to the complement. Add one inequality bounding the sum of the nonnegative slacks above a sufficiently large range, that is, $`\sum_i s_i(y)\le M`$ with $M$ larger than all witness sums. This retains every tested maximum. The remaining polyhedron is bounded since the slack map has injective linear part and all slacks now belong to $[0,M]$.

Restrict to its affine hull of dimension $d\le b$. In coordinates there write the polytope as $A x\le c$ with at most $b+1$ rows and write $l(\theta)$ for the linear part of the objective in $x$. If $d=0$ the sole region is all of price space. Otherwise use the next refinement.

**Refinement without changing the tested values.** Shift all right sides slightly outwards. Choose them generically so that no $d+1$ rows have a common equality point. Each excluded set is contained in a proper affine subspace of the space of right sides, so this is possible in every open positive box of changes. The new polytope is full dimensional and still bounded by the unchanged recession cone. Its vertices each have exactly $d$ independent tight rows. Also choose the shifts small enough that each nonsingular $d$-row basis infeasible at the original right sides stays infeasible. That follows from one strict violation per such basis, continuity and finiteness of the basis list.

For each new vertex with basis $I$ the point $`x_I=A_I^{-1}c_I`$ at the **old** right sides is therefore feasible. Consider the closed price region

```math
 A_I^{-\top}l(\theta)\ge0 .
```

It uses at most $d$ affine inequalities. On it $`x_I`$ maximizes the original objective by the nonnegative combination of its active rows. These regions cover all prices for the capped polytope. Indeed a maximizing vertex of the perturbed polytope has a basis $I$ with these inequalities. If a coefficient were negative one could move a short distance decreasing only the associated tight row among the basis rows, increasing the objective while all other rows remained feasible.

Thus these regions give the **original** value at all tested prices, with multiplicities or overlaps allowed. The perturbation need never preserve an optimizer list, a support difference or a lifted face. It is only used to index regions, and no magnitude or construction bound for it is assumed. In a finite price box with finite values at the corners, finiteness extends to the box by convexity. In any case the new affine regions can also be used between tested points for the capped polytope.

## Price of the cover

By [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850), a $d$-polytope with at most $F=b+1$ facets, $`2\le d\lt F`$, has at most

```math
 \binom{F-\lfloor(d+1)/2\rfloor}{F-d}
 +\binom{F-\lfloor(d+2)/2\rfloor}{F-d}
```

vertices. See also [Burton, Theorem 2.3](https://arxiv.org/pdf/1004.2605#page=9) for the dual formula. Written with complementary lower indices the terms are nondecreasing in $F$. Each is a binomial $\binom uv$ with $u+v\le F$. Pascal's recurrence gives $`\binom uv\le\varphi^{u+v}`$ since $`\varphi^2=1+\varphi`$. Hence the number of regions is at most $`2\varphi^{b+1}`$, also valid in dimensions zero and one. The golden-ratio estimate for counting lift vertices has precedent in [Goucha, Gouveia and Silva, §2 and Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6). The additional step here is to account for the vertices of each **price region** in a common low-dimensional slice.

At each real test box use the strict tilted boundary gap of [the shell proof](shell.md#robust-positive-cost). Perturb the tilt slightly, still keeping this gap. For each region and subset of its defining rows of rank less than $K$, select a nonzero common kernel direction. Avoid the finitely many tilt hyperplanes where the affine expression on that region has zero tilted slope along that direction. At an interior minimum in the box take a covering region containing the point. Its tight comparisons must span $K$ dimensions. Otherwise one can move a short distance in both signs of the chosen direction within the region, contradicting the minimum. The point is therefore fixed by $K$ independent comparisons of this region. There are at most $\binom dK$ such points per region, and all boxes are disjoint. This proves (1).

For either version of (1) write $`X=t\log_2(m!)`$. If $`b\ge X/\log_2\varphi`$, the leading lower bound holds already. Otherwise $b=O(K\log n)$ and $`\log_2\max_{0\le j\le K}\binom bj=O(K\log\log(2n))`$ by the elementary binomial bound for $b\ge2K$ and the trivial $`2^b`$ bound otherwise. Taking logarithms now yields (2).

## Transfer of the finite integer test

Here we use the [grid section lemma](../grid-faces/slices.md) and [midpoint argument](../grid-faces/grid.md#midpoint-obstruction) of RED. One copy suffices. Set

```math
 H_0=2048K^4m^2,\qquad L=16Km H_0,\qquad W=2mL.
```

In the [fixed price space](shell.md#the-reduced-price-space) use centers and all other integral parameters $\theta=-z$ with $`z\in[0,W]^K`$, keeping the other entries at $L a$. The original sparse coordinate prices are integers of magnitude at most $3L(p+1)$, hence have $O(\log(2n))$ bits. The value is

```math
 L\big((p+1)s+p\big)+e(z),\qquad
 e(z)=\max_{i,\ S\subseteq[m]}
       \left(L|S|^2-\sum_{j\in S}z_{ij}\right).
 \qquad (3)
```

To verify the formula, on the prepared correlation face precisely one selected selector is required for optimality. Any other number loses at least $L$ against the empty payload, since all cross prices are nonpositive. With one selected selector the excess is exactly the term in parentheses. For an unprepared generator of primary deficit $\delta$, repeat the [bad-selector estimate](count.md#a-single-bounded-price-for-each-order-list). Its coarse upper bound on the secondary score is $Lp(g+a')-Lp g(g-1)+L(p-1)$, where $g$ counts good selected selectors and $a'\le\delta$ counts bad selected selectors. If $g\ne1$ or $`a'\lt \delta`$ this is at most $Lp(1+\delta)$. Otherwise all payload groups are good, and the single good selected selector bounds their net contribution by $e(z)$, using the definition for that row. The full value loses at least $L\delta$ from (3). The same defect accounting holds on [the unrestricted affine display](raw.md#same-lower-bound-without-selecting-the-mixed-face-first).

For clarity, the following is how the grid input applies to this different cover. Suppose the positive value less a convex term has error at most one at these integral prices. Use one region $C$ cut out by at most $d$ comparisons, intersected with $`[0,W]^K`$. The positive value on its tested points is affine. For each order array write $`U_*`$ for its positive odd levels multiplied by $L$ and consider $`D_*=U_*+[H_0,2H_0]^K`$. On this cube every nonempty competitor in (3) loses at least $`H_0`$. If $`x\in D_*\cap C`$ is integral and $z'\in C$ is integral of the same parity in each coordinate, then $`2e((x+z')/2)\le\max(0,e(z')-H_0)`$. The convex correction cannot lower the midpoint gap. The three errors cost at most four, so $e(z')\le4$.

The cited section lemma with $`\alpha=H_0/W`$ applies since $`64K^3/\alpha=H_0`$. It covers the grid points of $C$ by sections $C\cap E$ with ambient flat dimensions $`j_E`$ and $`\sum_E(H_0+1)^{j_E}\le(H_0+1)^K`$. For any one of these sections containing $x$, each real point of the section has a grid point of the section of the same parity as $x$ within distance $`H_0`$ in maximum norm. This input controls thin regions with arbitrary real coefficients.

Consequently at every real point of that section, each prefix sum in a row less $L$ times the squared prefix length is at least $`-4-mH_0\ge-2mH_0`$. At $x$ all these slacks are at most $`2mH_0`$. Minimize their sum over the section and take a minimizing vertex. Adding $`2mH_0`$ to each slack makes them nonnegative with total at most $`4KmH_0`$. Thus each original slack has magnitude at most $`4KmH_0`$. Consecutive differences put the vertex within $`8KmH_0=L/2`$ of the corresponding odd levels. It identifies the order array and is strictly inside the outer price box.

Each such vertex needs $`j_E`$ independent tight comparison rows within the flat. The section therefore meets at most $`\binom d{j_E}`$ order cubes at integer points. Each intersection contains at most $`(H_0+1)^{j_E}`$ grid points by coordinate projection injective on the flat. The section capacity bound now charges at most $`(H_0+1)^K\max_{0\le j\le K}\binom dj`$ incidences per region. All $`(m!)^t`$ order cubes contribute $`(H_0+1)^K`$ points each. Cancel that common factor and use the vertex bound on the number of regions. This proves the claimed integer variant of (1).

This variant requires only the indicated integer accuracy. It need not preserve any continuous tied face of the target. The real-box proof is independent of this section lemma and has a smaller test radius.

## Checks and boundary

[Regions.lean](Regions.lean) proves the binomial bound with any positive root satisfying the indicated recurrence and at least one, scalar optimality using original tight rows, and the scaled price bound given its two selector cases. The three declarations use `propext`, `Classical.choice` and `Quot.sound` with the [same invocation](count.md#reproduction-and-scope) using `Regions.lean`.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/regions.py`. The [pyramid test](regions.py) checks a nonsimple apex split by moving two right sides. All $1331$ price triples give the correct old values after mapping the new bases back, including $226$ cases with multiple old winners. It also checks $12561$ binomial bounds, $9920$ consistent inputs and $600$ unrestricted samples of the integer price substitution. [RED's probes](../grid-faces/probes.py) were replayed separately. Neither script proves the global polyhedral claims. This use of RED's counting argument is an author consequence, without an independent review verdict.
