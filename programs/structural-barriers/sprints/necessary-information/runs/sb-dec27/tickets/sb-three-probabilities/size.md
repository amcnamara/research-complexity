# A pair sampled in proportion to its excess success

We use the [pair estimates](pairs.md) after [dropping full masks](absolute.md). There are three remaining groups of sizes $n_i\ge3$. Within each group there is one probability $p_i$. All masks sampled under $\pi_i$ are uniform given their counts and have probabilities proportional to the original Bernoulli weights times $`s_m\mathbf1_{\{K\le m\lt N\}}`$. Here $s_m=s(m,K)$ and $s(b,d)$ is the probability of spanning dimension $d$ with $b$ uniform rows.

Let $U=T/\prod_i a_i-1$, using the product over receivers. For a pair within group $i$ the proof by the tangent at $(2,1,1)$ gives $`U\ge\min(n_i/2,3) C_{ii}`$. In fact one can replace $3/2$ in that tangent argument by $\min(n_i/2,3)$ since the other multiplicities are at least three. For distinct groups $`U\ge3 C_{ij}`$.

For a pair of receivers let $a,b$ denote their counts, $I$ their intersection size and $J$ the intersection size for everyone. Let $M_m(j)=1/s(m,\min(j,K))$. We seek upper bounds $`\beta_{ij}`$ on the ratio

```math
\frac{\mathbb E_{\pi}\left[c_{ab}(J)\prod_{\text{others}} M_m(J)\right]}{C_{ij}},
\qquad C_{ij}=\mathbb E_\pi c_{ab}(I).
```

Here $`c_{ab}`$ is the normalized covariance from [the rank expansion](pairs.md#an-upper-bound-from-pair-intersections). Thus the target holds if

```math
\sum_i\frac{n_i(n_i-1)}{\min(n_i,6)}\beta_{ii}
+\sum_{i\lt j}\frac{n_i n_j}{3}\beta_{ij}\le1 . \qquad (1)
```

For any fixed ordering, one may replace $M_m(J)$ by the constant one for each receiver outside the pair that occurs later than **both** members of the pair. This follows by stopping the telescoping proof of the pair bound before extending the maxima. The resulting expression may be averaged over orderings.

## The distribution of the initial intersection

Use $f(j)=2^j-1$. For fixed pair masks with $I\gt0$ the ratio of their contribution to $`c_{ab}(I)`$ is bounded by

```math
A(I)=\frac{\mathbb E[f(J)\prod_{\text{others}} M_m(J)\mid I]}{f(I)}
```

by the monotonicity of $`c_{ab}(j)/f(j)`$ in [the shortening proof](discount.md#effects-of-the-other-receivers-on-a-pair). The terms for $I=0$ vanish. We give two ways to average a nonnegative nonincreasing majorant $H(I)$ of $A(I)$, with the pair weighted by $`c_{ab}(I)`$. At fixed $a,b$ the conditional law tilted by $`c_{ab}(I)`$ stochastically dominates that tilted by $f(I)$, which in turn dominates that tilted by $I$. Use scalar covariance with the corresponding increasing likelihood ratios. Under either of these last two tilts the intersection size increases stochastically with either count. Indeed the hypergeometric masses are proportional to $\binom ai\binom{N-a}{b-i}$ for intersection size $i$, and the ratio on increasing $a$ by one is proportional to $(N-a-b+i)/(a+1-i)$ on the common support. Both endpoints shift weakly right and the tilt cancels in the ratio. Symmetry treats $b$.

We can also replace the **pair count law** by independent counts for the two receivers, each distributed as

```math
B_p(a)\ \propto\ a\,2^{-a}\binom Na p^a(1-p)^{N-a},\qquad K\le a\lt N . \qquad (2)
```

This replacement is in the direction of an upper bound for the expected $H$ under either of the last two intersection tilts. To prove it, write $C(a,b)$ for the average of $`c_{ab}(I)`$ at fixed counts. We claim $2^a s_a C(a,b)/a$ is nondecreasing in $a$.

At fixed $j\le a,b$, the quantity $`2^a s_a c_{ab}(j)`$ is nondecreasing in $a$. It is the covariance over the rank $r$ of $j$ common rows of $2^a s(a-j,K-r)$ and the other receiver's increasing normalized success. The difference of the first function on increasing $r$ to $r+1$ is

```math
2^{K-r-1+j}s(a-j,K-r-1),
```

nondecreasing in $a$ even with infeasible counts. Subtract the earlier function from the later one and apply scalar covariance. Also $`c_{ab}(j)/j`$ is nondecreasing in $j\ge1$. Now $C(a,b)/a$ is $b/N$ times the mean of $`c_{ab}(I)/I`$ under the tilt by $I$. The observation for fixed $j$ and the stochastic order in $a$ prove the claim.

Consequently the density of the true pair count law relative to the product in (2), proportional to $2^{a+b}s_a s_b C(a,b)/(ab)$, increases in each count. Under independent counts it has nonpositive covariance with the conditional mean of $H$ by successive scalar covariance. This proves the replacement.

## A scalar estimate

Write $`u_i=\mathbb E_{\pi_i} m/N`$. Under (2), $a-1$ is a binomial on $N-1$ positions with odds $p/(2(1-p))$ truncated to $`[K-1,N-2]`$. Its mean fraction $v'_i$ satisfies

```math
v'_i\ge\max\left\{\frac{K-1}{N-1},\ \frac{Nu_i/(2-u_i)-3}{N-1}\right\}. \qquad (3)
```

Indeed, before weighting by $a$, consider the binomial count $Z$ on $N$ positions at the halved odds, truncated to $`[K,N-1]`$. Weighting it by $s_m$ gives $\sigma_i$ of [the absolute proof](absolute.md#the-intersection-under-a-pair-weight), whose mean is at least $Nu_i/(2-u_i)$. This weighting raises its mean by at most two. To see this, write $s_m$ as the distribution function of the number of rows needed for full rank. Its expected excess over $K$ is at most $`\sum_{l\ge0} 2^{-l}=2`$ by the column product and union bound. Weighting $Z$ by $s_m$ mixes the laws conditional on $Z\ge K+l$ with weights proportional to the probabilities of these excesses times the decreasing tail probabilities of $Z$. The conditional mean increases by at most $l$, since the count shifted down by $l$ after conditioning is stochastically dominated by $Z$ by log concavity of the binomial masses. The mixing therefore costs at most two. Weighting $Z$ by $a$ instead cannot decrease its mean, proving (3).

Under the tilt by $I$ at fixed counts, choose one common position, then draw independent subsets of the remaining $N-1$ positions of sizes $a-1,b-1$. This counts each pair of masks with multiplicity $I$. Under (2) these residual masks are independent truncated Bernoulli masks. For any $0\le z\le1$ the [exclusion calculation](absolute.md#the-intersection-under-a-pair-weight) gives

```math
\mathbb E z^{I-1}\le(1-(1-z)v'_i v'_j)^{N-1}. \qquad (4)
```

We will use (4) only after applying the two upper-bound replacements above.
