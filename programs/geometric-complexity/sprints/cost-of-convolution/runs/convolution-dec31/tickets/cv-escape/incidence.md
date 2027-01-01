# High-order changes of negative faces can be unavoidable and inexpensive

**ESCAPE · faces · author counterexample.** An exterior point can lose a large intersection of marked faces while retaining every smaller intersection. Even exponentially many separately distinguishable losses of this kind, forced on **every polynomial redesign**, are compatible with polynomial total inequality cost. The control is the odd-component polytope of Black, Hertrich, Kober and Loho. Its cost gap is an external preprint premise. The incidence argument below is a hand proof with a [finite Lean core](Private.lean).

## A proposed implication and its failure

Take a full-dimensional compact polytope $`C\subset\mathbb R^D`$, $`D\ge1`$. Fix one exact pair $`R=C+Q`$, with nonempty polytope images $`R=U(A)`$, $`Q=W(B)`$. The positive and negative lifts have $b$ and $a$ inequalities respectively. All coefficients are real, equations are free and fibers may be unbounded. Count $`m=a+b`$, including redundant rows. Write $V$ for the minimum of $m$ over all such pairs and $X$ for the ordinary extension complexity of $C$ in the same lift model.

Ignore negative rows tight throughout for labeling purposes only. A label $I$ is a subset of the other original negative rows with nonempty common tight face $`B_I`$. Include $`B_\varnothing=B`$. Put

```math
 T_I=R+(-W(B_I)),\qquad
 \Delta(z,I)=1-I_{T_I}(z).
```

For each facet $F$ of $C$, take a point $`x_F`$ in its relative interior and the outward unit normal $`u_F`$. Use $`z_F=x_F+\varepsilon u_F`$ for a common sufficiently small positive $`\varepsilon`$. All labels occur at $`x_F`$. Say that $p$ exits are **private** at order $k$ if they have labels $`I_1,\ldots,I_p`$ such that

* on **each** exit every label of size at most $k$ still occurs,
* $`\Delta(z_{F_i},I_j)=1`$ exactly when $i=j$,
* every proper sublist of $`I_i`$ still occurs on exit $i$.

Let $`p_k`$ be the largest such $p$, with zero allowed. The labels and exits use one common system. The definition permits other losses outside the selected square.

**Proposed lower implication, false in general.** If $`D+V`$ is polynomial in a size index $n$, then some polynomial-cost redesign has polynomial $`p_0`$. Equivalently, if even the *best* redesign under each polynomial budget has superpolynomially many private exits, that should exclude polynomial cost. The same proposal with the rank of the miss matrix in place of $`p_0`$ also fails.

The following bound holds separately on **each** exact pair for every integer $`k\ge0`$.

```math
 X\ \le\ b\big(H(a,k)+p_k\big),\qquad
 H(a,k)=\sum_{i=0}^{\min(a,k)}\binom ai .                       \qquad (1)
```

In fact $H$ may be replaced by the number of viable labels through order $k$. The inequality works even if $Q$ is a point. Then the empty label can account for all exterior losses.

## Why these are actual incidence changes

For each $F$, let $`G_F`$ be the **whole** maximizing face in $B$ for $`u_F\cdot W`$. Then

```math
 \Delta(z_F,I)=1\quad\Longleftrightarrow\quad B_I\subseteq G_F .       \qquad (2)
```

If contained, every $`q\in W(B_I)`$ makes $`z_F+q`$ violate the support bound of $R$ in direction $`u_F`$. Otherwise take a nonmaximizing $`q\in W(B_I)`$. The point $`x_F+q`$ lies in the interior of $R$. Any nonzero supporting normal there would have to support both summands at those very points, because support deficits add and are nonnegative. The only possible normal on $C$ is a positive multiple of $`u_F`$, contradicting the choice of $q$. Thus $`z_F+q\in R`$ for every sufficiently short step. There are finitely many tests, so a common step works, as does any smaller one. Presence and absence hold in open neighborhoods of the exits. In particular the test uses just normal line sections near the boundary. It never requires taking a common affine section of the two summands.

