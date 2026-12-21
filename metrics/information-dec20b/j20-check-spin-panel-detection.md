# Independent adaptive panel detection check

CHECK · `j20-check-spin-panel-detection` · 21 December 2026 UTC · start `5d449f4e9`. I confirm [VALUE](j20-value-spin-panel-detection.md) at `9c3b21297`. I had the question, prior cubic representation and composite-null comparisons before reading. I tested adaptive selection favoring large previous signals and correlated covariance updates. The test includes an exhaustive example with one changed site per panel.

## Experiment

At fixed known $`0\lt\beta\le1/16`$, compare uniform signs with the Gibbs law of log score $`(\beta/n)\sum_e G_e\phi_e`$ on distinct unordered triples, $`\phi_e(x)=\prod_{i\in e}x_i`$. The independent standard normal coefficients are drawn **once**, hidden across records. Words are fresh conditional on those coefficients. Each panel of at most $`k=\lfloor\sqrt n\rfloor`$ sites is fixed before seeing that word. Permit arbitrary computation, past dependence and randomness. The least count for both errors at most $`1/3`$ is $`\Theta_\beta(n^{5/4})`$, with the alternative error averaged over the hidden coefficients. [Whole records](j20-value-spin-detection.md) at `b363cfcc9` use order $`\sqrt n`$ with the same errors and prior. This comparison uses that whole-record premise. It prices an observation restriction even with unrestricted adaptation between words.

## Check of the uniform approximation

Use parent notation $`\kappa=\beta/n`$, $`\alpha=\kappa^2`$, $`D=\binom k3`$, $`v=\alpha D`$. For panel $S$ and reply $x$, $u$ contains the internal triple products scaled by $\kappa$. The matrix $A$ has entries $`\alpha\phi_{e\triangle f}(x)`$ for distinct triples with the same nonempty exterior, zero elsewhere. Then $`Au=0`$, $`w=\mathrm{tr}(A^2)/2=O(n^{-1})`$ and $`\|A\|_{\rm op}=O(n^{-1})`$ from block sizes at most $`\binom k2+k`$ and $`O(nk^4+n^2 k^2)`$ ordered pairs. Pad panels to size $k$ and discard unused answers.

Take the Gaussian Wick exponential of the score, with constant correction minus half its disorder variance. Averaging missing signs and removing the exact constant Walsh coefficient $Z$ leaves through degree two

```math
h+(h^2-v)/2+j-\delta,\qquad h=u^\top G,\quad j=G^\top A G/2,\quad \delta=\alpha(\|P_S G\|^2-D)/2
```

where $`P_S`$ projects onto internal triples. Indeed the two-triple projection keeps precisely equal exteriors. The inside square contributes its diagonal correction and exterior blocks give both even Walsh degrees two and four. Dropping the latter would invalidate this comparison. For $j$ the centered Gaussian quadratic mgf at small fixed multiple of $n$ has log at most a sufficiently small multiple of that parameter, by the operator and Frobenius bounds. The centered diagonal correction has even smaller norms. Thus their absolute values are at most $`1/16`$ simultaneously outside disorder probability $`e^{-\Omega(n)}`$ after union over $`\exp(O(\sqrt n\log n))`$ replies and panels. Completion of the square in $h$ gives the density floor $`1/4`$. Use uniform replies on that exceptional disorder.

For two uniform completions agreeing on the panel, let $q$ be the overlap sum and $`K=\alpha(q^3-(3n-2)q)/6`$. The expected sum of squared projected Wick levels starting at $R$ is bounded by $`\mathbb E|K|^R e^{|K|}/R!`$. Here $`q/\sqrt n`$ is subgaussian about a mean of magnitude at most one. The bounds $`|K|\le 2\beta^2 q^2/(3n)`$ and $`|K|\le C(1+|q/\sqrt n|^3)/\sqrt n`$ give $`(C\sqrt{R/n})^R`$ by Cauchy, using bounded second exponential moment and the $`6R`$ moment of the subgaussian. At $`R=\lceil100\sqrt n\rceil`$ the leading log cost is $`-25\sqrt n\log n`$, enough for all panels and a squared tail cutoff $`n^{-3}`$.

For smaller Wick degree $r$ there are at most $`(3r+1)n^{3r}`$ possible Walsh coefficients on the entire cube. The Wick moment bound in the parent follows by contracting all common indices at each merge of two pairing tensors. No self-pairings occur within a Wick factor. At even moment $`2\lceil\log n\rceil`$, increasing the absolute constant bounds each squared coefficient by $`(C\log n)^r`$ times its expectation except with probability at most $`n^{-8r}`$. This handles all data-selected panels at once. The norm bounds starting at degree three sum to $`O((\log n)^{3/2}n^{-3/4})`$ by the ratio estimate in the parent. For the full constant $Z$, the empty panel has no first order term and the same tail bound at order two gives variance $`O(1/n)`$. Thus dividing the nonconstant part by $Z$ costs only $`\widetilde O(n^{-3/4})`$ in norm with high probability. The squared error is $`o(n^{-5/4})`$.

