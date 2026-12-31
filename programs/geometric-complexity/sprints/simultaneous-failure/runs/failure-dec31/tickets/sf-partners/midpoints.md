# Two prices force a complete change of partners

**DUAL · obstruction to fractional matching · author proof.** Consider ordinary padding of the [sprint pair](../../../../SPRINT.md), followed by arbitrary replacement of both lifts. On a single selector root, let $p,t,m$ be the numbers of labels, control bits and payload bits. Write $`N=tm2^p`$. Fix any optimal multipliers at the $N$ calibrated prices below. Fix arbitrary lifted columns at every negative vertex and its translate by **one** common winning target word.

Take either lift as source. If it has fewer than $N$ inequalities, there are two prices and a pair of actual columns such that **a physical source row pays at both prices, but no physical destination row pays at both**. Even a positive fraction of that source payment cannot retain the same partner. The prices can have completely different negative optimizers.

The countertest uses two convex combinations of the prescribed vertex columns with the same negative barycenter. The source and destination can use different weights. A rule limited to identical weights, just the originally listed vertex columns, or moves chosen separately after learning which of the two prices is charged is outside this conclusion.

## One common target winner

Let $`C_n`$ denote the hull of binary singles and pair products, $Q$ any nonempty polytope and $`R=C_n+Q`$. Start with any two real lifts of costs $a,b$, counting physical inequalities once, with arbitrary coefficients, free equations, affine outputs and possibly unbounded fibers. The [padding test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) uses the negative and positive bodies $Q+R,2R$, with total cost at most $a+2b$. Take any presentations of these bodies, including complete replacements. The claim applies with their actual row counts.

Use $`p=t=m=\lfloor n/3\rfloor`$. Expose the one-selector face with controls $x$, payload $y$ and zero spare bits as in the [prefix report](../../reports/2026-12-31-100034-prefix-rank.md). Denote the target face by $C$ and the corresponding original negative face by $`Q_0`$. Choose the exposure generically so that the directions of $`Q_0`$ lie in the direction space of $C$. This is possible by avoiding the finitely many vertex ties outside that space. On the padded bodies the faces are

```math
                      P=C+2Q_0,\qquad H=2C+2Q_0=C+P.
```

Use their full lifted preimages. Restriction imposes only equations. These polytopes have the same direction space as $C$. For each $`r=(h,k,\sigma)`$ with $`1\le h\le t`$, $`1\le k\le m`$ and $`\sigma\in\{0,1\}^p`$, use the price minimizing the affine reading

```math
                        G_r=(x_h-\sigma_j)(y_k-\sigma_j)              \qquad (1)
```

at selector $j$. Here target minima are zero and $`c_0`$ is the word image with fixed selector, all controls zero and all payload bits one. It wins simultaneously at **all** prices.

