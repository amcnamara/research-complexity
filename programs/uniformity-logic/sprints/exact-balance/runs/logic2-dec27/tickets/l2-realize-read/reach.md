# A cube-root estimate for arbitrary words

Use the [time and motion argument](motion.md) without any tape hypothesis other than the actual reach bound $W$. Write $L$ for the original logarithmic strip length. We improve the number of names for the endpoint step. All conditions below are on explicit integers or on the actual source before the test of laws.

## A longer bracket at additive cost

For $`\eta=1/(4N^3)`$ as in [the product estimate](product.md#one-scale), take $`L_\eta,A_\eta`$ as in [(7)](interval.md#relative-precision-for-a-long-segment). Let $`K=\max(L,L_\eta)`$ and require $`2K\lt s`$. The [same no-short-return argument](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons) gives an uncut strip of length $K$ in one of the vertical directions, by trying a forward path from the first column and using the backward path if necessary. A shorter return would exhaust the $s$ units of first-column mass by at most $`2K`$ immediate representatives. Keep the actual paths. Transfer the direction to the head and pivot by testing the successive comparisons. Keep their paths and any original strips for horizontal comparisons, even when the original and the longer paths use different directions.

One can now use **all** the heights of these longer paths in [(5)–(7)](interval.md). First measure the open segment digit total at the tested row by the ordinary strips. The recurrence to other heights uses only the two endpoints and the row multiplier at each step. Crucially, in (6) we need only
```math
 O(K+(m+1)(L+1))
```
extra names, **not** a path of length $K$ for every factor. Here is the reduction.

* At either chosen height sum over an intervening cell **at that height**, testing its order there with the retained endpoints. Use its own digit there. All comparison strips for this reading have the original length $L$. A tied-row reference can be inserted by unit mass. The height itself may be outside the interval of measured numerical times. It is specified by the retained path, and needs no time reading.
* Conditional on the long endpoint paths, the mass of the intervening cells at that height equals the mass at the original row. This identity holds with any fixed additional readings in budget. Reindex one step at a time with the endpoints retained. Each identity compares two single-cell sums with the same external tests, using just that pair of rows for the summand. Similarly sum the digit equation on one segment at a time. Thus the nonnegative expressions for $`S-J`$ and $`U-S`$ need only a cell at the selected height, since their **conditional sums** have the indicated values.
* In a product keep the other factors' choices, including the readings at any other heights. Apply this one-factor identity in that conditioning, then sum. When replacing the next factor, keep the earlier replacements. No agreement of unknown positions at separated heights is being presumed. This proves the multiplication rule with precisely the additive charge above.

## A finite sufficient level

Let $`M\ge2`$ be integral, $`B=M^2,\ N=8M,\ c_*=64N`$. Choose integers $`h,A\ge1`$ such that
```math
 A\ge 8A_\eta,\qquad T=AB^h\ge512W.
```
Here $h$ counts polynomial scales, independently of the earlier time horizon. Use
```math
 p=2A,\qquad q=\lceil\log_2(48sAB)\rceil,\qquad
 m=(N-1)q\sum_{i=0}^{h-1}c_*^i.
```
Maintain exactly the window moments of [the step proof](motion.md#step-invariant-and-the-last-write) through this degree, with the indicated $p$. At a disputed pop take the nonperiodic competing extension $v$ from [the overlap argument](endpoint.md#why-one-of-the-two-words-qualifies). Apply the coefficients of $`P_*`$ from [the product estimate](product.md#several-scales) to the power sums, after retaining the first $`p+1`$ cells. We get the same total in expectation as on the comparison stack.

For each possible pivot insert the long endpoint readings by normalized selection. These give $J,U$ for that pivot, with $`J\ge U/6`$ and the relative bound when $`U\ge A/8`$. Denote its formal number of nearer cells by $S$. Its contribution per unit of pivot mass has modulus at most $`G_*(J,U)`$ by (6). We bound the **sum** as follows.

1. If $`U\gt T`$, every affordable refinement has $`\mathcal L[S]\ge U/6`$. Iterating with ordered choices gives $`\mathcal L[S^m]\ge(U/6)^m`$. Thus (11) bounds the absolute contribution by $`(192/T)^m\mathcal L[S^m]`$ for that pivot. Summing these bounds uses the nonnegative top moment before choosing the pivot. The resulting bound is $`s(192W/T)^m\le s\,2^{-q}`$. Here one uses actual starts of $v$ only on the comparison side.
2. If $`A/8\le U\le T`$, the product estimate gives at most $`2^{-q}`$ per unit, hence again at most $`s\,2^{-q}`$ overall.
3. If $`U\lt A/8`$, the start must be in the retained prefix at an actual offset $`i\lt A/8`$. Indeed any other pivot has at least $`\lceil A/8\rceil`$ intervening cells by immediacy, contradicting (5). The offset on the prefix path is observable. At most one such position can be a start of $v$, even across the tests in the sum in the sense of total conditional mass at most one. Extend the retained path once by at most $A$ more cells, stopping at the cut, to see the whole set of candidate windows. Their indicators sum to at most one by nonoverlap. Restrict back to bound the corresponding sum of probabilities, including when split further by the strips. At the first position the contribution is one per unit. At any other position $`U\ge i\ge1`$, hence $`J\ge1/6`$, and the bound is $`1-1/(6AB)`$.

In particular if the first window is $v$ its unit mass is in case 3 and no other start there is possible. The total is at least $`1-2s\,2^{-q}`$. In its absence the total is at most $`1-1/(6AB)+2s\,2^{-q}`$. The intervals are disjoint by the choice of $q$. The same bounds apply to the ordinary comparison, taking $`J=U=i`$. Equality therefore forces the first-window answer. Only the comparison used actual integer starts away from the exposed prefix. This completes the induction and hence gives existence by [the cut and decision proof](motion.md#decisions-and-simultaneous-cost).

In the budget there replace $a$ by
```math
 a'=10^{12}(d+f+2)^3\big(b+2+p+K+(m+2)(L+1)\big)
```
and use level $`\min(n,10a')`$, with $d$ the given timer exponent and $f$ the number of physical tapes. The external limit for the moments is $`a'`$. In addition to the old fixed and one-term reserves, at most ten paths of length $K$ suffice including both directions at the first, the head and the pivot, and a test for early return. Reindexing the short comparisons of one term and the digit equation requires at most a constant number of extra strips beyond those charged to the $m$ choices. The new allowance covers the extra prefix for case 3. The same external limit is available again at the next tick. No joint sampling of the exponentially many terms of a product expansion is required.

## Size of the parameters

For **effective finite choices** one may take $`\tau=\eta/16`$ and use the following version of the spacing search of [the interval proof](interval.md#relative-precision-for-a-long-segment). Among integers $`1\le t\le\lceil 64/\tau\rceil`$ and $`0\le u\le t`$ find one with
```math
 0\lt \rho=\frac{|2^t-6^u|}{\max(2^t,6^u)}\lt \tau/8.
```
There is one by the pigeonhole principle on the circle of length $`\log6\lt2`$, using the indicated number of equal subintervals and one more point. Take $`L_\eta=t\lceil 2/\rho\rceil`$ and $`A_\eta=\lceil12(L_\eta+1)/\tau\rceil`$. The logarithmic step lies between $`\rho`$ and $`2\rho`$, so these choices suffice. Only an integer comparison of powers is needed. If the long strip is unavailable use the earlier [square-root estimate](motion.md) or a full law. One can minimize over all successful finite parameter choices.

To get an asymptotic order use [Bondareva, Luchin and Salikhov, Theorem 1, p. 18](https://www.mathnet.ru/eng/cheb619) as in [the parent's scale calculation](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md#separation-and-deterministic-waits). The cited input is that for sufficiently large $`H=\max(|a|,|b'|)`$, integer coefficients satisfy $`|a\log 2+b'\log3+w|\gt H^{-4.116201}`$ with integer $w$. Take $`a=t-u,\ b'=-u,\ w=0`$. Since $`t/2\le H\le t`$ and the finitely many other steps are nonzero, the search above gives
```math
 \rho^{-1}=O(\tau^{-4.116201}),\quad
 L_\eta=O(M^{15.348603}),\quad A_\eta=O(M^{18.348603}).
```
The last two exponents are $`3(1+4.116201)`$ and $`3(2+4.116201)`$. This estimate is for the size of the finite parameters only. It imports no explicit numerical threshold.

For $`W\ge L^2`$ use
```math
 h=19,\qquad M=\max(2,\lceil(W/L^2)^{1/57}\rceil),\qquad
 A=8A_\eta+512\lceil W/M^{38}\rceil .
```
Then $`T\ge512W`$. We have $`M^{19}=O((W/L^2)^{1/3})`$, $`K=O(L+M^{19})`$, $`A=O(W^{1/3}L^{4/3})`$, $`q=O(L)`$ and $`m=O(M^{19}L)`$. In particular the long strip fits on all sufficiently large schedules since $`W\le s`$. For $`W\lt L^2`$ the direct prefix and zeroth moment cost $`O(b+W+L)`$ fits the same estimate. This proves a sufficient level, truncated at $n$, of order
```math
 b+W^{1/3}(\log n)^{4/3}.
 \qquad (12)
```
This is an asymptotic consequence with the cited input. Even without a quantitative logarithm theorem, fix $M$ arbitrarily large, use the same finite spacing search, take $`A\asymp W^{1/3}`$ above the fixed threshold and use the least $`h\ge1`$ making $`AB^h\ge512W`$. Then $`c_*^h=O_M(W^{(2/3)\log_B c_*})`$ and $`\log_B c_*\to 1/2`$. Thus for any fixed $`\epsilon\gt0`$ one also obtains $`O_\epsilon(b+W^{1/3+\epsilon}(\log n)^2)`$ with effective constants, handling bounded small sides by a full law. Both versions use the same supplied time condition.
