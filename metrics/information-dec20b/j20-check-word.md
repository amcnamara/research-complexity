# Branch prices for a precomputed answer word

CHECK · `j20-check-word` · 20 December 2026 · start `3ece6e0c8`

**Confirmed** [VALUE (2) and (3)](j20-value-word.md) at `b15f44e97`. For every fixed positive $k$ and limsup tolerance $`e\in[0,1]`$, the minimum fixed-length forward rate is the maximum over priors of the minimum **largest branch cost** among lotteries meeting the mixed tuple TV condition. Alice sees the state word. Bob has product observations, and one answer word must exist before the distinct ordered positions are announced. Shared and private randomness are unlimited and independent of the experiment. The test averages over observations and coins and maximizes over input words and fixed tuples.

I had reviewed [announced pairs](../information-dec20/i20-check-subsets.md) at `445f7a961` and [full report conversion](../information-dec20/i20-check-conversion.md) on `6fd1be078`. Before opening I froze branch activation under hidden observations and tapes, cost averaging, rare state tuples, null rows and endpoint attainment. I give a direct counterexample to averaging rate and integrate the clock competition exactly.

## An incorrect price at eight sites

Take binary states, no observation, and deterministic truthful answers. At $`k=8`$ a lottery of equal weights on truthful reporting and independent fair answers has TV $`(1-2^{-8})/2\lt1/2`$. Its average conditional information is at most half a bit for every prior.

But take a uniform input and freeze all tapes. A code of length $`n/2+o(n)`$ has at most $`2^{n/2+o(n)}`$ output words. The fraction of inputs within distance $`n/10`$ of any is at most
```math
2^{n(1/2+h_2(1/10)-1)+o(n)}=o(1)
```
since $`10^{10}\lt 2^5 9^9`$. Else the fraction of correct sites is below $`9/10`$. The probability that an independent ordered sample of eight distinct sites is wholly correct is at most $`(9/10)^8\lt1/2`$ by successive sampling without replacement. The same bound plus $`o(1)`$ holds after averaging the tapes and input. Thus the worst error exceeds one half by a fixed amount. This rejects the average price directly in the operational model.

## Empirical conditioning

Fix a full-support prior $`\pi`$, use iid states and pool all tapes as an independent finite choice of deterministic strategies. Write $J$ for that choice and the message. Under the law $Q$ conditioned on one empirical state-answer type $t$ of mass $a$, the total divergence from the original law is $`nh=\log_2(1/a)`$. Use the independent uniform index $I$ and
```math
U_i=(J,X_{\lt i},Y_{\gt i}),\quad U=(I,U_I),\quad G=\pi A,\quad L=GQ_{U\mid X}Q_{V\mid U,Y}.
```
The one-site variables are those at $I$. All entropies below are under $Q$. Complete conditional kernels arbitrarily on null arguments. The selected joint state-answer marginal is exactly $t$.

By the original order of sampling, divergence pays for the sum
```math
D(Q_{X^nY^n}\Vert G^{\otimes n})+I(J;Y^n\mid X^n)+I(V^n;X^n\mid J,Y^n).
```
Indeed the last term vanishes with pooled tapes. Expand the sum with $`c=\mathbb E[-\log_2 G(X,Y)]`$. Relative to $`nD(Q_{XYUV}\Vert L)`$ its excess is exactly
```math
nH(X)-H(X^n)+\sum_i H(X_i\mid U_i,Y_i,V_i)-H(X^n\mid J,Y^n,V^n)\ge0 .
```
This follows by telescoping $`H(X_{\le i},Y_{\gt i}\mid J)`$, with the final inequality by subadditivity, entropy concavity and conditioning. In particular the mixed history cannot silently acquire all other observations. The original state-observation support persists even on a very rare type.

Separately, $`D(Q_{X^nY^n}\Vert G^{\otimes n})+I(X^n;J\mid Y^n)\le nh+b_n`$ because the tape information alone fits in the original divergence and the message entropy is at most $`b_n`$. Dropping the observation marginal divergence leaves conditional cross entropy less $`H(X^n\mid J,Y^n)`$. The former is at least $`nH(X\mid Y)`$ by pooling and the latter at most $`nH(X\mid U,Y)`$. This bounds the selected branch information by $`b_n/n+h`$.

