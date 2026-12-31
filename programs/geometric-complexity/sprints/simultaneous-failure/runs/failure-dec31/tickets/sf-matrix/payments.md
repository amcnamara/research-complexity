# Nearly full rank can remain on the surviving positions

**MATRIX · Author argument for the joint restriction test.** On any hypothetical subcubic sequence, one set of $`D-o(D)`$ original factor positions can carry full rank of the signed payments **for every original translation**. At [joint records](https://github.com/amcnamara/research-complexity/blob/d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/reports/2026-12-31-070739-joint.md) a restriction losing a bounded number of labels leaves almost all of this rank on that same set. This statement in Section 4 has no bound on the number of restrictions and needs no dimension estimate on the negative body.

For the separate conclusion about positions varying on each retained list, consider up to $`2^{c'n^{1/18}}`$ restrictions retaining $`n-o(n)`$ labels, for some absolute $`c'\gt0`$. There is one signed split with total gain above $`1/(8l)`$ at the block length $l$ below. On each restriction, **all positive net contributions** come from positions surviving on the negative columns. Even the signed contributions there can have rank $`D-o(D)`$. They can simultaneously have this rank on the positions varying across the retained positive columns. The translation used to evaluate a gain can depend on the restriction. The split and mixed test points stay fixed.

Thus a large rank of the signed contributions, even for the very same split on every restriction, does not locate that rank among the positions lost from the two lists. The argument makes no claim about the number of positions that disappear for other reasons. The cubic question stays open.

## 1. Precise statement

Use [the full matrix](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) with a fixed nonnegative left factor $U$ of width $r$. For $`X=Q,R`$, denote a right column at $`x\in X`$ by $`z_X(x)`$, so $`U z_X(x)`$ reads $`h_X(w)-w\cdot x`$. Take fixed lists generating both bodies, allowing repeated points with different representatives. Later mixtures always use these columns. Write $P$ for the linear price reading on the row span and use the moment directions $E$, restricted price $`P_0`$, cone $K$, scale $l$ and budgets $`\mu,d,M`$ in [the separation bound](https://github.com/amcnamara/research-complexity/blob/3336933061f5cce9f3aaa56ee08bd6392c766731/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/directions.md#1-quantifiers-and-budget), with $`r\le M`$. That bound permits further tests within its stated budget.

Choose at most $`\lfloor M/2\rfloor`$ restrictions $f$. Each specifies two nonempty retained sublists. They can be arbitrary. For either side $X$ let

* $`A_{f,X}`$ consist of the physical positions where the retained right columns of $X$ vary,
* $`F_{f,X}`$ be the intersection of $E$ with the span of differences of their **output points** in moment coordinates.

Choose an integer $`h\ge1`$ such that $`h+\mu d\le\dim F_{f,X}`$ on each side of every restriction. Use the same original $r$ positions throughout. A position survives on a list when some retained column is positive there. This definition only tests the right factors.

There exist $h$ uniform laws from the separation bound and decompositions of their lifted means as in (9). Use weight $`1/h`$ on each law and its decomposition. With the rescaling included in the terms $v$, one mixed point $`y_v\in C_n`$ per term gives gains $`g_v=-\ell_{y_v}(v)\ge0`$ summing to more than $`1/(8l)`$. Distinguish one term $`v_b`$ per law, each gaining more than $`1/(8lrh)`$. Write $`y_b=y_{v_b}`$.

For each $f$ take **one** translation $`q_f`$ with column $`s_f`$, a strictly positive mixture of the retained negative list. Take right columns $`t_{bf}`$ at $`q_f+y_b`$ by mixtures of the original positive list. They can be chosen so that the following hold together.

1. The signed payment matrix has row sums $`g_{v_b}`$ exactly and rank $h$ on **each** of $`A_{f,Q},A_{f,R}`$ separately.
```math
       N^f_{bi}=v_{bi}(s_{fi}-t_{bf,i}).                                \qquad (13)
```
2. On every position zero throughout the retained negative list, (13) is nonpositive. This sign also holds for **every other term** of the split using the same translation. Hence the sum on the complement always covers the full gain. This applies in particular to all positions zero throughout both lists.
3. The nonnegative gross payments $`v_{bi}s_{fi}`$ have rank $h$ on $`A_{f,Q}`$. Rescaling each gross row to total $`g_{v_b}`$ preserves this rank, only decreases entries and assigns the entire gain to positions surviving on the negative list. This last allocation is proportional to the gross payment. It need not equal the positive part of (13).

## 2. One sequence of independent readings

Select the laws successively. At step $b$ use for each $`F=F_{f,X}`$ the price subspace

```math
 F^\perp+\mathrm{span}\{P_0(v_1),\ldots,P_0(v_{b-1})\}\subseteq E .
```

Its dimension is at most $`d-\dim F+b-1\le(1-\mu)d`$. The list has at most $M$ members. Apply [the separation bound (9)–(10)](https://github.com/amcnamara/research-complexity/blob/3336933061f5cce9f3aaa56ee08bd6392c766731/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/directions.md). Pick a term of largest gain before rescaling. There are at most $r$ terms, so it gains more than $`1/(4lr)`$. Its restricted price escapes every listed space. This gives linear independence of the projections of the $h$ chosen prices onto each $F$ simultaneously. Only the chosen term at each step is needed for independence.

For two retained points $x,x'$ on the same side, the differences of columns read

```math
 v_b\cdot(z_X(x)-z_X(x'))=P(v_b)\cdot(x'-x).
```

Consequently the matrix $`V=(v_{bi})`$ has rank $h$ on $`A_{f,X}`$. A dependence there would annihilate every difference, hence every direction of $`F_{f,X}`$, violating independence. Any common nonsingular diagonal rescaling on these coordinates preserves the rank.

Take the designated mixed points from (9), using the balanced point for noncontributing terms as in [Section 3](https://github.com/amcnamara/research-complexity/blob/3336933061f5cce9f3aaa56ee08bd6392c766731/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/directions.md#3-one-decomposition-carries-a-positive-total-gap). Perturb the distinguished points into the interior of the full-dimensional $`C_n`$, losing less than half of each distinguished gain. This leaves open neighborhoods with the stated bounds. Every gain is read by (13) because the support at $R$ is the sum of the two supports. All representatives give the same row sum. The sign assertion follows from $`s_{fi}=0`$ on the indicated positions. The gross rank follows from the preceding paragraph and strict positivity of $`s_{fi}`$ on $`A_{f,Q}`$.

## 3. Keeping the signed rank under the same perturbations

Choose $`s_f`$ so that it differs on every position of $`A_{f,Q}`$ from one fixed original positive column $`z^*`$. Each equality excludes a proper affine hyperplane of the mixture weights, by variation. Fix these choices for all $f$. For $`A_{f,R}`$ choose a single mixture $`z^f`$ of the retained positive columns differing from $`s_f`$ everywhere on that set, by the same argument.

Allow the distinguished points to vary in their open neighborhoods. For each $b$ and each **distinct** $`q_f`$, take real weights summing to one on the original positive columns, with output $`q_f+y_b`$. These are joint affine equations in points and weights. Repeated translations use the same positive representatives. There is a nonempty relatively open feasible set with all weights strictly positive. Indeed $`q_f+y_b`$ lies in the interior of $R$ and can give small positive mass to the list average and the rest to a convex combination. All columns are fixed across prices.

For a specified $f$, on $`A_{f,Q}`$ choose a nonsingular submatrix of $V$ using $h$ columns. Its counterpart in (13) has determinant polynomial in the weights. It is nonzero somewhere on the **affine space** of equations. To see this take $`t_{bf}=z^*`$ for all $b$, and $`y_b`$ equal to the output of $`z^*`$ minus $`q_f`$. The other equations have real solutions since the full positive list affinely spans the display. At this evaluation the minor just scales its columns by nonzero numbers. The same proof for $`A_{f,R}`$ uses $`z^f`$. These evaluations only test polynomial identities. Their points need not lie in $`C_n`$.

In affine coordinates the product of these finitely many nonzero polynomials is a nonzero polynomial. Its zero set contains no relatively open ball. Thus simultaneous nonvanishing occurs with strictly positive weights and all required gains. This proves the statement. It asserts existence of mixtures of the supplied columns, with no guarantee for an independently prescribed representative of every mixed point.

## 4. One common set of positions, with no limit on the number of restrictions

For this statement alone take $`h=\lfloor(1-\mu)d\rfloor`$. In Section 2 use only $`F=E`$ at each step. This uses no prior list of restrictions. Alternatively keep the $h$ and all the choices of Sections 1–3 when both conclusions are wanted.

Because the full positive list spans the display affinely, its differences detect the independent restricted prices. Fix **one** set $B$ of $h$ positions varying on that full list where $`V_{*,B}`$ is nonsingular. Use all original negative columns as possible translations, adding any prescribed finite list of mixtures before perturbation. Include their variables in Section 3. For each such column $s$, there is a mixture of the full positive list differing from $s$ everywhere on $B$. This uses variation on that list and avoidance of finitely many hyperplanes. Testing the determinant on $B$ at this common mixture proves simultaneous nonsingularity by the same polynomial argument. Hence all the signed net matrices have rank $h$ on **the same** $B$. These choices can be fixed before deciding which sublists to retain.

Consider any restriction retaining a negative column from that menu. Read the payment at that column. On positions zero throughout the retained lists the net entries are nonpositive, as before. If $z$ positions disappear in total, the surviving columns of $B$ still give rank at least $`h-z`$ in the original signed array, since they were independent. This counting fact also allows positions lost through changing the left price map. The payment is measured in the original array throughout, without claiming that the signed split descends to the new prices.

Indeed, let $`s=j(n)`$ be the minimum joint width at a record low of $`j(n)/n^3`$, and take width $`s+e`$. If the restriction leaves $`C_m`$ and those positions drop out of an exact factorization of its two final blocks, the [joint restriction inequality](https://github.com/amcnamara/research-complexity/blob/d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/reports/2026-12-31-070739-joint.md) gives

```math
 z\le e+s-j(m)\le e+3(n-m)s/n .
```

Thus at $`s=o(n^3)`$, $`e=o(D)`$, $`n-m=O(1)`$, even after such deletions $`D-o(D)`$ independent positions of **one** set survive per restriction, using the parameters below. This is a separate assertion per restriction. The intersection of *all* the surviving sets need not be large.

**Check on the prescribed padding.** In the [inherited joint factorization](https://github.com/amcnamara/research-complexity/blob/a5a117e262f43c3948555fdea6af99d6d7c4c53e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize/padding.md#3-how-much-of-the-positive-body-can-the-joint-factors-remove) for $`(Q+R,2R)`$ the same calculation works with nonnegative gross payments. Include all averages of nonempty sublists of the fixed negative list in the finite menu above. For a restriction let $`s_f`$ and $`a_f`$ be averages of its retained original negative and positive columns. The padded negative and positive readings use $`s_f+a_f`$ and $`t_{bf}+a_f`$ respectively. Their difference is unchanged. The first is positive on exactly the union of the two retained supports. Therefore on every surviving part of $B$, the gross payment matrix just scales the independent columns of $V$ by positive numbers. Rescaling the rows to the exact gains as in Section 1 preserves this rank. This check assumes the inherited presentation. It supplies no lower bound on the fraction of the gain inside $B$.

## 5. Budget and boundary at joint records

Suppose now $`r=o(D^{3/2})`$. Take common face and linear image restrictions as in [the joint record argument](https://github.com/amcnamara/research-complexity/blob/d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/reports/2026-12-31-070739-joint.md), each projecting to a target on $`m=n-o(n)`$ labels uniformly, with retained lists projecting onto generators of both final bodies. The final positive body has dimension $`D_m=m(m+1)/2`$. Its extension complexity is at most $r$ by the block bound, face equations and projection.

The dimension estimate for the final negative body uses the earlier [GEOMETRY selection claim (1)–(2), Sections 1–4](https://github.com/amcnamara/research-complexity/blob/fbddb384f005e8feefaa83611ad14cb7a2d0e64c/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md). Here is the dependency explicitly. If its direction span has codimension at least $`2^{37}m(\tau+1)`$ for $`\tau=\lceil24\log_2D\rceil`$, apply the claim with that one space. A target face projecting onto $`C_\tau`$ has direction space disjoint from it. A generic exposing price preserving the face ties no two distinct negative vertices, since their differences are outside the face span. The positive maximizing face then projects onto a translate of $`C_\tau`$. Its ordinary correlation slack on nonempty rows and all subsets has entries $`(1-|A\cap B|)^2`$, using the score twice the intersection count minus its square. Add one constant product for a shift of one and the empty row as in [the reviewed completion](https://github.com/amcnamara/research-complexity/blob/b1bf8cbb3f80c021e0587c32aba64319b0f11f85/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md#2-sufficient-extraction-confirmed). This gives $`r+1\ge 2^{\tau/16}\ge D^{3/2}`$, a contradiction. Thus both lists span differences of dimension $`D-o(D)`$ before projection. Intersecting with $E$ loses at most $`D-d=o(D)`$ dimensions.

Use $`\mu=n^{-1/4}`$ and $`k=\lfloor c n^{1/18}\rfloor`$ for sufficiently small absolute $c$ in the separation bound. This permits $`h=D-o(D)`$ throughout. At a record of the minimum joint rank $`s=j(n)`$, taking $`r=s`$ requires no excess and permits separate lift cost at most $`2s`$. On a restriction losing $`n-m`$ labels the joint test needs a saving of order $`(n-m)n^2`$ to force the cubic result. The rank just proved can be present on the surviving columns of **each** list. Adding these ranks across restrictions therefore lacks a justification. The signed split is in the original row space. It need not remain feasible after changing the left rows as in [CERT](https://github.com/amcnamara/research-complexity/blob/9910df960767a84fd017b5f29a6f5842dd6fb0a6/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-cert/survival.md). The rank of the positive part of the net array remains uncontrolled. A new argument would have to force a saving on the original factors. Replacing the lifts or using separate factors restarts the test at their actual width. No witness must persist across replacements.

**Checks.** [Payments.lean](Payments.lean) checks the surviving sum and the independence transfer with common diagonal scaling. Both declarations pass the [same Lean replay](verification.md#reproduction) with `Payments.lean` in place of `Rays.lean` and only `propext`, `Classical.choice` and `Quot.sound`. The linear selection, mixture and polynomial arguments are by hand. The near-full dimension application depends on the cited GEOMETRY author proof. The main statement with stated dimensions requires only the [pinned separation calculation](https://github.com/amcnamara/research-complexity/blob/3336933061f5cce9f3aaa56ee08bd6392c766731/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/verification.md) and elementary linear algebra. Independent review and priority for this consequence are open.
