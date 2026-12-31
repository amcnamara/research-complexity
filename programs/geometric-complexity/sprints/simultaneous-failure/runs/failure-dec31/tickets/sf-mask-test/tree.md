# Fixed parent coefficients and both marginal equations on every branch at subcubic row count

**RED structural counterexample, hand proof.** The [unrestricted question](../../../../SPRINT.md) stays **Open**. The same two nonnegative tables can pass **every branch at once** at a combined row count $`o(ptm)`$. They pass the mismatch exposures, all signed parent comparisons, and simultaneous small perturbations in every normal direction of those exposures. Each table has one column per sample, fixed before any test. There is no choice of witnesses for these implications alone that forces a cubic row count.

**The scope matters.** These are diagnostic columns on the one-selector root. Section 4 specifies the simultaneous price set proved here. It contains a relative neighborhood of the positive mismatch at each step. It omits part of the normal cone. In fact the same columns force cubic cost under a boundary test in Section 6, for **any** choice of nonnegative records. This gives neither a lift of the bodies nor an example against the cubic conjecture.

## 1. Which inference fails

Write $`C_n`$ for the hull of the binary singles and distinct pair products $`v(w)`$, $`D=n(n+1)/2`$, and $`p=t=m=N=\lfloor n/3\rfloor`$. Genuine lifts of $Q$ and $`C_n+Q`$ cost $`a,b`$ physical inequalities, with arbitrary reals, free equations, affine outputs, unbounded fibers, sharing and redesign allowed. Both must work at every real price. The [prefix argument, §§3–4](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and [the fixed parent equation (4)](../sf-residual/proof.md#the-common-faces-and-the-parent-equations) at `f06d6b72acf956fde53a312a6ce743da235c142e` give the tests considered here. The [continuations obstruction, §5](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` allowed a prescribed family before choosing the tree. No such family is specified here.

At time $h$, a mask $`\alpha\in\{0,1\}^p`$ requires $`x_h=\alpha_j`$ at selector $j$. In the prefix report's signed example, a translation with current mask $`\beta`$ gives the payload difference $`(x_h-\beta_j)e_k`$. On that translation the coefficients for child $`\alpha`$ must give $`(x_h-\alpha_j)e_k`$. Take $`\beta_j\ne\alpha_j`$ and $`x_h=\beta_j`$, with all preceding bits matching. Every current difference of that example is zero while the required vector is nonzero. The example also supplies no simultaneous negative record or support multipliers. This is a failure at a sibling in the **same parent**.

If the full tree tests below forced $`ptm\le C(a+b)`$ with an absolute constant, they would contradict $`a+b=o(n^3)`$ on the very sequence being tested. Applying them after [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at $`a+2b`$ would give $`a+b\ge ptm/(2C)`$. We disprove the implication **from the stated tests to the row count**. No assertion about existence of the hypothetical cheap sequence enters the counterexample.

## 2. One array before all prices

The root words are $`w=(e_j,x,y,0)`$ with a single selector, arbitrary binary controls $x$ of length $t$, arbitrary binary payload $y$ of length $m$ and zero spare bits. Use all of them, including every suffix. A negative column is indexed by **independent** controls $`\beta_j`$ and payloads $`z_j`$ for every selector. The two displayed lists are

```math
 q=2\sum_{j=1}^p v(e_j,\beta_j,z_j,0),\qquad
 q+v(w)\quad\text{for every pair }(q,w).
```

Thus the negative list is fixed across all probes and the positive list is the entire Cartesian product. The selector times control and selector times payload coordinates identify the negative index. Parity identifies the added word in the positive display. The argument also works linearly on mixtures of the recorded columns. It does not require choosing a new representative for a price. There is no assertion for words outside this root or translations outside the given list and its mixtures.

For either list, evaluate a word expression by adding its values on the constituent words with the displayed multiplicities. Write $s$ for the selector bits and $`d=(s,x,y)`$ of length $`r=p+t+m`$. The visible readings include

```math
 Y_j=s_jd,\qquad V_h=x_hd,\qquad
 B_{h,\alpha}=V_h-\sum_j\alpha_jY_j,\qquad
 M_{h,j,b}=s_j\big(b+(1-2b)x_h\big),\quad b\in\{0,1\}.
```

Repeated bit squares denote singles. All are linear in the display. The individual mismatch uses a bit $b$ only in its subscript and formula here. Write $`M_{h,\alpha}=\sum_j M_{h,j,\alpha_j}`$. Its zero columns are exactly those on which **all** constituents match. On the negative side this fixes the current mask of $`\beta`$. On the positive side it additionally fixes the current control of the added word at its own label. Every assignment of masks to distinct controls has common zeros on both sides. Restricting these columns defines a single tree, with no advance choices based on later masks. Even the order of distinct controls can vary.

At any prefix the directions in the payload components of $`Y,V`$ satisfy exactly the previously imposed relations $`B=0`$ on both lists. To see surjectivity, vary one selector's negative payload bit holding its controls fixed. This supplies the unit selector change scaled by two, together with its control multiples. Taking the difference of such changes with one free control flipped supplies the corresponding pure control change. These span the required directions. Holding the added word fixed gives the same proof on the positive side.

## 3. The simultaneous cancellation identity

Take the largest integer $`L\ge1`$ with $`(2L)^{L2^L}\le r`$, for large $N$. Thus $`L\to\infty`$ and $`L\le N`$. Partition selectors and times into groups of at most $L$ apiece using $`\lceil N/L\rceil`$ groups in each bank. Work in one rectangle of a selector group $G$ and a time group $H$. An event $`e=(h,\gamma)`$ has $`h\in H`$ and $`\gamma\in\{0,1\}^G`$. Denote their set by $E$. Let $`V_{h,G}`$ be the contribution to $`V_h`$ from constituents whose selectors belong to $G$. This is a column statistic. Only its sum over groups has to be visible.

**Indices.** Use all strings with one digit modulo $`2L`$ per event. Repeat the entire grid the least positive number of times making its length $P$ at least $`2r`$. A string index $i$ includes its repetition number. Then $`2r\le P\le3r`$ since $`(2L)^{|E|}\le r`$. The slice $`S_e`$ consists of indices with $`i_e=0`$. For the given negative index mark the event $`(h,\beta_{\cdot h}|_G)`$ at each time in $H$. The union of their slices occupies at most $`|H|/(2L)\le1/2`$ of all indices.

Fix an $`r\times P`$ matrix $A$ any $r$ of whose columns are independent, for instance powers zero through $`r-1`$ at distinct real numbers. For each $`\beta`$ fix one linear right inverse $`T_\beta`$ supported outside the marked slices. There are at least $r$ available positions. These choices are part of the two tables, indexed by the translation, independent of every query. Use the **same** right inverse on both sides and for every word added to that translation.

**Signed observations.** Record the scalar entries of the following length $P$ arrays, with one array for each indicated index.

```math
 Z_j=T_\beta Y_j\quad(j\in G),\qquad
 U_h=T_\beta V_{h,G}\quad(h\in H),\qquad
 R_k(i)=\sum_{f\in E} W_f(i+k{\bf e}_f)\quad(0\le k\lt 2L),
 \qquad (1)
```

where $`W_{(h,\gamma)}=U_h-\sum_{j\in G}\gamma_j Z_j`$. The index shift adds $k$ to just digit $f$ modulo $`2L`$, preserving the repetition number. The $`W_f`$ are expressions, with no separate observations.

**Fixed coefficients.** For each $e$ and each $`i\in S_e`$ the identity

```math
 W_e(i+k{\bf e}_e)
 =R_k(i)-\sum_{f\ne e} W_f(i+k{\bf e}_f)                              \qquad (2)
```

uses only entries of (1) on $`S_e`$. In the subtracted terms, shifting $f$ preserves digit $e$. As $`i,k`$ vary, the left side covers every index once. Applying $A$ reads $`V_{h,G}-\sum_{j\in G}\gamma_jY_j`$. This is an identity on arbitrary arrays $`Z,U`$ with the indicated definition of $R$. In particular the coefficients are fixed on both complete lists, including **every** off-winner translation. Adding over groups gives $`B_{h,\alpha}`$ for the full mask. Neither the coefficients nor the slice is chosen with knowledge of a continuation.

**Zeros.** Put $`M_e=\sum_{j\in G}M_{h,j,\gamma_j}`$. On a column with $`M_e=0`$, the event is marked, so all $`Z,U`$ vanish on $`S_e`$. Moreover $`V_{h,G}=\sum_{j\in G}\gamma_jY_j`$ by matching, so the common linear right inverse gives $`W_e=0`$ everywhere. In (1) all other shifts stay in $`S_e`$ when evaluated there. Consequently every observation used in (2) is zero throughout this child. This includes translations with any later masks.

## 4. Nonnegative margins and the exact price scope proved here

Index the signed observations by $i$ now including rectangle, array and string index. Denote their values by $`r_i`$ and write $`I_e`$ for **all** observations in the event's rectangle on its slice. Record $`r_i^+=\max(r_i,0)`$ and $`r_i^-=\max(-r_i,0)`$ as two nonnegative rows. Take a common $`\eta\gt0`$ so small that $`\eta\sum_{i\in I_e}|r_i|\lt1`$ on every column in both lists and every event. This is possible by finiteness. Record one more row per event,

```math
 P_e=M_e-\eta\sum_{i\in I_e}(r_i^++r_i^-).
```

This is nonnegative. When $`M_e=0`$ use the zeros just proved. Otherwise $`M_e`$ is a positive integer. Also record the $`2pt`$ individual mismatches and the $D$ nonnegative displayed coordinates on each side. These last coordinates make the output reading explicit. Every row on each list is counted.

For any $`h,\alpha`$, summing the following identity over the selector groups with $`\gamma=\alpha|_G`$ gives the full mismatch on each side with the **same nonnegative coefficients**.

```math
 M_e=P_e+\eta\sum_{i\in I_e}(r_i^++r_i^-).                              \qquad (3)
```

Thus the two readings at $`q+v(w)`$ and $q$ differ by precisely the target mismatch at $w$. This equality does not require matching. The same marginal statement holds for every signed $B$ by (2) using $`r_i^+-r_i^-`$. In particular, changing the added word from zero payload to unit $k$ gives $`(x_h-\alpha_j)e_k`$ on the payload coordinates even if the translation selects another mask.

Here is the full simultaneous cone certified by these identities. Work with losses, equivalently negating the price for support. Take finite sums

```math
 L_*=\sum_{h,j,b}\lambda_{hjb} M_{h,j,b}
       +\sum_e\rho_e M_e+\sum_{h,\alpha} u_{h,\alpha}^{\top}B_{h,\alpha},
 \quad \lambda,\rho\ge0.                                                \qquad (4)
```

For signed vectors $`u_{h,\alpha}`$ let $`c_i`$ be the **total** coefficient of $`r_i`$ in the final sum using the fixed expressions (2) followed by $A$ and summation over groups. Allow any such decomposition satisfying

```math
             |c_i|\le\eta\sum_{e:\ i\in I_e}\rho_e
             \quad\text{for every }i.                                   \qquad (5)
```

Indeed the two coefficients after substitution in (3) are the right side of (5) plus and minus $`c_i`$. This proves nonnegative identities on the entire domain. For a support test with zero minimum require a zero on the negative list and a zero on the target root. The product list then has a simultaneous zero. In particular this holds for sums of the indicated exposures along any compatible mask history. On a parent one may also add any form vanishing throughout it. Affine constants disappear upon subtracting minima. The claim concerns this certified set, with no maximality assertion for alternative expressions in the tables.

At any step with positive individual mismatch weights $`w_j`$, take $`\rho_e=\min_{j\in G}w_j`$ on the chosen event of each group, paying the remaining weights individually. All sufficiently small signed changes by $`u^\top B_{h,\alpha}`$ obey (5) strictly on the used slices. The positive coefficients of the residuals in (3) ensure that zeros still require every constituent to match. This is a relative neighborhood in the whole normal space of the specified child inside its parent. Indeed on the target parent substitute the already fixed controls by their selector expressions. A displayed affine form becomes a sum of a label constant, label-dependent linear terms in the free bits and common pair terms in those bits. If the form vanishes at $`x_h=\alpha_j`$ for **every** setting of all other free bits, subtracting that restriction leaves

```math
              (x_h-\alpha_j)\left(a_j+\sum_{\ell} b_\ell d_\ell\right)
```

on label $j$, with the sum over the other free bits. These forms are exactly in the span of the displayed comparisons, using the selector components for the $`a_j`$. This restriction also holds by addition on the matching constituents, with the constant normalized separately by the total multiplicity. Both lists work for the same changes. No fixed perturbation radius as $N$ grows is asserted.

On each parent take the span of differences of its recorded columns. The same fixed equations hold on this entire space. All used rows vanish on the child. Dropping rows already identically zero on the parent leaves an expression on the newly zero rows. These new row sets are disjoint along every history. Off-parent columns too obey the original unshortened expressions. This proves the claims without choosing a basis of pivots, a preferred terminal translation, a set of sibling witnesses or a menu of future masks.

## 5. Total cost, padding and scope of redesign

There are at most $`4L`$ arrays of length at most $`3r`$ per rectangle, each split in two, and at most $`L2^L`$ residuals. The cost per side is at most

```math
 c_N=\lceil N/L\rceil^2(24Lr+L2^L)+2pt+D
      =O(N^3/L+N^2)=o(ptm).
```

Here $`2^L\le r=3N`$. This counts **all** positions once before any history. Even on the same columns, changing every record and then minimizing the number of positions subject to these tests can only decrease that minimum. Any conclusion from these tests alone, including one optimizing over all witnesses on the supplied records, must allow these counts.

The same identities survive ordinary padding on the lists. Write $`s^-(q)`$ and $`s^+(q,w)`$ for the nonnegative columns. At a padded negative column $`q_1+q_2+v(w_2)`$ use the concatenation of $`s^-(q_1)`$ and $`s^+(q_2,w_2)`$. At its translate by $`v(w_1)`$ use the coordinatewise sum $`s^+(q_1,w_1)+s^+(q_2,w_2)`$. The common coefficients give both marginals and the same zeros under restriction to matching constituents. The cost is at most $`3c_N`$ in total, with every choice of constituents allowed. Equivalent displays may use fixed representatives or mixtures. These are statements about necessary table tests. A proof allowing replacement by genuine lifts can still use facts absent here.

## 6. A price relation that the example must miss

The supervisor pointed out the following common winner and the applicability of [PAYMENT, §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Consider the visible boundary loss on label $j$

```math
        (x_h-\alpha_j)(y_k-\alpha_j)
        =x_hy_k-\sum_l \alpha_l s_l(x_h+y_k-1).
```

It is one exactly for $`x_h=y_k=1-\alpha_j`$ and otherwise zero. It vanishes on the mask child. The negative column $`q_0`$ with **every** control zero and **every** payload bit one at every label has value zero for every $`h,k,\alpha`$. All negative values are nonnegative. Thus on the fixed translates of $`q_0`$ the positive slack at these prices is exactly this binary table.

For clarity apply the fixed parity part of the earlier count. There are $`tm2^p`$ rows and $`p2^{t+m}`$ columns, with a quarter of all entries positive. In an all-positive rectangle let $`u,v`$ count distinct controls and payload positions used by its rows, and $l$ distinct labels in its columns. Each represented label fixes all $`u+v`$ bits across its columns. Each pair allows at most $`2^{p-l}`$ masks, since one column per represented label forces that mask bit. The rectangle area is at most

```math
        uv2^{p-l}\, l2^{t+m-u-v}\le 2^{p+t+m}/8
```

by $`s/2^s\le1/2`$ for positive integers $s$. Each nonnegative row of any supporting record contributes one rectangle because its coefficients and column values are nonnegative. So at least $`2ptm`$ positive rows are needed, regardless of any redesign or preimage choices for these same tests. The same common zero remains available after padding, taking the added word also with zero controls and all payload bits one.

In particular the small tables cannot certify even all arbitrarily close strict perturbations approaching each boundary loss. At fixed size the cone generated by finitely many recorded rows is closed. The losses plus a positive multiple tending to zero of their matching $`M_{h,\alpha}`$ expose exactly the specified child and converge to these boundary rows. A relative neighborhood in Section 4 cannot be extrapolated to that whole set.

**Remaining issue.** Genuine lifts give nonnegative identities at every supporting price, on all lifted feasible points, including the full closed normal cones. Their negative winners can change with $`(h,k,\alpha)`$ as the price leaves a neighborhood. They must handle all target words and all negative vertices at once. Our test uses only the recorded columns and their affine identities, and asserts no characterisation of feasible fibers, no reverse containment and no such global price coverage. The common winner above blocks this particular test data from extending to full support. Obtaining a physical charge when negative winners move remains open. The [reviewed unrestricted lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is unchanged.

This is an author argument about the scope of a lower-bound inference, with no independent review or priority claim.
