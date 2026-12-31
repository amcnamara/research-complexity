# Cross-price payments at a minimum and after changing the lifts

**SILENT · [faces](../../../../../../OBLIGATIONS.md) · author result.** The superpolynomial target remains open. [The preceding test](universal.md) makes the same $k$ rows compulsory *within* every signed singleton completion face. Here we include comparisons with losing points from other prices.

Two conclusions depend on which quantifier is used for the comparison.

* **Possible payments at an exact minimum.** One simultaneous choice of preimages and dual certificates makes every physical row pay in a comparison touching **every** center. The row can occur on different sides of the comparison at different centers. The prices include arbitrarily small tilts. Full face equality is used only at the required prices.
* **Numerical payments after paid redesign.** In the unrestricted problem it can cost just an additive polynomial to confine the numerical table touching all these centers to polynomially many positions, regardless of the starting cost. On the price side every optimal split is confined. On the column side one simultaneous choice of preimages gives exact confinement, and every fresh choice gives it up to an arbitrarily small fraction of **each** loss. This applies to a neighborhood of every center and includes both lifts. The argument preserves admissibility at all required prices.

The second statement retains the original problem in the remaining entries. In fact deleting those neighborhoods from the required price list changes the minimum by at most an additive polynomial. No small solution of the remaining problem is assumed.

## 1. What every minimum permits

Let $`\Omega`$ be all eligible prices from the [brief](../../../../SPRINT.md). One can instead use just all prices on visible singles and pairs with a unique visible winner for any silent set, or all nonzero prices for the full sum. Fix any admissible pair. For either projected polytope $K$ let the physical slacks on its lift be $`s_i(y)`$, the output $`\pi y`$ (allowing an affine constant) and the ordinary loss

```math
 S_K(p,\pi y)=h_K(p)-p\cdot\pi y=\sum_i u_i(p)s_i(y),\qquad u_i(p)\ge0.
 \qquad (11)
```

Linear programming duality gives such coefficients modulo equations, since each optimum is finite and attained. They are fixed across the columns. Equivalently a nonnegative affine validity certificate has no constant left at a maximizing point. All lifts may have unbounded fibers.

For each $`w\in\Omega`$ take any small open ball about $w$ in the **whole price space** such that every maximizer there on each supplied body is also a maximizer at $w$. Such radii exist by the strict losses of the finitely many nonwinning vertices. Let $`\mathcal V`$ be the union. We may shrink any radii. There is no imposition of (1) on $`\mathcal V\setminus\Omega`$.

For each $w$ select one lifted winner $`y_w`$ strict on every inequality not tight throughout the lifted face. A finite average of strict witnesses suffices. In the two bodies these selections can be paired, with the positive output equal to $`x_w+q_w`$, $`x_w\in U^w`$, and the negative one equal to $`q_w\in Q^w`$. Indeed every individual witness extends to such a pair by the two inclusions. Average the finite list of paired witnesses. This argument uses complete faces and permits mixtures of completions.

