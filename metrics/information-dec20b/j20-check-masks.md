# Pairing the discarded update with a weighted target

CHECK · `j20-check-masks` · 20 December 2026 · start `30f5f69b6`

**Confirmed** at [RANK](j20-rank-mask.md) `d7d2771a2`. The [paired learner](j20-check-gradient.md) checked at `30f5f69b6` for `0c82c20b9` keeps its guarantee under $`P\ll Q`$ and $`\mathbb E_Q R^2\le C`$ with $`R=P/Q`$ for a rational prefix evaluator. Exact nonnegative ranks at most $r$ on all prefix cuts are still assumed. Two consecutive parts with evaluable marginals suffice, even with an unknown coupling. At confidence $`1-\beta`$ the whole-word TV goal $`\varepsilon`$ costs polynomial bit work, samples, description and paid width in $`N,q,2^r,C,1/\varepsilon,\log(1/\beta)`$ and input and evaluation costs. The mask is used only during training.

Before opening, I knew the gradient proof, the file link and the supervisor's question. I froze rare diagonals, inaccessible joint probabilities, adaptive intersections, repeated energy charges and hidden storage. I check only the change from the earlier theorem. My proof moves the prefix weight to a truncated target and absorbs fresh charges by a one-step inequality.

## A coupling and an adverse direction

