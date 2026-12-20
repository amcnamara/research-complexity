# The interaction spectrum of a contributing component

DEPEND · Family 442 · j20-depend-cycle-law · after the [fixed-rank test](j20-depend-cycle-law-rank.md) `c360f75fd` and the [Gaussian comparison](j20-depend-cycle-law-gauss.md) `f7b2fa7f4`. Author proof with scalar checks. Independent review and priority open.

## Consequence

In the [balanced six-cycle problem](j20-depend-cycle-law.md#test-and-finite-upper-bound) keep any family of requests uniform within type, with the diagonal proportion in a fixed compact interior except with uniformly vanishing probability. Cost is the size of a common private menu of visible quadratic components in closure. Error is worst-case whole-word TV. In the [fixed-rank test](j20-depend-cycle-law-rank.md#consequence-for-the-balanced-six-cycle), **replace the sublinear log determinant assumption on the residual** by uniform integrability of log singular values. Explicitly, with $J$ the residual matrix in the centered four-dimensional visible feature per site, require

```math
 \lim_{M\to\infty}\limsup_{n\to\infty}  \frac1n\sum_{\sigma_j(J)\gt M}\log(1+\sigma_j(J))=0. \qquad (1)
```

Use uniform bounds over labels and positive approximants as before. Keep the arbitrary additional fixed-rank part and the allowance for exact affine reports or conditioning on reports with sublinear entropy from that test. Only a representation on legal, balanced words is needed.

For this class, at subexponential menu size the best error up to $`o(1)`$ remains the worst distance to the convex hull of the $`m+1`$ conditional tilt count laws at $`n=3m`$. Each finite hull fit uses at most those same $`m+1`$ genuine quadratic decoders and pays no extra error. In particular the [rounded half-variance law](j20-depend-cycle-law.md#scope-and-checks) still requires exponentially many components at sufficiently small fixed error. This includes dense interactions of either sign with $`\|J\|_F^2=O(n)`$ and no control on the largest singular value, since $`\log(1+x)/x^2\to0`$. It also includes every fixed positive moment bound $`\sum_j\sigma_j^a=O(n)`$ for $`a\gt 0`$.

The question left open is a tail carrying order $n$ or more log volume that cannot be removed in finitely many directions or treated as a low-information report. The test above is a sufficient condition for the converse, with no claim that large volume supplies a cheaper fit.

## A structural implication

Let $U$ be the six-letter product with probabilities $`p/3`$ on each diagonal letter and $`(1-p)/3`$ on each shift, $p$ in a compact interior. Let $`\phi_i`$ be the two one-hot vectors of a letter after centering each by the uniform triple and choosing orthonormal coordinates on the zero-sum planes. The six vectors affinely span $`\mathbb R^4`$, by connectivity of the bipartite graph, and their reference covariance has a uniform positive lower bound. Let $Q$ be positive on a nonempty fixed fiber of an additive report, zero elsewhere. Here the fiber and report may change with $n$. On this fiber suppose

```math
 H=\log(Q/U)=h+\tfrac12\phi^\top (J+J_*)\phi,\qquad D(Q\Vert U)=o(n).
```

The function $h$ is a sum of site functions including an arbitrary constant, $J$ is symmetric and satisfies (1), and $`J_*`$ is symmetric of bounded rank. The report may include the legal margins and pins. We prove that for a symmetric matrix $`D_0`$ block diagonal by site,

```math
 \log\det(I+|J-D_0|)=o(n), \qquad (2)
```

where one can choose $`D_0`$ anew at each length, and $`|\cdot|`$ applies the absolute value to eigenvalues. Such a matrix changes only site functions. This reduction uses additivity of the report. For the subsequent count theorem the report must also have zero signed cycle contrast.

### Heating the likelihood

On the same fiber define $`Q_t\propto U e^{tH}`$, $`0\le t\le1`$. The derivative of $`D(Q_t\Vert U)`$ is $`t\mathrm{Var}_{Q_t}(H)`$ by finite differentiation. Thus the divergence is always $`o(n)`$, and at some $`t=t_n\to0`$ we have

```math
 \mathrm{Var}_{Q_t}(H)=o(n). \qquad (3)
```

Indeed take $`b\to0`$ sufficiently slowly that $`D(Q\Vert U)=o(nb^2)`$ and average over $`[b,2b]`$. We use the variance of the **original** score.

For this $`Q_t`$ the matrix $`tJ`$ has log volume $`o(n)`$. Split at a fixed $M$, bounding smaller entries by $`\log(1+tM)`$ per direction and using (1) on the rest. Thus it admits the [small-information Gaussian split](j20-depend-cycle-law-gauss.md#a-sufficient-volume-estimate). The remaining $`tJ_*`$ admits that split by the [fixed-rank argument](j20-depend-cycle-law-rank.md#a-low-information-representation), since $`\log(1+\|tJ\|_{\rm op})=o(n)`$ follows from the volume bound and the residual score has modulus at most $`O(n)\|tJ\|_{\rm op}`$. Here and below information is conditional on the fixed fiber law. Combining independent noises costs at most the sum of the information bounds. Thus in a suitable representation of $`Q_t`$ there are observations

```math
 A=M_+\phi+g,\quad V=M_-\phi+z,\quad V'=M_-\phi-z
```

with independent standard Gaussian noises $`g,z`$ independent of the word. Each of $`(A,V)`$ and $`(A,V')`$ carries $`o(n)`$ information. The extra log score above the site terms on the fiber is $`(\|M_+\phi\|^2-\|M_-\phi\|^2)/2`$.

### A random cut and its state

Initially reveal $`A,V`$, then reveal letters in an independent uniform random order. Choose a uniform step from the $n$ steps. Let $P$ be the past positions, $R$ the remaining positions including the next $i$, and $`F=R\setminus\{i\}`$. Thus given $P$ the index $i$ is uniform in $R$. With $`Y_P`$ the partial additive report let

```math
 S=(A,Y_P,M_-\phi_P-V/2).
```

Partial vectors here are extended by zeros when inserted in a full matrix. Use the cut as implicit conditioning data.

1. The future law given the observations and past depends only on $S$. Indeed the remaining report is fixed by $`Y_P`$. Completing squares leaves a site field from $A$ and a weight proportional to $`\exp(-\|M_-\phi_R+M_-\phi_P-V/2\|^2)`$, as in the [Gaussian calculation](j20-depend-cycle-law-gauss.md#gaussian-split).
2. The past given $S$ has expected divergence $`o(n)`$ from its reference product. Indeed $S$ is determined by $`X_R,A,V'`$ since the third coordinate equals $`V'/2-M_-\phi_R`$. Conditioning the past on $`X_R`$ costs at most the original full divergence in this estimate, and the two extra observations cost at most $`I(X;A,V')`$ by the chain rule. The full past and $V$ need not be recoverable.

Let $`C_S`$ be the covariance of $`\phi_P`$ conditional on $S$. In expectation, all but $`o(n)`$ directions have eigenvalues above a fixed $`c\gt 0`$. Couple to an independent-letter reference past, using successive maximal couplings conditional on the state. By Pinsker, the chain rule and Cauchy–Schwarz the expected squared distance of the two feature vectors is $`o(n)`$. Conditional centering only reduces this estimate. In each low eigenvector the reference variance is at least $`4c`$ by choosing $c$ small. The reverse triangle inequality in mean square gives cost at least $c$ per such eigenvector. Let $`\Pi`$ project off these low directions.

### The gradients of the martingale increments

Let $`\pi_s=\Pr(X_i=s\mid S)`$ and use $`\theta_s`$ for the four features of letter $s$. With $`m_s=\mathbb E[\phi_R\mid S,X_i=s]`$ put $`\bar m=\sum_s\pi_s m_s`$. A zero-probability letter can use any fixed value. Two estimates apply in mean over the random step.

* With probability tending to one all $`\pi_s`$ are bounded below by half the reference floor. The sum over steps of expected conditional letter divergences is $`D(Q_t\Vert U)+I(X;A,V)=o(n)`$ by the chain rule.
* The updates of the means on $F$ satisfy
```math
 \mathbb E\sum_s\pi_s\|(m_s-\bar m)_F\|^2=o(1). \qquad (4)
```
  To see this, center each feature at its reference mean. Track the sum of squared conditional means over the unrevealed sites. Its expected increase on observing $i$ equals the expected sum of squared updates on $F$ minus the expected squared prior mean on the removed site, by conditional variance. The last charge sums to $`o(n)`$ by bounded features, Pinsker and the preceding chain rule. The tracked quantity is initially nonnegative and ends at zero. Telescope and divide by $n$.

Put $`B=(J+J_*)_{P,R}`$. Given observations and past, the increment for predicting $H$ on revealing $`X_i=s`$ is exactly

```math
 b_s(S)+\phi_P^\top B(m_s-\bar m). \qquad (5)
```

The past-only terms cancel and the expected difference of the remaining internal terms depends only on the state. This uses the conditional independence in item 1, including when the observations are continuous. Thus, taking squared increments and then conditioning on $S$, (3) implies

```math
 \mathbb E\sum_s\pi_s \|\Pi B(m_s-\bar m)\|^2=o(1).
```

Indeed the conditional second moment over the past dominates the variance given $S$ of the expression (5) at fixed $s$, bounded below by $c$ times the squared norm. The probability $`\pi_s`$ is constant in that expectation. Orthogonality bounds the sum of the increment second moments by the variance of $H$, even with the initial observations.

For a fixed cut and $S$, do this calculation for **every** $`i\in R`$ with the same state and projection. At a good $i$ take four fixed linear combinations of $`m_s-\bar m`$ giving the four coordinate vectors at site $i$. This is possible with bounded coefficients by taking differences from one letter and a right inverse of the four-by-five feature difference matrix. At bad $i$ use four zero vectors. Assemble the columns as a square matrix $T$ on $R$. Then in expectation over cuts and states,

```math
 \mathbb E\|T-I\|_F^2=o(n),\qquad \mathbb E\|\Pi B T\|_F^2=o(n). \qquad (6)
```

For the first estimate use (4) for the off-site parts and charge four per bad site. For the second use the last projected estimate. Both follow by multiplying the uniform-next-site bound by at most $n$. No bound on $`\|B\|_{\rm op}`$ enters (6).

### Small singular values on the cut

Say a matrix is small in measure if for every fixed positive threshold the number of singular values above it is $`o(n)`$, in probability for random matrices. Equivalently it is a sum of a term of rank $`o(n)`$ and a term of operator norm $`o(1)`$ by singular value truncation with a slowly declining threshold. This description also proves stability under addition and multiplication by bounded operators on either side. It applies if the operator norms of the multipliers are merely tight in measure, meaning they become bounded after a term of arbitrarily small relative rank is removed. For the latter fact first fix a tail tolerance, discard those ranks, then take the size limit and send the tolerance to zero.

By (6) and Markov both $`T-I`$ and $`\Pi BT`$ are small in measure. Inverting $T$ only on singular values at least $`1/2`$ gives an inverse of norm at most two with a right-inversion error of rank $`o(n)`$ in probability. Indeed any subspace on which $T$ contracts by at least a factor two has dimension at most $`4\|T-I\|_F^2`$. Thus $`\Pi B`$ is small in measure. Since $`I-\Pi`$ has rank $`o(n)`$ in probability, $B$ is small in measure. Removal of $`J_*`$ costs bounded rank. We conclude that $`J_{P,R}`$ is small in measure over the random cut alone.

### From cuts to site fields

Write $E$ for the coordinate projection onto the past and $`Z=(I+\mathrm i J)^{-1}`$. Then $`\|Z\|_{\rm op}\le1`$, and

```math
 ZE-EZ=\mathrm i Z(EJ-JE)Z.
```

The middle factor on the right has just the two cut blocks up to sign. The left side is therefore small in measure. Its norm is bounded by two, so its squared Frobenius norm divided by $n$ tends to zero in probability and in expectation. Each distinct pair of sites is separated with probability $`(n+1)/(3n)`$ by averaging $`2k(n-k)/(n(n-1))`$ over $`k=0,\ldots,n-1`$. Thus for $C$ obtained by retaining only diagonal site blocks of $Z$,

```math
 \|C-Z\|_F^2=o(n).
```

Taking inverses here needs justification. The real part of $Z$ is $`P_0=(I+J^2)^{-1}`$, positive definite. Each site block $`C_i`$ has real part the corresponding principal block of $`P_0`$, so $`\|C_i^{-1}\|_{\rm op}`$ is at most the reciprocal of the latter block's least eigenvalue, by testing the real part of a quadratic form on unit vectors. For $`a\ge0`$ apply the scalar convex function $`f_a(x)=(-\log x-a)_+`$ in an eigenbasis of the block diagonal part of $`P_0`$. Jensen on each unit vector in this basis, expanded in the eigenbasis of $`P_0`$, gives

```math
 \sum_i(\log\|C_i^{-1}\|_{\rm op}-a)_+  \le\mathrm{tr}\, f_a(P_0)  =\sum_j(\log(1+\sigma_j(J)^2)-a)_+ .
```

Hence log singular values of $`C^{-1}`$ have uniformly integrable positive parts, by (1), the fixed block size and $`x1_{x\gt 2a}\le2(x-a)_+`$ for $`x\ge0`$. The same holds for $`Z^{-1}`$ directly. In particular both inverses are tight in measure. The identity $`Z^{-1}-C^{-1}=Z^{-1}(C-Z)C^{-1}`$ now gives smallness in measure. Taking entrywise imaginary parts preserves it by conjugation and addition.

Set $`D_0=\mathrm{Im}(C^{-1})`$, real symmetric and block diagonal. Then $`J-D_0`$ is small in measure and satisfies (1). Indeed the log tails of $`D_0`$ are controlled blockwise by the preceding inverse bound. For a sum of matrices use $`\sigma_{2j-1}(A+B)\le\sigma_j(A)+\sigma_j(B)`$ in decreasing order by removing the two initial rank $`j-1`$ pieces. This gives uniform integrability for the sum since $`\log(1+2x)\le 2\log(1+x)`$ and we may use the larger singular value at each index. Smallness in measure and uniform integrability together imply (2) by splitting the sum at a small and a large threshold.

## Applying the implication

First perform the [overlap localization](j20-depend-cycle-law-stein.md#mixtures-and-records) on legal balanced words, splitting on typical exact report values as needed. The log score on each retained fiber has precisely the required form, including preliminary pins through the report. Scaling the original residual by $`1-\varepsilon`$ preserves (1). By (2) the **localized** law, at its original temperature, has a representation satisfying the small-volume plus fixed-rank hypotheses. Apply the [information bound](j20-depend-cycle-law-rank.md#a-low-information-representation) and [Gaussian comparison](j20-depend-cycle-law-gauss.md#gaussian-split) on this same fiber with no new interpolation. The reports here have zero signed cycle sum. The [lattice conclusion](j20-depend-cycle-law-affine.md#keeping-the-full-lattice) gives count noise of variance $`np(1-p)/9`$ and the replacement by common tilt columns up to vanishing TV. All vanishing statements apply uniformly to retained sequences by contradiction along subsequences. Projection to counts and taking worst requests gives the converse, and the parent columns attain the claimed accuracy on words.

For the tradeoff, randomizing over the common columns and sending a label before private sampling costs $`\lceil\log_2(m+1)\rceil`$ bits for the upper construction with no extra TV error. Conversely any such private protocol yields a mixture by using its message probabilities as weights. Free precision, sampling and computation in the decoder do not change the converse. For a fixed number of independent arrays product menus multiply the counts and add at most the errors. With the core quadratic model, pinning other outputs restricts the given matrix to a principal submatrix, preserving (1) by singular-value comparison. Thus the [pinned converse](j20-depend-support.md#what-composes) applies at vanishing error even with cross-array interactions.

### Stress cases and significance

* A matrix with positive and negative bounded eigenvalues on a linear number of directions can have linear log volume. It cannot simply be put into the Gaussian split at temperature one a priori. The heat calculation gives the needed reduction from the entropy condition. In particular using only the moment estimate $`\|J\|_F^2=O(n)`$ does not give sublinear log volume by a direct norm comparison.
* Even on one scalar per site the zero-diagonal matrix $`\mathbf1\mathbf1^\top-I`$ has almost all singular values equal to one, while every disjoint cut has rank at most one. Its diagonal modification $`\mathbf1\mathbf1^\top`$ has log volume $`O(\log n)`$. This is why the conclusion is about a representation after changing site terms.
* A growing collection of disjoint hard group counts can have unbounded log tails while costing only sublinear entropy. For instance with $`\sqrt n`$ groups of size $`\sqrt n`$ and penalties of size $`e^n`$ on squared count errors, along square lengths, the count report uses $`O(\sqrt n\log n)`$ nats. Its tilted law is covered by the affine test. Large log tails in a supplied matrix do not refute the convex-hull prediction.
* The [bounded-operator result](j20-depend-cycle-law-gauss.md#why-bounded-operator-norm-suffices-without-assuming-small-volume) controlled the score change under overwriting signs by the operator norm. No such estimate follows here. A matrix with $`\lfloor\sqrt n\rfloor`$ orthonormal eigenvectors of eigenvalue $`n^{1/4}`$ obeys the linear squared-energy budget. Heating plus (6) controls singular-value counts without a uniform bound on any cut norm.

For a primary comparison, [Deb and Mukherjee, v3, Theorem 1.1](https://arxiv.org/pdf/2005.00710v3#page=3) give a Kolmogorov bound for magnetization in the uniqueness regime of their ferromagnetic Ising model, with nonnegative interactions, bounded maximum row sum and largest eigenvalue tending to one. Their error depends on squared Frobenius norm and row discrepancies. Here there is a deficit hypothesis relative to a product at the localized component, letters on an exposed cycle, signed couplings and exact constraints. We bound the necessary lattice smoothing of a nonlinear count, allowing arbitrary center mixtures. We do not get their rate. The Gaussian approximation for the **tilt columns themselves** follows in the fixed-parameter setting from [Takayama, Kuriki and Takemura, Theorem 4](https://arxiv.org/pdf/1510.02269#page=17), as detailed in the [comparison at `c360f75fd`](j20-depend-cycle-law-rank.md#comparisons). That approximation does not handle a high-entropy rival outside the tilt family. The residual-versus-volume implication above supplies the extra converse. Compare also the [earlier matrix coupling](../information-dec20/i20-mix-graph.md#conditioning-and-a-matrix-with-bounded-fourth-moment), which imposed a fourth moment to control a coupled image in mean square.

[Lean](j20-depend-cycle-law-volume.lean) checks the update identity, a contrast estimate and the two noncommutative inverse identities at trust zero with standard axioms. [Python with NumPy](j20-depend-cycle-law-volume.py) gives 360 numerical gradient comparisons at matching states, checks exclusion of 48 singular sections and tests 540 resolvent cuts. The heat, conditional variance, spectral and menu arguments are handwritten. Searches covered spectral entropy, resolvent commutators and magnetization fluctuations. Independent checking and priority remain open. The [single-component reduction](j20-depend-cycle-law-rank.md#what-this-resolves-and-what-remains) is still the test for unrestricted interactions. The present proof would need control of information on heating and of the returned matrix at its original scale for a nonintegrable spectral tail.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-volume.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-volume.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
