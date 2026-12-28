# Half a bit per ladder is necessary and sufficient before the first design

**The infimum is $`r=1/2`$ bit per ladder, and the infimum itself suffices.** An early label of exactly $`n/2`$ bits can select half the ladders so that at most two pairs cross the selection. The later label can identify every partner needed on that half. This realizes the [parent joint price](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/return.md) $`C=4.13605477205\ldots`$ with the original total budget. At every fixed smaller rate even stochastic, nonuniform joint labels have a strictly higher leading price.

## Statement

Take $`8\mid n`$, $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=2Bn`$ and $`L=\log_3(1/\eta)`$. An arbitrary word fills $n$ disjoint open two-row ladders of width $B$. Each adjacent XOR or upper left bit read costs one, with independent accuracy $`3/4`$ on each occurrence, repeats allowed. Side observations, computations and descriptions are free.

An independent uniform perfect matching $M$ couples the ladders. Each pair receives an independent common flip with probability $`\eta^{1/10}/2`$. The observer alone receives two labels drawn jointly from the matching alone using independent randomness. Write

```math
T=2\lfloor(n/8)\log_2 n\rfloor,\qquad
s=\min(T,\lfloor rn\rfloor),\qquad r\ge0.
```

* Up to $s$ bits arrive before the first list is designed. The menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops is fixed by public tape alone.
* Up to $`T-s`$ bits arrive with first replies and the top endpoint XOR of every ladder, affected by its pair's flip. Only after choosing the second list does the observer receive the matching, both exact row endpoint XORs per ladder and the second replies.
* One fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control serves every late site. The reader sees public coins, this report and its site. There is no matching side information at the reader. Error is at most $`1/3`$ for each word and site fixed before all randomness.

Let $`Q_r`$ minimize the maximum joint reads over paths. Write $`v=4.09965377433\ldots`$ and $`i=4.17245576977\ldots`$ for the [visible and independent prices](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/scale.md#two-score-levels), $`C=(v+i)/2`$, $`G=i-v`$. Let $`h^{-1}`$ invert binary entropy in bits on $`[0,1/2]`$. Uniformly for sufficiently small slack and then sufficiently large admissible $n$ at that slack,

```math
\begin{aligned}
\frac{Q_r}{mL}
&\ge C+G h^{-1}\!\left((1/2-r-1/n)_+\right)
 -O\left(\frac{\log L}{L}\right),\\[0pt]
\frac{Q_r}{mL}
&\le C+O\left(\frac{\log L}{L}\right)
\qquad(r\ge1/2).
\end{aligned}
```

Thus for $`r\ge1/2`$ the inner lower and upper limits both tend to $C$ as slack vanishes. For fixed $`r\lt1/2`$ even the outer lower limit of the inner lower limit exceeds $C$ by at least $`G h^{-1}(1/2-r)`$. For instance, at $`r=0.49`$ the gap exceeds $`0.00006066832`$. The exact subcritical price, convergence at each fixed slack and a joint growth regime are outside this result.

## Why the boundary works

1. [Select a half, (1)–(4)](cover.md). A half is closed if every partner of its members is also in it. A fixed half is closed on a fraction between $`2^{-n/2}`$ and $`2^{1-n/2}`$ of matchings. Allowing two crossing pairs multiplies that fraction by $`1+n^2/8`$. Now $`2^{n/2}`$ random halves have expected missed count below one, so a fixed family of that size covers **every** matching.
2. [Name its partners, (5)–(6)](cover.md#describe-all-incident-edges-within-the-second-floor). Describe only the pairs incident to the chosen half, including the two possible outside partners. Their ranks fit within the remaining bit budget for all admissible $`n\ge176`$. Extra early capacity can carry part of that rank. No rounding allowance is added.
3. [Pay for all reads, (18)–(21)](protocol.md). Use the cheaper first counts on the half. At selection cancel each disclosed pair's common flip. An outside partner still pays for all of its more expensive first votes. A universal menu, hard caps on requests and one padded Hamming cover give the path and pointwise guarantees.

## Why no lower early rate works

1. [Price the actual design, (7)–(11)](necessity.md). The two labels together qualify for the previous arbitrary-channel refinement. Conditional replay preserves their timing and the entire chosen second list. In the lower test one report forces an extra charge for cheap first counts where no partner is identified.
2. [Find a closed half, (12)–(13)](necessity.md#from-fractional-counts-to-a-closed-half). Turn each ladder's first counts into a fractional weight in $`[0,1]`$. Complete or trim the identified edges to exactly $`n/4`$ genuine pairs. The price excess controls the average absolute error of those weights as predictions of membership in the resulting half. There is no assumption that the protocol outputs this half.
3. [Charge the early information, (14)–(17)](necessity.md#the-early-label-has-to-contain-information-about-the-matching). Any such half restricts the matching to a fraction below $`2^{1-n/2}`$ of all possibilities. Binary entropy bounds the remaining uncertainty from the first design's prediction error. At the threshold an attaining sequence must carry asymptotically half a bit of actual matching information per ladder before first design. [An alternative counting argument](adverse.md) bounds the probability of coming close to **any** closed half, including one selected after seeing the entire matching.

[Giving the site before the reads](protocol.md#site-first-control) instead gives leading total $`B\log_3 B`$ for every split.

## Receiving decision and verification

The supervisor provisionally accepted both parent prices and their strict ordering, subject to independent review. No threshold was supplied. My [forecast](prediction.md) at `e892db406e8ca06894c4403e0c6f6412535c26ff` disclosed the previous exact-cover heuristic. **The predicted infimum, attainment and price interval all survive.** The rival open boundary and the larger rate based on preserving the direct record both fail.

The finite cover is at `feb6b433d6a711d031b7ca60c3c6c4a03805982b`, the two price bounds at `2058e0d443700232ff366da02069b863e01da778` and the [verification](verification.md) at `6b3107f9674bffa84c667b3adfd72f9dd549a914`. Exact calculations include a nonuniform label test, $59049$ fractional centre and radius checks, separate bit floors and rational price bounds. Lean checks seven finite results. The full protocol and probabilistic proof remain hand arguments. [Source comparisons](sources.md) separate established covering and information facts from their role in the noisy-read problem. Priority and independent review remain open. No unrestricted complexity class conclusion follows.

**Recommendation for the prediction obligation.** Retain the attained threshold as an author candidate. Review the conditioning and extra read charge in (9)–(11), the conversion to prediction error in (12)–(13), and the all-path cost with two outside partners in (20). The receiving supervisor's decision on this return is pending.
