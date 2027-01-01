# Optimal contact payments can be exponentially expensive to correct

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Use the [finite test](local.md#1-the-finite-test-and-its-exact-absorption-cost) at `7c8060d12869136778151bae7eda932f29499a4b`. Denote the minimum $`t+s`$ there for a signed matrix $R$ by $`\mathcal L_P(R)`$, including the full cost of a refitted deficit dictionary on the physical body $P$. Corrections must fit its positive rectangles. The dictionary itself is repeated over words. No restriction on the signs of the corrections.

**Counterexample.** Set $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom{k}{2}`$, $`m=d-3`$. Add $`O(d)`$ lift inequalities to the [flags body](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`. One resulting body $P$, chosen independently of the cut below, admits a family of payments $`H_f`$ with all the following properties.

* Each uses exactly $d$ nonnegative terms, optimal even against fractional contact covers. The shared row weights are continuous, sum to one and are affine on each closed price cell. For each vertex the $d$ generators are losses at genuine mask mixtures, fixed for every word. The payment is exact on every tie.
* Some payment forces $`\mathcal L_P(M-H_f)\ge 2^{\Omega(d)}`$, even with arbitrary refits and arbitrarily large common dilation. The change from the original payment can be made uniformly as small as desired. The full exact table itself has width at most $`\mathrm{xc}(P)+4\cdot 2^k`$ by paying word columns separately, and a **different polynomial-width** contact payment on $P$ has supported cost at most twice this bound by [the fixed replacement comparison](local.md#3-refitting-the-deficit-dictionary). The extra summands preserve every original weak sign.
* More precisely let $`A,B`$ partition $`\{-1,1\}^m`$ into two nonempty sets, $`f=\mathbf1_A`$, and let $`\sigma_f`$ be the minimum nonnegative rank of the $`A\times B`$ Hamming table minus any one positive constant, over nonnegative results. Write $`H_0`$ for the unchanged flags payment pulled back through the original summand. Then

```math
 \begin{aligned}
 \mathcal L_P(M-H_f)&\ge\sigma_f,\\[0pt]
 \sigma_f\ \le\ \mathcal L_P(H_f-H_0)&\le 2\sigma_f+\mathrm{poly}(n).
                                                                    \qquad (1)
 \end{aligned}
```

Thus the expense of the change itself is sharp up to the indicated costs. In particular it is $`2^{\Theta(d)}`$ in the worst case. The lower bound concerns keeping a prescribed payment and paying its exact residual. It gives no lower bound of this order after redesigning that payment. The cut may be arbitrary. We make no claim that a difficult cut has a short description.

## 1. One patch and the physical summands

Let $`P_0`$ be the original coefficient body with positive score convention, and $X$ the genuine pair hull. Choose $`w_*`$ in a relatively open part of $X$ with a unique winner on $`P_0`$ and in the relative interior of a maximal simplex $S$ of the flag subdivision. Such points exist since the mask pairs span, the vertices are distinct and there are finitely many walls. Use homogeneous coordinates $`\theta_j(w)`$ in the basis of its corners $`z_0,\ldots,z_{d-1}`$, so on the mass-one plane they are affine barycentric coordinates, extended outside the simplex. Write $`\theta_j^*=\theta_j(w_*)`$. For $`1\le i\le m+1`$ put

```math
 r_i=\theta_{i+1}-(\theta_{i+1}^*/\theta_1^*)\theta_1,\qquad
 G=\sum_i |r_i|,\qquad
 D=G-\min\big(\{\theta_j\}_j\cup\{|r_i|\}_i\big),\qquad
 F=\max(G,D),\qquad \psi=F-D.
```

The $`r_i`$ and $`\theta_0`$ are independent coordinates on the mass-one plane. Indeed the sum fixes $`\theta_1`$ once those values are given. The function $`\psi`$ is a tent, positive exactly in the open simplex off all the indicated coordinate walls. It is at most every $`|r_i|`$ and on $S$ at most every $`\theta_j`$. The functions $G,D,F$ are convex homogeneous supports. In particular $D$ is the maximum of all $`G-\theta_j`$ and the sums of absolute values omitting one index. Use common upper variables for the absolute values and bound every such sum by the epigraph height. All coefficients of those variables are nonnegative. This takes $`O(d)`$ inequalities, also for $F$ by including $G$. Duality gives lifts of the support bodies of the same order, as in the comparison proof.

For each sign word $x$ on $m$ positions take a price $`w_x`$ with $`r_i=\epsilon x_i`$ for $`i\le m`$, $`r_{m+1}=\epsilon`$, $`\theta_0=\theta_0^*`$. Choose one $`\epsilon\gt0`$ small enough that all these points lie in the open patch with the original unique winner and all $`\theta_j\gt2\epsilon`$. Thus $`\psi(w_x)=\epsilon`$.

Add the three support bodies of $G,D,F$ to $`P_0`$, along with segments for these hinges (constants use the linear mass):

```math
 [-\theta_j]_+\quad(\text{all }j),\qquad
 [r_i-\epsilon]_+,\,[-r_i-\epsilon]_+\quad(\text{all }i),\qquad
 [\theta_0-\theta_0^*]_+ .
```

This defines $P$. All summands have a fixed vertex component at each vertex of the sum, by strict exposure at a generic direction. On a tie every component must win separately, since deficits add.

For each sign word $y$ let $`v_y`$ use the common old winner, the corresponding signs on $G$ and $F$ with last sign positive, the sum omitting the last index on $D$ with the other signs as specified, and zero on every hinge. This is a vertex. Near $`w_y`$ make $`\theta_0`$ a little smaller, all absolute readings slightly smaller than $`\epsilon`$ and the last strictly smallest. Each selected summand then has a unique maximizing point. At $`w_y`$ all specified choices still win. Each $`w_x`$ is a vertex of its closed winner cell, since the last hinge and the signed upper box hinges give $`d-1`$ independent tight inequalities there. On the whole test matrix the actual deficit is

```math
               T_{v_y}(w_x)=6\epsilon\,\mathrm{dist}(x,y).           \qquad (2)
```

Indeed the hinge and original contributions vanish, and the remaining three each pay $`2\epsilon`$ per mismatch. The tie in the choice of omitted index does not remove any of these columns.

## 2. Changing two weights while keeping the full contact table

Let $`\alpha`$ be the original shared color vector and $`Z_v`$ its corner matrix at the original component of $v$. Then $`H_0(w,a,v)=a^\top Z_v\alpha(w)`$ for a word coefficient $a$. Write $`e=e_0-e_1`$ in color space. At a price $w$ write $`x(w)`$ for the signs of the first $m$ readings with arbitrary fixed tie choices. Use

```math
 \alpha_f(w)=\alpha(w)+\delta e f(x(w))\psi(w),\qquad 0\lt\delta\lt1 .
```

The added term is continuous across every sign wall, since $`\psi`$ vanishes there. It vanishes off $S$. On $S$, $`\alpha=\theta`$ and $`\psi\le\theta_1`$, so the new row vector is a probability vector everywhere.

For each vertex $v$ fix a generic direction strictly exposing it. Let $`y_v`$ be its first $m$ signs, and let $`l_v`$ be the linear coefficient of $`\psi`$ there in the $`\theta`$ basis. The whole closed cone retains these weak signs by the $G$ summand, and

```math
                  l_v^\top\theta=F_v-D_v
```

is the linear score difference of the two corresponding components, agreeing with $`\psi`$ on the cone. The possible linear pieces are zero, one $`\theta_j`$ or a signed $`r_i`$. In particular $`(l_v)_0\ge0`$. If $`l_v\ne0`$, the exposing direction is inside the positive cone of $S$ and normalizes to the interior of $S$. Hence $`Z_v`$ is exactly the corner matrix of $S$, since that is the unique containing maximal simplex. If $`l_v=0`$, then $`\psi=0`$ throughout this cone.

Set $`p_v=f(y_v)`$. At contacts with $v$ we have $`\alpha_f=(I+\delta p_v e l_v^\top)\alpha`$. Indeed in the active case the cone lies in the closure of the simplex cone by the nonnegative hinge tests, and signs agree wherever $`\psi\gt0`$. In the other case both changes vanish. Consequently this map is affine on each price cell. Use the generators

```math
 Z'_v=Z_v(I+\delta p_v e l_v^\top)^{-1}
      =Z_v-\frac{\delta p_v Z_v e l_v^\top}{1+\delta p_v l_v^\top e},
 \qquad H_f(w,a,v)=a^\top Z'_v\alpha_f(w).                         \qquad (3)
```

Take $`\delta`$ sufficiently small for the finitely many denominators to be positive. Every changed corner remains a genuine price. At the first corner $`(l_v)_0\ge0`$ moves it toward $`z_1`$. At any later corner the mean of the corresponding face gives positive mass to every vertex of the first edge. Thus a sufficiently small displacement in either direction parallel to $`z_0-z_1`$ keeps it a convex combination of the same vertices. The coefficients can be chosen uniformly over every cut since there are finitely many linear pieces. Formula (3) proves exact contact payment with $d$ terms. Uniform convergence as $`\delta`$ decreases follows from the finite column set and bounded row functions.

## 3. An obstruction under every deficit refit

Take the mode $00$ word on a label pair present at $`z_0`$ and absent at the other vertex of the first edge. It exists by distinctness and equal mask size. Thus $`a^\top(z_0-z_1)=1/2`$. For $`x\in A`$, $`y\in B`$, the old payment equals the actual loss throughout the patch. The column change is zero and

```math
 H_f(w_x,a,v_y)-H_0(w_x,a,v_y)=\delta\epsilon/2 .
```

Apply [two-sided absorption (1)](local.md#1-the-finite-test-and-its-exact-absorption-cost) to either residual in (1), choosing the sign that subtracts this constant. By (2) a sufficiently large dilation $L$ gives the Hamming matrix minus $`\delta/(12L)`$ after positive rescaling. This proves both lower bounds under **arbitrary** deficit refits. By [Hrubeš, Theorem 2.5 and Proposition 3.1(ii)](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8), some cut has $`\sigma_f=2^{\Omega(m)}`$. Equivalently use [Hrubeš and Talebanfard, Theorem 1](https://arxiv.org/pdf/2105.11996#page=3) and the cube comparison in [Section 1 of the grid argument](grid.md#1-from-any-solution-on-the-grid-to-the-binary-test).

## 4. Charging the entire change from the original formula

For a column put $`c_{av}=\delta a^\top Z_v e/(1+\delta p_v l_v^\top e)`$. Direct multiplication in (3) gives on **every** row

```math
 H_f-H_0=c_{av}\left[
 (f(x(w))-p_v)\psi(w)+p_v\big(\psi(w)-l_v^\top\alpha(w)\big)\right].
                                                                    \qquad (4)
```

To pay the first term, refit the actual $G$ deficit. In its first $m$ positions retain the usual oriented mismatch terms with weights $`2(|r_i|-\psi)`$ in place of $`2|r_i|`$. Keep the last position intact. The remaining table is

```math
              2\psi(w)\,\mathrm{dist}(x(w),y_v).
```

On $`A\times B`$ and its transpose use shifted factorizations of width $`\sigma_f`$ and put back the positive subtracted constant on each block by one product. On the two same-class blocks use the ordinary mismatch terms. Pull everything back by the two sign maps and scale rows by $`2\psi`$. This is an exact nonnegative refit independent of the word. The two restored products permit the entire signed first term of (4) with two corrections. Tied sign choices cost nothing since $`\psi=0`$ there.

For the second term write

```math
 \psi-l_v^\top\alpha
   =(F-F_v)-(D-D_v)+l_v^\top(\theta-\alpha).
```

The first two differences are actual summand deficits. Use ordinary factorizations of width $`O(d)`$ and one signed product per position, multiplying columns by the indicated signed scalars. The last difference vanishes on $S$. Outside it choose the first $j$ with $`\theta_j\lt0`$. Whenever $`l_v\ne0`$, the hinge for $`[-\theta_j]_+`$ uses the zero branch at $v$. Its ordinary deficit term on that branch is therefore positive at this row. On the rows assigned to $j$ expand the last pairing by its $d$ coordinates, using $d$ signed products on that hinge rectangle. This costs at most $`d^2`$ across all exterior pieces, including all losing columns. Use the original lift slacks for untouched summands. This proves the upper bound in (1) on the whole continuum and in particular on the prescribed finite rows.

## What this comparison adds

The [prior residual obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-residual-prior.md) at `0829f647bc093d861a41525689bc48313c1494ca` embeds a hard cut at the level of **restricted** mask prices and omitted old points. Here the price set is unchanged and the body works for every cut. The chosen contact payment is optimal, normalized and continuous on all mixtures. The cut occupies $`d-3`$ independent positions. The change in cost is quantified from both sides using only refits of the actual deficits. The arbitrary choice of the cut is in the row and column functions, which carry no description-length charge in the model. Any inference from small contact width alone to cheap signed repair of that payment fails, even under these additional regularity requirements.

For a different transfer using a nonnegative excess over a signed sum on facet rectangles, compare [PRICE](../tp-price-shrink/supports.md) at `2ff1bdec9ff5e0174e8fdce593b8e7b7ea14078b`. Its centered split also achieves rank plus one for each local absorption. Here the correction is exact with both signs supported through a refit and the comparison applies to a prescribed contact table on actual mixtures. This test leaves [the unrestricted finite-grid price](grid.md) open. Independent review and priority remain open.
