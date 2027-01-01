# A lift obstruction for the radial realization

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [tensor prices](../../../../SPRINT.md) · author result, 1 January 2027.

The [pyramid construction](../tp-contact/volume.md#a-realization-with-few-chains) at `7a35f1ed11b82c8938cae7462d7cb7d0b9386339` attains the contact minimum with at most $`2^{O(d\log d)}`$ face chains. **Its actual physical price is at least $`2^{\Omega(\sqrt r)}`$ when the radial pushes have scale at most two.** The proof allows arbitrary extra points above the price hull, even arbitrarily large positive rescalings there. The restriction is on the opposite side. This lower bound uses no hypothesis on the chosen payment. Even free numerical contacts would leave this cost.

For arbitrary redesign I get a necessary condition on the polar of **every** body of low physical cost. In each prescribed matching of labels and on each subspace of at least half the matching dimension, a normalized polar must allow a strongly negative quadratic value. The calculation below also charges the number of distinct exterior directions needed when their negative contributions have bounded trace. Neither condition has yet been forced to fail on every low-cost contact solution.

## What overlaps with the other contact result

Use $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2=\Theta(D)`$ and [the original direct charges](../../../../TRANSFER.md#1-the-actual-table). Write $`w_A`$ for the binary pair vector of a mask, $P$ for their convex hull and $`a=\mathrm{xc}(Q)`$. All probability laws, words, vertices, ties and losing entries remain in the original problem.

[ESCAPE](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd` published the matching triangle and dimension coloring before [CONTACT](../tp-contact/flags.md) at `15d813443fb857d240d6baa1d1089a1da7453595`. The independent CONTACT certificate is retained. For a single exchange removing $i$ and inserting $j$, CONTACT uses $i$ together with **every** outside label other than $j$. ESCAPE uses the preceding outside labels. Both use the same vertex for every geometrically weighted prefix. One uniform law on the retained diagonal contacts forces cost $d$, even with excess, after passing to the new cell vertices. Both constructions share barycentric coefficients by face dimension. CONTACT uses the mean of a spanning simplex on each face and used V4 for its polynomial version. ESCAPE uses the mean of all vertices and supplies the unconditional refinement, [reviewed independently](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc`. I use that conclusion without reproducing its comparison argument.

Thus there is unconditionally a polynomial physical lift with simultaneous $`f=\eta=e=d`$ over the continuum. With $a$ included the [winner-list floor](../tp-contact/shared.md#what-this-charges-after-arbitrary-redesign) at `ab0a1de29c4481ff6ccf0d34a7aa94518a295f43` still gives counting order. For the specific comparison requirement of ESCAPE, $`H_0=d!\,2^{k(d-1)}`$ bounds the one-norm. Every form of coefficient bound $`H=\lfloor H_0/d\rfloor`$ is then included. The [insertion test](../tp-contact/insertion.md#bounded-integer-forms) at `94ca2a1838f49907db02e84be39b347933e51a2f` forces

```math
 a=\Omega(d^2\log H)=\Omega(d^{7/2})
```

on **that refinement** even after refitting its lift. Those orderings can coexist under a single optimizer after an insertion at cost $`O(d)`$. They are not necessary comparisons for a contact solution.

## A physical test independent of the triangulation

Project a designer's body to pair readings, using the sign convention that $q$ scores $`y^\top q`$. This is a linear projection since singles and total mass are linear in pairs. Allow translation and positive dilation of this image. Neither changes its lift cost or any contact. Normalize it, writing $R$ for the result, so that $`0\in R`$ and $`h_R(w_A)\le1`$ for every mask. This is possible by translation by a point of the image followed by shrinking if necessary. Put

```math
 K=R^\circ=\{y:h_R(y)\le1\}.
```

The necessary conditions apply to **every** such normalization, even if $K$ is unbounded. Its elements outside $P$ serve only as tests of a real polytope. They are never added to the rows of the sprint.

Fix any $r$ disjoint pairs of labels, leaving $r$ spare labels. Let $U$ have orthonormal columns $`(e_{i+}-e_{i-})/\sqrt2`$ on those pairs. Define a linear map

```math
 N(y)_{ij}=y_{ij}\ (i\ne j),\qquad
 N(y)_{ii}=\frac{\sum_{j\ne i} y_{ij}}{r-1},\qquad
 L(y)=U^\top N(y)U.
```

In particular $`N(w_A)=\mathbf1_A\mathbf1_A^\top`$. On $P$, $L$ is positive semidefinite with trace at most $r$. For masks choosing one member of every pair the projected incidence vector equals a sign vector divided by $`\sqrt2`$.

**Two bounds.** Use nonnegative $`\mu,T_0`$.

1. Suppose a fixed linear subspace $`E\subseteq\mathbb R^r`$ has dimension at least $r/2$ and $`v^\top L(y)v\ge-\mu\|v\|^2`$ for all $`v\in E,\ y\in K`$. Then
```math
 \log_2(a+2)=\Omega\left(\sqrt{\frac{r}{1+\mu}}\right).                 \qquad (1)
```
2. Suppose there are $s\ge1$ positive semidefinite matrices $`Z_j`$ of trace at most $`T_0`$ such that, for all $`v\in\mathbb R^r,\ y\in K`$,
```math
 -v^\top L(y)v\le \max_{1\le j\le s} v^\top Z_j v .
```
Then
```math
 \log_2(a+2)=\Omega\left(\frac{r}{\sqrt{1+T_0\log(12s)}}\right).         \qquad (2)
```

In (2) the choice of a maximizing index may depend on both arguments. A sufficient geometric hypothesis is containment of $K$ in the sum of the cone over $P$ and the convex hull of $`-\beta_j z_j`$, for $`z_j\in P,\ 0\le\beta_j\le T_0/r`$. One may use the larger cone $`\{y:L(y)\succeq0\}`$ and also include zero in the second hull. In particular, polynomial $a$ requires $`\log(12s)=\Omega(r/\log^2 r)`$ if $`T_0=O(r)`$. By (1) the supremum of the negative Rayleigh quotient on every such $E$ must be $`\Omega(r/\log^2 r)`$ for polynomial $a$.

## Common slack calculation

For a family of $m$ bits suppose there are actual masks $`A_I`$ for all subsets $I$ and vectors $`v_J`$ for all subsets $J$ with

```math
 v_J^\top U^\top\mathbf1_{A_I}=1-|I\cap J|,\qquad
 -v_J^\top L(y)v_J\le\Delta\quad(y\in K)
```

for one $`\Delta\gt0`$. Write $`g_J(y)=v_J^\top L(y)v_J`$. The coefficient vector of $`-g_J/\Delta`$ belongs to $R$ by polarity, since $R$ is closed convex and contains zero. For each such point fix a lift preimage. For each actual row use supporting multipliers of that lift. Their pairing with the fixed slacks gives a nonnegative factorization of the true deficit of width at most $a$, even with free equations and unbounded fibers. Equivalently take convex combinations of the physical vertex columns once, using the zero word. Scale by $`\Delta`$ and add one nonnegative row product $`\Delta(1-h_R(w_{A_I}))`$. The table is now

```math
 \Delta+(1-|I\cap J|)^2.
```

At disjoint and single-hit entries it equals $`\Delta+1`$ and $`\Delta`$ respectively. Its nonnegative rank is at least $`2^{m/(8(1+\Delta))}`$ by Braun and Pokutta, *Common information and unique disjointness*, [ECCC TR13-056, Theorem 4.4, p. 13](https://eccc.weizmann.ac.il/report/2013/056/download/#page=13), [Algorithmica DOI](https://doi.org/10.1007/s00453-016-0132-0). Hence $`a+1\ge 2^{m/(8(1+\Delta))}`$. This uses an exact negative slack representation forced by the lift. It places no restriction on how the word losses are paid.

## Proof of (1)

Set $`q=m+1`$ and take $`2\le q\le\sqrt r/32`$. Let $P_E$ be the orthogonal projector onto $E$. Partition the $r$ indices into $q$ groups so the diagonal mass of the projector in each is at least $`r/(2q)-1`$. This follows by assigning each next entry to a currently least-loaded group. All loads stay within one since every diagonal entry lies in the unit interval.

For each group $i$ from zero through $m$, take **two** independent columns $`s_{i0},s_{i1}`$ with independent fair signs on that group and zeros elsewhere. Write $S$ for the matrix of these $2q$ columns. The Gram matrix $`G=S^\top P_E S`$ is diagonal in expectation, with the group mass repeated twice. More precisely,

```math
 \mathbb E\|G-\mathbb E G\|_F^2\le8\|P_E\|_F^2\le8r .
```

For different columns their squared pairing has expectation the sum of squared projector entries on the corresponding ordered block, even when the groups coincide. For the same column the centered second moment is twice the sum of squared off-diagonal entries there by sign pairing. Each block occurs four times. Choose a realization with error in operator norm at most $`\sqrt{8r}`$ by the Frobenius bound. Then $`G\succeq (r/(4q))I`$ by the range of $q$.

The mask $`A_I`$ takes one member per matched pair according to the sign vector made of $`s_{00}`$ and $`s_{i,\mathbf1_{i\in I}}`$ for the other groups. Prescribe a vector $b_J$ of length $2q$ with entry $`\sqrt2`$ at $`(0,0)`$, entry $`-\sqrt2`$ at $`(i,1)`$ for $`i\in J`$ and zero elsewhere. Then

```math
 v_J=P_E S G^{-1}b_J\in E,\qquad
 S^\top v_J=b_J,\qquad
 \|v_J\|^2=b_J^\top G^{-1}b_J\le 8q^2/r .
```

This realizes the required readings. Choose $`q=\lfloor\sqrt{r/(1+\mu)}/32\rfloor`$ whenever this is at least two. The bound permits $`\Delta=1`$, giving (1). When the expression is bounded the constant lower bound on $`\log_2(a+2)`$ suffices.

## Proof of (2)

Use $`q=m+1`$ blocks of the same even size $b$, as large as possible with $`qb\le r`$, assuming $`q\le r/4`$. Thus $`b\ge r/(2q)`$. Use independent fair signs $`\sigma_l`$ on the used positions. In the anchor block zero and in blocks of $I$, choose one member of each matched pair according to these signs. In the other blocks reverse the signs in a fixed half of the positions. Unused positions take either fixed choice. This is the actual mask $`A_I`$.

For $`v_J`$ take entries $`\sqrt2\,\sigma_l/b`$ on the anchor block, their negatives on blocks of $J$ and zero elsewhere. Each unselected block of $I$ contributes zero by the half reversal. The reading is again $`1-|I\cap J|`$.

For fixed $J$ and every unit vector $u$, the variable $`X=b\,u^\top v_J/\sqrt2`$ has exponential moment at argument $t$ at most $`\exp(t^2/2)`$ by sign independence and the series for the hyperbolic cosine. Hence $`\Pr(|X|\ge t)\le2\exp(-t^2/2)`$ for positive $t$ and $`\mathbb E\exp(X^2/4)\le3`$ by integrating the tail. For $`T_0\gt0`$ decompose $`Z_j/T_0`$ as a convex combination of unit projectors and zero. Convexity gives

```math
 \mathbb E\exp\left(\frac{b^2 v_J^\top Z_j v_J}{8T_0}\right)\le3.
```

With probability at least $`3/4`$ all $s$ tests for this $J$ are at most $`8T_0\log(12s)/b^2`$, by the union bound and natural logarithms. For $`T_0=0`$ they vanish. Some one sign list consequently works on at least three quarters of the subsets $J$. These good columns realize all patterns on some $`\lfloor m/2\rfloor`$ coordinates. Indeed if the largest shattered set has size $h$, the family size is at most $`\sum_{i=0}^h\binom mi`$ by splitting on the last coordinate. The union of the two projections has shattering dimension at most $h$ and their intersection at most $h-1$, giving the bound by induction with the empty family as base for negative dimension.

Restrict the rows to subsets of those coordinates. Choose one good completion for each column there. No extra hit is possible. Take $`q=\lfloor r/(12\sqrt{1+T_0\log(12s)})\rfloor`$ when this is at least four. Then $`8T_0\log(12s)/b^2\le1`$, so $`\Delta=1`$ works on the resulting display. The common calculation proves (2), again absorbing bounded cases into the constant.

## Which repairs and counterexamples survive

**Radial realization.** In the [realization by flags](../tp-contact/volume.md#a-realization-with-few-chains) the initial pyramid is the hull of $P$ and $-z$ for some $z$ in its relative interior. The final $K$ retains each $`w_A`$ and contains zero in its interior. A new point on a side is a positive multiple of a point $`(1-t)w-tz`$ with $`w\in P,\ 0\le t\le1`$. This uses the prescribed rays through the **original** faces. Taking the multiplier at most two gives $`L(y)\succeq-2L(z)`$ at every such point. The same is true at the original vertices and all positive multiples of points of $P$. Hence (2) applies with $`s=1,\ T_0=2r`$ and proves the advertised exponential lower bound for the physical polar. It holds for every choice of the original centers, arbitrary other radial refinements subject to this exterior bound, and any fresh real lift. More generally an exterior scale cap $`\beta\ge1`$ gives $`\log_2(a+2)=\Omega(\sqrt{r/\beta})`$. This rules out simply compressing that realization to counting cost. It does not exclude other realizations even of the same combinatorics.

**Intersections and clipping.** More generally let $K'$ be *any* polyhedron containing just the required matched mask vectors, with a lift of $p$ inequalities. The common calculation still gives the same bounds with $p$ in place of $a$, without requiring that $K'$ be a polar. Apply LP duality to the valid inequalities $`-g_J(y)\le\Delta`$ in its lift, adding a single constant coordinate to pay the difference between each optimum and $`\Delta`$. Fixed preimages of the masks supply the row slacks. This variant applies also to intersections since lifts with the same output variables cost at most the sum of their inequalities.

In particular $`h_R(y)\le1`$ has a lift with at most $a+1$ inequalities. Use nonnegative multipliers on the original $a$ inequalities, free multipliers on equations, equality of the resulting linear part to the objective and an upper bound of one on its value including the affine projection constant. Thus one can intersect polynomially many such normalized polars and impose any additional polynomial-cost constraints valid on the chosen masks. For instance one can enforce nonnegative pairs, mass one, no same-pair hit, and all elementary two-label probability bounds. For each prescribed $E$, the intersection still contains a point violating positive semidefiniteness there by $`\Omega(r/\log^2 r)`$ if all costs together are polynomial. The witness may depend on $E$ and the intersection. A single point with many negative eigenvalues has not been proved.

**Limit against redesign.** The quantitative condition involves supporting levels as well as the order of optimizers. If $K$ extends far enough in negative directions, neither estimate raises the counting floor. Indeed the reviewed ESCAPE polynomial lift with $`e=d`$ necessarily permits this behavior, even after any of the inexpensive intersections above. The conditions are necessary for small $a$ alone. The point body also passes that necessity since its normalized polar is the entire space. Its contact bill can still be exponential. Unlike the [common-cell insertion](../tp-contact/insertion.md#inserting-a-cell-at-additive-cost), imposing bounded exterior contributions is not known to preserve arbitrary inexpensive solutions. The large family from the [volume probe](../tp-contact/volume.md#what-a-common-law-can-charge-on-these-rows) costs nearly one with excess and does not imply these bounds. No universal improvement of $`a+\eta`$, $B$ or $V$ follows.

## Checks and priority

[Polar.lean](Polar.lean) verifies the slack correction, the two prescribed levels, the Gram lower estimate in scalar form, the inverse energy inequality from Cauchy–Schwarz, the side estimate and the cap slack. Six declarations at zero trust use only `propext`, `Classical.choice` and `Quot.sound`. [polar.py](polar.py) checks 256 sign choices for a projected Gram error, 1,024 actual pair readings, 9,216 slack corrections and 31,824 side evaluations. I reran the earlier CONTACT checks, the pinned CHECK seam control and the insertion tests, including 575,631 triangular probes, 65,536 seam-fixture entries with repeats and 131,072 order comparisons. The random constructions, linear geometry, rank theorem application and assembly are hand arguments.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/polar.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Polar.lean")
node graph/github_math.cjs "$d/polar.md"
```

Compare Fawzi, [On polyhedral approximations of the positive semidefinite cone, Theorem 1 and Section 3](https://arxiv.org/pdf/1811.09649v1#page=4), [Mathematics of Operations Research](https://doi.org/10.1287/moor.2020.1077). The square-root exponential scale and sign-square slack technique have precedent there. Here only actual matched masks are needed on the inner side. The test directions may be restricted to an arbitrary subspace of half dimension, or the outer allowances can vary over a list of trace budgets. The [prior dominance obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-dominance.md) at `2bf77fe4a904e640cc8289f88f6b1573d39b5951` charges separately paying a difference. The present charge uses the existing physical lift directly.

I checked the primary rank bound and the PSD approximation paper, program and history hits for polar lifts and shifted tables, and the academic graph. The arXiv snapshot runs through 29 December 2026, S2AG CS v2 through 10 November with citing years since 2020, Crossref to arXiv through July. The PSD paper has four S2AG citations, no S2AG references and one Crossref citation under the arXiv and journal identifiers. The common-information journal identifier gave eight S2AG citations, no S2AG references and one Crossref reference. I used the ECCC theorem statement directly. The local graph warned of staleness and the index does not cover all editions. Independent review and priority are open.
