# An exponential price for switching among affine rules

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** On the [actual grid](../../../../MODEL.md#the-registered-test), let $u$ be the nonnegative width of the remainder in **any** payment $`\sum D_{ib}=\mathbf1+E`$. A menu of $M$ affine rules for the total, sharing its answers up to scale across a few names of each tested array, must satisfy

```math
 M\,2^l (u+2d+2)\ \ge\ (3/2)^r. \qquad (5)
```

Each rule may ignore $l$ entire edges when their decoded values change. The precise tests follow. The choice of rule may be arbitrary on each array. In particular a polynomial menu with $`l=o(r)`$ is impossible at polynomial cost even with unlimited signed ranks. The [full-grid normal forms](fields.md) show why neither reuse across duplicate names alone nor rank one on every directed slot suffices for this lower bound. The remainder products in (5) can be arbitrary. Only the **sum** of the signed terms must obey the indicated tests.

## Hypotheses on a small part of the table

Keep $`w=dJ`$, use $`S=2^{w-2}`$, and write $`\mathbf 1`$ also for the all-ones edge array. Choose $r$ active labels and $r$ more as fillers. For each subset $A$ of active labels take the clique on $A$ and the first $`r-|A|`$ fillers, with edge vector $`v_A`$. The test rows are names of

```math
 Z_A=\mathbf1+S v_A.
```

These arrays are genuine. The all-ones array is a positive multiple of the uniform clique average. Every coordinate is odd and below $`2^{w-1}`$. We use nonnegative odd arrays $T$ with entries below that same bound and a strictly negative cut loss as columns. Denote the positive and negative unsigned fields of a coordinate by $`a,b`$.

One rule $g$ specifies a set $I$ of at most $l$ edges. For a row assigned to it, take columns decoding to $T$ that agree with $`Z_A`$ on $I$, and require the canonical fields $`(T_i,0)`$ there. Use **all** names of the remaining column coordinates. On the row side use the canonical name and the following additional names, changing one coordinate outside $I$ at a time. At its value $z$, for every $`1\le j\lt w`$ take the pair of encodings $`(a,b),(a-1,b-1)`$ in each of the two cases

```math
 a=\begin{cases}2^{w-1} & j=w-1,\\[0pt]2^{w-1}+2^j& j\lt w-1,\end{cases}
 \quad b=a-z,\qquad\text{or}\qquad b=2^j,\quad a=b+z.
```

All fields fit. There are at most $`1+4d(w-1)`$ probes including the canonical row.

For each rule and column string $y$ let $`L_{g,y}`$ be a real affine function of the raw row bits outside $I$, with $`L_{g,y}(y)=0`$. It is fixed for the rule and column. Require the following for all test rows with that rule, on the indicated columns.

1. At each row string $x$ among its probes the total payment is $`\alpha_x L_{g,y}(x)`$ for some $`\alpha_x\gt0`$ independent of $y$.
2. At a **fixed array** $`Z_A`$, the vectors of total payments across the indicated columns are proportional by positive scalars across its probes.

The second condition holds in particular if the total depends only on decoded row data. The first holds for any menu of column-dependent weights on the directed rectangles outside $I$ with a common positive row scale. No relationship between distinct rules or between the two directions is required. Terms on $I$ vanish for the selected pairs since their bits agree. The hypotheses do not impose a model on the other pairs, on fractional points, on the products paying $E$ or on which rule is chosen. One can also choose exceptional coordinates adaptively from all sets of size at most $l$ by multiplying the menu size by $`\sum_{j\le l}\binom dj`$. In particular for an initial polynomial menu this still excludes polynomial price when $`l=o(r/\log r)`$.

## What the probes force

Split each rule by the common pattern on $I$. There are at most $`M2^l`$ groups since every coordinate of $`v_A`$ is binary. Fix one nonempty group, drop $g$ from the notation and use the same column list for all its rows. Put $H$ equal to the affine hull of its **binary** vectors $`v_A`$.

If an affine function of raw bits is constant on the probes of a single array, then on **all names of all odd arrays** with the frozen coordinates canonical it is affine in the decoded variables. To see this consider its additive contribution $`f(a)+g(b)`$ on one varying field pair, setting $`f(0)=g(0)=0`$. Let $`u_0=f(1)`$ and $`v_0=g(1)`$. A digit-linear function has the same increment at every positive integer with a fixed number of trailing zero bits. In the first probe pair the positive increment has $j$ trailing zeros and the negative argument is odd. Hence the positive increment is $`-v_0`$. The second forces all high negative increments to be $`-u_0`$. Thus

```math
 f(2k+i)=k(u_0-v_0)+iu_0,\qquad
 g(2k+i)=k(v_0-u_0)+iv_0\qquad (i=0,1).
```

For opposite parities their sum is $`((u_0-v_0)(a-b)+u_0+v_0)/2`$. This works even at a high carry and across both choices of which field is odd.

**Proportionality costs no extra dimension.** Work modulo the linear subspace of readings affine in decoded values on these odd names. If some $`L_*`$ from the column list is nonzero in the quotient, then for each selected $`Z_A`$ and each column $y$ the difference $`L_y-c_y L_*`$ vanishes on the probes for a positive scalar obtained by taking the ratio there. Both hypotheses are used and every total is at least one. The difference is therefore affine in decoded values on odd names. Since $`L_*`$ has nonzero class, the scalar is unique in the quotient and independent of $A$. This affine difference vanishes on the entire affine hull $`\mathbf1+SH`$ when evaluated at odd points.

If that hull contains any tested forbidden array $T$, evaluate successively at **each** allowed name $y$ of $T$. The diagonal condition gives $`0=L_y(y)=c_y L_*(y)`$. These names include all probes of $T$. Thus $`L_*`$ itself would be affine on the odd names, a contradiction. Consequently either no such forbidden array lies in the hull or **every** column rule is affine in the decoded variables there. This argument also covers a group of one point. An empty column list goes directly into the first case.

## One small polytope per group

In the first case take $`P=H\cap[0,1]^d`$. In the second write $`F_y(v)`$ for the affine continuation of $`L_y`$ evaluated at decoded $`\mathbf1+S v`$. Factor $`E(x,y)=b_x^\top c_y`$ with $u$ nonnegative coordinates. Use one canonical probe per row and choose $`\delta\gt0`$ no larger than the minimum of $`1/\alpha_x`$ on these finitely many probes. Intersect $`H\cap[0,1]^d`$ with the projection of

```math
 b\in\mathbb R^u_{\ge0},\qquad \eta\ge\delta,\qquad
 F_y(v)=\eta+b^\top c_y\quad\text{for every selected column }y .
```

At a selected row use $`(b,\eta)=(b_x/\alpha_x,1/\alpha_x)`$. Every selected forbidden grid point fails its own equation. Each resulting polytope $P$ contains all assigned clique vectors and excludes every $v$ in the box for which $`\mathbf1+Sv`$ is an odd forbidden array. Indeed the coordinates on $I$ are fixed throughout $H$. There are at most $`u+2d+1`$ inequalities, with arbitrary equations and no constraint on fiber dimension or boundedness.

## Thin groups still preserve the cut losses

For a test subset $R$ of active labels write $`\ell_R`$ for its unnormalized linear loss. An edge $`ij`$ has coefficient $`1/\binom r2-([i\in R]+[j\in R])/(r-1)+[i,j\in R]`$. Thus $`|\ell_R(\mathbf1)|\le 2d`$ and $`\ell_R(v_A)=g(|A\cap R|)`$ with $`g(j)=(j-1)(j-2)/2`$.

Put $`\tau=2^{-8r}`$ and $`\theta=2^{-12r}`$. For every $`v\in P`$ we claim $`\ell_R(v)\ge-\tau`$. Otherwise choose an affine basis $`p_0,\ldots,p_s`$ from the assigned binary points with $`s\le d`$ and express $v$ in it. Move fraction $`\theta`$ toward their centroid. Round the resulting affine coefficients of $`p_1,\ldots,p_s`$ **down** to multiples of $`2/S`$, adding the lost total to the coefficient of $`p_0`$. The starting coefficients of $v$ could be negative. Nevertheless the rounded point $`v'`$ is $`(1-\theta)v`$ plus a **nonnegative** weighted sum of the basis points of total weight $`\theta`$, since each correction spends less than $`2/S\le\theta/(d+1)`$. Hence $`v'\in P`$. Its entries are multiples of $`2/S`$ and $`\mathbf1+Sv'`$ is odd throughout, positive and below $`2^{w-1}`$. But

```math
 \ell_R(\mathbf1+Sv')/S
 \le 2d/S-(1-\theta)\tau+\theta r^2 \lt 0 .
```

Both numerical bounds follow already from $`w\ge d^3/4`$ and $`r\ge3`$. This contradicts exclusion. The rounding is in the group's own affine hull. No ambient interior or margin assumption on a real lift is needed.

For each group take the slacks at one chosen preimage of each assigned vector. Supporting multipliers for $`\ell_R+\tau`$ and one constant product for its nonnegative minimum give width at most $`u+2d+2`$ for the matrix of these readings. Extend by zero on other groups and add over groups. This pays the **whole** shifted subset table $`g(|A\cap R|)+\tau`$, with width at most the left side of (5).

If that width were below $`(3/2)^r`$, each disjoint pair would receive at least $`(2/3)^r`$ from some single product. For two pairs served by the same product, the product of the two cross readings is at least $`(2/3)^{2r}`$. A single-hit cross would make it at most $`\tau(r^2+1)`$, strictly smaller. Thus each product serves at most $`2^r`$ disjoint pairs by the [valid-family induction](https://github.com/amcnamara/research-complexity/blob/b92deb64da72a62a6992701a229eddcb60643f7e/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition/review.md#why-the-lower-bounds-coincide). Briefly, split the disjoint words at the first position into tails for neither, row only and column only. The latter two families are disjoint. Joining the first to each preserves validity, and the two union sizes sum to at least the original size. Induct from one empty word. All $`3^r`$ disjoint pairs need service, proving (5).


## An unrestricted alternative with two signed products per slot

The following comparison explains why a small menu cannot be assumed. Take the least nonnegative width $`u_*`$ over **all** choices of one real $d$-vector $`q_Z`$ per required decoded array and one $d$-vector $`b_T`$ per forbidden decoded array making

```math
 E(Z,T)=(Z-T)^\top(q_Z+b_T)-1\ \ge0.                               \qquad (6)
```

The arrays include zero on the required side and all negative-coordinate cases on the forbidden side. Every entry depends only on the two decoded arrays. These are comparisons with the [registered prices](../../../../MODEL.md#the-registered-test),

```math
 u_*\le G+1,\qquad \lambda\le u_*+4N,\qquad
 \sigma\le u_*+4N,\qquad p\le u_*+4N .                           \qquad (7)
```

**From an arbitrary grid witness.** Use the pair-coordinate formulation of the [independently checked reduction](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#scope). At cost $`G=a+b`$ take a body $Q$ of lift size $a$ and joint width $b$. For each $Z$ choose a maximizing vertex $`p_Z`$, arbitrary at zero. For $T$ choose a maximizing vertex $`v_T`$ of the same $Q$ and one actual violating word with linear loss vector $`a_T`$. At a negative coordinate one may simply select its endpoints in mode $`00`$. Otherwise use the strict cut. Put $`c=r(r-1)`$, so $`c\,a_T^\top T\le-1`$. Choose

```math
 q_Z=c p_Z,\qquad b_T=c(a_T-v_T).
```

Expansion gives three nonnegative readings,

```math
 E(Z,T)=
 c\big(a_T^\top Z+h_Q(Z)-Z^\top v_T\big)
 +c\big(h_Q(T)-T^\top p_Z\big)+(-c\,a_T^\top T-1).
```

The first uses the **one** joint factorization, selecting columns and multiplying each nonzero row by its mass and $c$. It is zero at zero. The second uses the $a$ lift slacks at one preimage of each chosen $`p_Z`$ and optimal supporting multipliers for $T$, valid with unbounded fibers. The last uses one product. This proves the first bound. The starting witness includes every word, vertex, tie and strict loss. The converse below goes through the full grid and does not try to recover that same witness from selected columns.

**From any vectors in (6).** Write $`Z=\sum_i x_i w_i`$ for the signed place vectors and likewise for $T$. At the directed mismatch $`x_i=j`$, $`y_i=1-j`$ charge

```math
 (2j-1)w_i^\top(q_Z+b_T)
```

on that rectangle and zero elsewhere. This costs at most two ordinary products there, giving the bound on $`\lambda`$. In particular it uses one affine rule per distinct $`q_Z`$ with no exceptions and with exact agreement on duplicate encodings. At polynomial width (5) forces exponentially many such values even if the vectors are unrelated to a supplied $Q$.

For Hamming, the old entry on each rectangle is one. Subtract a common sufficiently small positive $`\epsilon`$ times this directional charge. The result is a sum of two nonnegative products there. Simply split one into halves and subtract $`\epsilon`$ times the row part and column part respectively, bounding their absolute maxima over the finite lists. Add $`\epsilon E`$. This gives $`\sigma\le u_*+4N`$. Adding the $`4N`$ reflected correction terms gives the analogous positive shift at width $`u_*+8N`$ on exactly the same strings.

For $p$ take the box on raw bits and a nonnegative vector of length $`u_*`$ with fixed right factors $`f_T`$ for (6). Introduce a free vector $q$ and variables $`s_i`$. Let $`l_i,h_i`$ bound $`w_i^\top q_Z`$ over required arrays. Use

```math
 s_i\le h_i x_i,\qquad s_i\le w_i^\top q-l_i(1-x_i),\qquad
 z^\top f_T=\sum_i s_i-T^\top q+(Z-T)^\top b_T-1 .
```

Here $z$ is the nonnegative vector, $Z$ is the linear decoding of the box point, and the equations range over forbidden arrays. On required strings take $`q=q_Z`$ and the exact products. On a forbidden string with decoding $T$, the caps give $`\sum_i s_i\le T^\top q`$, contradicting its own equation. This counts $`4N+u_*`$ inequalities including the box. It uses the two upper caps from the grid review. Thus by $`G\le B\le\mathrm{poly}(n)(1+p)`$, polynomial width in (6) is equivalent to polynomial full mixture price. Neither direction assumes a uniform generator of arbitrary real factors. No direct lower rate for $B$ or $V$ follows just from (5).

## Tests and scope

[Profile.lean](Profile.lean) checks the opposite-parity affine reading, sign after a small move and rounding, the correction weights and the two-entry product obstruction. [Fields.lean](Fields.lean) checks the increment and its iteration. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for these six declarations. The quotient, affine hull, factorization, real lift and asymptotic arguments are by hand. [profile.py](profile.py) checks 127 probe ranks through eight-bit fields, 627 rounded affine coordinates including points outside the chosen simplex and 7,225 decoded identities with a segment body. It uses the integrally scaled loss and a correspondingly scaled body. The small array test uses $`r=3`$ and a shorter legal power of two. [fields.py](fields.py) also checks 43,690 odd-coordinate comparisons.

The [valid-family induction of Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) and [slack factorization by supporting multipliers in Braun et al., Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) are established methods. The [concurrent observation test](https://github.com/amcnamara/research-complexity/blob/e1b55ee71c99ef293d7c9a12a6fd75529d60853b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary/views.md) charges low-rank linear observations of the original bits. Here a rule can use all the bits, with a common nonnegative width charged even if each group lies in a different thin slice. The open case is a single inexpensive remainder supporting unrestricted changes of $`q_Z`$ in (6). The proof charges distinct choices without limiting how many choices a small lift can support. No independent verdict or priority claim.

Using the [same index snapshots](active.md) I checked preprint and published identifiers `1307.3543`, `10.1007/s00454-014-9655-9`, `1204.0957` and `10.1287/moor.2014.0694`. The graph had citing items under both identifiers for each paper. S2AG returned no indexed references for these seeds. Crossref and the partial OpenAlex citation samples of 30 December 2026 are incomplete. The locators above refer to preprints v6 and v3, respectively. The probes, rounding within separate affine hulls and comparison (7) are deductions here.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/profile.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Profile.lean")
```
