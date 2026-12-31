# One inequality can carry all the disjoint entries

**Adverse result for [the per-list lower test](cones.md), including unrestricted pairs.** Use the notation and hypotheses of that note. For all large $n$ and any admissible pair there is a common addition, fixed **before** the list, with these properties.

* The total cost on the supplied product lifts is at most $`a+b+O(D_n\log n)`$. The entire price promise still holds, including both face inclusions on every tie. A full sum remains a full sum.
* For **every** $S$ there is a choice of the linear extensions of the prices and map from Sections 2–3 of the note such that a **single physical positive inequality**, the same across lists, has multiplier one in **every** optimal certificate of every projected test $`v_A`$. At each actual price (4) any negative optimizer is allowed. There are preimages of all its translated columns for which this one row pays the entire quantity (5), simultaneously for every $X$ with that optimizer. On the original, strictly eligible prices the same row pays $`\epsilon`$ of each disjoint loss $`\epsilon(1+\eta)`$.
* Even using the sets from **all possible preimages** in Section 4, that one row has $`2^m`$ distinct profiles for each $S$. This refutes charging distinct physical inequalities for incompatible slack profiles, even of mandatory rows. The preimages concentrating the payment are existential. Changing them can distribute credit differently. The claim does not bound the best lower certificate over all available choices or the width of the starting pair.

Here a payment means multiplier times actual primal slack in a tight dual certificate for the stated support. All changes use the same physical lifts for all tests. No cost is assigned to cells, bases or choices of preimages.

## 1. Normalizing the three prices

Use three redundant coordinates of the published display. For each of three different primes replace one indicator coordinate by the sum of all its prime's indicators minus the sum at a fourth prime. This invertible linear change is fixed at the length. It vanishes in the three new coordinates on every word. Write the coordinates as $`(p_1,p_2,p_3,x)`$, with $`x\in\mathbb R^N`$ and $`N=D_n-3`$. Call the three initial coordinates pivots. The remaining entries retain the original values on the words.

