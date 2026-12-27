# Overlapping cuts and the finite budgets

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/control.py`. The [Python file](control.py) uses the standard library. The printed asymptotic coefficients are approximations. Integer powers certify the brackets in [equation (2)](scale.md). All finite probabilities use rational arithmetic.

## A failure of unclipped averaging

The [construction](construction.md#delivering-one-report) leaves at least $`\eta/8`$ slack in the final error for small $`\eta`$ and then large $n$. With independent public probability $`\eta/16`$ choose a tape with no reads and an ordinary fixed report instead. This remains feasible even if it always fails on the new tapes. There, every conditional crossing risk is $`1/2`$. At the middle column the expected **unclipped** sum over the prefix is at least $`\eta\lfloor B/2\rfloor/32`$, bounded away from zero. A direct claim of $`O(1/B)`$ for this sum would fail. The clipped bound (6) and the explicit overflow term in (9) address this example.

## Exhausting the local moves

For lengths two through nine, the code checks all $43690$ even error masks on the horizontal edges, with end rungs correct. Consecutive pairs in crossing order have disjoint edge supports after adding their intervening rungs. Their union is exactly the full error support obtained separately by integrating the face equations.

For a ladder of length four take two replies per horizontal edge, one per interior rung and gap threshold one. This control is below the allowed length and conditions on correct potential strong votes. Using those correct end data one can XOR a known word to set the corner and both end rungs to zero. A further public uniform mask preserving those three data makes the true horizontal mask uniform over the $32$ even masks for every original input. Undo both masks on output. Number the six horizontal bits from zero in order of crossing, top then bottom. Fit by minimizing disagreement, breaking ties by the smallest integer mask. The two interior rungs are determined by the prefix parities.

Enumerate $`3^6\cdot2^2=2916`$ vote count vectors for each of the $32$ truths. For a truth with $f$ individual reply errors the weight is the product of the binomial multiplicities times $`3^{14-f}`$ divided by $`4^{14}`$. At each history check (11) for every paired mistake. The table gives exact acquisition risks before compression. The grouped rules take both edges at each hit crossing. The cap of two aborts to a fair guess on three hits.

| Rule | Lists including empty | Maximum fresh edges | Mean fresh edges | Worst site error |
|---|---:|---:|---:|---:|
| First fit only | 1 | 0 | 0 | $`96199/262144`$ |
| Test span zero only | 8 | 6 | $`1939119/2097152`$ | $`2211515/8388608`$ |
| Test every pair | 50 | 6 | $`724563/262144`$ | $`239435/2097152`$ |
| Group by crossing | 8 | 6 | $`2057031/524288`$ | $`7979/131072`$ |
| Group and cap at two | 7 | 4 | $`684675/524288`$ | $`146279/524288`$ |

Grouping at equal maximum cost can give fewer lists and more accurate answers at higher mean cost. The tighter cap aborts with probability $`114363/262144`$. There are $61824$ truth and count combinations with two low-gap moves sharing a horizontal edge, counted without weights.

**Two adverse histories.** Take counts of positive binary replies $`(0,0,0,0,0,1,0,1)`$, with the interior rungs last. The fit is mask $0$, the span-zero rule requests nothing and the all-pair rule requests horizontal mask $44$.

* For true mask $36$ the two errors are at different crossings. The move correcting them has gap one. Testing only the two edges at the same crossing misses both.
* For true mask $5$ the errors are the first two top edges. The requested copies correct only the second of them. The remaining wrong first edge now changes the last top site, which was initially correct. This is why (14) counts every remaining wrong horizontal on the path, even when two mistakes originally canceled at a site.

## Full protocol on ten ladders

Take $`\eta=1/20`$, $`B=20`$, $`n=10`$, $`m=400`$, first horizontal repetition $`t=40`$, strong repetition $`g=79`$, and gap threshold six with all spans tested. Keep one first vote at each interior rung. Group both horizontals in each of the $190$ crossings. Buy the hit groups up to $19$ or choose the empty list and abort. The bit and path accounts are

```math
\begin{aligned}
\left\lceil\log_2\sum_{j=0}^{19}\binom{190}j\right\rceil
&=86\le89=\lfloor m\sqrt\eta\rfloor,\\[0pt]
10(38\cdot40+18+3\cdot79)+38\cdot79&=17750+3002=20752 .
\end{aligned}
```

Including all sets of twenty groups would take ninety bits. The report has $52$ bits. A cover of radius $128$ fits by $`2^{52}\binom{400}{128}\ge401\cdot2^{400}`$, so the public mask and shift give compression error at most $`128/400`$ for each word and site.

For $`P(k,z)=\Pr(S_k\le z)`$ put

```math
A(z)=19P(80,z)+4\sum_{j=1}^{18}(19-j)P(80+j,z).
```

This is the sum over all possible pairs in one ladder. For span zero there is one per crossing and for positive span four per pair of crossings. No independence of overlapping pairs is used.

* Any strong failure, including unused copies over all ladders, costs at most $`410P(79,0)`$.
* For the abort event on correct strong votes, first charge $`10A(0)`$ for any preliminary error by (11). Otherwise every requested pair has true score at most six. Twenty hit groups require at least ten such pairs. Markov adds $`10A(6)/10`$.
* With correct strong votes and no abort, any remaining error on the queried ladder costs at most $`A(-6)`$ by (11). This charge is made separately from the abort bound.

Upper bounds for these three terms are $`0.000354486`$, $`0.011144106`$ and $`0.000009003`$. Including compression, the exact bound rounded up is $`0.331507594\lt1/3`$. Even reducing twenty public uniform bits modulo $400$ for the shift adds at most $`400/2^{20}`$ in total variation. This certificate shows feasibility, with no assertion of finite optimality.