Choose (11) at each $w$ with positive multipliers on all rows tight throughout that lifted face. This is the [strict complementarity observation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-width/completion.md#a-common-choice-at-every-tie). For a direct proof, project the lift to $`(S_K(w,\pi y),s_i(y))`$. If the second coordinate vanishes at first coordinate zero, this polyhedron in the nonnegative quadrant contains the origin and has no vertical upward ray. Its finitely many generating points and rays then bound the second coordinate by a finite multiple of the first. Subtract a sufficiently small positive multiple of $`s_i`$ from the loss, apply affine validity and add that multiple back. Average the certificates for the different tight rows. On the rest of $`\mathcal V`$ take arbitrary certificates.

**Claim.** At any minimum for the specified family and on either side, each position $i$ has a price $`p_i\in\mathcal V`$ and a column $`v_i\in\Omega`$ such that **for all** $`w\in\Omega`$,

```math
 u_i(w)s_i(y_{v_i})\gt0 \quad\text{or}\quad
 u_i(p_i)s_i(y_w)\gt0 .
 \qquad (12)
```

In fact each position has both a positive multiplier somewhere and a positive slack somewhere on these lists.

**Proof.** For a general presentation turn every row tight on all selected winners into an equation. It was tight on all lifted winning faces by the choices of $`y_w`$. All old winning preimages on $`\mathcal V`$ survive. Drop any remaining row unused in (11) throughout $`\mathcal V`$. Every support certificate on that set still proves the old upper bound. Even if using certificates valid only on the original feasible set, affine identities persist because the globally tight rows now enforced as equations, together with the original equations, define the old affine hull. This last fact follows by averaging one strict witness for each remaining nonglobally tight row and using a relative neighborhood there.

The new projected polyhedron is bounded. The list contains opposite centers $`w_0,-w_0`$ with neighborhoods. Adding the two support bounds at $`w_0+\delta e_j`$ and $`-w_0+\delta e_j`$ bounds output coordinate $j$ above for small $`\delta\gt0`$. Use $`-\delta`$ instead to bound it below. Thus the image is a nonempty polytope. At any $`w\in\Omega`$ identical supports in a neighborhood identify the two entire faces by the one-sided derivative in every direction, or directly by the strict vertex gaps. Both modified bodies thus still meet the requirement. At a minimum no position could have been saved. Choose $`v_i`$ strict and $`p_i`$ with positive multiplier. At the anchor $w$, either its slack is positive or its multiplier is positive. This proves (12).

Consequently for the two-sided test counting a position if **either** comparison is positive, the possible overlap at a minimum is the entire list of masks. One family of choices suffices before selecting the anchor, with each column fixed even at losing prices. The price opposite an anchor column may be a tilt based at the anchor itself. The count does not enforce that a payment join two distinct silent sets. This quantifier is essential. With $n=2$, $U$ is a tetrahedron, and the ordinary four-row simplex lift with point addition is minimal for (1). Indeed every pair of vertices is exposed at an eligible price, so all their differences occur in the direction space of the positive body. A lift with $b$ inequalities of a bounded image of dimension three needs $`b\ge4`$. In slack coordinates the image factors through a subspace of directions of dimension at most $b$, since any zero-slack direction gives a line with zero output. At equality $b=3$ every positive orthant direction would be a recession direction with zero output, a contradiction. If one picks just a vertex on a winning edge as the anchor column, the other endpoint position has both zero slack there and zero center multiplier. Its two comparisons miss it. This illustrates the failure of a particular witness rule, not a failure of the complete-face claim.

### No tilted prices on either side of a comparison

There is a more specific overlap guarantee for **any** admissible input, even far from a minimum. Use the same simultaneous choices as above. Fix any base mask $S$. Restrict both price and column labels to the family $`\Omega_S`$ of prices supported only on its visible singles and pairs with a unique best visible word. For each body let $`I_S(K)`$ consist of positions with positive multiplier at some such price $`p_i`$ and positive slack at some such column $`y_{v_i}`$. Then

```math
 |I_S(R)|+|I_S(Q)|\ge\mathrm{xc}(\pi_S R)+\mathrm{xc}(\pi_S Q)\ge V(C_{n-r}).
```

Here $`\pi_S`$ keeps the visible singles and pairs. The projected bodies give a full pair because values agree on a dense set of projected prices, as in [the projection argument](../../../../TRANSFER.md#4-one-growing-list-size-retains-the-original-problem). This continuity argument is only for values. To see the first inequality, keep just the indicated products in the projected slack table with these rows and one chosen column per price. No entry changes. With one nonnegative variable per retained position, impose the equations of this factorization on an unknown projected output against every such price, as in Section 3 below. A finite basis of the affine equations suffices. Each chosen column is feasible, and no feasible output can violate any support inequality by density. The projection is a closed polyhedron contained in the projected body and attains its support on a dense set. Thus it is precisely that body.

Now keep these very positions, $`p_i`$ and $`v_i`$ fixed. For **every different mask** $T$ and **every** $`w\in\Omega_T`$, (12) still holds for each of them by strict complementarity at $w$. Both prices compared are actual eligible visible prices with different masks. In particular one can require $T$ to contain a fixed label of $S$, leaving $`\binom{n-1}{r-1}-1`$ overlapping alternatives. All the choices work for every base $S$ after both lifts are fixed. This concerns the union of the two directions of cross comparison. The positions need not all pay on a single entry or remain essential for the second projection alone. It gives an overlap obstruction even if the exact number $`V(C_{n-r})`$ is unknown.

If the minimum itself is for all silent prices with full completion faces, every position can also be tested against almost every mask using the tilted comparisons. In (12) fix a parent silent test for the neighborhood containing $`p_i`$. Except for its mask and that of $`v_i`$, whichever comparison pays uses a different parent mask from the anchor. For $r$ at least two, at least $`\binom{n-2}{r-2}-2`$ masks can be required to meet both fixed masks, by insisting on a label from each (extend to two fixed labels if needed). These counts are superpolynomial for the prescribed $r$. They rule out putting a small upper bound on **possible** two-sided reuse by changing which labels are omitted.

## 2. Which numerical table can be confined

Keep $`r,k,D,d,H,\beta,\eta`$ and the local bodies $J,E$ of [Sections 1–3](universal.md#1-a-unique-coloring-at-each-center). Write $w$ for a signed singleton center, and put

```math
 \mathcal C=\{p\ne0:\ \Delta(p)\le (\eta/(8D))\|p\|_\infty\},\qquad
 \Delta(p)=\min_w\|p-\|p\|_\infty w\|_1 .
```

This includes a full neighborhood of each center, with no requirement of eligibility there. Define the observed part of (11) for each body to be **all** entries for which

1. $`p\in\mathcal C`$ and the output is arbitrary in $K$, or
2. $p$ is arbitrary and the output belongs to $`K^v`$ for some $`v\in\mathcal C`$.

The union includes every losing comparison between these center faces. In this section $K$ in (11) denotes the body being tested, including after any change. A split means a decomposition valid on the whole lift for that row price. Real prices, mixtures, all ties, tags, and products remain in the table. Observations concern the new pair after any substitution.

**Theorem.** Fix $`0\lt\rho\lt1`$. Start from any pair paying $`b,a_0`$ and satisfying the required identity even just on $`\Omega\setminus\mathcal C`$. At sufficiently large $n$ there is a pair admissible on $`\Omega`$ at cost at most $`b+a_0+O(HknD+n+D)`$ with a fixed set of $O(HknD+n+D)$ rows across the two lifts such that

* every split for any price in $`\mathcal C`$ uses only those positions,
* on the whole observed table the **sum** of all payments outside the set is at most $`\rho S_K`$ for every split and every preimage,
* there is a single choice of preimage per column making that sum zero throughout the observed table, simultaneously for every split.

In particular the observed entries have a common exact nonnegative factorization of polynomial width, with unobserved entries free. Every zero is preserved even for arbitrary choices. This result is independent of whether the original costs are polynomial. The $k$-row assertion for directions within the center faces still holds. The same conclusions hold after positive padding with cost at most $`2b+a_0+O(HknD+n+D)`$.

### Two intermediate branches

Recall the cheap support guards $A,B$ of [the previous comparison](universal.md#3-preserve-the-unrestricted-test-including-switches). For $`s=\|p\|_\infty\gt0`$ write

```math
 z=\frac{h_A(p)-h_B(p)}{\eta s}
   =\frac{L(p)}{ds}-\frac{\Delta(p)}{\eta s}
```

where $L(p)$ is the top $d$ absolute singleton sum. Add two more guards $`A_1,A_2`$. Take respectively $A/2+B/2$ and $A/4+3B/4$, each with a further summand $`(\eta/4)`$ times the unit one-norm ball. Each costs $O(n+D)$ inequalities by products. Work on one sign at a time, using $K=R,Q$ and $`K_\ell=J,E`$ respectively. Choose a common $`C\ge1`$ larger than all one-norms on these four bodies, and $`M=32C/\eta`$. Use the hull of

```math
 K_\ell+MA,\qquad K_\ell+MA_1,\qquad K_\ell+MA_2,\qquad K+MB .
 \qquad (13)
```

Subtract $`M h_B(p)`$ and divide by $`N=M\eta s`$ for score comparisons. The four resulting supports are

```math
 l+z,\quad l+z/2+1/4,\quad l+z/4+1/4,\quad r_0,\qquad
 |l|,|r_0|\le 1/32 ,
 \qquad (14)
```

where $`l=h_{K_\ell}(p)/N`$ and $`r_0=h_K(p)/N`$. On $`\mathcal C`$, $`z\gt1/2`$ as $`L(p)/(ds)\ge1-\eta/(8D)`$ there. Only the first branch wins. For $`\Delta(p)\gt\beta s`$, $`z\lt-3`$, so only the last wins. Between these regions both pairs obey the required identity at required prices. The same list of branches therefore wins on both signs, and taking their convex hull retains the full faces as in (10). This proof needs no input identity on $`\mathcal C`$. If the requirement is all nonzero prices the result is the full sum.

### A controlled relaxation of the old rows

For the last branch replace globally tight rows by equations and parametrize its original lift in its affine hull as $`Fv\le g`$ with output $`Pv+p_0`$. Write $m$ for its remaining row count. If $m=0$ the original factor is a point, so just use its scaled constant output and skip (15). Otherwise fix one feasible point strict in every remaining row by averaging, and one preimage per output vertex. Choose $`T_0`$ larger than the sum of the slacks at each of these finitely many points.

Use nonnegative branch weights $`c,f,g_2,o`$ summing to one in the homogenized hull, in the order of (13). In just the old $K$ factor at weight $o$, use the following system instead, with a sufficiently small fixed $`\omega\gt0`$:

```math
 \begin{aligned}
 &0\le u\le\omega(c+f),\qquad
 S=og-Fv+u\mathbf1\ge0,\\[0pt]
 &\sum_i S_i\le T_0 o+m u,\qquad
 \|Pv+op_0\|_1\le C o .
 \end{aligned}
 \qquad (15)
```

The $m$ rows $`S_i\ge0`$ are called old. Everything else is in the polynomial set, including the norm restriction by absolute-value bounds and one sum inequality, the two bounds on $u$, and the cap. The count includes all marker, guard and local constraints, with at most three copies of each local lift. At $u=0$ the capped lift still realizes the whole old image by convexity and the vertex witnesses. At $o=0$ its output is zero. Other factors use ordinary homogenization, so the old convex hull is included.

We justify the reverse containment. There is a finite $`L_0`$ so that the score on the old factor is at most $`o h_K(p)+L_0 s u`$. Indeed choose an optimal nonnegative multiplier for $`Fv\le g`$ with linearly independent supported normals. A dependence permits moving in either sign for small steps, with cost derivative zero by optimality, then moving to eliminate a positive position. On each independent support the multipliers are linear in $`P^\top p`$ on its allowed subspace. There are finitely many supports. Bound their one-norm by $`L_0 s`$ and apply the original certificate to (15). This proof only needs a finite bound for these witnesses, without any conditioning hypothesis on the input.

Choose $`L_0\omega\le M\eta/16`$. Let $h$ be the maximum in (14). For $`z\ge-1/2`$ the third score is at least $3/32$ and the relaxed old contribution is at most $o/32$ by the output bound. Thus the normalized score is at most $h-o/16$. For $`z\le-1/2`$ the third score beats each of the first two by at least $1/8$. The normalized allowance on the old contribution is at most $(c+f)/16$. Thus the score is at most $h-(c+f)/16$. These estimates apply to all mixed preimages. They give the original support everywhere, hence exactly the hull (13). It is enough to check nonzero prices. In particular on $`\mathcal C`$ every maximizing preimage uses $c=1$.

### Confining the payments

For $`z\ge0`$ at least one of the first two branches wins, by (14). Take a winner on such a branch alone, set $v=0$ in (15), and set $`u=\omega`$. Every old row has strictly positive slack there. Thus **all** multipliers on old rows vanish in any optimal split for that price. This includes all prices in $`\mathcal C`$. For $p=0$, all payments vanish and the same strict witness excludes old multipliers.

At every column winning somewhere in $`\mathcal C`$, the old equations permit $u=0,v=0$ without changing the output. Make this choice once per output. All old slacks then vanish, so the two parts of the observed table use a common set of polynomially many physical positions. The choice does not depend on the row price and is also possible for every mixture on the exposed face. Use arbitrary preimages once per remaining column. Choose one split per price and discard the old positions on the whole array. The resulting nonnegative products give the asserted common completion, since every observed entry has lost zero payment. Separate position sets for the two signs may be combined using zeros on the opposite columns.

For arbitrary preimages of these columns, (15) bounds each old slack by $`m\omega`$. At $`z\lt0`$, every such column has loss at least $N/4$ since the third score in (14) exceeds the first by at least $1/4$. There is a bound $`L_1 N`$ on the sum of all old multipliers, **uniform over every optimal split and over the allowed $`\omega`$**. Evaluate the loss identity at the fixed strictly feasible old point with $o=1$, $u=0$ and a feasible point of $MB$. Every old slack is bounded below by a fixed positive number. The score gap is at most the one-norm diameter of (13) times $s$. The hull was proved independent of $`\omega`$. This gives the bound by nonnegativity. Decrease $`\omega`$ further so $`L_1 m\omega\le\rho/4`$. The total old payment is then at most $`\rho N/4`$, as required. This relative statement needs no lower threshold on the sizes of nonzero losses.

For a center, use $u=v=0$ on all the deterministic evaluations in [the compulsory payment proof](universal.md#4-every-split-on-every-lifted-face). Every extra row here has constant zero versus positive status across that list. Equations (7)–(8) there still give the unique masses for any winning preimage, so the exact $k$ positions remain forced for directional losses inside the face. Padding scales the positive output by $1+t$ and adds a copy at scale $t$ to the negative product, at most one additional positive lift. On a product, restrict any loss identity to one factor by fixing maximizers on the others. At a tuple of maximizers all individual payments vanish, so the restricted identity on that factor gives precisely its own scaled loss. Every factor with positive scale of a winning column wins at the same price. Thus the relative bounds add, and the simultaneous zero choices can be made componentwise after choosing any decomposition once per column. Omit the extra copy at scale zero.

The parameter $`\rho`$ is only a tolerance on the charge to selected physical positions. The face identities, table and common factorization on observed entries are exact. There is no row cost for $`\omega`$ or other real coefficients. A very small tolerance can require a very small coefficient. No bit bound independent of tolerance, or uniform selection of the changes, is asserted.

## 3. The missing rank bound, with the prices specified

Write $`W_\Omega`$ for the minimum with price list $`\Omega`$, and $`W_{\rm far}`$ for the minimum using just $`\Omega\setminus\mathcal C`$. By Section 2 and restriction,

```math
 W_{\rm far}\le W_\Omega\le W_{\rm far}+O(HknD+n+D).
 \qquad (16)
```

In particular these costs agree on whether they beat every polynomial at arbitrarily large lengths. For the original question $`W_\Omega=W(n)`$. The statement also holds for the minimum using only silent prices, and separately for the full sum on taking all nonzero prices. Choosing all nonzero prices in the last case is sufficient because the support equality determines the sum. No condition is needed at zero.

There is an exact factorization interpretation of the first cost in (16). For any pair valid on the reduced list, take the open tilt neighborhoods of Section 1 about **only** the remaining prices, choosing them disjoint from $`\mathcal C`$ and zero. This is possible since $`\mathcal C`$ is relatively closed away from zero. In each body take (11) with all row prices in these neighborhoods and columns all points of the maximizing faces at the remaining prices. Use the same column at every row, allowing separate factors for the two signs. Let the width be the least number of nonnegative products for all the entries simultaneously, including for these infinite index sets. The **minimum sum of the two widths**, over such pairs and neighborhoods, equals $`W_{\rm far}`$.

One inequality follows by (11) with a fixed preimage per column. Conversely, for a width $j$ factorization with left factors $`A_p`$, take $j$ nonnegative variables $z'$ and impose

```math
 A_p z'=h_K(p)-p\cdot y
```

on an output variable $y$ for every row. Only a finite basis of these affine equations is needed. All listed columns are feasible and the inequalities enforce the support bounds. Every row has a winning column by the neighborhood choice. This gives equality of support on the neighborhoods. The output is bounded by the same opposite-price argument as in Section 1. For sufficiently large $n$ take a center with one visible singleton magnitude changed to two and its opposite. These are still silent prices and both lie outside $`\mathcal C`$, since a further visible coordinate of magnitude one differs from every normalized center by at least $1/2$ after normalization. The equality of the **entire** remaining tested faces now follows by directional derivatives. This proves the width claim and checks the quantifier on fresh preimages. A tilt's function is to read the old polytope, never to assume a new identity for a noneligible price.

The full matrix in this characterization includes entries for which **both** the price and the exposing price of the column are outside the center boxes. A given column could still be exposed inside as well. Reusing a list at a different price need not preserve any chosen translated point. The first missing implication for a rank argument is a superpolynomial bound on these widths over every such pair, or a transfer from a genuinely smaller family that forces it. A single unshared column for every cell cannot justify the factorization. No entropy or level-set lower bound alone supplies these missing hypotheses. In particular, for the proposed test using one silent symbol from each of $r$ blocks as a column label, **any** fixed output column per label on the corresponding signed singleton faces gives a polynomial-width numerical table after Section 2, even with all real row prices. Subtracting each physical row's minimum slack across all completions at that label leaves nonnegative column factors on those same positions for the simultaneous zero choices. Such centering cannot by itself force the desired width on every near-minimum presentation. A successful transfer must exploit additional demands or explain why it can select a different presentation within budget.

**Why the two conclusions coexist.** At a minimum, (12) counts all possible positive incidences in a two-sided test. It imposes no lower bound on their magnitude. After the paid change, one may choose zero old slacks or strictly positive old slacks on those very same outputs. The former gives the exact numerical statement. The latter disallows old dual multipliers at the tested prices. No implication that every preimage has zero old slack was used. A finite cap exactly equal to the minimum would need a separate argument.

## 4. Provenance and verification

The [first comparison](overlap.md#attribution-and-checks) records the prior residue and Boolean neighborliness comparisons and the distinction between $n$, $D$ and the bit length of the objective. The [second comparison](universal.md) at `118c3731632d81623ed8bac5be029fcfb0002bad` supplies the local marker estimates and their exact cost. For other checkout sources here the pin is `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`.

* [LP strict complementarity, Theorem 1](https://web.stanford.edu/class/msande314/lecture05.pdf#page=3) and the [strict face argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-width/completion.md#a-common-choice-at-every-tie) supply the common strict choices. The removal argument uses the actual price neighborhoods and all ties in this question.
* [Braun, Fiorini, Pokutta and Steurer, v3 of 16 May 2014, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) treat nonnegative factorizations for nested polyhedra. The [full matrix comparison](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#1-fixed-bodies-and-arbitrary-extra-prices) takes all relative facets. Section 3 applies the same slack equations to neighborhoods and retains both required faces without global containment of the original hull by either lift.
* The [selector localization proof](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-red/localization.md) confines every optimal split on a price list using a strict witness. Here the two additional branches protect the active price neighborhood and the opposite column comparison, with relative control for arbitrary choices and an exact joint completion. The [common slack test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) uses common columns and bounded shifts. Its hypotheses are not inferred here.
* Alongside the earlier searches I checked strict complementarity, slack caps, active rows and localization in the program records, and citation and reference matches for `1204.0957` and `1711.00891` and their journal records `10.1287/moor.2014.0694` and `10.1007/s10107-018-01358-9`. The local snapshots in [overlap.md](overlap.md#attribution-and-checks) include selected OpenAlex citation updates of 30 December 2026, with missing reference coverage. No priority claim. The geometric estimates use no unverified complexity assumption.

[Cross.lean](Cross.lean) checks the normalized two cases for (15), the loss gap, strict multiplier exclusion, the relative payment comparison and the two algebraic steps in (12) and certificate retention. The seven statements report only `propext`, `Classical.choice` and `Quot.sound`. The remaining geometry, existence of constants, nonnegative rank transfer, costs and asymptotic statements are hand proofs. No independent check is claimed.

[cross.py](cross.py) checks 30,996 rational branch mixtures including each possible adjacent branch tie, 1,014 relative comparisons including padding, and the 24 position incidences and six misses on the edge example. It tests the inequalities after normalization. The finite checks supply no general lower bound.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-silent
python3 -B "$d/cross.py"
node graph/github_math.cjs "$d/cross.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cross.lean")
```
