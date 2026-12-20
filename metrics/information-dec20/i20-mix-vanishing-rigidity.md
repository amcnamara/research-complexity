# A bounded number of dense components cannot gain linearly in the bias

MIX · i20-mix-vanishing · [Finite fractional moment estimate](i20-mix-vanishing.md) · [Bounded groups](i20-mix-vanishing-groups.md). Handwritten proof. This is a qualitative stability theorem. It includes two arbitrary dense components. The dependence on a growing number of components remains open.

Fix $M$. As $`\rho\downarrow0`$ with $`n\rho^2`$ bounded, every mixture $Q$ of at most $M$ visible pairwise Gibbs laws satisfies, uniformly in the interactions and weights,

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}\le o_M(\rho). \qquad (1)
```

The target $P$ has independent triples uniform within parity and parity mean $`\rho`$. Thus $`\liminf\Delta/\rho>0`$ for $`\Delta=n\log(1+\rho^2)-\log2`$ forces the minimum count to diverge. The [previous lower bound](i20-mix-vanishing.md#the-first-component-transition-for-vanishing-parity-bias) only forces divergence directly when $`\Delta/\rho\to\infty`$. We do not establish the stronger $`O_M(\rho^2)`$ bound.

## Charging information left after a decision tree

Write $U$ for uniform and $R$ for the parity product with bias $`b=2\rho/(1+\rho^2)=\tanh t`$, where $`t=2\mathrm{arctanh}(\rho)`$. Let $`F=Q/U=\sum_{j=1}^M d_j`$, where $`d_j=w_j q_j/U`$ are the weighted densities. Use positive weights, duplicating a component if necessary. Draw $X$ from $R$ and assign $J$ by the proposal posterior $`d_j(X)/F(X)`$. Then

```math
 \mathbb E_R \log F\le8t I_R(X;J). \qquad (2)
```

In fact for any law $V$ the [fractional moment estimate](i20-mix-vanishing.md#a-fractional-moment-converse-with-no-asymptotic-remainder) and the variational entropy inequality give $`\mathbb E_V\log(q_j/U)\le(1+8t)D(V\Vert R)`$. Apply this to the conditional laws given $J$. The posterior log ratio to $`w_j`$ has joint expectation at least $`I_R(X;J)`$.

For any adaptive tree querying at most $l$ whole triples and recording the leaf $Y$, conditioning on a leaf preserves both models on the remaining coordinates. Separate the log density ratio into its leaf and conditional parts. The first expectation is at most $`D(R_Y\Vert U_Y)\le l g(b)`$ by the chain rule, with $g$ the binary divergence to fair at sign mean $b$. Apply (2) on each remainder with its own proposal weights. Thus

```math
 \mathbb E_R\log F\le l g(b)+8t I_R(X;J\mid Y). \qquad (3)
```

It suffices to work along arbitrary sequences with nonnegative gain. Then $`\mathbb E_R 1/F\le1`$ by the exact cost identity. In particular $`\mathbb E_R[1/F-1+\log F]\le8t\log M`$. The integrand is nonnegative with unique zero at one and bounded away from zero outside each neighborhood of one. Hence $`F\to1`$ in $R$-probability and also in $U$-probability. Indeed the second moments of $`R/U`$ under $U$ and of $`U/R`$ under $R$ are respectively $`(1+b^2)^n`$ and $`(1-b^2)^{-n}`$, both bounded. The mean-one identity under $U$ gives $`L^1(U)`$ convergence too.

We prove that the clipped densities $`f_j=\min(d_j,1)`$ are jointly approximable to any fixed $`L^1(U)`$ accuracy by a decision tree of bounded depth, independent of $n$. This will finish the proof.

## A tree making the clipped densities insensitive to each remaining bit

In this section individual bits are signs and probabilities are uniform. For a function $f$ let $`D_i f=(f_{i=+}-f_{i=-})/2`$ and call $`\|D_i f\|_2^2`$ its influence. For $`f=\min(e^p,1)`$ with quadratic $p$, the sign of $`D_i f`$ wherever nonzero agrees with the sign of an affine function of the other bits. Ties can be assigned positive sign.

Here is a dimension-free Fourier approximation fact for such a sign $h$. Assign each bit independently to a random one of $m$ buckets. Multiply the bits by independent fair bucket signs, shared within buckets. For each fixed starting word, $h$ as a function of these signs is a halfspace. Its total influence is at most $`\sqrt m`$, since after orienting coordinates it is monotone and the individual influences are its degree-one coefficients, so use Parseval. Flipping a random bucket thus changes its value with probability at most $`1/\sqrt m`$. With a uniform starting word, the resulting uniform input is independent of the bucket assignment, and flipping the chosen bucket flips each bit independently with probability $`1/m`$. Hence

```math
 \sum_S (1-(1-2/m)^{|S|})\widehat h(S)^2\le 2/\sqrt m .
