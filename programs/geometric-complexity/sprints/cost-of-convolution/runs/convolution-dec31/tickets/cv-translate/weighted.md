# A near-quadratic lower bound for the rows used by the joint test

**Author candidate.** Fix any $`c\ge1`$. For every sufficiently large $n$, take a correct pair $`R=C_n+Q`$ with a real positive lift of $`b\le n^c`$ inequalities. Give $Q$ any real negative lift with $a$ inequalities. Equations are free. Both lifts may have unbounded fibers. Use one pair for all signed real objectives, keeping the entire exposed faces. Write $`D=n(n+1)/2`$. Count $a+b$ after any redesign.

As in [the domain argument](exits.md), use $`T_I=R+(-W(B_I))`$ for every feasible sublist of marked negative rows. Retain a set $K$ of $k$ original negative indices for taking sublists. **All the other inequalities can still constrain feasibility.** Suppose the sublists in $K$ distinguish the inside from every sufficiently close exit through the facets specified below. In particular this holds if the intersection of their feasible domains equals $`C_n`$, or if any function of their membership bits gives the indicator. Taking all marked indices always works by (2) of the domain argument.

Then, with binary logarithms,

```math
 k=\Omega_c\!\left(\frac{n^2}{\log^2 n}\right).
 \qquad (8)
```

More precisely, **any** family of labels distinguishing those exits contains an irredundant subfamily of size $`2^{\Omega_c(n^2/\log^2 n)}`$ or larger. Each of its members has an outside point missing just that member among the subfamily. The same exponential lower bound holds for the size of any list of points of $Q$ meeting all the tested supporting faces, hence also for the number of vertices of $Q$. If $`k\le n^{c'}`$, some $`\Omega_{c,c'}(n^2/\log^3 n)`$ of the selected physical rows have independent normals on the direction space of the lift and realize all tight and slack patterns on the distinguishing faces.

This extends the binary-label estimates in [the first test](exits.md) to a larger family of facets. It does not beat the verified $`\Omega(D\log D)`$ bound on total cost. It asks which negative rows must actually be used for incidence. A lower bound on the dimension of the whole negative body alone does not price such a subset.

## 1. The weighted facets fit in the original coordinates

Use integers $`\ell\ge1`$, $`L=2^\ell`$, $`h=\ell+\lceil\log n\rceil`$ and $`m=n-16(h+1)`$, with $m$ positive. The choice in Section 3 has $`m=n-o(n)`$. Use eight bits of each sign at each level $`0\le i\le h`$, contributing coefficients $`+2^i,-2^i`$ respectively. Call their total $Y$. The other $m$ positions are main bits $x$. For each word $`w\in\{1,\ldots,L\}^m`$ let

```math
 t_w=Y+\sum_{i=1}^m w_i x_i,\qquad
 H_w=t_w(t_w-1)\ge0. \qquad (9)
```

This is a valid inequality after linearizing the quadratic on binary words, since $`t_w`$ is integral. The outward price is the negative of the linearized coefficients. Its support is zero by the all-zero column. The coordinates are the original singles and unordered pairs. No extra bits outside $n$ are used. The largest absolute price coefficient is at most $`2^{2h+1}`$ and the inequality is only a structural test. Distinct $w$ give distinct facet normals up to positive scale, since a fixed negative unit has coefficient two in the slack and its interactions read every main weight.

