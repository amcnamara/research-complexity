# Mixing the same prices can force exponential width

**Supervisor adverse test · convolution-dec31 · 1 January 2027.** The [complete-column comparison](2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` kept every negative point. On the stated bodies the entire list of prices cost order $`D\log D`$. Keep the same columns and take **convex combinations of those prices**. For the same two bodies the required width becomes at least $`(3/2)^{r-1}`$, where $`r=\lfloor n/12\rfloor`$. Each short interval used below separately needs at most three factors. These intervals in price space share one price. They need not lie in a single plane.

There is a further restriction on every exact pair. At a particular weighted average of the old prices, the negative winning face must still have nearly $`2^{2r}`$ distinct vertices **after forgetting all additive dependence on the mask**, if positive cost is polynomial. The comparison at the end shows why this alone gives no increase in the unrestricted lower bound.

## One table and one order array

Use the [two-part face](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) at `ff430f95`, with $`D=n(n+1)/2`$, $`k=3r`$, $`r\ge2`$, in the stated sufficiently large sizes. Fix any one order array throughout. Write $`u_C`$ for the [normalized price](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) at each $r$-subset $C$ of $`[k]`$. One actual extension per label is fixed throughout. The prices need only have the given support deficits on the displayed words $X$. They have a common winning word, so the target support is linear on their nonnegative span. The word used for a column below has $`d=1,\ x_1=0,\ x_2=1`$. For the set $V$ of its active additional bits its deficit is
```math
                 g(|C\cap V|),\qquad g(j)=(j-1)(j-2)/2.
```

For a negative polytope $Q$ retain the same table as before at each tested price $w$.
```math
      S_{w,(x,q)}=h_{C_n}(w)-w(x)+h_Q(w)-w(q),
                \qquad x\in X,\quad q\in Q.                         \qquad (1)
```
Width $b$ means that one set of $b$ nonnegative column functions suffices, with nonnegative multipliers varying by price. A positive real affine lift of $`R=C_n+Q`$ with $b$ inequalities supplies this by support duality, choosing preimages once. Equations are free, fibers may be unbounded, images compact. Charge both lifts, allow arbitrary redesign and keep all signed prices and ties. The following tests only restrict this necessary table. A mask is the set of positions in the subset part of its price label.

## Keeping every individual label frequency fixed

Fix an anchor mask $A$ of size $r$. Pick two different elements $`p,p'`$ of $A$ and one spare $z$ outside it. Write $`U=[k]\setminus(A\cup\{z\})`$, so $`|U|=2r-1`$. Use all columns with $`V=\{p,p'\}\cup Y`$, $`Y\subseteq U`$. The following masks have zero deficit throughout these columns.
```math
 A,\qquad D_a=(A\setminus\{a\})\cup\{z\}\quad(a\in A),\qquad
 L_i=(A\setminus\{p\})\cup\{i\}\quad(i\in U).
```
Indeed the intersection with $V$ has size one or two. There are $`3r`$ listed masks. Write $v$ for the mean of their prices. Fix $`0\lt \alpha\le1`$ and let $`w_0=(1-\alpha)u_A+\alpha v`$. For each $r$-subset $B$ of $U$ take
```math
\begin{aligned}
 \delta_B&=u_B+(r-1)u_A+r u_{D_p}
                -\sum_{a\in A}u_{D_a}-\sum_{i\in B}u_{L_i},\\[0pt]
 w_B(t)&=w_0+t\delta_B,\qquad 0\le t\le\alpha/(3r).                  \qquad (2)
\end{aligned}
```
Each negative coefficient in the change takes at most the weight already present. The signed change sums to zero. It also sums to zero on every individual membership bit. In fact replacing the prices by incidence vectors gives
```math
 \mathbf1_B=\mathbf1_A+\sum_{a\in A}(\mathbf1_{D_a}-\mathbf1_A)
                       +\sum_{i\in B}(\mathbf1_{L_i}-\mathbf1_{D_p}).
```
The first sum replaces every anchor element by a copy of the spare. The last sum distributes those copies over $B$. Thus (2) preserves every single-label frequency. Nevertheless the target deficit on our columns is exactly
```math
                    t\, g(|B\cap Y|).                                \qquad (3)
```
This uses two pins. A mask that moves one of them to a variable position stays tight even when that position is absent.

## A necessity after redesign

For any fixed $`q\in Q`$ let $`\mathcal B(q)`$ consist of masks $B$ for which $q$ wins at **some** tested $`w_B(t)`$ with $`t\gt 0`$. The parameter may differ by mask and point. Then
```math
 |\mathcal B(q)|\le M_b(2r-1),\qquad
 M_b(d)=\sum_{\substack{0\le j\le d\\[0pt]3^j\le b\,2^j}}\binom dj . \qquad (4)
