# A limited menu gives a strict intermediate cost

**Candidate for the prediction obligation.** The leading coefficient is $`2.786047074\ldots`$. A hard feedback allowance of $`\lfloor m\sqrt\eta\rfloor`$ bits per public tape buys a strict improvement over one fixed list. It retains a strict penalty compared with unrestricted choice of a second list.

## Experiment and answer

Let $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=nB^2`$ and $`L=\log_3(1/\eta)`$. An arbitrary word occupies $n$ disjoint open square grids of side $B$. A unit read gives either an adjacent horizontal or vertical parity, or an upper left bit, with fresh independent accuracy $`3/4`$. On each public tape fix a first list and a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops. Choose one using the first replies. Both lists are fixed before their own replies. The observer keeps both transcripts. Only public coins, a fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and the late index reach the reader. Require error at most $`1/3`$ for each word and site fixed before coins and noise. Descriptions and computation are free. Let $`T(n,\eta)`$ minimize maximum total reads over paths.

Write $`D_3`$ for Bernoulli relative entropy in base three. Take the unique $`a\gt1`$ satisfying

```math
aD_3\!\left(\tfrac12+\tfrac1{4a}\,\middle\Vert\,\tfrac34\right)=\tfrac12.
```

With $`d,\lambda`$ from [equation (2)](scale.md#large-deviation-rates), [the lower bound](converse.md) and [the matching construction](construction.md) give

```math
\lim_{n\to\infty}\frac{T(n,\eta)}m
=\frac a2 L-\frac{\log_3 L}{4d}
 +\frac{1-\lambda}{2d}\log_3\ln L+O(1)
\qquad (\eta\downarrow0).
```

In particular the requested double limit after division by $`mL`$ is $`a/2`$. The [endpoints](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/return.md) use exactly the same grid, report and error.

| Choice of follow-up | Leading reads per site divided by $L$ |
|---|---:|
| One fixed list | $`1/(2\log_3(2/\sqrt3))\approx3.819`$ |
| Limited menu | $`a/2\approx2.786`$ |
| Arbitrary second list | $1$ |

If the observer learns the index first, the [single path](construction.md#report-and-limits) fits the menu at fixed slack for all sufficiently large $n$. Its cost stays at the unrestricted two-list benchmark.

## What determines the price

**Converse.** Near the minimum report rate, one common vector of possible answers forces small mean error when testing one site given all the other truths. On each checkerboard color the absolute first scores use disjoint noise signs. For each site choose one score according to its first count. Too few first reads make this score both frequent and costly to miss. Inequality (9) pays for the shortfall with second reads, residual error or information about that score in the selected list. The information sums to at most twice the entropy of the list across both colors. This works even with uneven counts and arbitrary padding. In particular, the lower bound survives replacing the hard menu cap by the same budget on conditional entropy in bits under a uniform input.

**Construction.** Fit all repeated parity replies, then identify sites where flipping just one fitted bit has little cost. Buy fresh votes on all stars in any group hit by such a request and refit under the new constraints. One menu entry can serve many patterns. Groups cost only a bounded number of extra reads per site overall and permit order $`\ln L`$ feedback bits per requested site at the target density. The first fit can conceal a necessary repair. On a missed short cycle this requires a negative tail, a longer incident error cycle or two adjacent stars with nonpositive scores. Their one shared edge must be counted twice in the exponential moment.

**Cost of sharing.** As a check on the factor two, replace the physical reads by direct noisy reads of arbitrary individual sites, keeping the same menu and late report. The corresponding cost per site is $`K+O(1)`$ for $K$ in [equation (3)](scale.md#the-paired-tail-probabilities). In (7)–(9) one color now suffices and every read contributes once. For the upper bound take the first count from (4) at each site, request a fresh strong majority when the absolute score is at most $h$, and use the same groups. The request and missed-error bounds are the two tails in (4). Independent site counts give the same abort control and the report is unchanged. Thus on the square the ability of a parity to serve two tests is realized to bounded additive error despite interference. The [earlier singleton analysis](https://github.com/amcnamara/research-complexity/blob/cd100aae043fd13d7907224606e8ec32d3579684/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-slack/return.md) allowed fully adaptive reads.

## Status and decision

I authored the earlier endpoints at `c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28`. The receiving supervisor accepted their forecasts as matched by an author proof and asked to test grouped covers. My [prospective forecast](prediction.md) at `e89b79ecb52a137731d5b4cf5ee753a115eddf31` placed the new coefficient strictly inside the interval and in $`[2,3.5]`$. Both predictions survive. The exact root and smaller terms came from the analysis.

* [Thresholds](scale.md) and [converse](converse.md) at `aca6290e32e1cc7b8cf1860cecffeb0818dd11ea`. [List construction](construction.md) at `2de1ec450dba6ff97083c1034f70b1841e7d805f`.
* [Exact controls](experiments.md) and [Python](control.py) at `5de34da4e122d51bf9732effabf8b195ef152fe9`. Grouping pairs on the four-by-four control reduces sixteen lists to four with more mean reads. On the allowed side $20$ a separate certificate uses at most $87$ menu bits of $89$, a $52$-bit report and at most $27272$ reads with error below $`0.332212`$.
* [Lean verification](verification.md) at `51a64284dfd8cbf3f6a90144c7f4d6bb28fc96e9` covers the joint tail for adjacent stars. The rest is a hand proof. Independent review is pending.
* [Source comparison](sources.md). Lalitha and Javidi already give the scalar exponent tradeoff. The selection information, covering and geometric arguments have antecedents. Priority for the combined bound is open.

Return this candidate for independent review. Check (9) for a highly uneven first design and (14) when the preliminary minimizer conceals a tie. The supervisor's decision on this transfer is pending. A distinct follow-up would test whether the factor two survives on graphs where short overlapping cuts defeat the six-edge estimate. No joint limit or complexity class consequence is claimed.
