# One negative input can carry every label at once

**DUAL · structural obstruction on actual lifts · hand proof.** In the [whole-parent test](partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`, no small bank of negative inequalities suffices uniformly over departures. Here I determine what can happen **at one departure**. For a positive facet test, the normalized positive and negative slack vectors can be paired in every possible combination on actual matching translations. This holds for all newly tight slacks simultaneously, before choosing the multipliers.

There are three consequences for the [prefix test](../../reports/2026-12-31-100034-prefix-rank.md).

* Whenever the negative face shrinks at a substep, the normalized profiles of all $p$ label losses can be reproduced with exactly the **same negative input**. Any one newly tight negative row can pay the entire loss for every label at once, using one actual optimal multiplier across all columns. The prices and multipliers extend to the whole parent and the full tree.
* Conversely, on one history, at almost all substeps **no** choice of multipliers makes the negative input alone determine the positive shares at a separating facet of the original parent. This includes every fixed rule for splitting each negative payment among the positive rows. The earlier obstruction ran in the other direction.
* If allocation can respond to both columns, even the simultaneous feasible shares for each facet give no restriction on which positive profile can occur with which negative profile. A sole payer is possible at a shrinking step. Other multiplier choices may spread the payments. These facts leave the physical lower bound open.

## The two marginal vectors at a facet

Use the [sprint assumptions](../../../../SPRINT.md) and the [tree and notation](partners.md#one-tree-including-every-change-of-optimizer). The following local argument needs only three nonempty polytopes $C,Q,R=C+Q$, a maximizing price $w$ for which $`R^w`$ is a facet in the affine hull of $R$, and the actual lifts of $Q,R$. Write $u,y$ for the lifted points with outputs $q(u),r(y)$, slacks $`d_\ell(u),s_i(y)`$ and gaps

```math
 E(u)=h_Q(w)-w\cdot q(u),\qquad D(y)=h_R(w)-w\cdot r(y).
```

Let $K$ index the negative inequalities tight on the full preimage of $`Q^w`$ and strict somewhere on the parent. Define $J$ on the positive side in the same way. On strict columns take the following vectors.

```math
          V(u)=\big(d_\ell(u)/E(u)\big)_{\ell\in K},\qquad
          Z(y)=\big(s_i(y)/D(y)\big)_{i\in J}.                         \qquad (1)
```

The actual share vectors for optimal nonnegative multipliers $`\mu,\lambda`$ are $`\mu_\ell V_\ell`$ and $`\lambda_i Z_i`$. Each sums to one. Indices identically zero on the parent may be ignored. Every other index outside $K,J$ has coefficient zero by evaluation at all optima.

**Product lemma.** Suppose $E$ is positive somewhere. Fix any $u$ with $`E(u)\gt0`$ and any finite list of positive departures $`y_j`$ with $`D(y_j)\gt0`$. Fix any points $`c_j`$ relatively interior to $`C^w`$. There is **one** negative point $u'$ with positive gap and positive lift points $`y'_j`$ over $`q(u')+c_j`$ satisfying

```math
     V(u')=V(u),\qquad Z(y'_j)=Z(y_j)\quad\text{for every }j.          \qquad (2)
```

This is simultaneous over every choice of the two optimal multipliers. In particular the set of pairs of vectors in (1) observed over matching translates equals the Cartesian product of their two marginal sets.

**Proof.** Take an arbitrary lift $`u_0`$ over a relative interior point $`q_0`$ of $`Q^w`$. For $`0\lt t\lt 1`$ put $`u'=(1-t)u_0+tu`$. Its gap is $tE(u)$, and all entries in $K$ scale by $t$. For each $j$ put

```math
 \eta_j=\frac{tE(u)}{D(y_j)},\qquad
 r_j^0=\frac{q(u')+c_j-\eta_j r(y_j)}{1-\eta_j}.                       \qquad (3)
```

For sufficiently small common $t$, all weights are in $(0,1)$. The residual point $`r_j^0`$ lies in the affine hull of $R$ and its affine gap is zero by (3). It tends to $`q_0+c_j`$, a relative interior point of $`R^w=Q^w+C^w`$. Indeed relative neighborhoods in the two summands add to a relative neighborhood in their sum by surjectivity of addition on their direction spaces. Since the face is a facet, the gap hyperplane in the affine hull of $R$ equals the affine hull of the facet. Hence for all small $t$ the residuals lie in the facet. Lift each residual to $`y_j^0`$. The point

