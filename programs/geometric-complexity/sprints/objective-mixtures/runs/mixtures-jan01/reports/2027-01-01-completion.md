# Completing a prescribed set of mixture factors can cost exponentially more

**Supervisor test · mixtures-jan01 · 1 January 2027.** The [opening question](2027-01-01-094251-startup.md) asks whether one can project the factors for the common word and then add all missing columns. A problem persists even if one can choose *any* physical body with the prescribed support on the tested cone. Some fixed lists of row functions require exponentially many negative inequalities. Changing the list removes this added obstruction at linear overhead. The proof below preserves the full mixture continuum and forces the problematic points by strict exposure.

## Statement and its limitation

Use the direct [model](../../../MODEL.md) for sufficiently large $n$. Work in the vector space $U$ of readings on pure masks, extended to mixtures by expectation. This is precisely the space of degree at most two in mask bits, restricted to the layer. Every element has an ambient representative by the constant, single and pair coordinates. Let $`X_x\in U`$ denote the reading of target word $x$, so $`X_x\le0`$ and $`X_0=0`$. An abstract list $`p_z\in U`$ has support $`h=\max_z p_z`$ pointwise. Its full table has columns $`h-p_z-X_x`$. This normalization loses nothing. Take a reference column $`z_*`$ and set $`p_z=T(z_*)-T(z)`$, using the zero minimum at each mixture. The historical subset-only table with widths $b,a$ extends to these words at cost at most $`b+a+k+\binom k2`$ by the model's extra columns.

Start from **any** such full table of width $b$. A dictionary is the list of nonnegative functions of the mixture in a factorization. The coefficients for each column are nonnegative and fixed across all mixtures. Put $`m=\lfloor k/4\rfloor-2`$.

* There is an enlarged example with support $`h'`$, a finite abstract list and a dictionary of width $`b+O(D)`$. If a body $Q$ has the same mixture support and this dictionary supplies **all** columns for every vertex of $Q$ paired with every target word, then $`\mathrm{xc}(Q)\ge(3/2)^m`$. This holds even with complete freedom to choose the column coefficients again, or after discarding the listed points that are never unique winners. Support agreement up to a common linear translation suffices by translating the body.
* If the original example already came from a physical body of cost $a$ with all its columns, the new support admits a physical body of cost $`a+O(D)`$ with width $`b+O(D)`$ **with a different dictionary**. Even for an abstract start, a negative offset factorization of width $a$ remains available at $`a+O(D)`$.

Thus a polynomial or counting-order starting witness, **if one exists**, retains that order before completion. The exponential requirement concerns the specified dictionary. There is no cheap starting witness assumed as fact, separation between the minima, lower bound on $B$ beyond the starting information, or transfer to a full lift. No arbitrary objective is solved. All rows used in the table are genuine mixtures. The additional linear functionals in the proof certify restrictions on the cone of these functions.

## 1. The readings that will obstruct completion

Use disjoint pairs of labels $`i^+,i^-`$ for $`i=0,1,\ldots,m,*`$. For each edge $ij$ on $`0,\ldots,m`$ and the extra edge $`0*`$, take the alternating sum $`D_{ij}`$ of four pure evaluations, choosing one label from each endpoint pair, with signs $`+,-,-,+`$ in order $`++,+-,-+,--`$. Use the same $`r-2`$ fillers in the four evaluations, outside those pairs. These contrasts kill constants and singles and extract the corresponding alternating pair coefficient. For $`t_i=v_{i^+}-v_{i^-}`$ the expansion of the direct price gives $`D_{ij}X_x=-t_i t_j`$, independently of the two mode bits.

Write $E$ for the ordinary edges, $`N=\lvert E\rvert=m+\binom m2`$. For $`A\subseteq[m]`$ take signs $`\sigma_i=2\,1_{i\in A}-1`$, $`\sigma_0=\sigma_*=1`$. Write $`\alpha_{ij}=\sigma_i\sigma_j`$. Fix $`K=10(m+2)^2`$. Use the functional
```math
 w_A=-K\sum_{ij\in E\cup\{0*\}}\alpha_{ij}D_{ij},
 \qquad w_A(X_x)=K\sum_{ij}\alpha_{ij}t_it_j\le C=K(N+1).
```
Equality holds by taking $`t_i=\sigma_i`$. For the mask inclusion probability $`e=\Pr[0^+,*^+\in\mathrm{mask}]`$, we have $`w_A(e)=-K`$ for every $A$. The readings $`w_A(p)`$ as functions of $A$ range over all quadratics, since the plus-plus pair monomials for the listed edges read as $`-K\alpha_{ij}`$, including the constant.

