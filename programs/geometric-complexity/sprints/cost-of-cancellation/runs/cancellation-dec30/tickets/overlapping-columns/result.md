# A full-box lower bound when linear observations control the addition

SLACK · [Proof register](../../../../../../OBLIGATIONS.md) · Candidate with author evidence

**Decision.** On the entire balanced fractional box, at counting width, every linear observation of rank at most a small constant times $D$ leaves a large residual for fixed translations on some set of prices with **one identical observed value**. The test varies a common core and both wings simultaneously, keeps the actual translated columns and allows adaptive labels after the observation. This gives a near-cubic lower bound for additions of low visible rank and a quantitative test for more general additions. For unrestricted redesign a gain over counting remains open.

## The bound and its quantifiers

Keep one split and one addition $Q$. Each selector has independent fractional assignments on a common bipartite matrix, with the weights in $[1-\delta,1+\delta]$ at fixed $0\lt\delta\lt1$. Prices see those weights and selector totals. The number $n$ of labels gives $D=n(n+1)/2$. Use the exact [table (1)](split.md) on **all** sums of words and points of $Q$, one column per sum across all prices, including ties and losing translations. Count each inequality once in the positive width $r$. Equations are free and fibers may be unbounded. The lower bounds require no small lift for $Q$.

Fix any linear map of rank at most $cn^2$ for a sufficiently small constant depending only on balance and contrast. On one fiber, meaning prices with identical readings, choose the experiment of [the fiber lemma (20)–(25)](fiber.md). At each tested selector and omitted right label the reader can use its own translation and subtract nonnegative offsets valid jointly on three quarters of the queried subsets. Let $d$ be the mean remaining payment in [the adaptive convention](adaptive.md). Let $H$ be the label entropy given the tuple of selector choices, and $I$ the sum over physical rows of the information about that tuple in the weak order of the clipped maxima given the weights. All are computed for the same reading. The distribution measures variation of a deterministic representation, with no error or randomized representation allowed.

For a sufficiently small fixed $c_3$ and positive constants $C_1,C_2$, the [adaptive bound (31)](adaptive.md) gives
```math
 H\le c_3 n^2\qquad\Longrightarrow\qquad\space
 r+I+C_1 r d\log^3 n\ \ge\ C_2 n^3/\log^3 n.
```
The constants can be fixed uniformly over designs. The observation may be chosen after seeing the lift. The fiber and the prices can then be chosen before the translations, offsets and finite labeling. The following implications hold under every redesign satisfying the indicated premise.

| Additional premise | Consequence |
|---|---|
| The visible directions of $Q$ on price differences have rank at most $cn^2$. | One optimizer per fiber suffices. [Equation (28)](rank.md) gives $r=\Omega(n^3/\log^3 n)$. |
| Each fiber has a polynomial list of actual points of $Q$, one of which incurs at most bounded loss at each price. | [Equation (32)](adaptive.md) gives $r=\Omega(n^3/\log^6 n)$. An error $o(n/\log^7 n)$ still forces a gain above counting. |
| $r=O(D\log D)$, $H\le c_3 n^2$ and $r+I=o(n^3/\log^3 n)$. | On the test fiber $d=\Omega(n/\log^7 n)$, even after admissible offset removal. |

The observation is linear on the original price and available at no charge. No condition on the bit length or scale of its coefficients is used. A nonlinear reading that encodes many selectors in real numbers does not meet the linear premise.

## What simultaneous overlap buys

The [parent estimate (19)](../common-certificates/weak.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3` tests a rich family of tuples but gives no way to hold the reading of an arbitrary linear map fixed. We use sign counting to find many active payload labels on both sides separately at many selectors of each group. Complementary fractional payments can then cancel the effect of **every** active assignment change on the observed value. A second cube packing keeps that value fixed across exponentially many matrices close to independent sign choices. [Centering the numerical error (30)](rank.md) allows constant-sized perturbations, which is essential for the rank scale. All ordinary choices at one matrix keep their true zeros.

At the level of optimized costs, [the comparison (8)–(11)](overlap.md) bounds a simultaneous product by the sum for the two large overlapping groups plus $O(D)$ inequalities. A converse restriction uses linear fillings of omitted selectors. The two groups can use different local optimizers even at a tie. Nonpaying groups use a fixed empty-payload word to remove their exact translated deficits. Thus the mere cost of gluing two groups gives no diverging gain.

## Adverse cases and the first gap

* **After redesign.** For fixed $0\lt\delta\le1/128$, one [continuous subfamily (12)](chords.md) costs $O(n^\nu\log^2 n)$ on both sides, $\nu=(3+\log_2 7)/2\lt2.904$. It contains almost all of every sufficiently long segment, the full projections onto every all-but-one group at every matrix, and [crossed lists on both wings](wings.md). One may take both the omitted fraction and minimum segment length to be $`\exp(-n^{4/5})`$. Despite this cost, [equation (33)](adaptive.md) forces $`d=\Omega(n^{3-\nu}/\log^8 n)`$ in **every** redesign at this budget with the stated small label cost and $`I/r\le n^{o(1)}`$. The proof uses the remaining complementary freedom within each fiber. This construction uses no separated layer. [A tied wing cube](ties.md) shows exactly why the rounding schemes can still miss prices.
* **Before redesign.** On the whole box, [a payment split by a word bit](split.md) can make the residual arbitrarily large at little extra cost, surviving all preimage and multiplier choices within that lift. [Equations (4)–(7)](drift.md) quantify the label cost even for tied translation labels. A cheaper product lift of the same projected sets removes this payment. A visible summand alone cannot certify an intrinsic obstruction.

The remaining step is to show that an arbitrary cheap positive design admits a low-loss reading after accounting for the part of the addition that can actually be removed, or to charge the unavoidable residual directly. The near-full control leaves open both exact coverage and the smaller budget $O(D\log D)$. A distinct next test is whether the clipped columns that survive all admissible refactorizations can support large variation on a linear number of independent directions in the **same** complementary assignment space. Raw dimension of the addition fails this test as an indicator because independent polygon payments can enlarge it cheaply.

[Evidence and replay](evidence.md) give the primary comparisons, earlier proofs, coverage gaps, finite tests and sixteen Lean lemmas. The global arguments await independent review. Literature priority is unresolved.
