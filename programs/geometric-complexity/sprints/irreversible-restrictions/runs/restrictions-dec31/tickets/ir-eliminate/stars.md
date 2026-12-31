# One nearly minimum graph with few strict gates for every bit fixing

**Author result for [signed](../../../../../../OBLIGATIONS.md).** The [one-cone example](cone.md) tests the step from a large union to one price. Could a proof instead force the union to be large on some ordinary bit fixing, simply because the graph is close to minimum and has no easy slot fixes in its expensive part?

For **every** $`m\ge4`$ and nonempty set $T$ of labels, put $`t=|T|`$. Let $E$ contain all pairs meeting $T$ and $`e=|E|=tm-t(t+1)/2`$. Start from **any minimum** exact homogeneous circuit for $`h_m`$. There is a homogeneous circuit for the same full target, using its original $`G(m)`$ physical maxima once each and adding

```math
 K=3e+4m+8t+2.                                                \qquad (8)
```

* On the entire closed normal cone of **either** fixing of **any** label in $T$, all original maxima tie. Even the **union** of strict gates within each such cone has size at most $7m+8t-1$.
* Any simultaneous slot fixing anywhere preserving the scalar on all prices must leave every original gate unfixed. This includes fixes involving the added comparisons.
* The new input map to the old graph equals the identity on an open set. Among maps with that property and sending all these cones to zero, at least $m+e$ maxima are necessary for the map alone.

This holds for a single graph before choosing the fixing. With $T$ all labels, (8) is $`o(G(m))`$ by the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). With $`t=o(\log m)`$, even $`K=o(G(m)/m)`$. The test is sharp about its **additive** allowance. The graph is larger than a minimum. It can discard the added comparisons by joint slot fixing. The cost bounds below concern the graph as supplied.

## Coordinates and cones

Use spins $`s_i=2x_i-1`$ and score

```math
 H(s)=\sum_i h_i s_i+\sum_{i\lt k} J_{ik}s_i s_k .
```

