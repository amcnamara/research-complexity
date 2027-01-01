# Chart size and overlap depth on a cross-polytope

**Decision on [transfer](../../../../../../OBLIGATIONS.md).** The proposed tradeoff holds for the successive endpoint triangulations. If their signed simplex count $T$ has $`\log T=O(d)`$, then the longest chain of overlapping interiors has length $`H=\Omega(\sqrt d)`$. This is a restricted author result. Successive overlaps may use different rays. The definition imposes no common ray for the chain.

## Statement and scope

Put $`D=d+1`$, $`P=\mathrm{conv}\{\pm e_i:1\le i\le D\}`$ and use natural logarithms. Work on signed rays, identifying positive multiples only. For each chart and each side, count a maximal simplex if it has a selected vertex of nonzero height on that side. Use its whole closed cone, including the part beyond the compact patch. Count occurrences, even if another chart uses the same cone. This is $T$ from [the published chart audit](../cv-invert/contact.md) at `8f37899088ab874d4bb24a32b3b6178bb14f7df0`.

Let $H$ count cones in a longest chain in strictly increasing chart order with **consecutive** interiors overlapping on an open set of signed rays. For $`4\le K\le\sqrt d`$ set

```math
U_d=\frac{(d+1)^{(d+1)/2}}{d!},\qquad
A=2d(1+1/d)^{d+1}
  \left(\frac{K+1}{K-1-1/d}\right)^{d-1}.
```

For every admissible order, choice of sections, patches, adapted triangulations and polyhedral regularizing ball,

```math
D\,2^d\ \le\ T K^d U_d(1+A)^{H-1}. \qquad (1)
```

For the usual centered ball the left side can be doubled. The following explicit version of the requested inequality will suffice.

```math
\log T+(H-1)\left(\log(1+2d)+2+\frac{4(d-1)}K\right)
\ \ge\ \frac d2\log d-d\log K-d . \qquad (2)
```

The [clipped box](../cv-cross/clipping.md) at `1e8c0d23991d102cdac65b97aad113435b5e3627` rules out a bound by contained simplex volume per first contact. Here we charge an entire layer of contacts to the **union** of previous layers, in one fixed measure. A point may contribute again at a later layer.

## What a first contact forces

The input is the closed indicator of $P$. After regularization the initial signed upper endpoint is

```math
f(u)=h_{P+L}(u)=\lVert u\rVert_\infty+h_L(u),\qquad
h_L(u)=\max_{\ell\in L}\langle \ell,u\rangle .
```

