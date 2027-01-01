# The same comparisons can carry independent values on every wall

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** The [balanced rank bound](slice-records.md) gives many disjoint groups of observations, each with large rank. Here is an obstruction to adding the costs of those groups. Starting with any exact cover on $`k\ge4`$ bits with $g$ maxima and $s$ physical gates, one cover has

```math
                g+O(k^2)\ \text{maxima},\qquad O(s+k^2)\ \text{gates}.     \qquad (1)
```

A fixed set of $g$ actual maximum columns is linearly independent over the reals modulo raw prices and **all** the auxiliary comparisons, in each of the following tests separately.

* Take values on the simple wall of any one word.
* Put $`t=\lceil k/2\rceil`$. At any high price $c$ tying every word of weight $t$, take values arbitrarily near $c$ on any one such word's simple wall. Extra ties at $c$ are allowed. Even the right derivatives at $c$ on the corresponding simple directions suffice.

Use any dense sample in each test. The graph and the columns are common to all tests. This improves the [one-wall control](local-guard.md). In particular, starting at the comparison minimum $M(k)$, the proportion of columns certified independent simultaneously is at least $`1-O(1/\log k)`$ by [strict counting](strict.md). Starting instead at the total minimum $L(k)$ gives total cost $`O(L(k))`$. The two minima need not have a common representative.

This is a result about supplied graphs. It leaves minimizers, arbitrary further changes of variables and optional prunings open. In particular it does not extend the [independently reviewed projection theorem](../tickets/ac-check-projection/review.md) to small graphs.

## Prices and the cone to be removed

Use the [sprint model](../../../SPRINT.md) on all real prices $w$, with height $a$, singletons $y_i$ and pairs $y_{ij}$. The gaps are

```math
 h_x(w)=H_x\cdot w=a-\sum_i y_i x_i-\sum_{i\lt j}y_{ij}x_i x_j,
 \qquad D=1+k(k+1)/2.
```

High means all gaps nonnegative, simple means high with just one zero gap. Require a nonpoint maximum face at every simple price away from the proper within-wire vertex equality cuts. Every physical binary sum and maximum counts once, including discarded and repeated inputs. Raw prices and zero are free. There is no designated output or depth bound.

Use a linear projection $P$ onto the space of gap polynomials

```math
             q(x)=(|x|-t)\left(b+\sum_i \beta_i x_i\right).                \qquad (2)
```

Writing $`A_i=-y_i`$, $`B_{ij}=-y_{ij}`$, take

```math
 2\beta_1=B_{12}+B_{13}-B_{23},\quad
 \beta_i=B_{1i}-\beta_1\ (i\ne1),\quad
 b=\sum_i l_i(A_i+(t-1)\beta_i),\qquad l=(1,\ldots,1,2-k).
```

The entries of $l$ sum to one. This signed choice avoids a growing common denominator. Indeed (2) has pair coefficients $`\beta_i+\beta_j`$, singles $`b+(1-t)\beta_i`$ and constant $-tb$. Every polynomial vanishing on the entire layer is of this form. Swap positions $i,j$ on a fixed set of $t-1$ other positions. The sum of $`B_{il}-B_{jl}`$ over those positions is constant. Exchanging one position shows the differences are constant in $l$ outside $i,j$, since $`2\le t\le k-2`$. For each $`i\ne1`$, $`B_{ij}-B_{1j}`$ is constant in $`j\ne1,i`$. Symmetry makes $`B_{ij}-B_{1j}-B_{1i}`$ common to all such pairs, giving precisely the displayed pair coefficients. The swaps now give the claimed singleton form, and vanishing fixes the constant.

Write $`v=w-Pw`$ and let $m$ be the $(t+1)$-st smallest $`\beta_i`$. Put

```math
\begin{aligned}
 u_i&=[\beta_i-m]_+,\qquad v_i'=[m-\beta_i]_+,\qquad [z]_+=\max(z,0),\\[0pt]
 U&=\sum_i u_i,\qquad V=\sum_i v_i',\\[0pt]
 r&=-b-(t-1)m-U,\qquad d=b+(t+1)m-V .
\end{aligned}
```

At weight $t-1$ the least gap of (2) is $r$ and at weight $t+1$ it is $d$. Indeed the largest $t-1$ coefficients include all the positive deviations and no negative ones, and the smallest $t+1$ include all the negative deviations and no positive ones. This works for $`k=2t`$ and $`k=2t-1`$, including ties. For $`j=|x|-t`$,