For $`B\subseteq[m]`$ let $`\tau(B)`$ be its analogous edge signs on $E$. Choose $`q_c,f_j\in U`$ for $`j\in E`$ such that
```math
 q_\tau=q_c+\sum_{j\in E}\tau_j f_j,\qquad
 w_A(q_{\tau(B)})=-g(\lvert A\cap B\rvert),\qquad
 g(s)=1-s+\binom s2.                                                   \qquad (1)
```
Indeed expand the right hand side in the constant and signs of $B$ of degrees one and two. Each coefficient is quadratic in $A$, so the preceding surjectivity applies separately. All sign vectors give cube points. Use only the consistent ones $`\tau(B)`$ in the abstract list.

## 2. Force precisely the needed cube points on real mixtures

We give details because hiding the additional cube vertices only at a finite sample would not suffice. Let $`\mu`$ be uniform on masks avoiding simultaneous inclusion of $`0^+,*^+`$. For every subset word of mode $01$ its mean loss is strictly positive. A set of at most three labels admits a disjoint mask and a larger set admits a mask with at least three hits avoiding the forbidden pair. For other modes the losses are sums of individual and pair inclusions with nonnegative coefficients.

Take coordinates $y$ of single and pair probabilities, dimension $`d=k+\binom k2`$. There is an $`\epsilon\gt0`$ such that for $`\lVert y-y(\mu)\rVert_\infty\le2\epsilon`$ the target losses alone cost $`O(D)`$ factors. For each mode $01$ word write the loss as $`c+\ell\cdot(y-y(\mu))`$. Choose $`2\epsilon\sum_i|\ell_i|\le c`$ simultaneously by finiteness. Use the constant and $`2\epsilon\pm(y_i-y_i(\mu))`$ with the corresponding absolute coefficients and residual constant. Outside this box every loss plus a sufficiently large common constant $L$ likewise has width $`O(D)`$, using $`1\pm y_i`$ and a constant. Functions local to a row class can be zero elsewhere.

Translate the old list to include zero, so $`0\le h\lt\delta/4`$ for some large $`\delta\gt0`$. The $f_j$ in (1) can be arranged to attain $`f_j=\delta\tau_j(B)`$ simultaneously at a mixture $`\lambda_B`$ with $`e=0`$ and $`\lVert y-y(\mu)\rVert_\infty\lt\epsilon`$ for each $B$. Use a second disjoint bank of $`m+1`$ label pairs, possible since $`4m+6\le k`$. Center the original $f_j$ at $`\mu`$ by constants and add a large common multiple $M$ of the corresponding centered plus-plus monomials in this second bank. The first bank contrasts annihilate the additions. Perturb $`\mu`$ by the sum of second-bank alternating four-mask measures with coefficients $`\delta\tau_j(B)/M`$, using fillers avoiding both forbidden labels. Choose the initial $f_j$ using first-bank monomials only. The second-bank contrasts change just the specified monomials among the new slots. All four-mask measures have total mass zero and lie on the support of $`\mu`$, so large enough $M$ gives the required genuine probabilities.

Introduce a list of affine functions $l$ of the readings as follows.

* Include zero and $`\pm(y_i-y_i(\mu))-\epsilon`$.
* Include $`\pm f_j-\delta(1+1/(10N))`$ for every slot.
* For each triple of slots $`0i,0j,ij`$ include $`a f_{0i}+b f_{0j}-ab f_{ij}-2\delta`$ for each $`a,b\in\{-1,1\}`$.

Set $`H=q_c+\sum_j|f_j|`$ and put
```math
 d_l=q_c+N\delta-\delta/2+T l+R e,\qquad
 J=h+\max_l d_l,\qquad h'=\max(H,J).                                  \qquad (2)
```
Choose $T$ large enough that $`J\ge H+L`$ whenever any violation $l$ is at least $`\min(\epsilon,\delta/(10N))`$. This follows by boundedness on the simplex and works for any $`R\ge0`$. At $`\lambda_B`$ all tests are nonpositive. For a consistent triple the signed sum in its test is at most $`\delta`$. Thus $`J\lt H`$ and $`q_{\tau(B)}`$ wins strictly there.

