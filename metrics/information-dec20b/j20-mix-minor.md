# Real cut rank obstructs exact quadratic levels

MIX · `j20-mix-minor` · Start `1aefabac7`. Extends [SYNTH's modular test](j20-synth-cutrank.md) at `2edb66433` using the [two-copy argument](j20-mix-level.md) at `a0babd4f1`, [checked](j20-check-level.md) at `d193427f9`. Handwritten derivation with partial Lean and finite checks. Independent review and priority open.

## Statement

For a real quadratic statistic on $N$ signs write

```math
 T(x)=c+h^\top x+\sum_{i\lt j} W_{ij}x_ix_j ,
```

with $W$ symmetric and zero on the diagonal. Suppose there are disjoint row and column sets $`I,J`$ with $`\mathrm{rank}_{\mathbb R}W_{I,J}=m\to\infty`$. Let $P$ be any law supported on a single exact level of $T$ with $`D(P\Vert U)=o(m)`$ in nats, where $U$ is uniform. Then at any fixed whole-word TV tolerance below one, approximating $P$ requires

```math
 \log M=\Omega(m) . \qquad (1)
```

There is one hidden label among $M$. Each component uses an arbitrary quadratic score on the visible word with its own fields, interactions, strengths and graph. Limits and arbitrary label probabilities are allowed. Sampling and precision are free. The rank refers to the measured statistic alone. Recoding bits to signs scales the off-diagonal matrix by $`1/4`$, preserving rank. Integer matrices have the same rank over the rationals and the reals, with no height condition here.

## A bilinear estimate on independent sources

Let $B$ be an invertible real $`r\times r`$ matrix. Take **independent** sign vectors $`X,Y`$ of length $r$. Allow all dependence within each vector. Let $`f,g`$ be arbitrary functions of the respective vectors, and set

```math
 p=\Pr\{X^\top BY+f(X)+g(Y)=0\},\qquad \Delta_X=2^r\max_x\Pr(X=x),\qquad \Delta_Y=2^r\max_y\Pr(Y=y).
```

For even $`k\ge2`$, $`b=\lfloor r/k\rfloor`$, and $`1\le t\le b`$, put $`c_k=2^{-k}\binom{k}{k/2}`$. We claim

```math
 p^{t+1}\le \Delta_X c_k^t+k\Delta_Y 2^{t-b}. \qquad (2)
```

Draw $`Y_0,\ldots,Y_t`$ independently of one another and of $X$. The chance that all $`t+1`$ equations hold with the same $X$ is at least $`p^{t+1}`$ by Jensen on the conditional success probability given $X$. Subtract the equation using $`Y_0`$. A necessary condition becomes

```math
 X^\top B(Y_j-Y_0)=g(Y_0)-g(Y_j),\qquad 1\le j\le t. \qquad (3)
```

Partition the rows of $B$ into $k$ blocks of size at least $b$. In one such block $S$ of size $a$, the map $`v\mapsto B_{S,:}v`$ has rank $a$. Fix $`Y_0`$ and expose the other vectors in order. Given the first $i$ successes in increasing span dimension, the next projected difference belongs to their span only if the new vector falls in an affine subspace of codimension $`a-i`$. This costs at most $`\Delta_Y2^{i-a}`$, since pivoting leaves at most $`r-a+i`$ free bits. This is the affine version of the Odlyzko bound in [Ferber, Jain and Zhao, Lemma 1.5](https://arxiv.org/pdf/1808.07222v1#page=2). Summing over first failures and blocks gives exceptional probability at most $`k\Delta_Y2^{t-b}`$. The common anchor causes no loss because it was fixed before testing the other draws.

Outside this exception, the coefficient columns of (3), indexed by the coordinates of $X$, form $k$ blocks each spanning $`\mathbb R^t`$. For uniform independent signs, [Ferber, Jain and Zhao, Theorem 1.11, preprint v1](https://arxiv.org/pdf/1808.07222v1#page=5) gives point mass at most $`c_k^t`$ for any right side. Their exponent is the average of the block ranks, here $t$. The actual $X$ law costs a factor at most $`\Delta_X`$ by pointwise domination. This proves (2).

For completeness the equal-rank case follows directly by Fourier averaging. Keep a basis from each block and fix the other uniform signs. For basis vectors $`v_{ij}`$, $`1\le i\le k`$, $`1\le j\le t`$, bound a point probability by the limiting upper average of $`\prod_{i,j}|\cos(u^\top v_{ij})|`$ on $`[-L,L]^t`$ as $`L\to\infty`$. Indeed the average of a character tends to the indicator that its frequency vanishes. Apply Hölder across the $k$ blocks. Within one block the average of $`\prod_j\cos^k(u^\top v_{ij})`$ tends to $`c_k^t`$, since each cosine power has constant coefficient $`c_k`$ and independence of the basis vectors precludes other zero-frequency contributions. Evenness removes absolute values. The $k$ roots multiply to the claimed bound.

Suppose now $`r\to\infty`$ and $`\log\Delta_X+\log\Delta_Y=o(r)`$. Fix $k$ and choose

```math
 t=\left\lfloor\frac{b}{1+\log_2(1/c_k)}\right\rfloor .
```

Then $t$ grows linearly in $r$, and $`2^{t-b}\le c_k^t`$. Taking the $`(t+1)`$-st root in (2) gives $`\limsup p\le c_k`$. Let $k$ tend to infinity through even integers. Since $`c_k\to0`$, we obtain $`p=o(1)`$.

The same conclusion holds with $`D(X\Vert U)+D(Y\Vert U)=o(r)`$. For each side of deficit $d$ trim where the log density relative to uniform exceeds $`\sqrt{r(d+1)}`$. The removed mass is at most $`(d+1)/\sqrt{r(d+1)}=o(1)`$ because the negative part of log density has expectation at most $`1/e`$. Normalize each side separately, preserving independence. The resulting log density caps are $`o(r)`$, as required. This proof gives a uniform conclusion along any such sequence of matrices and shifts.

## Passage from pairwise mixtures

If (1) fails at fixed positive overlap, pass to a subsequence with $`\log M=o(m)`$. Use the parent [equations (2)–(4)](j20-mix-level.md#a-common-label-and-two-copies). To specify the reduction, let $Q$ denote the mixture, set $`\rho=1-\mathrm{TV}(P,Q)`$, normalize $`\min(P,Q)`$ and keep the posterior label of $Q$. Take two independent retained words given that one common label. Reveal their agreement mask and call the agreeing and disagreeing sets $`A,F`$. For each label and mask replace the conditional first word law by the product of its own two marginals on $`A,F`$.

* The mean divergence of the mask from uniform given the label plus the mean divergence of this conditional product from uniform is at most $`2\log M+2(D(P\Vert U)+\log2)/\rho=o(m)`$. This follows by doubling the retained entropy budget and using the bijection between two words and the mask together with the first word.
* For the conditional products, the average chance that the two statistics still agree is at least $`\rho^2`$. Both retained words were on the same level. The retained law costs at most $`\log(1/\rho)`$ divergence against the original labeled law, and the reference component on two copies factors across the two mask sets given the mask. Thus the average divergence to the conditional products is at most $`2\log(1/\rho)`$. Apply binary data processing and Jensen. This also covers limits on all positive masks.

On a fair mask the [selection argument](j20-synth-cutrank.md#from-one-cut-to-random-cuts) of `2edb66433` holds over the reals. In a fixed disjoint invertible minor of size $m$, keep its rows in $A$. Except with probability $`e^{-m/18}`$ there are at least $`m/3`$ such rows. Choose the corresponding number of pivot columns before testing their mask bits. They are disjoint from the original row set, so except with additional probability at most $`e^{-m/54}`$ at least a third of these pivot columns belong to $F$. They remain independent on the selected rows. Hence $`\mathrm{rank}_{\mathbb R} W_{A,F}\ge m/9`$ except with exponentially small fair probability. The divergence bound implies exceptional probability $`o(1)`$ under actual masks.

For each good mask select an invertible square submatrix $B$ of that cut with size $`r\ge m/9`$. Freeze the remaining coordinates on each side of the conditional product. The two remaining vectors are independent, and their expected total deficit is $`o(m)`$ by the chain rule. The difference in statistics divided by two before freezing is $`x_A^\top W_{A,F} x_F+h_F^\top x_F`$. After freezing, the equality event takes exactly the form of (2). Discard a set of histories and exterior values of probability $`o(1)`$ so the remaining conditional deficits are uniformly $`o(m)`$ by Markov. The bilinear estimate forces the average probability to tend to zero. This contradicts the lower bound $`\rho^2`$.

## Why the arithmetic distinction matters

[Gowers and Karam, Proposition 2.3, preprint v1](https://arxiv.org/pdf/2209.04932v1#page=10) bound character bias of bilinear forms under product inputs with prime-dependent constants. The [fixed-prime transfer](j20-synth-cutrank.md) uses a disjoint minor of growing rank modulo one fixed prime. Choosing a new prime to preserve rank at each size need not preserve the constants. The argument here instead makes many equations with one common input, generating disjoint spanning sets for the real point-mass theorem. Unlike the [stable-rank band test](j20-mix-band.md) at `34f0bd078`, [checked](j20-check-band.md) at `72023807a`, (1) uses exact equality. No analogous statement for a band measured only by ordinary rank is claimed.

For $r$ divisible by four put $`P_0=r!`$, $`H=P_0^2+1`$, and $`B=H\mathbf1\mathbf1^\top+P_0 I_r`$. The primitive integer matrix has rational rank $r$, yet for every fixed prime its reduction eventually has rank one. Its stable rank is $`1+(r-1)P_0^2/(P_0+rH)^2\to1`$. The symmetric off-diagonal embedding for $`T=x^\top By`$ doubles this stable rank and has induced matching size one. The zero level contains all words with both sums zero and $`x^\top y=0`$. There are $`\binom{r}{r/2}\binom{r/2}{r/4}^2\ge 4^r/(r+1)^3`$ such words. Thus the uniform zero level satisfies (1). The example separates the direct matrix tests on this statistic. Its separated coefficient scales may allow a different description of that particular level. The proof of (1) needs no such description.

## Verification

The archive search used disjoint bases and Littlewood–Offord bounds. The direct source for the concentration step is Theorem 1.11 above, also applied in [Kwan and Sauermann, Theorem 3.3 and Corollary 3.4](https://mkwn.github.io/RQLOP.pdf#page=11). The two-source construction and transfer to the replica mask are separate steps.

[Lean](j20-mix-minor.lean) verifies the weighted power Jensen step, subtraction of the common row shift, and summation of the first-failure bounds. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound` for all three lemmas. The rank and concentration arguments, entropy transfer and limits are handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-minor.py`. The [exact checks](j20-mix-minor.py) include primitive dense matrices with coefficients up to 1,433 bits, 232 nonzero first-step directions, 72 anchor identities with nonlinear shifts and 196 joint output atoms for two equations. Three examples attain the even-block point bound exactly.