```math
 2q(x)=rj(j-1)+dj(j+1)+
       \sum_i\left(u_i j(j-1+2x_i)+v_i' j(j+1-2x_i)\right).               \qquad (3)
```

Thus there are just $2k+2$ fixed rays. The factors multiplying the coefficients in $q$ after division by two are consecutive integer products divided by two. They are either zero or in $`[1,k^2]`$. In particular the high prices in (2) are exactly those with $`r,d\ge0`$. This is the whole closed cone of centers in the second test.

## A cap preserving simple contacts

Let $p$ be the list $`(r,d,u_i,v_i')`$. Set

```math
 E=k^2([-r]_++[-d]_+),\qquad R=\lVert v\rVert_1+E,\qquad
 \bar p_i=\min(p_i,2R).
```

Define $`w^*`$ by adding to $v$ the price given by (3) with capped coefficients. At every center in the cone both $R$ and $`w^*`$ vanish. At a simple price $`R\gt0`$ since the layer has several words. If any changed coefficient has positive ray value at a label, the remaining contribution from just that ray is at least $2R$. All possible negative contributions together cost at most $R$. This applies also before the cap. Otherwise the gap is unchanged. Hence every high simple price stays high simple with the same zero label. Moreover for its zero label $x$,

```math
                      h_x(w^*)=h_x(w)
```

on an ambient neighborhood. Indeed $R$ stays positive and the old gap is strictly below $R$ nearby, so no ray affecting this label can be clipped.

The formula costs $`O(k^2)`$ gates. Rebuild the capped (2) using $`2\bar m=\bar r+\bar d+\bar U+\bar V`$, $`\bar b=\bar d-(t+1)\bar m+\bar V`$ and $`\bar\beta_i=\bar m+\bar u_i-\bar v_i'`$. This is an algebraic identity without any new ordering condition. In particular no separate long sum per pair is needed.

## Regions already covered by auxiliary comparisons

For any price $z$, denote its singleton entries by $s_i(z)$ and the sum of absolute pair entries by $J(z)$. Write $s_{[i]}$ for the $i$-th largest singleton. Form two nonnegative signals

```math
\begin{aligned}
 T_0&=[\min_i|s_i(w)|-J(w)]_+,\\[0pt]
 T_1&=[\min(s_{[t]}(v),-s_{[t+1]}(v))-J(v)-E]_+ .
\end{aligned}
```

