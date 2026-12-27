# The early observation changes a weight before the second list

We prove for the [assigned model](prediction.md), with the [thresholds](scale.md), a lower bound on the optimal maximum path cost $T$,

```math
T\ge n(B-1)(K-O(1)). \qquad (7)
```

This is uniform in $n$ and in the reliability of the early observation. Both exact final parities will be available throughout the estimation argument.

## What one report forces

Test a uniformly random word $X$. Let $W$ collect public and algorithmic coins independent of the word and observation noise, coupling any reader tapes across the possible indices. The early flips belong to the measurement noise. Given the one report $C$ and $W$, all potential answers form one vector $Y$. If the report has $Q$ bits then $`E=X\oplus Y`$ satisfies $`H(E)\ge H(E\mid W,C)\ge(m-Q)\ln2`$ in nats and $`\mathbb E|E|\le m/3`$. Its cross entropy against independent Bernoulli errors with parameter $`1/3`$ is at most $`mH_2(1/3)\ln2`$. Thus divergence is at most $`m\eta\ln2`$. For the top errors of a uniformly sampled ladder this gives divergence at most $`2B\eta\ln2=O(1)`$ by entropy subadditivity and convexity.

Consequently, for $`s/\ln B\to\infty`$, the probability that any interval of at least $s$ sites on that row has at least half wrong answers is $`O(1/s)`$. Indeed the reference probability is at most $`B^2e^{-s/18}`$ by Hoeffding and a union bound, and the binary divergence of an event of probability $p$ with reference probability $q$ is at least $`p\ln(1/q)-\ln2`$. This is the [common-report test](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/parity.md#one-vector-of-errors). The interval may depend on observations.

## Exact risk at a first record

Give a hypothetical estimator the true rungs and left anchors. The remaining top horizontal differences are independent fair bits, one per crossing. The bottom horizontal replies can all be adjusted to noisy copies of these by the two neighboring rungs. In particular the two exact endpoint parities together supply only the XOR of the top differences once the rungs are known.

Fix the tapes, the revelations and all first records including the noisy early bits. The second list is fixed. For one ladder temporarily omit the likelihood of its early bit, retaining **the same second list**. Write $`P_*`$ for the resulting product experiment on the crossing truths updated from their adjusted first replies, with independent fresh second replies. Omitting one likelihood means normalizing just the remaining factors. We do not re-run the selector. The lesser first probability for a sign with absolute score $v$ in this experiment is $`1/(1+3^v)`$. Other ladders have independent truths at fixed first data.

Select two separated groups of crossings in increasing order $`J_1,J_2`$ at this record. After selection give all other crossing truths on the ladder to the estimator. Call those positions $`J_0`$. We test the XOR in $`J_1`$. Every top answer strictly after the last crossing in $`J_1`$ through the first crossing in $`J_2`$ can vote for it using the other known truths and the left bit. The exact endpoint bit reveals the XOR of the two group parities given $`J_0`$.

Let $w$ be the first probability under $`P_*`$ that the XOR in $`J_0`$ equals the observed early bit, and write $`r=\min(w,1-w)`$. Given the second replies in $`J_1,J_2`$ under $`P_*`$, write $p,q$ for the posterior odd probabilities on the two groups. Define

```math
\begin{aligned}
b_0&=\min((1-p)(1-q),pq),\quad b_1=\min((1-p)q,p(1-q)),\\[0pt]
t&=(1-\epsilon)w+\epsilon(1-w),\qquad
b_0+b_1=\min(p,1-p,q,1-q).
\end{aligned}
\qquad (8)
```

The last equality is the [two-cell identity](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/parity.md#a-lower-bound-at-the-selection-time), obtained by putting both probabilities below half by complementation and ordering them. The conditional Bayes risk of the target averaged over all remaining data equals

```math
\mathcal R
=\frac{\mathbb E_*[t b_0+(1-t)b_1]}{Z},\qquad
Z=P_*(\text{observed early bit under the flip channel}).
\qquad (9)
```

To verify (9), fix the outside truths. When the combined parity of $`J_1,J_2`$ is even, both candidate pairs of group parities carry the same early likelihood, either $`1-\epsilon`$ or $`\epsilon`$ depending on whether the outside XOR agrees. The smaller joint mass for deciding the target before that likelihood is $`b_0`$. For odd combined parity the likelihood reverses and the smaller mass is $`b_1`$. The exact late bit distinguishes these cases. Under $`P_*`$ the outside truths are independent of the second observations in the two groups. Their own second observations integrate out since these truths are now known. Averaging the two likelihoods gives $t$ and $`1-t`$. The denominator restores the likelihood discarded in defining $`P_*`$. This derivation works for any realized first record of positive likelihood.

Since $`0\lt Z\le1-\epsilon`$ and $`\min(t,1-t)=\epsilon+(1-2\epsilon)r`$, we get

```math
\mathcal R\ge
\left(r+\frac{\epsilon}{1-\epsilon}(1-r)\right)
\mathbb E_*\min(p,1-p,q,1-q).
\qquad (10)
```

This factor is at least both $r$ and $`\epsilon/(1-\epsilon)`$. A fair early bit gives exactly (20) of the [late control](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/timing.md#exact-closing-parities-after-selection). At zero crossover this becomes the earlier first-parity lower bound. Neither revealing which flips occurred nor assuming independence after using the noisy bit would justify (9).

## Finding both groups and the outside witness

Here are the quantitative details of the [first-count argument](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/converse.md) at the new thresholds. Put $`N=B-1`$ and fix a crossing having first count $`k\lt K`$. Let $`\Delta=K-k`$, and let $v$ and $u$ be nearest attainable nonnegative magnitudes to $`kh/K`$ and $`kz/K`$, respectively, breaking ties deterministically. Let $`S_k`$ be the sum of $k$ independent signs positive with probability $`3/4`$. Set $`P=\Pr(|S_k|=v)`$ and $`Q'=\Pr(|S_k|=u)`$. Uniformly

```math
P\gtrsim p_0 3^{0.055\Delta},\qquad
P3^{-v}\gtrsim p_0 3^{-h}3^{0.213\Delta},
\qquad
Q'\gtrsim\eta\,3^{0.10\Delta}\quad\text{when }U=z .
\qquad (11)
```

For the last estimate we only need $`K=K_*`$. Stirling gives mass comparable to $`(k+1)^{-1/2}3^{-F(k,v)}`$ on compact interior score ratios. The mass at the negative score uses $`F(k,-v)=F(k,v)+v`$. By homogeneity, scaling back to $K$ and allowing bounded rounding gives the three gains $`A/K`$, $`(A+h)/K`$ and $`D/K_*`$, with $A,D$ the numerical levels in (2). The first exceeds $`0.055`$, the second exceeds $`0.213`$ since $`h\ge1.35L`$ eventually and $`1.85/8.65\gt0.213`$, and the third exceeds $`0.10`$. The normalizations are $`L^{-1/2}3^{-A}=p_0`$ and $`L^{-1/2}3^{-D}=\eta`$. Decrease constants to cover bounded counts including zero.

For each tape consider the indicators of absolute first score $v$ on the crossings with $`k\lt K`$, using their own counts. These are functions of disjoint first noise signs, independent before seeing replies. If $I$ is the mutual information in nats of one indicator with the selected list $M$ at the tape, then by entropy subadditivity conditional on that list,

```math
\mathbb E_W\sum I\le H(M\mid W)\le mR\ln2 . \qquad (12)
```

Use a uniform crossing and random tape. For each count $`k\lt K`$ of positive fraction $f$, condition on that count. Let $J$ be the second count on the crossing and let $G$ be $`J\gt L/10`$ for $`\Delta\le\sqrt L`$, or $`J\gt1.05\Delta`$ otherwise. One of the following three charges applies.

1. When $`\mathbb E J\ge\Delta`$, use the second reads.
2. Otherwise, if the probability of $G$ on the score event is at least $`0.98`$, the class mean of $`I/R`$ dominates a constant times $`\Delta`$. Indeed the unconditional probability of $G$ in the class is at most $`10/\sqrt L`$ or $`1/1.05`$ by Markov. By data processing and joint convexity, the class mean of $I$ is at least $P$ times binary divergence of the probability on the score event from the unconditional probability. This averages correctly since $P$ is constant in the class. The divergence is at least of order $`\ln L`$ or at least constant, respectively. Use (11), with the exponential gain absorbing $`\ln L`$ in the large range.
3. In the remaining case at least $`0.02`$ of the score event survives with $`G^c`$. We show $`f=O(3^{-0.001\Delta})`$.

For case 3 suppose $`\Delta`$ is large and $`f\ge3^{-0.001\Delta}`$. On a uniform ladder the number of surviving positions has mean at least $`0.02 fNP`$ and second moment at most $`(NP)^2+NP`$ by dropping the second-count filter. Discard tapes and ladders with fewer than $`0.005 fN`$ positions of this first count, losing at most $`0.005 fNP`$ in expectation. By Cauchy–Schwarz a fraction $`\gtrsim f^2`$ of first histories and ladder choices have at least $`0.005 fNP`$ survivors on a remaining ladder.

No interval of $`s=\lfloor10^{-4}fN\rfloor`$ consecutive crossings contains $`0.001 fNP`$ score events of this first count except on probability at most $`N\exp(-c_1 fNP)`$, by a binomial tail and union bound. When $`U=z`$ also reserve a position of this count with magnitude $u$. The probability of its absence on an eligible design is at most $`\exp(-0.005 fNQ')`$. These exceptions cost $`o(f^2)`$ for large $L$ and large deficits by (11). These are bounds before conditioning on the selected list, so no independence after selection is needed. Take the first and last $`\lfloor0.001 fNP\rfloor`$ survivors in order, excluding any reserved position. They form two groups with room for at least $s$ votes between them. All other crossings go into $`J_0`$.

For independent bits with respective lesser probabilities $`r_i`$, the lesser XOR probability is $`(1-\prod_i(1-2r_i))/2`$, at least any $`r_i`$ and at least a constant times $`\min(1,\sum_i r_i)`$. When $`U=z`$, the reserved position gives $`r\ge1/(1+3^u)\gtrsim3^{-z}`$. Otherwise $`\epsilon=3^{-U}/2`$. Thus the factor in (10) is always at least a constant times $`3^{-U}`$ on the selected histories.

## Surviving the second batch

In the product experiment with the chosen list fixed, both groups have, with probability tending uniformly to one, a sum of terminal lesser probabilities at least a constant times

```math
fN p_0 3^{-h}3^{0.01\Delta}. \qquad (13)
```

For $`\Delta\le\sqrt L`$ we have $`v\ge L`$ and $`J\le L/10`$. The preferred first decision cannot be overturned, so the expected final lesser probability is $`1/(1+3^v)`$. Its maximum is at most $`3^{-v+L/10}`$. Independence gives a variance to squared mean ratio for the sum of order at most $`3^{L/10}/(fNP)=o(1)`$. Apply Chebyshev and (11).

For $`\Delta\gt\sqrt L`$, every surviving $`J\le1.05\Delta`$. Its absolute second score lies within one of $`J/10`$ with probability $`\gtrsim L^{-1/2}3^{-0.09\cdot1.05\Delta}`$ by the mass at the nearest attainable score and $`F(1,0.1)\lt0.09`$. The count of these events has exponentially growing mean since $`L/2+(0.055-0.001-0.0945)\Delta\gt0.14L`$. With high probability at least half that mean occur by independence. Each gives terminal lesser probability at least a constant times $`3^{-v-0.1\cdot1.05\Delta}`$. The gain $`0.213-0.19\cdot1.05=0.0135`$ in (11) absorbs the square root loss and leaves (13).

Expression (13) is uniformly small since $`h\ge1.35L`$ and $`\Delta\le8.65L`$. Apply the XOR formula and (10). At those records conditional risk is at least a constant times

```math
3^{-U} fN p_0 3^{-h}3^{0.01\Delta}
\asymp f\eta\,3^{0.01\Delta}, \qquad (14)
```

using $`h+U=H`$. On averaging over probability $`\gtrsim f^2`$, the report majority bound $`O(1/(fB))`$ implies $`f^4 3^{0.01\Delta}=O(1)`$. This proves the third charge even after including the previously excluded small fractions and bounded deficits.

Sum $`f\Delta`$ over counts. The third charge sums to a constant by unit spacing of deficits. The second sums to a constant by (12) divided by $`nNR`$. The first uses the actual expected second counts. Every horizontal read pays once, yielding (7) even for expected reads under uniform input and the entropy bound in (12). Rungs and anchor reads remain charged in $T$.
