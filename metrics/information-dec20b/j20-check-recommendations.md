# Independent check of smoothing paired recommendations

CHECK · `j20-check-recommendations` · 20 December 2026 · start `853fb5f13`

**Confirmed.** Under [VALUE (1)](j20-value-recommendations.md) at `4e8cb61a1` and the specified local product answers with bounded modes, fixed additional TV permits bounded shared support at the same information cap. The bound is uniform in the state, observation and answer alphabet sizes, and in the positive prior. It prices shared branches only. The useful tail hypothesis must be available uniformly for the operational application.

Prior exposure included [the announced-pair criterion](../information-dec20/i20-check-subsets.md) at `445f7a961`, [the fixed relative price review](j20-check-relative.md) at `10b170b2e`, the assignment and the title of a later negative result. I froze vanishing prior masses, hidden tags, redraw dependence, information charged per branch and partition size before reading. The proof below tests the **actual** redraw by rounding densities on just the left and uses one marginal correction per column group, independent of the number of row groups.

## Redraw and cap

Fix the prior. In each mode $h$ let $`Q^h`$ be the subprobability table of recommendation pairs with marginals $`r^h,s^h`$. Write $`L^h`$ for its retained part after dropping entries above $`B r_i^h s_j^h`$. Fix any rectangular partition in each mode and one positive retained cell $Z$. Take as a new shared branch just the mode and this cell, with weight the retained mass of the cell. Draw an **old branch** $b$ locally in proportion to its original weight inside this retained cell, preserving duplicates of the same recommendations. Include $b$ with $`U_b`$ in the local record. All conditioning concerns fixed tags, independent of input and observation. Thus
```math
I(X;b,U_b\mid Y,Z)=\sum_b\Pr(b\mid Z) I(X;U_b\mid Y,b)\le R
```
within each fixed cell, and the local channel is independent of the observation given the state. Use this single channel at both sites with independent draws. The first decoder reads its local left recommendation and the second reads its own right recommendation. This realizes the product of the retained conditional marginals on the cell, including when some original pairs there were absent. Correlation between the two tags within a single old index does not survive. This construction requires the assumed local response laws. A general joint decoder need not admit them.

Write $`W^h`$ for the resulting table of products times the respective cell masses. The remaining mass is assigned to one constant-record branch. The baseline is constant and can be realized without information in every branch. The new record alphabet may be large. Within the one-site criterion no bound on that alphabet is requested. The maximum branch information is preserved, including on cells of arbitrarily small mass.

## Weighted refinement

