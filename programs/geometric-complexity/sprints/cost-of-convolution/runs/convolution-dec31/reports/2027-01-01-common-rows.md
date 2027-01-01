# What sharing rows across lines costs

**Supervisor candidate · 1 January 2027 · convolution-dec31.** The [opening decision](2027-01-01-013431-startup.md) asks whether short separate descriptions along lines must fit together cheaply on their plane. They need not. The proof counts the possible answers of a single common row system. It lets the designer relabel, change the hidden space, and replace both bodies. It gives a worst-case result over many targets. The correlation lower bound remains open.

## Finite tests on a plane

Fix integers $`k\ge2`$ and $`b\ge1`$. There are $k$ rational lines through zero, $`2^b-1`$ fixed tests per line and a common central test. A family of rational polygons with at most $k+4$ vertices realizes $`2^{kb}`$ different membership vectors on these points. The lines and tests do not depend on which polygon is chosen. The vertex and test coordinates need $`O(b+\log k)`$ bits each.

On each line the polygon cuts out one closed interval, costing two inequalities with a point as the negative body. For some members of the family, matching just the finite tests on one plane requires a total of

```math
 m=\Omega\left(\min\left\{(kb)^{1/3},\sqrt{k}\right\}\right) . \qquad (1)
```

This holds for either of the following common descriptions, with arbitrary real coefficients, free equations and both lists of inequalities charged.

* The normalized compactly supported Euler answer of one bounded closed and relatively open pair as in the [brief](../../../SPRINT.md). It need only give the specified zeros and ones at the test points. It may be wrong everywhere else.
* Membership in any nonempty polytope $P$ with $`P+Q=R`$, tested on an affine copy of this plane. Both image polytopes have lifts, possibly with unbounded fibers. Even $P$ need only match the observations.

