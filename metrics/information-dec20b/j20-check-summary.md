# Entropy of sparse corrections and exact projection of a summary

CHECK · `j20-check-summary` · family 442 · 20 December 2026 · start `20b7e8592`

**Confirmed** [DEPEND](j20-depend-quadratic.md) at `a1ee24476`, (1)–(4). For fixed $`d\ge3`$, take the positive law $`\log P=B+g(Y)`$ on $n$ bits with polynomial degrees $`\deg B\le d`$ and $`\deg Y_j\le d-1`$. Assume linear total mean absolute singleton log odds under $P$, linear upper bound on the sum of squared degree-$d$ coefficients of $B$ and linearly many disjoint $d$-sets with magnitudes bounded below by a fixed positive constant. At fixed positive whole-word overlap with a mixture of $K$ visible laws of log degree below $d$,

```math
\log K+H_P(Y)=\Omega(n).
```

Only the label is hidden. Strengths and cross interactions are unrestricted. Component limits follow by approximating at half the prescribed overlap. Logs are natural. Before reading I knew the title and ticket and had checked [energy](j20-check-energy.md), [affine tilts](j20-check-tilt.md) and [product phases](../information-dec20/i20-check-order.md). I froze sparse adaptive changes, tiny fibers, simultaneous frequencies and surviving energy. This review uses a change of measure for the correction itself and an exact finite projection. It excludes fitted selectors.

## A second phase test with an information charge

Use the hypotheses of (4), with $`h=d-1`$, $N$ blocks, diagonal frequencies $`a_i`$ and squared crossing norm $`o(N)`$. Write $`\lambda(t)=2-2\cos t`$. At least $`\gamma N`$ frequencies have $`\lambda(a_i)\ge\eta\gt0`$. Each term outside the diagonal and crossing tensor misses a color.

Difference the first $h$ strings by successively moving each average inside, applying Cauchy–Schwarz to the outer average and expanding the inner square. This raises the initial modulus to power $`2^h`$. Earlier duplicated strings stay in the outer average in subsequent steps. Each term missing a differenced string vanishes. A surviving nuisance term is independent of the last string and disappears on taking modulus after integrating that string. The coefficients of the last bits are

```math
\theta_i(X)=a_i\chi_i(X)+R_i(X),\qquad \chi_i(X)=\prod_{j=1}^h X_i^j .
```

Here $X$ consists of independent fair bit differences and $`R_i`$ contracts the error tensor against the first $h$ difference strings. Integrating each final bit contributes absolute cosine at half the coefficient, at most $`e^{-\lambda(\theta_i)/8}`$. Under the original product law $L$ of $X$, orthogonality of the distinct centered monomials gives $`\mathbb E_L\sum_i R_i^2=2^{-h}\sum E_{i_1\ldots i_d}^2=o(N)`$.

If the initial modulus is $`e^{-o(N)}`$, tilt $L$ by $`e^{-V}`$ with $`V=\sum_i\lambda(\theta_i)/8`$, obtaining $`L'`$. Then

```math
D(L'\Vert L)+\mathbb E_{L'}V=-\log\mathbb E_L e^{-V}=o(N).
```