```
In particular if one point works for every $B$, then $`b\ge(3/2)^{r-1}`$.

Indeed choose one such parameter per mask and restrict to the columns at that fixed point. The negative deficit vanishes and (3) remains. Positive supports of the factors cover all disjoint entries by rectangles and avoid all single hits. For any shattered set of $j$ coordinates, restrict columns to that set and retain one row per trace. There are $`3^j`$ disjoint pairs. Each rectangle covers at most $`2^j`$ by the [Kaibel–Weltge count](../tickets/cv-check-target/review.md) as checked there by induction. Apply [the first count in (5)](../tickets/cv-translate/exits.md#a-quantitative-bound-on-actual-indices) at `00eb0698`, using Sauer–Shelah. The full layer shatters any $`r-1`$ positions because $r$ others remain for padding.

For an exact pair let $`F=Q^{w_0}`$ be the full negative winning face. Map $q$ to the vector of readings $`(u_C(q))_{|C|=r}`$ and take its class modulo the subspace of vectors $`(c+\sum_{i\in C}c_i)_C`$. Denote this linear map by $P$. Then
```math
               |\mathrm{vert}(P(F))|\ M_b(2r-1)
                         \ \ge\ \binom{2r-1}{r}.                    \qquad (5)
```
Each $`\delta_B`$ descends to a linear functional on the quotient by (2). Take **one** preimage in $F$ of every projected vertex. For each $B$ at least one of these points maximizes $`\delta_B`$ on $F$. It wins at $`w_B(t)`$ for all sufficiently small positive $t$, since each vertex outside $F$ has a strict gap at zero and the vertex list is finite. This includes ties in $F$. Apply (4) to the chosen points. At $`b\le n^c`$ for fixed $c$, the factor $`M_b(2r-1)`$ is at most $`2^{O_c(\log^2 n)}`$, so the required number of vertices is at least $`2^{2r-O_c(\log^2 n)}`$. The quotient is important. Even unlimited variation in readings additive in the mask cannot supply these vertices.

## Where the old numerical test breaks

Use the [two published sections](2027-01-01-common-payment.md#two-sections-of-a-common-addition) at `df2bda53` with the [ranges and scales of the full table](2027-01-01-complete-columns.md#coefficients-that-do-not-come-from-labels). Let $K$ be half the parabola scale and $H$ the offset coefficient called $U$ in that construction. Thus $`K\gt H\gt 0`$. Use
```math
               0\lt \alpha\le (K-H)/(2K).                              \qquad (6)
```
In particular $`\alpha=1/4`$ works whenever $`K\ge2H`$. At **any fixed** $`0\lt t\le\alpha/(3r)`$, all the $`w_B(t)`$ have a common negative winner for $`Z_0`$ and a common negative winner for $Z$. This is a finite separation. No limiting choice of $t$ depending on lift coefficients is needed.

Here are the score comparisons. All permutation coefficients stay fixed. In any subset slot, the anchor coefficient is an endpoint of a two-value range. Its drop at the mixture is $`\alpha d`$ with $`|d|\le1`$, since at least $`1-\alpha`$ of the weight stays on $A$. The sign of the drop is determined weakly by that endpoint. Relative to the old winning parabola index $h$, moving to index $`h+j`$ gives a gain bounded as follows with $`u=0`$ for the first list of points and $`u=H`$ for the offset list.
```math
            2K\alpha dj-Kj^2+u(\alpha d-j)
                    \ \le\ H\max(\alpha d,0).                     \qquad (7)
```
Indeed $`j^2\ge|j|`$ for integral $j$ and $`2K\alpha+H\le K`$. For the first list alone the gain is at most zero. Hence the old anchor point works throughout $`Z_0`$. For the second section, keep index $h$ and choose the offset point at an upper endpoint and the original point at a lower endpoint. This achieves the right side of (7) for every $B$, including zero drops. The extra simplex is annihilated by all prices involved.

For $`Z=\mathrm{conv}(Z_0\cup Z_1)`$ one must still compare sections. The second section gains $`-L`$ plus $H$ times the sum of positive coefficient drops. The latter sum is linear in the mixture weights because each slot has a fixed weak sign. At a mask $C$ it counts
```math
       d(C)=2|A\setminus C|+\binom r2-\binom{|A\cap C|}2.
```
The two single slots count lost and gained elements respectively. The pair slots count lost pairs. Each of the replacement masks $`D_a`$ and $`L_i`$ gives $`r+1`$, and every $B$ gives $`2r+\binom r2`$. Thus the sum at (2) is
```math
         \alpha\,\frac{3r-1}{3r}(r+1)-t\binom r2 .
