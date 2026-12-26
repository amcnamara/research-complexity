# A scalar condition for the two actual halves

Only the following input is conditional in the full positive result of [the lift](lift.md). Let $`p_s`$ be the actual rejection probability at graph weight $s$, $`\sigma`$ its last count at most $`e^{-8L}`$, and $`\lambda=e^{-8L}`$. Suppose for some fixed $`\eta\gt0`$, at every $s$ such that $`e^{-8L}\lt p_s\le1/w`$,
```math
p_{s+1}-p_s\ \ge\space
(1+\eta)p_s\sqrt{2\ln(1/p_s)/s} .\qquad (17)
```
Then (11) holds with a lower bound $`w^{-12}`$ on nonzero entries. This is a test of **one sequence of graph probabilities**, with no postulated tree controls, integer feasibility or circuit premises.

The order of magnitude in (17) is known from [the earlier layer growth argument](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md), whose proof applies down to any fixed exponential $`e^{-C L}`$. Its constant does not establish (17). We give also the weaker direct finite test used by the construction.

## 1. Quantiles at each count

Use an even population of $`2A`$ graph positions with $A$ marked. When the population is odd the one extra position is dealt with below. Let $`P_h`$ be the law of the number of marked positions in a uniform $h$-set from that even population. Put
```math
r_s=(1-\lambda)(p_s-p_\sigma)_+ .
```
Choose a single amplitude $`D\in[1/(4w),1/(2w)]`$. Given graph total $s$ and $h$ drawn positions in the even population, set the response as follows.

* If $`r_s=0`$, take the constant zero. If $`r_s\ge D`$, take the constant $`r_s`$.
* For $`0\lt r_s\lt D`$ use $D$ times the increasing upper quantile $`g_{s,h}`$ of mass $`r_s/D`$ under $`P_h`$. It is one above a threshold, zero below, with the threshold value in $`[0,1]`$ chosen to give that mass before multiplication by $D$. Extend it by one above $h$. The only needed $h$ are $s$ and, for an odd population, $`s-1`$.

At consecutive active counts with both responses given by quantiles the direct test is
```math
\mathbb E_{P_{h+1}}g_{s,h}\le r_{s+1}/D . \qquad (18)
```
For the active ranges $`w/3\le h\le9w`$, so the support contains every integer from zero to $h$. Then (18) implies the new quantile dominates the old at every common argument since upper quantiles are totally ordered. Increasing the marked count can only help. For an added position outside the even population the same argument uses $`P_h`$ on both sides. Entries into or out of the quantile regime preserve order by the definitions.

For even $Q$, average the two choices of which half is marked. For odd $Q$, first leave out one uniformly chosen position of the larger class, then average the two orientations of the remaining halves. The resulting value depends only on $`i,l`$. For each omitted position and orientation the function on labeled graphs is increasing, so the averaged array is increasing. At total $s$ its mean is $`r_s`$, even given the value of the omitted position for a fixed choice of that position. Among the other positions both orientations together have permutation symmetry within and between halves. Thus their incidences are equal conditional on that value and sum to $`h r_s`$. Averaging the omitted value gives incidence $`(s/Q)r_s`$ at **each** label, also at the omitted label. This proves (11) with the exact odd denominators. Only the real target for the subsequent integer construction is averaged.

## 2. Avoiding microscopic boundary values

The amplitude can be chosen so that **every positive threshold value** of a quantile, before multiplication by $D$, is at least $`w^{-6}`$. For fixed $s,h$ and a candidate boundary let $b$ be the probability at that boundary and $a$ the mass above it. A value strictly between zero and $`w^{-6}`$ requires
```math
a\lt r_s/D\lt a+b w^{-6}.
```
If $a$ is positive and small compared with $b$, the relative width might be large. In fact the adjacent binomial factors in the hypergeometric distribution give $`a/b\ge c/w`$ at every boundary except the very top. At marked count $k\lt h$ the next-mass ratio is
```math
\frac{(A-k)(h-k)}{(k+1)(A-h+k+1)}\ge c/w.
```
The top atom has probability at most $`2^{-h}`$. It is too small to be the boundary because by (12) at $`\sigma`$ and $`p_{\sigma+1}\gt e^{-8L}`$ we have $`p_\sigma\ge c'e^{-8L}`$ and $`r_{\sigma+1}\ge e^{-O(L)}`$. Thus the forbidden subset of the amplitude interval has relative length at most $`O(w^{-5})`$ per choice, by taking reciprocals. There are $`O(w^2)`$ choices of counts and boundaries. A simultaneous amplitude exists. The argument with the finite test alone requires an amplitude satisfying (18) and avoiding these exceptional sets.

In the constant regime the positive value is at least $D$. In the quantile regime even allowing a factor two for orientation and a factor $`B\le w^2`$ for omission, the averaged array has the claimed lower bound on positive entries.

## 3. Why (17) suffices

For a quantile of mass $`q_0=r_s/D`$, let $X$ have law $`P_h`$ and write $g$ for the quantile. Its increase on passing to $`P_{h+1}`$ is bounded by
```math
\mathbb E_{P_{h+1}}g-q_0\le
(1+o(1))q_0\sqrt{2\ln(2/q_0)/h} . \qquad (19)
```
Here $`q_0\ge e^{-O(L)}`$. Indeed for $`k\le h`$
```math
\frac{P_{h+1}(k)}{P_h(k)}-1
=\frac{(2A+1)k-(h+1)A}{(h+1-k)(2A-h)}.
```
For $`k\le h/2+w^{3/5}`$ this is at most $`(2+o(1))(k-h/2)_+/h`$. The discarded upper tail under either law has probability $`e^{-\Omega(w^{1/5})}`$. For clarity, for $`z\ge0`$ the expansion over marked subsets gives $`\mathbb E(1+z)^X\le(1+z/2)^h`$. Thus for $`y\ge0`$,
```math
\mathbb E e^{y(X-h/2)}\le\cosh(y/2)^h\le e^{hy^2/8}.
```
This proves the tail bound by exponential Markov. Under the distribution reweighted by $`g/q_0`$ the exponential moment of $`(X-h/2)_+`$ is at most $`2e^{hy^2/8}/q_0`$. Jensen and optimization in $y$ bound its mean by $`\sqrt{h\ln(2/q_0)/2}`$, proving (19).

At every active index $`p_s\le1/w`$ eventually. If $`p_s\ge2p_\sigma`$ then $`q_0\ge2p_s`$ for large $w$ and the relative increase in $`r_s`$ is at least the relative increase in $`p_s`$. If $`p_s\lt2p_\sigma`$, use $`r_s\ge c p_\sigma/w`$ by (12), so $`\ln(2/q_0)\le\ln(1/p_s)+O(1)`$. In both cases $`h/s\to1`$ and $`\ln(1/p_s)\to\infty`$. Hence (17) implies (18) uniformly for the entire amplitude interval. In particular one may use the amplitude in section 2.

Condition (17) remains a sufficient hypothesis. Failure of that inequality would not refute (11) or the original interval problem.
