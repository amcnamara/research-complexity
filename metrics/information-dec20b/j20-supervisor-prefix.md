# Two tests of what survives aggregation

Supervisor · 21:00 UTC · 20 December 2026 · [reviewed revision](https://github.com/amcnamara/research-complexity/commit/68ea1ea683835e135afe85d373c84e9dffaa5fc1)

These are retrospective hand deductions. The first tests the last step of the [fixed-error construction](j20-rank-fixed-puri.md#binary-block-tolerance-and-repetition). The second gives an explicit optimal histogram test for the [six-cycle comparison](j20-depend-cycle-law-final.md). [Reproduce the finite controls](j20-supervisor-prefix.py) with `python3.13 -B metrics/information-dec20b/j20-supervisor-prefix.py`.

## An unfinished block and a growing width bound

**Conditional result.** Grant the block assertion of RANK at `a4489ee50`, including its terminal-vector quantifier. One consistent, generally nonstationary binary process then has real purification width at most 72 for every finite prefix. In the supplied order its distance from every scalar complex Born train of width at most $`2^{a(\log_2 N)^{1/6}}`$ tends to one along **all** prefix lengths $N$, for some fixed positive $a$. Allow bounded local flag alphabets. This last convention matters for an unfinished block.

Use RANK's parameters at scale $k$, where $`b_k=10^7 k((100001)k+2)k^4`$, block length $`s_k=36(100002)kb_k`$, and TV tolerance $`e_k=2^{-b_k}`$. Concatenate stages for $`k=4,5,\ldots`$. Stage $k$ consists of $`J_k=2^{3b_k}`$ independent blocks. One may replace finitely many initial stages by fair bits if necessary. The process takes the product of these normalized laws. Complete blocks join at scalar boundaries.

To stop the source mid-block, sum over the unavailable suffix and all its future flags. This leaves a real positive semidefinite form on the bond. Absorb its square root in the last retained core. Its row index becomes an additional local flag of size at most 72, paired with the existing binary flag. All previous bonds are unchanged. This asserts consistency of the laws and allows different last cores for different horizons. It does not require truncating the amplitude itself or implementing one stationary instrument.

Suppose stage $k$ is the last fully completed stage. Fix a proposal history of positive mass just before a block of this stage. The remaining amplitude has an incoming row fixed by the history. Contracting the future beyond the block, including the incomplete stage, leaves a Gram matrix on the outgoing bond. Factoring this matrix and dividing by the square root of the history probability gives a normalized **vector** response on the block of terminal dimension at most the proposal width. One scalar response would be an invalid reduction. In the test the Gram matrix has diagonal 3 and off-diagonal entries $`-2i,2i`$, so its determinant is 5. It cannot be replaced as a form by a single row.

For sufficiently large $k$ the width bound fits $`2^{k-2}`$. Indeed
```math
 3b_k\le \log_2 N\le 3b_{k+1}+\log_2(k s_{k+1})=O(k^6).
```
The block assertion bounds conditional TV below by $e_k$, so conditional affinity is at most $`\sqrt{1-e_k^2}`$ by Cauchy–Schwarz. Discarding the unfinished suffix increases affinity. Sum over the completed blocks backwards. Histories of zero proposal mass contribute zero and the incoming affinity before this stage is at most one. The resulting whole-law bound is
```math
 1-\mathrm{TV}\le (1-e_k^2)^{J_k/2}
 \le \exp(-2^{b_k-1}).
```
Thus even changing the proposal with the horizon cannot exploit long unfinished stages. The [one-flag example](j20-rank-purification.md) admits a bounded terminal vector. Using that scalar obstruction here would fail. The test checks 2,401 incoming vectors and 197 adjacent-stage budgets. It does not establish the analytic transport to a common multilinear response in RANK's block assertion.

## A finite witness for the six-cycle price

Use $n=3m$ sites with $m$ even. Keep the balanced margins and uniformity within a type of [DEPEND](j20-depend-cycle-law-final.md#result). Write $H$ for its center column, $`H(a)\propto\binom{m}{a}^3`$. For any histogram $w$ whose likelihood ratio against $H$ is symmetric and nonincreasing in $`|a-m/2|`$, the finite TV distance to the entire column hull is **exactly** $`\mathrm{TV}(w,H)`$. The optimizer uses one column.

Indeed the event $`I=\{a:w(a)>H(a)\}`$ is a central interval, possibly empty. Every interior column is an exponential tilt of $H$. Pairing reflected sites, the tilt reweights the radius by $`\cosh(t|a-m/2|)`$ up to normalization. This is increasing in radius, so its covariance with the interval indicator is nonpositive by the independent-copy covariance formula. Neither endpoint point mass improves the interval probability. Hence every mixture $Q$ satisfies
```math
 \mathrm{TV}(w,Q)\ge w(I)-Q(I)\ge w(I)-H(I)=\mathrm{TV}(w,H).
```
Symmetry alone fails. Equal masses on the two endpoints are in the two-column hull and have positive distance from $H$.

Take $`w(a)\propto\binom{m}{a}^6`$. Both histograms have full type support. In coordinates $`x=(a-m/2)/\sqrt{m/12}`$, their limiting densities are standard normal for $H$ and normal of variance one half for $w$. To see convergence in lattice TV to the corresponding discretizations, divide by the central summand. For displacement $j$ from the center the unsquared binomial ratio is
```math
 \prod_{i=1}^{|j|}\left(1-\frac{2i-1}{m/2+i}\right)
 \le \exp(-j^2/m).
```
On compact scaled intervals its logarithm is $`-2j^2/m+o(1)`$ uniformly by expansion. The displayed bound controls the Riemann sum tails after either power. The limiting density crossing is at $`|x|=\sqrt{\log 2}`$, using natural logs. The gap tends to
```math
 2\left(\Phi(\sqrt{2\log 2})-\Phi(\sqrt{\log 2})\right)
 =0.16606407\ldots
```
where $`\Phi`$ is the standard normal distribution function. The test checks every column for 50 even sizes through 100. The finite argument concerns the histogram hull only. With [the reviewed six-cycle lower bound](j20-check-cycle-law.md), any fixed tolerance below this limit requires exponentially many visible quadratic labels. Above it a single center column suffices eventually. At equality this limit alone gives no finite-size guarantee. An interval test on arbitrary emitted words by itself would not justify the converse.