Express the first exposure $u$ and projection $P$ of [Section 2](cones.md#2-a-disjoint-cube-for-every-list) in the new coordinates. Retain all tail coefficients and set the three coefficients of $u$ to $`(1,0,0)`$. For $P$ prescribe the images of the three pivot units as zero, the unit of single $0$, and minus the height unit minus the unit of single $0$, respectively. Thus the three prices in order have the form

```math
 u=(1,0,0,a_1),\qquad P^\top v_A=(0,1,0,a_2),\qquad
 P^\top e=(0,0,1,a_3).                                                \qquad (6)
```

In particular $P$ is fixed per list before $A$ is chosen. These adjustments leave all scores on all words unchanged, so the whole derivation of (2)–(5) applies to these very choices. No invariance of the unknown pair under a change of price is assumed. We test it at the new prices.

All tail entries are integers bounded in absolute value by $`M=100(n+1)^5`$. For instance the initial gate coefficients per tag are bounded by $`r+1`$ and each projected coordinate uses at most $k$ private corrections with coefficients of magnitude at most one each in addition to the original coordinate or indicator sum. The price combines at most $`1+n(n+1)/2`$ such coordinates. Eliminating three indicators increases a coefficient bound by at most four. The large displayed polynomial is only a common ceiling.

## 2. A geometric test for successive exposed faces

We describe the auxiliary body $H$ independently of the lists and the two lifts. In one coordinate use the two polygons with vertices

```math
 (2Kj,-Kj^2),\qquad
 j\in\{-M,\ldots,M\}\quad\text{or}\quad
 j\in\{-M-1/2,-M+1/2,\ldots,M+1/2\}
```

respectively, in steps of one. Write points of these polygons as $`(l,L)`$ and $`(t,T)`$. At integer slope $`|z|\le M`$ maximize vertical coordinate plus $z$ times horizontal coordinate. The score on a vertex is $`K(z^2-(j-z)^2)`$. The first polygon has unique maximizing abscissa $`l=2Kz`$. The second has the entire maximizing edge $`2Kz-K\le t\le2Kz+K`$. Hence at joint optimality

```math
 |t-l|\le K,\qquad l+t=4Kz+(t-l).
```

Every difference in this interval is attainable. Changing the difference by $y$ changes the total vertical coordinate by $-zy$. This last linear identity applies on the **whole edge**, even if some lifted point is nonunique.

For the row count we use the reflection bound of [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)), following [Kaibel and Pashkovich](https://arxiv.org/abs/1011.3597). Here is the argument in these coordinates. For a grid interval with endpoint sum $s$, the index reflection $`j\mapsto s-j`$ moves the vertex by $`2(Ks-l)(1,-s/2)`$. Starting with the first half of the interval including its middle vertex if present, take a point there and add $`\lambda(1,-s/2)`$ with $`0\le\lambda\le2(Ks-l)`$. The resulting convex image contains both halves and every image point lies between a point in the first half and its reflected point. The recursion takes two rows per halving to reach a singleton. Both half-integer and integer grids thus cost $`O(\log(2M))`$ rows.

In each of three levels take one such pair per tail coordinate using

```math
 K_3=1,\qquad K_2=4M+2,\qquad K_1=(4M+2)^2 .
```

Denote the horizontal sums at level $j$ by the vector $`X_j`$, the horizontal differences (second minus first) by $`X_{j+1}`$, and the sum of all vertical coordinates there by $`V_j`$. The repeated names impose equations between adjacent levels. Add an independent interval variable $`0\le s\le B`$, where $`B=(n+1)^2`$, and impose $`\|X_4\|_\infty\le\tau\le1`$. Use the linear image

```math
 (V_1,\ V_2-s,\ V_3-\tau,\ X_1).                                      \qquad (7)
```

This defines a nonempty polytope with $`O(N\log(2M))`$ inequalities. The row we track is $`s\ge0`$. All maps can be pulled back to the original coordinates. The auxiliary data have polynomial bit length, with no rationality claim on the starting lifts.

**Exact face calculation.** Maximize successively in the order (6), always within the preceding maximizing face. A simultaneous attaining tuple for the successive polygon optima exists. Set $`X_4=0`$ and take $`X_j=4K_j a_j+X_{j+1}`$ from the last level to the first, with $`s=\tau=0`$. At each level the needed difference lies within its interval, since $`(4M+1)K_{j+1}\lt K_j`$ for the two outer levels. More generally this works for every $`\|X_4\|_\infty\le1`$, taking $`\tau\ge\|X_4\|_\infty`$ within its bound.

At the first maximum all first-level polygons are optimal, by additivity and attainment. Then $`X_1=4K_1a_1+X_2`$, so the second score up to a constant is $`V_2+a_2\cdot X_2-s`$. It forces all second-level polygons optimal and $`s=0`$. Similarly the last score up to a constant is $`V_3+a_3\cdot X_3-\tau`$. It forces all third-level polygons optimal and $`\tau=0`$. Thus $`X_4=0`$, and the three-stage **output** is a singleton $`h_*`$. These successive faces are exactly those selected by (4) for sufficiently small positive steps in the stated order. No step bound uniform across unknown pairs is needed.

For any tail displacement $y$ with $`\|y\|_\infty\le1`$, keep all six sets of polygon points on their respective local maximizing faces and set $`X_4=y`$. Each horizontal sum changes by $y$, so the displacement from $`h_*`$ in (7) is

```math
 (-a_1\cdot y,\ -a_2\cdot y-s,\ -a_3\cdot y-\tau,\ y).                 \qquad (8)
```

The points from (8) belong to $`H^u`$. They need not maximize later prices. This distinction is what permits positive slack.

## 3. An actual common addition and actual columns

Use $`R'=R+H`$ and $`Q'=Q+H`$. Use a product for each, paying twice for (7). For every eligible price, the whole faces of $H$ add on both sides of (1). This does not require any global containment for the original pair. The same argument works after any earlier common padding or arbitrary redesign, at the new starting cost.

Fix $S,A$ and use (4) with (6), taking both steps sufficiently small for all the finite polytopes. **Any** maximizing point of $`Q'`$ is $`q+h_*`$ with $q$ maximizing on $Q$ there. Fix $`s_0\in S`$. Then $`q+f(s_0)`$ belongs to the actual maximizing face of $R$ by (1). Keep one of its preimages fixed. For every base word $x$ let $y$ be the tail of $`f(x)-f(s_0)`$. Its pivots vanish, $`\|y\|_\infty\le1`$, and writing $`\sigma=(t-1)(t-2)/2`$ as in (5) gives

```math
 a_1\cdot y=0,\qquad a_2\cdot y=-\sigma,\qquad a_3\cdot y=-1 .
```

In (8) take $`s=\sigma`$, $`\tau=1`$, which is feasible since $`0\le\sigma\le B`$. This gives exactly the required displacement with zero pivots. In the padded positive lift the resulting output is

```math
 (q+f(s_0))+(h_*+f(x)-f(s_0)) = (q+h_*)+f(x).
```

These are actual tagged columns on the first face, including every completion, although (1) by itself need not give these losing columns. Fix an arbitrary optimizer per test and make these choices across all its columns.

**No basis choice changes the multiplier.** Restrict the positive lift to the first face by the original and auxiliary first optimality equations separately and project by $P$. The variable $s$ still has only its two interval bounds. At $`v_A`$ its output coefficient is $-1$. In any attained dual certificate the multiplier of the upper bound is zero since $`s=0`$ at an optimum and $`B\gt0`$. Varying $s$ alone from zero to one forces multiplier one on the lower bound. This argument applies with all other variables fixed and so survives any dependencies among the other constraints. At the unprojected actual price (4) the same coefficient is $`-\epsilon`$, giving multiplier $`\epsilon`$.

At the projected boundary the whole slack on the chosen column is $`\sigma`$ by (3)–(5) applied to the padded pair. It is all on this one lower bound. At the actual price the loss is $`\epsilon(\sigma+\eta)`$, of which $`\epsilon\sigma`$ is on this row. At singleton intersections in (5), all preimages have zero slack there. For $`X=\{j\}`$ the displayed preimage has slack one exactly when $`j\notin A`$. Thus even the existential sets of Section 4 recover $A$ and there are $`2^m`$ of them on this **one** physical position. This conclusion uses no equality of unprojected faces at an ineligible limit.

**Even one preimage per output suffices on the table.** Fix one prefix choice and one map per list and one arbitrary negative optimizer per list and $A$. Different lists give different $u$. In fact two different absent prefixes give disjoint cubes of size greater than $k$, so their unions with the respective lists cannot be equal. With the same cube the rest of the union specifies the list. The auxiliary winner for another list strictly loses at $u$ since the first integer polygon at some coordinate must change its unique winning vertex. The translated column here has score $`h_Q(u)+h_H(u)`$ at $u$. In the other decomposition the negative term from $Q$ cannot beat its support, the auxiliary term strictly loses and every word has score at most zero. Thus ambient outputs from different lists cannot coincide.

For the same list and two different subsets $A,A'$ the second tails differ, since a base singleton distinguishing the subsets has different scores. At $`P^\top v_A`$ within the first face the auxiliary winner for $`A'`$ loses at least $`K_2`$ by the integer polygon gap in that coordinate. All other second-level gaps are nonnegative. The original negative term and base word cannot offset this loss on the first face, by optimality and $`v_A\le0`$ on $K$. But the translated columns here lose at most $`B\lt K_2`$. This separates even their projected outputs for fixed $S$. Within one test, keep just one completion per projected column. Thus requiring the same preimage whenever a column recurs in this table does not restore a row charge. There is no claim about cross tests fixing other, losing translations or prescribing multiple optimizers on a single test.

## 4. Scope and checks

The addition is fixed before the list or either optimizer. It preserves polynomial size and may exceed a prescribed finite cap. It protects against an inference that each different support in (2), or each incompatibility witnessed by a singleton cross, demands a separate paid row in every admissible representation. The cost of the remaining rows can be arbitrary. This does not refute an argument which first removes common padding and controls the best redesign, or which couples additional prices in a way (8) does not cover.

Internal pins are as in [cones.md](cones.md#sources-and-verification). Compare [ordinary positive padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md), [one payer per register substep](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/payers.md) and [bounded-integer facets for recourse](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md). Those precedents motivate the test. Here one interval suffices across lists and the two successive small perturbations, at all dual choices on the specified product and with a unique auxiliary optimizer on the eligible prices. This is an author argument. Priority and independent verification remain open.

[padding.py](padding.py) checks 21 slope cases on both grids, 1,029 scalar translations, the reflection identity on enlarged grids and 5,460 table entries, in integer arithmetic with vertical coordinates scaled by four. [Padding.lean](Padding.lean) proves the polygon gap identities, the endpoint interval algebra, the scalar translation and the forced interval multiplier from the two support evaluations. Each printed axiom list contains only `propext`, `Classical.choice` and `Quot.sound`. The three-level polyhedral argument, duality hypotheses and application to the lists are hand proofs.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones
python3 -B "$d/padding.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Padding.lean"
)
```
