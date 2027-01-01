# Exact payment by corrections inside deficit rectangles

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Initial main `c4224ae3583e44f29283d4becf4db24c3fbea759`. The [earlier proof](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd` and its [review](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc` concern contact costs. They are unchanged.

**Result.** On the same comparison body there is a particular polynomial-width contact payment, fixed before any refit, for which the proposed signed correction test is equivalent within a factor of two to exact one-copy width after dilation. In fact one can attain the optimal width using just **nonpositive** corrections, with one correction per deficit term and an explicit support condition (4). This choice of payment uses the whole normal cones. For the original $d$-term barycentric formula, Section 4 identifies an extra requirement.

## 1. The finite test and its exact absorption cost

Use all [direct prices and columns](../../../../TRANSFER.md#1-the-actual-table). Put $`k=3r`$, $`r=\lfloor n/12\rfloor\ge3`$, $`d=\binom k2`$. Write $X$ for the hull of the pair vectors of the masks. Use coefficient space with scores $`w^\top v`$ on $`w\in X`$. The constant and singles are linear readings of $w$. Thus any physical body projects to a coefficient body without increasing lift cost or width (choose vertex preimages). Conversely negate the physical pair slots to realize any coefficient body.

Let $P$ be one such body with $`a=\mathrm{xc}(P)`$. Write $`M_x=w^\top a_x`$ for word loss and $`T_v=h_P(w)-w^\top v`$ for vertex deficit. Use rows $I$ consisting of the vertices of **all closed** winner cells in $X$, including the lower dimensional cells. Equivalently one can lift these tests to laws. Every cell vertex has a vertex preimage in the corresponding cell of laws. Interpolate resulting full rows by one choice of cell and vertex weights for each price. This preserves $M,T$ simultaneously for every column and every dilation, since the support is affine on the cell. All comparisons below include arbitrary positive masses, ties and all losers.

Fix any nonnegative payment $H$ of width $h$ equal to $M$ whenever $`T_v=0`$, with columns $`(x,v)`$. Set $`R=M-H`$ on $I$. Choose one factorization $`T_v=\sum_{i=1}^t c_i(w) f_i(v)`$. Its column factors depend only on $v$. Allow signed outer products summing to $R$, each supported in a rectangle $`c_i(w) f_i(v)\gt0`$ repeated over words. If $`s_i`$ products are assigned to position $i$, put $`s=\sum_i s_i`$. Then for one finite $L$ and either sign,

```math
 \mathrm{rank}_+(LT\pm R)\le t+s,\qquad
 \mathrm{rank}_+(LT+M)\le h+t+s.                              \qquad (1)
```

In fact the two signs together use the **same row factors**. For each occupied position divide the products by its two positive factors on the rectangle and extend by zero outside. The normalized signed sum is $`u(w)^\top z(x,v)`$ in dimension $`s_i`$. All entries are finite. Scale so the column vectors lie in the unit box $`[-1,1]^{s_i}`$. Both signs of these vectors lie in the simplex

```math
 z_j\ge-1,\qquad \sum_j z_j\le s_i .
```

For its $`s_i+1`$ corners $p$ take the rows $`c_i(w)(L+u(w)^\top p)`$. A common finite $L$ makes all nonnegative, even if some positive deficits are tiny. Use as columns the barycentric weights of $`\pm z`$ times $`f_i(v)`$. Unoccupied positions just pay $`L c_i f_i`$. This proves (1) for every sufficiently large $L$. The local bound is sharp by ordinary rank even on a full rectangle, by adding a positive constant matrix to a diagonal matrix with $`s_i`$ positive diagonal entries and one last zero diagonal entry. At one correction this is the two-product absorption of [SWITCH, Section 1](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/signed.md) at `8f94d94153e0097b05c5ed26381531e5541e9a0f`.

Conversely, if $`[LT+R,\ LT-R]`$ has nonnegative width $b$ at some $`L\gt0`$, write $`g_j^\pm(x,v)`$ for its two sets of column coefficients. Replace each by the average of the two signs **and all words**, divided by $L$, to give $`f_j(v)`$. With the original rows this factors $T$. The half differences give $R$ with one signed product per position, supported there since an average of nonnegative numbers can vanish only when all vanish. Thus the minimum $`t+s`$ lies between the minimum concatenated width and twice that width. Compare the [opposite-probe argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. Interpolate the signed and deficit rows together if desired. A signed row can then be nonzero only where the corresponding deficit factor is positive. No new products are required.

## 2. A fixed replacement for every vertex

Say a direction $y$ is safe if $`y^\top a_x\ge0`$ for every word, and let $W$ be the cone of such directions. It contains $`\mathrm{cone}(X)`$. The uniform law is strict for every nonzero word form, since the masks span pair space. Assume **each word form has one weak sign on each entire vertex normal cone** $`N_v`$ of $P$. This assumption concerns geometric directions outside the tested prices too.

The [comparison body](../tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs) has this property. Every word form times $`r(r-1)`$ is integral of one-norm at most $`2d(k+2)^2`$, within the comparison bound. For the original graph the simultaneous offset choice works on the whole space. On $`N_v`$ each convex maximum is affine since their sum is affine there. At a relative interior point take any successful copy. Its endpoint gaps, positive-part violations and terminal norm are affine and nonnegative there and on the cone. Those zero at the point vanish on the cone. Thus all the chosen live integer updates hold throughout with possible collapse of later scales. The first nonzero integer pairing determines the weak sign by the quarter-scale bound. If all vanish, the terminal identity forces equality. This is also [TUPLE (C)](../tp-tuple/tuple.md#3-geometry-needed-on-a-closed-cell) at `27815582f29028e04a66c9dc9cb876ceb2a97056`. Duplicate patterns, overlapping successful copies and ties at clipped digits require no unique decoding.

For every vertex $v$ choose **one vertex** $`u(v)`$ satisfying

```math
 N_v\cap W\ \subseteq\ N_{u(v)}\ \subseteq\ W.                \qquad (2)
```

Take a relative interior point $y$ of $`N_v\cap W`$. Perturb it slightly toward a generic direction strict for all nonzero word forms. A maximizing vertex $u$ there still maximizes at $y$ by finiteness, for sufficiently small perturbation. Its whole cone is safe by the sign assumption. On $`N_v\cap W`$ the nonnegative linear gap $`(v-u)^\top y'`$ vanishes at the chosen relative interior point, hence everywhere on this intersection. This also handles intersection just at zero. Fix $`u(v)=v`$ for already safe cones.

By polar duality each $`a_x`$ is a nonnegative combination of the vectors $`u(v)-z`$ over vertices $z$. Taking $`\gamma\ge1`$ large enough for all coefficient sums gives $`u(v)-a_x/\gamma\in P`$. Therefore one ordinary lift of $P$ supplies the contact payment

```math
 H(w,x,v)=M_x(w)+\gamma T_{u(v)}(w)
          =\gamma T_{u(v)-a_x/\gamma}(w),\qquad
 R(w,x,v)=-\gamma T_{u(v)}(w).                                  \qquad (3)
```

Use fixed preimages and optimal support multipliers, allowing free equations and unbounded fibers. This costs at most $a$ factors. At every actual tie (2) gives equality. This replaces the unit-domination choice of [TUPLE, Section 4](../tp-tuple/tuple.md#4-keeping-every-column) by a choice required to agree on **every safe direction**. Unit domination is unnecessary.

## 3. Refitting the deficit dictionary

Write $`b_P=\min_{L\gt0}\mathrm{rank}_+(LT+M)`$. With the map in (2),

```math
 \begin{aligned}
 b_P
  &=\min_{\tau\gt1}\mathrm{rank}_+\big[\tau T_v-T_{u(v)}\big]_{v}\\[0pt]
  &=\min\left\{t:T_v=\sum_{i=1}^t c_i f_i(v),\quad
    c_i,f_i\ge0,\quad f_i(u(v))\gt0\ \Longrightarrow\ f_i(v)\gt0
       \text{ for all }i,v\right\}.                               \qquad (4)
 \end{aligned}
```

The first minimum allows only nonnegative tables. Thus using this **fixed** contact payment the minimum signed cost $`t+s`$ lies between $`b_P`$ and $`2b_P`$. The lower bound follows by (1) at $`L\gt\gamma`$ and the first line of (4). The upper bound uses the second line with corrections $`-\gamma c_i(w) f_i(u(v))`$. They fit the paid rectangles individually and all have the same sign. Increasing the scale absorbs these by column subtraction alone. There is no term charge hidden by small coefficients.

Here are details of (4). By the [DUAL cone test](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`, $`b_P`$ equals the minimum homogeneous lift size for a polyhedral cone $C$ with

```math
 (w,h_P(w))\in C\quad(w\in X),\qquad
 C\subseteq\{(y,t):t\ge h_P(y)\},\qquad
 (y,h_P(y))\in C\ \Longrightarrow\ y\in W .                     \qquad (5)
```

Indeed use a nonnegative row variable and all the column equations for $`y^\top a_x+L(t-y^\top v)`$. The zero word gives the epigraph. Conversely at each of finitely many cone generators the inequalities hold at all zero deficits. Choose a common large $L$ at the remaining pairs, including both signs of any lineality basis among the generators. Homogeneous duality expresses each column by the lift slacks. This proves the equivalence, with no exchange of an infinite minimum gap and a limit.

The same argument works for $`\tau(t-y^\top v)-(t-y^\top u(v))`$. On (5) a zero first deficit forces a zero second deficit by (2). In reverse, at a maximizing $v$ the expression is at most $`(\tau-1)(t-h_P(y))`$, so it forces the epigraph. At equality the replacement wins, forcing safety. This gives the first line of (4). For its second line, the displayed support inclusions permit a common $`\tau\gt1`$ by taking maxima of finitely many positive ratios. Conversely, from columns $`D_v`$ of a factorization of the difference take

```math
 f(v)=\tau^{-1} D_v+(\tau(\tau-1))^{-1} D_{u(v)}.
```

Since $`u(u(v))=u(v)`$, these columns give the exact deficits with the same rows and the stated inclusions. The [free-scale face criterion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-contacts.md) at `d7d32588790c955818066eabb5ff85c142033ed8` and [minimal supports](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-supports.md) at `a281f1837ad7006b191c79271a20432d1a51d2c3` already supply the general comparisons. The sign fan fixes a single idempotent list map in advance and makes its exact residual cost the joint width on this very body.

## 4. Keeping the original barycentric formula

Let $`Z_v`$ be the matrix of the $d$ chosen simplex corners at vertex $v$, and $`\alpha(w)`$ the shared color coordinates in [the original formula](../tp-escape/flags.md#2-a-common-row-map-from-flags). Now $`R=y^\top a_x-a_x^\top Z_v\beta`$ at $`y=w,\beta=\alpha(w)`$. If there are $t$ deficit terms and $s$ signed corrections for **that** formula, a cone of lift cost at most $`t+s+d`$ contains all $`(w,h_P(w),\alpha(w))`$, has $`t'\ge h_P(y),\beta\ge0`$ at every $`(y,t',\beta)`$, and satisfies

```math
 t'=h_P(y)\ \Longrightarrow\ y=Z_v\beta
            \quad\text{for every winning }v.                      \qquad (6)
```

Use (1) with both signs at once and all column equations, adding $`\beta\ge0`$. Averaging the equations gives the epigraph, and the pair words recover every coordinate in (6). Interpolation works because $`\alpha`$ is affine on each closed cell. Conversely any such cone of lift cost $p$ gives concatenated width at most $p$ at a common large dilation by the same finite-generator argument, hence $`t+s\le2p`$. In particular **every contact in (6) belongs to the genuine cone of pair moments**, since all the columns of every $`Z_v`$ are genuine prices. This is stronger as a constraint than requiring just the word inequalities in (5). No separation of their optimal costs follows from that observation alone.

These comparisons are structural on the prescribed direct table. They neither bound the unrestricted virtual price from above nor supply a polynomial solution for the direct table. Independent review and priority remain open.
