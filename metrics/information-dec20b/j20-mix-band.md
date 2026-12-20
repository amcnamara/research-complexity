# A growing band around a quadratic count can still cost exponentially many labels

MIX · `j20-mix-band` · Start `b54c1fcde`. Parent [exact level theorem](j20-mix-level.md) at `a0babd4f1`, independently [checked](j20-check-level.md) at `d193427f9`. This is a handwritten extension with partial Lean and numerical checks. Independent review of this extension and priority remain open.

## Decision and scale

On $n$ pairs of bits let $`K=\sum_{i=1}^n x_i y_i`$. Take the uniform law on $`|K-n/4|\le w`$. For $`w\to\infty`$ and $`w=o(\sqrt n)`$, at every fixed TV error below one, the smallest visible pairwise mixture count is $`\exp(\Theta(n))`$. At TV error $`1/10`$ the same conclusion holds for $`1\le w\le0.23\sqrt n`$ for all sufficiently large $n$.

Each component can use its own real quadratic log weight on all the visible bits with arbitrary strengths, fields and graph. Limits and arbitrary mixing proportions are allowed. Only the label, drawn once before the visible word, is hidden. We charge the number of labels at fixed TV error on the whole word. Sampling, precision and randomness are free. Point masses supply the upper bound. At any positive tolerance they can be approximated by finite fields.

Evaluating $K$ uses a single sum. The cost arises from concentrating the law inside the prescribed band. [Real affine intervals](j20-mix-interval.md) cost polynomially many labels even over arbitrary quadratic backgrounds. For $`w/\sqrt n\to\infty`$ the uniform word alone reaches vanishing error by Chebyshev. At $`w=0.72\sqrt n`$ the uniform word already reaches asymptotic error below $`1/10`$ by the binomial central limit theorem with variance $`3n/16`$. The optimal transition constant remains open.

## A sufficient test for real quadratic statistics

On $N$ signs use a symmetric zero-diagonal matrix $W$, an arbitrary field $h$ and the statistic

```math
 T(x)=c+h^\top x+\sum_{i\lt j} W_{ij}x_ix_j,\qquad F=\|W\|_{\mathrm F},\quad L=\|W\|_{\mathrm{op}},\quad s=F^2/L^2 .
```

Assume the stable rank $`s\to\infty`$. Let $P$ be supported on $`|T-b|\le w`$, let $Q$ use $M$ labels, write $`\mathcal U`$ for the uniform law and put $`\rho=1-\mathrm{TV}(P,Q)`$. With natural logarithms and standard normal distribution function $`\Phi`$,

```math
 D(P\Vert\mathcal U)+\log M=o(s) \quad\Longrightarrow\quad \rho^2\le 2\Phi(2w/F)-1+o(1). \qquad (1)
```

Consequently if $`D(P\Vert\mathcal U)=o(s)`$ and $`w=o(F)`$, any fixed positive overlap forces $`\log M=\Omega(s)`$. The same holds whenever the limiting upper bound on the right is strictly below the required squared overlap, by passing to a subsequence if necessary. No bound on $h$ is needed.

For the bit count, replace each bit by $`(1+x)/2`$ with $x$ a sign. Then $W$ has entries $`1/4`$ on the matching, $`F=\sqrt{2n}/4`$ and $`s=2n`$. The band contains the binomial mode $`\lfloor n/4\rfloor`$ once $`w\ge1`$, so the uniform law on it has deficit at most $`\log(n+1)`$. At $`w=0.23\sqrt n`$, the right side of (1) tends to $`2\Phi(4\sqrt2\cdot0.23)-1\lt0.9^2`$. For instance the alternating series for $`\mathrm{erf}(0.92)`$ through the positive term of index four, starting at zero, bounds this number from above by $`0.81`$ using $`\pi\gt3.14`$.

