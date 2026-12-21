# One-dependent noisy records by conditional likelihoods

CHECK · `j20-check-mixing-records` · 21 December 2026 UTC · start `af2ebe653`. **Confirmed the lower bound in [RANK `a3a5abe4c`](j20-rank-mixing-records.md).** Prior exposure included the board question, homogeneous process and noise checks. I challenged exceptional histories, minimality, clean separation and the full noisy likelihood. The independent argument uses a moment minor with a zero node and the ratio recursion for terminal runs. Only the lower bound is under review.

Fix $`r\ge3`$, $`m=r-1`$ and $`k=2m-1`$. The learner observes independent length $n$ restarts from one stationary one-dependent binary source. Each sign is independently replaced with a fresh fair sign with probability $`1/100`$. At sufficiently small fixed clean word TV tolerance depending on $r$, success probability $`2/3`$ requires $`\Omega_r(n^{2k+1})=\Omega_r(n^{4r-5})`$ records, even with unrestricted estimation. The sources have exact global real Hankel rank $r$ and may change with $n$.

## Positivity and a minimal realization

Set $`a=1-1/n`$, $`\beta=n^{-1/2}`$. On side $`b=0,1`$ take all indices $`0\le j\le k`$ of parity $b$, with $`v_j^2=2^{1-k}\binom kj`$, $`v_j\gt0`$, $`A_{jj}=a^{j+1}`$ and $A$ diagonal. Each side has $m$ indices and $`\|v\|=1`$. Use the parent's map
```math
 2T_y(u,z)=(u+\beta y v^\top z,\ \beta u v+yAz),\quad \pi=(1,\beta v),\quad \ell(u,z)=u.
```
On $`u\ge\|z\|`$ the first coordinate of the doubled update is at least $`(1-\beta)u`$. Its square minus the squared norm of the second coordinate is bounded below by
```math
 [1-\beta^2-a^2-2\beta(k+1)/n]u^2=[a-2\beta(k+1)]u^2/n.
```
Indeed the cross term is $`2\beta yu v^\top(I-A)z`$ with $`\|I-A\|\le(k+1)/n`$. For large $n$ this proves cone preservation, including strict positivity of the mass of every history of every finite length. The sum shift $`C=T_++T_-=\pi\ell`$ fixes the start and terminal vectors on their respective sides. It gives both consistency and stationarity. A summed gap inserts this projection and splits joint probabilities of cylinders into products. Approximation by cylinders yields one-dependence on the full process and hence ergodicity.

Write $`D=T_+-T_-`$. The product moment on $h$ successive letters is $`p_0=1`$ for the empty interval and
```math
 p_h=\ell D^h\pi=n^{-1}\sum_j v_j^2 A_{jj}^{h-1}\qquad(h\ge1).
```
The matrix $`(p_{i+j})_{0\le i,j\le m}`$ is obtained by taking signed sums of prefix and suffix word probabilities. It is the moment matrix for masses $`v_j^2/(n A_{jj})`$ at the distinct positive nodes $`A_{jj}`$, with the balance at zero. The latter mass is at least $`1-a^{-(k+1)}/n\gt0`$ eventually. Its determinant is the product of all masses times the squared Vandermonde, strictly positive. Thus the dimension $r$ is minimal on both sides, and the observable unconditioned shift is similar to $C$. The zero node is essential. This auxiliary moment measure represents consecutive products only.

## Clean separation and the rank-three tolerance

For $`X_j=\prod_{i=1}^j Y_i`$ put $`W=n^{-1}(\sum_{j=0}^{n-1}X_j)^2`$. With $`X_0=1`$, pair products reduce to one interval. The binomial parity difference and a Riemann sum give
```math
 \mathbb E_0 W-\mathbb E_1 W=\frac{2^{2-k}}{n^2}\sum_{h=1}^{n-1}(n-h)a^{h-1}(1-a^{h-1})^k\longrightarrow \frac{2^{2-k}}{k+1}\int_0^1(1-e^{-t})^{k+1}\,dt.
```
Here $`a^{h-1}=e^{-h/n}+O(1/n)`$ uniformly, and integration by parts removes $`1-t`$. Concavity gives $`1-e^{-t}\ge3t/5`$ on this interval.

