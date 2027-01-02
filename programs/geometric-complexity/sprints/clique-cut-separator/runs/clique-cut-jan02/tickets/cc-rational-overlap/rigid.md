# The whole signed test survives forbidding every direct split of a substitute

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [visible block test](blocks.md) at `00e57a2600183aa64700843be5300e0a1589ceee` can separate moments into groups of growing dimensions without private labels. Here is a limitation even if **any one genuine representation can be chosen first**, all of its masks are revealed at no cost, and all original coefficients are available.

## Statement

A direct split of a positive mask law partitions its positive masks into two nonempty groups whose **incidence vector spans intersect only at zero**. Appending the constant one makes no difference, since on masks of size $R$ it equals the coordinate sum divided by $R$. Equivalently the two spans form a direct sum. Any finer direct decomposition gives a split by merging parts.

For every sufficiently large source size $s$ there is a uniform polynomial-bit map to [the registered grid](../../../../MODEL.md) at $`R=2(3s+2)`$ with these properties.

1. All entries are strictly positive. Mass and every singleton are fixed over the image. Every smaller loss, including each mode and tie, occurs at a designated larger cut with the same positive scale. The map preserves membership in each of the three promise regions in both directions, including every encoding of zero and every cancellation.
2. On every required image the incidence second moment has full rank $`K=3R`$. **No genuine representation admits a direct split.** The whole law has a positive singleton of normalized size at most $`\mathrm{poly}(R)2^{-R}`$. In particular a single slot with a polylogarithmic cutoff cannot suffice.
3. More generally, no decomposition of that matrix into symmetric pieces with ranges in two nonzero complementary subspaces is possible if the projection onto one along the other can be scaled to an integral matrix of maximum entry at most $`2^{\lfloor w_R/32\rfloor}`$. Here $`w_R`$ is the unsigned field width. This last assertion covers such a split of continuous component matrices even without a genuine mask law.

Consequently a rule relying on direct splits until each remaining group has a small span or a sufficiently large singleton floor fails on genuine inputs. A polynomial or quasipolynomial price even on these unsplit instances would give the same regime for the whole smaller grid. Overlapping spans, very large real projectors, and rules that change representations by removing a known additive part are still allowed by the original task.

## A basis of tight masks

