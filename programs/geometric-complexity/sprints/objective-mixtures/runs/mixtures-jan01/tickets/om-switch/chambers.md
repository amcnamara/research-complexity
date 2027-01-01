# Factorially many changes still leave the smaller problem inside each region

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · final adverse test. Keep [the model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` and [the signed matches](control.md) at `df6e7ee6b5e9cfcda98254dabf6634ff8b07ec04`.

Two statements separate the remaining issue.

* For **any** redesigned $Q$, every prescribed ordering of a bank of $`\Theta(D)`$ pair frequencies allows an anchor from which a whole smaller copy of the benchmark survives. It keeps the **four modes**, every word, every mixture and all vertices of one projected face, with losing columns and ties. All these prices have identical label frequencies. Inequalities or factors active at the anchor cannot pay for the smaller copy.
* One lift of cost $`O(D\log D)`$ can provide $`2^{\Theta(D\log D)}`$ pairwise disjoint maximizing faces, each with the **entire** required matching space of changes. The positive width required even **within each one** is exponential. The order comparisons use the same labels as the smaller copy. This rules out deducing a higher unrestricted order just from the matching spans, their [common-row ranks](intersections.md) and this many winner changes.

These are author deductions. No upper bound for the unrestricted joint width is inferred.

## 1. The price regions

Take $`m\le r/8`$ the largest power of two, $`m\ge2`$, and keep the original pin $p$ and the set $F$ of $`3r-6m-1`$ fillers from the signed matches. Use masks consisting of $p$ plus $`R=r-1`$ members of $F$. These masks belong to **every** matching list $`\mathcal T_j`$ since they hit precisely the pin on the matched words. We now use different target columns in the same table.

Put $`r'=m/2`$, $`n'=12r'`$, $`k'=3r'`$ and $`d=k'+2`$. In $F$ allocate $d$ complementary pairs valued $`x_i,1-x_i`$, a new pin $h$ valued one and the rest as zeros. There are at least $`R+2`$ zeros. Use the original mode $`(s,t)=(0,1)`$ and set $p$ and all positions outside $F$ to zero in these new columns. Thus on a mask containing $p$ the loss is $g$ applied to the hit count inside $F$.

Let $`\mu`$ be the uniform average of all these masks tight on the entire new cube. Split the first $k'$ variables into nearly equal parts $U,V$. Monitor only pairs of **positive** literals $`(i^+,l^+)`$ with $`i\in U,l\in V`$, giving $`L=|U||V|=\Theta(D)`$ slots. Their frequencies at $`\mu`$ are identical by symmetry.

For one such pair take two alternatives $`B_0=\{h,f\}, B_1=\{i^+,i^-\}`$ and two more $`C_0=\{f'\}, C_1=\{l^+\}`$ with distinct zero labels $f,f'$. Put $`A_{ab}=\{p\}\cup B_a\cup C_b\cup Z`$ with $Z$ the same $`R-3`$ other zeros in all four. The signed change

```math
         \delta_{A_{11}}-\delta_{A_{10}}-\delta_{A_{01}}+\delta_{A_{00}}
```

has zero mass and zero single-label changes. It raises just this monitored pair by one, leaving all other monitored pairs unchanged. All four masks are tight since $`B_a`$ contributes one. Add sufficiently small positive multiples of these changes with coefficients in any prescribed strict order $`\pi`$. This gives $`\mu_\pi`$ with all the same positive mask positions and all the same first moments as $`\mu`$. The anchors can lie arbitrarily close together.

## 2. The whole smaller model on one face

Index the smaller mask layer by $`A\subseteq[k']`$ of size $r'$. Use a mask containing $p$, the positive literals of $A$, both extra positive literals at positions $`k'+1,k'+2`$, and a fixed set of zeros to reach size $r$. Call this mask $`B_A`$. Assign the two extra bits $`s',1-t'`$ respectively and the first $k'$ bits their smaller membership values. Its loss is exactly

```math
                   g(s'+1-t'+|A\cap V'|),
```

where $V'$ gives the smaller word's labels set to one. Unused smaller bits only duplicate columns and can be copied into unused original bits. Use the [marginal correction (2)](orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) on the $R$-masks in $F$ with the new pin, and reinstate $p$ throughout. It applies here with any number of spare zero labels at least $`R+1`$. This gives

```math
       D_A=\delta_{B_A}-\delta_T-\sum_{i\in F\setminus\{z\}}
              (\mathbf1_{i\in B_A}-\mathbf1_{i\in T})E_i,\qquad
       \lambda_{\pi,A}=\mu_\pi+\epsilon D_A ,                           \qquad (1)
```

where $T$ is tight, $z$ is a zero label and each $`E_i`$ is a difference of tight point masses moving membership from $z$ to $i$. All signed changes have zero mass and preserve every label frequency. Their negative entries occur only at positive anchor positions. One sufficiently small positive step keeps every price valid and every monitored comparison strict. The target losses, including all four modes, are scaled by $`\epsilon`$.

Now fix any negative body $Q$ with a real lift of size $a$ and joint width $b$. Put $`H_\pi=Q^{u_{\mu_\pi}}`$. Decrease the common step so that every negative vertex outside $`H_\pi`$ still loses throughout the hull of (1). For each outside vertex compare against a fixed member of the face, using the finite strict gaps at the anchor. Within the face, comparisons are exactly those of the signed readings $`u_{D_A}`$ scaled by $`\epsilon`$. These are quadratic functions of the smaller mask membership, since the additional mask positions in $`B_A`$ are fixed and the correction coefficients are affine. As in [the direct reading comparison](orders.md#1-scope-of-the-price-comparison), the smaller direct reading map has a linear right inverse on these quadratics. Map $`H_\pi`$ by this linear identification of its readings into the smaller ambient space, obtaining $`Q'_\pi`$.

Every image vertex has a vertex preimage on $`H_\pi`$. Keep one for all rows. The image retains exactly the negative comparisons at all convex combinations, hence all negative losses at those columns up to the step. Thus the smaller table occurs as a subtable scaled by $`\epsilon`$. No optimizer consistency between different mixtures within the face was needed.

Let $`J^-,J^+`$ be positive supports of any negative dual certificate and joint row factor at $`\mu_\pi`$. In the lift restricted by the exposure equation, all inequalities of $`J^-`$ are tight identically, so may be replaced by equations. At the anchor every selected word and every selected negative column together have zero loss. All column factors on $`J^+`$ therefore vanish there. Using the same columns at all smaller prices proves

```math
 \mathrm{xc}(Q'_\pi)\le a-|J^-|,\qquad
 \mathrm{rank}_+(S_{Q'_\pi})\le b-|J^+|,\qquad
 B(n')\le a+b-|J^-|-|J^+|.                                           \qquad (2)
```

The argument works for unbounded lift fibers, redundant inequalities and arbitrary changes of row factors in a signed kernel. It applies to every $`\pi`$ with the **same** two original systems. One cannot add (2) over the orders. For example [the direct count](orders.md#2-an-order-count-for-the-smaller-benchmark) implies that even the complement of $`J^+`$ must contain $`\Omega(D\log D)`$ indices here.

## 3. How often must a chamber split?

Use $r'$ smaller labels for a free subset and pad by the others as in the [common point test](../../../../MODEL.md#cheap-checks-before-investing). A list of $N$ negative points meeting the corresponding maximizing faces in one chamber must satisfy $`Nb\ge(3/2)^{r'}`$ by the usual fixed-column rectangle count. This bound persists if one requires **full support on a matching list**. For each match $j$, average uniformly on $`\mathcal T_j`$ to get $`\theta_j`$. Replace all tested prices by

```math
                      (1-\eta)\lambda+\eta\theta_j                    \qquad (3)
```

for sufficiently small $`\eta\gt0`$. This keeps the monitored order. The first moments are still identical across the tests for this step, even across $j$. Indeed swapping the two literal labels of any independent sign and all its copies preserves the tight list. Relabeling the $Z$ bank takes one tight list to another, and the base list is transitive on its $Z$ positions by simultaneously permuting the $X$ positions. Fillers are untouched.

At these finitely many original tests, an outside vertex cannot start winning after sufficiently small perturbation, by the strict gap to an old winner. The whole new maximizing face is therefore contained in the old one. Any cover after perturbation covers the old tests and obeys the same bound. This conclusion concerns points meeting faces. Different chambers may reuse the same points for a general $Q$.

The [OUTER packing](../om-outer/grid.md) at `f158d26149798ca79c0526ac674b76ca22e4c86a` gives a stronger count inside (1) if one uses that author proof. At polynomial $b$ apply it to the smaller $`Q'_\pi`$ using (2) and $`n'=\Theta(n)`$. This gives $`2^{\Omega(n^2/\log n)}`$ pairwise disjoint negative faces in each prescribed order region. Pull them back on $`H_\pi`$ by the fixed map, then apply the same finite-gap observation for (3). All these larger tests also preserve individual label frequencies because (1) does so on the entire smaller simplex. Neither the basic bound nor the counterexample below depends on that packing.

## 4. One physical lift with many switches and large shared ranks

Use the body of [the adverse example](control.md) and add the ordinary permutahedron on the $L$ monitored physical pair slots, with zero elsewhere. This is a single body independent of the match, order and smaller mixture. Product lifts and the [Goemans bound with AKS input](orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) cost $`O(D\log D)`$ in total. The direct scores of the extra slots are the negatives of the monitored probabilities. Each strict order forces one distinct maximizing permutation by swapping inversions.

In (1), every original control point reads the same value across all those prices. All masks use the original pin once and only original fillers besides it. The control's formal outputs satisfy this tight equality, so the value is zero. The added term has the same optimizing vertex everywhere within a prescribed order. This gives a common point and forces $`b\ge(3/2)^{r'}`$ in each order.

In (3), the whole original maximizing face for match $j$ persists, since the original component has zero evaluation on every mask used in (1). It has exactly the full space $`E_j`$ of reading changes. The faces for different matches are disjoint. At a mask with just a nonuniversal opposite pair of $X,Z$ and fillers, the pair is complementary in only the given match. Strict gaps at every lifted vertex whose center weights charge a different match were preserved by the [choice of scale](control.md#5-why-a-fractional-point-cannot-break-a-tight-mask). Hence any lift over a winning point has all its weight on the given match. Distinct orders are disjoint by the extra permutahedron. A point winning at both prices would force both components in **any** decomposition of it to win at both. We therefore have $`mL!`$ pairwise disjoint faces at the full-support prices, each still carrying the required graph. For the intersection charge choose generic points in the relatively open strict-order regions of the matching simplices. This separate choice need not preserve the fixed first moments of the tests in (3).

Even the width of the **interior tests alone**, for each match and order separately, is exponential for a sufficiently small common step in (3). Restrict to the finite smaller disjointness rows and word columns and fix a negative point winning there, independent of the row and of positive $`\eta`$. This exists by the preceding exposure calculation. One can choose a vertex of the sum. As $`\eta`$ tends to zero the submatrices converge entrywise to the scaled target test from (1). A finite matrix bound on nonnegative rank is closed. Indeed normalize each nonzero row of the fixed-length column dictionary to sum one, using any probability row with zero multiplier for an unused term. Each row's coefficients are bounded by its row sum. A convergent subsequence now gives factors of the limit. Since width strictly below $`(3/2)^{r'}`$ is an integer bound, the rectangle contradiction at the limit gives the claim for all sufficiently small steps. There are only finitely many matches and orders at each size.

This shows why even a factorial number of changes, full required direction spaces and large common hidden ranks do not settle the negative design question. A cheap joint table would need **further splitting within each region** or would violate Section 3. The control fails this test. No claim is made that the required splits at every scale can be assembled in one inexpensive lift. The next distinct test is whether the same indices can meet (2) through many such restrictions **and** realize the further disjoint faces within them at arbitrary overlaps. The unrestricted order, priority and independent verification of these deductions remain open.

## Checks

[Finite replay](chambers.py) uses `replay.py` for $g$. It tested all modes on 3,936 entries and 141 integer-weight rows for label and ordering preservation at $`(r,m)=(16,2),(32,4)`$. It uses a smaller explicit tight support for the perturbations and cyclic orders, sufficient to check the trades. The full-support limit, arbitrary normal fans, cost, asymptotics and implications are by hand. Run `python3 -B chambers.py` in this directory. See also [the earlier source scope](orders.md#4-verification), [the rank comparison](intersections.md#4-comparison-and-checks) and [the verification of the negative lift](control.md#7-verification-and-comparisons).