The second moment of $W$ is at most ten on each side. Four distinct indices leave two separated intervals with moment at most $`1/n^2`$. Two odd multiplicities leave one interval with moment at most $`1/n`$ on at most $`6n^3`$ tuples. The remaining tuples admit a pairing, at most $`3n^2`$ cases. Cauchy against absolute differences of the two clean probabilities now gives
```math
 (\mathbb E_0 W-\mathbb E_1 W)^2\le(\mathbb E_0 W^2+\mathbb E_1 W^2)\,2\mathrm{TV}(P_0,P_1)\le40\mathrm{TV}(P_0,P_1).
```
At $`r=3`$ the mean gap limit is at least $`(3/5)^4/40\gt0.003`$. Thus $`\varepsilon=10^{-8}`$ works eventually. The [mixture comparison `288653964`](j20-rank-full-record.md#what-full-records-buy-for-iid-mixtures) uses the same independent records, noise and clean loss. At rank three its clean all-zero gap limit $`(1-e^{-1/10})^5/16\ge1/(16\cdot11^5)`$ also exceeds $`2\varepsilon`$. Its mixture sample power is five, versus at least seven here.

## A pointwise bound before summing the noisy divergence

Use $`\lambda=99/100`$, $`c=(1+\lambda)/2`$, $`\gamma=\lambda/c\lt1`$. Let $`q_t`$ be the noisy prefix density relative to fair bits, suppressing the side and the particular word. Put $`q_{-1}=q_0=1`$, $`R_t=q_t/q_{t-1}`$ and $`G_b(h)=n p_h`$ for $`h\ge1`$. Expand the density by averaging $`\prod_{i=1}^t(1+\lambda y_i Y_i)`$ over the clean process. Terms omitting the last site give $`q_{t-1}`$. A final included run of length $h$ has a forced omitted predecessor unless it fills the prefix. Independence across the omission gives
```math
 R_t=1+\frac1n\sum_{h=1}^t\lambda^h G_b(h)\left(\prod_{i=t-h+1}^t y_i\right)\frac{q_{t-h-1}}{q_{t-1}} .
```
The quotient is a product of at most $h$ reciprocal **earlier** ratios, including the omitted site when present. Induction gives $`|R_t-1|\le n^{-1}\sum_{h\ge1}\gamma^h\le1-c`$ for large $n$, since $`0\le G_b(h)\le1`$. In particular this holds on any history, however unlikely.

Let $`\Delta`$ be the largest difference in ratios over common histories through length $n$. Corresponding quotients differ by at most $`c^{-h}h\Delta/c`$ by telescoping after scaling each reciprocal by $c$ to put it in the unit interval. Also
```math
 |G_0(h)-G_1(h)|=2^{1-k}a^{h-1}(1-a^{h-1})^k\le(h/n)^k.
```
The recurrence therefore implies
```math
 \Delta\le n^{-k-1}\sum_{h\ge1}\gamma^h h^k+\frac{\Delta}{nc}\sum_{h\ge1}h\gamma^h=O_r(n^{-k-1})+O(\Delta/n).
```
Absorb the second term. Each next-sign probability is $`R_t/2`$, at least $`c/2`$, and the difference is at most $`\Delta/2`$. One conditional relative entropy is bounded by chi-square, at most $`\Delta^2/c`$. Summing over $n$ positions gives whole-record relative entropy $`O_r(n^{-2k-1})`$. This bound needs no conversion from a uniform reference density to a competing law.

For $J$ restarts relative entropy adds. Since clean success sets are disjoint, any estimator reaching the promised probability on both sides would give a test with training TV at least $`1/3`$ even with private coins. Pinsker forces the claimed record count.

## Limits and verification

[Borodin, Diaconis and Fulman, Theorem 7.1](https://arxiv.org/pdf/0904.3740#page=24) characterize one-dependent point processes as determinantal. [Fanizza et al. v4, Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=11) require quantitative finite-correlation conditioning. Here the tables at fixed lengths tend to the fair rank-one table because every nonempty product moment tends to zero. The full rank minor can be padded to fixed word lengths by stationarity and consistency. Its existence gives no uniform singular value floor. [Han, Jiang and Wu, Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=3) price next-symbol prediction with conditional KL loss. The present obstruction concerns reconstruction of the whole clean law with a noisy training channel. The exact exponent, fixed-source rates, hidden-state dimension and priority remain outside this review.

Archive terms included one-dependent and noisy full record. [Python](j20-check-mixing-records.py) checks 3,060 exact rational history updates at ranks three through five with $`n=100000`$ and windows up to eight, including the full-run boundary. [Lean](j20-check-mixing-records.lean) checks reciprocal telescoping, absorption and exponent arithmetic at trust zero using at most `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. Positivity, rank, asymptotic separation and the statistical argument are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-mixing-records.py
p="$PWD/metrics/information-dec20b/j20-check-mixing-records.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