```math
                       y'_j=(1-\eta_j)y_j^0+\eta_j y_j
```

has the requested output. Its gap is $`\eta_j D(y_j)`$ and all entries in $J$ scale by $`\eta_j`$. This proves (2). In higher codimension the hyperplane condition alone would not suffice.

One may keep a fixed finite table. In each lift take finitely many generating points and recession directions, treating lineality with both signs. Every recession direction maps to zero in a bounded output, and all its differentials on $J$ or $K$ vanish because it can be added at any optimum. Thus each set in (1) is the convex hull of the vectors at strict generating points, by weighting the convex coefficients by the gaps and renormalizing. The table can include all pairs of these generators, in addition to any prescribed finite losing columns. On the selector faces below there is room for distinct $`c_j`$, arbitrarily close to chosen matching words. Choosing them successively in relatively open sets avoids repetitions of positive outputs with conflicting preimages. Each column then stays fixed across all prices. This asserts existence of additional actual columns. A preassigned list of vertex lifts alone need not contain them.

## A single payer and the choice of price

For every $`\ell\in K`$ put $`M_\ell=\max V_\ell`$. The finite description above gives $`0\lt M_\ell\lt\infty`$, with the maximum attained. The valid inequality

```math
                         E-d_\ell/M_\ell\ge0                          \qquad (4)
```

is tight on the entire negative winning face. Linear programming duality gives a nonnegative representation of its left side by physical slacks on the parent. Adding back $`d_\ell/M_\ell`$ represents the actual gap $E$. At a maximizer of $`V_\ell`$ all terms except this one vanish. Thus any specified $`\ell\in K`$ can be the **sole** payer. With (2) this holds on the same negative column for every positive profile in the list. The representation is fixed once for the price. We do not change the multiplier between labels. For arbitrary fixed $`\mu`$, the exact largest share of this row is $`\mu_\ell M_\ell`$. This can be less than one.

### At a successive substep

