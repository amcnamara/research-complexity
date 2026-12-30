# Thin cells, tied inputs and the price of recoding

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · Author audit, with prior exposure to the proof

**Decision.** The historical polynomial-box count survives thin cells, including equality-only branches. The [new count](reflection.md) needs only centers and integer reflections. The [group construction](groups.md) then gives the leading constant $`1/2`$ at radius $n$. The constant depends on price units. Below, even an integer change of determinant one can leave one maximum sufficient on the entire prescribed box. The [finite depth comparison](depth.md) charges a different resource.

## Audit of the historical finite count

I used [slices.md](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/slices.md), [grid.md](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) and [prices.md](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/prices.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The lattice, midpoint and counting conclusions are distinct. No independent CHECK status is asserted.

Let $b$ be the number of simultaneously priced copies, $t$ the number of selectors and $`m\ge2`$ the payload length. Put

```math
d=btm,\quad H=2048d^4m^2,\quad K=16dmH,\quad W=2mK,\quad
\alpha=H/W,\quad R=2(m^2+1)K .
```

**Lattice sections.** Intersect each weak branch with $`[0,W]^d`$. In a current affine flat $E$ with integral base point and lattice coordinates, let its section be $C$ in those coordinates, of ambient dimension $s$. Stop at a point, or when every translate of $`(\alpha/2)C`$ meets the lattice. Otherwise the missed translate has lattice width at most $`32s^3`$ in some nonzero integral direction. This follows already from the explicit estimate quoted on [page 2 of Averkov et al.](https://arxiv.org/pdf/1911.03511#page=2), or the historical elementary proof. The convex body hypothesis is harmless for a lower-dimensional compact section. A missed compact translate has positive distance to the closed lattice, so it can first be thickened slightly and the resulting width bound restricted back. Drop empty sections.

Divide the direction by its gcd and slice at integer levels. Each child admits affine lattice coordinates since a primitive row completes to a unimodular basis. There are at most $`1+64s^3/\alpha\le1+H`$ children. Charging a flat of dimension $s$ by $`(H+1)^s`$ pays for all children. Thus even mixing leaf dimensions costs at most $`(H+1)^d`$ per entire branch. The tree is fixed before looking at which order cubes it meets.

**Where parity enters.** At a stopped positive-dimensional section, choose any integer $p$ in it and any real $z$ in it. In intrinsic coordinates find an integer point $a$ of

```math
\tfrac12(p+(1-\alpha)z)+\tfrac{\alpha}{2}C .
```

Then $`z'=2a-p=(1-\alpha)z+\alpha y`$ for some $y$ in the section. These affine identities persist through a translated lattice chart because the coefficients sum to one in each identity. In the original coordinates $`z'`$ is an integer point congruent to $p$ modulo two, its midpoint with $p$ is $a$, and its coordinate distance from $z$ is at most $H$. At a point leaf use $`p=z'=z`$. This justifies a tested chord even when the real vertex to be decoded is irrational. Rounding an arbitrary real endpoint would not preserve the inequalities.

**Midpoint.** For one copy use the single-split score of [the reflection argument](reflection.md#single-split-at-quadratic-radius) with multiplier $K$ instead of three and variable cross entries $`-z_{ij}`$ instead of the scaled negative odd levels. The one-selector empty-payload value is $`(m^2+1)K`$ and every other selector count falls strictly below it throughout this nonnegative box. At the array $U$ of odd levels times $K$ the prefixes tie. At $`p\in U+[H,2H]^d`$ only empty payloads win, with a margin of at least $H$ over each nonempty choice. The selector ties remain. Let $e$ be the excess over the empty value. Evaluating the midpoint winner at the two endpoints gives $`2e(a)\le\max(0,e(z')-H)`$. This also holds for the sum of the nonnegative excesses, since subtracting the margin on each positive contribution removes at least the smaller of the total and $H$. Thus a convex addition cannot reduce the second difference below $`\min(H,e(z'))`$. The circuit is affine on the chord by topological substitution of the same winning slots at every gate, including ties. Unit errors allow at most four, forcing $`e(z')\le4`$. This bounds every copy, both for coordinatewise tests and for a single sum. Nothing is inferred from multiplying a finite price by an unbounded scale.

**Tight rows.** Each of the $d$ nonempty prefix slacks, the prefix sum less $K$ times the squared prefix length, is at least $`-4-mH\ge-2mH`$ everywhere on the real leaf by parity transport, and at most $`2mH`$ at $p$. A minimizing vertex of their sum exists by compactness. After adding $`2mH`$ per slack the sum there is at most $`4dmH`$, bounding each original absolute slack by that same quantity. Successive differences put each vertex coordinate within $`8dmH=K/2`$ of the corresponding center. This is strictly inside the box and uniquely identifies its order array.

Restrict every tight comparison to the direction space of $E$. If their rank were below $s$, a common nonzero kernel vector would permit small motion in **both** signs, since all other inequalities have slack and there are finitely many. This contradicts extremality. The rank is measured in the ambient flat even when the leaf has smaller dimension. Thus there are at most $`\binom Gs`$ eligible vertices, using the empty basis at $`s=0`$. A choice of $s$ original coordinates is injective on $E$ by row rank. Each cube contributes at most $`(H+1)^s`$ integer points there. Sum over the fixed tree, and then over at most $`2^G`$ physical branch strings. Dividing by the $`(H+1)^d`$ integer points per cube gives

```math
(m!)^{bt}\le 2^G\max_{0\le s\le d}\binom Gs .
```

This verifies the argument for $`R=65536d^5m^3(m^2+1)`$ with arbitrary real biases and no dimension or minimum cell-width promise. For the balanced split the log of the binomial is $`O(d\log\log(4n))`$ when $`G\le bn^2\log_2 n`$, giving leading constant $`1/4`$ uniformly in $b$. This is an incidence count, with no computational requirement to enumerate the cubes.

**Adverse slice.** In the plane $`(u,v,2u-v+1)`$ inside $`[0,12]^3`$, impose both signs of $`u-v-1`$ as weak comparison rows, and $`v\ge2`$, $`u\le6`$. Multiply any row by an arbitrary positive real, for instance $`\sqrt2`$. These affine comparisons are realizable against zero. Their joint branch is a line segment. At $`(3,2,5)`$ the two opposite rows have rank one, but the third tight row raises it to two. The point $`(5,4,7)`$ has the same parity and the midpoint $`(4,3,6)`$ is legal. The latter point and the first have a nonintegral midpoint. Reflecting the second endpoint through the first also exits the branch. The new proof uses reflection only after certifying its slacks, whereas the historical proof finds a chord without extrapolation.

## What survives a change of coordinates

For $`C'=TC_n+c`$ with rational invertible $T$, let $`L\ge1`$ clear the denominators of $`T^{-\top}`$ and set $`J=LT^{-\top}`$. Then

```math
h_{C'}(Jw)-c\cdot Jw=L h_{C_n}(w).
```

This is a common chart. Subtraction and division by $L$ are free affine gates and reduce unit error to $`1/L`$. Each maximizing point is carried by the same affine bijection, including ties. An original radius $R$ therefore needs at most $`\|J\|_{\infty\to\infty}R`$ in the new integral coordinates, or the smaller actual maximum on the probes. A chart offset adds its infinity norm. Dense wiring costs $`O(D^2)`$ entries with the cleared coefficient and index bit lengths. In a two-coordinate shear $`(x,y)\mapsto(x+3y,y)`$ the pulled prices are $`(a,b-3a)`$, requiring factor four for the whole box. A fixed box and unchanged absolute error can lose even a matching segment under scalar shrinkage by $`1/(4B)`$ at radius $B$.

### A stronger failure with no denominators

Fix $`D=n(n+1)/2`$ and any integer $`B\ge1`$. Put $`M=2B+1`$. Use the all-ones first row of $T$ and rows $`M^{i-1}\mathbf1^\top+e_i^\top`$ for $`2\le i\le D`$. Subtract multiples of row one to see determinant one. For integer $w$ of norm at most $B$ let $`a=\sum_{i=1}^D M^{i-1}w_i`$. The pulled price is

```math
T^\top w=(a,a+w_2,\ldots,a+w_D).
```

If the last nonzero position is $`k\ge2`$, then $`|a|\ge M^{k-1}-B(M^{k-1}-1)/(M-1)=(M^{k-1}+1)/2\gt B`$. If only the first entry is nonzero all components already agree. Consequently every nonzero price in this box pulls back with one strict sign. The zero and all-one words are feasible, so one physical maximum computes the exact scalar value on this entire box,

```math
h_{TC_n}(w)=\max(0,w\cdot T\mathbf1).
```

Every nonzero probe has a unique winning word. At zero the entire hull ties. The scalar formula does not reconstruct the tied face. Nor does the equality hold on all integer inputs for $`n\ge2`$. Pull back a price with $`+1,-1`$ on two singles and zeros elsewhere, for which a mixed word beats both extremes.

The inverse price map has $`w_i=v_i-v_1`$ for $`i\ge2`$ and $`w_1=v_1+\sum_{i=2}^D M^{i-1}(v_1-v_i)`$. Its maximum row sum is $`1+2\sum_{i=2}^D M^{i-1}`$. Thus the needed full pullback can grow exponentially in dimension even though every printed coefficient uses $`O(D\log(2B+1))`$ bits. This elementary positional encoding separates polynomial description length, integrality and determinant one from the small-box property. The transform is chosen once for the prescribed radius, before seeing any query.
