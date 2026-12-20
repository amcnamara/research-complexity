# A probability test on the component rows at the shared words

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Shifted field test](i20-depend-sign-fields.md) at `d0cb848c2`, [weighted translation](i20-depend-sign-groups.md) at `4db1c82a6` checked at `61f97b33f`, [earlier rank test](i20-depend-sign-rank.md) at `a1db2d0e0`. Author derivation with partial checks. Independent review and priority open. No class obligation changes.

## Statement

Use the [sign-drift assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row) on the positive target $P$ on $r$ visible binary triples. Its full conditional rows have floor $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$ everywhere. Mean disagreement of the signs in two independent completions given pins at some fixed positive free probability tends to zero.

Let $`Q=\sum_j w_j Q_j`$ be a mixture of $K$ visible unary and pairwise Gibbs laws on all $`3r`$ bits. Allow arbitrary coefficients and graphs in each component and arbitrary mixing probabilities. The only hidden variable is the label. Use the posterior on the shared mass

```math
a=1-\mathrm{TV}(P,Q),\qquad \mu(x,j)=\frac{\min(P(x),Q(x))}{a}\frac{w_j Q_j(x)}{Q(x)}.
```

Ignore null terms. Suppose $`a\ge a_0\gt 0`$. For a fixed $`\rho\gt 0`$ say that a component row at the word is good if

```math
\min_t Q_j(X_i=t\mid X_{-i}=x_{-i})\ge\rho .
```

There exists $`\delta\gt 0`$ depending only on $s$ with the following property. If a fixed positive fraction of the pairs $`(j,i)`$ under $`\mu_J`$ and a uniform index have

```math
\Pr_\mu(\text{good at }i\mid J=j)\ge 1-\delta, \qquad (1)
```

then **$`\log K=\Omega(r)`$**. The designated sets may depend on the component. This includes the case of a sufficiently high probability of a good row on a random shared word at a random site, by Markov. No bound on a matrix norm, rank or field strength is assumed.

In particular, in any putative subexponential example with positive overlap, for every fixed $`\rho`$ almost all label-site pairs on the shared part must see a row entry below $`\rho`$ with **at least a fixed positive probability**. This is a statement about sampled exteriors. A bound on the minimum over all exteriors would not suffice for this inference.

For limits of positive components read the claim via approximation. At fixed dimension the posteriors on positive shared terms and the corresponding positive-mass rows converge. Use a slightly smaller floor, keep a fixed fraction of the qualifying mass, and allow a factor two in the failure tolerance. We leave that slack below.

## Linear observations with a small exceptional probability

The following fact converts small fields seen with sufficiently high probability to a matrix decomposition. Let $`N=3m`$. A word $U$ consists of $m$ independent binary triples each of whose joint entries is at least $s$. Suppose a word $X$ can be coupled to $U$ with expected bit Hamming distance $`o(N)`$. Let $A$ be a real matrix with $N$ columns and at most $N$ rows. For a vector $b$ and fixed $`H\ge1`$, suppose on **each** row $i$,

```math
\Pr(|(A X+b)_i|\gt H)\le\gamma.
```

For sufficiently small fixed $`\gamma=\gamma(s)\gt 0`$,

```math
A=L+R,\qquad \mathrm{rank}(L)=o(N),\qquad \|R\|_F^2\le C N,\qquad C=64 H^2/s . \qquad (2)
```

All small errors may be uniform over families with a common Hamming bound. The exceptional rows at a sampled word can be different at every word. A direct covariance calculation would fail in the presence of arbitrarily large exceptional values.

### A projection probability bound

For every orthogonal projection $`\Pi`$ of rank $k$ in $`\mathbb R^N`$ and every center $z$,

```math
\Pr(\|\Pi U-z\|^2\le sk/4)\le\sqrt 2\, e^{-sk/768}. \qquad (3)
```

Indeed two independent successes imply $`\|\Pi(U-U')\|^2\le sk`$. The distribution of differences is unchanged on multiplying each disjoint triple by its own independent fair sign. Let $V$ have as its columns the differences, each extended by zeros off its triple, and let $`G=V^\top\Pi V`$. Then $G$ is positive semidefinite with operator norm at most three. Its trace $T$ is a sum of independent terms in $`[0,3]`$ with mean at least $`4sk`$. For one triple and any vector $v$, the variance of its scalar product with $v$ is at least $s$ times the sum over the eight words of squared deviations from their optimal constant, namely $`2s\|v\|^2`$. Taking the difference of two copies doubles this bound. Thus $`\Pr(T\lt 2sk)\le e^{-sk/6}`$ by the multiplicative Chernoff bound after dividing the summands by three.

