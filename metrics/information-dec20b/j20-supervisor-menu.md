# Which anonymous sensors determine a private representation cost?

Supervisor · 00:00 UTC review, 21 December 2026. Hand proof using the [independently checked anonymous threshold](j20-check-anonymous-rate.md) at `fc7693a09`. New fixed-menu criterion, independent review and priority open.

## Result

Fix a nonempty finite menu of known finite channels on the four even binary triples. Use independent product words with unknown rows $`p_i`$ as in the [sensor experiment](j20-value-sensor-support.md). In each fresh record choose **one** setting $W$, possibly from all earlier records. Apply it independently at every site and keep only its output histogram. The same row laws persist. No row indices, paired measurements or common clean words across records. Computation and real calibration constants are free.

Let $`R_n`$ be the least private fixed address length per site for simulating this known product at whole-word TV $1/8$. One hidden label selects an arbitrary visible quadratic Gibbs law in closure on the full binary cube, with unrestricted strengths and cross edges. No shared coins. The learner only estimates the price, with absolute accuracy $`\epsilon`$ and probability at least $2/3$ uniformly over the rows.

**Criterion.** Every sufficiently small fixed accuracy is attainable for all sufficiently large $n$ if and only if for each of the six letter pairs some **one** menu matrix has both corresponding coordinate vectors in its row space. Settings may differ between pairs.

* If covered, the logarithm to base $n$ of the required record count is $`\Theta(\epsilon^{-1/2})`$ as accuracy tightens, with $n$ sufficiently large depending on fixed $`\epsilon`$. This matches full anonymous histograms in order.
* If one pair is missing, deterministic arrays give identical transcripts for every adaptive policy at every budget, with limiting prices separated by a positive constant depending on the menu. Even stacking the matrices to full rank can fail. No fixed finite menu of binary channels works at all accuracies.

The criterion is invariant under invertible changes of output coordinates on the span and monotone under adding settings. Deterministic sensors that report two letters separately and merge the other two require all six settings. In contrast a full-rank **stack** suffices with persistent site labels, by estimating the output rows separately and left-inverting. This distinction concerns the ability to choose a new setting on a fresh word.

## Sufficiency by two-coordinate functions

Use nats temporarily. From [weighted faces](j20-depend-weighted-face.md), [the cost transfer](j20-coins-anonymous-rate.md) and [its check](j20-check-anonymous-rate.md),

```math
 R_n=\frac1{n\ln2}\sum_i h(p_i)+O(n^{-1/2}),\qquad
 h(p)=\min_{0\le u\le1,\ \sum u_j\le3}\sum_{p_j\gt 0}p_j\ln(1/u_j).
```

The error is uniform even at zero cells. Put $`f(t)=t\ln t`$ with $`f(0)=0`$. Define $`A(x)=0`$ for $`x\le1/3`$, and otherwise

```math
 A(x)=f(x)+f(1-x)+\ln3-(1-x)\ln2 .
```

For a pair sorted as $`x\ge y`$, put $`z=1-x-y`$. Use $`B(x,y)=0`$ when $`y\lt z`$, and otherwise

```math
 B(x,y)= f(y)+f(z)-2f((y+z)/2)-A(y).
```

Extend by symmetry. Then

```math
 h(p)=-\sum_j f(p_j)-\ln3 + \sum_j A(p_j)+\sum_{j\lt k} B(p_j,p_k). \qquad (1)
```

For positive entries, fill proportionally to the probabilities, capping coordinates at one and redistributing the remaining capacity proportionally. This satisfies the multiplier conditions. Without caps the first two terms suffice. Capping the largest $x$ adds $A(x)$. A second cap occurs precisely when the next largest $y$ is at least half of $1-x$. At most these two can cap strictly. The extra cost is $`f(y)+f(z)-2f((y+z)/2)`$. In this case the formula subtracts any singleton gain already counted at $y$. A pair with $`y\ge z`$ must contain the largest two entries since the other two sum to $z$. Equality contributes zero. Continuity extends the identity to ties and zero entries.

**Degree check.** Each term in (1) on its own simplex of two or three masses admits uniform degree $d$ error $`O(d^{-2})`$. Here is the detail needed to keep the anonymous exponent. In the relative interior each term is continuously differentiable and piecewise smooth. At a cap onset the split gain and its first derivative vanish. At $`x=y`$ in the double-cap region one can write $B$ symmetrically as
$`f(x)+f(y)+f(z)+\ln3-A(x)-A(y)`$. Each smooth piece along a mass transfer between two coordinates $a,b$ has absolute second derivative at most $`C(1/a+1/b)`$. Indeed each moving argument of $f$ is a sum of masses, possibly halved, containing one of the two moving coordinates. Fixed arguments contribute zero.