Every $`G_F`$ is nonempty and has a label. Indeed take a relative interior point of the face and keep the rows tight there, which are tight throughout the face. Any feasible point satisfying them can be reflected a short distance past the relative interior point while preserving feasibility. A strict loss would therefore contradict maximality. In the affine hull of $B$, one can retain just a linearly independent basis of these tight normals. Small motions in their common kernel remain in the face, so the number needed equals its relative codimension. This proof allows ties, duplicate inequalities, equations, lineality and unbounded fibers. Compare the whole-preimage check in [ir-check-pins, part IV](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-pins/review.md#iv-the-lift-estimate). Its count of stable added faces is a different statistic.

## The common price of a cover

A set of labels covers the facets if each facet misses some selected label on exit. For each selected $I$, choose **one** $`q_I\in W(B_I)`$ for all facets. Then

```math
 C=\bigcap_{I\ \mathrm{selected}}(R-q_I).
```

Every translate contains $C$. For a facet covered by $I$, (2) says the corresponding translate enforces that facet inequality exactly. The facet halfspaces cut out $C$. Thus a cover of size $s$ implies $`X\le bs`$ by the ordinary intersection bound, with one copy of the positive lift per translate and common output enforced by equations. This is the [translated intersection argument](../../../../../../PROBES.md#sparse-observations-and-the-price-of-cancellation) applied to all facets. The copies are a comparison to **ordinary** complexity. The actual pair is charged only $`a+b`$.

Spend all labels of size at most $k$ first. Cover the remaining facets with a minimum number $t$ of further labels. Each further label has a private remaining facet that no other selected label covers, since otherwise it could be deleted. On its own facet shrink each selected label to an inclusion-minimal missed sublist. Shrinking a label enlarges its parameter domain, so all cross incidences persist. Every selected sublist has size greater than $k$. Consequently $`p_k\ge t`$, proving (1). Each of these facets has $`\mathrm{codim}_B G_F\gt k`$ by the basis observation above.

The private labels are an antichain. On the labels of any one minimal loss of size at least two, the induced nerve changes from a full simplex to its boundary. No assertion about homology of the whole nerve follows. The private miss square has rank $t$ even after replacing every nonzero by an arbitrary nonzero real. When $`k\ge1`$ none of the low-order tests detects the change, even jointly. Different exits may use the same original rows.

**A sharper cost identity.** Let $r$ be the ordinary real rank of the full matrix $`(\Delta(z_F,I))_{F,I}`$. One may even reweight nonzeros or delete some, provided no row becomes zero. A basis selected from the columns covers every row, since zeros there would force the whole row to vanish. Hence $`X\le br`$. In the unrestricted lift model

```math
 \min_{\text{exact pairs}} (a+b)r=X .
```

The reverse inequality uses the ordinary description and a point negative factor with just the empty label, of rank one. The same argument with both lifts bounded gives the bounded ordinary cost, since an intersection of the translated bounded lifts with a shared output is bounded. Thus multiplying by this incidence rank prices ordinary complexity even if the pair and the table are chosen together.

## The counterexample after full redesign

Use even $`n\ge4`$, $`D=\binom n2`$, and the hull $`P_n`$ of spanning subgraphs of the complete graph with at least one component of odd order. The empty edge set and every singleton edge belong, so the hull is full-dimensional. [Black, Hertrich, Kober and Loho, v1, 11 October 2026, Theorem 1.1 and Section 1.1.1](https://arxiv.org/pdf/2610.15909v1#page=2) give

```math
 X(P_n)\ge 2^{c n},\qquad V(P_n)\le K n^8
```

for some positive constants $c,K$ and all sufficiently large even $n$. Their definition counts both lifts, permits polyhedra as extensions and eliminates equations. The displayed family is the complement in edge coordinates of the bounded odd-cut control in [CC-BLOCKER](../../../../../../../../branches/charged-cut-proofs.md#cc-blocker-exact-port-hull-with-exponential-linear-extension-complexity). The hypotheses used here are the two bounds of Theorem 1.1, with no algorithmic premise.

For **any** fixed $`A_0\ge1`$ consider every redesign with $`a+b\le n^{A_0}`$. Take $`k=\lfloor cn/(4 A_0\log_2 n)\rfloor`$. For sufficiently large $n$,

```math
 H(a,k)\le (k+1)n^{A_0 k}\le 2^{cn/2},\qquad
 p_k\ge 2^{cn}/n^{A_0}-2^{cn/2}\ge 2^{cn/2}.
```

Any polynomial cap is eventually dominated by one such power. There is a nonvacuous polynomial budget by the preprint, and $`p_0\ge p_k`$. This refutes the implication even if one ignores every label through order $`\Omega(n/\log n)`$, permits arbitrary simultaneous row relabeling and selects both lifts again. The exponential gap between ordinary and virtual costs is external. The argument uses no inference from a large statistic on a padded pair to a minimum.

## Every parameter and both prices

The same pair satisfies $`h_R=h_C+h_Q`$ and $`F_R(u)=F_C(u)+F_Q(u)`$ for every real $u$ including zero, by the two nonnegative deficits. Here $`F_K(u)`$ is the full exposed face. See also [Hertrich and Loho, v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14).

For the signed model, the real row audit in [TRANSFER, A–C](../../../../TRANSFER.md) costs at most one additional inequality per side. Indeed take the affine image of each equation space in its slack coordinates, intersect with the nonnegative orthant and cap the sum of slacks above a finite choice of preimages of all visible vertices. The visible map factors through slacks because a direction preserving all slacks gives lineality killed by the bounded image. This leaves both images intact, including points, for total at most $`K n^8+2`$. All bounded redesigns satisfying the exact signed identity are covered by (1), as the next calculation shows.

For bounded lifts put $`d=\dim B`$, $`q=\dim Q`$. Closed positive fibers contribute one on $R$. The relative interior of $B$ maps onto that of $Q$ by openness on affine hulls and lifting a short extension of an interior segment. Above each such point the fiber is relatively open bounded convex of dimension $`d-q`$, with compactly supported Euler weight $`(-1)^{d-q}`$. Thus for **all real** $z$ the normalized weight of $`U(a')-W(b')=z`$ on $`A\times\mathrm{relint}(B)`$ equals

```math
 \big(I_R\star((-1)^q I_{-\mathrm{relint}(Q)})\big)(z).
```

Euler convolution of two closed convex indicators gives the indicator of their Minkowski sum by compact convex fibers. The second factor above is inverse to $`I_Q`$ by [Pukhlikov and Khovanskii, English 1993, Section 2 Theorem 2, p. 343](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7). At zero the open factor supplies the canceling sign. At any nonzero displacement the inverse test has empty or half-open line slices parallel to the displacement, of weight zero. By polyhedral Euler Fubini the displayed expression is $`I_C(z)`$ exactly when $`R=C+Q`$. This uses the dimension of the actual second lift for normalization. No coefficient-size or uniform construction claim is involved.

## Limit and verification

The same **lower** count in (1) would apply with $`X\ge(3/2)^n`$ for the correlation family by [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), identifying the diagonal and one triangle with its coordinates. The origin, singleton words and two-element words give full affine dimension. The missing step is an **upper** bound on simultaneous private losses from few original rows specific to that family. Counting labels gives at most $`2^a`$ and leaves the sharing in (1) unpriced. The odd-component example defeats a general polynomial upper bound even at the best available redesign. This does not improve the [reviewed floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of $`\Omega(D\log D)`$ at all large sizes or exclude any polynomial for the target.

All earlier repository links in this note are at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. Compare [the restriction closeout](../../../../../irreversible-restrictions/runs/restrictions-dec31/reports/2026-12-31-211230-closeout.md#what-would-reopen-the-questions) on net cost after changes of lift. The cover, Minkowski and inversion ingredients have precedents. The private minimal losses on arbitrarily short exits are the deduction tested here. Priority and independent review remain open.

`Exterior.privateMisses` proves the finite extraction assuming a downward-closed family, monotone misses, full coverage and the cover price. `Exterior.diagonalRank` checks the weighted square over a field. Geometry, the cover price, the asymptotic estimates and the external bounds are outside Lean. Both declarations used only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from the repository root with the prebuilt sibling Mathlib.

```sh
T=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-escape
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Private.lean")
```
