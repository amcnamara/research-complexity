# Checking one broadcast for private threshold queries

CHECK · `j20-check-threshold-broadcast` · 21 December 2026 UTC · start `712fe5acb`. **Confirmed** [TIMING (1) at `02a8377e0`](j20-timing-threshold-broadcast.md) and the zero feedback comparison of [`ba121b18f`](j20-timing-workload-small.md). Before proof access I knew the board statement and earlier privacy and broadcast checks. I expected fresh samples to permit variance addition. I challenged stacked errors on a concentrated law, dependence through shared fingerprints and unpaid communication. The independent tests below use an order preserving rounding before erasures, scalar noise accounting and explicit pairs for zero feedback.

For $`T_{ij}=\mathbf1\{j\le i\}`$ of size $m$ and $`W=[T,-T,0]`$, let $`L=\lceil\log_2(2m+1)\rceil`$. With $`n=\lceil(\log m)^{3/2}\rceil`$ independent draws from any population $p$, one reply per user at local privacy $`1/2`$, unlimited upstream length and independent public randomness, a single broadcast of $`O(L^{7/8}\log L)`$ bits suffices for
```math
 \sup_p\max_{1\le i\le m}\mathbb E_p (D_i-(Wp)_i)^2=O(L^{-1/4}).
```
The decoder receives the row after collection. The maximum is outside expectation.

## Pilot, transport and conditional variance

Use zero-based addresses of $b$ digits of $w$ bits in positive, negative, null order, padding on the left. Keep the parent parameters
```math
 w=\lceil L^{1/4}\rceil,\quad b=\lceil L/w\rceil,\quad \tau=L^{-1/8},\quad K=\lceil1/\tau\rceil,\quad r=\lceil2\log_2 L\rceil.
```
All histograms flip one-hot coordinates independently at $`q=1/(1+\exp(1/4))`$. Any fixed public history changes at most two input bits between two letters, hence the reply likelihood ratio is at most $`\exp(1/2)`$. For transcripts differing in one user's datum the other kernels cancel on every fixed transcript. All group sizes, slot times and reply dimensions can be fixed before seeing data. Even the second batch includes all possible node names and its assigned digit-prefix length, so no revealed branch index is needed.

With half the users evenly divided among all $b$ prefix lengths, expose their histogram estimates in increasing depth. The next cohort is independent of the exposed history. For each reached candidate the debiased sample average deviates by more than $\tau$ with conditional probability at most $`2\exp(-c n\tau^2/b)`$ by bounded differences. The cap ensures at most $`K2^w`$ candidates per depth on every history. A union bound gives failure probability $`\exp(-\Omega(L^{1/2}))`$. On success every candidate above estimated mass $`2\tau`$ has true mass above $\tau$, so no such candidate can be lost to the cap. Every examined rejection has mass at most $`3\tau`$.

Partition the address line into retained final words and intervals of first rejected prefixes. For a word $y$ let $`R(y)=y`$ on the former. On the latter send the entire interval $`[a,d]`$ to $`d+1`$, allowing overflow. This is nondecreasing. The ideal count for a cut $x$ equals $`\mathbf1\{R(y)\le x\}`$. Indeed, at the last retained node the first differing digit settles the order if it precedes or is the failing digit. Equality through a failing digit excludes that whole interval, including its right endpoint. A retained final word instead includes a tie. Consequently a discrepancy requires $`a\le y\le x\le d`$ in one unique rejected interval, even if the pilot examined many rejected siblings at every depth.

Condition on the pilot before drawing fingerprints. Use $`bK(1+r)`$ bits exactly, with a presence flag for every slot. Fresh uniform functions at each depth give probability at most $`K2^{-r}`$ of a match at the first rejected prefix of a fixed word. Once this happens its reported node is that rejected prefix or a descendant. Prefix closure excludes **every** such node from estimation. Thus the actual map sends some rounded atoms to infinity for every cut. If their original total mass is $e$, then $`\mathbb E[e^2\mid\text{pilot}]\le\mathbb E[e\mid\text{pilot}]\le K2^{-r}`$. Shared collisions can be perfectly dependent. Conditioning first on the broadcast itself could invalidate the uniform function calculation.