```
It is independent of $B$. Either section supplies its fixed point if the two tie. This proves the common-winner assertion and the exponential width bound from (4), even using **one positive parameter** on each interval, the same for all masks.

On each separate interval the support of $Z$ is the maximum of just two affine functions of $t$ by the same calculation. The first section alone has affine support. The target support and all point evaluations are affine there. Interpolation between the two endpoint rows and at most one internal break row gives nonnegative width at most three on **all** columns of (1) for that interval. The old list of prices, including every order array, still has joint cost $`O(D\log D)`$ by `4da9a12d`. The difference arises only on joining the new intervals.

## Two controls on what this can imply

**Individual labels.** Without balancing, consider $`(1-t)u_A+t u_B`$ with $B$ disjoint from $A$ and $`t\gt 0`$. Take the sum of segments with directions $`d_i-d_j`$ for all unordered pairs of labels, where $`u_C(d_i)=-1_{i\in C}`$ from the [positive single slots](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face). This costs $`2\binom k2`$ inequalities. Distinct $`B,B'`$ give opposite strict preferences on the segment for $`i\in B\setminus B'`$ and $`j\in B'\setminus B`$. A common winner would have to win on each segment in any decomposition. Thus these simple intervals can lose their common point at linear cost in $D$. This uses the [earlier segment comparison](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior/symmetry.md#boundary-and-checks) at `fbd9b15c`.

On (2), even an arbitrary polytope $N$ for which every difference of points has readings additive in the mask has the same exposed face throughout. All the changes $`\delta_B`$ vanish on those differences. The segments just described are one instance. Adding $N$ to either earlier negative control therefore leaves the exponential lower bound intact. On the old prices the added deficits have width at most $`\mathrm{xc}(N)`$ by duality, and the enlarged negative lift costs at most the sum of the two budgets.

**Pairs of labels.** The conclusion (5) itself is inexpensive. Use the ordinary permutahedron on the $`\binom k2`$ pair slots, mapped by their [published directions](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) $`d_{ij}`$ with $`u_C(d_{ij})=-1_{\{i,j\}\subseteq C}`$. The [Goemans inequality count with the AKS size input](../tickets/cv-check-fan/review.md#order-ratios-and-heights) gives $`O(D\log D)`$ inequalities. At $`w_0`$ every pair inside $U$ has score zero. On these pairs $`\delta_B`$ has score $`-1`$ inside $B$ and zero otherwise. For distinct $`B,B'`$ choose a pair inside $B$ missing from $`B'`$ and one inside $`B'`$ missing from $B$. The two readings require opposite strict rank orders. Swapping these two ranks preserves the anchor score, so no maximizing permutation in the anchor face can serve both. A common image would have a preimage in the face, where every permutation in a convex decomposition would have to serve both. This remains true in the quotient because the two functionals descend. Thus the projected face already has at least $`\binom{2r-1}{r}`$ vertices, one or more for each of these disjoint maximizing faces. The same argument works at every choice of the anchor and pins within this layout.

Both controls are tests on the negative side. If added to a supplied exact pair the extra price is at most twice the displayed number of inequalities, by product lifts. The pair comparison shows only that the vertex requirement can hold cheaply. A factorization of the mixed table and a positive lift of the full sum remain separate requirements.

## Verification and decision

The rectangle and shattering argument is inherited from [TRANSLATE](../tickets/cv-translate/exits.md) and the [direct rectangle check](../tickets/cv-check-target/review.md) at `495474b1`. The additional question here is what happens to the *same* numerical table on mixtures with fixed individual frequencies. The [earlier all-split audit](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/result.md) prices different ordered and parity families. Its conclusions do not give (1) at (2). The external sorting theorem enters the inherited upper bound and the last control. It is used as stated. No priority or independent verification is claimed.

[Mixtures.lean](Mixtures.lean) checks the scaled factor implication to rectangle coverage, the two consequences of the pinned shattering lemmas, the finite cover bound, (7) under its scalar inequalities, cancellation and drop arithmetic. The payment step also uses the pattern of [the earlier finite proof](../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/Profiles.lean) at `2806a426`. [Replay](mixtures.py) compiles both imported sources at their recorded revisions. All six new axiom reports used only standard axioms with Lean 4.19.0, trust zero and warnings as errors. The balanced tests at $`r=2,\ldots,5`$ checked 174 masks, 69,336 column entries and 8,518 pair conflicts. Separate tests checked 288 slot comparisons, 16,992 unbalanced mixtures including both section preferences and a tie, and 50,229 opposing pairs. Geometry, support choices, transfer to arbitrary pairs and rates are by hand.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/mixtures.py" --lean
```

**Decision on [faces and slack](../../../../../OBLIGATIONS.md).** The complete-column control fails on positive combinations even after adding any contribution additive in the mask. Every polynomial-cost pair must satisfy (5). The missing step is to charge the same physical positive inequalities across these interactions, including the pair control. Counting projected vertices cannot do it. Keep the hour-three staffing decision. The unrestricted floor remains $`\Omega(D\log D)`$.
