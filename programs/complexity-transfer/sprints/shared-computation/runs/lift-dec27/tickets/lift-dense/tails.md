# Bounds on both sides with a growing alphabet

Use the [full model](subspace.md) and write

```math
U=\frac{ng\log_2 M}{N},\qquad
s=\max(3,\lceil M/16\rceil),\qquad
\lambda_a=\log_2\big(a\min(2/5,a^{-1/2})\big).
```

Here $`\log_2 s\ge(\log_2 M)/4`$ and $`\lambda_s\ge(\log_2 s)/7`$. The first follows by separating $`M\le81`$ and $`M\gt81`$. We give two consequences of [the path test on many letters](alphabet.md#a-uniform-path-test-on-many-letters) with $`l=g`$. All constants below depend only on the source expansion bound $`\rho\gt0`$. In particular the statements are simultaneous over $`M\ge3`$.

**Table columns.** If $U$ is sufficiently large, the entire [minimum distance statement](distance.md) holds with

```math
B=g\,2^{c_\rho U},\qquad
|\mathcal P|\le 2^{\rho n\lambda_s/240}. \qquad (1)
```

In particular for **each** such partition $`\mathcal P`$ of the row space there are more than $`\rho n(M-2)/32`$ cells, at most $`M-2`$ per edge, all of whose nonempty sums of difference columns have Hamming distance greater than $B$ from $`K_{\mathcal P}`$. This space consists of all changes preserving incident selected sums up to a constant on each class. The partition budget is at least the previous one since $`\lambda_s\ge \log_2(6/5)\gt1/4`$. The [short dependency test](distance.md#arbitrary-residuals-and-short-dependencies) therefore also applies with the new $B$.

Take the common-subspace hypothesis $`\Delta_h=s_h+d_h`$, $`|s_h|\le 2k`$, $`k\ge1`$, $`d_h\in V`$, $`\dim V=r`$. Again this need only hold off a set of host edges whose joint selector pattern fits the partition budget. Then

```math
rk\le \frac{\rho n(M-2)}{432}
\quad\Longrightarrow\quad
N=\Omega_\rho\left(\frac{ng\log_2 M}{\log_2(2+(k/M)\log_2 M)}\right). \qquad (2)
```

In particular $`k=O(M/\log M)`$ gives the full row factor in the numerator, with the constant also depending on the implicit bound for $k$. The extra logarithm of $M$ **inside** the denominator in (2) comes from the conversion between physical size and column occurrences.

**Selector changes.** In the [single-address edit experiment](changes.md), if $U$ is sufficiently large then

```math
\Pr[L(x,y)\gt g\,2^{c_\rho U}]\gt\delta_\rho \qquad (3)
```

for constants $`c_\rho,\delta_\rho\gt0`$, decreasing the constant in (1) if necessary. The address and original row are uniform independently and the new letter is uniform among different letters. There is no limit on rank or occurrences in this statement.

## Table proof

Repeat the [maximality and substitution](distance.md#maximality-and-substituting-unused-cells) with per-edge cap $`a=M-s+1`$. It satisfies

```math
15(M-2)/16\le a\le M-2.
```

Indeed for $`s=3`$ the upper bound is exact, and otherwise $`s\le M/16+1`$. Suppose the maximal set has at most $`\rho n(M-2)/32`$ cells. The saturated edges form an initial fixed set $F$ of size at most $`\rho n/30`$. Choose an address outside the set of cells there. Each other edge has at least $s$ letters left, from which we retain exactly $s$. The same simultaneous table substitution and reference correction on a largest class give differences supported on at most $B$ edges for each retained cell, with all defect identities unchanged on the class. Keep these corrected slots fixed. Deficiency relative to this product is initially at most $`\rho n\lambda_s/240`$.

Repair [the projection inequalities](alphabet.md#a-uniform-path-test-on-many-letters) with parameter $s$ and then repeat the following step while $`|F|\lt\rho n/24`$. By the path test with zero correcting space, some cell on an unfixed edge has support $S$ of size at least $`\alpha_\rho g`$ on the currently nonconstant selectors. Forbid its letter at a cost of at most one bit, leaving $F$ alone. On these rows the corresponding coefficient has selected sum zero at every vertex. Thus there are at most $`2^{\beta(S)}`$ patterns of the selectors in $S$ by comparison with a reference row, where $`\beta(S)`$ is the binary cycle dimension. Keep a largest class and repair the projection inequalities again at a saving of at least $`\lambda_s`$ bits per address added to $F$. Use the original $s$ choices for computing deficiency even when a letter has been forbidden.

The successive supports are disjoint, so there are at most $`N/(\alpha_\rho g)`$ steps, with termination forced by the path test. Each support has size at most $`B=Cg`$. As in [the cycle calculation](reuse.md#cycle-dimension-at-the-scale-of-a-support), nonnegative final deficiency gives

```math
\frac{\rho n\lambda_s}{120}
\le \frac{\rho n\lambda_s}{240}
+\frac{N}{\alpha_\rho g}
+129\frac{N}{g}\log_2(2+C).
```

Here the left side uses $`1/24-1/30=1/120`$. The path test applies throughout for large $U$ by $`N\ge 2nM^3/7`$ and $`N\lt ng\log_2 M`$. This yields $`U=O_\rho(\log_2(2+C))`$, impossible for $`C=2^{c_\rho U}`$ with sufficiently small $`c_\rho`$ and large $U$. This proves (1).

Apply the [dense-change support count](distance.md#improved-rank-range-and-exceptional-selectors) without changing its constants. For large $U$ this gives

```math
2kN\gt\frac{\rho n(M-2)}{288}\,g\,2^{c_\rho U},
\qquad
\frac{k\log_2 M}{M}\gt\frac{\rho}{1728} U\,2^{c_\rho U}.
```

This implies (2), which also holds for bounded $U$. With no common space the average residual weight bound $`2k`$ alone suffices, since then no dense support needs to be removed.

## Repeated halving for selector changes

We prove the quantitative implication

```math
\Pr[L(x,y)\gt Cg]\le\delta_\rho
\quad\Longrightarrow\quad
U=O_\rho(\log_2(2+C)),\qquad C\ge1, \qquad (4)
```

which gives (3). For $`M\lt8`$ use [the original bound](changes.md) directly. Otherwise restrict independently to $`2^h`$ letters per edge, $`h=\lfloor\log_2 M\rfloor`$. By averaging over uniform subsets we may choose a fixed such product with long-pair probability $`\delta\le\delta_\rho`$, since a uniform distinct pair from a random subset has the original ordered-pair law.

Draw a hidden row uniformly in this product. Use the induced graph of short single-address edits on each smaller product as in [the component argument](changes.md#components-with-short-selector-changes). The current set $X$ is the component containing the hidden row. Run $`h-2`$ phases. At the start of a phase all addresses have $`2a`$ choices for a common power of two $`a\ge4`$. In independent uniform random order, split each address set into two uniform halves, independently of the row, and keep the half containing its hidden letter. Use fresh randomness for each split and each phase order. The product ends the phase with $a$ choices per address. Throughout the experiment the components are nested.

### Deficiency at each prefix

At a fixed position in a phase, condition on the ordered addresses processed so far and on the product of current letter sets, without conditioning on the components. The hidden row is uniform in this product. Each current letter set is a uniform subset of its size from the initial restricted alphabet, independently across addresses. These assertions follow by symmetry and independence, since only the half containing a uniform letter survives. In particular averaging the long-pair probability in this product gives $`\delta`$, even partway through a phase.

Write $D$ for the logarithm of the current product size minus $`\log_2|X|`$. Its expectation within a given product is the entropy of the component name. As in the [chain rule argument](changes.md#components-with-short-selector-changes), this entropy is at most the sum over coordinates of conditional entropies of the name given all other letters. For a line of size $b$ on one coordinate, a name appearing $j$ times contributes $`(j/b)\log_2(b/j)`$ to the line entropy. Convexity of the negative logarithm gives

```math
\log_2(b/j)\le\frac{b-j}{b-1}\log_2 b .
```

Summing gives at most $`\log_2 b`$ times the fraction of ordered distinct pairs of different names. Each such pair must be long. Since $`b\le 2a`$, averaging over products yields $`\mathbb E D\le n\delta\log_2(2a)`$.

Put $`\eta=\rho/200`$. At every position the component is good, meaning $`D\le\lambda_a\eta n`$, with probability at least one half if $`\delta_\rho\le\eta/28`$. Indeed $`\log_2(2a)\le2\log_2 a`$ and $`\lambda_a\ge(\log_2 a)/7`$. We require no simultaneous goodness.

### Choosing a column before the split

As in [the original selector test](changes.md#charging-a-space-without-choosing-marks), maintain a conserving space $V$ initially zero and project it at every split onto the edges whose selectors remain nonconstant. No marking is required. Count attempts only at the first $`t=\lfloor\eta n\rfloor`$ splits in each phase.

In a good component at any of these positions at least $`5\eta n`$ source edges have a current cell with difference column at distance at least $`\alpha_\rho g`$ from $V$ on the currently nonconstant selectors. To prove it, temporarily repair [the projection inequalities](alphabet.md#a-uniform-path-test-on-many-letters) using parameter $a$. Between $a$ and $`2a`$ letters are available on each coordinate and each repair saves at least $`\lambda_a`$ bits per address relative to its current alphabet, fixing at most $`\eta n`$ addresses in all. If there were fewer candidates, delete their edges too. The total deletion count would be below $`6\eta n\lt\rho n/24`$. All small distances can only decrease under projection of both the columns and space. This contradicts [the uniform path test](alphabet.md#a-uniform-path-test-on-many-letters) on the surviving source, proving the claim. We may assume $U$ large throughout, since bounded $U$ already gives (4).

Discard from consideration addresses already split in this phase and addresses on which a letter has conditional probability above $`9/10`$ in $X$. The latter cost at most $`\eta n`$ addresses by entropy subadditivity. Indeed the sum of the marginal deficiencies is at most $D$, and at alphabet size $`b\ge a\ge4`$ such a marginal has deficiency at least $`(9/10)\log_2 b-H_2(1/10)\ge(\log_2 a)/2\ge\lambda_a`$, with $`H_2`$ binary entropy. This leaves at least $`3\eta n`$ candidate addresses. Select one qualifying cell per candidate by a fixed rule.

If the next address is a candidate and its chosen cell lies **outside** the surviving half, count an attempt. Adjoin the column on the new coordinates after projection, which is legal since its cell is unaddressed. In all other cases, including all splits after the first $t$, just project. Given the ordered prefix and all splits so far, the surviving halves and current component, earlier components are determined as the unique containing components in the earlier products. Thus all earlier choices of spaces are determined too. The hidden row is uniform in the current component. The next address is uniform on those still unsplit in this phase. Its fresh split is independent of the entire history and row. At a candidate the hidden letter differs from the chosen cell with probability at least $`1/10`$. Given a different letter the split separates them with probability $`a/(2a-1)\ge1/2`$.

Consequently the probability of an attempt at each of the designated positions is at least $`3\eta/40`$, accounting also for goodness. The expected total is at least $`3\eta t(h-2)/40=\Omega_\rho(n\log_2 M)`$, since $`h-2\ge(\log_2 M)/4`$ and large $U$ implies large $n$ by the order estimate in the path test.

### Charging all phases together

The [disjoint losses calculation](changes.md#counting-successful-attempts) applies to the whole sequence, including splits with no attempts. At every split the old component was connected by short edits. Hence the old dimension lost on discarded edges is at most $`129\log_2(2+C)/g`$ times their number, by the cycle estimate on successive short edits covering them. The final dimension obeys the same bound using all remaining nonconstant edges. A failed attempt costs at least $`\alpha_\rho g`$ discarded edges since the chosen column had that much distance from the old space. For every trajectory the number of attempts is therefore at most

```math
129\frac N g\log_2(2+C)+\frac{N}{\alpha_\rho g}.
```

This bound has no phase factor. Comparing with the expectation proves (4). The experiment is a hand argument about separate maps required to work on every input. No conditional correctness assumption is introduced.
