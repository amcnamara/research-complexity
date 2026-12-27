# Why even perfect early hints cannot beat the pair construction

Use the [two rows of the comparison](scale.md#two-score-levels). Set $`A=aL`$ and $`D=2000\log_3 L`$. For the first row we give the observer **all** individual top parities at selection, a valid lower experiment by (2). For the second row we use independent flips with probability $`\eta^{1/10}/2`$. Both observers get both exact endpoint parities on each ladder after selection. We prove, for sufficiently large $L$ and every even $n$,

```math
T\ge nN(A-2D). \qquad (12)
```

This proof uses a single class of first counts. It leaves logarithmic error in reads per site. The more precise [earlier proof](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/converse.md) instead sums across deficits of all sizes.

## The report supplies many votes on one parity

Test independent fair word bits $X$. Collect the independent tapes, including reader randomness coupled across indices, in $V$. Noise in measurements is excluded. From the report $C$ and $V$ form the vector $Y$ of answers at all indices. With $`E=X\oplus Y`$, entropy in nats satisfies $`H(E)\ge H(X\mid C,V)\ge(m-|C|)\ln 2`$, where $`|C|`$ is the fixed bit length. The pointwise guarantee gives $`\mathbb E|E|\le m/3`$ for Hamming weight. Hence cross entropy against the product of Bernoulli $`1/3`$ errors is at most $`mH_2(1/3)\ln 2`$. Divergence is at most $`m\eta\ln2`$.

By entropy subadditivity across rows and convexity, on the top row of a uniform ladder the divergence from that reference is at most $`2B\eta\ln 2=O(1)`$. For $`s=\lfloor N/(100L^3)\rfloor`$ we have

```math
\Pr(\text{some top interval of length at least }s
\text{ has at least half errors})=O(1/s). \qquad (13)
```

The reference probability is at most $`B^2e^{-s/18}`$ by Hoeffding. Binary divergence for an event of probability $p$ with reference probability $q$ is at least $`p\ln(1/q)-\ln2`$. Since $`s/\ln B\to\infty`$, (13) follows. It allows the interval to depend on the measurements.

## Conditional risk with the actual second list

Reveal to a test estimator the anchors and every rung. This leaves the top horizontal differences independent and fair. The bottom reply at each crossing can be corrected by the two neighboring rungs to give another noisy copy of that top difference. Together the two exact endpoint parities reveal only the XOR of the top differences given the rungs.

Fix the tapes, these revelations, all first replies and the early hints. Keep the second list chosen at this very record. On one ladder remove just its early likelihood, renormalizing to a law $`P_*`$. This is the product of first posteriors from the horizontal data with fresh second replies for that fixed list. It does not invoke the selector again. The lesser first probability at a crossing of absolute score $v$ is $`1/(1+3^v)`$. The other ladders carry no further information on this one at the fixed record in either lower experiment.

Choose two ordered groups of crossings with room for at least $s$ sites between them. Reveal all the remaining differences on this ladder to the estimator **after** selection. Let $r$ be the lesser probability under $`P_*`$, at the first record, for the XOR of these outside differences. Test the parity of the first group. Every top answer from the first site after the last crossing of that group through the site immediately before crossing the next group is a vote for this parity, after adjusting by the known differences and anchor. Majority failure implies the event in (13).

Let $`p,q`$ now be the posterior probabilities of odd parity in the two groups after their second replies under $`P_*`$. Put $`b_0=\min((1-p)(1-q),pq)`$ and $`b_1=\min((1-p)q,p(1-q))`$. These are the two smaller masses for the target given the even and odd combined parities before the early likelihood. Write $e$ for the early flip probability in the lower experiment, zero or $`\eta^{1/10}/2`$. If $u$ is the outside XOR probability of agreeing with the recorded early hint, set $`t=e+(1-2e)u`$. The conditional Bayes error under the actual law, averaged over the additional revelations and second records, is

```math
\frac{\mathbb E_*[t b_0+(1-t)b_1]}{Z}
\ \ge\ \max(r,e)\,\mathbb E_*\min(p,1-p,q,1-q). \qquad (14)
```

Here $`0\lt Z\le1-e`$ is the probability of the observed early bit under the channel applied to $`P_*`$. To see the identity, fix the outside truths. The exact endpoint parity distinguishes the two cells. The early likelihood is constant within each, with values $`1-e,e`$ in that order if the outside agrees and reversed otherwise. The outside truths are independent of both groups' second replies under $`P_*`$. Their own replies integrate out once they are revealed. This gives the weights $`t,1-t`$, and division by $Z$ restores the original first-record conditioning.

For the inequality, $`b_0+b_1=\min(p,1-p,q,1-q)`$ by complementing and ordering the two probabilities. Also $`\min(t,1-t)=e+(1-2e)r`$. Dividing this by $`1-e`$ gives $`r+e(1-r)/(1-e)\ge\max(r,e)`$. These are the [previously formalized algebraic steps](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/verification.md). Factoring the actual posteriors after the early bit would be unjustified.

## A first count with many inexpensive survivors

Suppose (12) fails. Pick a uniform crossing on a uniform ladder, independently of the experiment, and let $`k,J`$ be its first and second counts, summing both horizontals. One read pays at most once, so $`\mathbb E(k+J)\lt A-2D`$. There is a first count $`k\lt A`$ of frequency $`f\ge L^{-2}`$ over the crossing and tape such that, writing $`\Delta=A-k`$,

```math
\mathbb E[J\mid k]\le\Delta-D,\qquad D\le\Delta\le8.35L . \qquad (15)
```

Indeed there are $`O(L)`$ positive-deficit counts and those of frequency below $`L^{-2}`$ contribute at most $`O(1)`$ to the mean deficit. If every remaining class contributed at most $D$ per occurrence, the total would be too small.

At this count choose the attainable nonnegative magnitude $v$ nearest to $`kx/a`$. Let $P$ be its probability for the sum of $k$ independent correctness signs in absolute value. In the perfect case also choose the magnitude $z$ nearest to $`kw/a`$, with probability $Q$. Fix any tie rules. Then

```math
\begin{aligned}
P&\gtrsim L^{-1/2}R\,3^{0.055\Delta},\\[0pt]
P3^{-v}&\gtrsim L^{-1/2}\eta^{1/2+x}3^{0.213\Delta},\\[0pt]
Q&\gtrsim L^{-1/2}\eta\,3^{0.10\Delta}\quad\text{in the perfect case}.
\end{aligned}
\qquad (16)
```

For large counts use Stirling's lower bound $`\gtrsim(k+1)^{-1/2}3^{-F(k,v)}`$ on compact interior ratios and the bounded cost of rounding the score by at most one. By homogeneity the gains in the three exponents before weakening are $`1/(2a)`$, $`(1/2+x)/a`$ and $`1/a`$ respectively. The last uses $`F(a,w)=1`$ for the perfect row. These dominate the displayed constants. Bounded counts, including zero, are covered by decreasing the absolute constants.

Let $M$ be the selected list. At fixed tape, at each crossing of this count use the indicator $I$ of magnitude $v$. These indicators are functions of disjoint first noise signs, hence independent before selection. Conditional entropy subadditivity gives

```math
\mathbb E_V\sum_{\text{crossings of count }k}
 I_{\rm mut}(I\,;\,M\mid V=\text{given tape})
 \le H(M\mid V)\le mR\ln 2, \qquad (17)
```

where $`I_{\rm mut}`$ denotes mutual information in nats. Each crossing's $J$ is determined by the list and tape. Average over that count class. Since the hit probability $P$ is the same for every member, data processing and convexity of binary divergence show that the binary divergence $`D_{\rm KL}(\Pr(J\le\Delta\mid k,I=1)\Vert\Pr(J\le\Delta\mid k))`$ is at most $`mR\ln2/(nNfP)`$. Indeed at each member retain only the hit term in mutual information and then mix the member laws with the same weights.

By (15) and Markov, $`\Pr(J\le\Delta\mid k)\ge D/\Delta`$. By (16) the divergence bound is $`O(L^{5/2}3^{-0.055D})=o(L^{-2})`$. Pinsker therefore gives

```math
\Pr(J\le\Delta\mid k,I=1)\ge1/L. \qquad (18)
```

Call such hits survivors. This uses the information budget even when some crossings are continued very frequently.

## Two groups on the same first record

A uniform ladder has an expected number of survivors at least $`NP/L^3`$ by (18). Ignore ladder and tape combinations with fewer than $`N/(4L^3)`$ positions of this count. This loses at most $`NP/(4L^3)`$ in the expectation, by ignoring the second-count requirement. The second moment of the remaining number is at most $`(NP)^2+NP`$ by dropping that requirement again and using independent hits at fixed tape. Thus by Cauchy–Schwarz, with probability $`\gtrsim L^{-6}`$ at least $`NP/(2L^3)`$ survivors occur on a remaining ladder.

Two exceptions can be removed at total cost $`o(L^{-6})`$.

* Some interval of $s$ consecutive crossings contains at least $`NP/(10L^3)`$ hits of this count. At fixed tape the mean on each interval is at most $`NP/(100L^3)`$. The exceptional probability is at most $`N\exp(-c_1 NP/L^3)`$ by a binomial tail, for an absolute $`c_1\gt0`$. Here $`NP`$ grows exponentially in $L$ by (16).
* In the perfect case, a remaining ladder lacks any position of this count with magnitude $z$. At fixed eligible design the probability is at most $`\exp(-NQ/(4L^3))`$, negligible by (16) and $`\Delta\ge D`$.

These are unconditional bounds on the original first data. No independence conditional on selection has been used. Reserve one position with magnitude $z$ in the perfect case, excluding it from both groups even if it is a survivor. Take the first and last $`\lfloor NP/(12L^3)\rfloor`$ remaining survivors as the two groups. The intervening survivors cannot fit in $s$ consecutive crossings by the first exception. This provides the interval in (13).

For independent bits with lesser probabilities $`r_i`$, their XOR has lesser probability $`(1-\prod_i(1-2r_i))/2`$, by multiplying signed biases. This is at least each $`r_i`$ and at least a constant times $`\min(1,\sum_i r_i)`$ by the exponential bound on the product. Under $`P_*`$ the outside probability $r$ in the perfect case is therefore at least $`1/(1+3^z)\gtrsim\eta^w`$ since $`z\le wL+1`$. In the independent case $`e=\eta^w/2`$ suffices by itself. At every selected first record,

```math
\max(r,e)\gtrsim\eta^w . \qquad (19)
```

## The two groups after the second replies

At the selected records pass to $`P_*`$ with the chosen list fixed. For a group member with $`J\le\Delta`$, consider the event that its absolute second score is the attainable magnitude nearest to $`J/10`$. By Stirling as in (16), its probability is at least a constant times

```math
L^{-1/2}3^{-0.09\Delta},
```

since $`F(1,1/10)\lt0.09`$. This covers $`J=0`$ too. The events use independent fresh noise. In each group the mean count is at least a constant times $`NP L^{-7/2}3^{-0.09\Delta}`$, exponentially large since

```math
L/2+(0.055-0.09)\Delta\gt0.20L.
```

With probability tending uniformly to one, both groups have at least half this lower estimate. Each such member contributes terminal lesser probability $`\gtrsim 3^{-v-0.1\Delta}`$ by the triangle inequality on the combined score. Hence in each group the sum is bounded below, using (16), by a constant times

```math
NP L^{-7/2}3^{-v-0.19\Delta}
\gtrsim L^{-4}\eta^{x-1/2}3^{0.023\Delta}. \qquad (20)
```

The final expression tends uniformly to zero since $`x\gt1.35`$ and $`\Delta\le8.35L`$. Thus the XOR estimate applies to this lower bound even if the true sum is large. Both group parities have at least that much lesser probability up to constants on the same second records.

By (14), (19) and $`x+w=3/2`$, conditional risk on the selected first records is at least of order $`L^{-4}\eta\,3^{0.023\Delta}`$. On those records majority voting is one admissible decision of the test estimator, so its error must be at least this large. Averaging on a set of probability $`\gtrsim L^{-6}`$ and applying (13) gives

```math
L^{-10}\eta\,3^{0.023\Delta}\lesssim 1/s=O(L^3\eta). \qquad (21)
```

This is impossible since $`3^{0.023D}=L^{46}`$. Thus (12) holds. Horizontal reads alone have forced the lower bound. Dividing by $`m=2nB`$ costs just $`O(L/B)`$ in the main term. With [the capped upper bound](construction.md#counts-menu-and-maximum-path) and (2), this proves (5) in both models.