Couple $`X'\sim L'`$ and $`X\sim L`$ successively by maximal coupling of the next tilted conditional to the ordinary one-coordinate law. The chain rule, Pinsker and Cauchy give expected Hamming distance at most $`\sqrt{hN D(L'\Vert L)/2}=o(N)`$, as in [Polyanskiy and Wu v2, Lemma 10 (69)](https://arxiv.org/pdf/1504.04419v2#page=14). Write $`Z=X'-X`$. With $p$ the mean fraction of changed coordinates, subadditivity and concavity give

```math
I(X;Z)\le H(Z)\le hN(h_2(p)+p\log4)=o(N),
```

where $`h_2`$ is binary entropy in nats.

For any fixed $z$ set $`D_i^z(X)=a_i\chi_i(X)+R_i(X+z)-R_i(X)`$. The difference has degree at most $`h-1`$. At indices untouched by $Z$ the score is $`\theta_i(X')-R_i(X)`$. The squared chord triangle bound and a cost of four at each changed index give

```math
\mathbb E\sum_i\lambda(D_i^Z(X))\le16\mathbb E_{L'}V+2\mathbb E_L\sum_i R_i^2+4hNp=o(N).
```

In particular the crossing energy estimate is used only at the unmodified product marginal.

Take $`w(t)=1-3\lambda(t)/16`$, the characteristic function of the difference of two independent Bernoulli variables of parameter one quarter. Then $`1/4\le w\le1`$ and $`-\log w\le3\lambda/4`$. Put $`W(X,z)=\prod_i w(D_i^z(X))`$. At a fixed $z$, represent this product with independent auxiliary differences and repeat the $h$ Cauchy–Schwarz steps on $X$. Each lower term omits a string. After auxiliary integration only independent diagonal factors remain, so

```math
(\mathbb E_L W(X,z))^{2^h}\le\prod_i\mathbb E w\left(a_i\prod_j(X_i^{j,0}-X_i^{j,1})\right)\le (1-3\eta 2^{-h}/16)^{\gamma N}.
```

The entries indexed by zero and one are independent copies. The absolute difference equals one with probability one half. The bound applies to every $z$ without any sparsity restriction.

Thus under the product of the actual marginals of $`X,Z`$ the expectation of $W$ is at most $`e^{-cN}`$ for a fixed $`c\gt0`$. Under their joint law the divergence inequality against that product tilted by $W$ gives

```math
cN\le I(X;Z)+\mathbb E[-\log W(X,Z)]=o(N).
```

This contradiction proves (4). It handles arbitrary dependence of the changes on the input. The constant along any sequence depends only on the fixed diagonal guarantees and order once the normalized squared error tends to zero.

## Which conditional law reaches the phase test

Assume the conclusion fails along a sequence with $`\log K+H_P(Y)=o(n)`$. By the squared bound discard large matched coefficients above a fixed cutoff while retaining a linear number $r$ of blocks. With $`g_m`$ the expected conditional entropy per free block under $P$ for a uniform free subset of size $m$, the expected conditional total correlation per block equals $`(m-1)(g_m-g_{m-1})`$ by removing a uniform member first. The increments sum to at most $`d\log2`$. Harmonic averaging on the middle third of the logarithmic interval from $`1+\log K+H_P(Y)`$ to $r$ gives a scale with vanishing per-block correlation and both endpoint ratios diverging. Each crossing top term needs two specified free blocks and has survival probability at most $`m(m-1)/(r(r-1))`$. Thus expected surviving squared energy is $`o(m)`$. Pinning any involved bit reduces degree.

Take pin values under the normalized common part $M$ of $P$ and the proposal $Q$, of overlap $a$. With stars denoting conditional laws and $`U_*`$ the product of true conditional block marginals, we obtain simultaneously on some section

```math
D(P_*\Vert U_*)+D(M_*\Vert U_*)+D(M_*\Vert Q_*)+H_{P_*}(Y)=o(m).
```

Indeed the first and last expected costs are bounded by true averages divided by $a$. For the middle product term give the true sample a flag selecting $M$ with probability $a$ overall. Conditional on pins the average divergence to the fixed product increases by at most the flag entropy. For the proposal use $`D(M\Vert Q)\le\log(1/a)`$ and the chain rule. The mask marginal stays uniform. Include the energy cost and the true mean absolute free logits, the latter of expected order at most $m$ by domination. Markov on these nonnegative budgets suffices.

On a positive fraction of blocks the expected absolute logits are uniformly bounded. A fixed floor follows by iterating the following bound for at most $d$ bits. If a preceding event of probability $p$ involves other bits only and the expected absolute logit is bounded by $L$, at least $`p/2`$ mass on that event has logit magnitude at most $`2L/p`$, giving both extensions probability at least $`p/(2+2e^{2L/p})`$. The divergence pair through $`M_*`$ lower bounds minus twice log affinity between $`U_*`$ and $`Q_*`$. By [the product lemma](../information-dec20/i20-mix-order.md) at `94e8cc516` the sum over floor blocks of one minus hyperbolic secant of half the log contrast is $`o(m)`$, since $`\log K=o(m)`$. Keep a fixed fraction with uniformly vanishing contrasts.

Activate each such block with probability floor divided by its marginal at the observed letter, using independent coins. Under the product reference the activations are independent with constant positive probability and activated letters are uniform. Keep a fixed small linear number $`N=\Theta(m)`$ by mask order and expose the rest. Failure has exponentially small product probability, hence vanishing true probability by binary divergence. The common activation kernel preserves the initial relative entropy. On success the mean true conditional divergence on retained letters to uniform is $`o(N)`$ by the chain rule. Conditioning additionally on $Y$ costs at most the earlier conditional entropy divided by success probability. Choose a supported environment and value $y$ with resulting divergence $`o(N)`$. No pointwise probability floor for this fiber is used.

The law $R$ there is proportional to $`\mathbf1_{\{Y=y\}}\exp B'`$. The polynomial $`B'`$ is restricted and has the logs of the original free block marginals subtracted on retained letters. This changes only internal top coefficients by vanishing amounts. Thus their magnitudes lie in a fixed interval $`[b/2,B_0]`$ and the surviving crossing norm squared is $`o(N)`$. The actual singleton logit bound was used before activation and before conditioning on the summary.

## Exact elimination without a lattice

For every distinct nonzero vector $`s=Y(x)-y`$ in this environment take a separate independent fair bit $`J_s`$. Define

```math
V=\sum_{s\ne0}J_s\frac{\pi s}{\|s\|_2^2}.
```

Then $`\mathbb E\exp(\mathrm i\langle V,Y(x)-y\rangle)=\mathbf1_{\{Y(x)=y\}}`$ exactly. Off the fiber the factor for the actual difference averages opposite signs. This is a finite convex combination with potentially many terms and unrestricted frequencies. No algorithmic cost is claimed.

For uniform $U$ form $`A(z)=\sum_{R(x)\gt0}U(x)^{1-z}R(x)^z`$. Hölder gives modulus at most one on the closed vertical strip from zero to one. On its left boundary, up to a constant phase, insert the exact projection in the uniform average of $`\exp(\mathrm i t B')`$. Every added monomial omits a color, independently of the frequency vector. For $`\pi/(4B_0)\le t\le\pi/(2B_0)`$ the diagonal chord lengths are bounded away from zero, while the scaled crossing energy stays sublinear. Applying (4) before averaging gives exponential decay uniformly on that interval. A failure of uniformity would select a sequence of frequencies violating the same test.

The strip has positive harmonic measure on this fixed boundary interval viewed from its midpoint. Equivalently use the parent's disk map and Fatou on the nonnegative negative log modulus after the submean inequality. Zeros only increase this boundary cost. Hence $`-\log A(1/2)=\Omega(N)`$, contradicting Jensen's bound $`-\log A(1/2)\le D(R\Vert U)/2`$.

## Controls and limits

[Python](j20-check-summary.py) forces all corrected scores to vanish by an adaptive change for two letters with large crossing energy. Independent correction expectations for $`h=2,3,4`$ are respectively $`169/256,841/1024,3721/4096`$. Repeating independent copies costs linear information for this choice, illustrating why the adaptive charge matters. The exact projection is checked on 64 pairs at scales down to $`10^{-240}`$. [Lean](j20-check-summary.lean) checks the finite entropy payment and auxiliary log bound at trust zero with standard axioms. Parent code replayed. The coupling, two phase comparisons, section and analytic argument are hand proofs. This extends the earlier affine summary check at `a583e2cb2` using the section estimates of `0b3f4b620`. No priority or word-dependent selector claim.
