# A shared child and the cost of combining its readings

**Decision on the [signed obligation](../../../../../../OBLIGATIONS.md). Open.** The rule below constructs a single child from retained signals and cancels linear dependencies across signed paths. Its sufficient inequality is (6). Even if every small collection of regions can be handled together, a common price-independent choice may require many more comparisons. The obstruction in (8) quantifies this for the full child function.

## One simultaneous substitution

Use the [exact model and record test](../../../../SPRINT.md#the-test-at-a-hard-length). One finite acyclic graph with $M$ physical binary maxima, arbitrary signed affine maps, raw reads, shared gates and arbitrary depth computes the support $`h_m`$ of the singles and all unordered pair products for all real prices. Uniform bounded absolute error on that space suffices. Divide the evaluation on $`tw`$ by $`t\gt0`$ and let $`t\to\infty`$. Each bias goes to zero by induction and continuity of maximum. Apply everything below to the resulting homogeneous graph.

Fix **one** center $q$ with winning face $F$, and $P$ with $`P(F)=C_n`$, $`n=m-k`$. Feed $`P^\top u`$ to the derivative. Strict comparisons take the winning derivative, ties take the maximum, once at each shared gate. For each direction, losing words stay below a winner for a sufficiently small positive step, so this gives $`h_n(u)`$ for **every** $u$. The price map and graph are fixed before $u$ arrives. Translations only need a linear correction.

Normalize each remaining maximum to a linear bypass plus a hinge $`[g]_+=\max(g,0)`$. Choose any common initial part closed under inputs, or explicitly give replacements and their inputs in topological order. No scalar correctness is assumed of this part. It will supply signals for a new scalar. Let $L$ be the space of raw linear functions of $u$, $V$ its sum with the span of the chosen hinge **functions**, and

```math
 r=\dim V-\dim L .
```

This is a rank on the *whole* child space. If a new hinge is already a linear combination of earlier ones and raw functions, substitute that same combination everywhere it is read. Otherwise keep the comparison. By induction the computed span at every step is unchanged, so all dependencies in this procedure are jointly valid even on reconvergent paths. Each retained hinge raises dimension by one. Exactly $r$ comparisons suffice to supply $V$, and any homogeneous graph supplying that entire space needs at least $r$, since one maximum adds at most one dimension. [Reuse.lean](Reuse.lean) proves the compression. Count every added hinge in this calculation. Any separate repairs outside it must be charged additionally.

This argument does not license combining individual output-preserving fixes. For example let $`a=b=[u]_+`$ be distinct comparisons and read $`b+[a-b]_+`$. Fixing either one to zero preserves the output. Fixing both loses every positive input. Forward substitution instead reuses $a$ for $b$, making the last hinge identically zero.

### Exact price of a maximum of readings

Use feature vector $`\phi(u)`$ consisting of raw prices and the $r$ retained hinges. Take a complete finite polyhedral fan refining the linearity regions of these signals and $`h_n`$. Refine by coordinate orthants if necessary so all cones are pointed. Write $`\mathcal C`$ for the full-dimensional cones, $R$ for one generator on each ray, $`h_v=h_n(v)`$ and $`z_v=\phi(v)`$ for $`v\in R`$. Signal identities and the rank above can be checked on these rays by linearity on cones. The tests here need no time bound or paid oracle in the resulting circuit.

Call a collection of cones compatible when one real coefficient vector $a$ satisfies

```math
 a\cdot z_v\le h_v\quad(v\in R),\qquad
 a\cdot z_v=h_v\quad(v\text{ on a cone in the collection}).              \qquad (5)
```

Write $`\tau`$ for the minimum number of compatible groups covering $`\mathcal C`$. It is finite since a raw winning vertex reading works on each cone. Then $`\tau`$ is **exactly** the minimum number of signed readings of $`\phi`$ whose maximum is $`h_n`$ globally.

Indeed (5) gives domination everywhere and equality on the required cones by nonnegative ray combinations. In the other direction all readings of such a maximum are dominated. On a cone take one attaining the maximum at the sum of its generating rays. Since the deficits are nonnegative and their sum vanishes, this reading touches every ray of that cone. This proves necessity without selecting a new circuit for each price.

Compute the readings by free linear maps and take a binary maximum tree. The whole child costs $`r+\tau-1`$. In particular the following suffices at the sprint's putative records, with no further repairs.

```math
 r+\tau-1\ \le\ M\,\frac{f(m-k)}{f(m)}.                                 \qquad (6)
```

The charge for the tree is an upper bound on unrestricted scalar cost. The result about the number of readings concerns this particular output operation.

### A sufficient bound by incompatible groups

An incompatible group has a concrete signed witness. Let $S$ be its rays. There exist nonnegative weights $a$ on $S$ and $b$ on all rays with

```math
 \sum_{v\in S}a_v z_v=\sum_{v\in R}b_v z_v,\qquad
 \sum_{v\in S}a_v h_v\gt\sum_{v\in R}b_v h_v.                           \qquad (7)
```

This contradicts (5) by substitution. Conversely write its equality constraints as the additional lower bounds on $S$ and apply Farkas' lemma. Normalize the strict difference to one. A witness uses at most $`D_n+r+1`$ nonzero terms by conic Carathéodory in the coordinates of $z$ and $h$.

Make a hypergraph with the full-dimensional cones as vertices and inclusion-minimal incompatible groups as edges. Its chromatic number is $`\tau`$, since each color class must contain no edge. There are no singleton edges. If the largest number of disjoint edges is $`\nu`$, then $`\tau\le 2\nu+1`$. Take a maximum matching. Split each edge into two nonempty proper parts and give each part its own color. Minimality makes each part compatible. All remaining vertices take a single fresh color by maximality.

Thus it suffices to have $`M-r-2\nu\ge M(1-f(n)/f(m))`$. For example a fixed fractional reduction to $`r\le(1-\epsilon)M`$ with $`\nu\le\epsilon M/4`$ leaves at least $`\epsilon M/2`$ net loss. Another sufficient regime is $`M-r\ge 2AkM/m`$ and $`2\nu\le AkM/m`$ for each desired $A$. Only the costs on this one descendant enter either test. At a strict record, *every* such retained part therefore needs $`2\nu\gt M f(n)/f(m)-r`$. A large matching alone cannot rule out a small coloring.

**Example in the sparse case.** In [the simultaneous slot obstruction](slots.md), retain the projected class computations up to $A,B$. The two readings $A,B$ satisfy (5) between them, so $`\tau\le2`$ and the cost is at most $`C+1`$ in that file's notation. Equivalently zero the auxiliary ties before eliminating the resulting equal functions. Testing the original array's rank first would see $`st`$ independent functions. At the [historical bypass](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) of `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0`, one may keep the comparison of the old two slots and delete the four other group comparisons. When the retained value is $`p=\max(a,b)`$ and the radius is nonnegative, both clipped slots are at most $p$, one equals $p$ and the cap preserves $p$. Induction gives the original graph everywhere, hence also at the projected derivative. This prices the whole removal and is consistent with the [fixed-tie pruning](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e`.

## Why even large compatible groups can be misleading

Let $`n\ge3`$, $`N=\binom n2`$, $`1\le d\le N`$. There is a retained graph for which all sets of at most $d$ cones satisfy (5), but

```math
                         \tau=\lceil N/d\rceil .                         \qquad (8)
```

This holds with **every internal signal** available, signed readings, raw bypasses and the full $`h_n`$ on the child. For fixed $d$ its physical cost is polynomial if $G$ is polynomial. Its purpose is to test compatibility, with no minimality claim.

### The retained signals and their cost

Assign a word of weight at least two to the class of its first two set bits. Put words of smaller weight into one fixed class. Each of the $N$ classes therefore has exactly one weight-two word. Write $`H_e`$ for the support of class $e$ and $`l_e`$ for the linear score of that word. A price $q$ here is local to the child. Give singles price three and pairs price minus two, scoring $`4-(|x|-2)^2`$. Thus every $`H_e(q)=l_e(q)=4`$ and its winner is unique in that class.

Each class with first two bits at positions $`i\lt j`$ fixes the prefix through $j$, leaving the suffix free. As in [the pattern construction](slots.md#color-supports), restrict to that prefix at cost at most $`G(n)`$, with only a linear form for an empty suffix. The extra words need at most $`n+1`$ comparisons to include. We next arrange that every internal signal of these computations has a **linear** derivative at $q$, even if a supplied class circuit had extraneous ties there.

Set $`D=D_n`$, $`\ell(w)=w_1/3`$. Choose distinct $`0\lt\beta_{i,\pm}\lt 1/(2D)`$ and form

```math
 g(w)=\left[\min_{i,\pm}\{\beta_{i,\pm}\ell(w)\ \pm(w_i-q_i\ell(w))\}\right]_+,
 \quad
 z_i=[w_i-Rg]_+-[-w_i-Rg]_+ .
```

Here $R$ is now a scalar chosen greater than $`3/\min\beta_{i,\pm}`$. At $q$ all comparisons in this construction are strict and $z$ vanishes on a neighborhood. If $`g\gt0`$, adding the two inequalities at a coordinate shows $`\ell\gt0`$. Each coordinate differs from $`q_i\ell`$ by less than $`\ell/(2D)`$. The gap of at least $`\ell`$ from the distinguished word to any rival in its class drops by at most $`\ell/2`$, so that word still wins.

Implement the class signal by

```math
                 \max\{l_e(w),\ H_e(z)-(DR+1)g\}.
```

For $`g=0`$ this is exact since $`z=w`$. Otherwise $`\|z-w\|_\infty\le Rg`$, so the second reading is at most $`H_e(w)-g`$ and the first is correct. In particular this last comparison is strict at $q$. Every hidden signal inside the homogeneous graph fed by $z$ vanishes locally. The common clipping costs $`4D`$ comparisons, and each class pays one final comparison.

Finally include maxima over all nonempty sets of at most $d$ class signals by binary trees. Including all preceding work, the cost is at most

```math
 NG(n)+n+1+4D+N+\sum_{j=1}^d(j-1)\binom Nj .
```

On each cone of the refined fan one class signal agrees with the target everywhere there. This follows by the ray-sum argument for (5) applied to the $N$ class readings. For up to $d$ cones take a maximum of the corresponding classes, already available. It is globally dominated and agrees on every chosen cone. Partitioning the $N$ classes in blocks of size at most $d$ gives the upper bound in (8).

### Why signed combinations cannot lower the count

Perturb only the pair prices at $q$, with a binary vector $`v\in\{0,1\}^N`$. The derivative of $`H_e`$ is $`v_e`$. All retained derivatives before the subset trees are linear, and each tree gate differentiates to a maximum of at most $d$ bits. On the cube this is $`1-\prod_{e\in E}(1-v_e)`$ for its leaf set $E$. Hence any signed linear reading has derivative of multilinear degree at most $d$, zero at the zero direction.

If $t$ readings suffice, keep only the ones attaining the maximum at $q$. Their derivatives $`f_i`$ have maximum one on every nonzero binary direction, the derivative of $`h_n`$. Thus the product of $`1-f_i`$ agrees with the indicator of zero on the cube. Reducing squares never increases degree. That indicator has multilinear degree $N$ by uniqueness of multilinear interpolation, or the alternating sum in [Contacts.lean](Contacts.lean). Therefore $`td\ge N`$. This proves (8). In particular bounded-size local tests cannot yield a constant bound on the number of required readings, even for this exact correlation target.

The same derivative test applies to an arbitrary retained graph when its directional degree at this price is bounded. An arbitrary signed continuation with $p$ new maxima has at most $`2^p`$ resolved readings. On the derivative, retain the choices compatible at $q$, allowing all choices at ties. On each binary direction at least one such reading attains the correct directional value. The product still vanishes there, so $`2^p d\ge N`$. This weaker inequality illustrates the cost of allowing a different output operation. No upper bound on directional degree follows from (4) of the brief.

## Boundary and verification

The first missing implication is a common part with sufficiently small $`r+\tau-1`$ under sparse strict sets **at minima**. The matching criterion is sufficient. Neither individual slot sensitivity, rank before changing signals, nor compatibility on each bounded number of cells supplies that implication. The all-price figure remains $`\Omega(D_n\log D_n)`$ for the unrestricted signed circuit. The two-lift question stays separate. See the [comparison and replay](comparison.md) for sources, checks and limitations.
