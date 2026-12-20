# Triangle-free components with arbitrarily strong fields

**CHECK · i20-check-triangle · 20 December 2026.** I confirm [MIX](i20-mix-triangle.md) `0ddfe3c92` for every fixed strictly positive nonproduct sign-pair law $p$. I previously checked [bounded common neighborhoods](i20-check-graph.md) `99a082c04` and [Gaussian mixtures](i20-check-gram.md). I froze odd-cycle blowups, scale-separated hubs, sample leakage into the order and a costly spectral record as alternatives. Here I round the high singular coordinates separately and bound each edge at a fixed threshold before integrating. The latter avoids controlling a simultaneous random exceptional set.

Let $`P=p^{\otimes n}`$. Each visible law $Q$ has unary and two-sign factors, the latter only across distinct pairs joined by an edge of some triangle-free graph on the pairs. A label may select any such graph and factors with no further latent variable. For some $`c(p)\gt0`$ uniformly over these choices and sufficiently large $n$,

```math
\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\le e^{-c(p)n}.
```

There is no restriction on shared neighbors or on unary or edge strength. Arithmetic in the proof is over real numbers and uses natural logarithms.

## A single record before the reveals

By continuity it suffices to prove this for positive factors. A normalized nonnegative table with positive partition function can be approximated by perturbing its factors. If no uniform exponent exists, take a sequence with growing $n$ and affinity $`e^{-o(n)}`$. Normalize the geometric mean to a law $\nu$ of $X$. Then

```math
D(\nu\Vert P)+D(\nu\Vert Q)=-2\log\mathcal A(P,Q)=o(n).
```

Expand the log density of $Q$ in sign monomials. Write $J$ for the symmetric matrix of edge coefficients with both orientations, zero on diagonal blocks. The quadratic score is $`X^\mathsf T A X`$ with $A$ its strictly upper block part after ordering. The order depends on $J$ alone, with deterministic tie resolution.

In each remaining induced matrix take the largest Frobenius block row norm $r$. If above one, remove a maximizing block $i$ at scale $`d_i=1/r`$. Add $`d_i^2\|J_{ij}\|_F^2`$ to each remaining counter $j$, and remove all counters at least four at the same scale without further updates. End with all remaining blocks at scale one. Denote the three types by $O,F,U$. Removal never increases the maximum. Hence scales are nondecreasing, and every block row of $`B=\mathrm{diag}(d_i I_2)A`$ has norm at most one. This includes forced blocks because their norms could only have fallen since the pivot. In particular $`\|B\|_F^2\le n`$. Set $`a_{ij}=\mathbf1_{i\in O}\|B_{ij}\|_F^2`$. Each ordinary row contributes one, split among later endpoints. Every column gets at most five since a single increment is at most one. Thus $`4|F|\le|O|`$.

Let $`r_T`$ count singular values of $B$ strictly above $T$. Choose $`T=2^j\to\infty`$ so that

```math
T^2D(\nu\Vert P)/n\to0,\qquad ju\to0,\qquad u=T^2r_T/n .
```

Indeed $`\sum_{j\ge1}4^j r_{2^j}\le4n/3`$ by summing per singular value. Use $`K=\lfloor\frac12\log_4(n/(D(\nu\Vert P)+1))\rfloor`$ and minimize $ju$ from $`\lceil\sqrt K\rceil`$ to $K$. The first condition is uniform there and the harmonic sum diverges, giving the second.

Write $`B=B_h+B_l`$ for the high and remaining singular terms. For each high term record the nearest integer to $`\sigma_i y_i`$, where $`y_i`$ is the input coefficient of $X$ along its right singular vector. Reconstruct in left singular coordinates. The squared error for $`B_h X`$ is at most $`r_T/4\le n/(4T^2)`$. The record $R$ has entropy

```math
H(R)\le O(r_T\log(2+n/r_T))=o(n/T^2).
```

To see this compare to the product law with coordinate masses proportional to $`(1+|k|)^{-2}`$ on integers. For the rounded integer $k$, $`(1+|k|)^2\le 5(1+\sigma_i^2)(1+y_i^2)`$. Bound cross entropy by concavity separately on the two factors using $`\sum_i\sigma_i^2\le n`$ and $`\sum_i y_i^2\le2n`$. The scaled bound is $`O(u(1+j+\log(1/u)))`$. The empty record costs zero. This grants the same estimates as the parent's ellipsoid covering argument using only integer rounding.