Expanding the binary score gives an invertible linear change of input, with $`J_{ik}=w_{ik}/4`$, $`h_i=w_i/2+\sum_{k\ne i}J_{ik}`$ and a linear constant correction. Use symmetric indexing without counting any edge twice. These operations and their inverses cost no maxima. Absorb the linear corrections into the old graph to compute the maximum spin score. Its minimum is still $`G(m)`$. The model, homogenization and physical charge are those of [the first proof](cone.md#the-separation).

For a fixed $`j\in T`$ and $`\tau=\pm1`$, every word with $`s_j=\tau`$ wins precisely on the cone

```math
 J_{ik}=0\quad(i,k\ne j),\qquad
 h_i=-\tau J_{ij}\quad(i\ne j),\qquad
 \tau h_j\ge\sum_{i\ne j}|J_{ij}|.                              \qquad (9)
```

Indeed constancy on the slice kills the indicated nonconstant coefficients by independence of distinct spin monomials. Flipping the center for arbitrary neighbors gives the last inequality. Equality may expose more words, so use a strict last inequality for the exact child. We show that the entire input to the old graph vanishes on (9).

## A common threshold for competing stars

Use just the edges in $E$ for the following sums. Write $`S=\sum_E |J_{ik}|`$, $`\rho_i=\sum_{k:ik\in E}|J_{ik}|`$, $`b_i=\sum_{k:ik\in E} J_{ik}`$. Compute

```math
 \delta=\min_{j\in T,\ \tau=\pm1}\max\left(\rho_j-\tau h_j,\ S-\rho_j,\ \sum_{i\ne j}|h_i+\tau b_i|\right).\qquad (10)
```

This is nonnegative and zero on (9). The two sets of absolute values in the last term are shared over **all** candidate centers. Let $`\lambda\ge1`$ be a real scale to be chosen large, and set

```math
 P=\min(|J_{12}|,|J_{34}|),\qquad D=2\delta+\lambda P.
```

Both vanish on (9), since a star cannot contain two disjoint edges. Use separate thresholds $`C_l=\lambda^{2l}D`$, numbering all signed edge tests first, then all signed field tests, consecutively from one. Every threshold is at least $`2\delta`$. Different powers are needed only for the joint slot test.

For each $`ik\in E`$ and sign $`a=\pm1`$ form

```math
 R_{ik,a}=[aJ_{ik}-C_l]_+,\qquad
 r_{ik}=\sum_a R_{ik,a},\qquad
 J'_{ik}=J_{ik}-\sum_a aR_{ik,a}.
```

Keep all other interactions unchanged. Put $`U_i=\sum_{k:ik\in E}r_{ik}`$ and

```math
 V_i=\min(U_i,[\lambda h_i]_+),\qquad h'_i=h_i+U_i-2V_i.          \qquad (11)
```

The correction to add to the returned maximum so far is $`\sum_E r_{ik}`$.

**Why this preserves the maximum.** Choose a minimizer $`j,\tau`$ in (10) for the proof only. Every positive $`r_{ik}`$ must be on a center edge because the total off-center mass in $E$ is at most $`\delta`$. For each such edge $ij$ we have

```math
 |h_i+\tau J_{ij}|\le |h_i+\tau b_i|+|b_i-J_{ij}|\le 2\delta
     \le C_l\lt |J_{ij}|
```

where $l$ belongs to its positive excess. Thus $`h_i`$ has sign $`\sigma_i=-\tau\,\mathrm{sign}(J_{ij})`$ and $`|h_i|\ge r_{ij}`$. If any excess is positive, the remaining mass incident to $j$ is at least one such $`C_l`$, so

```math
 \tau h_j\ge\rho_j-\delta\ge U_j.
```

Consequently $`U_i\le|h_i|`$ everywhere. Formula (11) subtracts $`U_i`$ from the magnitude in the preferred orientation, with $`\sigma_j=\tau`$ whenever needed.

On edge $ij$ with a positive excess, let $`x=\sigma_i s_i`$ and $`y=\tau s_j`$. Accounting for both fields, the interaction and the constant correction, the new score minus the old is

```math
 r_{ij}(1-x-y+xy)=r_{ij}(1-x)(1-y).
```

These increases add. A word with positive total increase has the center and at least one such leaf both wrong. Flip the center to $`\tau`$. In the changed score the gain is at least

```math
 2\big((\tau h_j-U_j)-(\rho_j-U_j)+2C_l\big)\ge0 .
```

All center edges belong to $E$. The named wrong leaf contributes **positively** with remaining magnitude $`C_l`$, so compared with charging every remaining edge negatively it returns twice that magnitude. After the flip the increase over the original score is zero on every changed edge. Thus every changed score is bounded above by an original score, while no word decreased. This proves equality of maxima including ties in value.

**Remove leftover fields.** For $`i\in T`$ and $`a=\pm1`$ compute

```math
 B_{i,a}=[a h'_i-(\rho_i-U_i)-C_l]_+,\qquad
 h''_i=h'_i-\sum_a aB_{i,a}.
```

Use $`h''_i=h'_i`$ off $T$. Feed $`(h'',J')`$ to the old graph and add $`\sum_{i,a}B_{i,a}`$ as well as the first correction. A reduced field still dominates the full remaining incident mass, so flipping its bit to its preferred value cannot decrease the changed score. Fix all such bits this way, one after another. Their adjustments including the constants then vanish. As before this proves equality on every price. Using just $T$ here matters because only those rows are guaranteed to have every incident interaction counted.

On (9) the thresholds vanish, every interaction disappears, the leaf fields vanish and any remaining center field is removed. This also holds at equality and at zero. Positive homogeneity makes every old comparison tied there.

**Counts.** The $e$ edge magnitudes, $2m$ shared absolute values, $4t$ comparisons for triples, $2t-1$ for their minimum, three probe comparisons, $2e$ signed edge excesses, $2m$ comparisons in (11) and $2t$ field excesses give (8), using separate probe gates. On one cone, only the $m-1$ center edges can ever give nonzero gaps among the edge magnitudes and the signed edge tests. Even charging all remaining new gates gives $`3(m-1)+4m+8t+2`$.

## Robustness under fixing several gates

Here is the precise claim. For every sufficiently large $`\lambda`$, **no** simultaneous fixing to slots in the whole graph can preserve its scalar on all prices while fixing one or more old maxima. The old graph need not have any genericity property. Only its global minimum size is used.

Suppose otherwise. There are finitely many patterns of fixes, so one bad pattern works along an unbounded sequence of scales. The old graph with those old fixes alone is wrong on some open set by minimality and continuity. Choose a bounded open box of failure in field and edge space with both probe edges bounded away from zero. Shrink it so the modified probe has fixed sign and magnitude bounded away from zero. This is possible because a fixed or free comparison implementing $`|z|`$ by $`\max(z,-z)`$ returns one of the two signs of $z$. A fixed or free final minimum still returns one of its inputs.

Keep a common bounded box of edge prices from this test. Add bounded open field boxes realizing **every** spin word as unique winner throughout that edge box. Large fields of the prescribed signs suffice. We use the original failure box and all these additional boxes together.

### Linear pieces determine the coefficients of the excesses

For each scale refine into full-dimensional open cells of fixed choices and a unique true winning word $s$. Their union is dense, with an arbitrary consistent choice on identically tied comparisons. The slope of the old resolved graph on its own inputs is a fixed vector $`(\alpha,\beta)`$. Initially it need not be a spin word. For any formal choice the resulting scalar slope on raw inputs is a vector polynomial in $`\lambda`$. The list of polynomials is finite. Except at finitely many scales, matching a true word's slope on an open cell requires a polynomial identity, since a nonzero polynomial in one variable has finitely many roots.

On one such cell, distinguish a selected excess (its affine argument chosen) from a zero slot. Expand the resolved output as a linear expression, keeping the selected excesses as temporary variables. A resolved $`V_i`$ in (11) is $`U_i`$, zero or $`\lambda h_i`$. Substitute the field excesses first, then the edge excesses, collecting each one's total scalar multiplier **before** inserting its threshold. These multipliers are independent of $`\lambda`$. In particular no excess is multiplied by a scale in (11). The only bare scale outside the thresholds comes from $`\lambda h_i`$.

The coefficient of degree $2l+1$ is exactly the negative of the multiplier of selected excess $l$ times the modified probe form. Indeed the other part of this threshold has degree $2l$, and the modified (10) uses no scale. The probe form is nonzero. All selected excess multipliers therefore vanish. Equivalently in this linear expression we can set all the excess variables to zero. This last statement follows by eliminating backwards, first the field excesses with zero multipliers and then the edge excesses.

The constant coefficient now forces $`\alpha_i=s_i`$ and $`\beta_{ik}=s_i s_k`$. The degree-one coefficient forbids any $`V_i`$ reading $`\lambda h_i`$, since each such term contributes $`-2s_i h_i`$ and these are separate coordinates. This argument is about affine forms on open cells. It does not assert that substituting arbitrary formal signs gives a legal derivative.

### Force a contradiction on one bounded family

Throughout the chosen boxes, the modified $D$ has the sign of the modified probe and magnitude bounded below by a positive multiple of $`\lambda`$ for sufficiently large scales. All other terms of the modified (10) are bounded. Thus each edge excess has constant selection status there, even if fixed. The same holds for field excesses because their thresholds have higher powers than all edge thresholds. This uses the order of the numbering and that (11) grows at most as the larger of $`|U_i|`$ and a constant times $`\lambda`$ plus bounded terms.

A selected field excess of sign $a$ has multiplier $`1-a s_i`$, which cannot vanish for both values of $`s_i`$. Hence none is selected. At a vertex incident to a selected edge excess, $`U_i`$ has a fixed sign and dominates $`\lambda |h_i|`$ uniformly, by the largest selected power there. Thus the minimum in (11) chooses one and the same slot throughout these boxes, even if fixed. If that slot is the second, the preceding coefficient test forces its reading to be zero on all the open cells. Write $`d_i=-1`$ for the first slot and $`d_i=1`$ for the zero second slot. On such cells $`h'_i=h_i+d_i U_i`$.

A selected edge excess of sign $a$ now has multiplier

```math
 1-a s_i s_k+d_i s_i+d_k s_k .
```

Its average over the four endpoint signs is one. All four occur in the test boxes with the same $`d_i,d_k`$. This contradicts vanishing. No excess is selected. Now $`U_i=0`$ everywhere on the open cells and all $`V_i`$ vanish by the degree-one test. Thus on a dense subset of the failure box the input map is the identity and both scalar corrections vanish. This contradicts the original old-graph failure.

The claim does not protect the extra comparisons. Fix all excess gates to zero and the minima in (11) to $`U_i`$, and the original graph is restored. In particular a preliminary valid pruning can change the strict count on the test cones.

## Cost of collapsing the cones and the record test

For the unchanged graph on a bounded open set with probe bounded away from zero, large scales turn off all excesses. The input map is the identity there. Conversely any homogeneous map given by $k$ shared hinges has the form $`Lw+C y(w)`$, where $y$ lists the $k$ hinge readings. If the map is the identity on an open set, the image of $I-L$ lies in the column span of $C$ by linearity. Whenever the map returns zero, $Lw$ lies there too, so $w$ does as well. Cones (9) for both orientations span all field coordinates and the $e$ interaction coordinates in $E$. Indeed the center field is free in the span, and the two orientations of a single edge with its compensating leaf field yield the edge and the leaf field separately. Thus $`k\ge m+e`$. This prices a separate input map under the two stated requirements. It gives no such additive lower bound on the original circuit.

With $`M=G(m)+K`$ the fraction of strict maxima even over a single entire ordinary fixing cone is $`O(m/M)=o(1/m)`$. This is below [the record threshold](../../../../SPRINT.md#the-test-at-a-hard-length) for $k=1$ for every fixed power $`A\ge4`$, for cubic, near cubic, the first stated diverging gain and any fixed positive fraction. At a price in the relative interior the derivative on retained directions is exactly $`h_{m-1}`$, since every retained word is present. Keeping all tied gates costs $`M-|I_q|`$ with no replacements. Alternatively restore the old graph by the valid fixes above and take its derivative at that same price for cost $`G(m)-|I_q^{\mathrm{old}}|`$. Neither comparison establishes the needed loss at a record minimum. In particular the $K$ extra gates disappear from any saving measured against the original graph.

The example rules out a one-label strict-count proof uniform over graphs within the specified additive allowance even with all original gates protected against simultaneous fixes. It leaves exact minima, other faces, further derivative pruning and the unrestricted two-lift cost open.

## Checks and comparison

[Stars.lean](Stars.lean) verifies the leaf estimate, edge adjustment, recovery by a flip under the displayed margin bounds, the two support inequalities, the sign-dependent field update and the incompatible four multipliers. The six axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The complete graph construction, selection of a center, scale polynomial argument, cost and rank claims remain hand proofs. [stars.py](stars.py) checks 48,576 word comparisons in four labels, including 756 cone tests and 6,377 repairs by a center flip. It includes equalities, near-cone perturbations, both orientations and three choices of $T$. It checks individual score inequalities without calling a solver. These tests do not prove the asymptotics or the simultaneous-fix statement.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-eliminate
python3 -B "$d/stars.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Stars.lean"
)
```

The last field reduction uses the elementary dominance principle in [Lewis and Glover, v1, 27 May 2017, p. 5, Rules 1 and 2](https://arxiv.org/pdf/1705.09844v1#page=5), also [Networks](https://doi.org/10.1002/net.21751). Their test fixes a bit in some optimum when one sign always wins. Here the changed score retains the full maximum as a scalar for all prices. The common threshold, simultaneous excess changes and protected old comparisons require the separate arguments above. The [earlier bypass](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e` controls backward influence and individual fixes. The present test counts every strict comparison whether influential or not. Priority and independent review are open.
