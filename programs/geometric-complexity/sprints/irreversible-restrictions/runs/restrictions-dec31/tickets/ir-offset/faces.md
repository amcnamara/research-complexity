# The offset test always contains changes of counting scale used by a child

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author extension of [the centered test](moments.md) at `e0727cb8fe46d92848596d9a89310a4830a3c2e0`. Unrestricted rates **Open**.

For a single split of an arbitrary exact parent with $m=n+1$, take $E$ in (13) over **all generic prices**. Include both orientations when testing both children. Let $`N(C_n)`$ count nonempty faces including the whole hull of singles and pairs. Put

```math
 b_n=\max\{D_n,\lceil\log_3 N(C_n)\rceil\},\qquad
 D_n=n(n+1)/2 .
```

There is a full right fixing with child space $U$ in (11) such that

```math
 \dim E\ge b_n,\qquad
 \dim(E\cap U)\ge b_n-1.                                      \qquad (20)
```

The same statement holds for a full left fixing by reversing the line. For the right fixing the original orientation suffices. Use a tilted center with the offset dominating all other coordinates, as specified below. Neither the graph nor any child needs to be minimal.

The [reviewed face family](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`, Sections 1 and 3, gives $`N(C_n)\ge(\lceil n/2\rceil !)^{\lfloor n/2\rfloor}`$ for $`n\ge2`$. Thus the intersection lower bound has order at least $`D_n\log D_n`$. It measures independent directions already available inside a complete derivative. The two separate assertions of (20) alone say nothing about intersection **between** children. For the [zero-buffer example](moments.md#the-obstruction-at-additive-linear-cost), the children coincide, all of (20) comes from centered off-wall changes alone, and exactly one test dimension lies outside their shared space. For the [transferred switch](moments.md#the-version-with-a-necessary-first-switch), (18) bounds that surplus by three on each child and gives common intersection at least $`b_n-6`$. Its tails separate on every strict dominance margin sufficiently near the tilted centers by (8)–(10), so the same projected derivatives apply. Alternatively its unit-center bounds (18) apply directly once the universal bound on $`\dim E`$ is known.

## Counting with arbitrary functions of pair prices

Consider any full derivative vector $`\Phi(v,F)`$ from (11), with retained singles $v$ and pair prices $F$. Its scalar is $`h_n(v,F)`$ via the same $c$ and a linear term. Let $`S\subseteq U`$ span the columns of

```math
 D\Phi(v,F)-D\Phi(v',F)                                       \qquad (21)
```

over generic choices, using the **same** $F$ within each difference. Any finite exceptional hyperplanes can be avoided. All feasible open pairs remain accessible since they are open in the common variables. Then

```math
 \dim S\ge b_n,\qquad cS=\mathbb R.                            \qquad (22)
```

First, the same gradient argument as (14) at fixed generic $F$ gives $`\dim S\ge D_n`$ by varying the winner over zero, singletons and pairs. For this purpose a strict derivative slot that passes its gap is a linear dependent step, a strict zero slot is zero and a tied slot is an actual positive part. A change of winner proves the last assertion of (22).

For the counting term, a row $\rho$ annihilating $S$ gives a reading of the form

```math
 \rho\Phi(v,F)=t v+g(F)                                      \qquad (23)
```

for one fixed linear row $t$. Indeed for generic $F$ the field gradient is the same throughout all open field cells. Continuity gives one affine function of $v$. Its linear part is independent of $F$ because evaluating at $`(\lambda v,F)`$, dividing by $\lambda$ and passing to $`\lambda\to+\infty`$ gives $`\rho\Phi(v,0)`$ by homogeneity. The intercept is $`\rho\Phi(0,F)`$. Continuity in $F$ extends (23) to every $F$, including nongeneric prices with many tied words. The converse follows by differentiation of (23) at generic points, including all pair columns.

Only for this count, permit every function of $F$ alone as a free input. Use the simultaneous substitution of (11) modulo those functions and linear prices. By (23), the dimension of the entry functions in that quotient is $`\dim S`$. A basis chosen in gate order therefore gives a computation with $`\dim S`$ comparisons in the enlarged model. Each dependent entry is substituted at all consumers. The coefficients of signals and of the single prices remain **constant**. No multiplication by functions of $F$ is supplied.

At an arbitrary price record the signs of those gaps, including ties. For derivatives with respect to single prices alone, every free function of $F$ has derivative zero, even if that function is discontinuous in $F$. A ternary record therefore determines the output response in every direction $`(u,0)`$ by the ordinary strict and tied rules. This response is $`\max_x u\cdot x`$ over exactly the winning words. For any proposed word $y$, take $`u_i=2y_i-1`$. The word $y$ has a strictly larger score than every other word under that probe. Thus the responses recover membership of every word in the original face, hence the face itself. It follows that

```math
 N(C_n)\le 3^{\dim S}.
```

This proves (22). The count uses one graph for all pair prices. Allowing a different graph or coefficient row at each $F$ would invalidate the fixed record readout. The free functions used in this lower-bound test would require payment if used to rebuild an actual child.

## Transferring the rank to offset lines of the same graph

Use $`X(p,s)`$, $`r^\pm(p)`$, $`d_s`$, $c$ and the paired differentiation $\partial$ of [equations (12)–(13)](moments.md#a-centered-sum-on-each-real-line). In particular $`c d_s=1`$. For $p=(a,b,J)$ and $`p'=(a,b',J)`$ generic, the columns of

```math
 (I-d_s c)\big(\partial r^+(p)-\partial r^+(p')\big)            \qquad (24)
```

belong to $E$. Indeed (12) gives the difference of two left matrices minus the difference of two moment matrices after the projection. The term proportional to $`d_s`$ vanishes, and $c$ already kills those two remaining differences. The probes may be added to the same slice in (13).

Choose $`q=(a_0,0,0,s_1)`$ with generic $`a_0`$ and $`s_1`$ so large that $`s_1\gt\max_x a_0\cdot x`$ and all readings use the far right formula on a neighborhood. This is possible by the uniform threshold on bounded prices. Use the child $`\Phi`$ at $q$ in directions $`(v,v,F,0)`$. The output derivative is $`h_n`$ on the whole retained price space.

All full-dimensional linear formulas of $`r^+`$ incident at $`(a_0,0,0)`$ have the same $a$ columns. Indeed the formulas agree there by continuity. Choose $`a_0`$ avoiding the finite proper hyperplanes where two different $a$ rows would agree. Shrink the neighborhood to exclude every nonincident cell. Therefore the local field $a$ enters through a single fixed matrix $L$,

```math
 r^+(a,b,J)=L a+\psi(b,J)
```

locally, with $\psi$ piecewise linear and homogeneous around zero. For example subtract $La$ and use continuity along segments parallel to the $a$ variables. The remaining finitely many formulas have no constant term and no $a$ dependence. Consequently $`\Phi(v,F)=Lv+\psi(v,F)`$ using the homogeneous extension along rays. This holds also on ties by continuity.

For the two gradients of (21) take $`a=a_0`$ and small $`(b,b',J)=\epsilon(v,v',F)`$ with $`\epsilon\gt0`$. Then the paired matrices in (24) are exactly the two child gradients of (21). Any extra exceptional equalities in (13) may be avoided by small common perturbations of $a,J$ and independent perturbations of $`b,b'`$ within these open cells. The matrices do not change. Thus

```math
 (I-d_s c) S\subseteq E,\qquad S\cap\ker c\subseteq E\cap U.    \qquad (25)
```

The projection loses no dimension on $S$. At any gate strict at $q$ the derivative reading is linear in earlier derivative readings and raw prices. This gives a linear relation on the corresponding rows of every matrix in (21). More directly, choose the **first** gap in the parent order with nonzero raw coefficient on $s$. Such a gap exists since the output offset slope changes. Its earlier readings are independent of $s$. Its own sign is strict at $q$ for $`s_1`$ large enough. On the two distant tails its positive part has slope difference equal to the absolute value of that raw coefficient. Hence $`d_s`$ has a nonzero coordinate at this gate and zero earlier coordinates. On $S$ that same coordinate is a fixed linear combination of earlier ones by strictness at $q$. This excludes $`d_s`$ from $S$. The kernel of $`I-d_s c`$ is exactly its span. Equations (22) and (25) now give (20).

## What this adds and what was checked

The face recovery in [the earlier review, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md#3-the-scalar-circuit-constant--confirmed) already uses single-bit directions. Its sharper encoding of ties uses resolved homogeneous forms on the original price space. The deduction here uses the ternary bound so that (23) can admit arbitrary extra functions of the pair prices. Equation (25) then places that cost inside the subspace measured by actual offset probes. The [index and source comparison](moments.md#scope-and-replay) applies. Priority and independent review remain open.

[Faces.lean](Faces.lean) verifies the strict separating probe for all binary words, recovery of membership from a maximizing response, and the ternary count given a common readout and distinct winning sets. On Lean 4.19.0 the three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Together with [Arrays.lean](Arrays.lean) this checks the finite count and the linear dimension induction on their stated premises. The functional substitutions, sign record readout, local extension, genericity, rank transfer and all cost applications remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-offset
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Faces.lean"
)
node graph/github_math.cjs "$d/faces.md"
```
