# Interaction helps one late threshold at smaller sample sizes

TIMING · `j20-timing-workload-small` · 21 December 2026 UTC · start `eea904eca`. **Resolved by prior results in combination.** Before testing I knew [the high-accuracy comparison `7f9672ee9`](j20-timing-linear-workload.md), the two factorization papers and the [SYNTH scope check](j20-synth-workload-prior.md). The initial prediction involved detecting rare groups. Ordered data already suffice. The server can locate a grid of quantiles without knowing the eventual threshold.

## Same population loss and budgets

Let $`T_{ij}=\mathbf 1\{j\le i\}`$ on $`[m]\times[m]`$ and put
```math
 W'=[T,-T],\qquad W=[W',0],\qquad d=2m,\qquad
 n=\lceil(\log m)^{3/2}\rceil,\qquad N=n/4 .
```
The extra column is a null letter. Use independent samples of an arbitrary law $p$ and one reply per fresh user at local privacy $`1/2`$. Allow independent public coins and arbitrary private tapes. All users finish before the decoder receives a fixed row $i$. In each model minimize $`\sup_p\max_i\mathbb E_p(D_i-(Wp)_i)^2`$ over the common reporting procedure and row decoders. Then
```math
 R_{\mathrm{seq}}=O((\log m)^{-1/3}),\qquad
 R_{\mathrm{nonint}}=\Theta(1),\qquad
 \inf_{a\ge0}\left(a+\frac{\gamma_2(W;a)}{\sqrt N}\right)=\Theta(1).
 \qquad (1)
```
Here $`\gamma_2(W;a)`$ minimizes the factorization norm over entrywise errors at most $a$. Thus the approximate norm formula for root risk cannot be a general lower bound with sequential interaction. The proof gives one growing separation. It does not characterize the full range of sample sizes.

## Fixed-row obstruction without interaction

[Edmonds, Nikolov and Ullman v1, §3.6, (12), p. 22](https://arxiv.org/pdf/1911.08339v1#page=22) use the margin bound for the sign matrix $`2T-J`$, where $J$ is all ones. For a quarter-accurate approximant $A$ of $T$, $`4A-2J`$ has the required signs with margins at least one. Since $`\gamma_2(J)=1`$, restriction and the triangle inequality give
```math
 \gamma_2(W;1/4)\ge\gamma_2(W';1/4)
 \ge\gamma_2(T;1/4)\gtrsim \log m .
```
This proves the last assertion of (1) by splitting at $`a=1/4`$ and using the zero approximation for the upper bound.

For the statistical lower bound use [Ghazi, Kamath, Kumar, Manurangsi and Sealfon, Appendix B, Lemmas 20 and 22](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=15) directly. Their Theorem 4 uses empirical targets. We need the population pairs within its proof.

Apply Lemma 22 to the sign-doubled $`W'`$ at tolerance $`1/4`$. It gives a prior $`\pi`$ on rows and input laws $`\lambda_i,\mu_i`$ such that on its support the two population answers **in row $i$** are zero and at least an absolute $`c\gt0`$. The difference matrix with rows $`\lambda_i-\mu_i`$ has operator norm from $`\ell_\infty`$ to $`L_2(\pi)`$ at most $`C/\log m`$. Extend each law with zero probability on the null letter.

Write $`P_\nu`$ for the whole noninteractive transcript law under independent inputs of law $`\nu`$. Lemma 20 applied to each one-user randomizer, conditional on public coins, gives
```math
 \mathbb E_{i\sim\pi} D_{\mathrm{KL}}(P_{\lambda_i}\|P_{\mu_i})
 \le C' n/(\log m)^2=o(1).
```
Indeed conditional independence gives the sum, the pairs are common to every randomizer and the public coins have the same law on both sides. Some fixed row therefore has vanishing total variation by Pinsker. Thresholding that row's estimate at $`c/2`$ gives a test with sum of errors at most $`8R/c^2`$ for any procedure of risk $R$, while this sum is at least one minus total variation. The zero estimator supplies the upper bound. With history-dependent settings the distribution of the setting can depend on the tested pair, so this averaging step is unavailable.

## Sequential construction from private medians

Order the positive letters first, then the negative letters, then the null letter, in positions $`2,\ldots,B-1`$ with $`B=2m+3`$. Let $F$ be their population cumulative distribution function. For $`k=\lfloor c_0(\log m)^{1/6}\rfloor`$ with small fixed $`c_0\gt0`$, take every level $`q=j/k`$, $`1\le j\lt k`$. Give each level a disjoint batch of $`O(k^2\log B)`$ users. The total fits $n$ for large $m$.

Apply [Aamand, Boninsegna, Gentle, Imola and Pagh, ICML 2025, Theorem C.1, p. 14](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) at median tolerance $`1/(8k)`$. Use the population version of their Lemma B.1 padding. Independently keep a sample with probability $`1/2`$, substitute position one with probability $`(1-q)/2`$ or position $B$ with probability $`q/2`$. Local preprocessing preserves privacy at each history since each output law is a mixture of the private kernel's rows. For $`1\le x\lt B`$ the new cumulative probability is $`(1-q+F(x))/2`$.

Their statistical median returns a cut $`s_q`$ with cumulative probabilities at $`s_q,s_q+1`$ bracketing one half up to tolerance. The first and last positions keep the left and right ends unambiguous. With probability at least $`1-k B^{-\Omega(1)}`$ all cuts obey
```math
 F(s_q)\le q+1/(4k),\qquad F(s_q+1)\ge q-1/(4k).
```
At the upper endpoint $`s_q+1=B`$ the latter inequality is automatic. The cut cannot be $B$ on success. Ties and jumps are allowed.

Estimate $`F(x)`$ by the largest level with $`s_q\lt x`$, including zero by default. Such levels are at most $`F(x)+1/(4k)`$, and every level strictly below $`F(x)-1/(4k)`$ is included. This gives uniform error at most $`5/(4k)`$ without ordering the cuts. Each signed row is
```math
 (Wp)_i=F(1+i)-F(1+m+i)+F(1+m).
```
Clip the resulting estimate to $`[-1,1]`$. The good event costs $`O(k^{-2})`$ squared error uniformly, and the failure contribution is negligible. All adaptive choices were made before the requested row was supplied.

Aamand et al. [Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) already compare adaptive and nonadaptive empirical medians. The [Edmonds et al. Corollary 4](https://arxiv.org/pdf/1911.08339v1#page=5) concerns simultaneous threshold error. The links needed for this experiment are the statistical median construction, the population pairs for maximum per-row loss and sign doubling. This hand derivation stops at that direct implication. No independent novelty, verification or optimal sequential exponent is claimed.
