# Common bounds do not force quadratic activation

**TRANSFER · author candidate for [faces](../../../../../../OBLIGATIONS.md).** The address construction survives *arbitrary* alternative nonnegative combinations. Each inequality has one bound independent of the query. At a prescribed maximizing face, all unselected inequalities can be made slack simultaneously. This settles the question left by [the parent](https://github.com/amcnamara/research-complexity/blob/fd22a0dc285161cc5b7536322fb54bbb0212f3d4/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-transfer/addresses.md). The unrestricted cost of an exact pair stays open.

## Three distinct conclusions

Use all primary register prices of [equation (1)](heights.md), including every output orthant, zero coefficients, boundary ties and the origin. Charge fixed real inequalities in lifts with affine projections, free equations and possibly unbounded fibers. Active means tight throughout the **whole** optimizing preimage. For the correlation hull $`C=C_m`$ write $`K=C_{m-r}`$ for the hull on the retained bits. The positive lift represents $R$ and the other term is $Q$. At a primary test the number of active rows is $`O(u^2\log\log u/\log u)`$ even summed over the two constructed lifts.

| Guarantee | Total printed rows | Limit |
| --- | --- | --- |
| [Fixed bounds](heights.md) with $`C+Q\subseteq R`$ globally and equal supports, face affine hulls and closed normal cones at every primary price | $`o(u^{5/2})`$, within the cubic cap | A retained triangle of points already defeats the summand identity for the first example. |
| [Attachment of a supplied child](retained.md), preserving the full projected faces and copying the active rows of that child at every retained perturbation | Actual child lift sizes **once** plus $`o(u^{5/2})`$ | Exact at all these prices if the supplied child is exact. A single register pair breaks it elsewhere. The cheap unconditional example is exact for all retained forests and every sign pattern made positive by bit complements. |
| [Genuine all-price completion](completion.md) of the first example with exactly its primary active sets | $`2^{\Theta(u)}`$ for this fixed $Q$ | At least $`(3/2)^{m-2u-r}`$ rows survive every primary restriction of **any** exact positive lift with this $Q$. This example exceeds the printed budget. |

The first proof makes a wrong high digit expensive even for pair tables inconsistent with any joint distribution. A supporting slope accounts for the change in the native register price. The remaining surplus absorbs deviations of address means. Quadratic costs on the addresses then pay for all mass sent to a wrong address, even when sign cancellation leaves the price unchanged. This is what permits one common system of bounds and the strict witnesses. The last proof uses an additional lift whose projection contains those witnesses in its interior. A large total cost can therefore coexist with the same small primary active sets in a true pair.

## What is still missing

A quadratic loss per restriction would give $`\Omega(n^3/\log n)`$. Neither a failure for this specific $Q$ nor an expensive exact completion proves that loss for an arbitrary inexpensive lift. [Equation (11)](completion.md) uses a common negative winner on the projected box. Even the extension with $J$ winners loses a factor $J$. There is no such small-winner assumption in the physical question.

A concrete next test avoids that assumption. In any exact representation, take the interior primary price for $`a=e_i`$ and $z=0$. On its correlation face the low bit $`U_0`$ equals $`x_i`$. For any spare retained label $b$, every retained price $v$ and every real $t$, a **fixed pair** must satisfy

```math
 h_{R_w}(P^\top v+t e_{U_0 b})-h_{Q_w}(P^\top v+t e_{U_0 b})\space
       =h_K(v+t e_{x_i b}).
```

Here $P$ retains all nonregister singles and pairs, and the subscripts on the coordinate vectors indicate pair entries. This follows on every word and by the full exposed-face sum law. The dependence on $i$ changes the required pair on the right while using the same register coordinate on the left. Test these identities together for all $`i,b`$ and both signs, allowing the negative optimizer to change at every price. The attached example shows why the slice $t=0$ can already be correct after attaching the child once. One would still have to force a new cost for arbitrary lifts and all redesigns, or realize the missing register directions cheaply. At the printed cap no proof of either conclusion is given here.

## Transfer and controls

The [two earlier reductions](../slq-transfer/transfer.md) apply independently with $`u=\lfloor n/5\rfloor`$, $`r=\lceil5\log_2u\rceil`$, $`b=\lfloor n/(2r)\rfloor`$ and [the unrestricted query cost](../../../../SPRINT.md). The graph counts physical binary maxima with signed affine wiring, reuse and bypasses. A fixed uniform absolute error on the **entire** price space vanishes after scaling to infinity. The graph proof still needs its own triangular equations. The positive argument counts only rows of a lift of the actual sum. Neither construction of lists nor the in-budget containments supply a physical upper bound.

| Model | Lower bound | Ceiling on this right-hand side |
| --- | --- | --- |
| Physical signed graph, exact or uniformly bounded error | $`G(n)\ge bT(u)`$ | $`bT(u)=O(n^3\log\log n/\log^2 n)`$ |
| Exact fixed pair and its positive term alone | $`V(n)\ge P_+(n)\ge bT(u)`$ | $`bT(u)=O(n^3\log\log n/\log^2 n)`$ |

The [original review](https://github.com/amcnamara/research-complexity/blob/bdbe4b7ebf9e985aafd91182e8954164729638d0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-check.json) covers the two original bounds on $`G,V`$. The stronger positive-only transfer is an author proof. The [separate query review](https://github.com/amcnamara/research-complexity/blob/599a7aa90d2d174f714a2add102191ac778323e7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-check-query.json) confirms the upper rate at the CONSTRUCT pin. Neither review covers this follow-up. The quadratic query claim was already refuted. The lower targets $`\Omega(u^2/\log u)`$ and $`\Omega(u^{3/2})`$ remain compatible with the upper bound. This work implies no class separation.

The controls use one common list to recover every output exactly for arbitrary real $W$ from at most $`u^3`$ fixed coded scalar measurements. The dictionary precedes the query. Selection and coefficients use only that dictionary and the query, with unlimited precision and no free access to $W$.

1. The coordinate dictionary gives one output with $u$ readings. Up to $`u^2`$ whole queries can be tabulated at $u$ rows each.
2. Counting lists independently already pays $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt(u^4)^u`$ eventually.
3. At $`h=\lfloor u/2\rfloor`$ the union of the bad events for a single output has grid fraction at most $`u(u^3)^h(u^4)^{h-u}\lt1`$ eventually. Each list spans at most $h$ dimensions of possible input vectors in that column, so projection to pivots gives the bound. This forces $`u(h+1)/q`$ readings if each stored matrix meets at most $q$ columns, allowing $`q=u`$. To make (2) of the [proof](heights.md) fully dense, add a fixed offset matrix to every alternative avoiding the finitely many forbidden entry values and zero. Use the offset itself as a single additional constant-address group with output form $`-\sum_i r_i`$. The cancellation holds on every output on that common list. Storage and activation rates are unchanged.

See [comparisons and checks](checks.md) for the historical inputs, novelty limits, formal boundary and replay commands.
