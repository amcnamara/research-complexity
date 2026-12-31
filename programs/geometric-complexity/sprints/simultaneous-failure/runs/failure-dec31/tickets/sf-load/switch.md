# A packing of actual optimizer changes

**SHARE · [Slack](../../../../../../OBLIGATIONS.md) · hand proof.** The total payment that must switch on over disjoint intervals of use is at least $`ptm/32-b`$. Each positive physical inequality may order its uses separately after all choices. Sorting by its actual multipliers makes every counted switch require a negative inequality that was zero at the start and positive at the end. Negative inequalities can recur. The gap in charging them is stated in Section 5.

## 1. Actual columns and allowed weights

Use the [sprint model](../../../../SPRINT.md). The hull $`C_n`$ records binary singles and unordered distinct pair products $`v(w)`$ in dimension $`D=n(n+1)/2`$. Take any nonempty real polytope $Q$ and $`R=C_n+Q`$ with real lifts of total cost $`a+b`$, counting physical inequalities in the two lists. Affine outputs, equations, arbitrary sharing, unbounded fibers and replacement of the entire lifts are allowed. Both bodies are fixed at every price. Use positive $`p,t,m`$ with $`p+t+m\le n`$.

Use the full one-selector root in [the prefix report](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. Minimize the sum of spare bits plus the squared error from having exactly one selector, imposing the faces $`C^0,Q^0,R^0=C^0+Q^0`$ by equations. Keep **all** $`c=(j,x,y)`$, with selector $`u=e_j`$, controls $`x\in\{0,1\}^t`$, payloads $`y\in\{0,1\}^m`$ and no spare bits set. Write $`v_c`$ for their word images. These are also the observations from a uniform label on full independent control and payload histories.

For every price $`r=(h,k,s)`$, with $`1\le h\le t`$, $`1\le k\le m`$ and $`s\in\{0,1\}^p`$, take the [calibrated boundary](../../reports/2026-12-31-101534-crossing.md) of `a6e611f9e54ef014a7421d09a2ccfb329e09bb63`. In displayed coordinates the cost and its values are

```math
 \begin{aligned}
 B_r&=x_h y_k+\sum_l s_l(u_l-u_lx_h-u_ly_k),\\[0pt]
 G_r(c)&=B_r(v_c)=[x_h=y_k\ne s_j],\qquad
 d_r(q)=B_r(q)-\min_{Q^0}B_r .
 \end{aligned}                                                        \qquad (16)
```

On words this cost and its version with the payload bit complemented add to the control mismatch. The extra zeros are exact. Every required column over $`q\in Q^0`$ and $`q+v_c`$ is fixed across prices. Let $`t_\ell(q)`$ and $`f_i(q,c)`$ be the respective physical slacks. For any optimal nonnegative support multipliers on the two lifts, the identities on the whole parent give

```math
 \sum_i \lambda_{ri} f_i(q,c)
       =G_r(c)+d_r(q),\qquad
 \sum_\ell \beta_{r\ell}t_\ell(q)=d_r(q).                              \qquad (17)
```

Both minima are attained so there is no residual scalar. Each choice of multipliers must work on all other translations, including those selected for other rows.

For each $`r,c`$ choose **any** minimizing translation $`q_{r,c}`$ for $`B_r`$. They can all be chosen differently. A fixed optimizer per price is a special case. At these points the payments $`P_{ri}(c)=\lambda_{ri} f_i(q_{r,c},c)`$ are nonnegative and sum over $i$ to $`G_r(c)`$. Let $`0\le\delta\le1/2`$. Retain a payment only if it is at least $`\delta/b`$ and call the resulting entry $`P'_{ri}(c)`$, using zero otherwise. We have $`b\ge1`$ since the positive body is bounded and nontrivial. At a unit target the retained sum is at least $`1-\delta`$.

At each positive position $i$ put the prices with $`\lambda_{ri}\gt0`$ in **any** order $`r_1,\ldots,r_L`$. Introduce time zero with target identically zero. For $`0\le u\lt v\le L`$ use the following interval amount, with an empty maximum valued at zero.

```math
       w_i(u,v)=\max_{c:\ G_{r_u}(c)=0} P'_{r_v i}(c).                  \qquad (18)
```

A weight $`z_{iuv}\ge0`$ uses that much capacity on slots $`u+1,\ldots,v`$ of this list. Require $`\sum_{u\lt j\le v} z_{iuv}\le1`$ at every slot $j$ of every list. Let $`S_i`$ be the largest weighted sum of (18) with **real starts** $`u\ge1`$. Then

```math
                 \boxed{\displaystyle b+\sum_i S_i
                  \ge (1-\delta)ptm/32 .}                            \qquad (19)
```

The bound is uniform in all choices, including orders. The maximum is attained on disjoint intervals in each list. Two intervals may meet at an end that is the open start of the next one. Nothing requires a single price order across physical positions.

## 2. One nested family costs at most eight

Consider any finite list of distinct prices in any order and decreasing sets of columns $`A_v`$ with $`G_{r_v}=1`$ on $`A_v`$. On the column space use the measure $`\mu`$ that counts labels and averages uniformly over both words. It has mass $p$. I claim

```math
                    2^{-p}\sum_v \mu(A_v)\le8.                       \qquad (20)
```

Ignore empty sets. At time $v$ write $H,K$ for the numbers of distinct control and payload indices used up through that time, and $J$ for the number of labels still occurring in $`A_v`$. Each column there passed every previous test. At each of its labels, all $`H+K`$ tested bits are therefore fixed. Thus $`\mu(A_v)\le J2^{-H-K}`$.

Fix any triple $`(H,K,J)`$ that occurs, and use its last occurrence. One surviving column for each of its $J$ labels fixes those $J$ mask bits at **every** earlier price with any given pair of indices. There are at most $`HK2^{p-J}`$ such prices up to and including this last occurrence, since no price is repeated. In particular the number of times with that triple is bounded by this number. Its contribution to (20) is at most $`HKJ2^{-H-K-J}`$. The sum over all three positive integers is $`2^3`$. This extends the fixed-rectangle count of [PAYMENT, Section 2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` to changing nested supports.

## 3. From interval charges to nested supports

Fix a list and suppress $i$. Allow time-zero starts for the moment. Let $`D_v`$ be the largest total amount from disjoint intervals ending at or before $v$, with $`D_0=0`$. The list is finite. These values increase weakly, and appending one interval to a disjoint family gives

```math
                      D_v-D_u\ge w(u,v).                              \qquad (21)
```

Consequently the nonnegative increments of $D$ pay **every fractional packing**. Sum (21) with the weights and use the slot capacities. This proves equality with the disjoint maximum. The same argument with time-zero starts excluded gives attainment for $`S_i`$. Any disjoint family uses at most one interval starting at zero, with amount at most one, so $`D_L\le1+S_i`$.

For a column $c$ let $`Z_v(c)`$ be the largest $`D_u`$ with $`u\le v`$ and $`G_{r_u}(c)=0`$, including the dummy start. At a zero this equals $`D_v`$. Otherwise the attaining $u$ is strictly earlier and (18)–(21) give

```math
                    P'_{r_v i}(c)\le D_v-Z_v(c).                      \qquad (22)
```

For each level $`0\lt z\le D_L`$ use the times starting when $`D_v\ge z`$. From that time on take the column sets $`A_v(z)=\{c:Z_v(c)\lt z\}`$. They decrease because the previous zero levels remain available. Each is supported on target ones, so the whole level costs at most eight by (20). The length of the set of levels charging a column at time $v$ is exactly $`D_v-Z_v(c)`$. Integrating (20) over levels and summing the lists gives

```math
 \frac{(1-\delta)ptm}{4}
 \le 2^{-p}\sum_{r,i}\int P'_{ri}(c)\,d\mu(c)
 \le 8\sum_i D_{L_i}
 \le 8\left(b+\sum_i S_i\right).
```

Here $`L_i`$ is the list length at $i$. The first inequality uses $`\mu\{G_r=1\}=p/4`$ at each price. Integration of levels only sums finitely many constant pieces. This proves (19).

## 4. The physical change at each end

Now order each list by **nonincreasing** $`\lambda_{ri}`$, with arbitrary ties. For a positive interval amount with real start, put $`r=r_u`$, $`s=r_v`$ and choose a word $c$ attaining (18). The start payment on this same word is zero, since $`G_r(c)=0`$ and $`q_{r,c}`$ is a winner for $r$. Thus $`f_i(q_{r,c},c)=0`$. The end payment is positive. In this order the **actual crossed payment** satisfies

```math
 0\lt w_i(u,v)=\lambda_{si} f_i(q_{s,c},c)
   \le\lambda_{ri} f_i(q_{s,c},c)
   \le d_r(q_{s,c})=\sum_\ell\beta_{r\ell}t_\ell(q_{s,c}).             \qquad (23)
```

The last bound uses (17) at the other translation with the same word. Each term at the right that is positive has $`t_\ell(q_{r,c})=0`$ and $`t_\ell(q_{s,c})\gt0`$, by (17) at the start. In particular the output translation changes. A switch of preimages at an unchanged optimal translation could never supply this demand. The contribution is invariant under any positive rescaling of individual inequalities with inverse rescaling of their multipliers.

Each selected disjoint interval can split its amount among the actual positive terms at the far right of (23), giving each such term at most its displayed payment. For instance, use proportional shares. At any one fixed triple $`(r,s,c)`$ the aggregate over all positive positions is also at most $`\min(1,d_r(q_{s,c}))`$, since their end payments sum to one and their crossed payments sum to the negative loss. Proportional sharing therefore respects each actual negative term's budget **at that triple**. This does not add its budgets across triples.

Use $`p=t=m=\lfloor n/3\rfloor`$ on a hypothetical sequence of total cost $`a+b=o(n^3)`$. With $`\delta=1/2`$, even after removing tiny payments there must be at least $`ptm/64-b`$ total switched amount. For **every** split over negative rows at least one of those rows thus carries at least $`(ptm/64-b)/a`$ when the numerator is positive. This diverges on the sequence. When $`a=0`$, (23) precludes any positive switch. The proof can be repeated after arbitrary replacements or [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. A bound $`\sum_i S_i\le Ca`$ on some such decreasing lists of a pair costing at most $`a+2b`$ after padding would give $`a+b\ge ptm/(128\max(1,C))`$ on the original pair.

## 5. Why the negative side still needs joint control

One cannot upper bound the demands just by keeping (23)'s right side, clipping it at one and choosing favorable orders, even with disjointness on **one** list. Take [SYNTH's separation, Sections 1–3](../sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986` with scale at least one. It gives $`d_r(q)+d_s(q)\ge1`$ for every pair of distinct rows and every translation of the changed negative face. It applies to every replacement lift of those bodies. The starting costs are paid in full, optionally with padding, plus $`O(D\log D)`$ in total.

Take one fixed pair of indices and all masks of weight $`\lfloor p/2\rfloor`$, with $`p\ge2`$. **In every order**, each consecutive pair has a label where the first bit is one and the second is zero. Choose the mark at that label with unit control and unit payload at the specified indices. Its earlier target value is zero and its later value one. At any optimizer of the later row the earlier negative loss is at least one. Thus the consecutive disjoint intervals alone have clipped gap sum

```math
                         \binom{p}{\lfloor p/2\rfloor}-1 .
```

This obstruction to an upper estimate from the negative data already holds with the inexpensive negative addition and a point as initial negative body. Every distribution of the unit amounts over the paid negative terms then overloads some position, regardless of order, optimizer, multipliers or preimages. In the [marked table identity (4)](../sf-common/calibrated.md) even one unit term pays every mark. Its coefficients are equal, so no ordering issue arises. That identity covers only the specified table. It does not exhibit such a positive physical row in every full lift.

The missing implication must use which **actual** positive inequalities remain active at both ends and which positive changes they require jointly. The price-only relaxation above discards precisely those restrictions. The common addition may also disappear on a different face, as in the [hour-four analysis](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135`. This adverse case does not settle the packing on a favorable replacement or on that projection.

## 6. Checks

[Switch.lean](Switch.lean) checks coverage of disjoint and fractional intervals, attainment given the maximizing predecessors, the scalar level and nesting implications, the crossed payment and negative switch, and the final numerical conversion. [audit.py](audit.py) checks finite lists, level constraints, rescalings and the equal-weight mask test by exact arithmetic. The full geometry, chain count and application remain hand proofs. For the classical consecutive-ones formulation compare [Fulkerson and Gross, opening problem](https://msp.org/pjm/1965/15-3/pjm-v15-n3-p11-s.pdf#page=2). The weighted interval equality used here is proved directly in Section 3. No independent verdict or priority claim.
