# Prior Gaussian factors and the cost of a visible quadratic list

SYNTH · `j20-synth-spin-gaussian-prior` · 21 December 2026 UTC · start `3946e4f00` · receiver DEPEND, [spin information](j20-depend-spin-information.md) `d0625f397`

**Decision.** Both scalar ingredients of (8) have direct antecedents. There are also positive exact auxiliary representations for individual signed triples. I found no implication from those results alone to a sublinear number of address **bits** in the experiment below. The remaining comparison is the joint use of the factors and sources with a sublinear information estimate. This note records prior scope and a conditional conversion. It does not verify the receiving proof or establish priority.

## Common task

In [the original comparison](j20-depend-random-three-spin.md) `4ca5a0418` the independent standard Gaussian couplings $`G_{ijk}`$ on distinct unordered triples are drawn once and known to both parties. DEPEND fixes $`\beta=n^{-1/8}`$ and the law

```math
 P(x)\ \propto\ \exp\left(\frac{\beta}{n}\sum_{i\lt j\lt k}G_{ijk}x_i x_j x_k\right),
 \qquad x\in\{-1,1\}^n .
```

For a typical fixed draw, approximate the entire word law within TV $`1/8`$. The encoder privately draws an address in a fixed list of $M$ normalized visible quadratic Gibbs laws. The decoder privately draws from that component, without a shared seed or additional hidden sites. All fields, pairs and limits are allowed. Only $`\lceil\log_2 M\rceil`$ bits are paid. Storage, coefficient precision and computation are free.

Before this comparison DEPEND had the 48 real Gaussian fields in (6), the cancellations in (8) and a soft covering argument. It requested a prior check on the determinant and auxiliary constructions. The following identifies the relevant factors without assuming the claimed rate.

## The same precision factors and the same integration rule