Use the [physical box map](slice.md#if-physical-boxes-are-used) at `9e3983e47149ebcb1f23c48878231af3604f2ef2` with two markers, $`3s+2`$ opposite pairs and all remaining labels fillers. Write $`a,b`$ for the markers. Start with a mask $`A_0`$ consisting of $a$ and $`R-1`$ fillers. Choose distinct inside fillers $`x,x'`$ and distinct outside fillers $`y,y'`$. Take the following exchanges from the starting mask.

* Exchange $x$ with each outside label.
* Exchange each remaining inside filler with $y$.
* Exchange $a$ with $b$.

These are the edges of a connected tree on all $K$ labels. Let $`A_i`$ be the exchanged masks, $`1\le i\lt K`$, and $V$ the matrix of incidence columns of $`A_0,\ldots,A_{K-1}`$. Subtracting the first column from the rest gives the signed differences along the tree. They span the coordinate-sum-zero hyperplane by summing along paths, whereas the first column sums to $R$. Thus $V$ is invertible.

For each exchange $i$ choose one disjoint partner $`j(i)`$. For $x$ to $y$ and $a$ to $b$ use each other. For any other exchange out of $x$ use $`x'`$ to $y$. For any remaining exchange into $y$ use $x$ to $`y'`$. Let $`D_i`$ be the result of both exchanges. All single and double masks hit every designated cut once or twice, since they have a marker and at most one further nonfiller. In the coordinates of $V$ the double mask has column
```math
                   d_i=-e_0+e_i+e_{j(i)}.
```

## Three separated contributions

For any pair array $Z$ write $`\mathcal G(Z)`$ for the symmetric matrix with off-diagonal entries $Z$ and diagonal the incident sums divided by $`R-1`$. A pure mask contributes the outer product of its incidence vector. Write $`w=w_R`$, $`B=2^{\lfloor w/32\rfloor}`$, $`L=2^{\lfloor w/8\rfloor}`$. Take the physical box image $`Z_*`$ of the entire smaller signed input from the cited map. Its base has weight $`B^{14}`$ on every universally tight mask. The perturbation consists of integer row-zero trades, each signed field total below $`B^9`$ per entry. Thus $`G_*=\mathcal G(Z_*)`$ is integral and has maximum entry at most $`2^K B^{14}+B^9`$.

Add three fixed genuine contributions to $`Z_*`$, using the off-diagonal entries of the following matrices with the indicated scales,
```math
 \begin{aligned}
 G_0&=V V^\top,\\[0pt]
 G_1&=V\,\mathrm{diag}(1,2,\ldots,K)V^\top,\\[0pt]
 G_2&=V\left(2^R e_0e_0^\top+\sum_{i=1}^{K-1} d_i d_i^\top\right)V^\top,\\[0pt]
 G&=G_*+L^4 G_0+L^5G_1+L^6G_2 .
 \end{aligned}                                                     \qquad (1)
```
Write $Z$ for the resulting array, so $`\mathcal G(Z)=G`$. Add the new constants in the first unsigned fields. The largest new field sum is bounded by $`L^6(2^R+3K^2)`$, well within $w$ bits together with both older fields. There are $`O(K)`$ masks here and all new bit generation and additions have polynomial cost. The original data pair fields can still be read after subtracting the known offsets and dividing by $`s(s-1)`$.

All additions have zero loss on every designated cut and are nonnegative everywhere else. Thus they preserve the smaller direct readings exactly as in [the signed formula](slice.md#forward-map-and-signs), including the negative-pair test, while every nondesignated cut remains strictly positive. The required points remain genuine. Conversely, if $Z$ is genuine then its readings on the designated cuts are in the ternary cone by [the repeated-copy identity](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`. Saturation of both controls then gives a genuine smaller law by the exposed-face implication. This includes the free-gap assertion. Mass and singletons are fixed because only the row-zero trades vary. The $`L^6 2^R`$ term on $`A_0`$ bounds every outside singleton fraction by $`\mathrm{poly}(R)2^{-R}`$, and all are positive. For required inputs the $`L^4G_0`$ summand is positive definite and the rest is positive semidefinite.

## Why every small integral split must be trivial

Suppose an integral $K$ by $K$ matrix $T$ with $`\|T\|_\infty\le B`$ in maximum entry satisfies
```math
                            TG=GT^\top .                           \qquad (2)
```
For each entry of $`TG_*-G_*T^\top`$ the magnitude is at most
```math
               2KB(2^K B^{14}+B^9)\lt L^4 .
```
Indeed the leading exponents are at most $`15w/32+O(K)`$ versus $`w/2-O(1)`$. For $`i=0,1,2`$ the corresponding bound on $`TG_i-G_iT^\top`$ is $`2KB(2^R+3K^2)\lt L`$. By integrality first reduce (2) modulo $`L^4`$ and then divide out and reduce successively modulo $L$. All four matrix differences vanish separately. This uses strict absolute bounds and allows either sign of every entry.

Put $`A=V^{-1}TV`$. The first high contribution says $`A=A^\top`$. The second forces $A$ diagonal, since it commutes with a diagonal matrix having distinct entries. In the third, entry $`(0,i)`$ in the middle factor is strictly negative for every $`i\ne0`$. The term $`d_i d_i^\top`$ contributes minus one there and no term contributes positively. Commutation forces every diagonal entry equal to the first. Hence $T$ is scalar.

If two symmetric matrices sum to $G$ with their ranges in complementary spaces, the projection along the second onto the first multiplies $G$ on the left to give the first matrix. Its symmetry implies (2) for any scalar multiple of the projection. This proves the stated bounded-height exclusion. In particular, for **any** genuine representation with a direct split, take $K$ independent binary incidence columns from its two parts as a matrix $Q$. The projection is $`Q J Q^{-1}`$ for a diagonal zero-one selector $J$ with both values present. Multiplying by $`\det Q`$ yields an integral matrix with each entry of magnitude at most $`K!`$ by the minor expansion. This is less than $B$ and contradicts the scalar conclusion. The bound uses no precision premise on the hidden weights. The operator need only work on the one proposed representation.

## What remains expensive with this split unavailable

Restrict a single separator to the image names above, paying the generator, all wire inequalities, the original cube and the full separator. On a binary input the computed name is forced. By the preservation proof the pullback accepts every required input and excludes every forbidden one, with no promise at fractional inputs. This adds polynomial gate and bit cost to the incoming lift and retains any precision it already uses. Conversely a separator for the entire larger grid serves the image. The same restriction applies to any paid list proving just the required coverage there with sound rejection everywhere.

There is also a list lower bound on the **same fixed base**. Use all $`m=3s+2`$ free variables and replace just the low trade perturbations by the nonempty ternary columns in [the fixed-list argument](../cc-rational-ordered/boxes.md#lower-bound-for-a-fixed-list) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`. Each column still reads the same $g$ on designated cuts. It is genuine, has unchanged mass and singleton profile, full moment rank and strictly positive entries, and permits no direct split by (2). Nevertheless a list fixed across these points, even with continuous slots of cutoff $b$, needs at least
```math
                 \frac{3^m-1}{\sum_{j=0}^{\min(m,2b+1)}\binom mj 2^j}
```
positions. The proof only needs the zero- and one-hit readings. On a zero-hit assignment some positive slot has positive loss and must touch every named variable to reach zero after any one flip. A one-hit assignment exposes all but possibly one error of the slot's prediction on its support. At most $`2b`$ supported labels can occur on a zero cut. These columns still have polynomial adaptive lists by reading the mixed coefficients, keeping the support masks for the fixed additions too.

Thus the high digits prevent using a direct split of the entire moment as a universally cheap first step. The known digits themselves can be removed as a separate priced contribution if that leaves a certifiable residual. That operation does not require complementary spans. The result gives no lower bound on general adaptive lists or on the unrestricted separator.

## Attribution and checks

The underlying notion of a direct sum of a represented family is standard, compare [Oxley, Section 4.2](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=137). The common base, sign transfer and fixed-list argument above are inherited. The three matrices and simultaneous integral obstruction concern the choice of **any** representation at these same prescribed readings.

Run `python3 -B rigid.py` in the checkout. The [script](rigid.py) checks the exchange basis and scalar space directly at $`R=4,5,6`$, then exercises 8,192 designated readings at $`R=22`$ with a reduced field width of 65,536 bits and the actual determinant and digit inequalities for that replay. It also tests 9,500 signed digit comparisons. [Rigid.lean](Rigid.lean) verifies the signed integer extraction and the diagonal and first-row scalar implications. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The general projection argument, exposure, sizes and larger-grid implication remain author derivations with independent review and priority open.
