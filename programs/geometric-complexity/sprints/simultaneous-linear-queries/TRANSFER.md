# Proposed transfer from simultaneous queries to cancellation costs

[Scientific brief](SPRINT.md) · [Geometry decision model](../../CONTROL.md)

**Pre-launch argument for independent review.** This combines RECURSE's [weighted exposure (12)](../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/path.md), [price columns (5) and lift argument](../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/register.md) and [iteration (19)](../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) at `be8ae202d2767d403717fbb980b57bfb49e5ab01`. The proposed change uses all vectors of small integer weights in place of signs, with one fixed storage budget. This note gives the argument to test. The query lower bound remains open.

## Statement

Let $`u=\lfloor n/5\rfloor\ge128`$, $`K=u^4`$, $`r=\lceil 5\log_2 u\rceil`$, $`b=\lfloor n/(2r)\rfloor`$. For any dictionary of at most $`u^3`$ real $`u\times u`$ matrices, the cost at $`a\in\{0,\ldots,K-1\}^u`$ is the least number whose span contains $`E_a=\{az^\top:z\in\mathbb R^u\}`$. Take an infeasible cost as infinity. Write $`T(u)`$ for the minimum worst-case cost. Zero padding is harmless. The coordinate basis gives $`T(u)\le u^2`$.

Write $`C_m`$ for the hull of the singles and unordered distinct pair products of all $m$-bit words. Prices are linear objectives, maximized over this hull. Let $`G(m)`$ minimize physical binary maxima computing its support at every real price with arbitrary signed affine operations, acyclic sharing and bypasses. Let $`V(m)`$ minimize the total number of inequalities in arbitrary real lifts of $Q$ and $`R=C_m+Q`$, where $Q$ is any nonempty polytope in that space. Equations are free, projections affine and fibers possibly unbounded. Claim separately

```math
              G(n)\ge b T(u),\qquad V(n)\ge b T(u).                 \qquad (A)
```

## Common restriction

Fix $`H=G`$ or $`H=V`$. If $`2H(n)\gt u^3`$ then (A) follows from $`b\le u/2`$ and the coordinate bound. Otherwise start from a minimum. At a stage of length $`m\ge n/2`$ let the current cost be $`N\le H(n)`$. Both cases below use a dictionary fixed by the current representation **before** the query. There are at most $2N$ matrices.

Choose two disjoint banks $x,y$ of $u$ bits each and $r$ more bits for an unsigned integer $U$. They fit since $`r\le u/2`$ and $`n\ge5u`$ in the stated range. For each $a$ and $`\|z\|_1\lt1`$ use the price $`w_a(z)`$ obtained by reducing squares of bits and dropping constants in

```math
            -d^2+d\, z^\top y,\qquad d=a^\top x-U .
```

All retained words, including unused bits, have a unique extension with $d=0$ because $`u(K-1)\lt 2^r`$. Every nonzero discrepancy loses strictly by integrality. Thus the exposed face projects onto the whole $`C_{m-r}`$ by retaining the other singles **and all their pairs**. Call this projection $P$. The linear extraction $X$ of the $x,y$ pair prices gives
$`X(w_a(z)-w_a(z'))=a(z-z')^\top`$.
Differences within any nonempty open patch of the allowed $z$ span the required space after extraction. This is why a single list must pay for all the output coordinates.

## Signed circuit

Divide the circuit at price $`tw`$ by $t$ and send $`t\to+\infty`$. This deletes biases and any uniformly bounded absolute error, without increasing the count. Write the homogeneous gaps as $`g=Bw+A[g]_+`$ with $A$ strictly lower triangular. This follows by retaining one input of each maximum and adding the positive part of the difference. If $`Bw=0`$, every gap vanishes along the line through $w$, and the output is linear there. The hull is full dimensional by testing the zero word, singletons and pairs, so its support is linear on no nonzero line through zero. Hence $B$ has a left inverse $J$.

Take the two matrices $`XJe_i`$ and $`XJ(e_i-Ae_i)`$ per gate $i$. For each $a$ choose a nonempty open patch of $z$ with all gap signs fixed, including identically zero gaps. Such a patch exists by finite piecewise linearity. Throughout it,

```math
 Bw=\sum_{g_i\lt0} g_i e_i+\sum_{g_i\gt0} g_i(e_i-Ae_i).
```

Apply $XJ$ and subtract two prices on the patch. The list with one matrix per strict gate spans $`E_a`$. Therefore some query forces at least $`T(u)`$ strict gates at one price. At that price take the one-sided directional derivative in $`P^\top v`$ for an arbitrary child price $v$. A strict gate keeps its winning derivative, a tie takes the maximum of both derivatives. Compute each derivative once and share it at every consumer. The derivative of a finite maximum of linear functions is the maximum directional score of its winners. Hence the new circuit gives the entire smaller support for all $v$, using at most $`N-T(u)`$ maxima.

## Two arbitrary lifts

Work on the direction spaces of the affine hulls of the current two lift polyhedra. Let $L$ send a common price to the pair of pulled-back linear objectives on these spaces. It is injective because $R$ contains a translate of the full-dimensional $`C_m`$. Fix a left inverse $J$. For every inequality take its normal restricted to the corresponding direction space, extended by zero on the other one. Map that normal through $XJ$ to make one dictionary matrix per physical inequality.

For each $a$ choose a nonempty open patch of $z$ on which both projected optimizing faces are fixed. There are finitely many vertex comparisons. Keep the full preimage of each winning face. In each lift the objective is in the span of the normals tight everywhere on this preimage. Indeed, average a witness of positive slack for each remaining row, or take any winning point if there are none. A direction annihilating all the tight normals permits small steps of either sign there. Optimality forces its objective change to vanish. This argument requires no lifted vertex or fiber bound.

Apply $XJ$ and take differences on the patch. One list of those tight rows from the two lifts spans $`E_a`$. Some query requires at least $`T(u)`$ rows. Impose optimality at one price by free equations and replace those rows by equalities. The winning face of $R$ is the sum of the winning faces of $`C_m`$ and $Q$ at this price, since their support deficits add. Applying $P$ gives a valid pair for the entire smaller hull at cost at most $`N-T(u)`$. This proof uses no conversion from arbitrary lifts to circuits.

## Iterate and audit

At every step build a fresh dictionary and then select a demanding query. Perform only its restriction. Replacing the whole representation by a cheaper one between steps is allowed. An increase must be paid and the storage cap rechecked. Along $b$ consecutive steps the length stays at least $`n/2`$ and the cost falls by at least $`bT(u)`$ in total. Nonnegativity gives (A). No costs from sibling queries are added.

Since $`b=\Theta(n/\log n)`$ and $`u=\Theta(n)`$, a quadratic query bound would yield $`\Omega(n^3/\log n)`$ separately for both models. Check especially the order of choices, faces with many ties, zero weights, counting physical rows only once and the large-budget case. The converse need not hold. A cheap abstract dictionary need not come from a circuit or from any pair of lifts.
