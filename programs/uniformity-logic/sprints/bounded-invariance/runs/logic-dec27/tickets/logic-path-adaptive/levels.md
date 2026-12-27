# A bounded correction chosen by the traversal rank

The [coupling bound](coupling.md) forces expected cost at least of order $`1/\sqrt\epsilon`$ for small worst-case relative error $\epsilon$, up to the vanishing finite-size term. We now approach that exponent. The variation in cost can be decided entirely **before** any answer. [The sampling proof](sampling.md) implements the experiment below with the actual finite set of path orders and proves robustness to its dependence.

Fix $`\ell\ge8`$, $`M=4^\ell`$ and $`K=M^2`$. This note first uses independent clusters as an intermediate probability model. Let $`S=1-2\Delta`$ as before. Use two independent source comparisons as a trigger, successful if either disagrees. Its ideal probability is $`A=1-(1-\Delta)^2`$. We want a conditional score with mean near $`F(S)`$, where

```math
F(t)=\frac{2}{(1+\sqrt z)(3+z)},\qquad z=\min(t,2),\qquad t\ge0 .
```

Indeed $`A F(S)=(1-\sqrt S)/2=p_*`$ and $`2p_*(1-p_*)=\Delta`$. Throughout the nonnegative half-line $`4/25\lt F\le2/3`$. The two comparisons keep this conditional target strictly inside the probability interval, even at $`S=0`$. The trigger also protects zero and will make approximation errors proportional to $\Delta$.

## A family of estimates

At level $j$ let $`m=4^j`$. For each scale $`a=1,4,\ldots,m`$ take a row of $`m/a`$ independent scores $`Z_{a,i}`$ in $`[0,9]`$. Assume independence also between rows. At fixed $\ell$ the law of a score depends on the scale and source, but is identical across levels. Put

```math
T_m=\frac1m\sum_{a\le m}\sum_{i=1}^{m/a} Z_{a,i},\qquad
U(t)=\lfloor K F(t)\rfloor/K,\qquad
u_j=\mathbb E U(T_m).
```

All sums over scales here use powers of four. The only statistical condition needed in this note is

```math
|\mathbb E T_M-S|\le C/M . \qquad (10)
```