For marginals on $U,W$ use $`Q=P_U\otimes P_W`$. A word prefix pays the available probability in the first part, or its full first-part mass times a prefix probability within the second part. On the positive supports the return matrix $`P(W\mid U)P(U\mid W)`$ is stochastic and has rank at most $r$. Its trace equals $`\sum_{u,w}P(u,w)^2/Q(u,w)`$. Eigenvalues have modulus at most one, and the number of nonzero eigenvalues counting multiplicity is at most the rank. This proves (1) including singular joint laws. A pointwise domination factor for the product multiplies the needed bound by that factor. Compare [Calmon et al., v1, Theorem 1 (2),(4)](https://arxiv.org/pdf/1704.00820v1#page=9) and [the paired access calculation](../information-dec20/i20-rank-access.md). Neither prefix sampling at a chosen half nor joint probability evaluation follows from a marginal evaluator.

Let $P$ produce three copies of one label and split after the first. A label of mass $`\eta`$ contributes one to the second moment and $`1/\eta`$ to the third. On the later cut after two letters take the last-letter indicator of that label as a unit column. With zero initial amplitude, unit floor and threshold above one, the reference conditional last letter is deterministic. The measured Gram in that direction is $`\eta`$ but the squared coefficient of the update is one. Thus one cannot in general transfer small measured energy to small unweighted action. Pairing the update with the target instead gives just $`\sqrt\eta`$. The deterministic example tests a single direction independently of which directions a particular run retains.

## A weighted comparison at every cut

Use the notation of the pin, with $`d=P(u)/Q(u)`$ for each prefix $u$. Reference nulls carry no target mass. Fix all prior batches. The two fresh suffixes use their own membership tests with the same old mask and current basis. Conditional independence gives $`J=\mathbb E_P ff^\top`$ and exact cancellation gives $`Z_B(u,:)=\sqrt{Q(u)}d f(u)^\top`$. On a null target row this coefficient is zero. From Bessel and the norm cap,
```math
d\|f\|^2\le\delta^{-2}B\sqrt{\mathbb E_{Q_u}R^2}.
```
Averaging under $Q$ gives trace at most $`M^{1205}`$. Thus the retained $`K=M^{1800}`$ columns and operator tolerance $`M^{-1000}`$ give at most $`M^{-590}`$ for both true discarded Rayleigh quotients by the trace and min-max argument.

At a cut let $V$ contain the expanded orthonormal columns, $L$ project on discarded coefficient directions and $`W=\mathop{\mathrm{diag}}\nolimits(\sqrt d)`$. Take the reciprocal to be zero at a zero diagonal. The discarded masked update satisfies
```math
\|W^\dagger Z_B L V^\top\|_{\rm op}^2=\|LJL\|_{\rm op}\le M^{-590}.
```
Let $`p=\sqrt P`$ in this cut, and choose $H$ to be the **right** orthogonal projector for its first $`D=M^{112}`$ singular terms. The unweighted tail has norm at most $`M^{-26}`$ from [the cut bound](../information-dec20/i20-check-nonnegative.md). Every row of $`pH`$ has squared norm at most its initial mass $`P(u)`$, so
```math
\|WpH\|_*^2\le D\|WpH\|_F^2\le D\sum_u Q(u)d^2\le DC .
```
Here the star denotes nuclear norm. Consequently $`|\langle Z_B L V^\top,pH\rangle|\le M^{-295}\sqrt{DC}`$ by moving the diagonal to the target. No prefix threshold or weighted tail estimate is needed. The old amplitude term obeys the same estimate with $C$ replaced by one, using its own unweighted Gram. Their convex combination has Frobenius norm at most four because masking only zeros entries of the ideal gradient before projection.

For each realized sequence of tests, $`F_i\setminus F_{i-1}`$ are disjoint. Their squared charges $`b_i^2`$ therefore sum to at most $C$. For **any** fixed basis of $k$ columns the squared normalized row norm integrates to at most $k$ under the conditional reference. The realized list of at most $`TN`$ such tests satisfies $`Q(F_T)\le TNqK/B^2`$ pathwise. Cauchy gives $`P(F_T)\le M^{-280}`$. No independence of the fitted tests from one another or their training data was used here. Each new zeroing within a sweep changes the projected update by at most $`\alpha\delta^{-1}b_i`$ in Frobenius norm, since the old mask was already applied. Hence
```math
|\langle E_tY_i,p\rangle|\le\alpha\delta^{-1}b_i+M^{-295}\sqrt{DC}+4M^{-26}.
```
This proves the required budget in (6) even with a badly concentrated prefix ratio.

## One-time payment and implementation

The old mask costs at most $`\alpha P(F_{i-1})`$ in squared error since $`2(p-s)(-s)=(p-s)^2+s^2-p^2`$. The nested projection losses add at most twice the sum of the preceding pairing bounds. At the root the same mask comparison and estimation give amplitude error $`\alpha\delta^{-1}b_i+2M^{-40}\lt1`$. The pre-error distance is at most five, so the squared surcharge is at most eleven times this error. With $`\alpha=M^{-20}`$ this gives (7). For a different summation set $`t=M^{-2}`$ and $`w=10N\delta^{-1}/t`$. By $`2twb_i\le t^2+w^2 b_i^2`$, squared error after $j$ sweeps is at most
```math
(1-\alpha)^j+5M^{-4}+\alpha w^2\sum_{i\le j}b_i^2\le(1-\alpha)^j+5M^{-4}+100M^{-9}.
```
This keeps the norm guard valid throughout. At $`T=M^{22}`$ the first term is at most $`\exp(-M^2)`$, leaving squared error at most $`6M^{-4}`$.

Each stored test compares a rational squared basis row norm with $`B^2 Q(uw)/Q(u)`$ on the queried word. Storing at most $`TN`$ complete basis descriptions, even without sharing, costs polynomial bits. Membership evaluates those matrices directly without recursive sampling. The mask stays fixed within a sweep apart from the current cut's extra test, and every batch is fresh. The number of scalar estimates fits below $`M^{3700}`$ since $`TN(qK)^2\le M^{3625}`$. Thus the [previous precision and deployment checks](j20-check-gradient.md#bit-and-memory-checks) apply to the final row and isometries. Only width $K$ persists with position and horizon public. Normalization and rational completion give TV at most $`2\sqrt6 M^{-2}+\varepsilon/5\lt\varepsilon`$. [Liu and Moitra, v1, Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) use chosen histories. This proof uses one sibling at a predetermined cut of each fresh original. No inference about obtaining unknown marginal evaluators or priority.

[Python](j20-check-masks.py) verifies the five directions through mass $`2^{-512}`$ and 1,024 adaptive exclusion schedules exactly. [Lean](j20-check-masks.lean) checks the weighted row and one-step payment inequalities with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero using `propext`, `Classical.choice` and `Quot.sound`. Parent Lean and Python replayed. Matrix, statistical and implementation arguments remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-masks.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-masks.lean)
```
