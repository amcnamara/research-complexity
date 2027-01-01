# What a compatibility argument must exclude

**REVERSE · [transfer](../../../../../../OBLIGATIONS.md) · author candidate.** The [single-cone counterexample](cone.md) leaves the original factors intact. The [chart bound](charts.md) grants complete nonzero winning faces and still leaves independently variable support values. The [factor count](avoidance.md) charges indices that literal chart slacks and functions of the negative vertex alone cannot supply. Here we test whether a few additional constraints could exclude the false positives. The answer depends on how they share variables.

## Visible inequalities

Write $`R=C_m+Q`$ for an arbitrary nonempty polytope $Q$ in the target display. Keep the chart winners $W$ fixed. Take a finite list of points outside $R$ that lose strictly on every tested nonzero direction, with each pairwise midpoint in $R$. Every valid visible inequality excludes at most one point, by affinity. Thus a list of additional visible inequalities whose validity together with the chart observations is supposed to force equality needs one per point. Otherwise the hull of $R$ with a surviving point satisfies all the premises. This is the geometric counting argument of [Kaibel and Weltge, Definition 1 and Proposition 7](https://arxiv.org/pdf/1311.3255#page=9), here with real points and no integrality requirement.

Two sizes of such lists are useful.

* **Explicit margin.** For $`m\ge4`$ use every missed center of [the shell test](charts.md) with $`d=3`$. The point $`z_c`$ violates its own target facet by $`1/(3m-2)`$. It is strictly inside every other target facet halfspace. Indeed, any other facet must have a winning word at distance zero or at least three from $c$. Otherwise its vertices are a subset of the simplex facet at $c$, forcing equality. The strict slack estimate of the shell test with that one winner now applies. At the distinguished facet of any other center the slack is at least $`2/(3m-2)`$ by the cross estimate. Hence each midpoint is interior to $`C_m`$, including at the two violated facets. Adding any $`q_c\in Q^{u_c}`$ to each point preserves the strict chart losses and violation at its own facet. Midpoints remain interior to $R$ since the midpoint of the translations belongs to $Q$. This gives at least $`2^m-D_m\lvert W\rvert`$ points.
* **Larger count.** For the $M$ or more avoided target facets in [the factorial bound](avoidance.md), take a relative interior point of each corresponding facet of $R$. A target facet remains a facet after addition because its translate lies in the exposed face. The only nonzero supporting directions at this point are positive multiples of its facet normal. None are tested. On the unit sphere the union of all normal cones of the finitely many marked target words is compact, so the tested directions have a uniform strict gap at this point if there are any. A small outward displacement keeps this strict gap and violates the facet. Every old pairwise midpoint is interior, since a supporting hyperplane through it would contain both relative interior points of distinct facets. Finiteness permits all displacements to keep every midpoint interior. This gives $`2^{\Omega(D_m\log D_m)}`$ points for polynomially many charts at $`m\ge n^\epsilon`$, with no claimed uniform size of the displacement.

Either list works even if all genuine columns must be retained and all nonzero chart optimizers must be exact. A single surviving exterior point costs at most two more inequalities relative to an exact lift. Requiring feasible preimages for all genuine sums addresses only containment.

## What changes under projection

Consider a proposed joint constraint system containing $R$ in its projection. It has $b$ old and $k$ additional inequalities, counted once each. Impose **all** equations, including equations identifying shared variables, before doing the count. Since $R$ is full dimensional, the affine equation space projects onto the whole display. Choose affine coordinates $`(x,z)`$ on it with visible component $x$. The inequalities have slacks

```math
 \ell_i(x)+v_i(z),\qquad i\in [b+k],
```

with affine $`\ell_i`$ and linear $`v_i`$. Let $h$ be the rank of the hidden linear forms $`v_i`$. Let $`N_0`$ count points on one of the two lists still feasible for the old inequalities **in this equation space**. If every one is now excluded, necessarily

```math
 N_0\le\sum_{j=1}^{h+1}\left(\binom{b+k}j-\binom b j\right). \qquad (5)
```

Indeed infeasibility at a fixed point gives nonnegative multipliers cancelling the hidden forms and giving strictly negative visible slack there, by Farkas' lemma. This needs no boundedness of the fibers. Split the multiplier into minimal nonnegative dependences, as in [the rank count](avoidance.md#how-much-variation-must-survive). At least one retains strict negativity. It uses at most $`h+1`$ rows, and its support fixes the multipliers up to positive scale. The resulting visible inequality is valid on $R$. Its support must touch a new row, since the point admitted an old witness. One support cannot reject two list points. Counting the possible supports proves (5). Compare [Conforti, Cornuéjols and Zambelli, February 2010 revision, Theorem 2.1 and Section 4](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3) on the projection cone.

Thus at $`h=0`$ the necessary charge is $`k\ge N_0`$. If $`N_0=2^{\Omega(D_m\log D_m)}`$ and $`b+k`$ is polynomial in $m$, one needs $`h=\Omega(D_m)`$ since the right side is at most $`(1+b+k)^{h+1}`$. The actual negative lift cost must still be added. A proposed converse needs to justify its retained witnesses, implicit constraints and sharing in one system. It cannot set $`N_0`$ equal to the list size solely from correct support on the charts. Earlier hidden constraints or free equations may already exclude every listed point.

## One hidden row defeats the visible count

This adverse check uses only the direct mixture family and its known zero target word. In the negative body use the $t$ coordinate $v$ and $`p\ge2`$ other single coordinates $`x_i`$ with $`p\le n-1`$. All remaining singles and pairs are zero. The price of every point at every normalized mixture is $`-v`$. Consider old inequalities

```math
 0\le v\le1,\qquad z_i\ge x_i,\quad z_i\ge -x_i,\qquad \sum_i z_i\le1+v .
```

The $`2p+3`$ inequalities give $`\lVert x\rVert_1\le 1+v`$ on projection. Adding just $`\sum_i z_i\le1`$ gives $`\lVert x\rVert_1\le1`$ throughout the strip. Alternatively the free equation $`\sum_i z_i=1`$ effects the same change since any unused mass may go into one $`z_i`$. The entire maximizing face at $`v=0`$ agrees. For all words and negative vertices the two tables have the same attainable losses at coinciding heights. A height $v$ on either side uses the fixed convex weights $`1-v,v`$ on one point of each endpoint height on the other side. Further interpolation into vertices is fixed across mixtures. Thus either table's common factors suffice on the other side, including all losing columns.

For each of $`2^p`$ sign vectors $`\sigma`$ consider the formerly feasible point

```math
 v=1/2,\qquad x_i=\sigma_i(1+1/(2p))/p .
```

Every such point is excluded. Any two distinct signs agree on at most $`p-1`$ coordinates, so their midpoint has norm at most $`(p-1)(1+1/(2p))/p\lt1`$. One new hidden inequality has removed the entire list. For the free equation variant $`N_0=0`$. This illustrates the counting failure on the negative side of the stated test. It gives no cheap positive factorization or exact-pair claim.

## Decision and evidence

The chart-only inference fails, including after polynomially many explicit changes of fixed winner. The list of winners may depend on the exact body. Once that list is fixed the counterexample retains all those observations. This does not limit arguments that use additional information about a proposed image. Equality of a supplied outer image needs exclusion of every exterior point. A claim about minimum costs after redesign would need additional structure ensuring that exclusion on a single pair at the stated total cost. The counts permit large hidden rank, extreme reuse and signed changes within a common factor kernel. They neither preclude arbitrary redesign nor imply any cost floor for $B$ from $V$. The [program decision](../../../../../../CONTROL.md#the-exact-implication) has separate uniformity and encoding premises. No algorithmic or class conclusion is drawn.

[Compatibility.lean](Compatibility.lean) checks the finite support subtraction assuming the size, fresh-index, cut and midpoint hypotheses, and the cleared midpoint inequality for the strip. All four declarations use only `propext`, `Classical.choice` and `Quot.sound`. The geometric lists, projection argument and strip interpretation are hand proofs. The [shell](charts.md#scope-and-checks) and [factor](avoidance.md) notes specify their own verification scopes. This is an author audit, with independent review and priority open.

**Comparison record, 1 January 2027.** The structural comparison used the published program index and semantic paper matches for facet hitting, common optimizers, projections and hiding sets. The offline graph reported S2AG CS v2 of 10 November 2026 (CS citations since 2020), arXiv 316 with additions through 29 December, and Crossref to arXiv of July 2026. Checked available references and citing records under Padberg `10.1007/BF01589101`, Aprile `2106.12453` and `10.1016/j.orl.2022.01.011`, Braun et al. `1204.0957` and `10.1287/moor.2014.0694`, Kaibel and Weltge `1311.3255` and `10.1007/s10107-014-0855-0`, and the survey `10.1007/s10288-010-0122-z`. Several reference lists were empty, Aprile's published identifier did not resolve to an S2 record here, and `1104.1023` is a different same-title article by Kaibel. Primary locators and the secondary display of Padberg's inequality are given with the proofs. No inference of novelty from coverage.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-reverse
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Compatibility.lean")
```
