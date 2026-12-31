# Which projected faces are forced at an ineligible tie?

**Supervisor test · faces · author candidate.** Fix the [tagged model](../../../SPRINT.md) at one length. Write $U=U_n$, $D=D_n$ and let $T(w)$ be the distinct winning words. A pair satisfies (1) if both full face inclusions hold at every real price with exactly $k$ winners. Write $h$ for support. Take any first price $v$ with $`|T(v)|\gt k`$, including zero, and any **linear** map $P$ on output space. The following are equivalent.

1. For every pair satisfying (1), $`P(R^v)=P(U^v)+P(Q^v)`$.
2. Each vertex of $`P(U^v)`$ has at least $k$ preimages among the words of $`T(v)`$ under $`x\mapsto P f(x)`$.

The assertion concerns equality of the projected polytopes, equivalently all their support values or all their maximizing faces. No claim is made about the unprojected preimages of projected faces. If $`|T(v)|=k`$, equality already holds for every map by (1).

In fact, for one secondary direction $d$, the identity

```math
 h_{R^v}(d)=h_{U^v}(d)+h_{Q^v}(d)                    \qquad (A)
```

is forced exactly when $`(U^v)^d`$ has at least $k$ words. For any finite collection of failures of this condition, starting from **any** pair satisfying (1), a single change can make the left side strictly smaller at all the selected tests. A second change from the starting pair makes it strictly larger at all the tests. Each change costs at most $`4D`$ extra inequalities per test. The statement allows arbitrary real coefficients and does not keep the old negative faces fixed.

## What survives by continuity

For any price with at least $k$ winners, take a subset of $k$ winners. Add a positive multiple of its [canonical exposing price](../tickets/uw-check/review.md). The subset ties and all other words lose. Letting the multiple decrease to zero gives scalar equality by continuity. This includes zero and uses (1) only at eligible prices.

For sufficiently small $`t\gt 0`$, each of the three polytopes $X$ has

```math
 h_X(v+td)=h_X(v)+t h_{X^v}(d),\qquad X^{v+td}=(X^v)^d.
```

Finiteness of the vertex sets preserves strict losses. If the secondary winner count is at least $k$, scalar equality holds at both prices. Subtraction proves (A). If condition 2 holds, every projected supporting direction exposes a face containing a projected vertex with at least $k$ preimages. Apply (A) to $`d=P^\top z`$ for each such direction $z$ and use separation. Conversely, a projected vertex with too few preimages is uniquely exposed by some $z$ in the projected space. Its pullback is exactly a test for the failure below.

## A change confined to prices with too few winners

Suppose $`X=\{x:f(x)\in (U^v)^d\}`$ has fewer than $k$ words. Choose $`s=d+cv`$ with $c$ sufficiently large that the global winners of $s$ are exactly $X$. Indeed, outsiders to the first face have a strict deficit at $v$, and within the face only the secondary comparisons matter. At $v=0$ use $s=d$. Fix $`x_*\in X`$. The minimum $`\gamma`$ of $`s\cdot(f(x_*)-f(y))`$ over $`y\notin X`$ is positive.

For nonzero $v$, the prices $v,s$ are independent since the second exposure is proper. Complete these prices to a basis with $`e_1,\ldots,e_m`$. At zero omit $v$ and complete $s$ alone. Write a general price in these coordinates as

```math
 w=\alpha v+\beta s+\sum_j t_j e_j .
```

At zero the $`\alpha`$ term and its comparison below are absent. Use a positive $L$ large enough that for every $`y\notin X`$,

```math
 \sum_j |e_j\cdot(f(x_*)-f(y))|\lt L\gamma .
```

Take two polytopes $A,B$ specified by these support functions in the price coordinates above.

```math
 h_A(w)=\max\{-\alpha,-\beta+L\|t\|_\infty\},\qquad
 B=\mathrm{conv}(A\cup\{0\}).
```

Indeed each coordinate functional represents an output vector in the dual basis. Take the convex hull of the vectors representing the listed linear forms, using both signs for each transverse coordinate. There are $`1+2(D-2)`$ forms when $`v\ne 0`$ and $`2(D-1)`$ otherwise.