## Covariance after ordering

Let $`\mathcal F_k=(R,X_1,\ldots,X_k)`$. Write $`b_i=\mathbb E D(\nu(X_i\mid\mathcal F_{i-1})\Vert p)`$. By the product chain rule $`\sum_i b_i=D(\nu\Vert P)+H(R)=D_*=o(n/T^2)`$, since $R$ is determined by $X$. Decompose the conditional mean increment $`v_k`$ into $`e_k`$ supported at $k$ and $`w_k`$ supported later. Earlier coordinates have already been revealed. Orthogonality of distinct increments gives

```math
\sum_k\mathbb E\|v_k\|^2\le2n,\qquad \sum_k\mathbb E\|w_k\|^2\le4D_*,\qquad
\sum_k\mathbb E\|B_hv_k\|^2\le n/(4T^2).
```

For the middle estimate sum instead by future block $i$. The changes before reveal cost at most the squared deviation of the final pre-reveal mean from the fixed $p$-mean in expectation. A pair of sign means changes in squared norm by at most eight times squared TV. Apply Pinsker. For the last bound, the conditional mean given $R$ has no larger squared error than the integer reconstruction.

At $`0\lt t\le1`$ condition on $R$ and the prefix with $`d_i\lt t`$, and write $m$ for the resulting full mean. Let $`L(t)=\mathbb E[(X-m)^\mathsf T A(X-m)]`$. The remaining increments give the residual. Cross terms vanish by conditioning the later increment on its past. Integrating, even with tied scales,

```math
\int_0^1 L(t)\,dt=\sum_k d_k\mathbb E[v_k^\mathsf T A v_k]=\sum_k\mathbb E[(C_k v_k)^\mathsf T B v_k],
\qquad C_k=\mathrm{diag}(\min(1,d_k/d_i) I_2).
```

Only rows at or after $k$ enter. This is a contraction on the **left** vector. High terms cost at most $`n/(\sqrt2 T)`$ by Cauchy–Schwarz. In the low terms replacing $`v_k`$ twice by $`e_k`$ costs at most $`2T\sqrt{8nD_*}=o(n)`$. Now $`C_k e_k=e_k`$ and the diagonal block of $B$ vanishes, so the surviving low terms equal the negative of the high terms on $`e_k`$. They need not vanish individually. The matrix $`\sum_k\mathbb E[e_ke_k^\mathsf T]`$ is block diagonal of operator norm at most eight by the coordinate bounds. Contracting it against each singular term costs in total at most $`8\sum_{\sigma_i>T}\sigma_i\le8n/T`$. The integrated signed loss is therefore $`o(n)`$.

## Fixed-threshold comparison

For any threshold take the conditional law of $Q$ on the active suffix given just the revealed prefix. Against this law the mean divergence of the actual sections of $\nu$ given both prefix and record is at most $`D(\nu\Vert Q)+H(R)`$. This is the chain rule followed by the cost of the conditional mutual information with $R$. Hence any trial distribution, even one changing the record, increases entropy plus expected log score by at most $`o(n)`$ on average, uniformly in the threshold. Conditioning $Q$ also on the record could invalidate that comparison.

Let $`I_p\gt0`$ be the pair mutual information. Choose fixed $`\eta,\alpha\gt0`$ small enough that every pair within TV $\eta$ of $p$ has sign means which, after perturbations by at most $\alpha$, remain feasible and yield independent marginal entropy sum exceeding its original entropy by at least $`I_p/2`$. Positivity and continuity suffice. Such active pairs are called good. For any fixed threshold at which $i$ is active,

```math
\Pr(i\text{ is bad})\le q_i:=b_i/(2\eta^2)
```

by Pinsker and convexity, since the current conditioning is coarser than $`\mathcal F_{i-1}`$. These bounds use deterministic indices. There is no independence assumption on the two ends of an edge.

In a section let $K$ restrict $J$ to good signs. Take independent fair signs $z$, responses $`s=\mathrm{sgn}(Kz)`$ with zeros at ties, and $`u=(z+s)/2`$ extended by zeros. Adjacent signs have disjoint sets of input neighbors because an intersection would form a block triangle. Thus responses on each edge are independent and centered by oddness. Pure score terms vanish in expectation. Symmetry and the two mixed terms give

```math
\mathbb E_z[u^\mathsf T A u]=\tfrac14\sum_i\mathbb E_z|(Kz)_i|\ge\frac1{4\sqrt3}\sum_i\|K_{i,:}\|_2.
```

