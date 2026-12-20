# Covariance suffices for vanishing report error after support repair

**COINS · i20-coins-regular · 20 December 2026.** The [exact block count test](i20-coins-regular-counts.md) at `b5534ee2b` uses one-sided log moment inequalities. Keeping just the covariance inequalities gives exactly the operational likelihood test with valid auxiliary support. For observation rows with equal or disjoint supports this gives a characterization of **all** operational rates, by the [support repair](i20-coins-regular-audit.md) at `25fd12e7e`. This includes all strictly positive observation channels. Also, when all target cells are positive, support is automatic for every observation channel.

Thus two issues suffice for the general exact-block question. The first is enforcing support on the hypothetical decoder. The second is replacing the quadratic count bounds by bounds in all exponential directions, possibly choosing new witnesses. This note does not prove those replacements in general.

## Three equivalent tests

In [the finite conversion experiment](i20-coins-conversion.md) at `e42652db9`, Alice has an input word $X$, Bob alone observes $Y$ through the finite product channel $A$, and the report $Z$ should simulate the product of $B$ before any questions. Operational coding uses a single fixed-length message, an independent shared seed, and independent private coins. Accuracy is worst-input TV on the report after averaging the observation and coins. Write $`R,S`$ for the message and seed rates in bits.

In each of the following tests the auxiliary $U$ is drawn given $X$ before observing $Y$, the decoder draws $Z$ given $`U,Y`$, and **support is exact**. Thus $`B_{X_i}(Z_i)\gt0`$ on every supported realization. Kernels may depend on the prior in tests 2 and 3. They are finite at each length.

