# A whole correlation target survives a span of changes on few rows

**NORMALIZE · [Faces](../../../../../../OBLIGATIONS.md) · author evidence.** After choosing a common set of rows, allow any further short list to change separately on each move. Even the linear span of those moves is invisible on a smaller correlation target, with a loss in the number of bits proportional to the size of the common set. The new step is a face followed by a congruence. All words of the smaller target survive. Thus [the clipped estimate](exchange.md) applies to word-dependent translations, and even at a prescribed target subcube exponentially many distinct classes of near winners are needed on each side. This controls changes of slack. It leaves open how many rows can be deleted in a minimum presentation.

## 1. Scope of the erasures

Start with $`R=C_n+Q`$, with $`C_n`$ the hull of matrices $`xx^\top`$ of binary words of length $n$. Diagonal entries are the singles. The summands are arbitrary nonempty real polytopes in the common space. Use real lifts of costs $a,b$, fixed before all prices with real coefficients, affine outputs, free equations, unbounded fibers and sharing allowed. Work along a hypothetical sequence with $`a+b=o(n^3)`$. Put

```math
 k=\lfloor n/2\rfloor,\quad l=\log_2(n+1),\quad
 D_0=4096l/n,\qquad
 h=\left\lfloor1/(2D_0)\right\rfloor .
```