Now fix the pilot and entire public tape. For each of the $`w+1`$ new groups let $`k_\ell`$ count the selected histogram coordinates and $`p_\ell`$ be the probability that the unflipped observation belongs to them. The disjoint first differing bit choices for a strict digit comparison and the whole node choices at level zero give
```math
 \sum_\ell p_\ell\le1,\qquad\sum_\ell k_\ell\le1+bK+bw.
```
The first inequality holds pointwise before integrating the sample because any routed pair contributes to at most one group. In a group of size $`s_\ell`$, conditional noise variance adds over selected bits. The unflipped sum is Bernoulli, so the exact variance of that group's contribution is
```math
 \frac{1}{s_\ell}\left(k_\ell\frac{q(1-q)}{(1-2q)^2}+p_\ell(1-p_\ell)\right).
```
Add across independent groups to obtain $`O((w+1)(1+bK+bw)/n)=O(L^{-1/4})`$. The conditional bias magnitude on pilot success is at most $`3\tau+e`$. Clip each CDF estimate to the unit interval, bounding loss by one on failure. Averaging gives the claimed rate for a fixed cut. For row $i$ use cuts $`i-1,m-1,m+i-1`$ with coefficients $`1,1,-1`$. Cauchy bounds risk by three times the sum of their risks regardless of correlations.

## Independent zero feedback comparison

Take $i$ uniform on rows $`i\ge\lceil(m+1)/2\rceil`$. Let $`H_{ij}=1/(i-j)`$ off the diagonal and zero there, and $`Z_i=\sum_j |H_{ij}|`$. Draw $j$ with probability $`|H_{ij}|/Z_i`$. Under the first law choose a fair sign. Under the second use the sign of $`H_{ij}`$. Their row $i$ answers differ by at least $`1/2`$ since the left harmonic sum dominates the right. Also $`Z_i\gtrsim\log m`$ uniformly.

The Euclidean operator norm of $H$ is at most $\pi$. In normalized Lebesgue measure on $`[0,2\pi]`$, compress multiplication by $`\mathrm i(\pi-t)`$ to modes $`e^{\mathrm i j t}`$. Integration by parts gives exactly those matrix entries, and compression is contractive.

Fix public coins. Use the one-user response to the null letter as reference measure. The response densities $`f_j^\pm`$ lie between $`e^{-1/2}`$ and $`e^{1/2}`$. The second minus first response density in row $i$ is
```math
 \frac{[H(f^+-f^-)]_i}{2Z_i}.
```
Squaring and averaging over the upper half gives $`O(1/\log^2 m)`$ pointwise by the operator bound. Divide by the first density, bounded below, then integrate to control average chi-square divergence and hence relative entropy. At zero feedback conditional independence adds relative entropies, yielding average transcript divergence $`O(n/\log^2 m)=o(1)`$ even including public coins. Some row therefore has vanishing total variation between transcript laws. Nearest-answer testing gives constant worst squared risk for that row. The zero estimator gives an upper bound of one.

## Comparisons and verification

[Duchi, Jordan and Wainwright v4, (35)](https://arxiv.org/pdf/1302.3203v4#page=19) supply the randomized response kernel. [Du et al. v1, AHEAD Algorithm 1, lines 5–20](https://arxiv.org/pdf/2110.07505v1#page=6) use successive adaptive interval partitions. The conversion verified here combines fixed pilot reports and one paid membership table for all later users. [Ghazi et al., NeurIPS 2023, Appendix B, Lemma 22](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=15) and [Edmonds et al. v1, §3.6 (12)](https://arxiv.org/pdf/1911.08339v1#page=22) give the analogous ingredients for the earlier zero feedback comparison. The explicit pairs above avoid a transfer from empirical to population risk. Archive searches for late threshold and adaptive hierarchical histogram identified the local comparisons. The consequence is a change from constant to vanishing population risk with a sublogarithmic common message. Optimal length, simultaneous accuracy, bounded reply lengths and priority remain outside this check.

[Python](j20-check-threshold-broadcast.py) exhausts 21 four-bit trees with at most one retained prefix per depth and 961 effective one-bit fingerprint tables on their frontiers, including 6,708 erased routes. It checks all signed rows and uses 15 point masses and two mixed laws for the variance bound at rational flip probability $`4/9`$. [Lean](j20-check-threshold-broadcast.lean) checks the prefix implications and scalar variance algebra at trust zero using at most `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and operator arguments are hand proofs. The parent Python and Lean controls also replayed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-threshold-broadcast.py
p="$PWD/metrics/information-dec20b/j20-check-threshold-broadcast.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
