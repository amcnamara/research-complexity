# Two unread levels suffice for every continuous redesign

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Can one use comparisons to pick a list of variable supports and then let **one continuous system** choose the new singleton values and all the other data? There is an obstruction on the full [signed grid](../../../../MODEL.md#the-registered-test). It survives changing the witnessing law, replacing all slots and using either field separately. It depends on exactly which bits the system can use.

## Model and conclusion

Write $R$ for mask size, $`n=3R`$, $`d=\binom n2`$, $w$ for unsigned width and $`N=2dw`$. Set

```math
          L=\lfloor\sqrt{R/2}\rfloor,\quad T=w-4R^6 .
```

Take sufficiently large $R$. The observations are the signs including ties of a fixed library of at most $`2^{L/32}`$ real polynomials of total degree at most $`\lfloor L/16\rfloor`$ in the $`2d`$ **numerical unsigned fields**. Allow arbitrary processing and adaptive probes of individual raw bits. At the end use any one polyhedral system with $s$ physical inequalities, arbitrary equations, projection, real coefficients and possibly unbounded fibers. Fix its coefficients from the transcript alone. Its feasibility test can use every numerical unsigned field affinely. It may use any observed bits again. Unread bits enter only through the numbers. An immediate decision is a constant system. No efficiency restriction on the selector is needed. Include every genuine name and exclude every forbidden binary name. The gap is free.

There is a **single genuine base** depending on the library. On its path the following alternatives hold for any two levels $`0\le a\lt c\lt T`$, where bit zero is the units bit. In either line define $`q=1+m+\binom m2`$.

| Probes at these two levels combined | Necessary on that path |
| --- | --- |
| None | $`s+2q+1\ge 2^{m/12}`$ for $`m=\lfloor L/16\rfloor`$ |
| At most $`10^{-7}R^2`$ distinct bits | $`s+2q+1\ge 2^{m/12}`$ for $`m=\lfloor L^{2/3}/16\rfloor`$ |

Thus at quasipolynomial width one must probe $`\Omega(R^2)`$ bits on **each** of the low $T$ levels except possibly one, hence $`\Omega(N)`$ in total. For whole-level access the first line already forces at least $`T-1`$ distinct low levels. One unread level in the entire input is special. Given every other bit, its bits are affine in the numerical values by subtracting the known parts and dividing by its place value. Every ordinary bit lift then becomes available per transcript.

Here is the corresponding obstruction in the original geometry. Fix any set of the indicated few tested coordinates on these two levels. On all **other levels** fix everything to the base. On the two levels fix just those tested coordinates to the base. In any bit lift containing the required names below the stated price there is a projected point in this section with **both numerical fields on every edge exactly those of a forbidden binary input in this same section**. That name has all the base comparisons. For a correct bit lift the point has to be fractional. One can vary the choice of the two levels and the tested coordinates after the base is fixed. The particular violation may depend on both choices and the lift.

For the bit statement intersect by the fixing equations and project to the numbers. For the selector statement take the system for the base transcript. It suffices in both cases to show that any such numerical polyhedron containing the required points used below also contains the numbers of a forbidden name in the section. All actual binary points in the proof follow that transcript by induction. The proof makes no sign test on fractional bits.

## The available room

I use the author construction of [a common comparison box, including the scale change](../cc-rational-overlap/blind.md#extra-access-to-almost-all-bit-levels) at `f6a20d21ab213853f5d30e6d08e5a158de8574c4`. Its proof up to rounding the base supplies these facts.

* Two markers, $L$ binary variables (axes) with $L$ labels of each polarity per axis, and $`n-2-2L^2\ge R+2`$ fillers. The designated cuts select both markers, every true literal and no filler. Use $`0,1`$ bits $x$ for the axes. A mask with $j$ hits reads $`g(j)=(j-1)(j-2)/2`$ in homogeneous loss.
* Both fields are positive with their lowest $T$ bits clear. The decoded base is a sum of tight masks, each mask tight on **every** designated cut having reserve at least $`H=2^{w-2n}`$. Each field may be increased by any integer below $`2^T`$ without overflow or a sign change in any comparison. Indeed the rounded coefficients and changes cost at most $`(2d+1)2^T`$ per field, below the cited radius $`H2^{-2R^6}`$.
* The [tight span and minor bound](../cc-marginal-coupling/faces.md#all-completions) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` apply to this full $L$-axis cube. If a physical perturbation reads a nonnegative sum of mask losses with total weight at most $`\mathrm{poly}(R)2^T`$, subtract those actual weighted mask columns. The difference lies in the kernel and has maximum norm at most $`\mathrm{poly}(R)2^T`$ for our changes. It can be paid on independent tight masks with signed coefficients at most $`d!\,\mathrm{poly}(R)2^T\lt H`$ in absolute value. This proves genuineness in the original pair space. A negative designated reading alone suffices for a forbidden input.

For example the constant one, one literal and the product of two literals on distinct axes are available mask losses. Take respectively no literal, its opposite or both opposite literals, and pad to size $R$ with fillers. Also use $g$ of any sum of at most $R$ distinct literal labels, again padding with fillers.

## Fitting many copies around the probes

Put $`A=2^a`$, $`C=2^c`$ and $`K=8q`$. Give every literal label $u$ its own distinct filler $`u'`$, possible since $`2L^2\le R`$. For two literal labels use

```math
         e_{uv}+e_{u'v'}-e_{uv'}-e_{u'v}.
```

This trade has every row sum zero. On designated cuts its reading is the product of the literals. Different unordered literal pairs use disjoint physical edges, including their filler edges. A pair is unavailable if any of these edges has either field probed at either level. Each probed bit removes at most one trade.

For two distinct axes call the pair good if **each** of the four polarity patterns still has at least $`L^2/2`$ available trades. Fewer than $`L^2/1000`$ axis pairs fail, since each failure costs more than $`L^2/2`$ probes and $`R\le4L^2`$. Delete axes with more than $`L/8`$ missing neighbors. Fewer than $`L/8`$ axes are deleted by summing missing degrees. Choose $m$ retained reference axes numbered from one, and a separate good pair of retained axes for the constant. There are ample edges for this since $`m\le L/16`$.

Represent the $q$ monomials by the constant and the pairs $`(i,j)`$ with $`1\le i\le j\le m`$, interpreting $`x_i^2=x_i`$. A redirected pair is represented by $`x_i x_v`$ where $v$ is an auxiliary axis assigned to $j$ and adjacent by good pairs to both $i$ and $j$. Require disjoint sets of auxiliaries for different $j$. With no probes keep all off-diagonal monomials unchanged and redirect only the linear terms, using a fresh auxiliary per $j$. For the second line of the table, process each $j$ in turn. Among unused retained axes outside the references and constant pair, some neighbor of $j$ covers at least half the pending $i$ by good edges. Indeed for each pending $i$ there are more than $`L/2`$ available common neighbors. We have discarded fewer than $`L/8`$ axes, each endpoint misses at most $`L/8`$ others, and the total reserved or used is at most $`m+2+m(2+\lceil\log_2 m\rceil)=o(L)`$. Average over candidates. Assign the covered pairs to this auxiliary and repeat. This proves the budget by induction.

Every monomial gets **two banks of $K$ copies**. For $`x_i x_v`$ use positive-positive trades. For the constant a copy uses four trades on its reserved pair, one for each polarity, with the same coefficient. A pair of numerical choices $`(p^+,p^-)`$ for a copy means add these to the two fields on every positive edge of its trade and in reverse order on negative edges. The net coefficient is $`p^+-p^-`$. In addition, for **each** redirected monomial install the fixed penalty

```math
                    KC\, [x_j(1-x_v)+x_v(1-x_j)] .                  \qquad (1)
```

Use $K$ trades with $`(C,0)`$ in each of the two mismatch patterns. A shared auxiliary serves at most $m$ pairs. Thus in the second line the maximum number of needed trades in a single polarity pattern is $`\max(2K,mK)\le L^2/2`$. In the first line there are no penalties on off-diagonal terms. Only the linear term uses the auxiliary of $j$. This costs at most $`2K\le L^2/2`$ in each pattern. In either case different main terms use distinct axis pairs, apart from the four patterns for the constant, and a penalty never competes with the positive-positive pattern. All physical edges can be chosen disjointly. Nothing changes the mass or singleton data. On the subcube given by $`x_v=x_j`$ for each auxiliary assigned to $j$ the penalties vanish and all original monomials are recovered.

## A common section and its genuine points

Write $`M_t`$ for the original monomials. Let $`P_u(x)=\sum_t u_t M_t(x)`$. Intersect the numerical lift by the affine parametrization above with fixed penalties and

```math
    -1\le u_t\le1,\qquad
    (p^+,p^-)=
    \begin{cases}
       (C(1+u_t)/2,C(1-u_t)/2)&\text{first bank},\\[0pt]
       (0,0)&\text{second bank}.
    \end{cases}                                                    \qquad (2)
```

Only the $`2q`$ bounds cost inequalities. All other numerical fields are fixed by equations. These formal points need not be grid points. Two families of genuine corners are needed **in the original numerical polyhedron**.

1. For every $`I\subseteq[m]`$ the section contains the coefficients of
```math
             g\Big(\sum_{i\in I}x_i\Big)
       =1-\sum_{i\in I}x_i+\sum_{i\lt j,\ i,j\in I}x_ix_j.
```
For a zero coefficient take both fields zero or both $C$ in the first bank, averaging the two choices, and use (2) for the other coefficients. To prove genuineness before averaging, start with $`KC`$ copies in weight of the indicated mask loss. For each redirected positive quadratic term replace its second factor and add (1). The change divided by $`KC`$ is a sum of mask losses by
```math
     x_i(x_v-x_j)+x_j(1-x_v)+x_v(1-x_j)
       = g(x_v+1-x_j+x_i)+x_v(1-x_j).
```
For a redirected negative linear term the change before adding the penalty is $`x_j(1-x_v)`$ in these units. Unused penalties are already sums of products. Thus the claim holds on the entire cube, which is needed for the minor bound.
2. In both banks take any choices from $`\{0,C\}`$ in each unsigned position. Require only that the **total signed sum over both banks per monomial** be nonnegative. Then the loss is a nonnegative sum of the actual substituted monomials, constant and penalties. There is no need to undo any substitution. The total realizing weight in either family is $`O(qKC)`$. Every field addition is zero or $C$, so the common reserve argument applies and every such corner is genuine regardless of the law used by the purported lift.

## An integer target on the same path

Suppose (2) is feasible and $`P_u(x)\lt-4q/K`$ somewhere on the reference cube. For each $t$ take the least even integer $`n_t\ge Ku_t/2`$. Thus $`-K\le n_t\le K`$ and $`0\le n_t-Ku_t/2\lt2`$. Form an actual binary name with (1) unchanged. In the first bank take $`(A,A)`$ everywhere. In the second take $`(A,0)`$ on $`(K+n_t)/2`$ copies and $`(0,A)`$ on the rest. All additions use just the two levels without carries. On the subcube its reading at the given word is

```math
                 A\sum_t n_t M_t(x)\le A(KP_u(x)/2+2q)\lt0 .
```

It remains to show that the numerical polyhedron accepts **these exact unsigned values**. Set $`\lambda=A/(2C)\le1/4`$. For each unsigned slot write $b$ for its target and $p$ for its formal value in (2). Give it the residual

```math
                         r=\frac{b-\lambda p}{1-\lambda}.
```

In the first bank $`b=A`$ and $`\lambda p\le A/2`$. In the second $`p=0`$ and $`0\le b\le A`$. Hence all residuals lie in $`[0,C]`$. For monomial $t$ their signed sum times $`1-\lambda`$ is exactly $`A(n_t-Ku_t/2)\ge0`$.

These residuals are a convex combination of corners of family 2. To see this for one monomial, divide by $C$ and complement the minus coordinates. The $`4K`$ entries lie in the unit interval with sum at least $`2K`$. Round the successive prefix sums down after adding the **same** uniform offset in $`[0,1)`$, starting with prefix zero. Their successive differences are bits, have the original means and total at least $`2K`$. There are finitely many outcomes. Undo the complements and scaling and combine across monomials. This is a proof of convex membership, with no sampling performed by a verifier.

Keep the base and penalties unchanged throughout. Mixing (2) with this residual at weights $`\lambda,1-\lambda`$ yields the forbidden name numerically. This also proves the bit claim since all preimages used in the projection satisfy the fixing equations. With only one bank the target might require a zero on a slot where the formal point is positive. Separating the two uses of the copies avoids this even for levels arbitrarily far apart.

## Rank and scope

If no forbidden name is accepted numerically in the section of fixed bits, every feasible $u$ in (2) satisfies $`P_u(x)+4q/K\ge0`$ for every reference word. Use one preimage per first-family point and affine Farkas multipliers for each word. The inequality slacks give $`s+2q`$ nonnegative products plus at most one for the nonnegative constants. Equation terms vanish. This is the usual [nested polyhedron argument, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7). The resulting full subset table is

```math
                        g(|I\cap J|)+4q/K .
```

It is nonnegative and takes $`\rho=1+4q/K=3/2`$ at zero hits and $`\rho-1`$ at one. [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) give nonnegative rank at least $`2^{m/(8\rho)}`$, proving both lines. Compare the [independent entropy calculation](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) at `b68593cc3391d01059190648b0045c729fdae37e`. Here the single additive term is retained.

For any admissible strictly positive common Hamming decrease, the [reviewed grid construction](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) at `0229dcfad04f55ed1f5223e97474fc43c76e6d8e` gives a bit lift at the product count plus $`2N`$. Thus below the corresponding budget it too has the indicated fractional copies. The $`1/2`$ in our subset table is internal to this calculation. There is no assumption on the Hamming decrease. Fractional copies are legal in the original problem. In particular raw bit constraints throughout the lift, further comparisons computed outside the fixed library and unrestricted bit circuits remain open.

[Earlier partial integrality](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/places.md) at `50bd0d435e010c6a9c10c4bb6fe482187eeada09` works at a single level with integral decoded entries. Here the **bits of the forbidden name itself** must be consistent with the observed answers, including the comparisons. [Fixed interactions](../cc-adversary-canonical/fields.md) at `040aa28b0dd568ca367edad2baab4edc6623bdeb` supply several disjoint groups of whole fields for a common violation. Here we allow a different violation per probe set. [The comparison box](../cc-rational-overlap/blind.md) rules out short lists of small supports with one missing level. Here the final LP can use arbitrary continuous overlapping contributions with any valid safety conditions and no support bound. This differs also from [reweighting a specified law](../../reports/2027-01-02-support-laws.md) at `cba1bcd93b31707e9fe1a45b36184c8025604d6c`. No particular law is retained.

## Verification

Run `python3 -B levels.py`. [The replay](levels.py) checks 1,022 correction corners, 2,911 strict rounding tests, 39 routed monomials and 8,192 full-cube readings on 7,168 disjoint physical edges. Its reduced example uses two auxiliaries for one axis and blocks direct products. It checks the perturbations with aligned offsets, without constructing the enormous common tight base. [Levels.lean](Levels.lean) checks the two substitutions, room for interpolation, remaining signed sum, orientation count and strict inequality over active monomials. Use the [command](probe.md#checks-and-comparison) with `Levels.lean`. All six trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The existence, routing, convexity and rank arguments are hand proofs using the cited inputs. Independent review is open.

I checked both cited primary theorem statements. The local [snapshot and limits](probe.md#checks-and-comparison) apply. I searched the program index semantically for bits, decoded fields and shifted disjointness and the academic graph for binary encodings and the common information bound. Reference and citing lists for [the nested result](https://doi.org/10.1287/moor.2014.0694) and its arXiv record and for the [conference](https://doi.org/10.1109/FOCS.2013.79) and [journal](https://doi.org/10.1007/s00453-016-0132-0) identifiers of the information bound are incomplete, especially before 2020. The conference DOI had no local identifier match. I checked it on [the proceedings copy](https://ieee-focs.org/FOCS-2013-Papers/5135a688.pdf#page=1). I did not resolve a separate arXiv edition of that work. Priority is open.
