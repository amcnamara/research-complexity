# One deterministic output approximates every named pin count relatively

**Candidate precision bound.** For every sufficiently large K3 length there is one increasing graph vote on a fixed number $D$ of classes of sizes differing by at most one. Use the vote at the original majority root, with the original branches and padding. At every remaining weight, after fixing **either value of any one named bit**, let $N$ count the target words of either specified output color and let $`N'`$ count the corresponding words of this control. Uniformly,
```math
|N'-N|\le O_D(\sqrt{B/w})N,\qquad B=10jm\ln w. \qquad (21)
```
This includes $`N=0`$ and holds both with and without the ignored suffix. It implies the same relative bound for pin probabilities at **all** common biases by nonnegative summation. Since $B$ is polylogarithmic, the error tends to zero. This construction still fails some exact pins. The graph vote has a positive circuit of size $`O_D(Q^2)`$.

A second version of (21) needs just **two unequal classes**, of fractions tending to $`1/D`$ and $`1-1/D`$. Take $D$ large enough that [the two-class test](geometry.md) rules out *every* exact match on those proportions. Thus even a uniform relative approximation of both colors can hold on a partition with no exact solution. Refining the symmetric score and allowing a bounded remainder gives [arbitrary fixed polynomial precision](precision.md).

## 1. Keeping pace with the actual graph fractions

As in [the layer growth proof](growth.md), $`p_s`$ is the fraction of HALF-CLIQUE rejections with $s$ missing edges. Call a layer active when $`e^{-B}\le p_s\le1-e^{-B}`$. These layers are consecutive, in $`w/4\le s\le8w`$, by the same first moment test with exponentially small error. For two consecutive active layers,
```math
p_{s+1}-p_s\ge c\,a_s\sqrt{\ln(e/a_s)/w},\qquad a_s=\min(p_s,1-p_s) .\qquad (22)
```
For $`p_s\le 1/2`$ use (10). Its proof needs only $`p_s\ge e^{-B}`$ since the exceptional probability is exponentially small in $w$. For $`p_s\gt1/2`$ the bound holds immediately if $`1-p_{s+1}\lt(1-p_s)/2`$. Otherwise apply the boundary estimate (11) to the complementary event $`W_{s+1}\ge k`$, where $`k=\lceil w/2\rceil`$. Its outer boundary requires $`W_{s+1}=k-1`$.

There are linearly many components that are single edges except with probability $`\exp(-\Omega(w))`$. Indeed the probability for a fixed pair is $`(s+1)/Q`$ times the conditional chance of avoiding all other incident edges, bounded below by a constant since each of $`O(w)`$ draws avoids them with probability $`1-O(1/w)`$. The component count changes by a bounded amount under one exchange, so use the bounded-increment estimate from the growth proof. At $`W_{s+1}=k-1`$ removing a uniformly chosen edge therefore increases the independence number by one with probability bounded below on this good event. The smaller graph is uniform at $s$. This proves the reverse estimate and hence (22).

## 2. Rounding one table in order

Take the score $`T=\max_i X_i+\min_i X_i`$ on the $D$ class counts, or $`T=X_1`$ for the two-class version. At each active layer use the upper quantile $`f_s(T)`$ of mean $`p_s`$ with positive value at its threshold $`k_s`$. By [the drift estimate (18)](extremes.md),
```math
\mathbb E_{s+1} f_s(T)-p_s\le
C a_s\sqrt{\ln(eD/a_s)/(wD)}\lt p_{s+1}-p_s
```
for consecutive active layers, choosing $D$ large enough once since $`\ln(eD/a_s)\le(1+\ln D)\ln(e/a_s)`$. If $`k_{s+1}\gt k_s`$ then $`f_{s+1}\le f_s`$ everywhere, contradicting strict inequality. Thus the thresholds are nonincreasing even if the score has gaps in its support.

Use the deterministic rejection rule
```math
T\ge k_s
```
on active layers, constant zero earlier and constant one later. It is increasing in the missing indicators on the full cube, since both scores are increasing. If $`p'_s`$ denotes its layer mean then on active layers (19) gives
```math
0\le p'_s-p_s\le O_D(\sqrt{B/w})\min(p_s,1-p_s). \qquad (23)
```
Rounding need not preserve the difference between two consecutive layer means.

