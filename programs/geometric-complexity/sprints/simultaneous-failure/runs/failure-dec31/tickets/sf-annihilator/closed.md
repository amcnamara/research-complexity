# A price between two mask tests charges the negative rows

**Structural result for [faces](../../../../../../OBLIGATIONS.md), by hand.** The simultaneous signed readings of [the prefix report, (6)](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` do **not** imply cubic cost as a test on fixed columns. This holds even with both nonnegative slack identities for the entire closed cone of each child **on its parent** in one ordered tree. All masks, words, histories, off-winner columns and coefficients coexist. The cost here counts positions in the two numerical records. Section 2 gives a different, cubic **physical** lower bound whenever the negative face has the specified tilted mask slacks. It rules out these same data for a cheap pair. The [unrestricted question](../../../../SPRINT.md) stays open.

## 1. Scope and columns

Write $`C_n`$ for the hull of binary singles and distinct pair products $`v(w)`$, in dimension $`D=n(n+1)/2`$. Consider a nonempty real polytope $Q$ and $`R=Q+C_n`$. Any two lifts cost $`a,b`$ inequalities respectively, with arbitrary real data, equations free, affine outputs, sharing, possibly unbounded fibers and full replacement. Fix $`p=t=m=N=\lfloor n/3\rfloor`$ and $`r=t+m`$. Expose the one-selector root of the prefix report. Words are $`w=(e_j,x,y,0)`$ with selector bits $s$, controls $x$ of length $t$, payload $y$ of length $m$ and zero spare bits. Put $`z_i=2x_i-1`$ for controls and $`z_{t+k}=2y_k-1`$ for payloads. All products below are affine readings of the display, linearized before evaluation. Write $`q[F]`$ for the linear part of $F$ on a translation $q$.

On any actual face, subtract the minimum of a price separately on each side. With any fixed preimages its two loss rows on $q$ and $`q+v(w)`$ differ by the target loss on $w$. Each row is a nonnegative combination of the corresponding physical slacks with coefficients fixed on the **entire** face, by LP duality with an attained minimum. This also holds on faces selected by free equations. A positive coefficient forces its physical row to vanish on all winners. These are the necessary relations tested here. We count one position for each nonnegative scalar function of a column, across all prices. A cost estimate deduced solely from the relations must apply to any records satisfying them.

Here are the negative test columns. Use scales $`A_h\gt 2`$ for controls, strictly decreasing in order, and $`A_g=2`$ for payloads. Section 4 specifies how far apart they need to be for the countertest. For each independent array of signs $`\beta\in\{-1,1\}^{p\times r}`$ set

```math
 q_\beta[s_l z_i]=A_i\beta_{li},\qquad
 q_\beta[z_i]=A_i\sum_l\beta_{li},\qquad
 q_\beta[z_i z_g]=A_g\sum_l\beta_{li}\beta_{lg}\quad (i\lt g).       \qquad (1)
```

Selector singles, selector pairs and coordinates involving spares are zero. These are consistent real vectors by the invertible affine change of bit coordinates. Their differences are root directions. Indeed on the root the singles $`z_i`$ sum the $`s_l z_i`$ over labels, and the free sign monomials of degrees one and two are independent on each label. Take the **whole product** of (1) with all root words for the positive columns. Use the same indices once for both lists, retaining any multiplicities. All equalities extend to simultaneous mixtures of the recorded columns.

For a step $h$, a sign mask $`\alpha_l=2\sigma_l-1`$ prescribes $`z_h=\alpha_j`$ at selector $j$. The negative child fixes $`\beta_{lh}=\alpha_l`$ for every $l$. The positive child imposes both conditions. Iterate for $`h=1,\dots,t`$ on every branch. For each pinned $i$ the selector times spin entries are constant on the negative list of that node. For a still free $g$,

```math
 q_\beta[z_i z_g]=\sum_l\beta_{li}q_\beta[s_l z_g].
```

Two pinned spins also have constant product reading. Substituting the pinned signs on each label and using independence of the remaining monomials proves containment of the negative directions in the target directions at **every** node. The payload projection in [the common projection test](../../reports/2026-12-31-083034-mask-faces.md) even has all the required directions before compression. Flipping one payload sign at one label gives the corresponding selector change together with its control multiples. Subtracting two such changes with just one free control reversed isolates its pure product change. The same holds with the added word fixed. None of this assumes the two records are slack lists of complete lifts.

## 2. A cubic obstruction on these very columns

Use the following losses on the root, with $`h\le t`$, $`h\lt g\le r`$ and $`\epsilon=\pm1`$.

```math
 \begin{aligned}
 M_{hl,a}&=s_l(1-a z_h),\qquad M_{h,\alpha}=\sum_l M_{hl,\alpha_l},\\[0pt]
 D_{hg,\alpha}&=z_h z_g-\sum_l\alpha_l s_l z_g,\qquad
 B_{hg,\alpha}^{\epsilon}=M_{h,\alpha}+\epsilon D_{hg,\alpha}.
 \end{aligned}                                                        \qquad (2)
```

On a word, $`B^\epsilon`$ equals $`c(z_h,z_g,\alpha_j,\epsilon)`$ where

```math
             c(x,z,a,e)=1-ax+e(x-a)z\in\{0,4\}.
```

In particular $`B^+/4=(x_h-\sigma_j)(y_k-\sigma_j)`$ for $`g=t+k`$. Its negative minimizers in (1) have exactly $`\beta_{\cdot h}=\alpha`$, since $`A_h\gt A_g`$. Complementing the mask gives disjoint winners. Thus the supervisor's simultaneous complementary-winner test sees **zero** overlap on these columns. The fixed negative winner in [RED, Section 6](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` is also absent.

**Tilt.** Set $`\rho=A_g/A_h`$. Test the price

```math
             T_{hg,\alpha}= B^+_{hg,\alpha}+(1-\rho) M_{h,-\alpha}.    \qquad (3)
```

Both terms are nonnegative on the target and have common zeros exactly at $`z_h=-\alpha_j,\ z_g=\alpha_j`$. On (1) the normalized negative loss is

```math
 q_\beta[T_{hg,\alpha}]+pA_g
 = A_g\sum_l(\beta_{lh}-\alpha_l)(\beta_{lg}-\alpha_l).                 \qquad (4)
```

Indeed the coefficient of $`\alpha_l\beta_{lh}`$ changes from $`-A_h`$ to $`-A_g`$. Each term is nonnegative, and opposite signs at the two positions give zero for either mask bit. The subtracted minimum in (4) is attained simultaneously for every pair across disjoint banks by setting all signs in the first bank negative and all in the second positive.

**Physical consequence.** Take $u$ earlier controls and $v$ later positions disjoint from them. If an exposed negative face contains (1) and has no smaller minima for (3), **every** lift of the original negative body has $`a\ge 2puv`$. It suffices to have the following submatrix of (4), even with arbitrary positive row rescalings or common translation of the face. Freeze all labels but one at the simultaneous zero just described. Vary all $`u+v`$ signs of the remaining label $j$ and take every choice of $j$. Dividing by $`4A_g`$ gives the binary mask matrix equal to one exactly when the two queried signs both equal $`-\alpha_j`$.

This is the fixed parity count of [PAYMENT, Section 2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`, also used in RED's Section 6. There are $`uv2^p`$ rows and $`p2^{u+v}`$ indexed columns, a quarter positive. Each physical slack contributes a positive rectangle. If its price rows use $`d,f`$ distinct positions in the respective banks and its columns visit $l$ labels, each represented label fixes all $`d+f`$ bits and each price fixes the mask on those $l$ labels. Hence the rectangle area is at most

```math
       df2^{p-l}\,l2^{u+v-d-f}\le 2^{p+u+v}/8.
```

Use $`s/2^s\le1/2`$ three times for positive integers. Covering all positives proves the claim, regardless of the chosen preimages. With controls and payloads this is $`a\ge2ptm`$. Even using only the first and second halves of the controls gives $`a\ge2p\lfloor t/2\rfloor\lceil t/2\rceil`$. In this latter case (3) lies in the **root** normal cone of a deeper prefix with masks $`-\alpha,\alpha`$ at the two steps, the intervening masks arbitrary. The distinction between a price on the root and the same price restricted to a smaller parent is essential.

For the ordinary padded negative face $`Q+R`$ restricted to the corresponding summand faces, fix one label $`j_0`$, require $`\alpha_{j_0}=1`$ and keep that label neutral in (4). Take the other summand at the simultaneous neutral translation plus the word with selector $`j_0`$, earlier signs negative and later signs positive. It wins every retained test. The remaining labels still give $`2(p-1)uv`$ by the same count for **any** replacement on this padded face. Equivalently this bounds the original $`a+b`$ when using the inherited sum lift. This argument requires the stated face data, with the indicated minimizing points. An arbitrary change of summands need not preserve them.

## 3. Which closed cones are simultaneous

On an ordered parent just before $h$, consider **every** price whose minimum on the target parent includes the whole child for $`\alpha`$. Up to a form constant on the parent it is

```math
     \sum_l\lambda_l M_{hl,\alpha_l}+\sum_{g\gt h} d_gD_{hg,\alpha},
     \qquad \lambda_l\ge\sum_{g\gt h}|d_g|\quad\text{for all }l.         \qquad (5)
```

To check this, substitute the pinned signs separately at each label and subtract the common minimum. Each remaining pair of free signs has a coefficient independent of the label. Setting $`z_h=\alpha_j`$ makes the polynomial identically zero on the other signs. Thus all pairs avoiding $h$ vanish, and the constant and linear coefficients are determined except for one mismatch coefficient per label. Minimizing over the other signs with $`z_h=-\alpha_j`$ gives exactly the inequalities in (5). Any form constant on the target parent is constant separately on the negative and positive parents by Section 1.

Use $`|d_g|`$ times the corresponding sign of $`B^\epsilon`$ in (2), and the remaining nonnegative multiples of individual mismatches. All these terms have a common minimum on the prescribed negative child, as well as on the target child. This includes the binary mismatch and its calibrated plus and minus perturbations by $`(x_h-\sigma_j)y_k`$. Indeed

```math
 4(x_h-\sigma_j)y_k=D_{h,t+k,\alpha}-\sum_l\alpha_l M_{hl,\alpha_l},
 \qquad
 2{\bf1}_{x_h\ne\sigma_j}=M_{h,\alpha}.
```

The displayed identities are on root words and hence on directions there. Prices in the relative interior of (5) have strict residual mismatch at every label, selecting exactly the prescribed columns. For every $`g\gt h`$ the extra word zeros of the boundary itself are retained.

More generally take **one** arbitrary free control as the next test on this parent, including on the root. Formula (5) then uses all other free signs. A term with earlier free index $i$ and central index $h$ obeys

```math
                c(z_h,z_i,a,e)=c(z_i,z_h,ea,e).
```

Thus that term uses the forward boundary with mask $`\epsilon\alpha`$ at $i$. It pins that negative mask, independently for each such $i$. All later terms and individual mismatches are compatible with the central mask, so the minima still add. This covers every such **one-step price**, with negative winners allowed to change. It does not give a common negative child across all these tests after reordering. For example fixing only a later mask leaves an earlier negative sign free under the pure mismatch. Its product with the later spin in (1) varies at the later scale, while the target relation with that fixed later mask calls for the earlier scale.

## 4. A counterexample to charging the simultaneous span

The rest of the counterexample concerns just the numerical tests in Section 3. It uses [RED's simultaneous cancellation identity, Sections 3–4](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f`. The change is how much loss is available to pay for each signed residual **at** the calibrated endpoints. A small perturbation argument would leave that question open.

### Splitting one normalized loss

Use $`\delta=0`$ on a negative column and $`\delta=1`$ on its translate by $w$. Abbreviate $`b_l=\beta_{lh}`$. The exact normalized row for $`B^\epsilon`$ is

```math
 \sum_l\big[A_h(1-\alpha_l b_l)+\epsilon A_g(b_l-\alpha_l)\beta_{lg}\big]
      +\delta c(z_h,z_g,\alpha_j,\epsilon).                              \qquad (6)
```

The sum before adding the word is nonnegative, with each mismatch costing at least $`2(A_h-A_g)`$. To avoid paying for a separate word table per mask, split (6) into the following nonnegative entries and a remainder. Use one position $`\delta c(z_h,z_g,b_j,\epsilon)`$ per ordered pair and sign, and one position per control, label and sign $a$,

```math
 K_{hl,a}=\frac{A_h}{2}(1-a b_l)+\delta{\bf1}_{j=l}(b_l-a)z_h.
```

This is zero for agreement and strictly positive otherwise because $`A_h\gt2`$. Take $`a=\alpha_l`$. Partition labels into groups $G$. For $`\gamma=\alpha|_G`$, write $`e=(h,\gamma)`$ and set

```math
 \begin{aligned}
 H_e&=\tfrac12\sum_{l\in G}(1-\gamma_l b_l),&
 Y_l(g)&=\beta_{lg}+\delta{\bf1}_{j=l}z_g/A_g,\\[0pt]
 W_e&=\sum_{l\in G}(b_l-\gamma_l)Y_l,&
 L_e(g,\epsilon)&=A_h H_e+\epsilon A_g W_e(g).
 \end{aligned}                                                         \qquad (7)
```

Use $`Y_l`$ as an $r$-vector with this formula at every index. Expansion shows that (6) equals the common word position plus the sum of the $K$ entries and the sum of $`L_e(g,\epsilon)`$ over groups. In particular $`W_e`$ vanishes identically when the translation agrees on $G$, even if the added word fails. This separation retains **all** extra word zeros at the boundary.

### Simultaneous observations for the remainder

Here is the part of RED's identity needed for (7), with signs as digits of the mask. For large $N$ take the largest $L$ with $`(2L)^{L2^L}\le r`$. Partition the labels and controls into $`\lceil N/L\rceil`$ groups apiece of size at most $L$. For one pair of groups $`G,H`$ take every event $`e=(h,\gamma)`$ with $`h\in H`$ and $`\gamma\in\{-1,1\}^G`$. Use the full grid with one digit modulo $`2L`$ per event, repeated the least number of times giving length $`P\ge2r`$. Then $`P\le3r`$. Let $`S_e`$ be the slice with digit $e$ zero. At each time in $H$ mark the event agreeing with the translation on $G$. The marked slices occupy at most half the grid.

Fix a real $`r\times P`$ matrix $F$ any $r$ of whose columns are independent, for instance a Vandermonde matrix. For each translation fix the same linear right inverse $`T_\beta`$ on both lists supported off the marked slices. There are at least $r$ such indices. On the grid consider the following signed scalar observations, with $`W'_e`$ just an expression.

```math
 \begin{aligned}
 Z_l&=T_\beta Y_l,\qquad U_h=T_\beta\sum_{l\in G}\beta_{lh}Y_l,
       \qquad W'_{h,\gamma}=U_h-\sum_{l\in G}\gamma_l Z_l,\\[0pt]
 R_k(i)&=\sum_f W'_f(i+k{\bf e}_f),\qquad 0\le k\lt2L.
 \end{aligned}
```

The sum uses all events $f$ and shifts only their own digit, preserving the copy index. For $`i\in S_e`$ subtract all terms with $`f\ne e`$ from $`R_k(i)`$. They use only $`U,Z`$ on $`S_e`$. This leaves $`W'_e(i+k{\bf e}_e)`$ and covers every entry once. Applying $F$ recovers $`W_e`$. Thus for the observations $`r_i`$ of $`Z,U,R`$ on that slice, reindexing them by $`i\in I_e`$,

```math
            W_e(g)=\sum_{i\in I_e} c_{egi}r_i.
```

The coefficients depend only on the fixed grid and $F$, never on the column. When $`H_e=0`$, all $`Z,U`$ on the slice vanish and $`W'_e=T_\beta W_e=0`$ everywhere. All remaining shifts stay on the slice, so each used observation vanishes.

### Simultaneous nonnegativity

There is a common finite bound on $`\sum_{i\in I_e}|r_i|`$ independent of the scales $`A_i\ge2`$. Indeed $`|Y_l(g)|\le2`$ and the fixed finite collection of linear maps and shifts depends only on the sizes and signs. Choose a single $`\eta\gt0`$ making $`\eta\sum_{i\in I_e}|r_i|\lt1`$ throughout both lists. Record the two nonnegative parts $`r_i^+,r_i^-`$ once and one more position per event,

```math
               P_e=H_e-\eta\sum_{i\in I_e}(r_i^++r_i^-).
```

It is nonnegative since $`H_e`$ is either zero with every observation zero, or at least one. Fix the scales backwards from the payloads so that $`A_h\gt A_g`$ and $`A_h\eta\gt A_g|c_{egi}|`$ for every relevant $`h\lt g`$ and observation. There are finitely many requirements independent of the new scale at each step. Now

```math
 L_e(g,\epsilon)=A_hP_e+
 \sum_{i\in I_e}\left[(A_h\eta+\epsilon A_g c_{egi})r_i^+
                 +(A_h\eta-\epsilon A_g c_{egi})r_i^-\right].            \qquad (8)
```

All coefficients are positive on these positions. This proves both nonnegative marginal identities with identical coefficients on the full lists. Also include the individual normalized mismatches
$`A_h(1-a b_l)+\delta{\bf1}_{j=l}(1-a z_h)`$ and both signed parts of each displayed coordinate. Equations (5)–(8) now hold simultaneously for all the stated prices, subtracting the appropriate minima. Identical expressions work on both lists since the added word contributes exactly its own loss.

## 5. The quotient, accounting and remaining gap

Subtract the two endpoint readings and divide by two to read $`D_{hg,\alpha}`$. Use the individual mismatch readings with the binary conversion in Section 3. This gives exactly the differentials of (6) in the prefix report at **every** parent column, with a single coefficient vector per comparison. The signed reading annihilates every mixed translation by word difference because the displayed value is additive. All positions used vanish throughout the child, by nonnegativity and attainment of zero there. The same equalities and zeros hold on the respective affine spans. Drop positions already zero throughout the parent. Each remaining position becomes zero for the first time, so along each history it can be charged only once.

In particular sibling differences recover every $`s_l y_k`$ reading, by changing a single mask bit. Together with the zero binary mask, these span all $`(p+1)m`$ readings including $`x_hy_k`$. They are independent on the parent word directions by changing the payload with a chosen selector and either value of the free control. If the coefficient representation were unique on the parent, its dependence on the binary mask would be affine. Every nonzero scalar affine function on the uniform cube is nonzero with probability at least one half, by conditioning on a bit with nonzero coefficient or using constancy. Thus at least $`(p+1)m/2`$ positions in expectation would be needed at that step. The simultaneous records above show why this reasoning fails modulo the common kernel. They supply actual representatives for every sibling and keep the descendant identities available on **all** continuing histories.

There are at most $`4L`$ arrays of length $`P\le3r`$ and $`L2^L`$ additional positions per pair of groups. The count **per list**, including the two parts of each signed observation, is at most

```math
 c_N=\lceil N/L\rceil^2(24Lr+L2^L)+4pt+2tr+2D=o(ptm),
```

since $`L\to\infty`$ and $`2^L\le r`$. For any distribution on paths, the sum of expected newly zero positive positions is at most $`c_N`$. Quotienting by readings still available below a child cannot increase the number of positions in these explicit representatives. Hence even the joint sibling span, with every parent comparison and both marginals in (5), cannot guarantee an average $`\Omega(pm)`$ fresh positions per level. The [continuations test](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` allowed a family fixed before the tree. Here the whole ordered tree is tested without predicting any continuation.

Ordinary padding preserves the numerical countertest as in RED, Section 5. Write $`s^-,s^+`$ for the records. At a negative column $`q_1+q_2+v(w_2)`$ concatenate $`s^-(q_1),s^+(q_2,w_2)`$. At its translate by $`v(w_1)`$ use $`s^+(q_1,w_1)+s^+(q_2,w_2)`$. Common coefficients give the exact normalized sums and both marginals for every choice of constituents. The total is at most $`3c_N`$. All positions are fixed before the tree. Changing the two records and minimizing cost subject to just these tests can only lower that minimum. Changing representatives, pivots or histories on the given records cannot create additional physical positions.

For a hypothetical cheap **genuine** sequence, a proof of $`ptm\le C(a+b)`$ would contradict $`a+b=o(n^3)`$, and a proof on ordinary padding at cost at most $`a+2b`$ would give $`a+b\ge ptm/(2C)`$ on the originals. The necessary tests apply afresh after any replacement. The counterexample rules out deriving that budget from the stated relations alone. It supplies no full feasible fibers, all-price pair or arbitrary-order recursion. In fact Section 2 gives an explicit missing price test even for the fixed order. No common minimizing translation, scale ratios, calibrated submatrix or list of edge directions is assumed to survive a change of bodies. For general negative faces the unproved step is to force enough tight negative entries at some compatible prices, or charge the changing minima on the **same** physical rows.

[Boundary.lean](Boundary.lean) checks eight scalar identities or inequalities, including reversal, splitting, positivity, and the tilt in (3)–(4). All eight print only `propext`, `Classical.choice` and `Quot.sound`. The indexed identities, face geometry, count and quantifiers are hand arguments. No independent review or priority claim.

```sh
P=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-annihilator
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$P/Boundary.lean")
```
