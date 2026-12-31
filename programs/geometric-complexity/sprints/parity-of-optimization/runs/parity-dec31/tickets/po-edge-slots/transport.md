# Where the two input slopes can change

This is an audit of the **consecutive dilations** in [the published graph](../po-edge/result.md#two-continuations) and its [radius proof](../po-edge/radius.md) at `36f62235494ea83b670c2282df818456ce933f81`, confirmed for the terminal property in [the wall review](../po-check-wall/review.md) at `56ca805054e5d2316c346e0f40436257aa7b86bd`. Keep that graph, including its integer scale, shared wires, two dilation factors and closing additions. The new question concerns its two slots on **all** strict interiors, including what the physical copies do even when inactive.

Let $G$ be any supplied valid graph in the [sprint model](../../../../SPRINT.md) with $s$ physical gates and scalar $F$. Assume $`n\ge2`$. Write $`a_x=p(x)`$, $`W_x`$ for the open strict winner cone and $`D=n(n+1)/2`$. The output polytope is $`C_n+2Q`$ with arbitrary lattice $Q$. Every true change of winner therefore bends $F$, even at a tie with additional words. Inside $`W_x`$ every full-dimensional slope of $F$ reduces to $`a_x`$ modulo two. Exact parity on **every** signed integer price, including ties, and the cost of the whole graph are retained throughout.

Use $G'$ for the published graph applied to $G$. For the two-label bound assume $G$ itself already has the terminal property. An arbitrary supplied graph can first be put in that case by the reviewed result. No assumption about the size of a graph for the target is made.

## The price maps are invertible at the published scale

Use the notation $`B_0=2^{s+2}`$, $`T=B_0^3`$, $`v_j=T^j`$ starting at $`j=0`$, $`H=1+DB_0\lVert v\rVert_\infty`$ and $`K=12H+1`$. Each formal gap is the difference of the inputs at one old maximum after choosing slots throughout the old graph. The vector $v$ is transverse to every nonzero formal gap and separates all word scores by the same base argument. For signs $`\sigma=\pm1`$ define

```math
     \phi_{\sigma,k}(u)=u+\sigma\frac{\rho(u)}{k}v,\qquad
     k\in\{K,K+1\},\qquad \phi_\sigma=\phi_{\sigma,K}.
```

Three facts about the published radius $`\rho`$ suffice.

1. It is continuous, homogeneous and piecewise linear. All its slopes are even integral, since every nonlinear operation in its signed expression starts from doubled inputs. It is positive away from the origin and the intersections of distinct formal gap hyperplanes. Indeed at any such point the least positive trial has precisely the zero gaps small. Freezing these ties to the right preserves all actual values, so all nonzero small rows vanish at the point and are parallel. The trial passes. The possible zero set thus has codimension at least two.
2. If $`\rho(u)\gt0`$, on the closed segment $`u+tv`$, $`\lvert t\rvert\le 2\rho(u)/K`$, every old comparison is locally strict or an identical tie off at most one common hyperplane. This holds also in an ambient neighborhood of the segment, using the **same** plane. In the maximizing positive trial the finitely many large gaps stay strict on the whole compact segment with a positive margin. With those choices fixed, every possible small gap row belongs to the span of the frozen small rows, of dimension at most one. This is precisely the [separation and quotient argument](../po-edge/radius.md#scale-and-separation). In particular any cut through the shorter sampled segment is unique and transverse. This applies to inactive comparisons too.
3. Along every line in direction $v$ the Lipschitz constant in its scalar parameter is at most $`10H`$. Indeed each trial value is **zero or its width** $C$, since at positive width the published minor test gives $`Z=0`$ or $`Z\ge r`$ for trial scale $r$. The gap functions have Lipschitz constant at most $H$. Each $r$ has constant at most $`2H`$, including $`16\lVert u\rVert_\infty`$ since $`DB_0\ge8`$. Each amplified gap has constant at most $`6H`$, so the width has constant at most $`6H+2(2H)=10H`$. The continuous radius is a finite piecewise linear selection from these widths and zero. Sum the bound over its linear subintervals. The large probe multipliers do not enter this estimate.

Consequently each map is strictly increasing on every such line, expanding the distance in its parameter by at least the factor $`1-10H/k\gt0`$. It maps the line onto itself by continuity and the two unbounded limits. It is a piecewise linear homeomorphism. For instance each full piece fixes the quotient by $`\mathbb Rv`$ and has positive derivative on that line, hence is nonsingular. The finitely many inverse maps on the closed images agree by injectivity. Thus intersections of codimension at least two cannot acquire a facet under pullback. Every zero of the radius is fixed, in both directions.

## The same two slots on the entire fan

In the published notation let

```math
 \begin{aligned}
 A_\sigma(u)&=F((K+1)u+\sigma\rho(u)v)-F(Ku+\sigma\rho(u)v),\\[0pt]
 U_\sigma&=A_\sigma+2B,\qquad \max(U_-,U_+)=F+2B.
 \end{aligned}
```

Here $B$ is the physical sum of the two negative entries of the signed pairs for $`A_-,A_+`$. The last identity holds everywhere by the reviewed single-cut argument. On a common full cell the coordinate of a slope pulled through a sample is $`ka_j+\sigma(a\cdot v)\partial_j\rho`$, for old slope $a$. The even dilation thus contributes zero modulo two. The odd dilation contributes the old residue, including after negation. In particular

```math
       \overline{\nabla U_\sigma}(u)=a_{\text{winner at }\phi_\sigma(u)}\pmod 2.       \qquad (1)
```

This uses the actual old winner at each displaced price. At a nongeneric point the set of nearby residues of one slot is exactly the set of labels maximizing at the displaced price. The maps are open and the full cells dense, and every maximizing vertex has an incident open cone. The two sets separately need not describe the joint pairs.

Inside $`W_x`$ at least one displaced price still selects $x$ on every full cell. If the other selects $y\ne x$, the intervening cut is an actual $xy$ wall. Its identity is unique locally. Indeed positive radius gives at most one comparison plane in a neighborhood of the sampled segment. On each open side $F$ is linear and so has a unique target label. At zero radius both displaced prices are strictly in $`W_x`$ on a neighborhood. Hence the closures relative to $`W_x`$ of regions with different nonzero sums $`a_x+a_y`$ are disjoint. Any continuous path in $`W_x`$ between two such regions must go through an open set of zero sum. To see this, the finitely many disjoint relative closures cannot cover that connected path, and outside their union the sum is locally zero on all full cells.

There is one connected open region of simultaneous strict agreement

```math
        I_x=W_x\cap\phi_-^{-1}(W_x)\cap\phi_+^{-1}(W_x).
```

In fact it is homeomorphic to $`W_x`$ and meets every line parallel to $v$ meeting $`W_x`$. Write $`(a,b)`$ for a nonempty fiber of $`W_x`$ in a fixed transverse chart, and $`f_\pm`$ for the increasing coordinate maps of that line. The fiber of $`I_x`$ is

```math
         (f_-^{-1}(a), f_+^{-1}(b)) \subseteq (a,b)
```

with the usual convention for infinite ends. It is nonempty. For both ends finite, $`t=f_-^{-1}(a)`$ satisfies $`t\ge a`$. If $`f_+(t)\ge b`$, the segment through $t$ would contain two distinct target boundary points $a,b$, impossible for either zero or positive radius. The finite endpoints vary continuously over the projection of the cone, being maxima or minima of finitely many affine functions followed by the continuous inverses. Transversality fixes which ends are finite. Interpolate linearly between the finite endpoints on each fiber, or translate for a half-line, to identify the two open sets. The nonzero labels lie on the remaining strips next to actual walls. Agreement means equality of **residues**. The two input values can still differ there if $F$ bends evenly.

## What every physical predecessor does

Use the exact physical pairs of the parent. A maximum of $`P-N,R-S`$ has positive entry $`\max(P+S,R+N)`$ and negative entry $`N+S`$. Use one pair per shared signal and keep distinct copies of the four samples. Write $`i_\sigma(g)`$ for the physical positive comparison copying an old maximum $g$ in the $`K`$ sample of sign $`\sigma`$.

* All guard comparisons have even slopes throughout, as do the guard parts of the translations. The raw integer multiples of coordinates are linear. Enter the positive raw term in the positive part of each shifted input. Its negative part then has even slopes. Every negative part in a sample remains even by induction, since $G$ uses only maximum and addition. This includes any repeated or bypassed wires.
* Every physical maximum of either $`K+1`$ sample has even slopes. In the $K$ copies the positive entry of any old wire and the corresponding cross input at a maximum both have its old residue at $`\phi_\sigma(u)`$. This follows from the slope calculation and the even negative parts. Thus for **every** copied maximum, and for each of its two actual physical inputs, a change of residue is exactly the corresponding old change pulled back by that sign. This reasoning works on either side of a kink of the guard.
* No further maxima occur before the root. The closing additions preserve (1). At a test, one displaced price is on a generic old **true** wall. The other is off the unique cut. The old terminal property says that the sole old odd maximum there is its root $g_0$. Hence among **all** earlier physical maxima the row is the single unit at $`i_\sigma(g_0)`$. Both signs occur by pulling back any true wall from opposite sides. This proves $`|J|=2`$ for [the union in the triangle test](triangle.md), simultaneously across every winner and every wall.

Here and below the generic facet statements can first be read on dense relative patches. Indeed the zero set of the radius and the inverse images of old exceptional intersections have codimension at least two. The maps take the two open sides of a pulled-back facet to the two old sides locally, up to order. Refine all fans by their finitely many linear pieces. A generic full facet of the resulting physical fan has fixed adjacent slopes, so its jump bits agree with the calculation on any such patch. Conversely a pulled-back change of residue forces an actual facet of the physical wire on an open relative patch. No claim of a single row at a multiple intersection is needed.

Even if counting **all** earlier gates that jump oddly at these tests, the union has size at most nine with the indicated grouping. Before closing, only the two positive copied roots can do so. Each is a terminal gate in its sample. After them only the two negative entries of the differences, their sum $B$, the two cross additions and the two slot additions can contribute. The positive entries of the differences use only even slopes. This count concerns the union on the tests. All gates are still paid.

### Where the winning choice is strict

If the final choice is strict, all earlier wires have locally constant slope residue. Indeed if either odd-dilation endpoint meets the possible cut, the two half segments are linear up to that cut, so both differences equal $F(u)$ by homogeneity. The same equality holds at zero radius. Otherwise both odd-dilation endpoints are locally stable whenever the final choice is strict, and the even samples have constant residue anyway.

At a test the slot that changes goes between an **open tie** and being the **strict loser**. On the side without a crossing both differences equal $F(u)$. Across the test the farther sample for the changing sign has a different target winner from $u$. Subadditivity is strict there, since equality would require a common optimizing vertex of $F$ at these two prices and their residues differ. The opposite half stays linear. The old positive copied root enters the negative entry of that sign exactly once. Through $B$ it is reached once in the changing slot and twice in the other slot, counting arcs with multiplicity. This explains why a change of the losing slot can be necessary for the ordered pair without changing the output residue.

## Exact physical rows, including the hidden changes

In the notation of [the local rank control](../../reports/local-rank.md) let $`R_x(G)`$ be the **set of nonzero rows** of odd lengths over all physical maxima at generic facets inside $`W_x`$. Write $`r_x(G)`$ for their binary rank. The old root column is zero on these rows. Put

```math
     S_x=\{\sigma\in\{-1,1\}:\ \exists y,\ \sigma(a_y-a_x)\cdot v\gt0\}.
```

Extend $`i_\sigma`$ to rows by filling every other column with zero. Then the following is a disjoint union.

```math
 R_x(G')=i_-(R_x(G))\sqcup i_+(R_x(G))\sqcup\{i_\sigma(e_{g_0}):\sigma\in S_x\}. \qquad (2)
```

**Inclusion.** The new output has constant residue inside $`W_x`$. Any nonzero row must come from one odd-dilation endpoint at an old cut. The sign is unique by transversality and the single plane. If the old target changes, this gives the stated unit with the indicated sign, since the center lies on the $x$ side. Otherwise the old cut lies inside $`W_x`$. A different old winner would require another cut. In this case both endpoints lie strictly in $`W_x`$, so the entire relative patch is inside $`I_x`$.

**Realization.** Choose a generic old witness $w$ of an internal row, or of a true wall $xy$ realizing the sign condition. Every such pair is exposed, for instance by the pair version of [triangle exposure](triangle.md#why-a-reversal-costs-two-columns). Put $`u=\phi_\sigma^{-1}(w)`$. The radius there is positive because its zeros are fixed and $w$ was chosen off unrelated intersections. Moving back to $u$ leaves the cut immediately. There is no second cut anywhere up to the opposite endpoint. Thus the center is in $`W_x`$ in the internal case and also in the wall case by the sign condition. The old jump bits occur unchanged in this block by the full-cell calculation. Choosing generic relative subpatches as above proves realization for every row of (2).

The two blocks have disjoint coordinates, and each unit uses an old root coordinate absent from the old internal rows. Therefore

```math
       r_x(G')=2r_x(G)+|S_x|,\qquad
       \text{rank within } I_x=2r_x(G).                              \qquad (3)
```

Here $`|S_x|=1`$ at the two extremes of the strict order given by $v$ and $2$ elsewhere. In particular for $`n\ge3`$ the [published terminal rank bound](../../reports/local-rank.md#within-one-open-cone) gives at least $`2D`$ independent rows inside the open region of agreement in **each** winner. Keeping just the tests would miss all of these rows. The full cost cannot be inferred by adding ranks from different winners.

## A transverse view and iteration

At a generic price exposing exactly a triangle the radius is zero, since two distinct true boundary planes meet and a positive radius allows only one. Use a transverse plane containing $v$ and through that price. Both maps preserve the plane and fix the center. Near the center each of the three punctured true rays has positive radius by genericity. Each ray has one inverse ray germ per sign by the piecewise linear homeomorphism. These lie strictly in the two neighboring sectors on opposite sides of the wall. Distinct inverse rays cannot coincide, since there is only one cut in the segment and the two endpoints are distinct.

Thus the two slots together have exactly six rays of odd change there, two in each sector. The sum passes from one boundary label through zero to the other boundary label. Both changes in that sector use mixed lines by [the sector argument](triangle.md). The order of the three scores on $v$ fixes the slots at all three collars, with exactly the middle sector reversing. All three odd rays of a given slot have distinct lines since their reduced primitive directions are the three distinct pair differences. These changes all use the same two physical labels even as the triangle varies.

For any maximum $g$ let $`E_G(g)`$ be the union of its strict ancestor maxima jumping oddly at some generic facet where at least one immediate input of $g$ jumps oddly. Use all prices and include inactive ancestors. The calculation of the physical cross inputs and the inverse witness argument give

```math
 E_{G'}(g'_0)=\{i_-(g_0),i_+(g_0)\},\qquad
 E_{G'}(i_\sigma(g))=i_\sigma(E_G(g)).
```

Indeed an odd input change pulls back precisely from the same old input, whose relative facet has an inverse patch. At that patch the odd ancestor bits in its block copy the old bits. Ancestor relations between positive maxima are preserved by the positive sums and cross sums, and all additional ancestors there have even jumps. The equalities use the physical graph with the indicated shared pairs. Iterating the **same** reviewed statement any fixed number $q$ of times starting with a supplied terminal graph gives exactly two new labels per node of this recursion down to depth $q$. Their blocks are disjoint. This defeats a demand for more such labels at any fixed depth irrespective of the number of prices examined.

One pass costs $`O((s+D+1)^6)`$ including the whole old graph in the samples and guard, all multipliers and closing gates. A fixed $q$ gives polynomial overhead with exponent depending on $q$. No polynomial assertion for growing $q$ follows. This analysis prices a relative obstruction and leaves unrestricted size open.

**Verification boundary.** [Transport.lean](Transport.lean) checks the integer slope reductions, the closing slot identity, a common-denominator order step, isolation under the separation and terminal hypotheses, and uniqueness of the block sums. [transport.py](transport.py) replays both signs and both dilations on the [fixed planar control](triangle.md#matching-test-swaps-and-invisible-terms). The inverse geometry, uniform graph argument and cost estimates are hand proofs. The wall review predates these deductions. Independent review and priority of this extension are open.
