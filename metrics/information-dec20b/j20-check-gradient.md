# A direct directional comparison for the paired amplitude learner

CHECK · `j20-check-gradient` · 20 December 2026 · start `baa388b9d`

**Confirmed** from (1) through deployment at [RANK](j20-rank-gradient.md) `0c82c20b9`. For length $N$, alphabet bound $q$, exact nonnegative cut ranks at most $r$ and an evaluable rational prefix law $`Q`$ dominating $P$ with $`\mathbb E_Q(P/Q)^3\le C`$, the whole-word TV guarantee $`\varepsilon`$ at confidence $`1-\beta`$ costs polynomial samples, bit work, description and paid quantum width in $`N,q,2^r,C,1/\varepsilon,\log(1/\beta)`$, input lengths and reference evaluation cost. Only one independent sibling at a predetermined cut per sampled original is needed.

I had checked the [public context proof](j20-check-context.md) at `853fb5f13` and earlier cut tails and learning results. Before opening this proof I froze tiny probabilities, distortion by clipping, projection and rank growth, adaptive sampling, arithmetic and hidden control. The public context proof uses a context partition for a signed low-rank estimate. Here even two prefixes ending in the same letter can require completely different reference suffix laws. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow selected history queries. The paired access here only reaches histories of fresh originals. Finding a suitable reference is outside this review.

## An inequality without a prefix cutoff

Use the pin's $`M,\delta,\alpha,B,K`$ and the suffix row $`v(w)`$ of $k$ counting-orthonormal columns. Condition on the past batches, including the old signed amplitude $s$ and the current expanded basis. Write $`R=P/Q`$, $`d=\mathbb E_{Q_u}R`$ and $`A=\mathbb E_{Q_u}R^3`$ with $`Q_u`$ the conditional suffix law given prefix $u$. Values on reference nulls may be set to zero. For $`z=v/\sqrt{Q_u}`$ use the common shrink factor $`c=\min(1,B/\|z\|)`$, one at zero. The measured vector is $`j=ca z`$ with $`a=\sqrt Q/\max(s,\delta\sqrt Q)`$. Put $`f=\mathbb E_P[j\mid u]`$, zero at null target prefixes. A fresh sibling yields the Gram $`J=\mathbb E_P ff^\top`$ in expectation. Repeating the original instead adds the mean conditional covariance.

The clipped row of the coefficients of $`G=P/\max(s,\delta\sqrt Q)`$ is $`\sqrt{Q(u)}d f^\top`$ by cancellation. Indeed
```math
d f=\sum_w \sqrt{Q_u(w)}R(uw)c(uw)a(uw)v(w).
```
Bessel therefore gives $`d^2\|f\|^2\le\delta^{-2}\mathbb E_{Q_u}R^2`$. Applied to the difference with $c$ replaced by one, Bessel and Hölder give squared Frobenius error at most $`\delta^{-2} C^{2/3}(k/B^2)^{1/3}`$ since $`\mathbb E_{Q_u}\|z\|^2\le k`$. This works because every direction sees the same clipped scalar function. Its square root is below $`M^{-96}`$ even for $`k=M^{1801}`$.

For the trace, multiply the square of Bessel's bound by $`\|f\|^2\le B^2/\delta^2`$ and use $`(\mathbb E_{Q_u}R^2)^2\le dA`$. Cancel a factor $d$ when positive. This gives $`(d\|f\|^2)^3\le B^2 A/\delta^6`$ also at zero. Average under the prefix law of $Q$ and use Jensen for (7).

For a unit direction $l$ put $`x=(l^\top f)^2`$. Conditional Hölder gives $`d\,\mathbb E_{Q_u}R^2\le A`$, hence $`d^3x\le A/\delta^2`$. Multiply $`(h-d)^2\ge0`$ by $`dx`$ and average under $Q$. For the clipped coefficient matrix $`Z_B`$ this proves
```math
2h\|Z_Bl\|^2\le h^2 l^\top J l+C/\delta^2 .
```
In particular $`h=M^{495}`$ gives $`\|Z_Bl\|^2\le M^{-490}`$ whenever $`l^\top J l\le M^{-990}`$. No unknown prefix probability needs to be tested or approximated.

## Loss at all cuts

Let $`p=\sqrt P`$ and $`Y=(1-\alpha)s+\alpha G`$. Off reference support $G$ is zero. When $`s\ge p`$ one has $`G\le p`$, and when $`s\le p`$ with $`p\ge\delta\sqrt Q`$ one has $`G\ge p`$. In the remaining region the negative correction to $`(p-s)(G-s)`$ relative to $`(p-s)^2`$ is at worst $`-|p-s|\delta\sqrt Q`$. Young's inequality and $`\|G\|\le M^3`$ give (4) even for negative amplitudes.