If $`h_A(w)\le 0`$, the coefficients satisfy $`\alpha\ge 0`$ when present and $`\beta\ge L\|t\|_\infty`$. If $`\beta\gt0`$, every $`y\notin X`$ still loses to $`x_*`$. Its deficit from the first term is nonnegative, its deficit from the second at least $`\beta\gamma`$, and the transverse error has magnitude strictly smaller than that. Thus fewer than $k$ words win. If $`\beta=0`$, the transverse term vanishes, leaving zero or a positive multiple of $v$. These prices have more than $k$ winners, and $`h_A(w)=0`$ there.

Consequently every eligible price has $`h_A(w)\gt0`$, so the **whole** faces $`A^w,B^w`$ agree. Every price with at least $k$ winners has $`A^w\subseteq B^w`$. At the designated $v$, both supports vanish. Among the forms of $A$ only the transverse family wins there, including all signs. At $d=s-cv$ each winning form reads $-1$. Hence

```math
 h_{A^v}(d)=-1,\qquad h_{B^v}(d)=0 .
```

## Paying for the change

For a finite list of tests with fewer than $k$ secondary winners use the corresponding $`A_i,B_i`$. Choose a common scale $M$ larger than the greatest absolute initial discrepancy in (A). Add $`M\sum_i A_i`$ to $R$ and $`M\sum_i B_i`$ to $Q$ by Minkowski addition. At eligible prices the added faces agree term by term, preserving both inclusions, including all ties. At the first price of each test, every added term changes the discrepancy by a nonpositive amount, and its own term changes it by $-M$. Swapping the two additions gives the other strict sign. This proves the asserted necessity even for a single test and the finite simultaneous version.

Use one nonnegative barycentric variable per listed point and free normalization equations. Product with the old lifts works with arbitrary affine images and unbounded fibers. The extra row counts are at most $`4D-5`$ per nonzero first price and $`4D-3`$ at zero. This preserves polynomial budgets up to an additive polynomial for polynomially many tests. There is no bit bound on the scales for arbitrary real data. The two strict signs use different pairs. No failure against the full-sum requirement is claimed.

## Comparison and exact checks

[CONES, §3](../tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) uses exactly $k$ preimages over each pyramid vertex. [TRANSFER, §4](../../../TRANSFER.md#4-one-growing-list-size-retains-the-original-problem) is the zero-first-price prefix example. [EXCHANGE, §§1 and 5](../tickets/uw-exchange/limits.md) uses the closure of secondary tests and studies a fixed negative face. Its [closed-cone change](../tickets/uw-exchange/closed.md) witnesses two failures on whole chosen cones without prescribing projected directions. The [launch test](2026-12-31-172418-launch.md) chose one word at a nonzero first price. The present test specifies the projection in advance, allows arbitrary secondary multiplicities and zero first price, and controls signs across different tests. It does not force a single common decomposing point. Priority and independent review are open.

[Exact replay](projected_faces.py) uses all 87 display coordinates for $n=2$. Let $v$ be minus the pair price. The direction of the first single selects one of the three winners, while its negative selects two. At zero, minus the sum of both singles selects only the zero word. The two changes together, starting at $`R=U_2,Q=\{0\}`$, give discrepancies $-1,-1$ at unit scale. Both changes preserve the secondary support equality in the two-word direction at $v$. The script checks the actual winning generator sets on 36 eligible price tests including the six canonical masks. For $n=3$ a residue indicator projection has endpoint multiplicities two and three, and each interior value has just one preimage. All four endpoint refinements to the prescribed size pass. Requiring $k$ preimages at interior points would be too strong.

[Lean](ProjectedFaces.lean) checks subtraction along the ray, the strict cone comparison, collapse of the transverse coordinates and the signed accumulation inequality over the reals. It reports only `propext`, `Classical.choice` and `Quot.sound`. The basis choice, support realization, exposure, cost count and application are hand proofs.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/projected_faces.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ProjectedFaces.lean"
)
```
