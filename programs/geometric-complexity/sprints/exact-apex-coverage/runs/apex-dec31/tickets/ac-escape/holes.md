# When do restricted contacts force full coverage?

**A boundary for the test, conditional on passing it.** At fixed dimension, the exact missing hypothesis for prescribed contact tests alone is density of their rays in each open wall. With a gate budget there is a quantitative version. A graph cannot squeeze a failure into an arbitrarily small gap for its size, and an untested box can be made silent with overhead linear in the cost of a passing graph and the box description. This result concerns the cost of *failing while passing the tests*. It gives no estimate of the cost of passing an arbitrary test family in the first place.

## Quantifiers

Use the [sprint model](../../../../SPRINT.md) with no output. Fix $`k\ge2`$ and $`d=k(k+1)/2`$. Identify the open wall for $x$ with

```math
 Y_x=\{y:(p(x)-p(z))^\top y\gt0\ \text{for all } z\ne x\},
 \qquad a=p(x)^\top y .
```

Take arbitrary sets $`T_x\subseteq Y_x`$ fixed before the graph. Passing requires a nonpoint exposed face at some physical maximum at **every graph-generic point** of each $`T_x`$. The tests can be thin. Passing makes no further demand about particular gates, local formulas, incidences off the tests or counts of breaks. Only rays matter by positive homogeneity, so include all positive multiples.

Normalize by $`\|y\|_\infty=1`$. Within one open facet $`\sigma y_i=1`$, $`|y_j|\lt1`$ for $`j\ne i`$ and $`\sigma\in\{-1,1\}`$, use open boxes of radius $r$ in the remaining coordinates in the infinity norm. Let $`\rho`$ be the supremum of such radii over boxes in a single $`Y_x`$ disjoint from $`T_x`$, or zero if there are none. Set $`b=\log_2(1/\rho)`$, with $`b=\infty`$ at zero. The seams between facets have empty interior on every open wall. Hence $`\rho=0`$ means exactly that every $`T_x`$ is dense in $`Y_x`$.

Write $A$ for the least graph cost passing the tests and $F$ for the least cost passing them but missing a generic open-wall point somewhere. Use infinity for an empty class. Assume $`A\lt\infty`$. Then

* If $`b=\infty`$, then $`F=\infty`$.
* For $`b\lt\infty`$, the following bounds hold with absolute implied constant.

```math
 \max\left\{A,\frac{b-\log_2(2d)}{d}-1-\log_2 d\right\}
 \ \le\ F\ \le\ 6A+O\bigl(d(1+b)\bigr). \qquad (1)
```

In particular, given polynomial passing cost, every polynomial-size passing family has full coverage for all sufficiently large sizes if and only if $b$ eventually exceeds every polynomial. In the converse direction a polynomial bound on $b$ along just an infinite subsequence suffices for polynomial cost and failure along that subsequence. Graph choices are nonuniform. No uniform selection of tests, boxes or graphs is assumed.

## Closed contacts and the size of a miss

For a fixed graph the union of the contact sets of all physical maxima is closed. Each set is a finite union, over distinct pairs of vertices, of closed cones where both maximize. In each open wall the graph excludes only a finite union of proper hyperplanes from genericity. If the tested rays are dense then the generic tested rays remain dense, so closedness proves the first claim. In particular full coverage always gives actual contact at **all** open-wall prices, even nongeneric ones.

Consider a graph of size $s$ passing the tests but failing coverage. Some wall has an open patch of noncontact. Choose an open normalization facet meeting this patch. Cut the facet using the base comparisons with $x$ and every nonidentical equality of two vertices of a single wire restricted to this wall. Omit identically zero forms. A full-dimensional open cell meeting the patch is entirely generic, entirely without contact and thus entirely untested. In fact the weak order at every wire is fixed throughout the cell, including all persistent ties. This uses every wire, with no bound on the number of cells.

Every vertex coefficient is integral between zero and $`2^s`$ by induction on physical gates. A difference $`(\alpha,\beta)`$ restricts to the form with coefficients $`\beta+\alpha p(x)`$, so the facet cell has strict affine inequalities of integral coefficient magnitude at most $`H=2^{s+1}`$, including constants and the facet boundary conditions.

The closure is a bounded full-dimensional polytope in $`d-1`$ coordinates. At any vertex, $`d-1`$ linearly independent tight rows give a common denominator at most $`(dH)^{d-1}`$ by determinant expansion. Among any $d$ affinely independent vertices each defining inequality is strict at least once. The barycenter therefore has slack at least $`1/(d(dH)^{d-1})`$ for every inequality. Perturbing by radius $r$ changes each form by at most $`dHr`$. Thus

```math
 \rho\ \ge\ \frac{1}{2d(dH)^d}.
```

This proves the left side of (1) without a count of regions or a bound on extraneous breaks.

## Silencing an untested cone in one graph

Suppose $`\rho\gt0`$. Start with a graph of cost $`s=A`$. If it is already incomplete, $`F=A`$ and there is nothing to change. Otherwise it has actual contacts everywhere by closedness. This case split is essential for arbitrary thin tests. Genericity of a new graph need not imply genericity of the old one at a tested price.

