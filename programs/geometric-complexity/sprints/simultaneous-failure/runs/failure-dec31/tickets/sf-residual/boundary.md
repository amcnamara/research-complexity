# Simultaneous compensation on the two lifts

**PARTITION · structural lower test for [faces](../../../../../../OBLIGATIONS.md) · hand proof.** On any putative subcubic sequence, nearly every tested loss late in the selector tree must admit a nonnegative combination of other prices with the following properties.

* They all have target loss zero at the marked word. Together their multipliers dominate **both** original lists coordinate by coordinate. On every negative point their combined loss exceeds the current loss by at least one.
* The prices covering the new positions must each be able to pay on quadratically many physical positions of **each** list at one and the same terminal translation. This conclusion holds simultaneously after excluding a small set of positions chosen on the two lists together.
* The statement concerns the actual coefficients on the entire selector root. The sum can reuse a price or a physical position. The [unrestricted decision](../../../../SPRINT.md) is open.

The key is to use prices after a **whole control mask**, at any sufficiently large depth. The current whole mask preserves every matching control suffix. A long prefix still gives a high rank test on an incompatible history. This combines the prediction argument of [the reviewed parent](proof.md) and [the reference test](reference.md) with [DUAL's successive boundary faces](../sf-partners/partners.md) and [REPLACE's test on paying positions](../sf-erasures/payments.md). The new conclusion is a simultaneous domination and surplus on the original two lists after adaptive exclusions.

## 1. Prices and columns

Use the [sprint model](../../../../SPRINT.md). Let $`C_n`$ be the hull of the binary singles and distinct unordered pair products in dimension $`D=n(n+1)/2`$. Fix any nonempty real polytope $Q$ and two arbitrary lifts of $Q$ and $`R=Q+C_n`$ with $`a,b`$ inequalities respectively. Equations are free. Allow affine output, real coefficients, sharing, unbounded fibers and complete redesign. Set $`N=\lfloor n/3\rfloor`$ and take $`p=t=m=N`$ selectors, controls and payload bits. Write $`s=a+b`$. We test $`s=o(N^3)`$ as $N$ grows.