Thus a single noncentral bit per line already gives $`\Omega(k^{1/3})`$. With $`b=\lceil\sqrt k\rceil`$ the bound reaches $`\Omega(\sqrt k)`$ for rational polygons, even with these finitely many observations. The [polygon upper bound of Black, Hertrich, Kober and Loho, v1, Theorem 1.3](https://arxiv.org/pdf/2610.15909v1#page=14) would match this last order on the full polygons. That upper comparison is an external preprint premise. The lower proof does not use it.

## One simultaneous incidence table

Take $N$ fixed probes $`z_j\in\mathbb R^d`$ and any affine placement in the visible space. The two lifts have a total of $m$ inequalities. Put **all** their slacks in a common vector $s$. On the affine solution space of the free equations, impose the additional equality that the difference of the two visible points equals the placement of $z$. Before imposing slack nonnegativity, the image in $(s,z)$ is an affine subspace. If empty, all incidences vanish. Otherwise write it as

```math
 E s=h+H z,\qquad s\in\mathbb R^m,\qquad
 E\text{ has }m+d\text{ rows after zero padding}. \qquad (2)
```

An affine subspace has codimension at most the dimension of the ambient space. This argument retains arbitrary affine constants, equations and kernels. A point in this image with nonnegative slacks has a feasible preimage because the slacks are the original inequality differences.

At every probe record whether any designated sublist $I$ of the $m$ slacks can vanish **together**, with all slacks nonnegative. Record all sublists, including the empty one. For fixed $j$ this is equivalent to $`h+Hz_j`$ lying in the cone of columns of $E$ outside $I$. A nonnegative combination of smallest support uses independent columns. A dependence could be oriented to have a positive entry and subtracted until some coefficient first vanishes, keeping all others nonnegative.

The signs, including zeros, of **all square minors** of

```math
 [\, E \mid h+H z_j\,]
```

determine the entire incidence list. For an independent subset, a nonsingular row minor witnesses independence, the next-order minors check consistency with the last column, and replacement minors give the signs of the unique coefficients by Cramer's rule. Empty support uses the zero test on the last column. This costs no genericity hypothesis and survives duplicated or always-tight rows.

There are $`p=(m+d)(m+d+1)`$ real entries in (2). Across all probes there are at most $`N2^{2m+d+1}`$ such polynomials, each of degree at most $m+1$ in those entries. Put $`s_0=\max\{p,N2^{2m+d+1}\}`$, padding with constants if needed. The [Alon–Scheinerman form of Warren's bound, Theorem 2](https://www.tau.ac.il/~nogaa/PDFS/warren4.pdf#page=3) gives at most $`(8e(m+1)s_0/p)^p`$ sign vectors. Its hypotheses allow zeros, degree at most $m+1$ and $`s_0\ge p`$. Include the empty affine case separately. A smaller description can be padded by constant positive slacks. The log base two of the number of possible joint tables is therefore

```math
 O\big((m+d)^2(m+d+\log(2N))\big). \qquad (3)
```

In particular, a permutation of rows does not buy a new free parameter. Every ordered choice was already allowed in (2). This estimate concerns how many different tables the presentations can realize. Each table may still have exponentially many entries.

## Reading the answer without a separate list of faces

For the Euler model, specify the subset of negative rows to make strict and one parity bit, costing at most $m+1$ bits. Apply inclusion–exclusion on those rows in each closed fiber. Each intersection is compact convex or empty. Its Euler characteristic is its incidence bit. This is exactly the [reviewed identity](../tickets/cv-check/review.md), including on incorrect presentations. Hidden cubes change the parity, and repeated labels can change the table. Both choices are covered.

For the virtual model, mark the negative rows, and restrict the table to their sublists. Write $`\mathcal H_j`$ for the sublists present at probe $j$. Use one extra bit to indicate if the entire answer vector is zero. Otherwise

```math
 z_j\text{ maps into }P
 \quad\Longleftrightarrow\quad
 \mathcal H_i\subseteq\mathcal H_j\quad\text{for every probe }i. \qquad (4)
```

Indeed, for a positive probe with image $x$, all negative lift points fit, since $`x+Q\subseteq R`$. Hence all feasible sublists appear. Conversely take a probe whose list includes that of one positive probe. Each vertex $q$ of $Q$ is exposed, so its preimage in the negative lift is a nonempty exposed face. The inequalities tight throughout that face specify it. To see this, average a witness strict on each remaining row, obtaining one point strict on all of them. From any other feasible point with the specified equalities the segment to that average extends slightly beyond it inside the lift. The face property puts the other point in the face. This covers a whole-lift face, lineality and a point image. Thus the list forces $`x+q\in R`$ for every vertex. Convexity gives $`x+Q\subseteq R`$. Support additivity for $`R=P+Q`$ and separation give $`x\in P`$. This last implication uses the sum hypothesis. It fails for arbitrary proposed pairs.

Consequently (3) also bounds the logarithm of the number of distinct answers, absorbing the extra bits. There was no charge for specifying an exponentially long unknown family of feasible negative sublists. The positive sample in (4) removes that need.

## Witnesses and scale

Set $`L=2^b`$, $`\delta=1/(4k^2L)`$, $`p_i=(i,i^2)`$ for $`1\le i\le k`$. Independently choose $`h_i\in\{0,\ldots,L-1\}`$. Take the hull of the square $`[-1/4,1/4]^2`$ and the $k$ points $`a_i=(1+h_i\delta)p_i`$. Probe zero and

```math
 (1+(j+1/2)\delta)p_i,\qquad 0\le j\le L-2 .
```

The form $`\ell_i(x,y)=2ix-y`$ takes value $`i^2-(r-i)^2`$ at $`p_r`$. All other enlarged points give less than $`i^2`$, since $`(1+1/(4k^2))(i^2-1)\lt i^2`$. The square gives at most $`i/2+1/4\lt i^2`$. Thus $`a_i`$ is exposed and the test on its ray is positive exactly for $`j\lt h_i`$. The positive cases lie on the segment from zero. The others violate its supporting inequality. These observations yield $`L^k`$ distinct vectors.

They also tolerate perturbing each noncentral probe in sup norm by less than $`\delta/10`$. A positive point uses weight at least $`\delta/(2(1+1/(4k^2)))`$ on the central square. A negative point exceeds the support by at least $`i^2\delta/2`$, whereas the perturbation changes the form by less than $`(2i+1)\delta/10`$. For counting, fix the same probes for all targets.

In (3) take $d=2$ and $`N=1+k(L-1)`$. To cover the family requires $`kb\le O((m+2)^2(m+2+b+\log k))`$. If $`b\le\sqrt k`$, then both $b$ and $`\log k`$ are $`O((kb)^{1/3})`$. Otherwise $`\log k=O(b)`$. Substitution in the two cases proves (1). By taking a sufficiently small absolute constant in the lower threshold the number of cheaper vectors is at most $`2^{kb/2}`$ for large $k$.

## What changes for binary targets

With $`N=2^d`$ fixed cube probes and $`m\ge d`$, (3) gives at most $`2^{O(m^3)}`$ distinct binary traces. Hence, for all but an exponentially small fraction of the $`2^{2^d}`$ subsets of the cube, even matching membership on the cube requires $`\Omega(2^{d/3})`$ total rows in either model. Indeed choose $`m=\lfloor c2^{d/3}\rfloor`$ for a sufficiently small positive absolute $c$. At most $`2^{2^d/2}`$ traces fit, and each nonempty subset is its hull's trace by extremality of cube points. The same lower bound holds for the exact hulls.

[Hrubeš and Talebanfard, journal version, Theorems 5.1 and 5.7](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=10) use sign counts for **ordinary** separation. [Black et al., v1, Theorem 3.1 and Section 4.2](https://arxiv.org/pdf/2610.15909v1#page=9) give a polynomial exponent in their virtual counting theorem and use algebraic independence for the polygon lower bound. The argument here gives an explicit cubic exponent for virtual traces and also covers finite Euler answers. Compare the [earlier positive-lift parameter count](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/lift.md). The [reindexing rule in Lafforgue v4, Proposition 1.6(ii)](https://arxiv.org/pdf/1404.6416v4#page=6) motivated asking for common labels. No representation-theoretic theorem is used. Priority remains open.

**Failure test for the actual goal.** The square itself handles any number of concurrent lines with four inequalities and a point. Adding a common summand or relabeling either list does not invalidate (3). A large ordinary cost, a large face list, or many probes on a single target does not imply many answer vectors across targets. The odd-component example therefore presents no contradiction. For the fixed correlation family, merely varying an affine placement of $N$ tests in a plane gives only $3D$ real placement parameters. No sufficiently rich family of forced patterns at controlled cost is known here. The [reviewed floor](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) stays unchanged.

## Verification

This is a supervisor hand proof using the sign theorem. It has no independent verdict. [Anchor.lean](Anchor.lean) checks the greatest-row implication (4) from the three indicated geometric premises and a positive sample. Lean 4.19.0 reports no axioms. Linear geometry, the sign bound and the asymptotics remain outside that file. [Exact controls](ray_controls.py) tested 64, 256 and 512 distinct vectors on 6, 12 and 21 noncentral probes respectively. These check witness and margin arithmetic only.

```sh
p=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$p/ray_controls.py"
(cd lean && ~/.elan/bin/lean "../$p/Anchor.lean")
```