Take an untested box of radius $`r\gt\rho/2`$ in a single facet of $`Y_x`$. Inside it is a smaller box with center coordinates $`z_j/N`$ and radius $`1/N`$, where $N$ is a power of two with $`2/r\le N\lt4/r`$ and $`|z_j|\le N`$. Indeed the rounding displacement is at most $`1/(2N)`$ per coordinate. With $`w=\sigma y_i`$, use the nonnegative homogeneous function

```math
 h(y)=\left(\min\left(\{w\}\cup
 \{w\pm(Ny_j-z_j w):j\ne i\}\right)\right)^+ .
```

Its positive set is the open cone over the smaller box, disjoint from **all** test directions. The sets $`Y_x`$ for different labels are disjoint. Represent $h$ as a pair difference of $y$-only supports with $`O(d(1+b))`$ physical gates, using the [pair convention](chambers.md#slopes-on-one-wall), binary integer scaling and the raw inputs alone.

Use the same shear for all wires,

```math
 B=2^s,\qquad M=2^{s+2},\qquad
 D(a,y)=(a+M h(y),y).
```

For each old support $U$ keep a physical pair $`(U',V)`$ satisfying $`U'=U\circ D+V`$, where $V$ uses only $y$. The new height input uses the two components of $`M h`$, adding $a$ to the first. Other inputs use zero as the second component. At additions sum componentwise. An old maximum on pairs $`(U'_1,V_1),(U'_2,V_2)`$ becomes

```math
 \bigl(\max(U'_1+V_2,U'_2+V_1),\ V_1+V_2\bigr).
```

The displayed equality of functions follows by induction. There is one new maximum per old maximum, with all further maxima confined to the $y$-only part. No old graph is left running in parallel. Pay at most four gates per old gate, $`2(s+2)`$ doublings for the two scaled components and one addition for the height input, besides the cost of $h$. Sharing and discarded wires are retained.

At any **new** generic wall point, every $y$-only support exposes a point and is locally linear. Thus $`h(y)=c^\top y`$ locally for an integral vector $c$. Where $`h=0`$ this vector vanishes by nonnegativity. Where $`h\gt0`$ it is nonzero. For the local linear map $D$ the exposed face of $`U'`$ is the transpose image of the exposed face of $U$ at the sheared price, translated by the slope of $V$. Indeed directional derivatives in all directions are the support functions of these faces, by the finite maximum formula.

Outside the positive cone each old maximum therefore has exactly its old face up to translation, including all simultaneous witnesses. Inside the cone suppose an old face has two distinct vertices with difference $`(\alpha,\beta)`$. The transpose shear preserves distinctness and extremality since it is invertible. At the new maximum their difference projects on the wall to

```math
 \beta+\alpha\bigl(p(x)+Mc\bigr).
```

This vector cannot vanish. For $`\alpha=0`$ use $`\beta\ne0`$. Otherwise at an index with $`c_j\ne0`$ the second term has magnitude at least $`M-1\gt B`$, whereas $`|\beta_j|\le B`$. A nonpoint maximizing face here would violate new genericity. Hence no maximum supplies contact inside the cone at a generic point. Such points are relatively open dense there. All tests pass outside and the right side of (1) follows.

## Interpretation and controls

The [dominance example](chambers.md) proves a small $A$ independently for specific test families. Equation (1) gives no such conclusion for arbitrary restrictions. A lower-bound proof can use a necessary test without that test being sufficient. To exclude every polynomial that way still requires a superpolynomial cost of **passing** it, irrespective of how expensive it is to fail elsewhere.

For example suppose only contacts with margin at least $`\epsilon\|y\|_\infty`$ are tested, where $`0\lt\epsilon\lt1/4`$. In the facet $`b_{12}=1`$, take $`u_1=u_2=-1/2+\epsilon/4`$, all other singleton prices $`-3/4`$ and the remaining pairs zero. The strict wall with just the first two bits set has margin $`\epsilon/2`$ over the empty label. Every base difference changes by at most $`\epsilon/8`$ on the box of radius $`\epsilon/(8d)`$. The box stays in that facet and wall and avoids the tests. Hence $`b\le\log_2(8d/\epsilon)`$. The failure overhead can be polynomial even for exponentially small positive cutoffs. This is conditional on passing cost. An approximation of support values does not by itself give the tested exact contacts.

On any open miss the sum $P$ of all physical maxima exposes a point at a generic price, ruling out $`P+C=Q+K`$ there exactly as in the [subtraction check](chambers.md#other-controls). The same shifted tent padding may be adjoined without filling the miss. An auxiliary graph missing all generic walls of weight at least two cannot repair the displayed two-bit hole when that hole is erased. No claim is made that a shear preserves designated scalar outputs or their error. The argument uses only wall contacts and the original physical costs.

The determinant estimate is elementary rational polytope geometry. Compare Schrijver, *Theory of Linear and Integer Programming* (1986), Theorem 10.2 on vertex and facet complexity, also [stated in the Berlin notes](https://sites.math.washington.edu/~thomas/teaching/m583_s2008_web/berlinnotes.pdf#page=24). The upper bound needs the extra check on the physical maxima of the transformed graph. The signed support representation and literature limitations are given in [the companion proof](chambers.md#scope-and-attribution). Both inequalities are author deductions. Priority and independent review remain open.