Include the [ESCAPE chamber comparisons](../tickets/ac-escape/chambers.md#the-chamber-comparisons) for no weak positions on $w$ and on $v$, including their final physical contact. Only the following property is needed. On the open region where every singleton magnitude exceeds the total pair magnitude, the chamber pair for the empty weak set has gap $h_x$ up to sign for the label whose bits agree with the singleton signs. This follows directly from the two clipped terms per edge in that proof. It is a statement about local slopes of a fixed graph.

On a simple wall with $`T_0\gt0`$, the incident word must have these signs, since any different word loses at least the smallest singleton magnitude less the total pair magnitude. With $`T_1\gt0`$, the signs at $v$ specify exactly $t$ positive positions. The corresponding word has a strict advantage greater than $E$ at $v$ over every different word. Adding $Pw$ preserves the strict advantage, since the specified gap contribution is zero and every other contribution is at least $-E$. Thus the incident word is again the one in the chamber property. Its gap on $v$ equals its full gap as a linear form by (2). The physical chamber comparison supplies the required bend whenever the earlier wires have point faces. If an earlier wire has a nonpoint face, some earlier maximum already suffices.

Use pair coordinate $34$, absent from the data for $P$, and set

```math
 T=\max(T_0,T_1),\qquad
 X=\max\big(0,\min(y_{34}(w),T_0),\min(y_{34}(v),T_1)\big).
```

These are auxiliary computations of total cost $`O(k^2)`$. Order statistics here require only fixed lists of pairwise min and max comparisons, for instance insertion into successively longer ordered lists. The scalar multiples of size polynomial in $k$ for the shared coefficients cost $`O(k\log k)`$ additions by doubling. The other coordinate costs are constant each. Use the [two-slot convention](wall-rank.md) throughout. Signed sums add components, opposite signs exchange them and a signed maximum uses one physical maximum of cross sums. All coefficients can be kept integral at common positive scale by using two for the projection data and doubling the scale once for reconstruction. Scale the original inputs by the same factors before combining them. This costs a constant per raw coordinate.

## One copy with a separate change for each comparison

Let $h$ count the physical auxiliary gates so far, including scale alignment. Fix

```math
                         A=Q=2^{4(h+s+k+1)} .
```

Use one copy of the original graph at $`w^*`$. Number its original gates from 1 to $s$ in physical order, including additions. Keep sums and replace each maximum at position $i$ on copied inputs $L,R'$ by the signed expression

```math
              \max(L+A\,256^i Q X,\ R'+A\,512^i T).                      \qquad (4)
```

Use the powers in order by doubling the same two pairs. The initial scale changes cost $`O(h+s+k)`$ additions and all subsequent changes cost a constant per gate. Use the same scale on both slots. Each signed maximum uses one physical maximum whose value differs from the signed value at that scale by a linear combination of earlier columns. The change of columns is triangular with nonzero diagonal, also for derivatives at a common price.

**Coverage.** It remains to test a simple wall point with $T=0$ at which the auxiliary wires have point faces. All auxiliary values are locally linear, so nonnegativity makes $T$ and $X$ locally zero. By the cap argument the price map is locally linear there and preserves the zero gap as a linear form. At the image simple price some old maximum has two attaining slopes differing by a nonzero multiple of $H_x$. This holds even if the image lies on an excluded cut, by approach on the same simple wall through generic points and finiteness of the attaining pairs. After pullback the same difference remains. Thus some copied wire is nonlinear there, which requires a physical maximum bend. This also covers every arbitrarily thin positive margin. Shared or unused old gates are included throughout.

**Probes.** For a word $x$ of weight $t$ take any allowed center $c$. For all other words take $c=0$. Start singleton prices $`s_i=2x_i-1`$. For a middle word choose an index $`i\lt k`$ with $`s_i=s_k`$ and increase $s_i$ by the signed amount

```math
                      (k-2)s_k-\sum_{j\lt k}s_j .
```

Its product with $s_k$ is $`k-1-(2t-k)s_k\gt0`$. Thus all original signs remain and at least one magnitude is still one. Put the sole nonzero pair price at $`y_{34}=\zeta`$, with $`0\lt\zeta\le1/16`$, and set height by the designated word's linear wall equation. Write this price as $`z_x(\zeta)`$. The price is simple at $x$ by strict singleton dominance. In the middle case $`Pz_x(\zeta)=0`$ by the signed adjustment and the choice of pair. In the other cases the projection has $`\beta=0`$ and nonzero integer $b$ since a sum of $k-1$ signs and $2-k$ times a sign is odd.

Consider $`c+\epsilon z_x(\zeta)`$ for small positive $`\epsilon`$. These prices are simple at $x$. For every middle word, $`v=\epsilon z_x(\zeta)`$ and $E=0$. At a nonzero center the direct signal is locally zero. In fact every position occurs with both bits among the tight middle words, so comparison with the opposite bit gives $`|s_i(c)|\le\sum_{j\ne i}|y_{ij}(c)|`$ for each $i$. If all singleton magnitudes were at least the total pair magnitude, summation would force every pair and then every singleton to vanish, hence $c=0$. At zero center the two signals agree for middle probes. For other weights the direct signal applies and $T_1=0$ because $`E\ge k^2\epsilon`$ and the singleton entries of $v$ have magnitude at most $`(1+2k)\epsilon`$. Consequently in all cases

```math
                   T=\epsilon(1-\zeta),\qquad X=\epsilon\zeta .          \qquad (5)
```

**Uniform scales.** Every auxiliary wire is a finite maximum of linear forms with nonnegative integer coordinates of sum at most $2^h$. Its right derivative at $c$ uses a subset of those forms. Along the probe directions every such form is affine in $`\zeta`$ with integer slope of magnitude at most $2^h$ and integer intercept. Hence all auxiliary derivatives are affine on $`0\lt\zeta\lt 2^{-h-2}`$. This is independent of the center's arithmetic. The signed inputs $`w^*`$ and both signals vanish at $c$, so their derivatives provide the inputs to the same copy (4) on directions. The magnitudes of the signed price derivatives are at most $`2^{h+1}(3k+1)\le A`$, using the sum of the singleton magnitudes in the probe. This is the reason for the common gain $A$ on **both** shifts. The earlier small-input estimate would not cover these transformed inputs.

Take a maximum at position $p$. Use three directions with

```math
                 \zeta=\frac{2^p}{Q}\left(\tfrac34,1,\tfrac54\right)
```

entry by entry. They lie in the affine interval and below $1/16$. At each position $`i\le p`$, normalize the copied derivative by $`A\,2^p256^i`$. Each incoming magnitude is at most $`3/256`$. Indeed the raw bound starts the induction, each addition sums two such inputs, and the two shifts at a comparison now have magnitudes at most $5/4$ and one, so the outgoing normalized magnitude stays below three. At $`i\lt p`$ the right shift is $`2^{i-p}(1-\zeta)\le1/2`$ while the left is at least $3/4$. Thus all earlier copied comparisons use their left arms and have zero second difference across the three probes.

At $p$ the normalized values at the first and last probes are at least $`1-1/16-3/256`$ and $`5/4-3/256`$ respectively. The middle value is at most $`1+3/256`$. The first minus twice the middle plus the last is therefore **greater than $1/8$**. These rows give a triangular matrix on the copied columns, annihilating raw and auxiliary columns. Finite maxima give exact right derivatives for sufficiently small steps on this finite set. Relations on any dense set of the specified simple wall portions extend by continuity, so the rank claims follow. At nonzero centers normalized margins tend to zero.

## Consequences for sampling and cost

Even the label and the allowed center used for the three probes may vary separately for each row. With a single price per label one gets the following statement. Prescribe any disjoint batches of $g+D$ distinct labels each, with the allowed neighborhoods just described. Choose one generic price for each such label. It is possible to get full rank $g+D$ in **every** batch on the same $g$ physical columns together with raw prices. Indeed for one label the joint rows span its raw hyperplane times the whole comparison space by independence modulo raw columns and openness of the simple wall. This span has dimension $g+D-1$. Choose rows successively outside the previous span. At the last step the old span of dimension $g+D-1$ differs from the last label's span since each earlier simple price has positive gap at the last label. Thus the last choice is also possible. This assertion concerns existence within the dense sets, with no guarantee for adversarially fixed prices. The three-probe argument has no batch size requirement.

The quadratic scale of the auxiliary count has a cost explanation **for this method**. If a prefix gives a genuine open patch of contact for every label, take the span of the input difference rows of its maxima in any one consistent formal resolution. Along a vector annihilating these rows, the two arms of every comparison have equal increments, by induction through the graph. Every actual slope difference therefore annihilates that vector. A generic patch for $x$ forces $H_x$ into the row span. All labels force dimension $D$ by the empty word, singletons and pairs. Even only the middle labels force dimension $`D-(k+1)=\binom k2`$ by (2). This lower bound counts distinct physical comparisons of the prefix only. Some other redesign might avoid a separately covering prefix.

## Prior controls and checks

Compared at `9af5988a529233edf6999dc38d3ddf97b788b813` with [CHARGE's ordered subtraction](../tickets/ac-charge/collapse.md), [ESCAPE's chambers](../tickets/ac-escape/chambers.md), the [earlier two copies](independent-values.md), the [local guard](local-guard.md) and [slice observations](slice-records.md). CHARGE preserves contacts while sending ordered centers to zero. Its result does not require independent changes of the surviving columns. Here the ray decomposition of the full middle cone and the bounded cap permit the same columns to exhibit those changes separately at every middle wall. The common multiplier and signed projection are necessary precautions for the stated estimates. The local guard alone tested one label. This extension has no independent verdict or priority finding.

The argument uses exact wall coverage. The identity $`P+C=Q+K`$ for the sum of physical maxima leaves the intersection cost open, and a uniform support error with missed contacts cannot replace the hypothesis. In this example the auxiliary graph already covers the probe sectors. Independence there can be irrelevant to supplying the necessary contacts elsewhere. The proof allows arbitrary shared suppliers, multiple witnesses, repeated inputs and unrelated breaks. It gives no optimizer, no uniform family and no class conclusion.

[Lean](CommonColumns.lean) checks the coefficient expansions, consecutive products, the finite-sum cap inequality and no-change case, local sign and three-probe inequalities and the final hyperplane distinction. Thirteen reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact fixtures](common_columns.py) at sizes four through six check 1,440 ray values, 119,040 prescribed contact inequalities and 3,220 three-price rows for a shared eight-gate fragment on 644 label and center pairs. An initial five-bit test without the extra common gain failed the second-difference threshold. The fixture now includes the gain. The cone description, graph, rank application and cost estimates are written proofs.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/common_columns.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/CommonColumns.lean")
```
