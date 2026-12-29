# Approximation with arbitrary functions of shared linear measurements

**Candidate extending the [exact measurement argument](https://github.com/amcnamara/research-complexity/blob/6398d231dad91e6669246507f8e01151770ee2cc/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-190616-shared-prices.md).** Even without continuity of the edge prices, approximate support values on a real box force nearly full measurement rank in a polynomial-size list of matching graphs with polynomially many vertices. With rational measurements and the width bound encoded in polynomially many bits, sufficiently fine rational queries of polynomial bit length already suffice. The test applies after adding any common summand, with precision depending on its projected width.

The obstacle to applying an exact tie argument is that two nearly winning matchings can receive unrelated nonlinear bonuses at nearby probes. We arrange for **exactly equal measurements** by shifting each probe tangentially. The shifts differ from graph to graph. Counting a finite set of center labels makes enough probes meet on a common fiber without postulating any regularity of the winning regions.

## Claim and resources

Use the [chain slice](slices.md#two-ways-to-expose-independent-segments) with $g\ge1$ blocks, $k\ge3$ odd, $r=gk$ independently priced third own exits and $n=r-g$. Put $P$ for the price insertion, $\theta$ for the fixed score and $K$ for the mixed hull. Take any nonempty compact convex $Q$. Take an integer $H$ at least one plus the largest coordinate width of $`P^\top Q`$. Define positive integers

```math
R=16rg(g+1),\quad J=3ngR,\quad A=256Rn^2 HJ,\quad
C=512n^3RHA,\quad D=16nC.
\qquad (1)
```

Here $R$ denotes a tolerance parameter. Require absolute error at most $1/8$ throughout the real box $`\|p\|_\infty\le3D`$ for

```math
T(p)=h_K(D\theta+Pp)+h_Q(D\theta+Pp).
```

Equivalently rescale inputs, outputs and the representation by $D$ for error $1/(8D)$ at unit scale. This is inverse polynomial in $r,H$. No relative-error statement is assumed.

Allow $L$ alternatives with at most $V$ vertices each, arbitrary graph redesign, shared auxiliaries and the fixed coverage rules of [the affine test](prices.md#witness-quantifiers-and-cost). Each graph $a$ has its own linear measurement $`T_a`$ of rank at most $h$, with row space $`U_a`$. Its score on a feasible matching $M$ is

```math
F_{a,M}(p)=
\left(c_a+\sum_{v\text{ covered by }M}d_{a,v}\right)\cdot p
+\psi_a(T_a p)+\sum_{e\in M}\phi_{a,e}(T_a p).
\qquad (2)
```

Take $`G(p)=\max_{a,M}F_{a,M}(p)`$. All data are fixed before $p$ varies. Allow arbitrary real terminal vectors and arbitrary finite real functions including constants. No randomness, restriction on the number of parallel edges, or charge for nonlinear work beyond the rank. The edge functions are additive over a matching on each measurement fiber. The rank includes any direct linear edge prices left after subtracting vertex prices. There is no charge on $Q$ apart from the scale in (1).

For $`t=g-\lceil\log_2 L\rceil\ge1`$ the necessary inequality is

```math
2^{(k-1)t}
\ \le\ L\binom gt(2V+1)^{2t}\,2^{h+t}
\sum_{j=0}^{t}\binom{2kt}{j}.
\qquad (3)
```

In particular on odd squares $k=g$ and polynomial $L,V$, some graph needs $`h\ge r-O(\sqrt r\log r)`$ independent measurements. For fixed $\delta\gt0$, $`V\le r^c`$ and $`h\le(1-\delta)r`$, choosing $k$ odd near a sufficiently large constant times $\log r$ forces $`\log_2 L=\Omega_\delta(r/\log r)`$ with constants also depending on $c$. Indeed the binomial sum is at most $`(2ek)^t`$ by expanding $`(1+1/(2k))^{2kt}`$. Taking logs and using $`\binom gt\le2^g`$ gives

```math
r-h\le (k+1)\log_2 L+k+g\big(3+2\log_2(2V+1)+\log_2(2ek)\big).
```

If $t\lt1$, the list already has more than $`2^{g-1}`$ members. For arbitrary larger budgets leave fewer than $k$ unused thirds and apply the bound to the active multiple, losing at most $k-1$ in the rank comparison.

## Which blocks can be read on a fiber?

Fix a tuple of the $`2^{k-1}`$ possible masks per block. Use the pins $b$ of [the slice calculation](slices.md#which-tied-directions-can-be-requested). Choose a pivot on each mask, with unit coordinate vector $`e_i`$ in the full price space for the pivot of block $i$. Let $B$ have as its $n$ columns the vectors $`e_{ij}-m_{ij}e_i`$ at the nonpivots. The range of $B$ is tangent to all mask ties and $`\|Bx\|_1\le2\|x\|_1`$. Suppress the graph index and put $`U=U_a`$.

Form all sums $b'$ of at most two signed vertex vectors, including zero. Call block $i$ **hit** by this graph for the whole tuple if for some such $b'$ and $u\in U$,

```math
|e_i\cdot(b'+u)|\gt R\,\|B^\top(b'+u)\|_1.
\qquad (4)
```

The error on the right is global, even when the pivot is local. Let $`q_a`$ count the hits. On a missed block the reversed weak inequality holds for **every** $b',u$. Taking $b'=0$ makes $`B^\top u\mapsto e_i\cdot u`$ a well-defined linear functional on $`B^\top U`$ of one-norm operator bound $R$. By linear extension with the same norm there exists $`w_{a,i}\in\mathbb R^n`$ with $`\|w_{a,i}\|_\infty\le R`$ and

```math
z_i=e_i-Bw_{a,i}\in U^\perp.
\qquad (5)
```

Equivalently, $`T_a e_i`$ belongs to $`T_a B[-R,R]^n`$ by separation, since the support inequalities in both signs are exactly the bound for $b'=0$. Set $`w_{a,i}=0`$ for hits.

Let $\Pi$ be orthogonal projection onto $`(B^\top U)^\perp`$ in the $n$ tangent coordinates and let $`y_j=B\Pi f_j/n`$ for their unit vectors $`f_j`$. Then $`T_a y_j=0`$, each $`\|\Pi f_j/n\|_1\le1`$, and these directions are tangent. For any endpoint sum $b'$ on a miss,

```math
|b'\cdot z_i|\le2R\|\Pi B^\top b'\|_1
=2Rn\sum_{j=1}^n |b'\cdot y_j|.
\qquad (6)
```

In fact add $u\in U$ chosen so $`B^\top(b'+u)=\Pi B^\top b'`$. This does not change the left side. Use the miss bound for its pivot term and (5) for its correction term. The final equality uses symmetry of $\Pi$. No inverse singular value appears.

## Enough centers survive translation

Choose a point of $Q$ and subtract its affine score from $T$ and every alternative. The remaining added function $q$ is convex and Lipschitz with constant $H$ in one-norm, and the full target is also Lipschitz with constant $H$ as in [the affine proof](prices.md#finite-integer-test-with-errors-independent-of-graph-size). For a direction $v$ write $`\Delta_v q(x)=q(x+v)+q(x-v)-2q(x)`$.

Use a finite multiset. A label comprises an integer vector $`j\in\{0,\ldots,2C-1\}^n`$ and one integer $`\lambda_{a,i}\in\{1,\ldots,16g\}`$ for each graph and block. Let $x$ be the representative in $`[-C,C)^n`$ of

```math
j+\sum_{a,i}\lambda_{a,i}w_{a,i}\pmod {2C}.
```

Retain a label if $`x\in[-C+gR,C-gR)^n`$ and at $`p_0=Db+Bx`$ it satisfies

```math
\sum_{j'=1}^n\Delta_{ABf_{j'}}q(p_0)\le\zeta A,
\qquad \zeta=\frac{1}{32Rn^2}.
\qquad (7)
```

At least $3/4$ of the labels remain. Fix the $\lambda$ entries. The $x$ values form a Cartesian product of shifted unit meshes, so the boundary loss is at most $`ngR/C\le1/8`$. On a coordinate line the sum of second differences with step $A$ cancels except for $A$ first differences at each end, each of absolute value at most $2HA$. The average over the $2C$ points is at most $`2HA^2/C`$. All differences are nonnegative by convexity. Summing the estimates and dividing by $\zeta A$ gives a failure fraction at most $`64n^3RHA/C=1/8`$.

For each retained label and each sign word $\sigma$ assign the probe $`p_0+\sum_i\sigma_i e_i`$ to any winning graph $a$. Record the graph, its hit signs, and the label with just its own **miss** coefficients incremented by $`\sigma_i`$. All other entries, including $j$, stay fixed. The translated label represents

```math
x'=x+\sum_{i\text{ missed}}\sigma_i w_{a,i}
```

exactly, since the boundary test excludes wrap. Given the record, put

```math
c=Db+Bx'+\sum_{i\text{ hit}}\sigma_i e_i.
```

The original probe is $`c+\sum_{i\text{ missed}}\sigma_i z_i`$ and so is on the same measurement fiber as $c$. Distinct preimages must have different miss signs, since the complete signs recover the original label. All displacements from $`p_0`$ to $c$, and from $c$ to the probe, have one-norm at most $`2ngR+g\le J`$.

All points used below, including doubled probe steps, midpoints, and steps $`Ay_j`$ from $c$, are within distance less than $D$ in infinity norm of $Db$. The bound $`2nC+3J+2A\lt D`$ suffices. Thus the hinge expression applies and every point lies in the required box.

## A record cannot have two preimages

Suppose two distinct sign words give one record. All scores of this graph are affine along $`c+\ker T_a`$. On that fiber, let $`v_1,v_2`$ be the direct coefficients from (2) of the two winning matchings. Their probes differ on $d\ge1$ missed blocks. Along $`z_i`$ only the hinge argument in block $i$ changes, by one. Thus the true sum of endpoint values minus twice the midpoint value is at least $d$. The hinge expression supplies $d$, the affine term cancels, and $q$ is convex. The same midpoint comparison as [equation (6)](prices.md#finite-integer-test-with-errors-independent-of-graph-size) gives

```math
\sum_{i:\sigma_i\ne\tau_i}\sigma_i z_i\cdot(v_1-v_2)
\ge d-4/8\ge d/2.
```

For some differing miss, $`|z_i\cdot(v_1-v_2)|\ge1/2`$. Decompose the difference into endpoint sums $`b'_l`$ over alternating components. By (6),

```math
\sum_{j,l}|b'_l\cdot y_j|\ge\frac{1}{4Rn}.
\qquad (8)
```

For each $j$ independently, switch components of the two matchings to align their differences with $`y_j`$. The combined nonlinear contribution at $`c+Ay_j,c-Ay_j`$ is the same as at $c$ before the switches. All these points have **identical measurements** and the matching pair keeps every edge with its multiplicity. The center scores of the original winners are each at least $`T(c)-4HJ-3/8`$ by extrapolating to twice their own step on the same fiber. Comparing against $G$ at both neighbors as in [equations (8) and (9)](prices.md#finite-integer-test-with-errors-independent-of-graph-size) gives

```math
A\sum_l |b'_l\cdot y_j|\le\Delta_{Ay_j}q(c)+8HJ+1.
```

Here $`\Delta_{Ay_j}`$ of the original slice is zero because the direction is tangent. Use the **first preimage's** retained center in (7). Convexity makes $`v\mapsto\Delta_v q(p_0)`$ convex, even and zero at the origin. Since $`y_j`$ is a combination of the columns of $B$ with sum of absolute coefficients at most one, its second difference with step $A$ at $`p_0`$ is at most $\zeta A$. Moving to $c$ costs at most $4HJ$. Summation gives

```math
A\sum_{j,l}|b'_l\cdot y_j|
\le n(\zeta A+13HJ)=\frac{21A}{256Rn}\lt\frac{A}{4Rn},
```

contradicting (8). No comparison at two different measurements used any regularity of the edge functions.

For a fixed graph the range of translated labels grows by a factor at most $`(1+2/(16g))^g\le8/7`$ because only its own coefficients change. Count records and cancel the common number of original labels. This gives

```math
\tfrac34\,2^g\le\tfrac87\sum_a 2^{q_a}.
```

Some graph therefore hits at least $`t=g-\lceil\log_2 L\rceil`$ blocks. Otherwise the sum would be at most $`L2^{t-1}\le2^{g-1}`$.

## Recovering the masks despite error

Choose a graph, $t$ hits and one endpoint sum witnessing (4) for each hit. Restrict to those $t$ blocks. The witnesses lie in a **fixed** linear space $W$ of dimension at most $h+t$, the projected measurement space plus the span of the chosen endpoint sums. Normalize each witness by its own signed pivot, making that coordinate one. Every coordinate of each normalized witness differs from the corresponding mask entry times that block's pivot by at most $1/R$. This follows from the full residual in (4), including on blocks other than the witness's own. The other pivots need not be bounded.

Combine the $t$ witnesses with integer coefficients in $`\{1,\ldots,t+1\}`$ so every resulting pivot $`\beta_i`$ has magnitude at least $1/2$. Indeed after fixing the other coefficients, at most one value of its own coefficient gives a pivot strictly inside $(-1/2,1/2)$. The union bound leaves a choice. The resulting vector in $W$ differs from the concatenation of $`\beta_i m_i`$ by at most $t(t+1)/R$ in each coordinate.

Write $d=\dim W$. Choose $d$ coordinate functionals on $W$ of maximum absolute determinant in a fixed basis. Every coordinate is a combination of these with coefficients bounded by one in absolute value, by replacing a row in that determinant. This is the [barycentric spanner argument of Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4). The choice depends on $W$ alone, with arbitrary fixed tie breaking.

Record the $d$ mask bits there. Feeding their ideal values (zero or the corresponding $`\beta_i`$) into the fixed reconstruction makes each output a linear form in the $t$ scalars. Each output differs from its ideal value by at most

```math
(d+1)t(t+1)/R\le 1/8,
```

using $d\le r$ and (1). Thus a strict threshold at absolute value $1/4$ recovers every mask entry. At most $2kt$ affine hyperplanes in $t$ variables determine this pattern. The number of open regions is at most $`\sum_{j=0}^t\binom{2kt}{j}`$, since each new hyperplane can split at most as many regions as the prior arrangement induces on it, giving Pascal's recurrence. No genericity is needed. Compare [Stanley, Lecture 2, Proposition 2.4](https://sites.math.duke.edu/~ezra/PCMI2004/stanley.jcp.pdf#page=23).

There are $L$ graph choices, $\binom gt$ block choices, at most $`(2V+1)^{2t}`$ endpoint lists and at most $`2^{h+t}`$ recorded bit strings. The other $g-t$ masks are free. Every mask tuple gives such a description. Comparing with $`2^{(k-1)g}`$ tuples proves (3). The estimate does not involve the condition number of any coordinate restriction.

## Precision, preprocessing and limits

**Rational measurements.** Let each matrix $`T_a`$ have rational entries whose numerators and positive denominators have magnitude at most $`2^b`$. In this paragraph use $b$ for bit size. With

```math
\Lambda=r!\,(r\,2^{2rb+2})^r,
```

it suffices to require the error guarantee on box points with a common denominator at most $`n\Lambda^{L(g+1)}`$. This conclusion allows arbitrary functions at those measurements. To see the size bound, clear denominators separately on each measurement row by their product. The entries of $`T_a B`$ now have magnitude at most $`2^{rb+1}`$. Take a vertex of the nonempty bounded system $`T_a B w=T_a e_i`$, $`\|w\|_\infty\le R`$ for each correction. Its common denominator is bounded by $\Lambda$ by the determinant formula, with unit rows for the box constraints. For $\Pi$, use independent integer rows $S$ of the cleared $`T_a B`$. Then $`\Pi=I-S^\top(SS^\top)^{-1}S`$ or $I$ for no rows. Each Gram entry is bounded by $`r\,2^{2rb+2}`$, hence its determinant by $\Lambda$. For fixed masks the product of these denominators over at most $Lg$ corrections and $L$ projections, times $n$, covers every tested price. Midpoints average opposite unit signs or equal signs, so no extra factor two is needed. The labels, shifts, wrap, pins and doubling add no other denominator.

For polynomial $L,b$ and polynomial-bit $H$ this is a polynomial **bit length**, possibly an enormous grid. It is a bound on rational input directions. Without homogeneity of the proposed representation one cannot multiply an input by its denominator and presume its value scales. With unrestricted real measurements any **predetermined finite** price set alone fails as a test. A single linear measurement separates its distinct points outside finitely many proper hyperplanes. An arbitrary scalar offset function can then tabulate the answers. In the real-box proof the finite labels depend on the measurement maps.

**Scope of reuse.** If a circuit supplies prices by signed affine gates and $s$ binary maxima, rewrite each maximum as one input plus the positive part of the input difference. In topological order the nonlinear part depends on at most $s$ linear measurements of $p$, since each difference needs at most one new linear form in addition to earlier nonlinear values and constants. If the direct affine edge slopes after removal of vertex prices have rank $`h_0`$ per graph, (2) allows $`h\le h_0+s`$ even with shared gates. Thus the sum $`h_0+s`$ obeys the near-full rank lower bound on the indicated squares. The numerator approximation must still have the outer maximum form. The graph and final maximum are outside the count $s$.

This strengthens the supervisor's [affine bound](https://github.com/amcnamara/research-complexity/blob/e0f525851b3d3e122363a452c917007d5ad25067/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-185116-edge-prices.md) and [nonlinear argument](https://github.com/amcnamara/research-complexity/blob/6398d231dad91e6669246507f8e01151770ee2cc/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-190616-shared-prices.md) in the error and regularity hypotheses on the chain test. Their counting target motivated (3). The slices, floor versus ceiling, width and arrangement factors differ. This is a deduction with no review verdict. Full residual rank has linear cost in the number of prices, and the [edge-priced control](slices.md#controls-on-exactly-these-prices) escapes the obstruction. Granting arbitrary functions of all the prices would even allow the entire target as an offset. No transfer to arbitrary lifts or algorithms follows.