**Test 1.** The operational [likelihood tests (2)–(3)](i20-coins-conversion.md#a-finite-test-charging-both-resources) have witnesses at these rates with exact support. This requires maximum row error tending to zero in those tests. It still allows decoding errors in the resulting paid protocol.

**Test 2.** For each fixed $`\pi`$ and $`X\sim\pi^{\otimes n}`$ there is a sequence with mean row TV tending to zero and

```math
I(X;U\mid Y)\le nR+o(n),\qquad I(X;U\mid Y)+n h_B(\pi)-H(Z\mid X,U)\le n(R+S)+o(n), \qquad (1)
```

where $`h_B(\pi)=\sum_x\pi_x H(B_x)`$. The sequence may use a subsequence of lengths tending to infinity.

**Test 3.** Use [conditions (1) and (2) of the count theorem](i20-coins-regular-counts.md#model-and-criterion) with the same quantifiers there. Replace condition (3) by

```math
\boxed{\ \mathbb E\,\mathrm{Cov}(C\mid X,U)\preceq (1+\epsilon)n\Sigma_\pi.\ } \qquad (2)
```

Here $`C_{xz}`$ counts occurrences of the state and report pair $`(x,z)`$. Use supported cells only, omitting one reference cell in each active row. The matrix $`\Sigma_\pi`$ has independent row blocks $`\pi_x(\mathrm{diag}(B_x)-B_x B_x^\top)`$ in these coordinates. In full, for each prior $`\pi`$ (possibly with zero cells) and $`\epsilon\gt0`$, at arbitrarily large $n$ use independent inputs with prior $`\pi`$, the two information inequalities (1) with slack $`n\epsilon`$, the mean bounds $`|\mathbb E C_{xz}/n-\pi_x B_x(z)|\le\epsilon`$ and (2).

**Theorem.** These three tests are equivalent. Order in (2) means positive semidefinite order. It is precisely the second derivative test at zero in all directions of the [exact log moment condition](i20-coins-regular-counts.md#model-and-criterion). Test 3 itself has no TV hypothesis.

### From 1 to 2

Use the witnesses of test 1 at the independent prior. Their full report marginals have vanishing mean row TV, and the two untruncated likelihood tests pass together with probability tending to one. For clarity let $`P_x(u)`$ be the auxiliary kernel, $`Q_y(u)`$ its proposal, $`D_{xu}(z)`$ the output kernel averaged over observations and $`B_x^n(z)`$ the word target. The first log ratio $`\log_2(P_X(U)/Q_Y(U))`$ is at most the message budget, and its sum with the second $`\log_2(D_{XU}(Z)/B_X^n(Z))`$ is at most the joint budget on the passing event.

Replace the proposal by the true conditional law of $U$ given $Y$ and the word target by the true law of $Z$ given $X$. Except on probability at most $`2\cdot2^{-\sqrt n}`$, each resulting information density increases by at most $`\sqrt n`$, by summing the reference-to-actual probability ratio. The expectations of the resulting densities are the two information terms $`I(X;U\mid Y),I(Z;U\mid X)`$. On the exceptional set including test failures, bound them above by $`-\log_2 P(X\mid Y)`$ and $`-\log_2 P(Z\mid X)`$ respectively by Bayes. Each such upper bound contributes at most $`q n\log_2 d+h_2(q)`$ on an event of probability $q$, with $d$ the respective single-letter alphabet size. Indeed factor out the conditional probability of the event and use the entropy bound on the conditional distribution there. Finally entropy continuity gives $`H(Z\mid X)=nh_B(\pi)+o(n)`$. This proves (1).

## From 2 to 3. Controlling rare large deviations by sampling

Under the mean TV hypothesis the actual pair $`(X,Z)`$ is within $`\eta_n\to0`$ in TV of its ideal law. One cannot conclude covariance control directly, since a count can be of order $n$. Fix the prior $`\pi`$. We first construct an observable correction estimate. In the reduced coordinates put

```math
D=C-\big(N_x(X) B_x\big)_x=\sum_i d_i,
```

where $`N_x(X)`$ is the number of state letters $x$ and $`d_i`$ has the corresponding centered report indicator in the input row and zero elsewhere. Sample positions independently with probability $`\theta\in(0,1)`$. Include the sample and its state letters in an enlarged auxiliary $`U'`$. The original decoder ignores this sample to generate $Z$. It can then compute

```math
W=\theta^{-1}\sum_{i\ {\rm sampled}} d_i,\qquad G=\mathrm{round}(W)\,\mathbf1_{\{\|W\|\gt L\sqrt n\}},\qquad F=D-G .
```

Rounding is componentwise to an integer. The randomness of the sample is independent of the original input and all other randomness. Revealing the sample and letters increases the first information by at most $`n\theta\log_2|\mathcal X|`$, and leaves $`H(Z\mid X,U')=H(Z\mid X,U)`$.

For any $`\gamma\gt0`$, at fixed $`\theta`$, choose $L$ sufficiently large and then $n$ sufficiently large along the sequence. We obtain

```math
\mathbb E\,\mathrm{Cov}(C-G\mid X,U')\preceq\mathbb E FF^\top \preceq n(\Sigma_\pi+\gamma\,\mathrm{Id}). \qquad (3)
```

For the first inequality note that the centering of $D$ is fixed given $X$. Under the ideal law $`\mathbb E DD^\top=n\Sigma_\pi`$ and $`\mathbb E\|W\|^4=O_\theta(n^2)`$. The fourth moment bound follows by expanding fourth powers of sums of independent bounded centered variables, where only paired indices or a single repeated index survive. There are only finitely many coordinates. Thus $`\mathbb E\|G\|^2\le O_\theta(n/L^2)+O(1)`$ under the ideal law. Cauchy-Schwarz on the mixed terms bounds the excess second moment of $F$ in every unit direction by an arbitrarily small multiple of $n$.

For transfer to the actual law, at each fixed pair $`X,Z`$ the sample estimate has mean $D$ and $`\mathbb E[\|D-W\|^2\mid X,Z]=O(n/\theta)`$ by independence of sample indicators. The norm of $`W-G`$ is bounded by $`L\sqrt n+O(1)`$. Hence the conditional second moment of $F$ is at most $`O_{\theta,L}(n)`$ **uniformly**, including at extreme counts. Changing the pair law costs at most $`O_{\theta,L}(n)\eta_n`$ in each directional second moment, proving (3). The mean of $F$ is $`O(\sqrt n)`$ for fixed parameters. These estimates require no quantitative speed of TV convergence.

### Pooling corrections before applying them

The estimate $G$ can be too large to subtract using a small reserve within a single block. Use a common reserve across many blocks instead. Fix $`0\lt\rho\lt1/10`$ and take $`\theta\le\rho`$. On the reduced space $`\Sigma_\pi`$ is positive definite if the dimension is nonzero. Take $`\gamma`$ in (3) so that $`\gamma\,\mathrm{Id}\preceq(\rho/2)\Sigma_\pi`$. In dimension zero there is nothing to correct.

Select $n$ large and use the construction in [Building the exact auxiliary](i20-coins-regular-counts.md#building-the-exact-auxiliary) with the following changes. Use just this prior and the prototypes $`j=(X,U')`$ of the enlarged witness, with weights $`p_j`$. For each active row choose $`l_x=\lceil(1+\rho)n\pi_x\rceil\le(1+2\rho)n\pi_x`$. The quota will have $`m l_x`$ positions of that state. Use $`m=\lfloor N/((1+4\rho)n)\rfloor`$ as the number of core blocks in a long word of length $N$. The prototype multiplicities are $`m_j=mp_j+O(1)`$, summing to $m$.

For i.i.d. inputs of law $`\pi`$ at length $N$, on types in a fixed small neighborhood of $`\pi`$ all quotas fit. Include the type and a joint uniform choice of permutation and ordered auxiliary list compatible with the prototype multiplicities, with reserve and outside states in sorted order. On all other types send the input in the auxiliary and return a fresh target word. These types have vanishing probability. In the main case run the independent core decoders and make the following reserve assignment.

Let $`\mu=(l_xB_x)_x`$ and $`a_m=\sum_jm_j\mathbb E[C-G\mid j]`$ in reduced coordinates. Assign the reserve counts

```math
\mathrm{round}(m\mu-a_m)-\sum_{b=1}^m G_b, \qquad (4)
```

using the observable estimate on each core block $b$. The reference cells complete the fixed row totals. Use any allowed assignment if (4) fails. Generate independent target reports outside the quota.

Given the long input and auxiliary, the expected proposed reserve count before the feasibility check is $`m\mu-\sum_jm_j\mathbb E[C\mid j]+O(1)`$. This holds also on the reference cells with their row sums restored. Each active allowed entry is positive and linear in $m$ for large $m$, since the original mean counts are within $`n\eta_n`$ of $`n\pi_x B_x(z)`$. We chose $n$ sufficiently large at fixed $`\rho,\pi`$. The corrections are independent across blocks and bounded at fixed $n$. The probability of infeasibility is exponentially small in $m$ by Hoeffding in the finitely many cells. Thus clipping changes means by $`o(1)`$ and covariances by $`o(1)`$ even before normalization, by the linear bound in $m$ on all proposed counts. All actual reports satisfy exact support.

The quota counts have mean $`m\mu+O(1)`$ and conditional covariance at most

```math
m n(1+\rho/2)\Sigma_\pi+O(1)\,\mathrm{Id}
```

by (3), independence and rounding of the prototype multiplicities. This is bounded by the quota target covariance, for large $m$, by the choice of $`l_x`$. Add the outside covariance. The counts are conditionally independent between the quota and outside given input and auxiliary. On atypical types the target is generated directly. Averaging gives (2) at length $N$ and the required mean bounds with vanishing errors.

For (1) at length $N$ use [the conditional type entropy calculation](i20-coins-regular-counts.md#paying-for-both-resources) without its rare exact correction branch. It uses only the assignment of the input and auxiliary prototypes and the independent **core** output entropy given them. In particular the reserve here may depend on the core. The first information increases by at most $`mn\theta\log_2|\mathcal X|`$ due to the extra sample field in the witness. The noncore fraction is at most $`4\rho+o(1)`$, atypical types cost $`o(N)`$, and the type itself costs $`O(\log N)`$. Explicitly, on typical types the first charge is at most

```math
N h_A(t)-mn h_A(\pi)+m I(X;U'\mid Y)+o(N)
```

with $`h_A(t)`$ the single-site conditional input entropy at type $t$. The conditional output entropy is at least $`m H(Z\mid X,U')-o(N)`$. Take the type neighborhood small enough that $`h_A(t)\le h_A(\pi)+\rho`$. Combining with (1) of the original witness gives normalized losses $`O(\rho)+o(1)`$ by first choosing $n$ sufficiently large, then taking $`N\to\infty`$. As $`\rho`$ is arbitrary this proves test 3.

## From 3 to 1. Central counts and likelihood charges

For each prior choose a length $n$ satisfying test 3 with sufficiently small slack compared with a fixed $`0\lt\rho\lt1/10`$. As in [the count theorem](i20-coins-regular-counts.md#building-the-exact-auxiliary) take the same integers $`l_x`$ and $m$, using the original prototypes $`j=(X,U)`$. Require $`\epsilon\lt\rho/2`$ and $`\epsilon\lt\rho\pi_x B_x(z)`$ on active positive cells. Then the mean reserve counts are strictly positive, and the difference between target covariance at lengths $`l_x`$ and average prototype covariance is positive definite in reduced coordinates. A zero-dimensional count vector needs no smoothing.

The [central count argument](i20-coins-regular-counts.md#the-count-repair) applies directly. Use the discretized compactly truncated normal reserve there with density bounded by $`1+\rho/2`$ times the missing Gaussian density. There is **no** exact probability correction branch. On every fixed bounded region in units of $`\sqrt m`$ around the target mean, the actual count probabilities are bounded above by $`1+\rho`$ times target probabilities for all sufficiently large $m$, by subsequence compactness and the central argument. The actual scaled counts are tight by the bounded reserve displacement and the core second moment bound. Take the region large enough that at most $`\rho`$ actual mass lies outside. Summing positive excess shows count TV at most $`2\rho`$. No tail ratio bound is used.

Choose a finite cover of the prior simplex by the neighborhoods used in that construction, shrinking them also to ensure $`H(t)\le H(\pi)+\rho`$ and $`h_B(t)\le h_B(\pi)+\rho`$. For each actual input type choose a member, use the same uniform compatible arrangement, independent original core decoding, Gaussian reserve, and fresh target reports outside. Undo the permutation. Count TV controls maximum row TV because of uniformity on each joint count class, and outside counts convolve independently. Support is exact for every input.

### The likelihood bounds for long words

It would be insufficient to repeat these approximate witnesses an unbounded number of times and add the row errors. We verify the two finite likelihood bounds directly at length $N$. Write $W$ now for the long auxiliary consisting of the type, permutation and ordered list. All fixed-length witness quantities use the selected prior $`\pi`$.

The proposal given the long observation guesses a type uniformly and draws a uniform permutation. Apply that permutation to the observation. For the core blocks propose auxiliary letters independently from the fixed witness's posterior $`P(U\mid Y)`$ on each observed block. Use arbitrary probabilities on null observations. This is a proposal using only the actual observation. It need not satisfy the composition constraints itself.

Let $`T_{N,t}`$ be the input type class and let $`M_m=m!/\prod_j m_j!`$. There are

```math
M_m\,N!/|T_{N,t}|
```

compatible pairs of permutation and list for every input of type $t$. Indeed order the prototypes, then match the given original positions to the resulting required state letters in the core, reserve and outside, respecting the state. The permutation and list recover this ordering given the input, so it is counted just once. Thus the first log ratio on the sampled arrangement is

```math
\log_2|T_{N,t}|-\log_2 M_m-\sum_{b=1}^m\log_2 P(U_b\mid Y_b)+O(\log N).
```

Each actual conditional observation has independent blocks given the arrangement and input. The posterior on each sampled pair is positive on its observation support. There are finitely many prototype laws and the empirical frequencies differ by $`O(1/m)`$ from their weights. The last sum with its minus sign is $`mH(U\mid Y)+o(N)`$ with probability tending to one, for instance by bounded variance per block. Similarly $`\log_2 M_m=mH(X,U)+o(N)`$ by the type bound. Consequently the first ratio is at most

```math
N H(t)-mn H(\pi)+m I(X;U\mid Y)+o(N). \qquad (5)
```

Here $`U-X-Y`$ and the witness input is i.i.d. In particular the permutation has been paid for.

For the second test, the conditional probability of a realized report word given the full input and $W$, **averaged over observations**, is at most the product of the core conditional report probabilities given their prototypes. Its negative log is thus at least $`mH(Z\mid X,U)-o(N)`$ with probability tending to one, again by independence and fixed finite supports. The target negative log is $`N h_B(t)+o(N)`$ with probability tending to one under the actual induced reports. Indeed the quota counts differ from their target means by $`O_{\Pr}(\sqrt m)`$ and the independent outside counts fluctuate by $`O_{\Pr}(\sqrt N)`$. The negative log is linear in these counts with finite coefficients since support is exact. The second log ratio is therefore at most

```math
N h_B(t)-mH(Z\mid X,U)+o(N). \qquad (6)
```

All probability statements are uniform over inputs by the finite cover and the fixed compositions. They concern both inequalities on the same run, by the union bound.

For clarity choose deterministic upper bounds $`d_1,d_2`$ by rounding up (5) and (6) with sufficient sublinear slack. The bounds may depend on the type. The leading term of (5) can be taken nonnegative because $`H(t)\ge (mn/N)H(\pi)`$ by concavity and the quota inequalities. By (1) with tolerance, $`d_1\le NR+O(\rho N)+o(N)`$ and $`d_1+d_2\le N(R+S)+O(\rho N)+o(N)`$. With $`s=\lceil NS\rceil`$ shared bits, allocate $`a=(d_2-s)_+`$ message bits to the second test. Use the maximum over types of $`d_1+a`$ as the message budget. This respects both likelihood inequalities with probability tending to one. Since the full report law has maximum row TV at most $`2\rho`$, the retained overlap is at least $`1-2\rho-o(1)`$. Take successively smaller $`\rho`$ on sufficiently long ranges to prove test 1.

## What the comparison decides

The support-valid likelihood region lies between the closed exact-block region and the general operational region. The first inclusion now amounts exactly to relaxing the exponential bounds to quadratic ones in the count test. Equality of the second inclusion follows for any setting admitting support repair, including [equal or disjoint observation supports](i20-coins-regular-audit.md). At arbitrary observation channels, the additional support requirement is on the auxiliary **before** likelihood truncation. It does not prescribe the joint observation and report law. The covariance theorem alone supplies no general support repair.

[Python](i20-coins-regular-covariance.py) checks sampled corrections including rare outliers, pooled clipping, and the compatible assignment and posterior likelihood calculation. [Lean](i20-coins-regular-covariance.lean) checks `CountVariance.square`, `reserve` and `allocate` using `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and coding proofs are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-covariance.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-covariance.lean)
```