This is the classical integral quadratic inequality, compare [Boros and Lari, (5) and Theorems 4.3–4.4](https://www.dss.uniroma1.it/sites/default/files/vecchie-pubblicazioni/RT_12_2010_Boros.pdf#page=5) and [Deza and Laurent, Facets for the cut cone I](https://pure.uvt.nl/ws/files/1215796/Facets.pdf). The all-negative-units hypothesis in that Theorem 4.4 does **not** describe the powers of two here. We verify the required facets directly.

**Consecutive levels span.** Let $`Y_r`$ denote the auxiliary sum through level $r$. For $`|v|\le2^{r+1}`$ integral, the binary vectors with $`Y_r\in\{v,v+1\}`$ affinely span the entire auxiliary space through that level. To see this, take an affine form zero on those vectors. Even after reserving three bit positions, the remaining bits realize every integer in absolute value at most $`5(2^{r+1}-1)`$. Five copies of each power of each sign suffice by the sum of five integer intervals.

For each positive unit compare flipping it on at total $v$, or for a negative unit at total $v+1$. Both settings are in the two layers. Its coefficient vanishes. Inductively compare one bit of signed weight $`d=\pm 2^i`$, $i\ge1$, with two bits of weight $`d/2`$, keeping the other bits fixed at total $v-d$. This remainder has magnitude at most $`3\cdot 2^r`$. The three reserved bits suffice for the comparison, so the new coefficient is the sum of two already zero coefficients. Finally the constant vanishes.

**Facet induction.** At level zero complement the eight negative units. The two tight layers of (9) now have sizes eight and nine on sixteen bits. Suppose a multilinear quadratic vanishes on both layers. For every bit, subtract its value off from its value on with any eight of the other bits set. This makes the single coefficient plus any eight incident pair coefficients zero. Exchanging two positions forces all pair coefficients at that bit equal. Symmetry forces one common pair coefficient. It determines the singles and then the constant. Thus the vanishing space is one dimensional.

Suppose the assertion holds through level $r$. Adjoin a block of new bits whose individual weights have magnitude at most $`2^{r+1}`$. For any quadratic vanishing at the new tight columns, set the new block to zero and subtract the corresponding multiple of the new slack. Only terms involving a new bit remain. Set one new bit of weight $d$ and leave the rest of the new block zero. The remaining affine form on old bits vanishes at the two old levels $`-d,1-d`$. The span argument kills it. For a pair of new bits of weights $d,e$, the old total $`-d-e`$ is available since $`4\cdot2^r\le 8(2^{r+1}-1)`$. This kills their pair coefficient. The block size was arbitrary. Apply this step successively to all auxiliary levels and finally to the whole main block. Since the binary hull is full dimensional in the displayed monomials, a one-dimensional space of vanishing affine forms proves the facet assertion.

## 2. What one common negative point forbids

Fix any $`q\in Q`$. Let $`\mathcal W(q)`$ consist of the words for which $q$ maximizes the price from (9). If this family realizes all combinations of two distinct letters on each of $s$ selected positions, write $`a_i,a_i+d_i`$ for those letters with $`d_i\gt0`$. These letters may differ by position. Choices outside the selected positions are unrestricted. This is a two-choice trace in the sense of Natarajan dimension.

Suppose there are $j$ pairwise disjoint nonempty groups of these positions, $`P_1,\ldots,P_j`$, with

```math
 \sum_{i\in P_r}d_i=d\gt0\qquad(1\le r\le j).
```

For each $`A\subseteq[j]`$ choose one realized test word high on the groups in $A$ and low on all other selected positions. Make this choice once. For each $`X\subseteq[j]`$ the main column has ones precisely on $`P(X)=\bigcup_{r\in X}P_r`$. Its auxiliary total is

```math
 Y_X=-d-\sum_{i\in P(X)}a_i .
```

It exists since its absolute value is at most $`2mL\le8(2^{h+1}-1)`$. Crucially, this is the **same column for every row**. At the cell indexed by $A,X$,

```math
 t_w=d(|A\cap X|-1).
```

The slack in (9) is $`d(d+1)`$ on disjoint pairs and zero on single hits. Translate each column by the fixed $q$, taking one positive preimage per column. Since $q$ wins every chosen price, the positive support slacks equal these same values. The original $b$ positive inequalities cover the disjoint pairs by rectangles avoiding single hits, as in [the first count](exits.md). In particular the [Kaibel–Weltge argument, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives

```math
 3^j\le b\,2^j. \qquad (10)
```

One point for all words in the family is essential. No point common to all the prices of (9) has been assumed.

## 3. Equal increments from a sunflower

Set $`j=\max(3,1+\lfloor\log_{3/2} b\rfloor)`$. Then (10) fails and $`j\le C_c\log n`$ for an appropriate fixed constant. We use [Rao, Coding for Sunflowers, Theorem 1](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/Rao_2020_sunflower.pdf#page=1) ([Discrete Analysis 2020:2](https://doi.org/10.19086/da.11887)). With an absolute $`\alpha`$, converting log bases if needed, more than $`(\alpha j\log(j\ell))^\ell`$ distinct sets of size $`\ell`$ force a $j$-sunflower. Its members have one common pairwise intersection, the core. The dependence on the growing $j$ matters.

Fix a constant $`A_c\gt 64\alpha C_c`$ and take $`\ell=\lfloor n/(A_c\log^2 n)\rfloor`$. For sufficiently large $n$, $`m\ge n/2`$, $`j\ell\le n^2`$, and $`\ell\ge1`$. If $`s\ge m/4`$ in Section 2, partition the $`\ell`$-subsets of the $s$ positions by the sum of their gaps. At most $`\ell L`$ sums occur. Some class has size at least

```math
 \frac{\binom{s}{\ell}}{\ell L}
 \ \ge\ \left(\frac{s}{4\ell}\right)^\ell
 \ \ge\ \left(\frac{n}{32\ell}\right)^\ell
 \ \gt\ (\alpha j\log(j\ell))^\ell .
```

Here $`\binom{s}{\ell}\ge(s/\ell)^\ell`$ and $`\ell^{1/\ell}\le2`$. Remove the common core from the resulting sunflower. The remaining petals are disjoint, nonempty by distinctness and uniform size, and have the same strictly positive gap sum. This contradicts (10). Therefore every $`\mathcal W(q)`$ has Natarajan dimension less than $`m/4`$.

## 4. Back to the minimum subsystem

By [Haussler–Long, Corollary 5, p. 224](https://paperzz.com/doc/6982876/a-generalization-of-sauer-s-lemma) ([JCTA 1995](https://doi.org/10.1016/0097-3165%2895%2990001-2)),

```math
 |\mathcal W(q)|\le\sum_{i\le m/4}\binom mi\binom L2^i\le 2^m L^{m/2}.
```

For completeness, count the realized two-choice traces including their letter pairs and the empty trace. Their number dominates the family size by induction on the number of positions. Slice by the last letter. The union of the slices supplies traces omitting that position. Each pairwise intersection supplies traces including that position with the specified pair. A prefix appearing in $z\ge1$ slices contributes $`1+\binom z2\ge z`$ to the sum of the sizes of the union and pairwise intersections. This proves the induction and the displayed bound.

There are $`L^m`$ distinct tests. By the [facet exit equivalence (3)](exits.md), all the tests losing a given feasible sublist share **every** point in its projected face as a negative winner. Thus any distinguishing family must contain at least

```math
 \frac{L^m}{2^m L^{m/2}}
   =2^{m(\ell/2-1)}
   =2^{\Omega_c(n^2/\log^2 n)}
```

labels. The same count applies directly to any list of winning points covering the tests. Since $k$ rows give at most $`2^k`$ sublists, (8) follows. [Deletion minimality](limits.md) gives the irredundant subfamily. Alternatively extend each chosen label to a maximal feasible sublist in $K$. Those distinct lists give actual tight patterns and cannot share a feasible point. If their largest shattered set has size $r$, the binary Sauer bound gives $`(k+1)^r\ge2^{m(\ell/2-1)}`$. The single-index slack witnesses of [the first result](exits.md) imply independence of the corresponding row normals.

This is a necessity theorem for every pair under the stated positive budget. It applies anew after common addition and arbitrary redesign. The exponential label count itself cannot beat the total-cost floor by taking logarithms. The [binary-hull face bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` caps the number of facets by $`(D+2)^D`$, and one label per facet always suffices for the intersection. The [inexpensive countertests](limits.md) address raw counts and the unweighted clique facets. They give no match to all the weighted locations. A stronger total bound needs a restriction on how one short list of inequalities could realize the different labels together.

## Checks and attribution

**Stronger prior bound for unrestricted prices.** The [earlier negative-face result](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/result.md) at `687c8888fafc072271af60348074fa2f1ef92d82` proposes $`\Omega(n^2/\log\log n)`$ for the logarithm of the required list size with a different price family. Its [elementary test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/menus.md) at `171280db2ffd8a31d1fd7c370c592a261d325e91` already gives $`\Omega(n^2/\log n)`$. Thus the point and vertex conclusions here are weaker in that comparison. The distinction is that the test must be visible in **facet exits** for the implication to an arbitrary subsystem $K$. For example, in the elementary test with multiple groups, all same-side products between distinct groups vanish at every maximizer. The tested face has codimension greater than one. An intersection can recover a body even when no member has support equality in a given nonfacet direction, as with the two coordinate halfspaces at a corner of a square. These earlier point counts alone do not establish (8).

[Weighted.lean](Weighted.lean) checks `petals` for equal positive sums after removing a common core, `common_column` for the exact cell identity with a column-only offset, and `price` for (10) from a rectangle cover of the nonzero slacks. [Replay](replay.py) uses the same pinned parent and Lean toolchain as [the first proof](exits.md). The three additional `#print axioms` checks with `--trust=0` use only `propext`, `Classical.choice` and `Quot.sound`. The affine span, size choices, sunflower and multivalued trace bounds, existence of the columns, receipt of the rectangle cover from the lift, and transfer of these estimates to the geometric subsystem are hand arguments or the cited external results. There is no independent review of this extension here.

The [earlier multivalued test](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-motion/visits.md) at `27b8e4648a45e81689eb6a2d336d8e3d86eb8434` uses mixed-entry prices and a different cost premise. The [earlier sunflower test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/sunflowers.md) at `0fa553b09e81a18a724ac33782ad4accfe14f6f6` bounds ordered prefixes under a numerical defect hypothesis. The [negative span argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) at `5165194a19e0aab44348d9392703b0d0cb44509c` already proposes almost full dimension of the entire summand under polynomial positive cost. Here the conclusion concerns the number of different contacts and the rows in **any sufficient subset**, even when that subset need not describe the whole negative lift. No weight bound, rationality or efficiency of access to those contacts is assumed. Priority for this combination is open.