Indeed a nonempty level section of a compact convex polytope has Euler characteristic one. The two sides at representative $u$ have magnitudes $`f(u),f(-u)`$. The [source audit](../cv-invert/audit.md#2-where-support-data-enter) uses the normalization with intervals containing zero. The argument permits any common compact convex addition $L$ with that normalization and the stated chart properties, including $`L=\{0\}`$. No symmetry or comparison of radii is needed.

We use the rule in [Benchoufi v3, Section 5.4.1 and proof of Theorem 5.14](https://arxiv.org/pdf/2604.23872v3#page=23). The chart uses an affine section of the covectors. Its two signs give opposite sections. Affine endpoint magnitudes on an adapted simplex extend homogeneously to linear forms on the corresponding cones. Each maximal simplex gives a full-dimensional pointed simplicial cone, closed away from the origin. A change of section rescales the level and interchanges the two sides for a negative change of representative. Recording both signs accounts for this.

A chart selects all vertices of simplices meeting its compact patch. Subtracting their vertex hats weighted by the current heights can change an endpoint only in the counted closed stars. The count is finite by compactness of patches, local finiteness and finitely many charts. Both residual magnitudes end at zero, since the patches cover, each patch is cleared and each subtraction leaves the magnitudes nonnegative while preserving zero.

For a counted cone $C$ let $`F_C`$ be its interior minus all counted closed cones of strictly earlier charts. This open set may be empty. On it the linear form for the endpoint just before this chart's subtraction, $`g_C`$, equals $f$. If the open set is nonempty, choose $`u\in F_C`$, a signed coordinate vertex $v$ of $P$ maximizing at $u$ and any $`\ell\in L`$ maximizing there. The linear form $`g_C-\langle v+\ell,\cdot\rangle`$ is nonnegative on a neighborhood of $u$ and vanishes at $u$. It is therefore identically zero. In particular,

```math
f(w)-g_C(w)\ \ge\ \lVert w\rVert_\infty-\langle v,w\rangle .
\qquad (3)
```

It follows that $v$ maximizes on all of $`F_C`$, strictly there because $`F_C`$ is open and different vertices define different forms. **Every point of the interior of $C$ where $v$ loses must belong to an earlier counted cone.** This last inference concerns the initial and current endpoints. It requires no convexity of the residual.

## One measure and one order of charging

For a measurable set $E$ of signed rays, let $`\mu(E)`$ be $D$ times the $D$-dimensional volume of the points of $`[-1,1]^D`$ on those rays. Its total mass is $`2D\,2^d`$. In any signed coordinate section $`\langle v,u\rangle=1`$, order and sign the coordinates so that $`u=(1,x)`$. The density is

```math
d\mu=\max(1,\lVert x\rVert_\infty)^{-D}\,dx . \qquad (4)
```

In fact the Jacobian of $`(t,x)\mapsto t(1,x)`$ is $`t^d`$ for $`t\gt0`$. Integrating up to $`1/\max(1,\lVert x\rVert_\infty)`$ gives (4). Thus each open polar facet has ordinary volume density one. This formula also handles change of the largest coordinate after leaving the facet.

Assign each cone rank equal to the length of a longest chain ending there. Two different cones of the same rank have disjoint interiors. Within one chart this follows from triangulation and the two opposite signs. Between charts, open overlap lets the later cone extend a chain. In particular, any earlier closed cone meeting the **interior** of $C$ has lower rank, since each closed cone is the closure of its full-dimensional interior.

Let $`E_h`$ be the union of cones of rank at most $h$ and put $`M_h=\mu(E_h)`$, with $`M_0=0`$. Up to boundaries of measure zero, any increase at rank $h$ is covered by $`F_C`$ for cones of that rank. A ray missing every cone has initial value zero. Since

```math
f(u)+f(-u)\ge 2\lVert u\rVert_\infty ,
```

at least one ray of each antipodal pair is covered. Hence $`M_H\ge D\,2^d`$, with full measure if $`0\in L`$. Ties in the original objective are allowed throughout. Null boundaries are discarded only for integrating volumes.

## Two cases for a section

Take a rank $h$ cone $C$ with nonempty $`F_C`$ and use its coordinate $v$ from (3). Write $`S=\{x:(1,x)\in C\}`$. In this section the first-contact set is an open subset of $`(-1,1)^d`$.

**Bounded within the larger box.** If $`S\subseteq[-K,K]^d`$, it is a simplex. Indeed, let $`u_0`$ be a point in the section. A cone generator $a$ with $`\langle v,a\rangle\le0`$ would give a recession direction $`a-\langle v,a\rangle u_0`$. This is nonzero by pointedness. All generators therefore have positive section coordinate and normalizing each separately gives the simplex vertices. Scale the vertices by $`1/K`$ and adjoin a column of ones. Each row has norm at most $`\sqrt{d+1}`$. The determinant volume formula and Hadamard's inequality give

```math
\mu(F_C)\le K^d U_d .
```

**Reaching beyond the larger box.** Otherwise, interpolation with an interior first contact gives a fixed $`p\in S`$ with $`\lVert p\rVert_\infty=K`$. This also works when $S$ is unbounded. We prove

```math
\mu(F_C)\le A\,\mu(E_{h-1}\cap\mathrm{int}(C)). \qquad (5)
```

### Moving through the first cube entry

For $`(1,x)\in F_C`$ let $y$ be the first point in $`[-1,1]^d`$ along the segment from $p$ to $x$. Write

```math
x=p+r(y-p),\quad
r=\min_{\lambda(p)\gt1}\frac{\lambda(p)-\lambda(x)}{\lambda(p)-1},
\quad 1\lt r\le\frac{K+1}{K-1} .
```

Here $`\lambda`$ ranges over signed coordinate forms in the $d$ transverse variables. Each violated inequality first holds at the reciprocal of its displayed ratio, so the last one to hold determines entry. A form with $`\lambda(p)=K`$ gives the upper bound. Multiple forms can become tight together.

Put $`\epsilon=1/(2d)`$ and move $x$ to

```math
w=y+\epsilon(y-x)=p+s(y-p)=p+b(x-p),\quad
s=1-\epsilon(r-1),\quad b=s/r .
```

The transverse scale satisfies

```math
0\lt \frac{K-1-1/d}{K+1}\le b=\frac{1+\epsilon}{r}-\epsilon\lt1 .
```

Thus $w$ lies strictly between $p$ and $x$, and $`(1,w)`$ stays in the interior of $C$ by convexity. For a form attaining the minimum, $`\lambda(y)=1`$ and $`\lambda(x)\lt1`$. Since $`x,y\in[-1,1]^d`$,

```math
1\lt\lVert w\rVert_\infty\le 1+2\epsilon=1+1/d .
```

The ray therefore belongs to $`E_{h-1}`$ by (3) and the rank observation. The map is injective. From $w$, follow the same ray from $p$ through $w$ to its first cube entry $y$. This recovers $`x=(1+2d)y-2dw`$. This argument also applies at a tied entry. The section coordinate fixed at one ensures different images still give different signed rays.

### Volume of the image

On each open entry face use coordinates $`(y,r)`$, omitting the fixed coordinate of $y$. The volume element for $x$ is

```math
(\lambda(p)-1)r^{d-1}\,dy\,dr .
```

The $`d-1`$ tangent columns scale by $r$, and the normal component of $`y-p`$ has absolute value $`\lambda(p)-1`$. For $w$ the corresponding element has $`s^{d-1}`$ in place of $`r^{d-1}`$ and an extra $`|ds/dr|=\epsilon`$. Tied entries lie on finitely many hyperplanes where two distinct affine ratios coincide. Dropping them for this lower estimate loses no input volume. Combining the ordinary Jacobian with (4) gives a density ratio of image to input at least

```math
\epsilon b^{d-1}(1+1/d)^{-D}\ \ge\ 1/A .
```

On each open face piece the map is smooth with nonzero Jacobian. Integrate over $`F_C`$ using injectivity within and across these pieces to obtain (5). The argument does not assume that the entry coordinate is the largest one at $w$.

## Iteration and depth

Let $`N_h`$ count occurrences through rank $h$ and put $`N_0=0`$. Sum (5) within rank $h$. The regions $`E_{h-1}\cap\mathrm{int}(C)`$ on its right are pairwise disjoint, even when expressed in different coordinate sections, because they are measured on the same signed rays. This charges any part of any earlier patch at most once in this layer. The first case contributes at most $`K^d U_d`$ per occurrence. Consequently

```math
M_h\le (1+A)M_{h-1}+(N_h-N_{h-1})K^d U_d .
```

Iteration gives $`M_H\le (1+A)^{H-1}T K^d U_d`$ since $`N_H=T`$. This proves (1), including the case $`H=1`$.

For (2) use $`(d+1)\log(1+1/d)\le 2`$ and

```math
\log\frac{K+1}{K-1-1/d}
\le \frac{2+1/d}{K-1-1/d}\le\frac4K .
```

This bounds $`\log(1+A)`$ by the coefficient in (2). The integral bound $`\log(d!)\ge d\log d-d`$ gives $`\log(D\,2^d/U_d)\ge (d/2)\log d-d`$, using $`d\log(1+1/d)\le1`$. Finally, if $`\log T\le Cd`$ for fixed $`C\ge0`$, take $`K=\exp(-C-2)\sqrt d`$. It is admissible for all sufficiently large $d$. The right side of (2) becomes $`(C+1)d`$, while the coefficient of $`H-1`$ is $`O_C(\sqrt d)`$. Thus $`H=\Omega_C(\sqrt d)`$.

## Adverse tests and the remaining gap

* **Competing coordinates.** Taking the largest coordinate of $p$ as the exit rule can fail. In the first two coordinates take $`p=(2,4)`$, $`x=(7/8,-3/4)`$, with zeros elsewhere. At fraction $`7/19`$ from $x$ toward $p$ the second coordinate reaches one and the first is already $`49/38`$. The ray density then loses an exponential factor even before moving beyond that threshold. The first-entry rule controls every coordinate.
* **Unbounded section.** The cone generated by $`(1,0)`$ and $`(0,e_i)`$ for $`1\le i\le d`$ has the whole nonnegative orthant as its section. Replacing the first transverse generator by $`(-1,e_1)`$ still gives that section. In both cases one can take $`p=K e_1`$. This tests the geometry without assuming an entire chart lies in the positive half-space of the new section.
* **Clipped box.** In [the earlier example](../cv-cross/clipping.md#second-patch-has-one-large-simplex), $`S=\{x:x_i\ge1/2,\ \sum x_i\le2d\}`$ and $`(1/2,1)^d`$ is first contacted in one signed simplex on each facet. Choose $`p=(K,1,\ldots,1)\in S`$. The image $w$ stays in $S$ and has largest coordinate above one. In the earlier chart, $`t=1/\sum w_i`$ and $`z=w/\sum w_i`$ give $`z_i\ge1/(4d)`$ and $`0\lt t\lt\lVert z\rVert_\infty`$. This is precisely where the strip strictly reduced the endpoint. The very first strip already costs at least $`2^{-d}/U_d`$ in that example.
* **Redesign.** For this control, [the published face and row accounting](../cv-cross/clipping.md#the-earlier-charge-and-the-actual-minimum) gives $`D\log_2 3\le V(P)\le 2D`$. A single pair $`R=P+Q`$ must work for all signed real objectives, including zero and all ties. Both lifts pay for inequalities, with arbitrary real coefficients, free equations, arbitrary unbounded fibers and full redesign. The row estimate counts $`3^D`$ nonempty faces on the lower side and uses the vertex simplex and a point on the upper side.

**Missing implication.** Let $`T_*(P)`$ be the minimum of $T$ over all admissible displays. The tradeoff allows small counts together with long chains. To rule out $`\log T_*(P)=O(V(P))`$ on this control using (2), one would still need to exclude such chains for low-count displays, or otherwise remove the depth cost. There is no bound here on depth from a redesigned pair. The unrestricted $`\Omega(D\log D)`$ row result on the [sprint target](../../../../SPRINT.md) is unchanged. No exclusion of every polynomial or independently reviewed transfer follows. The assigned structural test ends at (2).

## Attribution and verification

**Source comparison.** The layering and thin-strip test were proposed in the assignment. The first-entry map, loss estimate and deduction here are author work. The [sprint literature](../../../../LITERATURE.md), [search record](../../../../SEARCH.md) and [program literature, C4](../../../../../../LITERATURE.md) were used at `89aaa272df40e5c9e6fe7d6b91b167c560240b8a`.

* [Pukhlikov and Khovanskii, Russian original 1992](https://www.mathnet.ru/eng/aa315), [English 1993, Section 2, Theorem 2 and Corollary 2, pp. 343–344](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7), give inversion and degree-one units. The classification does not require this chart process. [Benchoufi v3](https://arxiv.org/abs/2604.23872v3), submitted 21 November 2026, [PDF pp. 18–23](https://arxiv.org/pdf/2604.23872v3#page=18), supplies the successive, adapted, linear interpolation rule. We use that rule as the definition of the display being charged. The general factorization theorem and the sheaf statements are unnecessary for the bound.
* [Hudelson, Klee and Larman (1996), abstract and introduction](https://www.sciencedirect.com/science/article/pii/0024379595005412) discuss the determinant problem for contained cube simplices. [Bliss and Su (2005)](https://doi.org/10.1007/s00454-004-1128-0), [preprint Theorem 1 and (2)](https://arxiv.org/pdf/math/0310142#page=5), compare vertex covers to triangulations with extra vertices and state the unit-cube determinant estimate. A clipped set of first contacts need not itself be a simplex. We use the determinant argument only for sections contained in the larger box. [Brandenburg, Grillo and Hertrich v2, Proposition 4.2 and Theorem 4.5](https://arxiv.org/pdf/2410.04907v2#page=13) fix a complex for their decomposition polyhedron. Here later triangulations may change with the residual.
* **Priority open.** On 1 January 2027 UTC the program and historical searches used first contacts, overlap chains, depth, polyhedral cones, simplicial covers, facet volumes and radial measure. The historical index flagged staleness. Academic searches included cube triangulations, simplicial covers, overlap depth and cone volume measure. The local snapshots cover arXiv changes through 29 December 2026, S2AG CS on 10 November 2026 with citing years from 2020, and Crossref links from July 2026. Both Bliss–Su identifiers led to the same two S2AG citing records and no S2AG references. The Hudelson–Klee–Larman DOI and Benchoufi identifier lacked usable S2AG links. Live source and correction searches found no applicable update. Citation coverage is incomplete.

**Hand proof.** The chart hypotheses, support comparison, disjoint layers, measure and Jacobians, determinant estimate, integration and logarithmic bounds are argued here. There is no independent review.

**Lean.** [Depth.lean](Depth.lean) checks entry existence and uniqueness using signed coordinates, scaling, injectivity including ties, the transverse estimate, strip inequalities and the iteration given its one-layer inequality. Each of seven `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`.

**Finite tests.** [checks.py](checks.py) uses integer-scaled fixed examples. Twelve competing-face cases include four exact ties and eight changes of normalization coordinate. Further tests cover the failed fixed-coordinate rule, an unbounded section and 130 points in the published clipped section. On 11 smooth samples in facet dimension 16, exact determinants of the derivative and the composite derivative after normalization agree with the volume factors. The tests do not certify the general inequalities.

Replay from the repository root with SymPy 1.14.0, pinned Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-chart-depth
.research-cache/venv/bin/python -B "$d/checks.py"
file="$PWD/$d/Depth.lean"
test "$(cat lean/lean-toolchain)" = "$(cat ../math/lean-toolchain)" &&
  (cd ../math && "$HOME/.elan/bin/lake" env lean -j 2 --trust=0 -DwarningAsError=true "$file")
```