Whenever $`H\ge J`$, every magnitude is at most $`\delta(1+1/(5N))`$ and their sum is at least $`N\delta-\delta/2`$. Each magnitude is therefore positive. An inconsistent triple would have sum of magnitudes at least $`3\delta-\delta/2-\delta/5\gt2.1\delta`$, contradicting its test with the first two signs matched. Hence the maximizing cube point is consistent, **including ties with the other part**. The list of $`p_z+d_l`$ and consistent cube points realizes (2) exactly. Strict winners persist at interior mixtures by continuity, including near each $`\lambda_B`$. A body with the same support must contain each such reading. Indeed on an open neighborhood its support equals that linear function, so any winning reading at an interior point agrees on the whole affine hull by taking small steps of both signs.

## 3. The inexpensive dictionary before imposing extra restrictions

For the translated old columns add $`h'-J`$ and $`\max_l d_l-d_l`$ to the old rows. This costs one plus at most the number of guards in new factors. On the cube use
```math
 h'-q_\tau-X_x=(h'-H-X_x)+\sum_j(|f_j|-\tau_j f_j).
```
The sum costs two per slot. On the small box the first term uses the local target factors and $`h'-H`$. Elsewhere use $`L-X_x`$ and $`h'-H-L`$, nonnegative by construction. This covers **all** cube vertices at $`O(D)`$ added width. Restricting to the common word gives the same overhead for negative offsets alone starting with their own factors.

For a physical starting body take the hull of its sum with the guard hull and the entire affine cube, using fixed ambient representatives. Its cost is at most $`a+O(D)`$ by the simplex for the guards, cube bounds and the two homogenized lifts with mixing weights. At zero weight recession outputs vanish by bounded images. Fixed convex interpolation covers all columns. This proves the redesign side.

## 4. Another dictionary of the same order can enforce hidden inequalities

On the abstract list form auxiliary numerical rows indexed by $A$, with entries $`C-w_A(q+X_x)`$ for each listed $q$. These rows have width $`O(D)`$.

For the old translated columns choose $R$ in (2) last. This adds the same $`RK`$ to every auxiliary entry. The other terms are finite linear combinations of the constant and $`\alpha_j`$. Choose $R$ to dominate the sum of absolute nonconstant coefficients plus any constant deficit in every column. Use $`1\pm\alpha_j`$ and one constant as before. Actual exposure at $`\lambda_B`$ is unchanged.

For $`q_{\tau(B)}`$ the entry is
```math
 g(\lvert A\cap B\rvert)+K\sum_{ij}(1-\alpha_{ij}t_it_j).
```
Expand $g$ as $`c_0+\sum_j c_j\alpha_j`$ on the ordinary edges, with $`c_{0*}=0`$. For $`i\in B`$ the single coefficient is $`(\lvert B\rvert-3)/4`$, and a pair in $B$ has coefficient $`1/4`$. Others vanish. Round zero $t_i$ to one, keeping nonzeros, and call the resulting edge products $`\beta_j`$. They are consistent on the ordinary edges after dividing all rounded signs by the rounded sign at zero. Thus $`c_0+\sum_j c_j\beta_j\ge0`$. Add for each edge
```math
 K(1-\alpha_{ij}t_it_j)+c_{ij}(\alpha_{ij}-\beta_{ij}).
```
If the first summand vanishes then the second does too. Otherwise the first pays at least $`K\ge2|c_{ij}|`$. The provisional constant and two sign indicators per edge suffice. This is the local mismatch principle of the [earlier pure table](../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md), here applied to auxiliary rows only.

**Why these inequalities hold on any completion with the chosen dictionary.** Stack the column functions for the real and auxiliary rows, keeping the translated old columns and consistent cube columns in separate blocks. Each block admits a real mixture with every entry strictly positive in that block. For the old block use strict cube dominance. For the cube block use $`\mu`$, where all $f_j$ vanish and the guards dominate. Choose distinct interior open regions with these properties on which $`h'`$ is affine, by finite piecewise linearity.