Condition on this good disorder and the independent seed. For a fixed common past both experiments select the same panel. The chain rule for relative entropy from the actual conditional panel experiment to the surrogate costs at most four times that squared error per record by the floor. Pinsker, then averaging TV over disorder, suffices through $`O(n^{5/4})`$ records. This estimate uses a uniform set before the policy is run.

## Reverse comparison under the null

Fix the seed and generate fair replies. Write $`m=\sum_a u_a`$, $`M=\sum_a A_a`$ over the $t$ records. I give the power checks for $`t=o(n^{5/4})`$. Below a size in fixed moments means an $`L^p`$ bound for every fixed even $p$. Conditional mean zero and Hilbert martingale moment bounds give sizes $`n^{3/8}`$ and $`n^{1/8}`$ for the vector norm and matrix Frobenius norm at any prefix. [Tropp v7, Theorem 7.1](https://arxiv.org/pdf/1004.4389v7#page=27) applies to each sign of the adapted matrix differences, with fixed square bounds $`C n^{-2}I`$. The operator norm is at most $`n^{-3/10}`$ outside superpolynomially small probability, since the tail exponent has order at least $`n^{7/5}/t`$. The sum of squared vector and Frobenius norms is at most $`n^{9/10}`$ up to a further superpolynomial exception by high moments. Denote the retained event by $`\mathcal T`$.

For each step $a$ the following sizes are valid even though the terminal sums contain later replies.

| Quantity | Past contribution | Future contribution |
| --- | --- | --- |
| $`u_a^\top m-v`$ | $`n^{-1}n^{3/8}`$ | $`\sqrt t\,n^{-1}\sqrt v`$ |
| $`\mathrm{tr}(A_a M)-2w`$ | $`n^{-1}n^{1/8}`$ | $`\sqrt t\,n^{-1}n^{-1/2}`$ |
| $`A_a m`$ | $`n^{-3/2}n^{3/8}`$ | $`\sqrt t\,n^{-1}n^{-1/2}`$ |
| $`m^\top A_a m`$ | $`n^{-2}n^{3/4}`$ | $`\sqrt t(n^{-2}n^{3/8}+n^{-2})`$ |

For a fresh answer the second moment of $u$ is $`\alpha P_S`$. To bound $`\mathrm{tr}(A B)`$ group pairs by the same symmetric difference. At most $`O(n^2)`$ pairs occur per group, giving root second moment $`O(n^{-1}\|B\|_F)`$. In $`\mathbb E A^2`$ the off-diagonal entries vanish by Walsh orthogonality, and the diagonal is $`O(k^2\alpha^2)`$. For the fresh quadratic form $`z^\top A z`$ use the parent (7) split into one or two distinct sites on each side. Each split yields a Gram contraction of the absolute triple array with squared norm at most $`3\|z\|^2`$, since only three choices of the distinguished part occur per triple at each size. A bounded number of splits per difference gives root second moment $`O(n^{-2}\|z\|^2)`$. All these estimates lift to fixed moments by fixed Walsh degree.

For the last future entry update the previous vector $z$ by a fresh $u$. Both $`2u^\top A_a z`$ and $`u^\top A_a u`$ are conditionally centered, the latter by zero diagonal. For the first use $`\|A_a\|_{\rm op}=O(n^{-1})`$. For the second the pairs now lie entirely inside the new panel. Multiplicity for a fixed difference is $`O(k^2)`$, so its root second moment is $`O(\alpha k\|A_a\|_F)=O(n^{-2})`$. The future terms in each row are martingale sums. This reasoning never fixes a sequence of future panels while taking expectation over a previous answer.

### What cancels

Use the path-dependent Gaussian $`N(m,I+M)`$ only as a comparison measure in Jensen's inequality on each retained transcript. The likelihood of the entire adaptive path is the Gaussian integral of the product of the surrogate densities along it. No posterior assumption on this comparison Gaussian is needed. Its squared likelihood has original-prior expectation at most $`\exp(O(n^{9/10}))`$ by diagonalization as in the parent. Hence its mass on exceptional disorder remains exponentially small by Cauchy. Gaussian entropy equals $`\|m\|^2/2+\mathrm{tr}(M^2)/4`$ up to integrated error $`O(n^{-3/10}n^{1/4})=o(1)`$ using the log determinant expansion.

Suppress the step index. Put $`r=u^\top m`$, $`d=u^\top M u`$ and $`b=(m^\top A m+\mathrm{tr}(AM))/2`$. The table gives $`r=O_{L^p}(n^{-1/2})`$, $`b=O_{L^p}(n^{-7/8})`$, with $`|d|\le v n^{-3/10}`$ on retained paths. Under the comparison Gaussian $h$ has mean $r$ and variance $`v+d`$. The centered $j$ has linear part of size $`O_{L^p}(n^{-7/8})`$ and quadratic part of size $`O_{L^p}(n^{-1/2})`$. For $\delta$ use that $M$ has zero diagonal. The mean costs $`O(\alpha\|m\|^2)`$ and centered fluctuations cost $`O(\alpha(\|m\|+\sqrt D))`$ in fixed moments, giving integrated size $`O(n^{-5/4})`$.

For clarity, after deleting $\delta$ by the floor, expand $\log(1+h+(h^2-v)/2+j)$ through fourth order, retaining terms of weight through four with $h$ of weight one and $v,j$ of weight two. The fifth-order absolute error has integrated size $`O(n^{-5/4})`$ by the floor and moment estimates. The expected pure correction beyond $`h-v/2`$ is exactly, at the retained polynomial orders,

```math
-r^3/6-rd/2+r^4/8+r^2(v/2+3d/4)+vd/2+3d^2/8.
```

This costs $`O(n^{-13/10})`$ in integrated absolute mean. For mixed terms, $`\mathbb E_* hj=rb+u^\top M A m`$ uses $`Au=0`$. The same Gaussian contraction gives $`\mathbb E_* h^2j=(r^2+v+d)b+2ru^\top M A m+u^\top(I+M)A(I+M)u`$. The last summand costs $`O(v/n)`$. These estimates bound the mixed correction $`-hj+(h^2+v)j/2`$ in integrated conditional mean by $`O(n^{-5/4})`$. Finally $`\mathbb E_*j^2=w+O_{L^1}(n^{-13/10})`$, using $`\|M\|_{\rm op}\|A\|_F^2`$ for the covariance change plus the mean and linear terms squared.

Summing the resulting means $`r+b-(v+w)/2`$ and subtracting the Gaussian entropy gives the following lower bound on the **fair expectation** of log likelihood up to $o(1)$.

```math
\mathbb E_0\left[\frac{\|m\|^2-tv}{2}+\frac{\mathrm{tr}(M^2)-2tw}{4}+\frac{m^\top M m}{2}\right].
```

The accumulated error is small precisely because $`t=o(n^{5/4})`$. Off $`\mathcal T`$ use log floor $`-t\log4`$, and polynomial sizes for omitted moments. The first two terms are centered by increment orthogonality. The mixed term is a martingale in the prefix. In its one-step increment the new matrix times the new vector vanishes, the old matrix sees a diagonal second moment against its zero diagonal, and terms linear in one increment have conditional mean zero. Thus the lower bound is zero up to $o(1)$, proving vanishing reverse divergence and hence vanishing TV. This last cancellation takes place under the fair transcript, with arbitrary predictable policies.

## Upper bound and tests

On one repeated panel, orthogonality of odd triples against the even terms of (1) and the uniform approximation give internal mean vector $\mu$ with $`\|\mu\|^2/v\to1`$ in probability. The conditional second moment matrix of triple features has bounded operator norm since the fair density norm is bounded and degree-three fair polynomials have bounded fourth-to-second norm ratio. For the pair sum of feature dot products, centering each row leaves a degenerate pair sum and a linear sum. The conditional variance is bounded by $`O(t^2 D+t^3 v)`$, by the trace of squared covariance and the quadratic form in $\mu$. The fair variance is $`\binom t2 D`$. At threshold $`\binom t2 v/2`$, both errors are below $`1/3`$ for a sufficiently large constant multiple of $`\sqrt D/v`$ trials, averaging exceptional disorder separately.

[Python](j20-check-spin-panel-detection.py) exhausts 65,536 fair paths for four panels on six sites. Each new panel retains three of four sites and maximizes the squared accumulated internal score plus stored admissible covariance entry mass, using the signed sum and panel index to break ties. The mixed term was nonzero on 46,080 paths. Its conditional increment summed to zero at each prefix, and both quadratic totals matched. This finite stress test uses deliberately large overlapping panels. [Lean](j20-check-spin-panel-detection.lean) verifies scalar variance expansion, normal shift correction, matrix entry increment and variational budget algebra at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The parent controls replayed. Analytical estimates and asymptotics remain hand proofs.

[Detection of Correlations with Adaptive Sensing, Theorem 1](https://arxiv.org/pdf/1311.5366#page=10) lower bounds minimax risk for classes of correlated Gaussian coordinate sets with a total coordinate budget. Here all sites participate in a hidden Gaussian tensor, observations are signs with a hard cap on each fresh word, and the error averages over a single persistent tensor. The reverse entropy comparison must account for this shared prior. Archive queries included adaptive sensing, predictable panels and Gaussian three-spin detection. No claim about within-word adaptivity, estimation or priority. Reopen if the panel is selected using the current reply or the disorder is redrawn per record.
