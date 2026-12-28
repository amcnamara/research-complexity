# An inverse-polynomial gain is equivalent to uniform fraction estimates

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Short tables](gate.md) · [Verification](checks.md) · candidate

**Yes, allowing a loss in the exponents.** The first loss from extracting a single deadline out of mixed counts is the ratio of the mixed error scale to the target population. It depends exponentially on the **new description length**. A fixed slowdown with the varying deadline written on a separate tape keeps this length small enough. In the opposite direction, even a crude bound on the terms beyond the requested deadline range leaves a positive exponent.

## Start with uniform mixed totals

Use the [CLOCK language](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). For a valid table $e$ of bit length $k$, count each binary word of length $r$ once if at least one legal path accepts from time zero through transition $`2^a`$, inclusive. Write $`A_e(r,a)`$ for this count and set

```math
 T_e(\ell)=\sum_{2k+2r+a+2=\ell} A_e(r,a),\qquad
 W(\ell)=2^{\ell/2}/\sqrt{\ell}\quad(\ell\ge1).
```

All sums use nonnegative integer indices. Consider these two statements with **one deterministic machine per statement**, common time constants, no advice and no free preprocessing.

* **Mixed** $`M_\beta`$. On $`(1^\ell,e)`$ output an integer in time $`2^{O(\ell+1)}`$. For every sufficiently large $`\ell`$, simultaneously for all valid $e$, absolute error from $`T_e(\ell)`$ is $`O(W(\ell)\ell^{-\beta})`$ with one common constant. Infeasible bins have value zero.
* **Fraction** $`F_\epsilon`$. On $`(1^r,1^a,e)`$ output a dyadic estimate of $`A_e(r,a)/2^r`$ in time $`2^{O(r+1)}`$. Write $`R=r+1`$. For every sufficiently large $r$, simultaneously for all valid $e$ and all $a$ with $`k\le\epsilon\log_2 R`$ and $`1\le2^a\le R^{1+\epsilon}`$, the absolute error is at most $`R^{-\epsilon}`$.

Numerical fields are separated. Use bounded scans and arbitrary early answers outside the relevant range. In particular in the mixed problem stop when $`2k+2\gt\ell`$ is certified. In the fraction problem one may cap each of $a,k$ by $`r+1`$, since the promised bounds eventually fit. Rounding a fraction to an integer numerator over $`2^r`$ adds at most $`2^{-r}`$ error, harmless for the implications below. All accuracy limits here are uniform, including their onsets.

## The batch premise

Only the batch comparison assumes the [exact graph image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size). Use one fixed sentence and one simple subcubic graph at the specified size, with exactly half the singleton marks successful. Let $B(n)$ be the existence bit and $B(0)=0$. For fixed positive integers $c,d$ assume the only possible positive sizes with answer one are

```math
 S(j)=2c(2j+4+(j+2)^d)^2,\quad j\ge1,\qquad p=2d,\quad \rho=1/(2p).
```

The answer at $S(j)$ is the published CLOCK bit for $y$ when the canonical binary numeral of $j$ is $1y$. The frame for $y$ is $`P(e)P(w)1^a`$, $`P(x)=1^{|x|}0x`$, with malformed inputs rejected. The batch receives only the unary horizon, with no graph or marked vertex.

**Batch** $`P_\delta`$. One deterministic procedure on $`1^X`$ outputs binary integers for all $`0\le N\lt X`$ in total time polynomial in $X$. At every sufficiently large dyadic $`X=2^h`$ the mean absolute error against $`\sum_{n=1}^N B(n)`$ is at most $`2^{\rho h}h^{-1/2-\delta}`$.

## Quantitative conclusion

The existence of **some positive exponent** in each of the three statements is equivalent. The following transfers suffice. Let $C$ be the absolute constant in [the table bound (1)](gate.md) and $`\lambda=\log_2(101/100)`$.

| Given | Obtain |
|---|---|
| $`P_\delta`$ | $`M_\beta`$ for every $`0\lt\beta\lt\delta/3`$ |
| $`M_\beta`$ | $`F_\epsilon`$ for every $`0\lt\epsilon\le1`$ with $`(C+3/2)\epsilon\lt\beta`$ |
| $`F_\epsilon`$ | $`M_{\epsilon/2}`$ |
| $`M_\beta`$ | $`P_\delta`$ for every $`0\lt\delta\lt\lambda\beta`$ |

The strict inequalities absorb fixed multiplicative constants where the requested bound has leading coefficient one. No optimality of these losses is asserted.

## From mixed to one deadline

Apply [the exact two-table identity](gate.md). Use the actual bit lengths $`k_\pm`$ and $`\ell_\pm=2k_\pm+2r+a+b+2`$ with $`D=2^b`$ absolute. Subtract the two estimates, clip the difference to $`[0,2^r]`$ and divide by $`2^r`$. For each call the exact conversion from one mixed unit of error to fraction error is