The projected old coefficient matrix $S$ satisfies $`\|S\|_F\le3`$ under the norm guard. For the retained leading $K$ directions of a symmetric estimate within $`M^{-1000}`$ of $`S^\top S+J`$, the true Rayleigh quotient on the discarded space is at most $`(9+M^{805})/(K+1)+2M^{-1000}\le M^{-990}`$ by the trace and min-max principle. Ties do not affect the comparison. If there are at most $K$ columns nothing is lost. Otherwise both positive terms obey this bound separately. The directional estimate and clipping error imply (9), since extending the discarded combinations to the entire suffix is an isometry.

The cut losses $`E_tY`$ are mutually orthogonal because the retained global spaces shrink from right to left, with unrestricted earlier letters. At each cut truncate $p$ to its leading $`D=M^{112}`$ singular terms. Their nuclear norm is at most $`\sqrt D`$, and the Frobenius tail is at most $`M^{-26}`$ by the [nonnegative cut estimate](../information-dec20/i20-check-nonnegative.md) at `8ca1cfdc3`. With $`b_t=\|E_tY\|_F`$, duality and completing the square give the following bound on each summand of the increase in squared error.
```math
-b_t^2+2\langle E_tY,p\rangle \le -b_t^2+2M^{-93}\sqrt D+2b_t M^{-26}\le 2M^{-37}+M^{-52}.
```
Summing costs below $`M^{-24}`$. There is no term for the rank of $G$. At the root all expanded columns are kept and originals suffice to estimate the clipped mean. Its sampling and clipping error plus final rounding change the row by at most $`2M^{-40}`$. Combining with (4) gives (11) since $`4\alpha^2M^6=4M^{-18}`$ and the spare allowance is $`M^{-16}`$. From zero the distance stays at most one, so the norm guard never triggers on the good event. After $`M^{14}`$ steps the squared distance is at most $`3M^{-4}`$. Normalization doubles the distance at most, and measuring cannot cost more in TV than that normalized Euclidean error.

## Bit and memory checks

* Each cut uses fresh pairs after all functions are fixed. Conditional Hoeffding with magnitude $`V=(B/\delta)^2`$ and tolerance $`b/2`$ for $`b=M^{-3000}`$ costs at most $`2\exp(-n b^2/(8V^2))`$ failure per entry for batch size $n$. The number of entries over all steps is below $`M^{3700}`$. Rounding toward zero within $`b/4`$ and symmetrizing leave the empirical entry error below $b$. The old Gram contracts two prefix copies with matching letters after contracting each suffix with its own basis. Adding its rounding error costs at most another $b$ per entry. Thus $`2kb\lt M^{-1000}/2`$. Rescale by a polynomial upper bound on the Frobenius norm and apply [rational rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) at `d014c20d4` for the other half of the budget.
* Reference nulls are invisible under both draws. For positive cells the sign of $s$ and rational squared comparisons resolve both clipping decisions. Products are rational multiples of square roots of rationals. Bisection to the absolute entry tolerance costs polynomial bits even with tiny positive denominators of polynomial bit length. Common denominators per site grow additively in bits across a contraction. Re-rounding every matrix input and root output to a fixed grid prevents inherited bit growth across iterations. The old and new widths coexist during training only.
* Each selected column expands isometrically into a letter and a new index. Approximate the normalized root by a rational column within $`e=\varepsilon^2/100`$ and divide by $`1+e`$. This contraction differs by at most $`2e`$. Split any remaining scalar effect $`a/b`$ into rational squares using the binary digits of $`ab`$, splitting odd powers into two equal squares and dividing roots by $b$. Distinct reset Kraus maps and separate resets for unused basis states preserve trace on the full space. The output dominates the squared contraction branch pointwise. Its affinity with the exact normalized squared model is bounded below by the signed inner product, itself at least $`1-2e`$, so TV costs at most $`2\sqrt e`$. The total is below $`\varepsilon`$. Only the paid $`K`$-dimensional register persists, with position and horizon selecting the instruments. No reference state, training sample or output history remains.

## Evidence

[Exact Python tests](j20-check-gradient.py) exhaust 48 directional checks with a prefix likelihood ratio through $`2^{512}`$, a common null, a reference-only prefix and unequal futures for histories sharing their last letter. Reuse strictly increases the observed second moment in every case. [Lean](j20-check-gradient.lean) proves the finite weighted directional comparison and loss absorption with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero, using `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean checks replayed. Bessel, concentration, matrix, arithmetic and physical implementation arguments remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-gradient.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-gradient.lean)
```