Use the author result [REPLACE, full binary face, (1)](../sf-erasures/digits.md#1-one-face-and-both-marginal-columns) at `c08a4cf3b6f54b7a77c40a897bdbccf108722638`, with the zero prescribed space. There is one common face and projection with target $`C_k`$. Write $L$ for the span of differences of the **joint** physical slack vectors on the two retained lifts, with either lift allowed to stay fixed, and $P$ for the resulting linear map on $L$ giving the projected positive output change minus the projected negative one. Such a map is well defined because a direction with all slacks unchanged gives a line whose image is bounded, hence constant. The input is

```math
       \mathrm{rank}(Pw)\le D_0|\mathrm{supp}(w)|\quad(w\in L).          \qquad (10)
```

A direct derivation for this version is in ¶4. The stronger version in REPLACE with one common space from a previously specified list also works, provided the same space is used throughout the following span argument.

**After** this face is fixed, choose any set $I$ of the original physical positions across the two lifts. Set

```math
 \mathcal T_I=\mathop{\mathrm{span}}\nolimits
 \{w\in L:|\mathrm{supp}(w)\setminus I|\le h\}.
```

The other $h$ positions can change with each generator. If working with one additional prescribed space $U$ as in REPLACE, require instead that such a support bound hold for $`w-u`$ for some $`u\in U`$, chosen separately for each generator. Define $`r=\max_{w\in\mathcal T_I}\mathrm{rank}(Pw)`$. Then

```math
             r\le D_0(|I|+rh),\qquad r\le 2D_0|I| .                   \qquad (11)
```

Here I use [MINIMA, ¶4](../sf-branching/coded.md#4-a-span-of-motions-with-a-common-set-of-coordinates) at `49c8bd84d93bc68d298a6601066cb36385393b58` on the different, full binary parent. For $`r\gt0`$ a nonzero minor of order $r$ on a linear combination is a nonzero homogeneous polynomial of degree $r$ in the coefficients. A monomial uses at most $r$ of them. Set all other coefficients to zero. The polynomial still has that monomial and has a nonzero evaluation over the reals. This combination uses at most $`|I|+rh`$ coordinates after the common space is subtracted. Apply (10) or its cited variant. The case $r=0$ is immediate.

## 2. Turning the surviving readings into a complete smaller problem

Suppose $`2D_0|I|\le k/2`$. Choose a maximum-rank member $A$ of $`P\mathcal T_I`$. On $`E=\ker A`$ every matrix of this space vanishes as a bilinear form. In a basis ending in a basis of $E$, the leading block of $A$ is invertible of size $r$. For any other member $B$, border that block in $`A+tB`$ with any one remaining row and any one remaining column. The coefficient of $t$ in the determinant is the leading determinant times the new corner of $B$ and must vanish. This also follows immediately for $r=0$. This part is the surviving block argument of [REPLACE, ¶6](../sf-erasures/digits.md#6-consequence-and-the-first-missing-inference).

Now set $`d=k-r`$. Choose a basis matrix $V$ with columns spanning $E$. Normalize its rows at some $d$ pivot indices to be the identity by an invertible change of basis. **Expose the face fixing every nonpivot bit to zero**, by minimizing their sum on $`C_k`$ and both summands. Apply to all three bodies the same linear map

```math
                    \Phi(X)=V^\top X V.
```

For any word $y$ on the pivots, the word $x$ extending it by zeros satisfies $`V^\top x=y`$. Thus $`\Phi(xx^\top)=yy^\top`$, and all generators of this target face project this way. It follows that the projected target is exactly $`C_d`$ and the output pair is $`Q',R'=C_d+Q'`$. No coefficient or positivity requirement has been imposed on the other rows of $V$.

On either retained lift, two points whose slack difference, extended by zero on the other lift, belongs to $`\mathcal T_I`$ have the **same** projected output. A joint change in that span leaves the projected difference of outputs fixed. These assertions hold simultaneously on all later common restrictions and all their price tests using the new outputs. They do not identify the two separate outputs under an arbitrary joint move.

In particular one gets the complete [prefix experiment](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` at $`p=t=m=\lfloor d/3\rfloor`$. All masks, opposite words, matching suffixes and price comparisons are available on the same projected pair with the original physical lists. The [clipped inequality (2)](exchange.md#1-the-table-and-the-claim) at `8fcb9e6eb12f1945536f3ef691aa597b08c5f916` applies. For example choose a class of negative points for each word, equivalence meaning difference in $`\mathcal T_I`$ on that lift. Even if one chooses a new representative of that class for every **price and word** on the selector parent, the projected negative point for each word stays fixed. Its true deficit is therefore the same as for a single representative chosen before the prices. With one set of translated columns and one negative list, (2)–(3) force the mean compensation on the target zeros to be at least $`1/4-o(1)`$. The reading of the deficit survives the change of representatives. The contribution of a particular term need not survive.

## 3. Exponentially many classes on either lift

Fix any subsequent target face on which a bank of $`4g+1`$ bits remains completely free, meaning that every assignment there extends to a target word. This includes every mask prefix with that many unused controls and payloads in total. Write $z$ for one bit and $x$ for the other $4g$ bits. Arbitrary literals, fixed before the prices, work as well as bits. All prices

```math
          -\left(z-\sum_{i\in A}x_i\right)^2,\qquad A\subseteq[4g],
```

maximize at the same target subface with all these literals zero. Take the empty subset too. The prices are tested on the indicated parent, before pinning any of these bits. A loss is the support minus the price at a point. These tests use the same positive lift of cost $b$ throughout. Whenever $`b+1\lt2^{g/16}`$, each class of negative preimages as in ¶2 can have loss at most one for **at most** a $`(16/27)^g`$ fraction of the prices. The same holds on the positive lift. Thus allowing all the moves in that span, even one chosen separately at every price, requires at least $`(27/16)^g`$ classes on each lift to supply all near winners.

Here is the counting detail from [MATRIX, ¶2](../sf-matrix/proof.md#2-a-sufficient-panel-for-the-lower-bound) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and its [review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. Fix one projected negative point $q$ for the class. More than the indicated fraction of $A$ would shatter $g$ data labels since the number of sets of cardinality below $g$ is bounded by

```math
     3^g (1+1/3)^{4g}=2^{4g}(16/27)^g .
```

Indeed the number of shattered subsets is at least the family size by induction splitting at a coordinate. The union of the two sections contributes its shattered sets and the intersection contributes its shattered sets with that coordinate adjoined. For every trace, including the empty trace, choose one row with negative loss $`\delta_A\le1`$. Take all target words on the shattered labels with $z=1$ and other data bits zero, choosing a fixed extension for each word. Translate by $q$. At disjoint pairs and at single hits the positive support deficits are $`1+\delta_A`$ and $`\delta_A`$. Their nonnegative rank on the whole table is at most $b$ by support duality on the parent. Add one nonnegative product constant across columns with entries $`1-\delta_A`$. The two levels become two and one. [Braun and Pokutta, revision 5, Theorem 4.4, p. 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) with $`\rho=2`$ gives $`b+1\ge2^{g/16}`$, a contradiction. A positive class has one projected point as well. Decompose that point once as a sum of a target point and a negative point. Nonnegative deficits add, so all its eligible rows are eligible for the latter point.

The classes concern the original slack differences. In particular distinct classes must differ on more than $h$ positions outside $I$. They need not use disjoint sets of positions. With $`g=\Theta(n)`$ the width assumption follows from the hypothetical budget. The same calculation also applies to smaller banks whenever its explicit inequality holds.

## 4. A direct grid check of the zero-space input

For (10) alone the elementary large-rank count in [REPLACE, §5](../sf-erasures/digits.md#5-all-erasures-including-large-sets) works at every rank. I give the calculation to separate this dependence from the stronger prescribed-space theorem. The weighted register is due to the cancellation-boundary supervisor and [FACE, One step](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md#one-step) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. See also [the digit lemma](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f` and the [two-bank minor test](../sf-erasures/coded.md) at `04c96cd3eb5f848fba300d21059a4644eca9c773`. This is a retrospective derivation in the presence of overlapping author results.

Use $`t_0=\lfloor n/(160l)\rfloor`$ rows of $k$ independent integer weights in $`[0,M)`$, $`M=(n+1)^{64}`$, giving matrix $G$. Use $`\lceil\log_2(k(M-1)+1)\rceil`$ spare binary digits per row, enough to represent the sum on every anchor word. These and the $k$ anchors fit in $n$ bits for sufficiently large $n$. Minimize the sum of squared discrepancies between the weighted sums and their respective registers, also fixing unused bits to zero. Every anchor word occurs. Use a generic price exposing that target face, avoiding negative vertex ties outside its direction space as in the prefix proof. On the span of the face differences a visible symmetric anchor matrix $X$ and the matrix $Y$ of changes in digit-by-anchor products pooled with place values obey

```math
                        GX=Y .                                       \qquad (12)
```

Indeed multiply each exact register equality by each anchor bit on words. Both sides are linear on the display. Every direction in either summand face satisfies those relations. Before drawing $G$, extend the two output maps on joint slack directions linearly to all coordinates of the joint slack space. The images $X,Y$ for the output difference are fixed linear maps there. This uses only the original lifts.

For a fixed support of size $u$ and a rank $r$ minor of $X$, condition on all columns of $G$ except those indexed by the rows of the minor. Inverting the minor in (12) determines the remaining $`t_0r`$ grid coordinates as ratios of degree-at-most-$r$ polynomials of $u$ real parameters with the same nonzero determinant denominator. For each attained tuple form the product, over coordinates and **all other possible values** at that coordinate, of numerator minus value times denominator. At a witness for any other tuple this polynomial vanishes, and at its own witness it is nonzero. The polynomials are independent of degree at most $`(M-1)t_0 r^2`$. Compare the evaluation proof of [Rónyai, Babai and Ganapathy, Theorem 1.1, §3](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5).

Take $`u=\lfloor nr/(4096l)\rfloor`$, allowing smaller supports by adding dummy parameters. The probability of a violation of (10) with output rank $r$ is at most

```math
 (n^3+1)^u (n+1)^{2r} M^{-t_0r}
 \binom{u+(M-1)t_0 r^2}{u}
 \le(n+1)^{71u+2r-64t_0r}.
```

The support count includes shorter lists. For the polynomial dimension use $`u+(M-1)t_0 r^2\le(n+1)^{68}`$. Since $`t_0\ge n/(320l)`$ eventually, this is at most $`2^{-nr/8}`$ for large $n$. Summing over $r$ proves (10).

The same event can avoid any preselected list of fewer than $`2^{n/128}`$ ambient directions with nonzero anchor image. For fixed $X,Y$ with $`\mathrm{rank}(X)=r\gt0`$ the probability of (12) is at most $`M^{-t_0r}`$ by conditioning on the same columns, now with no parameters. The union bound still tends to zero. A preselected common summand with its edge directions on this list or invisible on the anchors therefore projects to a point after generic exposure. Indeed its exposed directions are spanned by edges of the exposed face, which are edges of the summand, and one can avoid simultaneous extraneous ties for a finite list of summands. This explains the reach of the [supervisor's padding test](../../reports/2026-12-31-103034-coded.md) with all words retained. There is no bound of this size on the directions of an arbitrary cheap lift.

## 5. Same sequence and first missing implication

As in [the joint record argument](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6` use one sequence of record lows of $`j(n)/n^3`$ tending to zero. The width $`s=j(n)`$ gives two physical lifts of total at most $2s$. The count in §4 uses $`a+b\le n^3`$ eventually. For $`d\ge k/2`$, $`s=o(d^3)`$ permits the clipped and prefix consequences on every resulting pair. Ordinary padding of the original separate lifts costs at most $`a+2b`$, so the tests still apply there. At an arbitrary replacement of subcubic cost choose a fresh common face before specifying $I$. None of the erasures in this note removes an inequality from a formulation.

In particular an output factoring linearly through the remaining coordinates need not have a nonnegative support multiplier using just those coordinates. Removing an inequality can enlarge the feasible projection even when a separate set of coordinates determines every old output. Neither (11) nor §3 gives a net saving $`\Omega((n-d)n^2)`$ on this restriction. The projection and the subsequent masks can depend on $I$. Passing to different common sets to count the same losses again is unjustified. Even at one fixed set, coding many distinct classes with large pairwise distances is different from bounding the union of newly tight positions. No claim is made that [the closed-cone numerical obstruction](../sf-annihilator/closed.md) at `c690375fc48caa2b6edc34f3022ee48181a15c73` supplies actual lift columns at all prices.

**Evidence.** [Projection.lean](Projection.lean) checks the projected word identity, equality after projection, polarization, rank arithmetic, constancy of loss and the single-hit correction. The six declarations use only `propext`, `Classical.choice` and `Quot.sound` under the [same Lean pin](exchange.md#6-sources-and-coverage). The determinant, grid, face, span and counting arguments are by hand. No independent verdict. I checked the supporting proof in §3 of the [polynomial paper](https://doi.org/10.1090/s0894-0347-01-00367-8) and the first bound in the cited ECCC revision of [the shift paper](https://doi.org/10.1007/s00453-016-0132-0). The [same graph snapshot](exchange.md#6-sources-and-coverage) located no arXiv edition for these results by title. Its citation and reference samples by DOI gave no S2AG identifier for the former and incomplete references for the latter. The journal texts were not reconciled against these versions. No priority claim.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-exchange
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Projection.lean")
node graph/github_math.cjs "$d/exchange.md" "$d/projection.md"
```