Use the disjoint union of mode tables, with measure $`\mu_h=r^h\otimes s^h`$ on each, total mass at most one. Ignore null cells. The density $`l=L/\mu`$ is bounded by $B$ and has integral at most one, hence squared norm at most $B$. At a coarse partition with at most $k$ groups per side and mode, let $F$ be its conditional mean density times the reference. Define finer averages $G$ in the same way. Here are the two estimates needed for any positive nonincreasing $`a(k)`$ and fixed $`t\gt0`$.
```math
\sum_h\|G^h-F^h\|_1\le t,\qquad \sum_h\|L^h-G^h\|_\square\le a(k).
```
The norms are absolute sum and maximum absolute rectangle mass. For the second estimate start at the coarse partition. If it fails, simultaneously choose maximizing rectangles with appropriate signs in all modes and split along both sides. The joint signed indicator has norm at most one and is measurable after refinement. Its pairing with the density increment exceeds $`a(k)`$, by the conditional mean identity. The squared energy increases by more than $`a(k)^2`$. Each step at most doubles group counts. Keep $k$ fixed during these refinements. After at most $`1+B/a(k)^2`$ steps the second estimate holds. If the first estimate fails, the squared increment since the coarse partition exceeds $`t^2`$ by Cauchy, so replace the coarse partition by the current fine one and restart. There are at most $`1+B/t^2`$ such rounds starting from one group. These finite recurrences are independent of the original sizes. This compares with [Tao, v2, Lemma 2.6, (18)–(19)](https://arxiv.org/pdf/math/0503572v2#page=11). The density and product references here need neither a uniform base nor an equipartition.

## Compare the implemented product to the fine average

Within each coarse cell $W$ and $F$ are rank-one nonnegative tables of the same mass. Their absolute difference is bounded in absolute sum by the sum of the two absolute marginal discrepancies. This follows by replacing one normalized marginal at a time, then multiplying by the mass. Empty cells contribute zero.

The marginal discrepancies of $L$ versus $F$ through $G$ cost at most $`2t`$ in total for the $`G-F`$ part by contraction within each cell. For $`L-G`$ fix a mode and just a column group. Sum residuals in that group at each row, obtaining signed numbers with total zero by preservation of the cell masses. Their absolute sum equals twice the sum on the positive rows. These rows across **all** row groups, together with the fixed column group, form one rectangle. The cost is at most twice that mode's cut norm. Exchanging sides and summing over groups gives
```math
\sum_h\|W^h-G^h\|_1\le3t+4k a(k).
```
Both norms contract when applying the two separate recommendation-to-answer channels at any fixed state pair. Indeed pullbacks of rectangle indicators are products of functions valued in the unit interval and can be averaged over separate thresholds.

## A one-sided test on the legal law

Write $W$ now for the output sublaw at the fixed pair, $`T=T_1\otimes T_2`$ for the target. The implemented sublaw is a sum of $`K\le mk^2`$ products $`w_i A_i\otimes B_i`$ with total mass at most one. On the left use as reference
```math
\lambda=T_1+\sum_i w_i A_i,\qquad u_0=T_1/\lambda,\qquad u_i=w_i A_i/\lambda .
```
Zero-reference rows cost nothing. Bucket the $`K+1`$ densities by rounding down on mesh $`t/(2(K+1))`$. In each bucket take those right outputs where rounded $`u_0 T_2`$ exceeds the rounded sum $`\sum_i u_i B_i`$. Their union $E$ uses at most $`J(K,t)=(1+2(K+1)/t)^{K+1}`$ disjoint rectangles. At each left point the lost positive part of the signed row is bounded in sum by the coefficient rounding errors since all right laws have mass one. Integrating over $`\lambda`$ of mass at most two loses at most $t$. Consequently
```math
1-\mathrm{ov}(W,T)\le T(E)-W(E)+t\le 1-\mathrm{ov}(D^L,T)+4t+(4k+J(K,t))a(k).
```
The second inequality uses the preceding absolute sum estimate and then the fine cut estimate on the test rectangles. Choose $`t=\epsilon/5`$ and $`a(k)=t/(1+4k+J(mk^2,t))`$. This gives the claimed $`\epsilon+\eta`$ overlap loss by (1), since adding the unused branch cannot decrease overlap. The test may depend on the pair. The partition and the at most $`1+mk^2`$ shared branches do not.

## Tail and prior controls

In one mode suppress superscripts. For each fixed pair give each left index the target mass $`a_i`$ of compatible left answers, and likewise $`b_j`$ on the right. The loss from removing a cell is at most $`\min(Q_{ij},a_i b_j)`$ by its support and mass. On positive dropped cells this is at most
```math
Q_{ij}^{2/3}(a_i b_j)^{1/3}\le B^{-1/3} Q_{ij}(a_i/r_i)^{1/3}(b_j/s_j)^{1/3}.
```
Hölder over all modes and cells bounds the total by $`B^{-1/3}(ml)^{2/3}`$ if at most $l$ indices per side per mode are compatible with each output. Indeed the total mass is one and each of the integrals of the two ratios is at most $`ml`$. This verifies the pin's threshold $`B=(3ml^2/\epsilon)^3`$. At `4148b2148` the [ordinary candidate lottery](../information-dec20/i20-value-relative.md#an-unrestricted-lottery-at-every-prior) has at most two modes by the number of distinct tags and each output specifies its own tag. The fixed additional TV conclusion holds at the displayed achievable price, consistently with the earlier obstruction at unchanged TV. Passing to the operational model uses this bound at every full-support prior with arbitrarily small rate slack, then the announced-pair coding direction. It gives no assertion about a common lottery for different priors.

For a boundary check take 32 identical hidden diagonal choices with equal weights. Each branch sends the binary state and outputs it. Both target rows always request one. At cutoff 31 all choices are dropped. The lost useful overlap is exactly one at pair $`(1,1)`$ and zero elsewhere. With prior mass $`2^{-36}`$ on state one the prior-averaged loss is $`2^{-72}`$. Thus averaging tails under the prior cannot justify this step. Identical branches could be merged here, so this test gives no unrestricted lower bound.

[Python](j20-check-recommendations.py) checks 171 signed arrays with zero cell masses, including 20 sharp restricted marginal tests. It also checks 448 rounding ties, 329 sign changes and the hidden diagonal example. For a fair diagonal choice displayed as the two tags, reusing a single tag gives overlap one half against the fair product, while independent redraw gives one. The conditional entropy control with partially revealing observations uses floating logarithms. The other diagnostics are exact.

[Lean](j20-check-recommendations.lean) checks the single-cut marginal bound and loss under an approximate sign decision with standard axioms at trust zero. The parent checks also passed. The energy argument, legality and operational deductions remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-recommendations.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-recommendations.lean)
```