Condition on $V$ and let $`\xi`$ be the fair signs. Put $`Z=\xi^\top G\xi-T`$. If $I$ is a uniform subset and $J$ its complement, independently of the signs, then $`Z=4\mathbb E_I \xi_I^\top G_{IJ}\xi_J`$. For $`t=1/192`$ and $`B=G_{IJ}`$, Jensen and the inequality $`\cosh x\le e^{x^2/2}`$ give

```math
\mathbb E e^{-tZ}\le\mathbb E_{I,\xi_J}\exp(8t^2\|B\xi_J\|^2) \le \mathbb E_I \det(1-16t^2 B B^\top)^{-1/2} \le \exp(48t^2 T).
```

For the middle step write the first exponential as the Gaussian expectation of $`\exp(4t\,g^\top B\xi_J)`$ and average the remaining signs, then integrate the Gaussian after diagonalization. For the last step the eigenvalues of $`16t^2 B B^\top`$ are below $`1/2`$, so $`-\log(1-u)\le2u`$ applies and $`\|B\|_F^2\le\|G\|_F^2\le3T`$. Markov now bounds the chance of $`\xi^\top G\xi\lt T/2`$ by $`e^{-T/768}`$, with the same bound at equality. Combining the two exceptions and taking the square root proves (3).

### Select rows by principal minors

Let $`\lambda_1\ge\lambda_2\ge\cdots`$ be the eigenvalues of $`A A^\top`$. If $`\sum_{l\ge b_0}\lambda_l\gt C N`$ for some integer $`b_0\ge1`$, then there is a set of $`b_0`$ rows whose Gram matrix is invertible with inverse trace at most $`b_0/C`$. To see this, write $`e_j`$ for the elementary symmetric sums of the eigenvalues, equivalently the sums of the principal minors of size $j$ by expanding $`\det(1+u A A^\top)`$. One has

```math
b_0 e_{b_0} \ge e_{b_0-1}\sum_{l\ge b_0}\lambda_l .
```

Indeed each product of $`b_0-1`$ distinct eigenvalues can be multiplied by the sum of all unused eigenvalues. Among invertible principal minors of size $`b_0`$, weight the inverse trace by the determinant. The sum is at most $`N e_{b_0-1}`$ by the cofactor identity, counting each smaller minor at most $N$ times. Omitted singular minors could only add nonnegative terms to that cofactor sum. The desired selection follows by averaging.

On the selected rows at least half of the eigenvalues are at least $`C/2`$. After removing up to $`b_0/4`$ failures at least $`b_0/4`$ eigenvalues are still that large. This follows by restricting the large-eigenvalue subspace to vectors vanishing on the deleted rows.

### Predict the projected product word

Suppose the tail assumption holds along a sequence with $`b_0`$ at least a fixed positive fraction of $N$. Record $`U-X`$, including the signs of nonzero entries. With probability tending to one this vector is supported on $`o(N)`$ bits and has at most $`\exp(o(N))`$ possible values there by the binomial bound. Record also the failed tests among the selected rows. Except with probability at most $`\sqrt\gamma`$ there are at most $`\sqrt\gamma b_0`$ failures, by Markov. Take $`\sqrt\gamma\lt 1/4`$ and $`h(\sqrt\gamma)\lt s/6144`$, where $h$ is binary entropy in nats. The number of possible failure sets on this event is at most $`\exp(b_0 h(\sqrt\gamma))`$.

For each such record, write $`A'`$ for the surviving selected rows. We know $`A'U`$ within Euclidean error $`H\sqrt{b_0}`$ using the specified difference and the offsets. Invert on the singular directions of squared singular value at least $`C/2`$. This places the product input in a ball on a rank $`k\ge b_0/4`$ projection of squared radius at most

```math
2H^2 b_0/C\le sk/4 .
```

The center and projection may depend on the record. Use (3) separately for each fixed possibility **under the original product law**, then sum the bounds. The resulting probability is at most

```math
\sqrt2\exp\left(o(N)+b_0 h(\sqrt\gamma)-s b_0/3072\right)=o(1),
```

contradicting the lower probability just obtained. Hence for every fixed positive fraction the tail starting there is at most $`C N`$ eventually. Truncating the singular decomposition at the first such cutoff proves (2).

