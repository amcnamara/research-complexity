# A dense projection pays the sparse test until the anchor weights change

DENSE · [faces](../../../../../../OBLIGATIONS.md) · [direct mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` · Author construction and countertest.

Fix $`k=3r`$, $`r=\lfloor n/12\rfloor\ge32`$, $`d=\binom k2`$ and **one even** $`4\le t\le r/4`$. Use $`\epsilon=1/(64k)`$, $`\rho=(1-\epsilon)/t`$. There is one negative lift and one joint dictionary for the union of the following rows, including every word and every vertex.

* All mixtures supported on at most two masks, at arbitrary real weights.
* Any core $`C_0`$ of size $`r-1`$, any disjoint pool $U$ of size $t$ and **any** last mask $B$ of size $r$, at the price
```math
       \lambda=\sum_{i\in U}\rho\,\delta_{C_0\cup\{i\}}+
                       \epsilon\delta_B .
       \qquad (1)
```

This includes all the [previous hard rows](anchors.md) at `a5c3942d72adfdf450b195b9f7eb35d55a29e8e1` for the chosen $t$. The lift has $`16k+5d+1`$ inequalities and branchwidth $`\Omega(D)`$ even on the slack changes invisible to all readings. The joint width is at most $`6+48k+61d`$.

**Failure on the same supports.** Keep the last weight fixed. Raise half of the $t$ anchor weights by $`\epsilon`$ and lower the other half by $`\epsilon`$. This changes the weight vector by $`\epsilon`$ in maximum norm. The new rows alone need width at least $`(3/2)^{t/2}`$ on this same body. In particular $`t=2\lfloor r/8\rfloor`$ gives an exponential failure. The conclusion allows completely new joint factors and arbitrary signed corrections preserving nonnegativity. It uses only the given price family with its common zero winner.

## Lift and cap costs

Start with [the dense projection](projection.md#one-projection-with-high-hidden-width) at `0759c7afbe6553784e358db8c451cd68027496e2`. Keep the tie equations there and choose the map $T$ close enough to the prescribed unit vector at pair $f$ to give positive extra bids on every pure cut of $f$. Use a smaller positive cap matrix $J$ with row sums below $`1/200`$ and $`\lVert C^{-1}J\rVert_\infty\lt1/200`$. The minor argument there works in this open set. Here $C$ is the original cap matrix, unrelated to the core $`C_0`$.

Use six states per label, the set $`\mathcal L=\{\mathrm C,\mathrm U,\mathrm O\}\times\{0,1\}`$ for core, pool or outside, and the last mask bit. Denote the three category indicators by $`c(a),u(a),o(a)`$ and the bit by $e(a)$. Add variables $`w_{ia}`$ with constraints

```math
 w_{ia}\ge0,\qquad \sum_a w_{ia}=1,\qquad
 \sum_{i,a}u(a)w_{ia}\le t .
```

These cost $`6k+1`$. Add to the cap left sides a strictly positive linear combination $G(w)$ in each row, depending on the states. Choose its coefficients sufficiently small for $`\lVert G(w)\rVert_\infty,\lVert C^{-1}G(w)\rVert_\infty\lt1/200`$ throughout. These are actual coupled inequalities. At the uniform mixture on all masks the pair bid is a positive multiple of the sum of the cap rows. Fixing the other variables, the unique maximizing $z$ has every cap tight and remains in the interior of its box by the two inverse bounds. Varying the extra states can change the maximizer.

Write $`p_i`$ for the mask inclusion probability. Add the following sum to the score, defining $q(a)$ as indicated.

```math
 q(a)=(1-\epsilon)c(a)+\rho u(a)+\epsilon e(a),\qquad
 \frac{k}{\epsilon^2}\sum_{i,a}
                    \big(2p_i q(a)-q(a)^2\big)w_{ia}.
 \qquad (2)
```

This is affine in each lifted point and linear in mixture weights. The constant and singles at pure prices are realized by the same moment coordinates as [the section](segments.md#a-single-lift). Use the same original affine image, with (2) added by those coordinates. The constraints together define a bounded lift. No additional facets of its image are presumed free in the lifted description. Its full space of slack changes retains the invisible graph in the projection proof by holding $w$ fixed. The extra variables add at most $5k$ dimensions. The same balanced cut on the lower bounds of $`z,z'`$ now gives hidden branchwidth at least $`2d/3-11k`$. This width assertion is about the displayed lift.

On all segments, separate maxima are feasible by the [cap calculation](anchors.md#the-attached-polytope-must-pay-the-remaining-cube), since the two additions use less than $`1/100`$ together. Thus the earlier joint factors, with $`6k+1`$ extra slacks for (2), pay all these rows in width $`5+32k+20d`$.

At (1) take $z$ one on positive pair bids and zero otherwise. Within the core, bids remain negative since they are $`-1`$ on every anchor. Among the $`w_0=2r+1-t`$ outside labels, a positive bid requires separation by $B$. If it splits them into sizes $x,y$, the number of ones in $z$ is at most

```math
 d-\binom{r-1}2-\binom x2-\binom y2
 \le d-\binom{r-1}2-\frac{w_0(w_0-2)}4
 \le \frac{8d}{11}.
```

The last inequality uses $`w_0\ge7r/4+1`$ and $`r\ge32`$. It holds for the perturbed weights as well. The total cap load is below $`1.01(8/11)+1/100\lt3/4`$, allowing all choices of the other variables. Hence the support is exactly the old projection support plus the separate maximum of (2). For the old part we can always pay the negative deficit by its $`10k+5d`$ lift slacks. Its entire joint dictionary on (1) is unnecessary.

## Paying all words, even on incorrectly predicted columns

First use an integral state $`a_i`$ at each label satisfying the pool capacity. This is the prediction stored in a column. The true state $`b_i`$ at (1) gives $`q(b_i)=p_i`$. It is feasible, so the actual new deficit is

```math
                k\sum_i \eta_i,\qquad
        \eta_i=\frac{(q(b_i)-q(a_i))^2}{\epsilon^2}.
```

Indeed the true score minus the predicted one is the sum of the squared differences with the indicated multiplier. The six frequencies are separated by at least $`\epsilon`$, since $`\rho\gt4\epsilon`$ and $`\rho+\epsilon\lt1/3`$. Thus $`\eta_i\ge1`$ at any wrong state.

Define the pair moment for two states by

```math
 Q(a,a')=(1-\epsilon)c(a)c(a')+
   \rho\big(c(a)u(a')+u(a)c(a')\big)+\epsilon e(a)e(a').
```

On the true states these are exactly the pair probabilities. On any predicted states satisfying capacity, these and $`q(a_i)`$ are moments of a probability distribution on bit lists. Give mass $`\rho`$ to the predicted core with one predicted pool label inserted for each such label, put the unused part of $`1-\epsilon`$ on the predicted core alone and give mass $`\epsilon`$ to the predicted last bit list. These lists can have the wrong sizes. They are used solely to evaluate a nonnegative column function. The actual price rows always use masks of size $r$.

For word $x$ with special bits $`s,t_{\rm bit}`$ and label bits $`v_i`$, write $`\widehat H_x`$ for its predicted loss. This is nonnegative because the loss at any integer hit count $j$ is $`g(j+s+1-t_{\rm bit})`$ with $`g(l)=(l-1)(l-2)/2`$. Put $`\widehat p_i=q(a_i)`$, $`\widehat p_{ij}=Q(a_i,a_j)`$ and use $`p_{ij}`$ for the true pair moments. Expanding the direct quadratic gives

```math
 \begin{aligned}
 H_x(\lambda)+k\sum_i\eta_i
   &=\widehat H_x+
      \sum_i \left(\eta_i+(s-t_{\rm bit})v_i(p_i-\widehat p_i)\right)\\[0pt]
   &\quad+\sum_{i\lt j}
      \left(\eta_i+\eta_j+v_i v_j(p_{ij}-\widehat p_{ij})\right).
 \end{aligned}
 \qquad (3)
```

Every bracket is nonnegative. Each change is bounded below by $`-1`$ and vanishes unless a relevant state differs. A label occurs in exactly $k$ penalties counting its single term. Use one coordinate for the predicted loss, six per single bracket and 36 per pair bracket. The row selects the true states. For each possible selection the column stores that bracket. Choosing a representation of (1) at a row with multiple descriptions causes no problem. All quantities in (3) are fixed once the word, predicted states and selected true states are fixed.

For fractional $w$ a fixed interpolation into integral predictions always exists. Project first to the pool mass at each label. The unit cube cut by total mass at most $t$ has only integral vertices. Two fractional entries permit opposite changes, and a single fractional entry cannot make an integer sum tight with all other entries integral. In a convex representation by integral pool assignments choose the detailed states conditionally at each label according to its original distribution given the assigned pool status. Marginals then equal $w$. This is a finite convex interpolation, independent of the row. The rounded states need only be feasible for the state block. The total support has already split, and (2) is linear in $w$.

For each actual image vertex fix one preimage. Its old component remains feasible since the cap addition is nonnegative. Combine its old negative slacks and the interpolated columns in (3). This pays every word and every negative vertex at (1), with ties and losses, using $`1+16k+41d`$ factors. Concatenate these and the segment factors, setting unused row coefficients to zero. This gives the claimed single dictionary on the union.

## A small weight change restores a common negative optimizer

Write $`u=t/2`$. Make pairs of the pool labels, denoted $`i^+,i^-`$ for $`1\le i\le u`$. Choose the core with a pin and one endpoint of the prescribed pair $f$, the other endpoint outside both core and pool. Give the plus anchors weight $`\rho+\epsilon`$ and minus anchors weight $`\rho-\epsilon`$, all positive. For each $`J\subseteq[u]`$ the last mask $`B_J`$ uses the plus member on $J$, the minus member elsewhere and $`r-u`$ fixed core labels excluding the pin and including the endpoint of $f$. Keep its weight $`\epsilon`$. Every support in this family was paid by (1) before the weight change.

The following choices are simultaneously optimal at **all** these rows.

1. For the new layer choose the true core and outside categories with their fixed last bits. Choose pool category with last bit one on each plus and zero on each minus. Indeed the plus probability is $`\rho+\epsilon`$ or $`\rho+2\epsilon`$ and the minus probability is $`\rho`$ or $`\rho-\epsilon`$. The respective closest frequencies are $`\rho+\epsilon`$ and $`\rho`$, strictly by the separation from the other categories. The choice uses exactly $t$ pool states, so it achieves the separate maximum of (2).
2. In the section both weighted and unweighted signs select precisely the core. The probabilities on it are at least $`1-\epsilon`$. Each other probability is at most $`\rho+2\epsilon\lt1/3`$. The weighted bids obey the same signs since the weights lie between one and two. Set the interval endpoints high on the core only. The interval threshold is
```math
             \sigma=\frac{1+(t-2)\epsilon}{2k}.
```
   Indeed the pool mass totals $`1-\epsilon+u\epsilon`$ and $`u-1`$ core labels miss the last mask. Thus $`\epsilon\lt\sigma\lt\rho-\epsilon`$. Take the section variables $`u_i`$ high on core and pool, and $`v_i`$ high off the core.
3. Pair bids are negative inside the core, zero on pairs outside both core and pool, and positive elsewhere. In particular two pool labels have bid at least $`2(\rho-\epsilon)-\epsilon\gt0`$. A core to pool pair has bid at least $`1-2(\rho+\epsilon)-2\epsilon\gt0`$ by summing the anchor contributions and allowing the worst last bid. Choose $z$ one on positive bids only. Take $`z'=\mathbf1`$ since every mask cuts $f$. The cap count already proved makes this point feasible for every row.

Take the word with special bits $`(0,1)`$, the pin and any subset $Y$ of the plus labels, identified with their pair indices. Its hit count is one or two on the anchors and $`|J\cap Y|`$ on the last mask. On the same negative maximizing point the new table therefore contains $`\epsilon g(|J\cap Y|)`$. If needed take any one vertex of a fixed convex expression for its image. It too must win on all the rows. The [disjoint-pair rectangle count](slices.md#one-choice-works-for-the-entire-difference-space) gives the stated lower bound, independently of the candidate joint factors. All mixtures together have the exact but expensive upper bound $`16k+5d+1+\binom kr`$ from the lift slacks and one target coordinate per mask.

## What the test distinguishes

The positive result uses the [segment replacement identity](segments.md#one-set-of-factors-including-inconsistent-columns) at `ba570853c34418fbcf763174913c108e2cc76a42` with **moments** of a predicted distribution and a single capacity to keep that distribution nonnegative. The [private-label grid control](../om-descent/private-labels.md) at `abb900ed47f5547cba61e619585c1980a80d116f` also uses squared discrepancies. Here the weights are specified in advance, with a last mask that can contain the entire pool. The anchors may have no private labels. The [bounded rank control](../om-glue/patterns.md) at `b101f2eb66f4d24f37125832e20c935264d517ac` covers all prices at a bounded moment rank. Here the paid rows can have moment rank $`t+1`$ linear in $n$. The fixed core structure and weight pattern do real work.

The endpoint rows and counterexample all use the same known zero target winner. The negative point used in the lower bound is specific to these perturbed rows. Neither this control nor the earlier failure gives a lower bound after arbitrary redesign. The first missing implication is a cost for adapting the common dictionary across arbitrary real mixture weights without leaving an exposed subset cube. The structural conditions on any replacement are in [the prefix test](prefixes.md). No conclusion is drawn for other objective families.

Run `python3 -B repair.py` here. [Exact checks](repair.py) used 12 size fixtures, 37,104 local payment tests, 212 perturbed rows, 1,971,504 bid or nearest-state checks, 7,152 target losses and 4,065 cap bounds. [Repair.lean](Repair.lean), run as in [the width checks](directions.md#reproduction-and-attribution) with that filename, checks the split cap count, square margin, nonnegative correction, missing pool mass identity and outermost nearest-frequency comparisons. Lean 4.19.0 at trust zero with warnings as errors reported only standard axioms. The coupling, interpolation, full rank and width accounting, simultaneous optimizer and use of the rectangle theorem are hand arguments. The [literature coverage limits](directions.md#reproduction-and-attribution) persist. Priority and independent review are open.
