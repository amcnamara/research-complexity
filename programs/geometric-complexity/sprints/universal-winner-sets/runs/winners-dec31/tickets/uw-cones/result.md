# What one list forces on both lifts

**CONES · [Faces](../../../../../../OBLIGATIONS.md) · author candidate.** The answer depends on what is charged. A fixed simplex forces many **changes of paid rows** if both lifts are polynomial. Even exponentially many incompatible requirements can reuse the same inequalities. The superpolynomial lower bound remains **open** for both (1) and the full sum.

For $`n\ge2`$ put $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$. Fix a pair satisfying [the exact winner promise](../../../../SPRINT.md), with $a$ inequalities in the negative lift and $b$ in the positive lift. The polytopes are nonempty. Allow arbitrary real coefficients, affine projections, free equations, unbounded fibers and redesign. All costs count inequalities once. For **every** choice of the $k$ words $S$ after fixing the lifts, write $`\mathcal N_S`$ for the prices exposing exactly that list.

1. [The cone argument](cones.md) compares a canonical and a zero-tag price, then finds a projected pyramid at **every** list. Its identity (3) follows from dense eligible perturbations, without imposing face equality at an ineligible limit. It forces exponentially many distinct slack profiles on some physical row if $b$ is polynomial.
2. [The common addition](padding.md) shows that one inequality, with a forced multiplier, can carry all the tested disjoint losses across every list in actual admissible pairs. This takes $`O(D_n\log n)`$ extra inequalities fixed before the list. It preserves full face equality at all required prices.
3. [The mixing test](mixing.md) identifies exactly when several supports admit the same lifted directions. Below we strengthen the obstruction to $`2^{\Omega(n^2/\log n)}`$ required classes at polynomial $b$. **Even pairwise** incompatibility on $`2^{\Omega(n^2)}`$ tests can occur on a small lift in a deliberately restricted model. A further strict price on the same cone locates the first missing condition.
4. Under $`a+b\le n^C`$ for any fixed $C$, there are two prices of the **same** list forcing $`\Omega_C(n^2/\log^2 n)`$ distinct physical rows to pay on the other price's optimizer, in both directions and in **both lifts simultaneously**. The pair of prices can be picked after one arbitrary primal and dual choice per price. Section 2 specifies this quantifier. Cheap common addition can induce even more such changes.
5. [Even after naming the pair](fresh.md), there is a family of $`2^{\Omega_C(n^2/\log n)}`$ prices for which **every** pair forces at least two paying rows each way on both lifts under completely fresh choices. The larger count in Item 4 still holds in aggregate across opponents. Section 3 shows why even quadratically many payments between every two prices of an exponential family need not give a superpolynomial cost.

## 1. A stronger count on every list