```

For $`m\ge3`$ the Fourier weight above degree $m$ tends uniformly to zero. If $`\|D_i f\|_2^2\ge\eta`$, its inner product with this sign is $`\mathbb E|D_i f|\ge\eta`$ since $`|D_i f|\le1`$. Take $`m=m(\eta)`$ so the tail norm is at most $`\eta/2`$. Thus the Fourier weight of $f$ on sets containing $i$ of size at most $`m+1`$ is at least $`\eta^2/4`$.

Use the potential $`\sum_{j,S}2^{-|S|}\widehat f_j(S)^2\le M`$. Fixing the triple containing such an $i$ increases the expected potential by at least $`2^{-m-1}\eta^2/4`$. Indeed averaging over the assigned bits removes cross terms and multiplies each old weight by two for every fixed bit it contains. Restricted functions still have the clipped quadratic form. Query whenever some influence exceeds $`\eta`$. The expected depth is bounded in terms of $`M,\eta`$ alone. Truncating at a sufficiently large fixed depth leaves arbitrarily small uniform probability of unfinished leaves.

## Rigidity when all influences vanish

We show the following sequential statement. If $`\sum_j d_j\to1`$ in uniform probability, $`d_j=e^{p_j}`$ for quadratic $`p_j`$ on signs, and the maximum influence of all clipped $`f_j`$ tends to zero, then each $`\mathrm{Var}_U(f_j)\to0`$.

Pass to subsequences along which all clipped means converge. Discard labels with zero limit, as their densities tend to zero in probability. For each remaining label define $`s_j=\max(1,\|p_j\|_2)`$ and $`u_j=p_j/s_j`$. We claim all influences of $`u_j`$ vanish.

For clarity suppress the label. There exists $`a>0`$ such that $`f\ge a`$ on a set of probability bounded below. On this set and after flipping any specified one or two bits, the clipped values differ by $`o(1)`$ in probability by the influence assumption and invariance of uniform measure. Also $`d\le1+o(1)`$ in probability before and after each flip since $`\sum_j d_j\to1`$. Thus the actual logs differ by $`o(1)`$ there in probability. This holds for any sequences of indices. The alternating difference on a two-bit square is four times the corresponding quadratic coefficient up to sign. Hence the largest absolute quadratic coefficient of $u$ tends to zero.

If $`\|D_i u\|_2`$ stays bounded below along some sequence, $`D_i u`$ is a constant plus an independent sign sum with maximum coefficient tending to zero. Pass to a subsequence with constant and variance convergent. Positive limiting variance gives a continuous normal limit by the elementary Lindeberg theorem. Zero limiting variance gives a nonzero constant limit. Either contradicts the single-bit log difference being $`o(1)`$ on a set of probability bounded below. This proves the claim.

**Gaussian replacement.** Use the multilinear versions of the $`u_j`$ and replace the signs by independent standard Gaussians. The joint laws before and after replacement have the same subsequential weak limits. To see this test against any smooth bounded function with bounded derivatives through order three. In one coordinate the vector is affine with random coefficient independent of the replaced coordinate. Taylor terms to order two agree. The expected cubic remainder is bounded by a constant times the sum of the coordinate influences across labels raised to the $`3/2`$ power. Indeed each random coefficient is affine in the remaining mixed Gaussian and sign variables, so its fourth moment is at most three times its squared second moment by expansion. The second moment is unchanged by replacement. Sum the errors using the vanishing maximum and total influence at most $2M$. Tightness follows from the same second moments.

**No new atom at zero.** A sequence of multilinear Gaussian quadratics of norm one cannot have a subsequential limit with positive mass at zero. Here is a proof. For two independent Gaussian inputs $`G,G'`$ evaluate the polynomial along $`G\cos\theta+G'\sin\theta`$. This is a trigonometric polynomial of degree at most two with tight coefficients, as can be seen by interpolation at five fixed angles. Take a subsequential limit of these coefficients. At each angle its value has the same limiting law. If the atom has mass $a$, integrating over the angle shows that the limiting polynomial is identically zero with probability $a$, since any other such polynomial has finitely many zeros. Its values at angles zero and $`\pi/2`$ are independent, so $`a\le a^2`$. The case $`a=1`$ is impossible by uniform integrability of the squares. For instance diagonalizing the quadratic part gives a constant plus a sum of independent centered terms of the form $`\alpha G_i+\beta(G_i^2-1)`$, each with fourth moment bounded by a universal constant times its squared variance. Expansion gives a uniform fourth moment.

Consequently none of the surviving $`s_j`$ can diverge along a subsequence. Otherwise the corresponding $`u_j`$ has norm one, but $`p_j`$ stays bounded on a set of probability bounded below, giving an atom at zero after replacement. We may now pass to converging scales and work with the original $`p_j`$. Under Gaussian input their limiting joint laws satisfy $`\sum_j\exp(p_j)=1`$ almost surely.

**Rigidity under rotation.** Apply the same two-input rotation and subsequential coefficient limit simultaneously to all surviving polynomials. The identity holds almost surely for all angles by a countable dense subset and continuity. A finite sum of exponentials of real trigonometric polynomials can be identically one only if each polynomial is constant. For a direct proof write the polynomials as Laurent polynomials on the unit circle and extend the equality to the punctured plane by analyticity. Group terms with identical positive-degree parts. Their negative parts coincide by reality on the circle, and the constant multipliers add positively. If any nonconstant group remains, choose a ray on which the real part of some highest-degree leading term is positive and all distinct positive-degree parts are eventually strictly ordered in real part with differences tending to infinity in magnitude. Only finitely many directions need exclusion within the open positive arc. The largest exponential then diverges in modulus and dominates all others, impossible.

The limiting values at zero and $`\pi/2`$ are therefore equal and independent. Each must be deterministic. Replacement back to signs and bounded clipping give the claimed vanishing variances. The subsequence argument applies to every possible countersequence.

## Finishing the approximation and the count obstruction

The sequential statement implies for each variance tolerance a fixed sufficiently small influence threshold and sufficiently small $`\mathbb E_U\min(1,|F-1|)`$ ensuring that tolerance. Otherwise a countersequence would contradict the statement. Make the tree above with that threshold. The conditional approximation error of the density sum is small outside a set of leaves of vanishing total probability by Markov's inequality. On finished good leaves approximate the clipped values by their conditional means. This proves the asserted arbitrary fixed accuracy with bounded depth.

The posterior vector differs from the clipped vector by $`o(1)`$ in uniform probability and is bounded. Bounded second moments of $`R/U`$ transfer the approximation to arbitrary fixed $`L^1(R)`$ accuracy by Cauchy–Schwarz. Replacing leaf predictions by the conditional means of the actual posterior under $R$ costs at most a factor two by Jensen. Since $M$ is fixed, uniform continuity of finite-alphabet entropy now makes $`I_R(X;J\mid Y)`$ arbitrarily small. First fix this tolerance and the resulting tree depth, then let $`\rho`$ decrease in (3). The depth term is $`O_l(\rho^2)`$. Finally let the tolerance tend to zero and use $`-\log\mathbb E_R(1/F)\le\mathbb E_R\log F`$. This proves (1).