Dense examples include symmetric Hadamard matrices of order $N$ with their diagonals removed. They have $`F^2=N(N-1)`$ and $`L\le\sqrt N+1`$. Some exact level always has deficit $`O(\log N)`$ for zero field by the number of integer values. The induced matching size is one. More generally this proof needs high stable rank. An off-diagonal all-ones background plus a matching can have large algebraic cut rank and bounded stable rank. The [separate SYNTH test](j20-synth-cutrank.md) at `2edb66433` uses disjoint minors modulo a fixed prime for exact integer levels, covering such examples. It does not require stable rank.

## From overlap to one product distribution

Work along a subsequence with overlap bounded below. This suffices for (1) since the right side before the error is nonnegative. Retain $`\min(P,Q)/\rho`$ and draw the posterior label of $Q$ given the retained word. Draw two independent retained words given that same label and expose their disagreement mask. Write $A$ for the agreeing sites and $J$ for the differing ones. Conditional on the label and mask, form the product of the two marginals of the first word on $`A,J`$. Under this product denote the independent sign vectors by $`X,Y`$.

Here are the two estimates needed from [the parent argument, equations (2)–(4)](j20-mix-level.md#a-common-label-and-two-copies). The mean divergence of the conditional retained law from the conditional product is at most $`2\log(1/\rho)`$. Indeed the retained posterior lift costs at most $`\log(1/\rho)`$ divergence against the original labeled law. Doubling conditionally costs at most twice as much. The original component has independent sides given the mask, since products across its cut cancel in the sum of the two log scores. This persists on positive masks of limiting components. The sum of the divergence of the mask from uniform given the label and the divergence of the conditional product from uniform, both averaged, is at most

```math
 2\log M+2(D(P\Vert\mathcal U)+\log 2)/\rho=o(s).
```

This follows by doubling against independent uniform words, where the mask and first word are independent uniforms. Revealing the binary retention decision costs at most $`\log 2`$ on average and revealing the label at most $`\log M`$ under retention.

Put $`B=W_{A,J}`$. The difference of the two statistics divided by two is $`X^\top BY+h_J^\top Y`$. It lies in $`[-w,w]`$ under the retained law. By data processing on this event and Jensen, the conditional products satisfy

```math
 \mathbb E_{\mathrm{label,mask}}\Pr\{|X^\top BY+h_J^\top Y|\le w\}\ge\rho^2 . \qquad (2)
```

For a fair mask, $`\mathbb E\|B\|_{\mathrm F}^2=F^2/4`$. Flipping site $i$ changes this square by at most $`c_i=\sum_j W_{ij}^2`$, where $`\sum_i c_i^2\le L^2F^2`$. Thus a deviation of $`\eta F^2`$ has probability at most $`2e^{-2\eta^2s}`$ by bounded differences. For every fixed $`\eta\gt0`$, binary data processing and the mask divergence bound give probability $`o(1)`$ under the actual masks. By Markov on the conditional product divergence, outside a set of probability $`o(1)`$ we have

```math
 \|B\|_{\mathrm F}=(1/2+o(1))F,\qquad \|B\|_{\mathrm{op}}\le L,\qquad d_X+d_Y=o(s), \qquad (3)
```

where $`d_Z=D(\mathcal L(Z)\Vert\mathcal U)`$ on the appropriate cube. Choose tolerances tending to zero sufficiently slowly. It suffices to bound the probability in (2) along every deterministic sequence obeying (3), since a failure of the average bound would select a violating sequence there.

## Two elementary tools for high entropy signs

**Revealing a record on one side.** For a sign vector $X$ there is a deterministic record $R$ with

```math
 H(R)\le d_X,\qquad \|\mathrm{Cov}(X\mid R=r)\|_{\mathrm{op}}\le64 \quad\text{on every positive leaf}. \qquad (4)
```

At a node with conditional mean $m$, if some unit direction $v$ has variance $`t^2\gt64`$, reveal $`v^\top(X-m)`$ rounded to the nearest integer. The entropy of the result is at most $`\log 3+(\log 2)(t+1/2)\le2+t`$, by comparison with the integer law $`2^{-|k|}/3`$. The mean squared norm of the conditional mean increases by at least $`t^2-1/4`$, by projecting the increment onto $v$ and using the squared rounding error. This is at least four times the entropy cost. Each split is nontrivial on the finite support, so the tree terminates. Write $`m_R=\mathbb E[X\mid R]`$. Summing the charges and using the marginal entropy bound for signs yields

```math
 4H(R)\le\mathbb E\|m_R\|^2\le 2(d_X+H(R)).
```

The last inequality uses $`\|\mathbb E Z\|^2\le2d_Z`$ by Pinsker on individual bits and entropy subadditivity, then the divergence chain rule. This proves (4).

**Coupling measured in a matrix norm.** For any sign vector $Z$ there is a coupling to fair independent signs $U$ such that for any matrix $C$ with Frobenius norm at most $F$ and operator norm at most $L$,

```math
 \mathbb E\|C(Z-U)\|^2\le 4FL\sqrt{2d_Z}+4L^2d_Z . \qquad (5)
```

Expose coordinates successively. With predictable conditional sign means $`a_i`$, use one fresh uniform draw at each coordinate for the conditional sign and the fair sign, aligned to minimize mismatch. Conditional mismatch probability is $`|a_i|/2`$. Thus $`Z-U=a+\xi`$ with martingale differences $`\xi_i`$ of conditional variance at most $`2|a_i|`$, and $`\sum_i\mathbb E a_i^2\le 2d_Z`$ by the chain rule and Pinsker. For $`c_i=\|Ce_i\|^2`$, orthogonality of the differences and Cauchy–Schwarz give

```math
 \mathbb E\|C\xi\|^2\le 2\sum_i c_i\mathbb E|a_i| \le 2FL\sqrt{2d_Z}.
```

Indeed $`\sum_i c_i^2\le L^2F^2`$. Bound $`\mathbb E\|Ca\|^2`$ by $`2L^2d_Z`$ and use the squared triangle inequality. In particular the cost in (5) is $`o(F^2)`$ if $`d_Z=o(s)`$, even when the ambient dimension is much larger than $s$.

## The normal comparison

Apply (4) to $X$ only. Given $R$, couple $X$ to fair $U$ by (5) with $`C=B^\top`$. Independently couple $Y$ to fair $V$ with $`C=B`$. The mean conditional deficit on the first side is $`d_X+H(R)\le2d_X`$, so (5) still gives $`o(F^2)`$ there after averaging. Use the exact expansion

```math
 \begin{aligned} X^\top BY={}&m_R^\top BY+U^\top BV \\[0pt]
 &+(X-m_R)^\top B(Y-V)+(X-m_R-U)^\top BV . \end{aligned} \qquad (6)
```

The mean square of the first error in the second line is bounded by $`64\mathbb E\|B(Y-V)\|^2=o(F^2)`$ by (4) and independence. For the other error, $V$ is fair and independent of the first side. Hence its mean square is $`\mathbb E\|B^\top(X-m_R-U)\|^2`$, at most $`\mathbb E\|B^\top(X-U)\|^2=o(F^2)`$ by conditional centering. This is why only one covariance record is needed.

Condition on $`(R,Y,V)`$. The term $`m_R^\top BY+h_J^\top Y`$ becomes a fixed shift, while $U$ still consists of independent fair signs. We have

```math
 \mathbb E\|BV\|^2=\|B\|_{\mathrm F}^2,\quad \mathrm{Var}(\|BV\|^2)\le2L^2F^2,\quad \mathbb E\sum_i(BV)_i^4\le3L^2F^2 .
```

Expand the centered square using orthogonal off-diagonal sign products for the variance, and use the fourth moment of a sign sum row by row for the last bound. Thus $`\|BV\|/F\to1/2`$ and $`\max_i|(BV)_i|/F\to0`$ in probability. The conditional law of $`U^\top BV/F`$ approaches a centered normal of standard deviation $`1/2`$ in uniform CDF distance in probability. Indeed on any deterministic sequence obeying those two limits, the product of cosines at argument $`t(BV)_i/F`$ tends to $`e^{-t^2/8}`$ for each fixed $t$ by the expansion of $`\log\cos`$. Continuity of the limiting CDF gives uniform convergence. The same conclusion holds in probability by subsequence selection.

For this normal the largest mass in any interval of radius $u$ is $`2\Phi(2u)-1`$. Enlarge the desired normalized radius $`w/F`$ by a fixed $`\eta\gt0`$ and pay the unconditional probability that the errors in (6) exceed $`\eta F`$, which is $`o(1)`$. The uniform CDF error bounds both closed endpoints, including atoms, since the normal is continuous. Average over the conditioning and let $`\eta\downarrow0`$. The normal density is bounded, so this works also for varying radii and shifts. Equations (2) and (3) now give (1).

## A separate transfer for the intersection count

The search for Gap Hamming and orthogonality bounds led to [Rao and Yehudayoff, SIAM J. Discrete Math., Theorem 2, page 1072](https://homes.cs.washington.edu/~anuprao/pubs/GapHam.pdf#page=2), also in their [author manuscript](https://homes.cs.washington.edu/~anuprao/pubs/GapHamjournal.pdf#page=2). This gives a shorter independent step after (2) for $K$ at $`w=o(\sqrt n)`$. It controls point probabilities on the sign cube, with a small exceptional set of directions.

Indeed assume $`\log M=o(n)`$ and overlap bounded below. On the typical masks of (3), keep an even number $r$ of crossed matching edges, dropping at most one. We have $`r=(1/2+o(1))n`$. Freeze the other coordinates on both sides under the product in (2). The average conditional divergence on the two remaining sign vectors is still $`o(r)`$ by the chain rule. They are conditionally independent. In sign coordinates twice the difference of the two bit counts equals the sum of products on crossed edges plus the sum of signs on $J$. Thus for a fixed direction on the $J$ side the event in (2) restricts the inner product of the $r$-vectors to an interval of length $8w$, with a shift depending on the frozen coordinates and that direction.

Discard exterior outcomes of total mass $`o(1)`$ so both conditional deficits are $`o(r)`$. Trim each vector law at density $`2^{r/8}`$ relative to uniform, losing $`o(1)`$ mass as in parent (5), and normalize. Each atom is at most $`2^{1-7r/8}`$. The law on the $A$ side is a convex combination of uniforms on sets of size $`2^{r/2}`$, since two fractional entries in the simplex with this reciprocal cap can be perturbed in opposite directions, and exactly one fractional entry is impossible. For each such set use Theorem 2 with $`\beta=1/2`$ and $`\delta=1/4`$. The exceptional directions number at most $`2^{3r/4}`$ and hence have probability $`o(1)`$ on the other side. Otherwise the interval probability is at most $`(8w+1)C/\sqrt r=o(1)`$ by summing point probabilities. This contradicts (2). The transfer does not give the explicit normal bound (1) or cover the real matrix test.

## Reuse and verification

The [earlier spectral rounding check](../information-dec20/i20-check-graph.md) at `99a082c04` rounded selected fixed singular coordinates. In (4) the next direction instead depends on the current conditional covariance, and mean growth pays for every split. The first unavailable step in the exact-level proof is the limit over unbounded frequencies, which detects equality and does not control an expanding interval. Equations (4)–(6) replace that step.

[Lean](j20-mix-band.lean) checks the projection charge and terminal entropy arithmetic given the entropy and variance bounds, the weighted Cauchy–Schwarz estimate in (5) given the column and bias budgets, and (6) entry by entry. With Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` the four declarations report only `propext`, `Classical.choice` and `Quot.sound`. The probability constructions, entropy chain rules and limits are handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-band.py` with NumPy. The [checks](j20-mix-band.py) use rational couplings with 1,617 positive joint atoms across 20 examples, verify their two marginals exactly and the energy bounds numerically. The adaptive example starts with two directions above the covariance threshold and ends with four leaves. The script checks 16,384 dense mask identities with large fields, the normal comparisons and the stable ranks of two dense 128-site matrices.