```math
 \frac{W(\ell_\pm)}{2^r}
 = 2^{k_\pm+1}\sqrt{\frac{D\,2^a}{\ell_\pm}} . \qquad (6)
```

The underlying shorter-length contributions cancel exactly. The two estimation errors can add in absolute value. The factor in (6) appears **before** any summation over descriptions. Charging the old table length or ignoring the scale in the new header and rows would give an unjustified rate.

On the simultaneous range of $`F_\epsilon`$ we have

```math
 k_\pm\le C\epsilon\log_2 R+O(\sqrt{\log_2 R+1}),\qquad
 \ell_\pm=2r+O(\log_2 R+1).
```

Consequently the total fractional error is $`O(R^{-\beta+C\epsilon+\epsilon/2+o(1)})`$, uniformly in that range. The displayed strict condition gives at most $`R^{-\epsilon}`$ for all sufficiently large $r$. This covers $a=0$ as well. For the common time bound, construct the two tables after bounded scans and return zero if either query length exceeds $`4R`$. This cap is eventually inactive in the whole promised range. Listing the tables costs polynomial time in $`k+a+1`$. Both mixed calls, reading their full outputs, subtraction, clipping and writing the numerator take $`2^{O(r+1)}`$ time even for estimates as long as the running time.

## The common clipping bound

For the other directions we use the [short-history charge](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) at parameter $`\ell`$. In a feasible bin let $l$ be the exact contribution from pairs $`(j,a)`$ with $`(k+1)2^a\le\ell`$. The earlier bound charges $`2^{O(\ell+1)}`$ time with an absolute exponent, including all data words and membership of a word counted just once. It uses the CLOCK bound of at most $k$ rows, at most $`2^\ell`$ padded histories per word in this part and polynomial verification cost per history. No such exact cost is assumed on the remaining pairs.

Let $w$ be the sum of $`2^j`$ on the remaining pairs. Clip any mixed estimate to $`[l,l+w]`$. Its error cannot increase and is now at most $w$. If there are remaining lengths let $m$ be the largest and $`H_*=2^{\ell-2k-2-2m}`$ its deadline. Then

```math
 \frac{w}{W(\ell)}
 \le\frac{2^{m+1}}{W(\ell)}
 =2^{-k}\sqrt{\ell/H_*}
 \le 2^{-k}\sqrt{k+1}. \qquad (7)
```

In fact the middle expression bounds the capacity of **any** nonempty subset of pairs using its own largest $m$ and least deadline $`H_*`$. The final inequality uses $`(k+1)H_*\gt\ell`$. Empty tails cost zero. [Weights.lean](Weights.lean) checks the finite squared bounds.

## From fractions back to all mixed totals

Take $l$ exactly. For each remaining pair $`(j,a)`$, use the fraction estimate on that pair, multiplied by $`2^j`$, rounded to an integer and clipped to $`[0,2^j]`$. A call outside its eventual guarantee contributes at most the capacity of that term in error. No threshold depending on an unknown onset is used by the procedure.

For large $`\ell`$ split the analysis as follows.

1. If $`k\ge\epsilon\log_2(\ell/4)`$, (7) bounds the entire normalized error by $`2^{-k/2}\le(\ell/4)^{-\epsilon/2}`$, since $`k+1\le2^k`$.
2. Otherwise the terms with $`2^a\gt(\ell/4)^{1+\epsilon}`$ have normalized total capacity at most $`2^{-k}\sqrt{\ell/(\ell/4)^{1+\epsilon}}=O(\ell^{-\epsilon/2})`$ by the subset estimate. This includes any very small data lengths.
3. On the remaining terms, $`2k+a=O_\epsilon(\log\ell)`$. Thus $`j+1=(\ell-2k-a)/2\ge\ell/4`$ eventually. Both input bounds for $`F_\epsilon`$ hold with $j$ in place of $r$, and the common onset is passed. Their fractional errors including rounding are $`O(\ell^{-\epsilon})`$. Multiplying by the capacity bound (7) gives normalized total error $`O(\ell^{-\epsilon})`$ here.

There are at most $`\ell+1`$ calls. Numerical fields and the source table are all of length $`O(\ell+1)`$. The full input preparation, calls, arithmetic and output fit $`2^{O(\ell+1)}`$. The geometric capacity bound avoids multiplying a worst fractional error by the number of pairs. This proves $`M_{\epsilon/2}`$.

## From the batch to uniform mixed totals