The first two prices alone cannot force a switch without a size hypothesis. On the full-sum pair $`R=U_n`$, $`Q=\{0\}`$, their optimizing faces coincide on each side. Complementary slackness makes every cross payment zero. The same is true of any two prices of that list on this pair. The [cheap sign changes](cones.md#1-first-comparison) can also be introduced at those prices by common addition. The following argument uses the all-list promise to obtain a constraint on one list under a size hypothesis.

Use $`m=n-2r-2`$ for large $n$, keeping bit $0$ separate in the $`m+1`$ base bits of the pyramid. Use the notation $K,N$ and $`C_J`$ from [the merging criterion](mixing.md#2-a-criterion-for-merging-supports). Assume $`1\le h\le m/2`$ and $`g=\lfloor m/(2h)\rfloor`$. If $l$ row sets satisfy

```math
 N=\bigcup_{\nu=1}^l C_{J_\nu},
```

then

```math
 l\ \ge\ \left(\frac{(3/2)^h-1}{b}\right)^{g^2}.                        \qquad (12)
```

This applies to the number of projected vertex cones on the apex region, and to **any** partition of optimal supports there into classes admitting (9). The same bound applies to any finite menu of negative optimizers meeting all prices in $`\mathcal N_S`$. Indeed on the strict apex patch each projected negative winner is also a positive winner. For each menu point used, take rows tight on its entire projected positive fiber. Their price cone lies in $N$ because the point plus $K$ is feasible. These closed cones cover the interior and hence all of $N$.

**Proof.** Transfer the [earlier product of intersection tests](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md#strict-integer-tests-and-the-lost-zeros) to the apex. Use $g$ disjoint groups of $h$ bits on each of two sides. For every left and right group pair independently choose a nonempty subset $A$ of the $h$ positions. Price its cross pairs with both positions in $A$ by $+1$ at equal positions and $-1$ at unequal positions. Price pairs in different groups on the same side by $-2$. All other terms of this score $F$ are zero.

A group pair with restricted active sets of sizes $i,j$ and intersection size $s$ contributes $`2s-ij\le1`$. For $x,y$ nonempty group counts on the two sides, the whole score is at most $`xy-x(x-1)-y(y-1)\le1`$, also when a side is empty. In the notation of the pyramid use the linear price

```math
 v=-\mathrm{height}+y_0+F-\sum_{j=1}^m y_{0j}.                          \qquad (13)
```

This lies in $N$. When bit $0$ is on and any other bit is on the last term absorbs the upper bound on $F$. With bit $0$ alone the score is zero. In any one group pair use a base column with just a common subset $X$ of positions on in both groups. Its slack at $v$ is $`(1-|A\cap X|)^2`$. These tests are limits of strict apex prices obtained by further subtracting a positive multiple of height. Only (3) is used at the projected limit.

For each class $`J_\nu`$ and group pair, collect the possible $A$ there among arrays with price in $`C_{J_\nu}`$. Choose one such array per $A$. The common directions (9) give at most $b$ rectangles covering their disjoint entries and avoiding singleton intersections, by the proof of (10). Thus the sum of $`2^{h-|A|}`$ over these $A$ is at most $`b2^h`$. Give each nonempty $A$ probability $`2^{h-|A|}/(3^h-2^h)`$, independently in each group pair. The class is contained in the product of its projections, so it has mass at most $`(b/((3/2)^h-1))^{g^2}`$. This proves (12) without adding any costs across tests.

For polynomial $b$ take $`h=\lceil4\log_2(2b)\rceil`$. The base of (12) has logarithm at least $`h/4`$, and $`g\ge m/(4h)`$ for large $n$. This gives the stated exponent. In particular there are at least this many distinct vertices winning uniquely at strict apex prices. On this patch the two projected winning faces coincide, since the projected target is zero. Thus both projected polytopes have the same vertices there.

## 2. Paying in both directions on both lifts

Choose one price per such vertex in the open apex cone. Use actual eligible prices $`u+\epsilon P^\top z`$ as in [Section 3](cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit), with sufficiently small positive steps. Write $L$ for their number. The maximizing faces of either original body at distinct selected prices are disjoint because their $P$ images are distinct singletons. If desired, perturb each price inside $`\mathcal N_S`$ to a relatively open cell. All earlier strict losses persist by finiteness.

On **each** lift at each price $i$ independently choose any maximizing lifted point and any optimal dual certificate. Let $`c_{ij}`$ count physical rows with positive multiplier at $i$ and positive slack at the point chosen at $j$. These are actual positive terms in the dual slack formula. Write $`c^R,c^Q`$ for the two matrices. Their diagonals vanish. Every off-diagonal count is positive by the disjointness just proved. A row paying from $i$ to $j$ cannot pay from $j$ to $i$, because positive multiplier at $i$ forces zero slack at every optimizer there.

If for each distinct pair $i,j$ at least one of $`c^R_{ij},c^R_{ji},c^Q_{ij},c^Q_{ji}`$ is at most $s$, then

```math
 L\le (1+\max(a,b))^{4s}.                                               \qquad (14)
```

For each of the four counts $c$ multiply the factors $`1-c/t`$ for $`1\le t\le s`$ entrywise. The product across all four is the identity matrix. Each factor is a sum of at most $`1+\max(a,b)`$ outer products by using the two incidence indicators of each physical row and a constant. Expand the product. Its rank is at most the right side of (14), proving the claim. This is a directed application of the polynomial method of [Alon, Theorem 1.1(ii) and Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2), compare [the earlier oppositions](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/reversals.md#why-ties-cannot-explain-the-separation).

Combining (12) and (14) proves Item 4. The statements hold after arbitrary changes of the lifts, with their new counts. Bases and preimages may change freely from price to price. The simultaneous count allows the entire set of choices to be made adversarially **before picking the pair**. It does not exchange this with reselecting separate certificates for each ordered pair. There is a choice-free consequence. On each lift record which inequalities are tight on the entire lifted winning face. Every paying row has opposite statuses at the two prices. Thus the binary records differ by at least twice the bound of Item 4 on each lift. Relative to the canonical record, at least one endpoint on each lift differs by at least half that distance, by the triangle inequality. The endpoint may depend on the lift. In the zero-high-bits example of [the first comparison](cones.md#1-first-comparison), both chosen test prices can have **all tag coefficients zero**, by using its special first exposure, raw projection and no final ambient perturbation.

**After naming the pair.** Suppose each price in each lift has a menu of at most $t$ positive multiplier supports and $p$ positive slack supports of optimizers. Allow arbitrary choices within these menus **after** seeing the opponent. If for every pair some direction and lift allow a payment count at most $s$, then

```math
 L\le (1+\max(a,b))^{4tps}.                                             \qquad (15)
```

Indeed pad the menus by repetition and include all $`4tp`$ counts in the product proving (14). In particular one may take **all inclusion-minimal** supports of each kind. Every support contains a minimal one, every cross still has positive loss and shrinking can only decrease the count. This applies even with continuous fibers since only finitely many subsets of the physical rows occur. It gives no useful rate for very large menus.

Without a menu bound, [the forest argument](fresh.md) applies with $L$ from (12), proving Item 5. One may take the prices there in relatively open cells of the original cone too. After selecting the projected prices with strict cycle inequalities, perturb each actual price generically inside $`\mathcal N_S`$. The new winning faces stay within the old ones by finiteness. Within either lift a new winning face has a single projection onto the span of $`\mathcal N_S`$, so all cross losses are still independent of choices. For sufficiently small perturbations the finitely many strict cycle inequalities persist by continuity on each possible choice of winning vertices. For the tag-free comparison omit this last perturbation.

## 3. Why the changes still do not sum

Consider (13) with $`h=2`$, each group pair choosing one of the two singleton subsets. There are $`2^{g^2}`$ arrays, with $`g=\lfloor m/4\rfloor`$. The special linear extensions (6) of [the padding calculation](padding.md) apply unchanged. Indeed (13) has the same coefficients on height and on bit $0$, the other terms have bounded integer coefficients, and the base slack is at most $`(n+1)^2`$ since the magnitude of each pair coefficient is at most two. The same fixed auxiliary body therefore gives the following two adverse facts on **any genuine pair**.

* The lower interval row still pays the entire projected slack on the indicated columns for every dual choice and suitable simultaneous preimages. Its set of positive columns recovers the whole array. For each group pair test a common singleton position in both groups. The slack is zero if it was selected and one otherwise. The first case forces zero on every preimage. Thus the very same row has at least $`2^{g^2}`$ different profiles, even if all profiles use the existential definition.
* Compare any two arrays differing in $`\Delta`$ group pairs at their actual strict prices. There are $`2\Delta`$ distinct raw cross-pair coordinates whose second-level slopes differ. The missing-prefix corrections affect tag coordinates only. All these raw coordinates have zero first and third slopes. In **either** product lift and **either** direction, at least one physical inequality per such coordinate pays positively on the opposite optimizer, even for fresh choices per ordered pair.

For the latter assertion, take a lifted optimizer at the first price and one at the second, with any dual at the first. Replace just the polygon factors in a changed raw coordinate of the auxiliary body by those of the second point, at all three levels, including the hidden polygon variables. The coupling equations are coordinatewise. The shared taper and interval stay zero and $`X_4=0`$ at both points. All constraints remain feasible. At the first price the primary score is unchanged since both points reach each first polygon maximum. The second score falls strictly since the unique integer-grid optimum has changed in that coordinate and the remaining contributions there cannot improve. The tertiary slope is zero there. Thus the hybrid has positive loss. Its only changed inequality slacks are in the copied coordinate and equal those of the opposite original point. A row in this coordinate must pay by duality. The argument uses the stated product with separate polygon descriptions and no common bounds other than the displayed taper and interval. This many changed rows costs only the same additive $`O(D_n\log n)`$. It gives no cheap starting pair.

In fact take a maximal collection of the binary arrays with mutual distances above $`g^2/4`$. Their Hamming balls of radius $`\lfloor g^2/4\rfloor`$ cover all arrays. Each ball has size at most $`3^{g^2/4}(1+1/3)^{g^2}`$ by weighting its layers with powers of $`1/3`$. Since $`3^{1/4}(4/3)\lt 2`$, this gives $`2^{\Omega(n^2)}`$ actual prices of the fixed list with more than $`g^2/2`$ forced physical payments on **every** comparison, counted in each direction on each side. All the rows needed for these changes are in the one polynomial-cost addition.

For a direct scale check, apply the addition to the full-sum pair at the start of Section 1. The elementary vertex bound for $`U_n`$ is $`2^n`$ inequalities, one nonnegative barycentric weight per word. Thus even for a genuine full sum, the number of separated prices here exceeds every fixed power of the **total** supplied row count for large $n$. The starting cost in this check is exponential. The polynomial bound is on the increment only.

Finally the **restricted** test (11) in [the mixing argument](mixing.md#3-exponential-pairwise-incompatibility-at-small-cost) also handles all these arrays at grid bound two. Replace the vector $`a_A`$ there by the coefficients on $Z$ from (13). The same block calculation holds at each array. Any two arrays disagree somewhere. Mix the larger coefficient in each coordinate as in that argument. On the base word with both positions on in both groups of a differing group pair, the two diagonal rewards now both occur. There are no off-diagonal charges there, no other group is active, and the total price is one after subtracting height. Each original price gave zero. Thus every two of these $`2^{g^2}`$ supports are incompatible at cost $`O(D_n)`$ on that isolated list test. [The further strict price](mixing.md#4-first-failure-still-approaching-the-same-simplex) still shows the violation of whole-cone containment. This last example does not have the global guarantee of the common addition.

## Decision and evidence

**First missing implication.** A bound such as $`l\le 2^{o(n^2/\log n)}`$ for the complete normal cones on one list after affordable redesign of putative polynomial pairs would contradict (12). Another sufficient step would directly exclude every polynomial-size lift whose complete vertex normal cones cover the apex cone without crossing its boundary from inside. The compatibility and payment arguments here do not give either result. The examples retire adding a cost per switched row occurrence, per support conflict or per distinct column profile. The whole-cone restriction is the additional hypothesis that rules out the restricted example. Whether it forces high cost after removing common additions remains open. No comparison across separate lists was charged.

**Scope and prior work.** The prescribed lists, cancellation cost and tagged coordinates are from [the brief](../../../../SPRINT.md). The word parameter is $n$, the coordinate count $`D_n=O(n^5\log(n+1))`$, and price bit length is a separate resource. The simultaneous payment lower bounds are polynomial in $n$ and do not decide $`W(n)`$. The step sizes may depend on arbitrary real lifts. No bit complexity, uniformity or class conclusion follows. Only the restricted projected identity is deduced. The original full sum is not assumed. The same necessary tests apply if it holds.

Internal sources predating this ticket are pinned at `838e8edcaf69575fd5b0c04c9acc4dd84edf111e` unless separately specified. [The first note](cones.md#sources-and-verification) credits the residue tests, fixed-neighborliness result and Kaibel–Weltge valid-set estimate. [The second](padding.md#4-scope-and-checks) credits reflection relations and earlier shared-payment controls. The group-pair price and product estimate are adapted from the cited edge argument, now used on compatible unions for arbitrary $S$. The four-way charge, application to (1) and counterexamples are author deductions. The only external mathematics needed beyond elementary linear algebra and polyhedral facts is reproved here or in the pinned valid-set proof. No external compilation premise is used.

Search included the program and historical indexes, semantic retrieval, the academic index and primary texts. Terms included normal cones, optimizer covers, active rows, shared directions, neighborly Boolean polytopes, bipartite coverings, reflection relations and cyclic polytopes. Coverage on 31 December 2026 included arXiv 316 with changes through 29 December, S2AG CS of 10 November 2026 and July 2026 Crossref links. I sampled references and citations under available DOI and arXiv identifiers, including `cs/0505048`, `1307.3543`, `1401.8138` and `1011.3597`. Coverage is partial. In particular the two local Maksimenko title matches did not yield resolved citation lists, the English publisher text was not verified, and the WADS and journal versions of the group test were not collated. Priority and independent review are open.

**Replay.** [Switches.lean](Switches.lean) proves (14) and (15) given the separated factors and incidence hypotheses, and the two numerical score bounds. It prints only `propext`, `Classical.choice` and `Quot.sound`. [switches.py](switches.py) checks 42,496 scores, 1,370 slot columns, 120 pairs and 6,480 filter cases. The lift arguments, counts of classes, geometric transfers and asymptotics remain hand proofs. The other notes specify their own checks. All computations are finite verification of displayed identities.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones
python3 -B "$d/switches.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switches.lean"
)
```
