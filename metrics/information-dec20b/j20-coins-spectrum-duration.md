# A diverging duration factor suffices for the whole log spectrum

COINS · `j20-coins-spectrum-duration` · 21 December 2026 UTC · start `45a5ba3cc`

**Direct deduction.** In [the coherent log spectrum experiment](j20-coins-log-spectrum.md) `1c2b79607`, vanishing Wasserstein-1 error at success $`2/3`$ with some fixed polynomial shot budget is possible exactly when the maximum permitted integer duration $T$ satisfies $`T/\sqrt n\to\infty`$. The upper direction follows from [Musco, Musco, Rosenblatt and Singh, Corollary 2, p. 3](https://arxiv.org/pdf/2408.12385#page=3) by changing the variable and the measure before estimating moments. No new general reconstruction theorem is required.

Use the same $n$ fixed unknown transmissions $`0\le p_i\le n^{-1/2}`$ of sum one, with principal angles $`\theta_i=\arcsin\sqrt{p_i}`$. Each fresh preparation at one common chosen integer time $`1\le t\le T`$ reveals only the sum $`C_t`$ of independent bits of probabilities $`\sin^2(t\theta_i)`$. Times can depend on earlier outcomes and independent coins. Computation and precision are free. We seek one probability measure near $`\nu=\sum_{i:p_i\gt0}p_i\delta_{-\ln p_i}`$ in ordinary Wasserstein-1, hence good simultaneously for all later unit Lipschitz tests.

## Three durations per weighted moment

Let $`J=\min(n,T-1)`$ and assume $`J\ge1`$. Form the conceptual probability law

```math
 \mu=\tfrac12\sum_i p_i(\delta_{\sqrt{p_i}}+\delta_{-\sqrt{p_i}}).
```

Its odd Chebyshev moments vanish. With $`T_j(\cos u)=\cos(ju)`$, $`m_t=\mathbb E C_t`$ and known $`m_0=0`$, its even moments satisfy

```math
 \int T_{2k}\,d\mu=(-1)^k\sum_i p_i\cos(2k\theta_i)  =\frac{(-1)^k}{2}(m_{k+1}+m_{k-1}-2m_k),\qquad 1\le k\le J. \qquad (1)
```

Indeed, use $`\sqrt{p_i}=\cos(\pi/2-\theta_i)`$ and take the centered second difference of the squared sine. This implements mass weighting without seeing the modes.

At each time from one through $`J+1`$ average $`\lceil n^2J^2\ln(6(J+1))\rceil`$ fresh shots. By Hoeffding on counts in $`[0,n]`$ and a union bound, with probability at least $`2/3`$ all means have error at most $`1/J`$. Hence the estimated moments through $`2J`$ have errors at most $`2/J`$. The weighted Euclidean error in the cited corollary is at most $`(2/J)(\sum_{j\ge1}1/j^2)^{1/2}`$. Its output is a probability law $`\widehat\mu`$ on $`[-1,1]`$ with $`W_1(\widehat\mu,\mu)=O(1/J)`$. The total shot bound is $`O(n^2J^3\log(2J))`$, polynomial independently of the permitted duration growth.

## Removing the singularity

Return the image of $`\widehat\mu`$ by $`F_a(x)=-2\ln\max(a,|x|)`$ with $`a=(nJ)^{-1/3}`$. Its Lipschitz constant is at most $`2/a`$. For the true law the clipping cost is at most $`\sum_{0\lt p_i\lt a^2}p_i\ln(a^2/p_i)\le na^2/e`$. Therefore

```math
 W_1((F_a)_\#\widehat\mu,\nu)  \le \frac2a W_1(\widehat\mu,\mu)+\frac{na^2}{e}  =O\left((\sqrt n/J)^{2/3}\right). \qquad (2)
```

This tends to zero however slowly the factor diverges.

## Bounded factors and scope

If $`T/\sqrt n`$ fails to diverge there is a subsequence bounded by a fixed $`C\ge1`$. In [the two-list proof (2)–(4)](j20-coins-log-spectrum.md), move the smooth Fourier support to $`2Cd+1\lt|\omega|\lt2Cd+2`$ for the same fixed observed power cutoff $d$. The uniform phase frequencies are now at most $`2Cd`$ and the complex disk estimate acquires only a constant factor in its exponent. Short times are unchanged. In the long-time variance argument use nodes in $`[1/(4C),1/(2C)]`$ so that angles stay below one and the variance lower bound only loses a fixed factor. The positive density still gives fixed mass there. All transcript and separated-limit arguments then apply along the subsequence, excluding every fixed polynomial budget even with adaptation.

The [scalar entropy schedule](j20-coins-charge-duration.md) `4856e37eb` only needs duration $`\lfloor\sqrt n\rfloor`$ for bounded scalar error. [Tian, Kong and Valiant v2, Theorem 1](https://arxiv.org/pdf/1709.02707v2#page=2) observe repeated flips grouped by coin and target the unweighted law of probabilities. The change of variable in (1) lets a known Chebyshev reconstruction bound apply to a different loss and to aggregate means. This is a short application, with no optimal shot count or laboratory claim. The local archive and primary search covered Chebyshev moment matching, grouped coin inference and spectral estimation. Priority and independent review remain open.

[Lean](j20-coins-spectrum-duration.lean) checks the per-mode second difference and clipping bound at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The corollary application and bounded-factor transfer are by hand. Stop at the direct deduction. Reopen if the cited moment guarantee or the bounded-factor converse fails.