Use the [two empty intervals](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-the-table-to-one-total) at the **same** offset $`h=p\ell+h_0`$ for all descriptions. Let $`J=2^\ell`$. In the band $`[J,2J)`$ a fixed prefix $`1P(e)`$ occupies an index bin $`[A,A+D_0)`$, $`D_0=2^{\ell-2k-1}`$. A valid description contains a zero, so the next bin fits. For $`D_0\ge4`$ the two initial quarters have no successes because the tail starts with two zeros. The first encodes the empty data field, the second violates the deadline suffix. Consecutive sizes in the band are separated by at least $`G=J^{p-1}`$. With $`Q=D_0G/4`$ the true prefixes at $`S(A+D_0)+i`$ and $`S(A)+i`$ differ by exactly $`T_e(\ell)`$ for $`0\le i\lt Q`$. All these arguments are distinct and below $`2^h`$ for one sufficiently large fixed $`h_0`$. If $`D_0=2`$ the only pair is short and exact.

Average the differences of the batch outputs and round. The mean error is amplified by at most $`2^h/Q=2^{h_0+2k+3}`$. After division by $`W(\ell)`$ and clipping, the normalized error is bounded by

```math
 \min\{C_1\,4^k\ell^{-\delta},\ 2^{-k}\sqrt{k+1}\}. \qquad (8)
```

One rounding unit divided by $`W(\ell)`$ fits the first term for all large $`\ell`$. For $`0\lt u\lt1/3`$, bound the minimum by the first term to power $u$ times the second to power $`1-u`$. This gives $`O(\ell^{-u\delta}2^{-(1-3u)k}(k+1)^{(1-u)/2})`$, uniformly $`O(\ell^{-u\delta})`$. Take $`u=\beta/\delta`$. Writing the unary horizon and running the batch, reading all outputs and summing and rounding with their actual bit lengths cost $`2^{O(\ell+1)}`$. The same holds for the clipping operation.

## From uniform mixed totals to the batch

Let $`n_k`$ count valid descriptions of length $k$. The [unary grammar bound](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-summable-description-tail) gives $`n_k2^{-k}\le C_2(100/101)^k`$. To recall the source of the saving, at $`z=101/200`$ a unary number has mass $`v=z/(1-z)`$ and a move has mass $`w_0=z+z^2+z^3`$. One unrestricted row on $t$ tapes has mass $`v^2(v^2w_0)^t\le v^4w_0\lt1`$ for $`t\ge1`$. With row count fixed by one of the four header numbers, the sum of the masses of valid descriptions is at most $`v^4`$.

Apply (7) and the same interpolation to $`\min\{C_3\ell^{-\beta},2^{-k}\sqrt{k+1}\}`$. For $`0\lt u\lt\lambda`$ the normalized sum of absolute errors over all descriptions at one length is at most

```math
 C_4\ell^{-u\beta}
 \sum_{k\ge0} 2^{-(\lambda-u)k}(k+1)^{(1-u)/2}
 = O(\ell^{-u\beta}). \qquad (9)
```

Treat the finitely many initial lengths by their clipped bounds. Choose $u$ with $`\delta\lt u\beta\lt\lambda\beta`$.

Use the [right-edge placement](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-totals-back-to-a-table) for every feasible bin with $`\ell\le b_0=\lfloor h/p\rfloor`$. Put its estimated total at size $`S(A+D_0)`$, ignoring contributions at or beyond the horizon. No larger band can contribute because $`S(j)\ge j^p`$. The mean loss from replacing delayed true totals by estimates is at most the sum of their absolute errors, including in a partial final band. By (9) this costs $`O(2^{b_0/2}b_0^{-1/2-u\beta})`$. Indeed split the sum at half the last length and use geometric growth in the upper half.

For the location loss, successive sizes differ by at most $`C_5G`$ in this band, by the fixed polynomial for $S$. A data length $j$ forces its first $j$ tail bits to one. Each of its at most $`2^j`$ successes moves by at most $`C_5GD_0/2^j`$ positions in the prefix table. Clipping the horizon only reduces that bound. Bin widths sum to at most $J$ since the table frames are prefix-free. Thus location loss in the mean is at most $`2^{-h}\sum_{\ell\le b_0}C_5(\ell+1)2^{p\ell}=O(h+1)`$. Both losses together satisfy the required bound eventually, since $`u\beta\gt\delta`$.

There are $`2^{O(h+1)}`$ candidate frames and bins. Validate, call the mixed procedure, clip, accumulate delayed contributions and write every prefix in time $`2^{O(h+1)}`$, polynomial in $X$. Even a full scan of each exponential-length output and polynomial work in that length fit. Clipped counts and the actual prefixes use $`O(h+1)`$ bits per entry. On other horizons output zeros. This completes the equivalence.

**Limit.** These are comparisons of existence statements. The rate lies between the previous little-o comparison and the [power-saving criterion](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md). The allowed additive error on a population can far exceed one word. No estimator, unrestricted lower bound or unary size decision is obtained unconditionally.