## 3. Each graph pin

At fixed active $s$ both output colors have probability at least $`e^{-B}/2`$ for the new vote. Conditional on either color, each class count has expectation
```math
sN_i/Q+O_D(\sqrt{wB})
```
by the tail bound for $R$ in [the proof of (20)](extremes.md). Indeed the discarded tail times $s$ is negligible even after dividing by the color probability. This applies also to the underlying $D$ classes in the two-count rule. All positions within a class are exchangeable. Thus the conditional chance that a specified edge is missing is $`(s/Q)(1+O_D(\sqrt{B/w}))`$, and the chance of presence agrees relatively with $`1-s/Q`$ to the same accuracy. In the target these probabilities are exactly $`s/Q`$ and $`1-s/Q`$ by vertex symmetry. By (23) this proves the relative bound for both colors with either graph pin on an active layer.

On inactive layers the absolute error in the probability of either color is below $`e^{-B}`$, also conditional on either feasible graph pin, by the same target symmetry and the constant answer. The error for rejections is nonpositive below the active band and nonnegative above, with the signs reversed for acceptance. If it is nonzero then a target graph of the specified color exists there.

## 4. Transferring the error to every full count

Condition on the pin and total weight. Average over tree and suffix assignments and the graph rank. On agreement of the branches there is no error. On disagreement the active-layer errors sum in absolute value to at most $`O_D(\sqrt{B/w})`$ times the full target probability of the specified color under this conditioning.

The sum of the inactive errors is at most $`e^{-B}`$ in absolute value. Whenever there is a nonzero error from these layers, the total number of bits of the input value favoring the specified output color is at least $`w/3`$. For rejection this follows from $`W_s\ge w-s`$ at the first possible graph rejection. For acceptance a clique needs at least $`\binom k2`$ present edges. This argument uses the existence of a target word of that graph color also when the new rule overcounts it.

One can force both branches to this color on at most $`2jm`$ positions, avoiding **any** pinned bit. Take the fresh seed and one child successively down each branch, ending in two seeds of the last majority. Each selected seed can be set to the desired output despite one pin. A singleton one cannot win, and a single zero cannot defeat the seed by the translates of the identity witness. Thus specify at most $m$ unpinned bits per selected seed, all of the favoring value. A uniform word of the pinned total weight satisfies these specifications with probability at least
```math
\left(\frac{w/3-1-2jm}{n}\right)^{2jm}\ge \exp(-3jm\ln w)
```
eventually, by sampling without replacement and $`n=\Theta(w^2)`$. This lower bound for the full target probability absorbs the inactive error with room to spare. If the target count is zero there is no error at all. This proves (21).

## 5. Resources and the remaining exact requirement

Precompute all thresholds on every class and on the total by prefix recurrences at cost $`O_D(Q^2)`$. For a fixed threshold on the sum of the maximum and minimum, take an OR over $`O(Q)`$ ways of splitting the lower bound. Testing each pair uses an OR and an AND over the classes. Conjoin with a lower bound on the total $s$ for the corresponding row and take the OR over rows. The nonincreasing threshold order makes this exact. The two-class version needs just the first count and total. Dualizing the gates turns increasing rejection in zeros into increasing acceptance in ones.

One full positive circuit costs at most $`O_D(Q^2+2^j m2^m)`$ using seed truth tables, charging each physical binary AND and OR once with free constants, wires and fan-out. This upper bound is superpolynomial. In fact retaining the actual branches allows a restriction to a seed, with its [positive lower bound](https://github.com/amcnamara/research-complexity/blob/743ffdc3573bceec9cc76133aa753cbc8a08cd14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-contribution-of-the-root). Fix the graph and the other branch oppositely and expose a seed through opposite siblings.

Neither replacement is exact. The first nonzero rejection fraction lies below $`e^{-B}`$ by [the entry test](entry.md), so the first graph discrepancy cannot disappear after convolution with the nonzero disagreement profile. The two-class exclusion from (9) applies even to arbitrary redesign of the branches on those same imbalanced partitions.