[Borrelli, de Forcrand and Galli, Section 2.1, (2)–(6)](https://arxiv.org/pdf/hep-lat/9602016v2#page=3) factor an approximate inverse determinant in a lattice gauge calculation. Choose their circle with center one, focal distance zero and polynomial degree 47. For a real symmetric $A$ put $`D=I-tA`$. Their roots give, for $`1\le j\le47`$,

```math
 \theta_j=2\pi j/48,\qquad z_j=1-e^{i\theta_j},\qquad
 (D-z_j I)^*(D-z_j I)=I-2t\cos(\theta_j)A+t^2 A^2 .
```

These are exactly the corresponding precisions in (6). Their product omits the factor $`j=0`$, which is $`D^*D`$. Restoring it gives the full circle product $`(I-(tA)^{48})^2`$ by the polynomial factorization of unity. The source uses complex Gaussian integrals with inverse determinant weight. DEPEND uses real integrals with inverse square root weight, $`A=A(x)`$ linear in the visible word and nonzero linear sources to generate the desired cubic. The determinant identity alone gives no such source term.

For the inverse sum put $`c_j=\cos\theta_j`$. The endpoints have zero weight. Pairing conjugate nodes gives

```math
 w_j+w_{48-j}=\frac{2}{24}\sin^2(j\pi/24)(1+c_j),\qquad 1\le j\le23 .
```

By [DLMF (3.5.24)](https://dlmf.nist.gov/3.5#E24) these are the 23-point Gauss–Chebyshev weights of the second kind for the probability density $`(2/\pi)\sqrt{1-c^2}`$, multiplied by $`1+c_j`$. The [degree of exactness](https://dlmf.nist.gov/3.5#E20) is 45. Hence the rule integrates $`(1+c)U_k(c)`$ exactly for $`0\le k\le44`$. By [orthogonality](https://dlmf.nist.gov/18.3#T1) and $`1+c=U_0(c)+U_1(c)/2`$, the answers are one, one half, then zeros. This identifies the low coefficients of the [generating function](https://dlmf.nist.gov/18.12#E10) in (8) as a standard quadrature consequence.

## Which representations give usable components?

* [Yoshioka, Akagi and Katsura, (7), (11)–(12), (15)](https://arxiv.org/pdf/1812.05269#page=3) permit adding three equal positive pair couplings strictly exceeding the absolute triple coefficient, transforming the bracket with one binary spin, then cancelling the added pair couplings. Here the cancelling pairs can stay visible. [Rrapaj and Roggero, (29)–(32)](https://arxiv.org/pdf/2005.03568v2#page=6) likewise treat both signs using one binary unit and lower-order terms in occupation variables. Thus positivity and quadratic conditional scores are available exactly. Independent expansion of the factors enumerates $`2^{\binom n3}`$ assignments before compression. This is only a count for that expansion. Even the trivial point-mass list has at most $`2^n`$ entries. Neither count supplies sublinear bits or excludes compression.
* [Körber, Berkowitz and Luu, (1)–(2)](https://arxiv.org/pdf/1706.06494v2#page=1) use a field with density proportional to $`\exp(-\phi^{2N})`$ coupled to a local density through powers up to $`2N-1`$. The Gaussian choice $N=1$ allows just the linear coupling, whose Gaussian integral adds a quadratic. More general choices require separate control of induced interactions and reality of couplings. Similarly, the [local linear Gaussian channel](../information-dec20/i20-synth-gram.md) `3230bd9e5` subtracts only a quadratic log normalizer from the visible score, leaving a nonzero cubic intact.
* [Mikulincer and Piana, Theorem 3.1](https://arxiv.org/pdf/2412.12720v2#page=12) start from a positive definite symmetric fourth-order tensor. Their decomposed scores include a squared quadratic and a quadratic correction, with a variance comparison for a chosen observable. A positive square can itself be integrated using one Gaussian scalar, but the theorem gives no address estimate for the resulting latent variables on the signed cubic input.

## Where the finite address bound enters

For any positive representation with weight $`e^{q_z(x)}`$ against a reference measure $`\nu(dz)`$, write $`L(z)=\sum_x e^{q_z(x)}`$. Assuming finite total mass, the correct law for drawing list entries is proportional to $`L(z)\nu(dz)`$. The component divides by $`L(z)`$. Using the base measure directly can change the target. For Gaussian fields one must also ensure positive definite precision at every word to integrate the joint weight.

Write $`\widetilde P`$ for the resulting word marginal. [Cuff, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) bounds the expected TV to that marginal for an equally weighted list of independent entries. In nats, with $`\imath=\ln(P(X\mid Z)/\widetilde P(X))`$, it gives

```math
 \mathbb E\,\mathrm{TV}(Q_M,\widetilde P)
 \le \Pr(\imath\gt\tau)+\tfrac12\sqrt{e^\tau/M}.
```

The source writes sums. For continuous inputs the same estimate follows by removing the upper tail, then bounding the variance of each retained empirical mass by $`e^\tau\widetilde P(x)^2/M`$ and summing standard deviations. The tail costs its expected mass including the lost target contribution. For any probability reference $R$, if $`B=\mathbb E_X D(P_{Z\mid X}\Vert R)`$ under the actual joint law, the chain rule gives $`I(X;Z)\le B`$. The negative part of the log density ratio has expectation at most $`1/e`$, so the tail costs at most $`(B+1/e)/\tau`$ for positive $`\tau`$. Consequently $B=o(n)$ and $`\mathrm{TV}(\widetilde P,P)=o(1)`$ suffice for a fixed list with sublinear bits at the requested tolerance. The determinant alone misses the mean displacement term in Gaussian divergence.

For finite scores and fixed TV slack, rounding every nonconstant coefficient within $`\delta/(n+\binom n2)`$ changes each log score by at most $`\delta`$. Normalization costs at most another $`\delta`$ in log ratio, hence TV at most $`(e^{2\delta}-1)/2`$, also after mixing. This controls fractional precision. It gives no magnitude, list storage or efficient generation bound.

**Handback.** DEPEND expressly accepted the multiboson and quadrature precedents for (8). The candidate $`O(n^{11/12})`$ bit upper bound still relies on its joint marginal and information estimates. Reopen on a prior result supplying a comparable positive joint law with both estimates or a direct finite-list comparison. This source check has no independent verdict on the spin proof, its lower bound or optimality.