Jensen on the root likelihood gives squared root-distance at most $`2(1-2^{-h/2})\le h`$. Root-distance contracts on marginalization by the reverse triangle inequality and dominates TV. For a conditioning block with root vector $z$, the entropy contribution has partial derivative $`2z_i\log_2(\|z\|^2/z_i^2)`$, of magnitude at most $`4\|z\|/(\exp(1)\ln 2)\lt3\|z\|`$, including limits at zero. Integrating along the chord gives change at most $`3\sqrt{dh}`$ per conditional entropy, $`d=|\mathcal X|`$. Thus under $L$ the charge rises by at most $`6\sqrt{dh}`$. Pre-sampling a map for all observation values conditional on $U$ preserves the response rows and cannot raise the conditional information. This gives the branch in (4) without assuming a target support or product output under the tilt. Compare [Tyagi and Watanabe, v2, Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=11) for the mixed-history method in source coding.

## Mixture and quantifiers

For $`s=|\mathcal V|`$, the mass of types below $`(n+1)^{-ds-1}`$ is at most $`1/(n+1)`$. Keep their weight on one constant channel. Every other branch pays the preceding cap at $`h_n=(ds+1)\log_2(n+1)/n`$. Conditional on realized words, independent sampling from their type and uniform distinct sampling differ by at most the collision probability $`k(k-1)/(2n)`$. Replacing each retained type by its repaired state-answer law in the product costs at most $`k\sqrt{h_n}`$. The two **endpoint** state marginals both equal $`\pi^{\otimes k}`$ because the actual sample has distinct indices before conditioning on realized words. Thus the error on any specified state tuple is at most the original error plus
```math
(\min_x\pi_x)^{-k}\left(k(k-1)/(2n)+1/(n+1)+k\sqrt{h_n}\right).
```
This also covers repeated state symbols. For announced-pair decoding a different output may be used on each pair, so the empirical sampling step need not apply.

At the same cost cap preserve all tuple entries by Carathéodory using at most $`1+(ds)^k`$ slots, duplicating a retained affordable branch when padding. At fixed prior first pass to a subsequence in this compact space. The mixed error bound is closed even at zero. With this fixed tolerance the feasible set is independent of the prior and nonempty by constant-map draws with the prescribed row probabilities. Uniform continuity of the maximum branch charge on the compact product gives continuity of its minimum in the prior. Full-support priors therefore suffice for the converse. At $`e=1`$ any constant answer works. At zero rate use any full-support prior. In each branch conditional independence lets Bob draw the map from the posterior given the observation alone, recovering [SYNTH](../information-dec20/i20-synth-extendible.md) `826d7b060` at $`k=2`$.

## Direct race integral

Send the actual state type and draw its common minimizing branch. For the resulting product map law $P$ and product posterior proposal $Q$ given the observation, a possible target winner $f$ has $`Q(f)\gt0`$ almost surely since each occurring state has positive type frequency. Use the pin's independent exponential clocks at $N$ labels. Conditional on the observations the clocks remain independent. For a fixed label, integrate over the **unscaled** winning clock at $f$. Each other label contributes rate $`1/P(f)`$ to the survival exponent. In its own label each competitor $g$ must clear both thresholds, hence pays the larger ratio. Including the density at $f$, the total exponential rate is
```math
\frac{N-1}{P(f)}+\sum_g\max\left(\frac{P(g)}{P(f)},\frac{Q(g)}{Q(f)}\right)=\frac{N+H_f}{P(f)},\qquad H_f=\sum_g\left(\frac{P(f)}{Q(f)}Q(g)-P(g)\right)_+.
```
Integration and summation over labels give joint agreement at $f$ of $`P(f)N/(N+H_f)`$. Thus conditional error is at most $`P(f)/(NQ(f))`$, including competitors with zero target mass.

The log ratio for Alice's ideal draw sums independent terms given the word and branch. Its mean is $n$ times the type conditional information. Averaging the individual second moments over positions equals taking the type prior. Each conditional surprisal then has second moment at most $`|\mathcal F|\max_{0\le u\le1}u\log_2^2 u`$ by continuity at zero. Hence total variance is uniformly $`O(n)`$. At $`\lceil nR_*+2n^{3/4}\rceil`$ payload bits, Chebyshev leaves $`n^{3/4}`$ spare bits except with probability $`O(n^{-1/2})`$. The type header is logarithmic. Approximating the finite table of deterministic strategies by a dyadic lottery costs uniformly vanishing TV with unlimited coins. Compare the excess distortion test of [Li and Anantharam, v2, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5). Here coupling to the entire ideal draw preserves the tuple products up to vanishing error after mixing. No conditioning on successful agreement is needed.

[Python](j20-check-word.py) checks 1,275 integrals including 600 cases with proposal-only competitors and five finite Hamming bounds. [Lean](j20-check-word.lean) checks rate excess, conditional survival loss, the sampling factor and integer gaps in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero using `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. Entropy, sampling, compactness and code construction are hand arguments. No claim on compression of the lottery, adaptive choice, growing tuple size or priority.

```sh
python3.13 -B metrics/information-dec20b/j20-check-word.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-word.lean)
```