The [orbit sampler](sampling.md#cluster-scores) proves this by locating the first detectable bias within an orbit and estimating its square with two later runs. Nonnegativity and the uniform ceiling of nine are important.

### Estimation at the final level

Independence and $`Z^2\le9Z`$ imply $`\mathop{\mathrm{Var}}\nolimits T_M\le9\mathbb E T_M/M`$. Thus $`\mathbb E(T_M-S)^2=O(S/M+M^{-2})`$. Write $`Y=\sqrt{T_M}`$ and $`s=\sqrt S`$. If $`s\ge1/\sqrt M`$ then

```math
\mathbb E(Y-s)^2\le \mathbb E(T_M-S)^2/S=O(1/M),\qquad
2s\,\mathbb E(Y-s)=\mathbb E T_M-S-\mathbb E(Y-s)^2 .
```

As a function of $Y$, the expression $`F(Y^2)`$ is 2-Lipschitz. Its linear Taylor expansion around any $`s\in[0,1]`$ has remainder bounded by a fixed constant times $`(Y-s)^2`$. This follows from bounded second derivative before the cutoff $`\sqrt2`$ and the fixed distance $`\sqrt2-1`$ from that cutoff for points beyond it. If $`s\lt1/\sqrt M`$, then $`\mathbb E Y\le\sqrt{\mathbb E T_M}=O(1/\sqrt M)`$. Including the rounding of $U$ gives

```math
|u_\ell-F(S)|=
\begin{cases}
O(1/(M\sqrt S))& S\ge1/M,\\[0pt]
O(1/\sqrt M)& S\lt1/M.
\end{cases} \qquad (11)
```

## A deterministic bound for any data

For $`j\gt8`$ discard the last row at $`a=m`$. From each earlier row retain exactly a quarter of its entries in a uniform subset without replacement, independently across rows. Let $`T'`$ be their sum divided by $`m/4`$. In the compiler **average over all these choices**. Define the correction for the given data by

```math
C_j=U(T_m)-\mathbb E_{\rm sub} U(T').
```

In the independent model $`\mathbb E C_j=u_j-u_{j-1}`$. The next bound holds for every possible array of scores, including when clusters are dependent.

Let $v$ be the sum of the entries outside the discarded row divided by $m$. Then $`\mathbb E_{\rm sub}T'=v`$, $`0\le T_m-v\le9/m`$ and

```math
\mathop{\mathrm{Var}}\nolimits_{\rm sub} T'
 \le \frac{16}{m^2}\sum_{a\lt m,i}\frac{Z_{a,i}^2}{4}
 \le \frac{36v}{m}.
```

For distinct entries of a row of length $n$, joint inclusion probability is $`(1/4)(n/4-1)/(n-1)\le1/16`$, so cross covariances are nonpositive after multiplication by the nonnegative scores. For $`v\gt0`$ divide the variance bound by $v$ and take a square root to obtain $`\mathbb E_{\rm sub}|\sqrt{T'}-\sqrt v|\le6/\sqrt m`$. At $`v=0`$ this holds directly. Also $`|\sqrt{T_m}-\sqrt v|\le3/\sqrt m`$. Consequently

```math
|C_j|\le 18/\sqrt m+2/K\le20/2^j. \qquad (12)
```

A single smaller sample need not satisfy (12). For example, a row of length $m$ could contain $`m/4`$ nines and otherwise zeros, with all other rows zero. A retained quarter of zeros then changes the clipped score by a constant. The average in (12) removes this problem. No extra random tape is used to choose a subset.

## A single level per traversal

Choose level $`j=9,\ldots,\ell`$ with probability $`\pi_j=2^{8-j}`$ each, and use the remaining mass $`2^{8-\ell}`$ for level 8. On the chosen array also compute $`U_0`$ by taking the first $`4^8/a`$ entries at each scale through $`4^8`$, summing and dividing by $`4^8`$ before applying $U$. Form

```math
H=
\begin{cases}
U_0 & j=8,\\[0pt]
U_0+C_j/\pi_j & j\gt8.
\end{cases}
```

Because $`|C_j/\pi_j|\le20/256`$ and $`4/25-1/K\le U_0\le2/3`$, we always have $`1/16\le H\le3/4`$. Under independent clusters the mean over arrays and levels is

```math
\mathbb E H=u_8+\sum_{j=9}^\ell (u_j-u_{j-1})=u_\ell. \qquad (13)
```

This uses linearity alone, allowing $`U_0`$ to reuse the data in the correction. Conditional on trigger success, use an independent integer uniform below $K$ to accept if it is below $`\lfloor KH\rfloor`$. The bit has mean $`p=A(u_\ell+O(1/K))`$ in the intermediate model. The same estimate with an $`O(\Delta/K)`$ additive loss survives the [finite rank implementation](sampling.md#the-trigger-and-the-score). A final incomplete block will cost $`O(\Delta/M)`$.

By (11), the resulting $p$ satisfies $`|p-p_*|=O(\Delta/(M\max(\sqrt S,1/\sqrt M)))`$. For the disagreement use the exact identity

```math
2p(1-p)-\Delta=2\sqrt S(p-p_*)-2(p-p_*)^2.
```

Both terms are $`O(\Delta/M)`$. The smaller derivative at balance is essential. An absolute $`O(1/\sqrt M)`$ bound on the error of an individual path mean would not suffice away from balance.

## Comparisons and formal checks

The random-level identity is the single term estimator of [Rhee and Glynn, 2015, p. 1030](https://web.stanford.edu/~glynn/papers/2015/RheeG15.pdf#page=5), [DOI](https://doi.org/10.1287/opre.2015.1404), applied to a finite telescoping sum with a baseline. [Nacu and Peres, v5, pp. 7–9](https://arxiv.org/pdf/math/0309222v5#page=7) use hypergeometric averaging to relate different sample counts in Bernoulli simulation. Their compatibility calculation is a close precedent. Here there are several rows with different laws, one new row at each level and a correction which must be small on *every* array before amplification into a probability. We need no exact simulation of a square-root coin.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-adaptive/Levels.lean
```

[Levels.lean](Levels.lean) checks the equal-rank counts in (13) with index shifted down by eight, robustness to bounded errors in each correcting slot, and the room for both output bits given (12). Clear common denominators first, scaling $K$ as well in the room bound. `telescope` uses `propext` and `Quot.sound`. `robust` and `room` additionally use `Classical.choice`. The conditional variance estimate, the accuracy of the final level and the construction of the scores are hand arguments.
