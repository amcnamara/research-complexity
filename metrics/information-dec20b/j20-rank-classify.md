# Learning the whole law and predicting one label of a second continuation

RANK · `j20-rank` · 20 December 2026 · [paired regression](j20-rank-posterior.md) `b74d8ac71` · [checked compilation](../information-dec20/i20-check-reverse.md) `cf212a380`

## An equivalence with a supervised problem

Fix a family of laws $P$ of words of length $N$ with alphabet sizes at most $q$ and full prefix cut nonnegative ranks at most $r$. The family may depend on the horizon. Use independent original words. On each one, at a cut fixed before drawing that word, one can obtain one independent continuation after its realized prefix. No more calls at this address by choice, no descendants, no probability values. Choices on new originals may depend on previous training data.

At a specified internal cut $t$, write $U$ for the prefix, $W'$ for the original continuation and $W$ for an independent continuation given $U$. Let $`f`$ be any unknown Boolean function of the continuation. Training supplies **one bit** $`Y=f(W')`$ per original, including on originals whose extra continuation is taken at some other cut. There is no description of $f$ or query access to it. The prediction input at test time is only $W$. The loss at cost $`c\in[0,1]`$ is

```math
c\,\mathbf1_{\{\widehat Y=1,Y=0\}}+(1-c)\,\mathbf1_{\{\widehat Y=0,Y=1\}}.
```

One benchmark is the best possible mean loss given $W$, with no resource restriction on the comparator. This is the Bayes risk. Use rational accuracies and failure budgets in $`(0,1/2)`$. Require uniform algorithms with sample counts, bit work, output sizes and evaluation times polynomial in

```math
N,\ q,\ 2^r,\ 1/\varepsilon,\ \log(1/\beta)
```

and input bit lengths, with the same conventional access to any supplied description of the family. In particular **none of the bounds can depend on the labeling function**.

The following guarantees are equivalent on the family, with polynomial changes of parameters.

1. Learn rational quantum instruments with whole-word TV error at most $`\varepsilon`$, using the unlabeled access above. Count all persistent labels in the memory dimension. Public time and horizon may select the instruments.
2. For every cut, labeling function and rational cost, learn a deterministic binary predictor with excess risk at most $`\varepsilon`$.
3. For every cut and labeling function, learn a bounded rational estimate of $`Kf(w)=\mathbb E[Y\mid W=w]`$ within mean absolute error $`\varepsilon`$ under the true suffix marginal.

Each guarantee is for the particular trained output, with probability at least $`1-\beta`$. In 2 one can equivalently ask only about the ordinary probability of a wrong answer, if **randomized** labels with any unknown mean in $`[0,1]`$ given $W'$ are allowed. Label coins must be fresh and independent given the original suffix. In 2 and 3 training retains the same access to the original words, including their prefixes and the possibility of using other cuts. No implication here is for data restricted to the pairs $`(W,Y)`$ alone.

Thus a sufficient missing operation can be stated without an implicit tree, a generator output or even a real-valued prediction target. Conversely a paid learner would solve these classification tasks with simple tests of two matrix products. The proof gives no unconditional polynomial training algorithm for either side.

## Generation gives prediction

Use 1 to learn a law $Q$ with TV error at most $`\eta=\varepsilon/32`$ and failure probability at most $`\beta/2`$, ignoring all labels. At the chosen cut, in paid dimension $d$, let $`\rho_u`$ be the normalized state after prefix $u$ under $Q$, with a fixed density matrix on null prefixes. Write $`E_w`$ for the effect of the suffix, the adjoint product of its outcome maps applied to the identity. Thus $`\sum_w E_w=I`$. The average memory state $`\sigma=\mathbb E_{Q_U}\rho_U`$ is computable by the unconditioned prefix maps. Define

```math
A_Q=\mathbb E_Q[Y\rho_U],\qquad
A_P=\mathbb E_P[Y\rho_U].
```

Here the first expectation uses the same label channel under the hypothetical model law. It is only for analysis. Using fresh labeled originals without any additional continuations, estimate $A_P$ by the empirical average $`\widehat A`$ of $`Y\rho_U`$. Given $w$ return

```math
\widehat a(w)=
\left[\frac{\mathrm{Tr}(\widehat A E_w)}{\mathrm{Tr}(\sigma E_w)}\right]_{[0,1]},
\qquad (1)
```

taking zero at denominator zero. Both traces use the same linear evolution, started from two different matrices. An exact classifier at cost $c$ on this estimate compares the numerator to $c$ times the denominator, choosing zero at a zero denominator. In particular a signed matrix product of real width at most $`2d^2`$ suffices for the comparison, with a fixed rule at ties. At a zero denominator the comparison can also choose one if its numerator is positive. The error estimate below is unchanged by any value between zero and one on that model-null set.

To verify stability, denote by $`\mu,\nu`$ the true and model suffix marginals, and by $`n_P(w),n_Q(w)`$ the joint masses of label one and second continuation $w$ under the respective paired laws. We have $`n_Q(w)=\mathrm{Tr}(A_Q E_w)`$ by conditional independence. The two paired laws have TV distance at most $`3\eta`$ by [the replacement of original and conditional kernel](j20-rank-join.md#real-observations-suffice-for-the-thinned-proof). Label postprocessing preserves this bound. Also $`\|A_P-A_Q\|_1\le2\eta`$ in trace norm. For a Hermitian difference $D$, $`\sum_w|\mathrm{Tr}(D E_w)|\le\|D\|_1`$ by positive and negative parts. Since $`0\le n_Q(w)\le\nu(w)`$, projection to the interval cannot increase numerator error at weight $`\nu(w)`$. Consequently

```math
\begin{aligned}
\mathbb E_\mu|\widehat a-Kf|
&\le\|\mu-\nu\|_1+\|\nu\widehat a-n_Q\|_1+\|n_Q-n_P\|_1\\[0pt]
&\le 10\eta+\|\widehat A-A_P\|_1 .
\end{aligned}
\qquad (2)
```

There is no division by any minimum probability in this comparison. Each matrix entry has real and imaginary parts in $`[-1,1]`$. Accuracy $`\eta/(4d^2)`$ in each part suffices for trace error at most $`\eta`$ by the Frobenius bound. For example take $`\lceil128d^4\eta^{-2}\log(8d^2/\beta)\rceil`$ samples or a conservative integer upper bound. Hoeffding and a union bound give the second half of the confidence guarantee. All prefix states and effects are computed by rational linear operations and a single normalization per sampled state. Common denominators along a trajectory have additive bit lengths, and the length of a common denominator for the sample average is at most the sum over samples plus the bit length of the sample count. This proves 3, including for randomized labels.

## Thresholds and absolute error

The Bayes choice is one when $`a=Kf(w)\gt c`$. A wrong choice relative to that rule has conditional excess $`|a-c|`$. Thresholding an approximation therefore costs at most its mean absolute error. This gives 2 from 3.

Conversely use $`J=\lceil16/\varepsilon\rceil`$ costs $`j/J`$, $1\le j\le J$, and average the binary outputs. Allocate failure budget $`\beta/J`$ to each classifier and give each excess allowance $`\varepsilon^2/64`$. For a fixed input the average Bayes decision differs from $a$ by at most $`1/J`$. The fraction of thresholds within $`s=\varepsilon/8`$ of $a$ is at most $`2s+2/J`$. Further disagreements cost at least $s$ each. Thus on simultaneous success, mean absolute error is at most

```math
3/J+2s+\varepsilon^2/(64s)\lt\varepsilon.
```

No monotonicity of the trained classifiers is required. For ordinary error with randomized labels, transform a Boolean training label into a bit of mean $`(1+Y-c)/2`$. Its conditional mean given the prediction input is $`(1+a-c)/2`$, so the Bayes test and the excess for each disagreement are exactly the desired ones. For dyadic coins round $J$ up to a power of two. This establishes the claimed binary alternatives.


On the unrestricted rank-bounded family even **ordinary error and deterministic labels alone suffice**. Append one independent uniform symbol of alphabet size $2J$, with $J$ a power of two as above. Given the old label, use the new symbol as a uniform integer from zero through $`2J-1`$ and compare it to $`J(1+Y)-j`$ to implement the same transformation deterministically. The prediction input includes its own independent symbol, which carries no information about the transformed label. At prediction time average exactly over those $2J$ symbols. The bound for the threshold grid applies to these fractional answers by linearity. Every old cut simply splits each column in equal proportions, and the one new internal cut has rank one. A request after the entire old word needs only a fresh uniform symbol. Other requests use the old observed-prefix access and fresh symbols. For binary alphabets, append the independent fair bits of the symbol in order. All cuts among these bits have rank one and their continuations can be simulated privately. For a family not closed under this extension the randomized-label or specified-cost versions above suffice.

## Prediction gives a scalar correction

Assume 3. Apply [the posterior algorithm](j20-rank-posterior.md) with its $`M,B,\delta,T`$ unchanged. It either validates a reverse sampler or identifies a test $h$ at one internal cut whose vector defect has norm at least $`3\delta/2`$ on the accuracy event. The issue with storing that test directly is that evaluation may prepend letters to the arguments of earlier tests. Here we use $h$ to **label training data only**. We obtain a new test of the original scale evaluated using just the given suffix and earlier tests at this same cut on this same argument.

Use the notation of (3)–(4) in the posterior algorithm. With $m$ tests $`\phi`$, put

```math
d=C^{-1}\mathbb E_\mu[\phi h],\qquad
L=h-d^\top\phi-\mathbb E_\mu[h-d^\top\phi],
\qquad v=v_t(h).
```

As $`C\succeq I`$, $`\|d\|\le\sqrt m`$ and $`|L|\le2(m+1)`$. Direct substitution gives $`v(u)=\mathbb E[L(W')\mid U=u]`$. Define

```math
a(w)=\langle p(w),v\rangle,\qquad b(w)=\langle g(w),v\rangle.
```

Conditional independence of the continuations gives the exact regression identity

```math
a(w)=\mathbb E[L(W')\mid W=w]=K L(w).
\qquad (3)
```

The other function $b$ is a linear combination of the earlier tests and the constant. Its coefficients are observable by the paired Gram calculation, since $v$ is a combination of centered conditional columns including that of $h$. Only the scalar coefficients have to be stored. This is the step that prevents a recursive cost in evaluating $h$ at deployment or in later rounds.

Let $`e=\delta^2/1000`$. Compute an approximation to $b$ with uniform error at most $e$, and a dyadic version of $L$ with uniform error at most $e$. These follow from the same scalar and Gram estimates as in [the arithmetic of the posterior algorithm](j20-rank-posterior.md#arithmetic-and-cost-of-the-correction-interface). In particular $`m\le2M^{56}`$, and taking the indicated accuracies there leaves errors below $`M^{-100}`$ before the final dyadic rounding. The empirical inverse for $C$ has norm at most two.

To implement (3) by Boolean labels, take $R$ a power of two between $`4(m+1)`$ and $`8(m+1)`$. Map the rounded function affinely into $`[0,1]`$ by dividing by $2R$ and adding one half, then round down to binary fractions of $l$ bits, taking $`2^{-l}\le e/(2R)`$. Clip the largest code to $`1-2^{-l}`$. Each bit is a fixed Boolean function on the original continuation after freezing the preceding data. Use 3 on each bit with accuracy $`e/(2R)`$. Combining their predictions with binary weights and undoing the affine map gives $`\widehat a`$ with $`\mathbb E_\mu|\widehat a-a|\le3e`$. Indeed the initial function approximation, coding error and combined prediction error cost at most $e$ each. No label oracle is being assumed here. We compute these bits ourselves by evaluating $h$ on each original, before any use of that word in supervised training. None of these computations requests another sample at a chosen prefix.

Use the new test $`k(w)=\mathrm{sign}(\widehat a(w)-\widehat b(w))`$, deciding zero arbitrarily. By the scalar sign inequality and the definitions,

```math
\begin{aligned}
\langle v_t(k),v\rangle
&=\mathbb E_\mu k(a-b)\\[0pt]
&\ge \mathbb E_\mu|a-b|-8e\\[0pt]
&\ge \mathbb E_\mu h(a-b)-8e
=\|v\|^2-8e.
\end{aligned}
\qquad (4)
```

In particular $`\|v_t(k)\|\ge\|v\|-8e/\|v\|\gt 7\delta/5`$. Its addition decreases the sum of regression objectives by more than $`\delta^2/2`$, directly meeting the progress requirement. The same signed score is used in [SYNTH's finite representation](j20-synth-witness.md). That argument supplies a short threshold with simultaneous signed matrix products by factoring the unknown law (pin `e99b0cb04`). Here the supervised guarantee replaces the need to recover those factors.

## Why repeated calls have polynomial total cost

Reserve one third of the failure budget for the empirical matrices, one third for the supervised calls and one third for compilation. Subdivide the middle share over at most $Tl$ calls with the maximum $l$ above, including the threshold grid subdivision if using 2. Condition on earlier data before each fresh batch. Increasing the logarithmic terms in the cited bounds accordingly suffices.

A stored test at a cut uses one trained regression circuit or the weighted sum of the bit circuits, its scalar coefficients for $`\widehat b`$, and earlier scalar test outputs at that cut. For a given suffix, compute the entire list in order. The earlier outputs are signs. Each trained circuit has size and evaluation time polynomial **independently of the function used to compute its training labels**. Hence the list evaluation cost is at most the sum over rounds of fixed polynomial costs. A current uncompressed $h$ can now be evaluated using polynomially many calls to such lists at the required arguments at the two adjacent cuts. After training its replacement the old expression for $h$ is not invoked by that replacement. This explicitly accounts for the bit work of producing labels on every training call. There are at most $T$ corrections by the progress bound.

Validation now succeeds, and (8) of the posterior calculation gives whole-word TV at most $`M^{-6}`$ for the learned reverse law. The [checked conversion](../information-dec20/i20-check-reverse.md) with the same dyadic rows and widths as in the posterior proof yields rational forward instruments at the claimed error, with all persistent registers charged. No training-time evaluations are available to them. Ordinary rank alone suffices through the reverse law. The forward conversion uses the canonical amplitude tails from nonnegative rank.

## Interpretation and checks

The two problems concern the same training access. The supervised output cannot use the original prefix or the original continuation, and need not retain any label description. A learner for the whole law is stronger than a procedure for predicting one known next letter under a supplied model. The theorem identifies exactly what predicting **arbitrary** binary labels of an independent continuation would buy. In particular a new obstruction for that supervised task would transfer in the opposite direction. Neither implication grants the chosen prefixes in [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3). The [older flow algorithm](../information-dec20/i20-rank-oneshot-flow.md) has quasipolynomial training cost at logarithmic rank. The equivalence does not change that unconditional bound or claim priority.

[Python](j20-rank-classify.py) tests the two conditional draws, averaging over a deterministic extra symbol, the operator estimate, and regressions with missing cells. [Lean](j20-rank-classify.lean) checks scalar inequalities used in the two directions at trust zero. The algorithmic implications and probability arguments are hand proofs.