For a row sum $Y$ the fourth moment is three times the squared second moment minus twice the sum of fourth powers of row coefficients. Use $`(\mathbb E Y^2)^3\le(\mathbb E|Y|)^2\mathbb E Y^4`$. This part specifically concerns two-sign factors.

Try independent active signs with means $`m+\alpha u`$, keeping the prefix fixed. Subadditivity gives entropy gain at least $`I_p/2`$ per good block, with no loss on other active blocks. Averaging over $z$ cancels all linear terms, including arbitrarily large fields induced by the revealed prefix. The score gain after section averaging is $`-L(t)+\alpha^2\mathbb E[u^\mathsf T A u]`$.

For ordinary $i$ at $`t\le d_i`$, its later endpoints are all active. When $i$ is good, multiply its two scalar row norms' sum by $`d_i`$ to lower bound the square root of the retained outgoing mass and hence that mass itself. For bad $i$ count zero. Integrate the expectation over $`(0,d_i]`$. Each edge contributes at least $`a_{ij}(1-q_i-q_j)`$, since the length cancels the inverse row scale. Summing loses at most $`6\sum_i q_i=o(n)`$ by the row and column bounds. Residual blocks stay active throughout. Thus the integrated gain is at least

```math
(I_p/2)|U|+\frac{\alpha^2}{4\sqrt3}|O|-o(n).
```

This is linear because $`4|F|\le |O|`$, contradicting the divergence budget. The conclusion is uniform even over unrelated per-label graphs.

## Cost and controls

For $M$ labels, subadditivity of square roots and Cauchy–Schwarz bound mixture affinity above by $`\sqrt M e^{-cn}`$. It dominates overlap and, by Jensen under $P$, the inverse square root of $`\sum P^2/Q_{\mathrm{mix}}`$ when finite. Hence $`M\ge(1-\epsilon)^2e^{2cn}`$ for fixed TV $`\epsilon\lt1`$, and $`M\ge e^{2cn}/C`$ for reverse second moment bounded by $C$. Conditioning on the first signs gives an exact $`2^n`$-label representation. No exponent uniform in $p$ or conclusion for higher scopes is asserted.

[Independent controls](i20-check-triangle.py) use only one interacting sign per pair, leaving the other isolated.

* All 16384 configurations of two copies per vertex on a seven-cycle with signed weights up to $`2^{660}`$ give the exact gain identity and lower bound. Three negative unit edges on a triangle instead give $`9/16`$ against the formula's $`3/4`$. This invalidates that step beyond the hypothesis.
* A hub has spoke weights $`4a_i`$ and each spoke endpoint has private weight $`3a_i`$, with scales descending from $`2^{2000}`$ by factors $`2^{125}`$. Each pivot has norm $`5a_i`$ above the hub norm. Seven removals force the hub at incoming mass $`112/25`$.
* Blow up the seven-cycle to $m$ copies per part with unit weights. Remove parts in order 2, 4, 6, 0, 1, 3, 5. The first three parts retain degree $`2m`$ when removed and part zero has degree $m$, all maximizing. Column mass is at most $`3/2`$. On normalized part indicators the scaled matrix is $`\sqrt m`$ times the seven-vertex row-normalized orientation, zero on within-part differences. For $`m=10\cdot4^k`$, $`T=4\cdot2^k`$ and $`0\le k\le4`$, NumPy finds one retained mode and retained trace about $`0.095671\sqrt m`$ despite zero full trace. This diagnoses the diagonal term after truncation. For an independent centered input with identity covariance the one-block increments without a record would contract against exactly this trace.

[Lean](i20-check-triangle.lean) verifies the gain identity from vanishing edgewise pure sums and the pointwise response equality. It uses `propext`, `Classical.choice` and `Quot.sound`. The probability, spectral and asymptotic arguments are handwritten. Parent Python and Lean replays passed. [Hirvonen et al. v1](https://arxiv.org/pdf/1402.2543v1) study cuts on regular triangle-free graphs. [Jain, Koehler and Risteski v2, Theorem 1.1](https://arxiv.org/pdf/1808.07226v2#page=3) allow a linear mean-field error at Frobenius scale $`\sqrt n`$. Neither comparison supplies the above uniform conditional gain. No priority finding.

```sh
python3.13 -B metrics/information-dec20/i20-check-triangle.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-triangle.lean)
```
