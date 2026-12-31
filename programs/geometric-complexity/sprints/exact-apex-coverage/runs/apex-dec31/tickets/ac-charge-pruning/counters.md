# Removing comparisons on a face that retains the entire smaller cube

**Positive pruning criterion.** In the [exact model and pruning rule](pruning.md#the-choices-in-the-infimum), select any set of physical maxima. At each selected maximum choose just one strict side of its comparison. Suppose the linear rows of the input gaps on those sides, over all the selected maxima together, lie in a union of $m$ spaces of dimension at most $d$. There is **one** full projection eliminating all the selected maxima at a cost in omitted positions of

```math
                    O(\sqrt d\log k+\log(2m)).
```

This counts the strict bypasses **and** simultaneous bypasses of tied comparisons. One can repeat the test on the remaining graph and still obtain a single admissible center. No bound on the other strict sides, supplier overlap, slope lengths or depth is required.

For example, at the requested $`r=\lceil\sqrt k\rceil`$ the test can pay for $`2^{c\sqrt k}`$ spaces of dimension $`c k/\log^2 k`$ for a sufficiently small absolute $`c\gt0`$. To prove growth of $`L(k)`$ one still needs enough physical cost in such removable parts of **size minima**, or a different pruning argument. [Global pruning irredundancy alone fails](pruning.md).

## Precise statement

Use current size $k$, retain any prescribed $`n\ge2`$ positions, and write $`H_z=e-c_z`$ for the word normals. For an ordered maximum with input supports $`f,g`$ call $`f-g`$ its gap. On an open full-dimensional cone of simultaneous linearity, its row is the difference of the actual input slopes. Take all such rows where the chosen strict sign occurs, subdividing cones by comparison signs. Reversing an order is allowed in specifying the test. A maximum for which the chosen side never occurs contributes no rows. There are finitely many, and real spaces can be replaced by the rational spans of the integral rows assigned to them.

Let $`d,m\ge1`$, use base-two logarithms, and put

```math
 \begin{aligned}
 h&=\lceil4\sqrt{2d}\rceil,\qquad
 T=16(k+1)\lceil (4m)^{2/h}\rceil,\\[0pt]
 B(k,d,m)&=\left\lceil h\big(7+2\log(k+1)\big)+2\log(4m)\right\rceil.
 \end{aligned}
```

If $`k-n\ge B(k,d,m)`$, there is a high center with exactly one tight extension per retained word, at which all selected maxima can be bypassed after restriction. Each bypass preserves the exposed and projected support function of the replaced wire everywhere. Unused gates may then be dropped.

The face statement behind this result is independent of the graph. Given $m$ rational spaces $`U_j`$ of dimension at most $d$ in the original row coordinates, there is such a tight set $S$ with

```math
 \pi\left(U_j\cap \mathop{\mathrm{span}}\nolimits\{H_z:z\in S\}\right)=\{0\}
 \quad\text{for every }j,                                      \qquad (1)
```

where $`\pi`$ retains height and the singles and pairs on the retained positions. The intersection itself may contain hidden directions. The [level argument](../ac-build/levels.md) avoids whole spaces while allowing the label set to shrink. Here the change is to guarantee the complete projected cube and to use only the projected conclusion.

## A test for symmetric matrix spaces

Work over the field of prime size $`p\gt D+1`$. Let $W$ be a nonzero space of symmetric $`D\times D`$ matrices of dimension $t$. The largest rank $q$ of an evaluation $`A\mapsto Au`$ on $W$ satisfies

```math
                           t\le q+q^2\le 2q^2.                    \qquad (2)
```

Indeed fix a maximizing $u$ and let $`Y=Wu`$. For any $v$, evaluation at $v$ maps the kernel of evaluation at $u$ into $Y$. To see this, use bases in which the latter evaluation has an identity block of size $q$ and otherwise zeros. Every minor of size $`q+1`$ of evaluation at $`u+\lambda v`$ vanishes identically as a polynomial, by the field size. The minors bordering the identity block have linear coefficients given by the corresponding entries from kernel to cokernel. If the kernel or cokernel is zero the assertion already holds.

Thus each symmetric matrix in the kernel has range in $Y$. Take $q$ probes whose dot products distinguish elements of $Y$, possible by nondegeneracy of the ambient dot product. Values on these probes determine the matrix by symmetry. The kernel therefore has dimension at most $`q^2`$. This proof does not require a nondegenerate restriction to $Y$ itself.

For a uniformly random column the rank is $q$ except with probability at most $`q/p\le D/p`$, by a nonzero minor of degree $q$ and the polynomial zero bound. The latter follows by induction on variables, charging the leading coefficient's degree for its vanishing and the remaining univariate degree otherwise. Intersect $W$ successively with kernels of $h$ independent uniform column tests, applying this estimate conditionally on all earlier columns. While the current dimension $t$ is positive, each maximal-rank step drops its square root by at least $`1/(2\sqrt2)`$, by (2). Count all steps after extinction as successes. Starting with dimension at most $d$, at least $`h/2`$ successes suffice. Hence

```math
 \Pr[\text{some nonzero matrix kills all columns}]
                  \le 2^h(D/p)^{h/2}.                           \qquad (3)
```

Indeed any fixed set of failure times incurs the corresponding product bound. Independence of the evolving spaces is unnecessary.

Take $`D=n+1+h`$. Condition the bottom $h$ rows of the column array to be invertible, an event of probability $`\prod_{i=1}^h(1-p^{-i})\ge1-1/(p-1)\ge1/2`$. A common invertible change of column basis turns these rows into $`-I_h`$. The top block $Z$ remains uniform since it was independent and right multiplication is a bijection. Annihilation is unchanged by this basis change. Thus the bound in (3) costs at most a factor two for columns of the form

```math
                         \begin{pmatrix} Z \\[0pt] -I_h \end{pmatrix}. \qquad (4)
```

Use a prime $`T\lt p\lt 2T`$ by Bertrand's postulate and $`b=\lceil\log((k+1)p)\rceil`$. Then $`hb\le B(k,d,m)`$, by $`\lceil(4m)^{2/h}\rceil\le2(4m)^{2/h}`$. In particular $`D\le k+1`$. The union bound $`2m\,2^h(D/p)^{h/2}\lt1`$ gives a common choice for $m$ spaces.

For rational spaces apply this to their integral matrices reduced modulo $p$. Each reduction has dimension at most the rational dimension by minors. If a nonzero real matrix in one space kills the integer columns lifting (4), a nonzero rational one does too, by linear equations. Clear denominators and divide out the common integer factor of all entries. This gives a nonzero reduced matrix killing (4), a contradiction. This step uses reductions of all integral elements, even if particular spanning matrices reduce to zero.

## The full projection

Reserve $h$ groups of $b$ omitted bits. Write a word as retained bits $x$, the groups with binary readings $`u_1,\ldots,u_h`$, and any spare bits. Compress to the column $`s_z=(1,x,u_1,\ldots,u_h)^\top`$. There is a fixed rational linear map $M$ on original rows with

```math
                          M(H_z)=s_zs_z^\top .
```

Before compression, map height to the top left entry, negatives of singleton coordinates to the diagonal and corresponding first row and column, and negatives of pair coordinates to the remaining symmetric entries. This gives the outer product of $`(1,z)`$ on $`H_z`$ since bits square to themselves. Apply the binary-reading linear transformation on both sides and forget spare bits. The retained principal block still determines $`\pi`$ of the original row.

Apply the preceding matrix test to the spaces $`M(U_j)`$ and lift $Z$ entrywise to $`0,\ldots,p-1`$. Let $`g_i`$ be the resulting integer columns in (4). Use the high gaps

```math
               H_z\cdot w_0=\sum_{i=1}^h (g_i^\top s_z)^2
                                   +\sum_{\ell\ \mathrm{spare}} z_\ell .
```

These are legal real prices, by degree two on bits with constant carried by height. For every $x$, each required binary reading is between zero and $`(n+1)(p-1)\lt2^b`$. Hence exactly one extension is tight. Every tight moment matrix annihilates every $`g_i`$, and this persists under span. A row in the intersection in (1) must have compressed matrix zero, hence zero projection as asserted.

## Physical pruning and composition

Within the annihilator of the tight normals perturb $`w_0`$ slightly to $w$, preserving the same tight set. Avoid the hyperplanes of all listed actual rows with nonzero projection. These are finitely many proper cuts there by (1).

At a selected maximum strict at $w$, use the mandatory bypass. At a selected tie, order the children so that the tested sign is positive. In the exposed graph with omitted prices set to zero the first child is **everywhere at most** the second. Otherwise the original gap becomes positive at $`w+\epsilon v`$ for all sufficiently small $`\epsilon\gt0`$, with $v$ a lift supported on the retained coordinates. This follows from the support function formula for finite faces. Take a full-dimensional piece adjacent to positive such points and recurring arbitrarily close to $w$. Its actual gap row $a$ satisfies $`a\cdot w=0`$ by continuity and $`a\cdot v\gt0`$, contradicting the perturbation. The same reasoning works on boundaries of pieces, by choosing closures of positive full-dimensional pieces containing those points.

Bypass all those ties to the second child. Each is a support identity on the entire smaller space, so these replacements hold simultaneously by gate order. A different comparison can have both children share part of that ancestry. The identity holds at every use, including repeated inputs. A bypassed nonpoint face is inherited from a retained predecessor. Positive height width descends through sums and replaced maxima to a remaining maximum. The [full restriction argument](pruning.md#the-choices-in-the-infimum) therefore still gives full coverage. Discarding all gates outside the ancestry of the remaining maxima is safe. A tie with equal projected child functions can always be bypassed even if the two original full faces are different.

**Iterating the test.** At each stage apply this result to the current smaller graph. Rows, selected gates, spaces and tested signs can depend on preceding restrictions. A finite sequence is realized by one center in the original problem. For two stages lift the second center by zeros and add a sufficiently small positive multiple to the first center. Previously slack word inequalities remain strict, and the old tight labels are filtered by their projections being tight at the second center. They therefore still project onto the final full cube. This works even if further unused positions are removed at the end by a free subcube.

For the gates, work initially without discarding. At a strict first comparison, the same strict decision persists. At a bypassed first tie, the selected child dominates in the whole first smaller space. At the second center the mandatory decision, if strict, agrees. If still tied, the same inequality holds for the second exposed supports on the smaller space, by taking directional derivatives at equality. All retained wire values on the first smaller space agree before and after the first bypasses, so the second tests see precisely those supports. Finiteness makes second exposure equal exposure at the combined center for all wires, after projecting to the final coordinates. Now discard unused gates. This proves composition by induction. The argument uses **one-sided identities** and makes no composition assertion for arbitrary prunings preserving only coverage.

## Consequences for genuine minima

For a sequence of batches let $`d_j,m_j`$ be the row bounds at each stage. It suffices to budget $`\sum_j B(k,d_j,m_j)`$ omitted positions using the initial $k$ in each term. Caps for later stages must hold on the resulting restrictions. A sufficient uniform formulation is to give the next batch and bounds on every graph obtainable by the preceding steps. Different branches may use different spaces. Only the paid labels in the single realized sequence are counted.

* If the budget is at most $`r=\lceil\sqrt k\rceil`$, and # Removing comparisons on a face that retains the entire smaller cube

**Positive pruning criterion.** In the [exact model and pruning rule](pruning.md#the-choices-in-the-infimum), select any set of physical maxima. At each selected maximum choose just one strict side of its comparison. Suppose the linear rows of the input gaps on those sides, over all the selected maxima together, lie in a union of $m$ spaces of dimension at most $d$. There is **one** full projection eliminating all the selected maxima at a cost in omitted positions of

```math
                    O(\sqrt d\log k+\log(2m)).
```

This counts the strict bypasses **and** simultaneous bypasses of tied comparisons. One can repeat the test on the remaining graph and still obtain a single admissible center. No bound on the other strict sides, supplier overlap, slope lengths or depth is required.

For example, at the requested $`r=\lceil\sqrt k\rceil`$ the test can pay for $`2^{c\sqrt k}`$ spaces of dimension $`c k/\log^2 k`$ for a sufficiently small absolute $`c\gt0`$. To prove growth of $`L(k)`$ one still needs enough physical cost in such removable parts of **size minima**, or a different pruning argument. [Global pruning irredundancy alone fails](pruning.md).

## Precise statement

Use current size $k$, retain any prescribed $`n\ge2`$ positions, and write $`H_z=e-c_z`$ for the word normals. For an ordered maximum with input supports $`f,g`$ call $`f-g`$ its gap. On an open full-dimensional cone of simultaneous linearity, its row is the difference of the actual input slopes. Take all such rows where the chosen strict sign occurs, subdividing cones by comparison signs. Reversing an order is allowed in specifying the test. A maximum for which the chosen side never occurs contributes no rows. There are finitely many, and real spaces can be replaced by the rational spans of the integral rows assigned to them.

Let $`d,m\ge1`$, use base-two logarithms, and put

```math
 \begin{aligned}
 h&=\lceil4\sqrt{2d}\rceil,\qquad
 T=16(k+1)\lceil (4m)^{2/h}\rceil,\\[0pt]
 B(k,d,m)&=\left\lceil h\big(7+2\log(k+1)\big)+2\log(4m)\right\rceil.
 \end{aligned}
```

If $`k-n\ge B(k,d,m)`$, there is a high center with exactly one tight extension per retained word, at which all selected maxima can be bypassed after restriction. Each bypass preserves the exposed and projected support function of the replaced wire everywhere. Unused gates may then be dropped.

The face statement behind this result is independent of the graph. Given $m$ rational spaces $`U_j`$ of dimension at most $d$ in the original row coordinates, there is such a tight set $S$ with

```math
 \pi\left(U_j\cap \mathop{\mathrm{span}}\nolimits\{H_z:z\in S\}\right)=\{0\}
 \quad\text{for every }j,                                      \qquad (1)
```

where $`\pi`$ retains height and the singles and pairs on the retained positions. The intersection itself may contain hidden directions. The [level argument](../ac-build/levels.md) avoids whole spaces while allowing the label set to shrink. Here the change is to guarantee the complete projected cube and to use only the projected conclusion.

## A test for symmetric matrix spaces

Work over the field of prime size $`p\gt D+1`$. Let $W$ be a nonzero space of symmetric $`D\times D`$ matrices of dimension $t$. The largest rank $q$ of an evaluation $`A\mapsto Au`$ on $W$ satisfies

```math
                           t\le q+q^2\le 2q^2.                    \qquad (2)
```

Indeed fix a maximizing $u$ and let $`Y=Wu`$. For any $v$, evaluation at $v$ maps the kernel of evaluation at $u$ into $Y$. To see this, use bases in which the latter evaluation has an identity block of size $q$ and otherwise zeros. Every minor of size $`q+1`$ of evaluation at $`u+\lambda v`$ vanishes identically as a polynomial, by the field size. The minors bordering the identity block have linear coefficients given by the corresponding entries from kernel to cokernel. If the kernel or cokernel is zero the assertion already holds.

Thus each symmetric matrix in the kernel has range in $Y$. Take $q$ probes whose dot products distinguish elements of $Y$, possible by nondegeneracy of the ambient dot product. Values on these probes determine the matrix by symmetry. The kernel therefore has dimension at most $`q^2`$. This proof does not require a nondegenerate restriction to $Y$ itself.

For a uniformly random column the rank is $q$ except with probability at most $`q/p\le D/p`$, by a nonzero minor of degree $q$ and the polynomial zero bound. The latter follows by induction on variables, charging the leading coefficient's degree for its vanishing and the remaining univariate degree otherwise. Intersect $W$ successively with kernels of $h$ independent uniform column tests, applying this estimate conditionally on all earlier columns. While the current dimension $t$ is positive, each maximal-rank step drops its square root by at least $`1/(2\sqrt2)`$, by (2). Count all steps after extinction as successes. Starting with dimension at most $d$, at least $`h/2`$ successes suffice. Hence

```math
 \Pr[\text{some nonzero matrix kills all columns}]
                  \le 2^h(D/p)^{h/2}.                           \qquad (3)
```

Indeed any fixed set of failure times incurs the corresponding product bound. Independence of the evolving spaces is unnecessary.

Take $`D=n+1+h`$. Condition the bottom $h$ rows of the column array to be invertible, an event of probability $`\prod_{i=1}^h(1-p^{-i})\ge1-1/(p-1)\ge1/2`$. A common invertible change of column basis turns these rows into $`-I_h`$. The top block $Z$ remains uniform since it was independent and right multiplication is a bijection. Annihilation is unchanged by this basis change. Thus the bound in (3) costs at most a factor two for columns of the form

```math
                         \begin{pmatrix} Z \\[0pt] -I_h \end{pmatrix}. \qquad (4)
```

Use a prime $`T\lt p\lt 2T`$ by Bertrand's postulate and $`b=\lceil\log((k+1)p)\rceil`$. Then $`hb\le B(k,d,m)`$, by $`\lceil(4m)^{2/h}\rceil\le2(4m)^{2/h}`$. In particular $`D\le k+1`$. The union bound $`2m\,2^h(D/p)^{h/2}\lt1`$ gives a common choice for $m$ spaces.

For rational spaces apply this to their integral matrices reduced modulo $p$. Each reduction has dimension at most the rational dimension by minors. If a nonzero real matrix in one space kills the integer columns lifting (4), a nonzero rational one does too, by linear equations. Clear denominators and divide out the common integer factor of all entries. This gives a nonzero reduced matrix killing (4), a contradiction. This step uses reductions of all integral elements, even if particular spanning matrices reduce to zero.

## The full projection

Reserve $h$ groups of $b$ omitted bits. Write a word as retained bits $x$, the groups with binary readings $`u_1,\ldots,u_h`$, and any spare bits. Compress to the column $`s_z=(1,x,u_1,\ldots,u_h)^\top`$. There is a fixed rational linear map $M$ on original rows with

```math
                          M(H_z)=s_zs_z^\top .
```

Before compression, map height to the top left entry, negatives of singleton coordinates to the diagonal and corresponding first row and column, and negatives of pair coordinates to the remaining symmetric entries. This gives the outer product of $`(1,z)`$ on $`H_z`$ since bits square to themselves. Apply the binary-reading linear transformation on both sides and forget spare bits. The retained principal block still determines $`\pi`$ of the original row.

Apply the preceding matrix test to the spaces $`M(U_j)`$ and lift $Z$ entrywise to $`0,\ldots,p-1`$. Let $`g_i`$ be the resulting integer columns in (4). Use the high gaps

```math
               H_z\cdot w_0=\sum_{i=1}^h (g_i^\top s_z)^2
                                   +\sum_{\ell\ \mathrm{spare}} z_\ell .
```

These are legal real prices, by degree two on bits with constant carried by height. For every $x$, each required binary reading is between zero and $`(n+1)(p-1)\lt2^b`$. Hence exactly one extension is tight. Every tight moment matrix annihilates every $`g_i`$, and this persists under span. A row in the intersection in (1) must have compressed matrix zero, hence zero projection as asserted.

## Physical pruning and composition

Within the annihilator of the tight normals perturb $`w_0`$ slightly to $w$, preserving the same tight set. Avoid the hyperplanes of all listed actual rows with nonzero projection. These are finitely many proper cuts there by (1).

At a selected maximum strict at $w$, use the mandatory bypass. At a selected tie, order the children so that the tested sign is positive. In the exposed graph with omitted prices set to zero the first child is **everywhere at most** the second. Otherwise the original gap becomes positive at $`w+\epsilon v`$ for all sufficiently small $`\epsilon\gt0`$, with $v$ a lift supported on the retained coordinates. This follows from the support function formula for finite faces. Take a full-dimensional piece adjacent to positive such points and recurring arbitrarily close to $w$. Its actual gap row $a$ satisfies $`a\cdot w=0`$ by continuity and $`a\cdot v\gt0`$, contradicting the perturbation. The same reasoning works on boundaries of pieces, by choosing closures of positive full-dimensional pieces containing those points.

Bypass all those ties to the second child. Each is a support identity on the entire smaller space, so these replacements hold simultaneously by gate order. A different comparison can have both children share part of that ancestry. The identity holds at every use, including repeated inputs. A bypassed nonpoint face is inherited from a retained predecessor. Positive height width descends through sums and replaced maxima to a remaining maximum. The [full restriction argument](pruning.md#the-choices-in-the-infimum) therefore still gives full coverage. Discarding all gates outside the ancestry of the remaining maxima is safe. A tie with equal projected child functions can always be bypassed even if the two original full faces are different.

**Iterating the test.** At each stage apply this result to the current smaller graph. Rows, selected gates, spaces and tested signs can depend on preceding restrictions. A finite sequence is realized by one center in the original problem. For two stages lift the second center by zeros and add a sufficiently small positive multiple to the first center. Previously slack word inequalities remain strict, and the old tight labels are filtered by their projections being tight at the second center. They therefore still project onto the final full cube. This works even if further unused positions are removed at the end by a free subcube.

For the gates, work initially without discarding. At a strict first comparison, the same strict decision persists. At a bypassed first tie, the selected child dominates in the whole first smaller space. At the second center the mandatory decision, if strict, agrees. If still tied, the same inequality holds for the second exposed supports on the smaller space, by taking directional derivatives at equality. All retained wire values on the first smaller space agree before and after the first bypasses, so the second tests see precisely those supports. Finiteness makes second exposure equal exposure at the combined center for all wires, after projecting to the final coordinates. Now discard unused gates. This proves composition by induction. The argument uses **one-sided identities** and makes no composition assertion for arbitrary prunings preserving only coverage.

## Consequences for genuine minima

For a sequence of batches let $`d_j,m_j`$ be the row bounds at each stage. It suffices to budget $`\sum_j B(k,d_j,m_j)`$ omitted positions using the initial $k$ in each term. Caps for later stages must hold on the resulting restrictions. A sufficient uniform formulation is to give the next batch and bounds on every graph obtainable by the preceding steps. Different branches may use different spaces. Only the paid labels in the single realized sequence are counted.

* If the budget is at most $`r=\lceil\sqrt k\rceil`$, and b_*`$ distinct physical gates disappear by these replacements and discards, then $`R(G)\le s-b_*`$. In a single batch one may include every addition outside the original ancestry of unselected maxima. Additional losses through the strict branches are allowed. Counting only the selected comparisons always works.
* If the batches exhaust the maxima, the budget must exceed $`k-2`$. Otherwise a full graph on at least two bits would be left without a maximum. Thus for $l$ stages with common dimension bound $d$ and one space per physical maximum of each stage, one obtains

```math
            k\le O\big(l(\sqrt d\log k+\log(2s))\big).
```

For instance, whenever $`l\sqrt d\log k=o(k)`$, this forces $`s=2^{\Omega(k/l)}`$. One sufficient purely structural bound on $d$ is one plus the number of distinct earlier maximum ancestors in the same stage, for topologically ordered batches. In the residual graph choose reference rows by always using the first child. Relative to this substitution each actual wire slope differs by a linear combination of reference comparison rows of its maximum ancestors, including itself for a maximum. Induct through additions and compare the chosen child with the reference child at each switch. Thus the actual gap rows lie in the indicated space even with repeated uses. Arbitrary uncharged maxima in earlier stages cannot be assumed fixed.

Here is the remaining quantitative target. For each sufficiently large $k$, it would suffice to find **one size minimum** admitting a sequence within budget $r$ with

```math
                         b_*\ge L(k)\,g(k)/\sqrt k,\qquad g(k)\to\infty.
```

Indeed $`L(k-r)\le R(G)\le L(k)(1-g(k)/\sqrt k)`$. For large $k$, the drop in $`\log k`$ at this step is at most $`O(1/\sqrt k)`$, and that in $`\log L(k)`$ at least $`\Omega(g(k)/\sqrt k)`$. Telescoping above any sufficiently large fixed threshold excludes every polynomial upper bound. Taking $`g(k)=\Omega(k^\delta)`$ for $`0\lt\delta\le1/2`$ gives $`2^{\Omega(k^\delta)}`$ already on the steps down to half the size. A constant fractional saving is the endpoint $`\delta=1/2`$. This is a sufficient condition, with no proof of the required payment in unrestricted minima.

**Adverse cases.** Even if the number of comparisons is minimal, the [translation example](pruning.md#keeping-every-gap-unchanged) can dominate total cost with additions whose repeated ancestry is paid just once. A true minimum excludes this particular overhead. The argument above does not show that the remaining large groups of additions are discardable, or that many maxima have a cheap collection of spaces on either side. The [one-last-comparison example](../ac-glue/links.md) can vary its supplier rows. It is charged as one label only when its actual rows pass the test. Multiple witnesses need no selection. The [strict selector lower bound](../../reports/strict.md) uses different prices, so the two charges cannot simply be added for the same omitted positions. Exact subtraction, fixed-accuracy failures and exponentially many irrelevant breaks are as in [the controls](pruning.md#exactness-and-scope). Only exact exposure and arbitrarily small perturbations enter. The row spaces can be very large or numerous in the presence of extra breaks. No assumption on their number, or cost of a residual polytope, is made for general covers.

## Attribution and verification

The [matrix levels](../ac-build/levels.md) and [stage argument](../ac-build/repairs.md) are compared at `2b6a3d995745cea002f6e065eab8930005b17658`. The latter keeps many labels while fixing previous wire slopes. Here the binary groups preserve **all** projected labels. The uniform invertible block in (4) supplies the needed test on compressed directions. Only the projected functions of bypassed wires must agree with a child, and a single strict side per selected comparison suffices. The [earlier selector](../../reports/strict.md) at `f29b2957bc5a9a6b5909c072b6a4363bcb457ee8` uses a binary reading with a different tight set and counting argument.

The maximal-rank kernel argument is classical, see [de Seguins Pazzis, introduction, page 126](https://arxiv.org/pdf/1507.05375#page=3) and the [journal record](https://doi.org/10.1016/j.laa.2016.03.051). I checked the published sprint and program index, semantic paper search on bounded rank and evaluation, and the offline graph under both identifiers on December 31, 2026. The arXiv update runs through December 29, with the November 10 CS subset and July Crossref links. The record was present but references and citations were absent under both identifiers. No exhaustive edition or priority check is claimed. Independent review is open.

[Lean](Counters.lean) checks the dimension bound from kernel containment and separating probes, annihilation on spans with projection, invariance under invertible column changes, and the square-root drop. Its four reports list only `propext`, `Classical.choice` and `Quot.sound`. The minors, probability, rational reduction, geometric realization, composition and asymptotics are written proofs.

[Finite checks](counters.py) cover 2,048 unique tight extensions and 129,024 exclusions with two groups, all 300,000 invertible-bottom arrays of shape $`4\times2`$ over the field of size five, and 62,769 evaluations in 183 symmetric spaces over the field of size seven. These test component identities at small parameters.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-pruning
python3 -B "$d/counters.py"
node graph/github_math.cjs "$d/counters.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Counters.lean")
```