These $N$ readings give distinct facets of $C$. The [boundary cone calculation](partners.md#the-model-and-the-boundary-prices) proves the facet claim by testing the free bits on both halves of (1). To see distinctness, a proportionality of gaps would identify the unique control times payload coefficient and its scale, then testing each selector identifies its mask bit. Consequently the exposed faces $`P_r,H_r`$ are distinct facets of $P,H$ respectively. Each contains a translate of the corresponding target facet. Its dimension is therefore at least $`\dim C-1`$ and the nonconstant price gives equality. The direction spaces of both parents equal that of $C$, so distinct target facet normals remain distinct up to positive scale. This is the only use of padding. More generally the argument needs distinct facets on the negative parent and one simultaneous target winner.

## The physical test

Let $`d_r(q)`$ be the affine loss above the minimum on $P$. At any point $`q\in P`$ the loss at $`q+c_0`$ on $H$ is the very same $`d_r(q)`$. The two fixed nonnegative multiplier lists read

```math
             \sum_i \lambda_{ri}s_i(v)=d_r(q)=
             \sum_\ell\mu_{r\ell}e_\ell(u) .                          \qquad (2)
```

Here $v,u$ lift $`q+c_0,q`$ respectively. The $`s_i,e_\ell`$ denote physical slacks. These identities follow from linear programming duality with finite attained optimum. The lists apply to the full lifted parents. They may be chosen after seeing all the test columns, once per price.

Write $`X_i(r)`$ and $`Y_j(r)`$ for the source and destination payments, in either order of the two lists in (2). For two prices $r,r'$ one proposed matching is a nonnegative array $T$ of fractions, with each source row summing to one and

```math
          \sum_i X_i(w)T_{ij}=Y_j(w)
              \quad\text{for }w\in\{r,r'\}.                           \qquad (3)
```

The array may be chosen separately for **each pair** after seeing both columns and all four payment vectors. Even the following weaker property fails at the bad pair. For each source row paying at both prices there is just one destination $j$ and some $`\rho\gt0`$ with

```math
             \rho X_i(w)\le B Y_j(w)\quad (w=r,r')                   \qquad (4)
```

for some finite $B$. This would be necessary even to keep an arbitrarily small portion of that source row going to the same destination. The rest may change entirely with the price. Conversely, a destination positive at both prices permits (4) for sufficiently small $`\rho`$.

## A midpoint with two representations

Choose any prescribed lifted columns $`u_z,v_z`$ for each vertex $z$ of $P$ and $`z+c_0`$ on $H$. For a source row call a price live there if the row pays a positive amount at some such column. The definition uses the chosen source side. Each price is live somewhere by nonconstancy. For each unordered pair of distinct prices fix the following two distributions on the same vertices.

1. Average the vertices of $`P_r`$ to get $`\bar q_r`$ and do the same for $`P_{r'}`$. Put $`q=(\bar q_r+\bar q_{r'})/2`$. Use the mixture of these two uniform distributions with equal weights as the destination distribution.
2. The point $q$ is in the relative interior of $P$. Indeed any proper face containing it would contain both relative interior facet points and therefore both distinct facets. Take a distribution with barycenter $q$ giving positive weight to **every** vertex as the source distribution. Such weights exist by subtracting a small multiple of the uniform mean on all vertices and renormalizing inside $P$.

Use the indicated distributions on the corresponding fixed lifted columns, preserving the outputs $q$ and $`q+c_0`$. Both gaps are strictly positive. These are actual feasible lifted points, and all other price equations hold on them too.

* On the source side the payment at price $w$ is positive exactly on the rows where $w$ is live, since all vertex weights are positive.
* On the destination side a row with both multipliers positive has zero slack on every vertex column from either facet, by nonnegativity and optimality for one of the prices. Its slack is zero in the mixture. Every other row has at least one multiplier zero. Thus no destination pays at both prices.

These columns can all be fixed before the multipliers. If distinct negative outputs are wanted for different price pairs or directions of comparison, use strictly positive weights within each facet and vary the two outer weights in $(0,1)$. The open segment avoids any finite list after excluding finitely many points. Reciprocal tests can then coexist on one list.

**Exact criterion.** On these columns a common split (3) exists at each pair if and only if the live price sets of the individual source rows have size at most one. Necessity holds already for (4). For sufficiency each positive source payment belongs to just one price, so its fractions can be the normalized destination vector for that price. Unused rows may be assigned arbitrarily. The same conclusion holds for any other convex mixtures of the prescribed columns with equal output, since they cannot make a source row live at a new price.

If the test covers **all** preimages, use as live positions all source rows paying somewhere on the translated set. The identical proof works. For the source at an interior midpoint, mix a small positive portion of each witness column into one with the same barycenter, adjusting the remaining point inside the parent. There are only finitely many rows and prices. Alternatively take a relative interior lift over the midpoint within the translated set. The destination still uses the two winning faces.

## Consequence and first missing implication

If the source has $d$ physical rows, at most $d$ prices can have even one row live exclusively at that price. For every other price, **each** of its live payers faces some second price that prevents (4). In particular every choice of multipliers in every polynomial presentation fails the test in both directions, even restricting to a fixed $h,k$ and varying the mask alone. The second price and midpoint may differ by row. An unconditional statement about the **actual change** is that every exact pair of allocations at the obstructing columns must send that shared source row to disjoint sets of recipients at the two prices.

For this reason the [single-price freedom](profiles.md#the-cost-of-allowing-both-inputs) does not extend to a common allocation at two prices. An argument supplying one such split throughout a padded pair would imply $`a+2b\ge tm2^p`$ where the padded presentations fit that budget. The marginal equations themselves make no such assertion. In particular the changes of recipients can reuse the same two physical lists at other columns without any established physical charge. This leaves the [unrestricted decision](../../../../SPRINT.md) open.

The witness here tests consistency across prices at a shared **projected** point, including all convex representations by the original columns. If one fixes a single lifted section and refuses all other representations, that is a weaker test. Likewise the theorem does not preclude one charge per individual price where the choice can change freely at all other prices. Neither the nonexistence of these common splits on a hypothetical polynomial pair nor the number of reassignments improves the reviewed physical bound.

## Evidence and verification

[Midpoints.lean](Midpoints.lean) checks disappearance of a shared destination payment, positivity on an all-vertex mixture, the contradiction to (4) and the injection from prices with exclusive payers to source rows. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The facet, representation and transfer arguments are by hand and have no independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partners
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Midpoints.lean")
node graph/github_math.cjs "$d/midpoints.md"
```

The input is [the first note](partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`. [The second note](profiles.md) at `8b3eff507706f62a8f65dbd5a57768b8848daf64` treats arbitrary joint shares at one price. [The crossing argument](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` uses two marks and possibly different optimizers. The countertest here instead fixes one target winner for every price and uses two barycentric representations of a common point. It requires no bound on the number of edge directions of a summand.

The stochastic map formulation of (3) after normalization is classical. See [Bertschinger and Rauh, Definition 3](https://arxiv.org/pdf/1401.3146#page=3). Only the stochastic map definition is used here. The additional issue here is the existence of the two witness distributions for arbitrary physical lifts. I searched the same program and paper indexes as in the [earlier checks](partners.md#checks-and-provenance) for common stochastic maps, slack transfers and convex mixtures. I checked references and citations in the offline academic graph under arXiv 1401.3146 and [the published identifier](https://doi.org/10.1109/ISIT.2014.6875280). The graph did not resolve the early Blackwell DOI to a corpus record. Coverage is incomplete and priority remains open.