Return to $`p=t=m=\lfloor n/3\rfloor`$, selector masks $`\sigma`$, control $`c=x_h`$ and payload $`y_k`$ as in [the boundary tests](partners.md#the-model-and-the-boundary-prices). At each original parent minimize in order

```math
                  G_k=(c-\sigma_j)(y_k-\sigma_j),\qquad 1\le k\le m ,
```

then minimize the mask mismatch and refine as in that tree. Here $j$ is the selector label. On the immediate parent write $`C_{k-1},Q_{k-1},R_{k-1}`$ for the three polytopes, and use subscript $k$ for their exposed faces.

Each $`C_k`$ is a facet of $`C_{k-1}`$. Indeed every affine gap vanishing on $`C_k`$ has the form (2) of the [first note](partners.md#the-model-and-the-boundary-prices). The remaining mismatches with the first $k$ payload bits equal to $`\sigma_j`$ force the slopes on all other bits to vanish and fix the label intercepts. On the original target parent the functions vanishing on $`C_k`$ are exactly the span of $`G_1,\ldots,G_k`$, with independent slopes. The negative directions at the original parent start inside the target directions, and intersecting the latter with the new price kernel gives exactly the new target directions. Thus containment persists, and $`R_k`$ is a facet of $`R_{k-1}`$.

Fix a terminal translation $`q_*`$ on any completion. For each label use any positive lift of $`q_*+v_-`$ with $`c=1-\sigma_j`$, earlier payload bits equal to $`\sigma_j`$ and $`y_k=c`$. All these columns lose at this substep. Their positive profiles are carried by rows newly tight at this substep. These groups are disjoint across all $tm$ substeps on a path. By (2), **any** negative departure in the immediate parent can reproduce every one of those profiles with the same rescaled input. This uses the actual translated lifts even if the labels have different profiles or different numbers of positive payers.

If $`Q_k\ne Q_{k-1}`$, one may choose any newly tight negative inequality and apply (4) to it. If $`Q_k=Q_{k-1}`$, there are no new negative rows to pair with the positive losses. After [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md), each negative parent has the target parent as a summand, so it shrinks at every substep. Both assertions survive arbitrary lift replacement.

### Coefficients on the entire original parent

The preceding extreme choice can be made for all nodes of the tree without imposing a separate multiplier per probe. To see the extension explicitly, let $`w_0`$ expose the immediate parents on the original parent in the three bodies. Let $w$ be the current substep price, and prescribe any optimal multipliers on the two immediate parents. For the first step take $`w_0=0`$.

Take $`W=T w_0+w`$ with $T$ sufficiently large. On each original body $X$ with immediate parent $`X^0`$, finite vertex gaps give

```math
 h_X(W)-W\cdot x=T\big(h_X(w_0)-w_0\cdot x\big)+h_{X^0}(w)-w\cdot x.
```

On each lift subtract the prescribed combination of slacks from the right side. The residual is zero on the immediate parent. It is nonnegative on all generating points for sufficiently large common $T$ because every remaining point has strictly positive first gap. Its differential on every recession direction vanishes, since that direction can be added in the immediate parent. Duality represents this residual by nonnegative coefficients supported on the old tight rows. This preserves every prescribed contribution on the immediate parent. Thus one actual price and two actual fixed marginal readings work on the **whole** original parent, including all other winners and losers. The same argument extends through earlier parents if needed. A finite list of prescriptions permits a common choice of $T$ before looking at the individual columns.

The sole payer here is for one departure. Old rows may contribute elsewhere. In particular (4) does not give a fixed positive fraction of the label payment to that row uniformly over the original parent. This is consistent with the [small-bank obstruction](partners.md#which-partner-rules-fail).

## Reverse transfers on the original parent

A fixed split **from** the negative payments would give the positive shares from the negative input. Even allowing a different nonlinear function for every price fails on the following tests. Here the function may inspect the price, the two dual lists, the whole history and the negative lift point. It cannot inspect the translated target or the positive preimage.

Use the same polynomial cost assumption as in the [certificate theorem](partners.md#whole-parent-certificates). On one history, at every control step and all but $`O(\log^2 n)`$ of the same indices $k$, take **any** facet $F$ of the original $`R_0`$ containing $`R_k`$ and excluding one marked $`q_*+v_-`$. Such a facet exists since $`R_k`$ is the intersection of the facets containing it. Use its exposing price on the original parent. Its supporting face on $`R_{k-1}`$ is exactly $`R_k`$ by the facet property there. The facet property on $`R_0`$ lets us apply (2) to the whole original parent.

**Theorem.** At every such test, for every choice of optimal multipliers, there are two actual matching translations with the same negative point and different normalized positive shares. All necessary additional columns may be fixed before choosing the multipliers. No negative input rule as above is exact.

**Proof.** First ensure that on the selected history the negative price is nonconstant and that no positive slack on the original parent is a positive multiple of the gap of $F$.

* If the negative price were constant, a positive row paying on the excluded column would be zero above every translate of $`C_k`$ by the entire negative parent. This would be an empty bank in the certificate proof. More directly, the price would pin the mask by equation (6) of the [first note](partners.md#a-bank-limits-the-masks) with the empty bank.
* Each individual positive slack proportional to a nonconstant facet gap specifies just one such gap up to positive scale, since the lift maps onto $`R_0`$. At a fixed original parent and index $k$, each such gap serves at most $`2^{p/2}`$ masks with a good completion, in the terminology of [the direction estimate](partners.md#free-directions-at-the-terminal-negative-face). Indeed it vanishes on $`C_k`$ in the target and on the terminal negative face in the negative summand. It detects the $k$-th bit by the excluded column. At every other use, the same negative price vanishes in differential on the other terminal directions. Equation (6) again forces agreement on all but $p/16$ labels.

Together with the first note's exclusion for the small banks, the fraction excluded at each original parent is at most

```math
                 m\big((a+2)^s+b\big)2^{-p/2}=o(1),
       \qquad s=\left\lfloor\frac{p}{8\log_2(a+2)}\right\rfloor .
```

The quantifier over possible completions is taken before choosing each mask. Choose the history avoiding all exclusions. At the end discard the same exceptional indices as in the first note.

Apply (2) on $`R_0`$ to the facet $F$. If the negative input determined the shares, the positive share vector would be constant on the list of all strict positive generators, hence everywhere by (1). Some coordinate would have constant share $`\gamma_i\gt0`$. Then $`\lambda_i s_i=\gamma_i D`$ on the whole lifted parent, including the winners, contrary to the choice of history. This proves the theorem.

### The cost of allowing both inputs

For clarity, take one facet test and allow an arbitrary nonnegative transfer array between the actual positive and negative shares after seeing both inputs. Write $z,v$ for these two probability vectors. Requiring the positive demands $`z_i`$ and negative capacities $`v_\ell`$ forces the column sums to be $`v_\ell`$ by equality of totals. Conversely the product array $`z_i v_\ell`$ has exactly those marginals. Thus unrestricted allocation at a single test introduces no additional constraint on the pair of profiles. Equation (2) proves that the entire product is realized by genuine columns, including the profiles of all marked losers.

For example, if every label is billed as a unit, then the largest possible total billed to one index $`\ell`$ at the substep, with fixed $`\mu`$, is exactly $`p\mu_\ell M_\ell`$. The upper bound follows from (1), and (2) attains it at once for all labels. Formula (4) allows this number to be $p$. This is a direct obstruction to inferring different payers from different labels, even with exact payments. Counting these $p$ uses as $p$ physical losses would duplicate the same row.

There is also a quantitative restriction on a rule with predetermined nonnegative allowances $`A_{i\ell}`$, but with free redistribution within the allowances on each column. At a separating facet on the original parent, suppose the rule requires

```math
                        z_i\le\sum_\ell A_{i\ell}v_\ell
                    \quad\text{on all matching translates}.           \qquad (5)
```

Let $`\alpha_i=\max z_i`$ over the positive marginal. By (2), (5) holds exactly when $`\alpha_i\le\sum_\ell A_{i\ell}v_\ell`$ for every negative profile. For any $`\alpha_i\gt0`$ the set

```math
               L_i=\{\ell:\mu_\ell\gt0,\ A_{i\ell}\ge\alpha_i\}
```

forces the negative face of the price when its slacks vanish. Otherwise a strict negative departure with all these slacks zero would give a weighted average strictly less than $`\alpha_i`$. The set is tight at the terminal negative face. It therefore certifies every row paying on the excluded mark, since translating $`C_k`$ by that negative face stays in $F$. The first note implies $`|L_i|\gt s`$. This conclusion needs the actual magnitudes in (2). It still allows the same entries to be used at many prices.

**Decision.** Every assertion concerns the same two given lifts, before or after ordinary padding of cost at most $a+2b$. The common negative input and the one-row extreme are available at every shrinking substep of the tree, including after arbitrary replacement. The obstruction to a split using just the negative point holds for every multiplier choice on the selected history. A lower bound must still force a charge across **different** prices or columns that cannot be discharged by these compatible payments. In particular no argument here forces $`ptm\le C(a+b)`$ or improves the [unrestricted benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). The result uses actual translated interior columns, with every additional price valid on them. It does not identify the profiles on a specified list of vertex lifts or force all departures to have one payer.

## Checks and sources

[Profiles.lean](Profiles.lean) checks the residual gap, the two normalized rescalings, the sole payer at the maximal ratio and both marginal calculations. Lean 4.19.0 with trust zero uses only `propext`, `Classical.choice` and `Quot.sound`. The polyhedral statements, the choice of history and the passage to a fixed finite table are hand arguments. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partners
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Profiles.lean")
node graph/github_math.cjs "$d/profiles.md"
```

The [first note and source checks](partners.md#checks-and-provenance) supply the mask and projection estimates. The [supervisor's crossing test](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` compares marks at different prices and forces two **different** negative rows within a crossed pair. The common input here concerns all label profiles at a **single** price. These statements are compatible. For general background, [Gouveia, Parrilo and Thomas, Proposition 2.8 and Remark 2.3](https://arxiv.org/pdf/1111.3164#page=6) treat exposed faces of lifts and extensions of factorization maps. The present test keeps actual physical slacks and pairs arbitrary profiles on a common translated column.

I compared indexed work on exposed facets, Minkowski sums, nonnegative factorizations and slack profiles in the same semantic and academic snapshots as the first note, and searched the published program directly. I checked indexed references and citations under arXiv 1111.3164 and [its journal DOI](https://doi.org/10.1287/moor.1120.0575). Bibliographic links and older sources have partial coverage.
