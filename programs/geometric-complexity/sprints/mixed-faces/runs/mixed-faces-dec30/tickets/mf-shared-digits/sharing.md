# A cubic obstruction for signed combinations of digit arrays

**Author result for [faces](../../../../../../OBLIGATIONS.md).** Use the exact [outer experiment](../../../../SPRINT.md). The [common-array collision](collision.md) at `72f0d113b503bdf6a54d80222ab3c0fbe28519a0` lets the four residuals of a mixed entry move. This note allows arbitrary linear couplings and replacement of the inequalities. The restriction is on how the designer supplies the lifted binary points. No norm bound is needed.

## 1. Decision

Let $b$ count all inequalities in one real lift of an admissible outer body. Fix one preimage of each one-selector atom $`(e_j,x,y)`$ before testing. Arbitrary unbounded fibers, equations and affine output are allowed. Suppose that on this one section, at each label, every inequality slack as a function of the two binary words is of the form

```math
             F(x,y)=a(x)^\top (1,y)+(1,x)^\top c(y).                   \qquad (1)
```

The two coefficient functions are arbitrary and can vary with inequality and label. Both summands can have either sign. Then

```math
                           b\ge \frac{64}{81}p(m^2+m).                 \qquad (2)
```

The conclusion needs just **one** such section. All claims below hold separately for every section meeting their hypotheses.

### What this covers