Integrate against the triangular second-difference kernel. For step $`v=s\sqrt{ab}`$ remaining on the simplex, the bound is at most $C$ times the second difference of $`f(a)+f(b)`$ along the transfer. Each one-sided remainder is at most $`v^2(1/a+1/b)`$ by $`\ln t\le t-1`$. Thus the edge modulus is at most $`2Cs^2`$. Boundary values follow by continuity. [Totik, Theorem 1.1, (1.9)](https://publicatio.bibl.u-szeged.hu/21009/1/apprall.pdf#page=4) applies on the triangle, and the interval case is the usual one-dimensional estimate. This repeats the [edge method](j20-synth-corner-degree.md) on observable terms, since approximating the whole function by an unrestricted polynomial would not establish the required decomposition.

A covered pair is linear in the categorical output law of its setting. Substitution keeps total degree at most $d$. For clarity, in the logarithm of the factorial generating function of the counts, the homogeneous degree $j$ part is
$`(-1)^{j-1}\sum_i (Wp_i\cdot t)^j/j`$. Ordinary centered joint cumulants through order $j$ give those coefficients by substituting $`\ln(1+t)`$ coordinatewise. For orders at least two, estimate a centered product using one common record and an independent subtraction record for each factor. Conditional expectation gives the centered moment. Products of moments use independent groups. Each difference is a sum of independent bounded centered terms, hence its $2j$-th moment is $`O_j(n^j)`$ by deleting index tuples with singletons. Hölder and division by $n$ give variance $`O_d(n^{d-2})`$ per fixed batch for any fixed polynomial with $`d\ge2`$, with constants also depending on the menu and polynomial. Order one uses sample means. With $`d=O(\epsilon^{-1/2})`$ sufficiently large, averaging batches gives the stated upper cost.

A full clean histogram can simulate each adaptive setting by independent categorical splits of the four counts. Thus the lower bound for full histograms applies, using [the degree lower bound](j20-synth-corner-degree.md) and the [anonymous lower bound](j20-check-anonymous-rate.md). This comparison permits arbitrary joint processing of all records.

## Necessity by a change of curvature

Suppose the first two coordinates $x,y$ are uncovered together. For each setting $W_j$ choose a kernel vector $v_j$ moving at least one of them. It has coordinate sum zero. Use the plane $`x+2y=1`$ and consider the line of points

```math
 p(u)=(1/3+u,\ 1/3-u/2,\ 1/6-u/4,\ 1/6-u/4).
```

At small $`u\gt0`$ only $x$ is strictly capped. Increasing $y$ at the expense of the third coordinate crosses the double-cap threshold. The extra term in (1) is zero on the left and on the right has second derivative $`1/y+1/z`$ at the join. Hence $h$ has a genuine second derivative jump there.

Form all subset translates by vectors $`t_jv_j`$ for small positive $t_j$. Orient each direction tangent to this plane to **decrease** $x$, possible because it moves the pair. Choose steps small enough to keep all entries positive near $u=0$. A nonempty sum using only tangent directions puts $p(0)$ at $`x\lt1/3`$ on the plane, hence $`y\gt1/3`$ and $`y+2x\lt1`$. There only $y$ caps strictly and $h$ is smooth. For sums using a transverse direction choose the steps generically so no such sum is tangent. Only finitely many proper linear equalities are excluded.

Now choose $u$ sufficiently small and positive. Tangent translates remain in the smooth region. The transverse translates stay off $`x+2y=1`$ and can avoid the other possible boundaries $`x=1/3`$, $`y=1/3`$ and $`2x+y=1`$ by excluding finitely many $u$, since each has nonzero slope on the base line. The last two coordinates remain near $1/6$ and cannot cap. Thus every **nonempty** translate has smooth cost in a neighborhood of this point.

In the alternating sum of the costs of all subset translates, only the empty subset has the jump. The sum cannot vanish throughout that neighborhood. Fix a nearby base point where it is nonzero. Use the even subsets as one array of rows, the odd subsets as the other. For any chosen setting, toggling its index pairs rows with identical output law. Therefore the histogram laws coincide, including conditional on every past adaptive transcript. Repeating whole arrays and padding identically preserves equality and gives a nonvanishing gap in $R_n$ by (1). The opposing success balls are disjoint for sufficiently small fixed accuracy.

## Exact hostile example

With the setting exposing $x,y$ deleted from the six deterministic menus, start at $`(84,60,28,28)/200`$. For the five pairs of indices $`(2,1),(1,3),(1,4),(2,3),(2,4)`$ independently choose whether to move $5/200$ from the first index to the second. Each direction is hidden by the setting which merges its two indices. Every nonempty subset has $`x+2y\lt1`$ and caps only $x$. All singleton contributions cancel. The two lists of sixteen rows have limiting absolute price gap

```math
 \frac{60\ln(60/58)+56\ln(56/58)}{3200\ln2}\gt0.
```

[Python](j20-supervisor-menu.py) exponentiates the costs to rational numbers. It checks (1) against direct capping on 5,456 grid rows and tests all 144 setting and permutation combinations. [Lean](j20-supervisor-menu.lean) checks finite cancellation, the tangent exit and the sign implication given strict convexity at trust zero. The smoothness argument, statistical bounds and general necessity are by hand. No simultaneous limit, efficient list construction or claim about an infinite sensor family.