For each block add one column function equal to its row at a point of the region minus a sufficiently small positive multiple of the sum of its current column functions. This is nonnegative by finiteness. The real row now has a coefficient vector positive on the entire block. Choose another point in the region with the segment inside it, and fix coefficient vectors for both endpoints on both blocks. On the open segment use linear interpolation. At distinct interior parameters add small multiples of a basis of the kernel of the block's coefficient-to-row map, one basis vector per parameter. This preserves nonnegativity by strict positivity on that block. Leave the other block interpolated. Use disjoint segments and keep ordinary nonnegative representations elsewhere. These choices define the prescribed dictionary on the actual simplex.

Every kernel direction of the full coefficient-to-row map now occurs up to scale as a signed combination of real coefficient vectors inducing **zero** on both $`h'`$ and all of $U$, by subtracting the endpoint interpolation. The block kernels span the kernel since column supports are disjoint. Also $`h'`$ is nonaffine by strict dominance of distinct readings. Hence on $`\mathbb R h'\oplus U`$ the functional sending $`h'`$ to $C$ and restricting to $`w_A`$ is a finite signed combination of actual evaluations. This follows because evaluations separate the finite-dimensional function space. Apply that combination to the real coefficient vectors. Its result represents the auxiliary row on the listed columns. It differs from the nonnegative auxiliary representation only by a kernel vector. Correct it by the zero combinations just proved.

Consequently a signed combination inducing the stated functional has a **componentwise nonnegative** total coefficient vector. Any new column $`h'-q-X_x`$ represented by the same dictionary therefore satisfies $`C-w_A(q+X_x)\ge0`$. This argument allows arbitrary nonnegative column coefficients and makes no regularity assumption on the row functions.

## 5. The cost of completion

For each $A$ insert the word attaining $`w_A(X_x)=C`$. Thus $`w_A(q)\le0`$ on every completed vertex and hence throughout its body. All $`q_{\tau(B)}`$ are forced by Section 2, so these valid inequalities have slack $`g(\lvert A\cap B\rvert)`$ there. A lift with $a'$ inequalities supplies width $a'$ on all these rows by supporting multipliers. Even the empty row needs no extra factor. For a valid loose bound add a nonnegative multiple of the constant one, obtained by summing the two optimal certificates at opposite directions of positive width and dividing by that width. The body is not a point by (1). This is the [constant slack argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/cone.md#proof-from-factors-to-prices).

There are $`3^m`$ disjoint entries and single hits are zeros. The [checked rectangle count](../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) caps the contribution of each nonnegative factor at $`2^m`$ disjoint entries. This proves the claimed exponential cost.

In particular the common-word projection itself can fail. Take all $`q\in U`$ with $`h'-q`$ in the nonnegative cone of the dictionary. This is a lift with one inequality per coefficient. Only a basis of the linear equations is needed. Cap the sum of coefficients at a finite level retaining all listed common-word witnesses, at cost one more. The bounded image has exactly the prescribed support. If this budget is below $`(3/2)^m`$, at least one of its vertices fails on another word, regardless of preimages. A smaller starting growth rate than that exponential remains a premise of this particular conclusion.

## Decision and verification

DENSE can change the functions before completing the body. DUAL can test a supplied list by signed combinations that are nonnegative on all its functions, even if every old column passes. Neither licenses a universal separation without control of redesign. The next test is whether the obstruction disappears for a suitably chosen dictionary at the same order **for every abstract start**. This is separate from both width verdicts and from the converse to full support.

The [pair factorization theorem, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) of Braun, Fiorini, Pokutta and Steurer compares a sandwich with its slack rank up to one. Here a single intermediate body must also admit every translate in a prescribed cone of functions. The [earlier pure table](../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) and [earlier mixture obstruction](../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) concern given bodies on changing price lists. Here the actual mixture domain is fixed throughout, and strict winners force the expensive points even under body redesign. Local searches of the published program and a targeted external check do not establish priority. No external complexity or compilation assumption enters the argument.

This is a hand proof at the [opening revision](2027-01-01-094251-startup.md), pending independent check. [Exact replay](completion.py) checked 340 sign expansions, 203,580 payments, 4,164 guard patterns and 12,288 four-mask contrasts. [Lean](Completion.lean) checks seven scalar steps covering both guard estimates, the mismatch inequality and identity, alternating contrast, extraction of a null displacement and the final contact implication. Lean at trust zero with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound`. The dictionary argument, interpolation, exposure, cost and asymptotic conclusion remain outside Lean.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/completion.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Completion.lean")
```