At a left block in [the private construction, (5)](../mf-cubic-norm/proof.md) at `40e73dee793a93a8fa85f95a9e379fd02d7c3821`, a scalar at a binary atom is an indicator depending only on $x$, times a coordinate of $y$ selected by $x$. Each residual is the difference between an output row and a linear combination of such scalars. Thus all the array variables are affine in $y$ for fixed $x$. The right orientation reverses the roles. Table entries use only one bank. The same is true of the atomic assignments in [the pooled design](collision.md#2-atomic-correctness-and-a-false-fractional-winner). Other labels can have zero mass. The section includes their actual values in the common array.

Consequently (2) allows any label-dependent address permutations, digit sets, extra leading rows, linear combinations across physical positions and joint **signed** mixtures of the two orientations on these atom images. It covers any re-encoding, with any new equations and inequalities, for which there are feasible preimages given by such affine combinations. Even an arbitrary map of $x$ choosing an affine transformation of $y$, summed with the reverse construction, is allowed. Feasibility of that choice of preimages must be checked. A new system whose equations or bounds force different, genuinely joint values could escape (1).

For instance the nonnegative function $`1_{x=0}y_1+x_1 1_{y=0}`$ for $`m\ge2`$ has neither global choice of affine bank. This matters because a designer could add the two bank directions in one inequality. Section 3 even allows small common lists of nonlinear signals on **both** banks and routing based on information from both words.

## 2. What one label must contribute

At label $j$, restrict attention to any nonempty product of word sets $`S_j\times T_j`$. Use these sets for counting only. A test still ties **all** free words. Let $`u_j,v_j`$ be the affine dimensions of the two sets. Choose the bank fairly and its prescribed word uniformly from the corresponding set, independently over labels. Admissibility covers these tests even if they were rare under uniform sampling on the full cube.

Call a slot available if it vanishes at all chosen winner preimages. On each test the available slacks span every affine output reading vanishing on the whole winning face, evaluated on the chosen atoms. To see this, average all chosen winning preimages with positive coefficients. Exactly the available slots are tight there. Within the equation space, a direction killing all their differentials permits both signs of a small step. Both steps are still optimal by linearity and minimality at the average. Thus the reading kills this kernel as well. It is a linear combination of the available differentials modulo the equations. Evaluation at the average gives the constant.

Use the mixed readings on the left minus the right of [the face identity (3)](collision.md#2-atomic-correctness-and-a-false-fractional-winner), together with the prescribed selector-bank singles minus their prescribed multiples of the selector. At label $j$ fixing the left bank to $q$, the restrictions include all coordinates of

```math
                       (x-q)(1,y)^\top .
```

These functions have rank $`u_j(1+v_j)`$ on the rectangle because $`q\in S_j`$ and the two factors vary independently. For the other orientation the rank is $`(1+u_j)v_j`$. We therefore require an expected rank of at least

```math
                         L_j=u_jv_j+(u_j+v_j)/2 .                      \qquad (3)
```

### Interpolation with two directions

At a label write $S,T$ for its sets. Let $U,V$ be spaces of real functions on $S,T$ respectively. Allow all slacks of the form

```math
 F=G+H,\qquad G(\cdot,y)\in U\quad\text{for all }y,\qquad
                    H(x,\cdot)\in V\quad\text{for all }x .             \qquad (4)
```

Suppose every nonzero member of either space is nonzero on a fraction at least $`\eta_j`$ of its domain. Every nonzero $F$ in (4) has a support projection of fraction at least $`\eta_j`$ on one side. Otherwise the completely zero rows $A$ form a set of uniqueness for $U$, and the completely zero columns $B$ for $V$. Restriction to $A$ is injective on $U$, so each evaluation at $x$ in $U$ is a fixed linear combination of evaluations at $`a\in A`$. With those coefficients $`c_a`$,

```math
 F(x,\cdot)=H(x,\cdot)+\sum_{a\in A}c_a G(a,\cdot)
            =H(x,\cdot)-\sum_{a\in A}c_a H(a,\cdot)\in V .
```

This vanishes on $B$, hence everywhere. The argument is unaffected by cancellations or dependence of the address on a whole bank word.

### Counting the same inequalities

Allow exceptional slacks at each label, of combined **function rank** at most $`e_j`$ on its rectangle. Call an incidence counted if the restriction is nonzero, satisfies (4) among the nonexceptional slacks and the slot is available. At each label their expected number is at least $`(L_j-e_j)_+`$ by (3). For a fixed slot let $J$ be the set of its nonzero nonexceptional labels. Availability fails locally with probability at least $`\eta_j/2`$ at each such label, by the support projection and the full ties. Put $`t=\sum_{j\in J}\eta_j`$. The expected sum of the $`\eta_j`$ over this slot's counted incidences is at most

```math
             t\prod_{j\in J}(1-\eta_j/2)\le t e^{-t/2}\le 2/e.
```

Here $e$ without subscript is Euler's number. Sum once per **physical** inequality to obtain

```math
                     b\ge\frac e2\sum_j \eta_j (L_j-e_j)_+.           \qquad (5)
```

In (1) the two spaces are affine functions on the full cubes. A nonconstant affine function can vanish on at most half the words by toggling a bit of nonzero coefficient. Thus $`\eta_j=1/2`$. The unweighted incidence bound for a slot with $`h=|J|`$ improves to $`h(3/4)^h\le81/64`$ by taking the ratio of consecutive terms. This proves (2) with $`e_j=0`$. In particular adding unused coordinates does not help if the designer can still use that section. Even exceptional functions of total rank $`o(pm^2)`$ summed across labels cost only this much in the rank test.

The distinction from [the paired construction, §3](../mf-red/paired.md#3-a-matching-leading-constant-under-a-support-condition) at `8d6aef0cda9519b38b63a5a01118a93526c5f044` is the local hit guarantee. That argument proves a stronger constant when all occurrences at one label have a common test law giving hit probability at least one half. Equation (1) does not imply that premise. Take as slots all $`1_{x=a}1_{y_1=d}`$ and their transposes, over all $a$ and binary $d$. They satisfy (1). Under any test law their average hit probability at this label is $`1/4+2^{-m-1}`$, strictly below one half for $`m\ge2`$. This list can be installed as unused nonnegative variables.

## 3. Nonlinear signals and two-bank routing

The designer may let both banks choose a common routing decision at each label before forming the arrays. For example, the two words can select a transcript by adaptively sending bits, each bit a function of one bank and the preceding bits. On each transcript the designer can change the entire address scheme. Such a transcript describes a rectangle because fixing its bits imposes separate constraints on the two words. Different labels can use different protocols. We count only inequalities in the lift, giving even this choice of routing on atoms for free.

A more general sufficient hypothesis at a label is a **single** rectangle $`S^0\times T^0`$ on which all the nonexceptional slots are of form (4), with common spaces of total dimension at most $K$, $`K\ge1`$. The spaces may consist of arbitrary nonlinear functions, with no distance assumption. Thus the indices can use arbitrary functions of one word to linearly combine a shared list of signals of the other, added to a similar array with the two roles exchanged. Only the existence of the rectangle in one section is required.

### Restricting to a smaller product

Take any $`\theta\gt0`$ and put $`\eta=1-2^{-\theta}`$. Whenever one restricted space has a nonzero function supported on less than fraction $`\eta`$ of its current domain, restrict that bank to the function's zeros. The restriction kills a nonzero vector in the space, decreasing its dimension by at least one. Each step retains more than fraction $`2^{-\theta}`$ of the current rectangle. After at most $K$ steps (4) still holds, now with the distance premise of (5), and

```math
                 \log_2(|S|\,|T|)\ge
                 \log_2(|S^0|\,|T^0|)-K\theta.                         \qquad (6)
```

A set of binary words of affine dimension $u$ has size at most $`2^u`$, since some $u$ coordinates are injective on its affine hull. Thus (6) also bounds the sum of the two remaining affine dimensions from below. Function rank of any exceptional list cannot increase.

Suppose $`|S^0|\,|T^0|\ge 2^{m+g}`$ at each label, $`0\lt g\le m`$. Choose $`\theta=g/(2K)`$. The remaining dimensions satisfy $`u+v\ge m+g/2`$, hence $`uv\ge m(u+v-m)\ge mg/2`$ using $`(m-u)(m-v)\ge0`$. With no exceptions, (5) gives

```math
                   b\ge\frac e4\,pmg\left(1-2^{-g/(2K)}\right).        \qquad (7)
```

In particular, on the full cube, lists of total dimension $`O(m)`$ suffice to force cubic order at balance. If $`b\le pm^2/L`$ for a diverging $L$, then on full cubes the common dimension allowance in (7) must be $`\Omega(mL)`$.

If the entire set of word pairs at each label is covered by at most $`2^q`$ such rectangles with $`q\lt m`$, the largest rectangle suffices with $`g=m-q`$. The spaces may change completely between rectangles. A deterministic binary protocol of depth at most $q$ for choosing the common route gives such a cover. For $`K=O(m)`$ the lower bound becomes $`\Omega(p(m-q)^2)`$. This remains cubic when $`q\le(1-\epsilon)m`$ at balance for fixed $`\epsilon\gt0`$. The threshold for this cover argument has a simple limit. At $q=m$ one can specify the whole left word. On each remaining row **every** slack function has form (4) using just the constant space on the left.

There is also a version for smaller but balanced rectangles. If both side sizes are at least $`2^{\delta m}`$ for fixed $`\delta\gt0`$, take $`\theta=\delta m/(2K)`$. Each affine dimension remains at least $`\delta m/2`$. By (5), any fixed positive fraction of labels with such rectangles, $`K=O(m)`$ and exceptional ranks $`o(m^2)`$ already forces $`\Omega(pm^2)`$. One can omit other labels from the count, keeping all their winning fibers for availability.

### Boundary of the decision

The [private copies](../mf-cubic-norm/proof.md) at the revision in §1 meet (1) and have cubic width along their sequence. The [paired construction](../mf-red/paired.md) at the revision in §2 has width $`2pm^2+O((p+m)^2)`$ and also meets (1). Hence the order for the stated class at balance is sharp. The result is about simultaneous **exact** faces of one outer lift. It supplies no width bound of cubic order for unrestricted preimages, changes of optimizer under addition or signed scalar algorithms.

A subcubic design must evade these tests on almost all labels under **every** simultaneous section. A precise test for a new design is to allow different array positions to request different nonlinear signals of the opposite bank. On each large rectangle try to factor all slack matrices as in (4) with a common pair of spaces. Reducing either direction to arbitrary coefficients against $`O(m)`$ common signals and doing the same in the reverse direction rules out the design. A candidate outside the argument would use joint pattern information from both banks at many positions with no such common compression. It must still force (3) of [the collision test](collision.md) at a mixture with opposite choices. Distinct digits alone give no such guarantee.

## 4. Prior work and coverage

* [Cadambe, Huang, Jafar and Li](https://arxiv.org/pdf/1106.1250v1#page=13), 7 June 2011, §V.B, (17) and the repair argument on pp. 13–14, change one designated digit while preserving other slices. The [private lift](../mf-cubic-norm/proof.md) makes this idea enforce a mixed product when a single pattern is active. The shared group uses several simultaneous patterns, with both banks free at different labels. The counting and false winner above are deductions in this model.
* The interpolation step is a special case of the tensor-space identity in [Kalachev and Panteleev, Two-sided Robustly Testable Codes](https://arxiv.org/pdf/2206.09973v3#page=11), 10 August 2023, Lemma 6. Take the two auxiliary spaces supported on the respective projections. Their statement uses finite fields and equal lengths. We gave the real, rectangular proof directly. Neither a robustness theorem nor any probabilistic property of codes is assumed. The mixed-reading rank method and incidence comparison come from [the paired bound](../mf-red/paired.md#3-a-matching-leading-constant-under-a-support-condition) at the revision in §2. Here the input is an additive description of the two directions, possibly local to a rectangle, followed by the restriction in (6).
* I searched the program and semantic indexes for address sharing, one-bank affine slack, transcripts and dual product codes. I also checked the academic index and external sources for subspace interference alignment and tensor code rectangles. The snapshots cover arXiv 316 through 29 December 2026, partial S2AG CS dated 10 November and Crossref to arXiv dated July 2026. Queries by arXiv ID and the corresponding `10.48550` DOI found 2 S2AG citing records, 5 Crossref citing records and no indexed references for `1106.1250`. For `2206.09973` they found 16 S2AG and 6 Crossref citing records, 31 S2AG references and no Crossref references. These are counts by source with possible overlap. I checked the primary preprint statements. Separate journal identifiers and priority for the lift argument remain unresolved. No independent verdict is claimed.