## Finding the section

Suppose $`\log K=o(r)`$ and (1) holds on mass $`\beta\gt 0`$. Take $`\delta=\gamma/8`$. Call those pairs marked. For a uniform set $S$ of $m$ free triples and pins $Z$ on its complement, let

```math
U_Z=\bigotimes_{i\in S} P(X_i\mid Z).
```

Every triple factor has floor $s$. We can choose $`m\to\infty`$ with $`m=o(r)`$, $`\log K=o(m)`$ and

```math
\mathbb E_{S,\mu_{Z,J}} D(\mu_{S\mid Z,J}\Vert U_Z)=o(m). \qquad (4)
```

Indeed, by the [harmonic identity](i20-depend-orientation.md#pin-the-law-shared-by-target-and-proposal) take such a size with target conditional total correlation $`o(m)`$, choosing within an interval of diverging endpoint ratio whose lower endpoint dominates $`1+\log K`$ and upper endpoint is $`o(r)`$. To transfer the bound write $`P=a\mu_X+(1-a)\nu`$ when $`a\lt 1`$. Against $`P_Z U_Z`$ the weighted divergences of the two terms sum to the target divergence plus at most $`\log2`$, the entropy of the mixing bit. Drop the nonnegative second term and the divergence of the pin marginal. The label costs at most $`\log K`$ by the chain rule. For $`a=1`$ the transfer is direct. This proves (4).

Call a pin-label pair regular when its conditional divergence in (4) is $`o(m)`$ with a uniform bound, choosing a slowly vanishing tolerance by Markov. The irregular mass under the averaging law is $`o(1)`$. For regular pairs couple the product $`U_Z`$ to $`\mu_{S\mid Z,J}`$ sequentially. Maximal coupling of each conditional to its product factor gives expected bit distance at most $`3\sqrt{mD/2}=o(m)`$ by Pinsker and the divergence chain rule.

Retain a free row in a regular pair if it is marked and the probability of failure of its floor test under $`\mu_{S\mid Z,J}`$ is at most $`\gamma`$. Conditional component rows at the whole word do not change on pinning. In expectation over the mask, shared word, label and a uniform free row, the initial marked mass is at least $`\beta`$. Loss to the last probability threshold is at most a fraction $`\delta/\gamma`$ of this marked mass by averaging first over pins and using (1). Thus the mean shared fraction of retained **and good** rows is at least $`\beta/2`$ for large $r$. This conclusion still holds if $`\delta`$ is doubled.

We may fix a mask and pins with at least $`\beta/4`$ of that fraction under the conditional shared law. Simultaneously require both $`P_Z/\mu_Z`$ and $`Q_Z/\mu_Z`$ bounded by a sufficiently large constant depending on $`\beta`$. The mean of each ratio is at most one under the pin law of $`\mu`$, so only a small fixed fraction is lost. Also require the mean error of predicting the free signs using these pins to vanish under the conditional target. This excludes only $`o(1)`$ pin mass by [mask refinement](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures) and domination of $`\mu`$ by $`P/a_0`$. Thus all properties can hold together. Write $`P_*,Q_*`$ for the conditional laws. The conditional shared law on word and label is bounded by a fixed constant times

```math
\min(P_*(x),Q_*(x))\Pr_Q(J=j\mid x,Z).
```

All selections are made for the argument. They need not be computed by a sampler.

## From the matrix bound to the contradiction

Work on the fixed section, separately for each component having retained rows. Complete all components by zero coefficients at any missing edges. In the zero-one basis form the rectangular matrix of bit coefficients from the retained triples to all free bits **outside the corresponding triple**, with zero own blocks. For each retained triple its three log odds against $`000`$ of the individual unit letters consist of these rows times the word plus fixed offsets. They are bounded in absolute value by $`H=1+\log(1/\rho)`$ whenever the row is good. Thus (2) applies with $`N=3m`$. The entries within a triple are not needed in this decomposition. The full row score uses a polynomial of degree at most two in the triple bits for the remaining local terms.

Symmetrize the low-rank part on the square of retained triples by averaging with its transpose. This preserves the sum with the similarly symmetrized residual because the original square is symmetric. It increases rank by at most the original rank and does not increase the residual Frobenius norm. Call the resulting own block of the low-rank part $`D_i`$. These blocks are symmetric and equal the negatives of the residual own blocks. Omit from testing rows with any $`|(D_i)_{uv}|\gt C_1`$, for a sufficiently large fixed $`C_1`$. This loses at most $`3 C/C_1^2`$ of all queries in each component by (2), so at least $`\beta/8`$ shared mass remains on retained, good, tested rows. We keep all free columns in the estimates even for rows omitted from testing.

Here are the precise inputs to the [shifted field proof](i20-depend-sign-fields.md#translating-fields-and-their-cutoff-together). For a tested row write the actual letter as $u$ and the component log ratio of $t$ versus $`000`$ at the same exterior as $`a_t`$. Define

```math
b_t=a_t+t^\top D_i u-\tfrac12 t^\top D_i t .
```

The log ratio of $t$ versus $u$ is $`b_t-b_u+(t-u)^\top D_i(t-u)/2`$, and $`b_t`$ is quadratic in the candidate letter. On the retained good event these scores are uniformly bounded by $`H+14 C_1`$. Their common vector can be clipped at any fixed larger level using the low-rank image and the residual with its own blocks zeroed. The residual's total squared entries are bounded by $`3 C m`$ per component and the rank is uniformly $`o(m)`$. Symmetry of the other blocks is unnecessary.

For clarity use the fixed integer box $G$ and notation $`d_g=\sum_t g_t t`$ of the shifted field proof. Its nonnegative weights at a test are sums over retained tested components of their conditional subweights times

```math
\exp\left(-\sum_t g_t b_t+\tfrac12 d_g^\top D_i d_g\right) \psi\big((b_t-t^\top D_i d_g)_t\big),
```

where $`\psi`$ is one on the box of radius $`H+14C_1`$ for the maximum norm, and decreases linearly to zero over one more unit. The root weights are bounded by $`Q_*`$ and retain fixed positive overlap averaged over the query by the shared domination above. The exact move $`000\to t`$ is cancelled by $`g\to g+e_t`$, since the score vector changes by $`(v^\top D_i t)_v`$. The translation by the parity vector changes nothing.

The message estimate in [the field proof](i20-depend-sign-fields.md#why-the-message-is-short-even-with-unrelated-directions) uses only the bounded cutoff, the rank and the second moment of the residual. In particular, pin all but $`n=o(m)`$ free triples with $n$ large compared to the message, then sample slowly many labels from the whole-word posterior. The pins estimate the residual by sampling with mean squared error $`O(C n/m)`$ at a random candidate. A hyperplane record on the low-rank image estimates the clipped scores to mesh $`1/M`$ in $`O((k+1)\log(2mM/(k+1)))`$ nats for rank $`k=o(m)`$ per sampled label, in addition to label cost. Sampling and transmitting the rounded ratio $`Q_*/P_*`$ as there estimates the weight ratios in probability, with total entropy $`o(n)`$ for slowly increasing $M$ and sample count. Eligibility is fixed by the first section, component and candidate, never by its unrevealed letter.

Consequently [the weighted transfer from (3) onward](i20-depend-sign-groups.md#transferring-the-contrast) applies on this section. The original sign predictions already have vanishing mean error and can simply be reused after revealing more pins. The finite translation contradiction proves the claim.

## Stress test and scope

A positive **constant** fraction of good rows can coexist with a very negative natural diagonal completion. For odd $`n=2h+1`$ take independent columns, each uniform on the two middle levels of its count $S$. This is a limit of quadratic penalties $`-M(S-h)(S-h-1)`$ as $`M\to\infty`$. At a sampled word a bit has both outcomes available exactly when the remaining count is $h$, with probability $`(h+1)/n`$. Thus a full triple has a uniform row with probability tending to $`1/8`$ and otherwise has a zero entry. The model is a check on the premise and lacks the target contrast. [Grouped counts](i20-depend-sign-groups.md) handle this particular penalty by a different argument.

The proof does not cover arbitrary mixtures whose components have many nearly excluded conditional letters. A global floor of the mixture does not give (1) on its components.

[Lean](i20-depend-sign-floor.lean) checks the exponential arithmetic, the inverse-trace selection after the cofactor identities and the radius comparison at trust zero under Lean 4.19.0 with standard axioms. [Exact checks](i20-depend-sign-floor.py) test 2,952 principal minors including 1,124 singular cases, 242 selections, 124 cut averages and four two-level floor calculations. Matrix selection, probability comparisons and application of the translated weights remain handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-floor.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-floor.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