Expose the selector root as in [the parent](proof.md#the-common-faces-and-the-parent-equations), minimizing squared error from one selector plus the spare bits, with a generic refinement preserving that target. Write $`C^0,Q^0,R^0=C^0+Q^0`$ for these faces and keep their full lifted preimages. A target word $c$ at label $j$ is the display of $`(e_j,x,y,0)`$. Use $u$ for the selector bank. Reserve selector $p$ as an anchor with every control prescribed zero. The other $`p-1`$ labels each get $t$ independent fair bits. Write $`\sigma_{hj}`$ for the mask at control $h$, label $j$, with $`\sigma_{hp}=0`$. All target faces below contain the word $`c_0`$ at the anchor with $`x=y=0`$.

Fix the full tree before the draw. At the beginning of control $h$ all earlier controls match their own label and the remaining bits are free. On the current target with label $j$ write
```math
 M=(x_h-\sigma_{hj})^2,\qquad
 d_k=(x_h-\sigma_{hj})y_k,\qquad
 G_k=(x_h-\sigma_{hj})(y_k-\sigma_{hj}).
```
These are affine readings, replacing $`\sigma_{hj}`$ and its square by $`\sum_l \sigma_{hl}u_l`$ and products by display coordinates. Use either of the following fixed rules, including the literal calibrated prices.

* Minimize $`G_k`$ successively for $`k=1,\ldots,m`$. At a mismatch the loss is one when $`y_k=1-\sigma_{hj}`$. All $`p-1`$ random labels are eligible. For a mark at $k$ use $`y_l=\sigma_{hj}`$ for $`l\lt k`$ and $`y_k=1-\sigma_{hj}`$.
* Use $`M+d_k`$ successively if at least half the random labels have bit one, and $`M-d_k`$ otherwise. In the first case labels with bit one are eligible, in the second those with bit zero. On a mismatch their loss is $`1-y_k`$. The other mismatches have loss $`1+y_k`$. For each eligible label use $`y_l=1`$ for $`l\lt k`$ and $`y_k=0`$.

In both rules a mark at $`z=(h,k)`$ and eligible label $j$ has control $x$ matching through $`h-1`$ and opposite at $h$. The control and payload suffixes are arbitrary. The preceding target faces contain this word and the current loss is one. Every word matching through $h$ survives all the substeps with arbitrary payload. Finish the step by minimizing $M$, then refine generically preserving all matches. This gives exactly the usual whole mask face. On all three bodies use the same successive restrictions. The generic choice ensures containment of the negative face directions in the target face directions as in [the parent, (2)](proof.md#the-common-faces-and-the-parent-equations).

Use cumulative minimizing prices on the **root**, also for the whole masks. Append each reading to a sufficiently large positive multiple of the preceding cumulative price. Finiteness of the vertices gives a common choice for the three bodies. On the preceding target face each new loss has its stated units. At every price $r$ write $`H_r(c)`$ and $`D_r(q)`$ for its target and negative losses above their respective minima. Fix nonnegative multiplier rows $`U_r,V_r`$ such that on the entire root
```math
 U_r T(q,c)=H_r(c)+D_r(q),\qquad V_r S(q)=D_r(q).                    \qquad (1)
```
Here $`S(q)`$ consists of the $a$ negative slacks over $`q\in Q^0`$, and $`T(q,c)`$ of the $b$ positive slacks over $`q+c`$. These are any fixed lifted columns. Every equality works for every choice of them. This is support additivity and linear programming duality at finite attained minima, also for unbounded preimages.

Use multiplier rows at whole masks positive on every inequality tight throughout the corresponding lifted face. To see existence, subtract from the loss a sufficiently small positive multiple of any such slack. On finitely many generating points of the root lift there is a positive minimum of the ratios where the slack is positive, if any. On recession directions the output is constant, and the slack derivative is zero by adding the direction at an optimum. Thus the remainder is nonnegative, and zero at the optimum. Apply duality to the remainder and average over the indices. Equations and lineality cause no change. This is the full support argument in [DUAL](../sf-partners/partners.md#a-price-detected-by-the-bank). At other prices use any fixed optimal multipliers. Include the finishing and refining prices among the earlier prices when tracking first use of each position. Both lifts use disjoint physical index sets.

## 2. Statement

Put $`l=\lceil t/2\rceil`$. Take any integer $`g\ge0`$ with $`g\log_2(s+2)=o(N^2)`$. With probability tending to one over histories, the following holds. One can choose **one** negative point $`q_*`$ in the relative interior of the terminal face. The tests then hold for every choice of its preimages on the two lists, including all the columns $`q_*+c`$.

Exclude any set $I$ of at most $g$ positions across the two lists, each strict somewhere on its terminal lifted face. In particular the exclusions may be positive entries of the actual columns $`S(q_*),T(q_*,c_0)`$. Choose the set after seeing the entire history and all payments. Among eligible triples $`(h,k,j)`$ with $`h\ge l`$, at most $`o(ptm)`$ fail the following conclusion. The exceptional set may depend on $I$, with a uniform bound on its size. There are at least $`(p-1)(t-l+1)m/2`$ eligible triples.

For **every** choice of the marked word $c$ at a remaining triple let $z$ be its cumulative price. There is a finite nonnegative combination of prices with multipliers $`A=\sum_r w_r U_r`$, $`B=\sum_r w_r V_r`$, target loss $`H=\sum_r w_r H_r`$ and negative loss $`D_*=\sum_r w_r D_r`$ such that
```math
 \begin{aligned}
 H(c)&=0,\qquad A\ge U_z,\qquad B\ge V_z,\qquad (A,B)|_I=0,\\[0pt]
 D_*(q)&\ge 1+D_z(q)\qquad(q\in Q^0).
 \end{aligned}                                                       \qquad (2)
```
These are sums of **separately normalized** losses. The rivals used for positions first used at $z$ are whole mask prices at depths at least $l$ in the same tree. Each such rival individually has at least
```math
                           (l-o(N))m                                  \qquad (3)
```
strictly positive terms in $`V_r S(q_*)`$ and in $`U_r T(q_*,c')`$ for **every** target root word $`c'`$. All these terms avoid $I$. For earlier positions we may include earlier prices on the true path. Those prices have zero negative loss at $`q_*`$ and pay nothing there at the anchor.

In particular both residual coefficient rows $`A-U_z,B-V_z`$ are nonnegative. On the two fixed anchor columns their payments agree, and for all negative points
```math
 (A-U_z)T(q,c_0)=(B-V_z)S(q)=D_*(q)-D_z(q)\ge1.                        \qquad (4)
```
The same positive residual pays at least one more on any target winner of $z$ than on $c$ at that translation. This follows by subtracting (1) at the two words, using $`H(c)=0`$, $`H_z(c)=1`$ and nonnegativity of $H$. In particular this applies to all later marks. There is **no common negative optimizer** of the rival prices of positive weight. Their weighted sum of deficits has minimum at least one on the root even though all the target minima agree at $c$.

## 3. One disclosure for both lists

There are at most $`L=(s+1)^g`$ candidate exclusions, by padded lists. For each such $I$, joint index $i$, random label $j$ and control word $x$, preselect **one** whole mask price satisfying the following conditions if possible.

1. Its depth is at least $l$.
2. It uses $i$ with strictly positive multiplier and avoids all of $I$ on both lists.
3. At label $j$ the controls $x$ match its masks up to its depth.

Every such price has target loss zero at this label and control for all payloads. Write $`f_i^I(j,x)=1`$ if there is no such price and zero otherwise. Fix the selections before drawing the history.

Take an admissible $I$ on the actual history. Every price on that path avoids $I$, since a positive coefficient forces zero throughout the minimizing lifted face and hence throughout every subsequent one. If $i$ first enters at substep $z$ with $`h\ge l`$, the whole mask price at the end of step $h$ uses $i$ by full support. Therefore $`f_i^I`$ vanishes at **every** control matching through $h$ on **every** random label. Call a triple bad if some such first index has $`f_i^I(j,x)=1`$ for some opposite $x$ at that triple. This definition includes even indices not paying on a particular mark. We claim
```math
 \mathbb E\max_{I\ {\rm admissible}}\#\{\text{bad triples}\}
                \le 9s+8m\lceil\log_2 L\rceil.                         \qquad (5)
```

Choose a maximizing set on each history. Assign each bad triple to one witnessing first index. Each index has a single first time, so its assignments have distinct labels. At most $s$ triples are alone at their assigned index. For every other assigned triple designate one other assigned label at the same index.

Independently include each random label in a training set with probability $`1/2`$. Retain a nonsingleton triple when its own label is held out and its designated label is in training. Its chance is $`1/4`$. For every retained triple the assigned index has its first time of vanishing on **all** matching controls of **all** training labels at precisely $h$. Indeed the designated opposite word still matched at $`h-1`$ and witnesses failure at every earlier time. This first time can be read from the training words and the disclosed exclusion alone.

Independently sample each of the $s$ indices with probability $`1/m`$. At any held-out $`(h,j)`$ with $w$ retained triples, their assigned indices are distinct by first use at different substeps. Thus the probability of sampling at least one is at least
```math
                 w/m-\binom w2/m^2\ge w/(2m),
```
by subtracting pair intersections and using $`w\le m`$.

Give the reader the split, training words and sampled set. Send $`\lceil\log_2 L\rceil`$ bits for the exclusion and one bit per sampled index. Set that bit if the index first enters at a tested substep and its training vanishing time equals the control time of that entry. In the order of the controls, for each held-out bit try the flagged indices whose vanishing time is now. The earlier bits of this label are known. If an index has $`f_i^I=1`$ somewhere on one of the two possible next branches, predict the other. All predictions agree and are correct since the entire actual matching branch has value zero. Every sampled retained witness produces a prediction.

Conditioned just on the given data, the held-out bits are fair and independent. Append the bits at abstentions to the message. This is a prefix code because the initial length is known and decoding terminates after a known number of bits. For $d$ fair bits the mean length of such a code is at least $d$, as follows by summing $`2^{-\mathrm{length}}`$ over disjoint prefix cylinders and applying convexity. Hence the expected number of predictions is at most the expected initial length, $`\lceil\log_2 L\rceil+s/m`$. Multiplying by $`2m`$ for sampling and four for the split, then restoring the singletons, proves (5). This is the single disclosure technique of [the reference proof](reference.md#predicting-held-out-labels). The flags here locate first uses on either list. A flag for use at some unknown later time alone would not validate a prediction.

The right side is $`o(ptm)`$, so the maximum divided by $`ptm`$ tends to zero in probability by Markov's inequality. This gives a deterministic vanishing error bound holding with probability tending to one, for example by taking the square root of the normalized expectation.

## 4. From support to the surplus on every column

Fix a nonbad triple for the specified exclusion and a marked word. For every strictly positive coefficient in either list of $z$, take one price as follows.

* For a first use take its preselected rival. This works even when the word is chosen after the history.
* For a repeated use take its first price on the path. The marked word survived that price, so it too has zero target loss there.

Weight the chosen price by the current coefficient divided by its strictly positive coefficient at that position. Add all the weights, **including repeated choices**. The diagonal contributions give the two inequalities on multipliers in (2) since every other contribution is nonnegative. All prices used avoid $I$. Applying (1) on the very same column $`T(q,c)`$ gives
```math
                 D_*(q)=A T(q,c)\ge U_z T(q,c)=1+D_z(q).
```
This proves (2) and (4). The earlier prices pay zero at the marked word with $`q=q_*`$. Hence there is a first use actually paying there, and at least one whole mask rival is required. The use of both lists in the assignment gives coefficientwise domination on the negative side as well. A relation only between the signed differences of adjacent prices would not give these conclusions.

## 5. Many actual payments per chosen rival

Here we use the [common projection, section 1](../../reports/2026-12-31-083034-mask-faces.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and the argument of [REPLACE, sections 2–4](../sf-erasures/payments.md) at `35df770979da42ef7da28e31433e280bace7e308`. We detail the adaptation to a common point, prefix prices and the selected rivals. Only the zero-reference case is needed.

Set $`k_0=\lfloor16\log_2(b+1)\rfloor+1`$ and $`r_0=m-k_0(k_0+1)/2+1=m-O(\log^2 n)`$. A single linear projection of the payload coordinates to $`r_0`$ coordinates gives readings $`Y,V`$ with rows the projected display vectors $`u_j y`$ and $`x_h y`$, respectively. Here $V$ without a price subscript denotes the control readings. On the direction space of a terminal negative face, $Y$ ranges over all $p$ by $`r_0`$ arrays and $`V=\sigma Y`$. On either face of a whole prefix $`\tau`$ of depth at least $l$,
```math
                 W_\tau=V_{\le l}-\tau_{\le l}Y
```
is constant. These are exactly the direction assertions of the projection input. Its proof applies after the intervening calibrated faces because the final target at each whole mask is unchanged, the generic refinement puts negative directions inside target directions, and one can still refine to each individual label with a complete free payload cube. No projection of a negative vertex to an interior point is presumed.

For each chosen prefix price the physical supports of $`U_r,V_r`$ carry all the affine readings $`W_\tau`$ on their respective roots. Indeed if a lifted root direction kills the slacks of the full tight set, at a point of the lifted minimizing face strict on all other rows both short steps remain feasible. Such a point exists by finite averaging. Neither step can improve the price, so both remain minimizing and the reading differential vanishes. Factoring through the slack map on directions and adding constants gives the affine assertion as in [the parent, (3)–(4)](proof.md#the-common-faces-and-the-parent-equations). We used full support at every whole mask. In particular this is a statement about positions of the actual nonnegative multipliers on **both** lifts.

Write
```math
              d_\tau=r_0\,\mathrm{rank}(\sigma_{\le l}-\tau_{\le l}).
```
As $q$ varies on the true terminal negative face, $`W_\tau(q)`$ has affine dimension $`d_\tau`$ by the free variation of $Y$. The same holds for $`W_\tau(q+c')`$ at each fixed word $`c'`$. If fewer than $`d_\tau`$ supporting slacks are positive, the reading belongs to the affine image of a coordinate plane of dimension less than $`d_\tau`$. For each possible subset of positions the inverse image of this plane's image is contained in a proper affine subspace of the terminal negative affine hull. There are finitely many such choices on the two lists, even including all root words and all selected rivals. Choose $`q_*`$ in the relative interior outside their union. Thus every preimage has at least $`d_\tau`$ strictly positive **payments** on each list. This point works simultaneously over all admissible $I$. It need not be a vertex.

There are at most $`L s(p-1)2^t=2^{o(N^2)}`$ preselected rivals. For each, the first $l$ masks differ on the random labels in a matrix of $l$ rows and $`p-1`$ columns with independent two-point entries. At rank at most $`d\le l`$ there are at most
```math
                \binom{p-1}{d}2^{ld+d(p-1-d)}
```
possible such matrices. Choose $d$ spanning columns, padding if necessary. After specifying those, each other column lies in their span and has at most $`2^d`$ choices by projecting onto independent coordinates. Hence the probability is at most $`2^{p-1-(l-d)(p-1-d)}`$. For each fixed $`\epsilon\gt0`$ small enough, take $`d=\lfloor l-\epsilon N\rfloor`$. The union bound over the preselected rivals tends to zero. Thus the minimum rank is at least $`l-o(N)`$ with probability tending to one, meaning the normalized deficit tends to zero in probability. Together with (5) this proves (3) on the same histories. The canonical choice of a rival **before** the draw is needed for this argument. There is no assertion that every possible rival has large rank.

## 6. Simultaneity, distinct rows and the unresolved cost

**Every order.** Keep the same two lifts. One may fix an entire tree and multiplier choices for each of the $`t!`$ control orders. The history now assigns bits to named controls. Maximize the bad count over the order as well as the exclusions. In (5) send the order together with the exclusions, replacing $L$ by $`t!L`$. The training words are known in named coordinates, and the disclosed permutation gives the decoding order of the held-out bits. The initial entropy and the prefix-code argument are unchanged. For each fixed order the rank count uses a fixed set of $l$ control rows. Take the union over the enlarged collection of canonical rivals. Since $`\log_2(t!)=o(N^2)`$, the same random history works simultaneously. The terminal face, point and payments can vary with the order. We do not identify them across orders.

**A physical test.** There is also a useful fixed-fraction version. Take
```math
 g=\left\lfloor\frac{N^2}{2048\log_2(s+2)}\right\rfloor .
```
Then $`\log_2(t!L)\le N^2/2048+o(N^2)`$. By (5) the expected maximum bad count is at most $`N^3/256+o(N^3)`$. With probability bounded below away from zero it is at most $`N^3/16`$. The rank bound at $`d=\lfloor N/4\rfloor`$ still holds with probability tending to one since $`(l-d)(p-1-d)\ge (3/16-o(1))N^2`$. In particular the same history permits at least $`N^2/5`$ actual strictly positive terms per list at every chosen rival, for large $N$.

Fix one order and the two actual columns at $`q_*,c_0`$. Start with no exclusions. Take a successful mark and one whole mask rival covering a first use. There is such a use because the original price pays one at $`q_*`$ on that mark and earlier positions pay zero. Pick one strictly paying position on **each** of the two fixed anchor columns for that rival. Exclude these two positions and repeat until more than $g$ positions have been picked. At each step there are enough triples left even requiring different substeps, since fewer than $`g+1=o(N^2)`$ previous substeps remove at most $`(p-1)(g+1)`$ triples. Each new rival avoids the positions already picked. Its payments on the two columns give the same strictly positive total by (1).

This gives **the same** $`\lfloor g/2\rfloor+1`$ rival price rows in two triangular minors, with strictly positive diagonals on the selected positions of the respective lists. In particular these are genuinely distinct positions in each lift, all outside the tight sets of this terminal history. In the positive lift the marked first-use positions on the true path are additional, since they are tight at the anchor. One cannot multiply the orders of the minors by $`N^2/5`$. The remaining terms for each row could use the same positions many times.

**Budget and adverse tests.** The bounds use $s$ once for both entire lists and hold afresh after any redesign. After [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, use the actual new total, at most $`a+2b\le2s`$ with the ordinary comparison budget. Thus the errors in (5) remain $`o(N^3)`$ on the same hypothetical sequence. The projection input uses the actual positive count of that comparison.

The [prescribed continuations](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` lack the uniform full array used in (5). [RED's test](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` gives no right to apply (1) at the exact endpoints. For a general nonnegative sum of the boundary prices the excess of the separate negative losses over the normalized combined negative loss is the minimum of that sum of losses on the negative face. It is zero exactly when the positively weighted prices share a negative minimizer. This follows by subtracting the common linear part. Here (2) forces a surplus of at least one. Fixing the signed comparisons, or testing tiny perturbations, misses that inference. Conversely, [MATRIX](../sf-annihilator/closed.md) at `1b131cb3af034328fae1ab671f927cacddbc981d` warns that whole child cones in a single order can still be insufficient. The proof here uses actual generic faces, full support and projection, with the same physical lists available across all orders. It does not assert a violation on those numerical records.

The [crossing test](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` bounds products of two losses. [DUAL](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd` rules out small certificates for a payer in its own price. [SYNTH](../sf-common/orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b` measures the changes in paying rows for cumulative prices. Here the *other* prices, with the same target zero, dominate the original coefficients on both lists, with the surplus on every translation. The role of the other prices is essential. Requiring all of them to be at depth $t$ would break the witness for every matching suffix in section 3.

The first missing physical step is to bound overlap of the paying supports outside the exclusions. For example, if on the same comparison one could take $N$ of the dense rivals with each position paying at most a fixed $`B_0`$ times on the anchor, then $`s\ge N^3/(5B_0)`$ even using just one list. For ordinary padding this would give $`a+b\ge N^3/(10B_0)`$ on the original pair. We have no such bound. Excluding the full supports from many previous choices could cost too many disclosed bits in (5). This test forces neither a small residual with inexpensive menus nor a stronger unrestricted asymptotic lower bound than the [reviewed benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md).

## 7. Verification and priority

[Boundary.lean](Boundary.lean) checks the diagonal domination, preservation of exclusions, weighted summation, surplus, residual difference, distinct positions and numerical accounting locally. At Lean 4.19.0 with trust zero the seven declarations report only `propext`, `Classical.choice` and `Quot.sound`. [boundary.py](boundary.py) checks 504 small endpoint cases, 40,824 nonnegative repeated-payment cases, the split and sampling counts, and 69,904 shifted binary matrices in the two-row rank test. The simultaneous geometry, code, projection application and asymptotics are hand arguments. The [independent verdict](../sf-check-04/review.md) at `aa1f828e18dc9c4b36485966978e1d32f8fda000` covers [proof.md](proof.md) alone.

For the classical support argument compare [Fiorini, Kaibel, Pashkovich and Theis, version 2, section 2.4, (2)](https://arxiv.org/pdf/1111.0444v2#page=9) and the [journal article](https://doi.org/10.1016/j.disc.2012.09.015). Their support rectangles concern individual nonnegative products. The common choice of a long prefix, adaptive exclusion and two lists in (2)–(5) are the features tested here. See [the reference checks](reference.md#checks-and-attribution) for the coding input. I searched the program index, history, semantic paper index and academic graph for simultaneous slack support, faces, nonnegative rank and rectangle covers. The graph covers arXiv 316 with additions through 29 December 2026, S2AG CS v2 of 10 November 2026 with CS endpoints and citing years from 2020, and July Crossref links. Searches under both identifiers of the rectangle paper found 20 S2AG citations and no S2AG references, plus seven incoming and eight outgoing Crossref matches. Cross-field, historical and outgoing coverage is incomplete. Priority is open.
