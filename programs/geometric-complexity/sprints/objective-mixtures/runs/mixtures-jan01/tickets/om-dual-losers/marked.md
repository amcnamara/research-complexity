# One scale per vertex and one positive comparison matrix

DUAL · [slack](../../../../../../OBLIGATIONS.md) · [Direct mixture simplex](../../../../MODEL.md) with the fixed known winner, $`r\ge3`$, uncentered reversed-slot [SWITCH body](../om-switch-local/local.md). Assume its [homogeneous intermediate premise](dimension.md#1-a-negative-direct-profile-has-a-late-first-nonzero-pairing) at `e7ef7a964b2df776d3719b33e060d122c957e9f1`. The [loss, one-way and fixed-order checks](payment.md#1-price-and-controls) apply unchanged.

Let $`b_*`$ be the minimum over $`\gamma\ge1`$ of the joint nonnegative rank of $`G_x+\gamma T_z`$ on **every** word and vertex, with $`T_z(w)=h_H(w)-z^\top w`$. Let $g$ count the retained binary maxima and let $`l=d[d(d-1)+1]`$ count the incoming scales, with $`d=\binom{3r}2`$. The latter are globally defined homogeneous piecewise linear functions $`A_1,\ldots,A_l`$, indexed by copy and round, nonnegative on the true graph. Both counts are polynomial.

**Reduction.** The unrestricted question for this particular $H$ is equivalent at polynomial cost to each of the following.

1. Can one subtract a **single recorded scale per vertex**, times a common positive constant, from its true negative gap at polynomial nonnegative rank? The two widths differ by at most $2g$.
2. Do the strictly positive blocks of actual gaps in section 2 have polynomial **strict rank** (both factors strictly positive)?
3. Does the one everywhere positive integer matrix in section 3 have polynomial strict rank? Its ordinary nonnegative rank is already at most $`2g+l`$. Equivalently, do two prescribed partial Boolean lists admit polynomial monotone polyhedral separation?

The last matrix counts disagreements of genuine mixture comparisons with a fixed branch pattern per vertex, plus one flag for an inactive scale. Its entries are at most $g+1$. No factorization of the input lift is prescribed to the refit. These are structural equivalences. The needed bound on strict rank is unknown.

## 1. The face of correct signs is detected by one zero

Write $`G_x(w)=b_x^\top w/L`$, $`L=r(r-1)`$. At each vertex $z$ consider its normal cone $`N_z`$ and

```math
               W_z=\{y\in N_z:b_x^\top y\ge0\ \text{for every }x\}.
```

Mark $z$ when $`W_z\ne N_z`$ and denote the set of marked vertices by $Z$. These may include both boundary-only vertices and strict losers. Unmarked vertices impose no extra contact test.

For each $`z\in Z`$ fix one spanning copy and label as in [(2)–(3) of the dimension proof](dimension.md#1-a-negative-direct-profile-has-a-late-first-nonzero-pairing). For one word whose sign is negative somewhere on the cone, let $j$ be its first nonzero direction pairing. Throughout $`N_z`$ that loss is negative exactly where the incoming scale of round $j$ is positive, and zero where that scale is zero. Indeed the first nonzero pairing is a negative integer, and the residual contribution has magnitude strictly below the incoming scale when positive. Take the **earliest** such $j$ among all these words. Call the corresponding global scale slot $`i(z)`$. Weak contraction makes all later scales zero when this one is zero. Therefore

```math
                W_z=\{y\in N_z:A_{i(z)}(y)=0\}.                      \qquad (1)
```

This equality holds for any fixed spanning label chosen there. It does not assert that the *values* of different copies coincide. In particular for every actual row, $`T_z=0`$ implies $`A_{i(z)}=0`$.

Set

```math
 \rho=\min_{\epsilon\gt0}\mathrm{rank}_+
          [T_z(w)-\epsilon A_{i(z)}(w)]_{w,\ z\in Z},\qquad
                         |\rho-b_*|\le 2g .                         \qquad (2)
```

Only nonnegative matrices enter this minimum. Empty lists have width zero. To prove (2), use the [contact characterization](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. It prices a homogeneous lifted cone in pair and height coordinates $`(y,t)`$ containing all actual graph points, contained in the support epigraph and requiring all direct signs at every equality $`t=h_H(y)`$.

* Adjoin the original $2g$ comparison inequalities to any such lift, identifying $t$ with the sum of the comparison variables. The variables have their true values at contact by successive componentwise minimality. At every lifted point, $`t-z^\top y`$ is nonnegative. If zero, contact holds with winner $z$, so the linear expression for the recorded scale vanishes by (1). Thus on the finite conic generators a common $`\epsilon\gt0`$ leaves all shifted inequalities nonnegative. Off contact the linear expressions for the scales need no sign restriction. Cone duality and preimages of true graph rows give $`\rho\le b_*+2g`$.
* Conversely use the comparison inequalities with the same height convention. For a factorization in (2) with column vectors $`f_z`$ add $`c\ge0`$ and equations $`t-z^\top y-\epsilon A_{i(z)}=c^\top f_z`$, reading the scale as its linear expression. Every actual graph point is included. At contact with any marked winner its true nonnegative scale must vanish, so (1) enforces all signs. This gives $`b_*\le \rho+2g`$.

The switch to shifted scales has removed all but a polynomial list of possible subtractions. It includes every vertex of the original table through the contact criterion.

## 2. Strict rank on genuine positive gap blocks

Take a finite list $E$ containing all extreme points of every closed optimizer cell in the simplex. This list is taken **before** any strict-rank comparison. All retained signals and all gaps are affine throughout each such cell, so interpolation preserves (2) exactly. One may include extra actual rows in $E$. For slot $i$ put

```math
 Z_i=\{z\in Z:i(z)=i\},\qquad
 E_i=\{w\in E:A_i(w)\gt0\},\qquad
       r_i=\mathrm{rank}_{++}[T_z(w)]_{w\in E_i,\ z\in Z_i}.
```

Here rows denote their pair images and empty blocks have cost zero. These blocks are strictly positive by (1). We have

```math
        \max_i r_i\le \rho+1,\qquad
        \rho\le\sum_{i:Z_i\ne\varnothing}(r_i+1+2g).                 \qquad (3)
```

For the first bound restrict (2) to the block and add back one strictly positive product. By [Hrubeš, Lemma 3.12 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) this suffices for the stated strict rank. Conversely on each nonempty positive block, subtracting a sufficiently small multiple of the scale from all columns costs at most $`r_i+1`$ in ordinary nonnegative rank. In detail, split just one strictly positive product $`uv^\top`$ using $`u\ge\alpha A_i`$, $`v\ge\alpha\mathbf1`$ for sufficiently small $`\alpha\gt0`$. Then

```math
 uv^\top-\alpha^2 A_i\mathbf1^\top
     =(u-\alpha A_i)v^\top+\alpha A_i(v-\alpha\mathbf1)^\top .
```

Use the same small $`\alpha`$ on the finite list of blocks. Inactive rows use the unshifted table of width at most $2g$. Extend the row or column blocks by zero as appropriate, then interpolate back to the simplex. No positive lower bound on the continuum of active gaps was assumed.

## 3. A single integer matrix, including all ties

At each binary maximum write the two nonnegative comparison slacks $`s_{ab}`$ for gate $a$ and branch $`b=0,1`$. At the true graph at most one per gate is positive. Use [the comparison flow identity](../om-switch-outer/gates.md#1-exact-cost-on-gate-choices) at `a08e058cc67c210a301fb87a89d3c42767aad8fc`. For each $`z\in Z`$ fix one choice $`\sigma_z(a)`$ per gate on a strict exposure of the vertex. Ties within gates can be resolved either way there. The reverse gate weights are strictly positive since every comparison maximum occurs in the support sum and all propagated weights are nonnegative. For **any** feasible comparison variables the linear gap $`t-z^\top y`$ is the weighted sum of the chosen slacks by substitution. Hence requiring all chosen slacks zero forces contact with $z$ and conversely.

Use $`m=2g+l`$ Boolean coordinates. Define the two lists as follows.

* For each actual mixture $w$ take $`P(w)`$ to have bits $`\mathbf1[s_{ab}(w)\gt0]`$ and then $`\mathbf1[A_i(w)=0]`$. Use the true graph. Retain each distinct vector once.
* For $`z\in Z`$ let $`Q(z)`$ have all bits one except the chosen branch of each gate and the flag at $`i(z)`$, which have bit zero.

The following matrix uses just these finite lists.

```math
 \begin{aligned}
 M_{wz}
  &=\sum_{j=1}^m P_j(w)(1-Q_j(z))\\[0pt]
  &=\#\{a:s_{a,\sigma_z(a)}(w)\gt0\}+\mathbf1[A_{i(z)}(w)=0].
 \end{aligned}                                                       \qquad (4)
```

A mismatch gives a positive entry. Without one, $z$ wins and (1) gives the flag. In particular two branches tied at a gate give **no** mismatch, and a tied winning column still gets a positive entry. Equation (4) itself gives ordinary nonnegative rank at most $m$.

Let $c$ be the least lift size of a polyhedron $R$ whose upward closure contains all $`P(w)`$ and excludes all $`Q(z)`$. Thus $R$ must have a point coordinatewise below each positive input and none below any negative input. The upward closure inequalities are free in this convention. Set $`J=\mathbf1\mathbf1^\top`$ of the same size as $M$. We use

```math
 \begin{aligned}
 c &\le h=\min_{\epsilon\gt0}\mathrm{rank}_+(M-\epsilon J)
                                   \le c+3m+1,\\[0pt]
 &\hspace{18pt}|h-\mathrm{rank}_{++} M|\le 1 .                       \qquad (5)
 \end{aligned}
```

The first line uses the partial-list argument of [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21). For the upper bound on $c$, use $`v\ge0`$ and one free equation $`x^\top(\mathbf1-Q(z))-\epsilon=v^\top f_z`$ per column from a shifted factorization. It contains each positive input in the projection to $x$ and excludes every point below any negative input. In reverse, use $`R^\uparrow\cap[0,1]^m`$, charging $m$ inequalities for upward closure and $2m$ for the box. This set contains all positive inputs. By compactness the readings $`x^\top(\mathbf1-Q(z))`$ have a common strictly positive minimum, since zero would give $`x\le Q(z)`$. Subtract any positive amount up to the minimum. Supporting multipliers and one constant term now give the claimed bound. We keep the extra $m$ charge explicitly for this separator convention. The second line uses the same strict-rank comparison as (3).


## 4. Why arbitrary joint width is equivalent to this partial cut

The quantitative comparison is

```math
       c\le b_*+2g+l,\qquad b_*\le 2g+l(c+4g+l+1).                  \qquad (6)
```

**From a joint lift.** Combine its contact cone with the comparison epigraph as in (2). Use projected comparison coordinates $`s_{ab}/K`$ and flag variables $`f_i`$ subject to $`A_i+f_i\ge1`$. For a finite list of representatives of all distinct $`P(w)`$, scale each actual graph ray until every positive recorded scale is at least one. Choose $K$ positive and at least all resulting slacks on this finite list. The projection has a point below each $`P(w)`$ by taking its exact zero-scale flags. A point below $`Q(z)`$ forces the selected slacks to vanish, hence contact with $z$. The corresponding flag is at most zero, forcing $`A_{i(z)}\ge1`$, impossible by (1). This gives the first inequality.

**From an arbitrary separator.** Use just the comparison epigraph and one homogenized copy of the separator lift per slot $i$ with homogenizing coordinate $`A_i\ge0`$. Thus at positive scale its projected coordinates $`(x^{(i)},f^{(i)})`$ divided by $`A_i`$ belong to $R$. At zero the all-zero lift is permitted. Add caps

```math
 \begin{aligned}
 x^{(i)}_{ab}&\le A_i,\qquad x^{(i)}_{ab}\le K' s_{ab},\\[0pt]
 f^{(i)}_j&\le A_i\quad(j\ne i),\qquad f^{(i)}_i\le0 .
 \end{aligned}                                                       \qquad (7)
```

For $w$ on the finite list $E$ and $`A_i\gt0`$, take a witness below $`P(w)`$ and scale it by $`A_i`$. The flag at $i$ is zero in $`P(w)`$. The branch caps hold for one finite positive $`K'`$ because the only positive numerators in the second cap are over positive slacks. At zero use zero. The lifted constraints are linear, and every actual graph point follows by interpolation on its closed cell. This passage through $E$ avoids assuming a uniform separation of positive slacks on the continuum.

At contact with marked $z$, suppose $`A_{i(z)}\gt0`$. Divide (7) for that slot by its scale. All chosen branch slacks vanish, so the result is a point of $R$ below $`Q(z)`$, impossible. Thus (1) holds at each such contact. Unmarked winners already have all signs, so this lift qualifies for $`b_*`$. The count includes both branch caps, all flag caps and nonnegative homogenization per slot. Arbitrary fibers at zero scale do not enter the positive-scale argument.

Together (2)–(6) prove the reductions. The result does not use a lower bound for unrestricted Boolean cuts or for arbitrary positive matrices. Here **both lists are specified by the fixed mixture geometry**.

## Verification and comparisons

[Marked.lean](Marked.lean) checks the single-scale implication, simultaneous shift on a finite generator list, vanishing of every selected slack, the flag implication and normalized cap. All five reports use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The [finite control](marked.py) uses three direct pair losses $`g_i`$ on a triangle and two further pair coordinates $a,b$ with support $`\sum_i\max(0,-g_i)+\max(a,b)`$. For a nonempty selection of negative branches the sum of the selected $`g_i`$ serves as the scale on actual rows. The control checks 14,560 entries at $r=3,4$, including 4,126 zero gaps, 1,504 positive gaps below $`10^{-40}`$ and 8,456 active-scale entries. This tests the flag, branch and shift identities. It does not instantiate the external comparison graph or establish a strict rank bound. The spanning, geometry, rank and separator applications are hand arguments.

[SWITCH's gate test](../om-switch-outer/gates.md#1-exact-cost-on-gate-choices) places complete open-winner patterns inside a lift avoiding specified partial faces. Here the positive side is a partial record from **every** mixture and the excluded side uses one full pattern plus a scale tag per marked vertex. The [earlier support implication](contact.md#3-a-finite-cone-depending-only-on-supports) used the preimages of inward points. No inward-point supports remain in (4). The [supervisor's subtraction comparison](../../reports/2027-01-01-residual-prior.md) and [earlier strict-rank test](../om-dual/corners.md) use the ordinary Hamming setting. The partial upward comparison is from [Hrubeš, Section 3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=20). The new link here is (1) and the forced-zero-scale comparison (6) for the specified physical body.

I checked program and historical semantic matches for partial monotone separation and strict rank, the [ECCC record](https://eccc.weizmann.ac.il/report/2019/034/) and journal text, and citation results under DOI `10.1007/s00037-020-00196-6`. The semantic history warned of staleness. The S2AG CS snapshot through 10 November 2026 returned two citations and 26 references, with Crossref links through July and an arXiv supplement through 29 December. I did not compare every edition. The [prior source limitations](dimension.md#checks-provenance-and-remaining-issue) apply. Independent review and priority are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/marked.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Marked.lean")
node graph/github_math.cjs "$d/marked.md"
```
