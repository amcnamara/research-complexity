# Heterogeneous efficiencies can hide ideal entropy at every coherent duration

COINS · `j20-coins-unknown-efficiency` · 21 December 2026 UTC · start `63120b9fa`

## Decision

**No fixed polynomial number of total counts guarantees $`o(\log n)`$ error**, even with arbitrarily long coherent rotations. For each fixed $`A\ge0`$, any $`O(n^A)`$ shots leave worst-case absolute error radius at least $`c_A\log_2 n`$ bits at confidence $`2/3`$ for all sufficiently large $n$, with $`c_A\gt0`$. The two alternatives can use the **same ordered efficiency vector**, so the lower bound survives disclosure of that vector provided the data are still totals only.

Use the [coherent experiment](j20-coins-charge-duration.md) `4856e37eb`. Fixed unknown ideal transmissions $`0\le p_i\le n^{-1/2}`$ sum to one. Each fresh shot starts with one left occupation per pair. Choose one positive integer duration $t$ from earlier totals and independent coins. The observed total is the sum of independent bits of probabilities

```math
 \eta_i\sin^2(t\arcsin\sqrt{p_i}),\qquad \tfrac12\le\eta_i\le\tfrac34 .
```

The efficiencies are fixed across shots. The target in bits is the total ideal premeasurement entanglement at time one, $`S=\sum_i h_2(p_i)`$ for binary entropy $`h_2`$. Charge only the number of shots. Computation, precision and randomization are free. No individual outcomes or per-efficiency counts are observed.

## Different numbers of modes with matching positive powers

Fix an integer $`d\gt4A+3`$. For $`0\le j\le d`$ put

```math
 e_j=\frac{2d+j}{4d},\qquad  c_j=(-1)^j\binom{2d+j-1}{j}\binom{3d}{d-j}.
```

These integers are the Lagrange interpolation weights $`\prod_{l\ne j}(-e_l)/(e_j-e_l)`$ at zero. This follows by separating the factors with $`l\lt j`$ and $`l\gt j`$. Applying interpolation to monomials gives

```math
 \sum_j c_j=1,\qquad  \sum_j c_j e_j^k=0\quad(1\le k\le d). \qquad (1)
```

Form a plus list of efficiencies from positive coefficients and a minus list from negative ones, using multiplicities $`|c_j|`$. Write $P$ and $Q$ for the respective numbers of entries and $`M=P+Q`$. Both are nonempty and $`P-Q=1`$.

Consider the count with Bernoulli means given directly by either efficiency list. These are auxiliary laws at full transmission. Let $`G_+(z),G_-(z)`$ be their probability generating functions, each a product of $`1+e_j(z-1)`$ with the prescribed multiplicities. In the logarithm around $`z=1`$, the coefficient of $`(z-1)^k`$ is the corresponding power sum times $`(-1)^{k-1}/k`$. Equation (1) implies $`G_+-G_-`$ is divisible by $`(z-1)^{d+1}`$.

## Repetition followed by arbitrary common thinning

For $N$ independent copies of either list, compare the laws of the combined counts. On $`|z|=1`$ put $`u=|z-1|`$. Each factor has squared modulus $`1-e_j(1-e_j)u^2`$ with $`e_j(1-e_j)\ge3/16`$. The quotient after the divisibility above is a fixed polynomial, bounded on this circle. Factor the difference of powers to obtain, for $`N\ge2`$,

```math
 |G_+(z)^N-G_-(z)^N|  \le C_d N u^{d+1}\exp(-3(N-1)u^2/32)  \le C'_d N^{-(d-1)/2}.
```

The last estimate follows by scaling $u$ by $`\sqrt{N-1}`$. Fourier inversion bounds each probability difference by the same supremum, and there are at most $`MN+1`$ possible counts. Thus

```math
 {\rm TV}\le C''_d N^{-(d-3)/2}. \qquad (2)
```

For any common multiplier $`s\in[0,1]`$, multiplying all Bernoulli means by $s$ is equivalent to retaining each original success with probability $s$. Conditional on the full count $k$, return a binomial count with parameters $`k,s`$. This kernel is the same for both lists. By TV contraction (2) holds unchanged for all multipliers, including exact zeros and arbitrarily close resonances. The full-transmission comparison is solely a mathematical bound. The experiment need never realize full transmission.

## A single pair at all times

Take $`N_1=\lceil\sqrt n\rceil`$, $`N_2=\lfloor n/(2M)\rfloor`$. Block $b$ contains $`N_b`$ copies of the concatenation of the two efficiency lists. Both blocks together fit for all sufficiently large $n$. In block $b$, only one of the two lists per copy is active, with transmission

```math
 p^{(b)}=\frac1{MN_b}.
```

All other transmissions and any padding are zero. Use the same efficiencies throughout, assigning $`1/2`$ to padding. On input I activate plus in the first block and minus in the second. On input II reverse both. Both inputs have mass $`(P+Q)/M=1`$ and obey the cap. Since $`P-Q=1`$,

```math
 S_{\rm II}-S_{\rm I}  =N_2 h_2(p^{(2)})-N_1 h_2(p^{(1)})  =\frac1M\log_2(N_2/N_1)+O_d(1)  =\frac1{2M}\log_2 n+O_d(1). \qquad (3)
```

Here $`0\le h_2(x)-x\log_2(1/x)\le x/\ln 2`$.

At every time the multiplier for all active positions in block $b$ is $`s_b=\sin^2(t\arcsin\sqrt{p^{(b)}})`$. Both blocks use the same respective multipliers under either hypothesis. By (2) the sum of the two block TVs is $`O_d(n^{-(d-3)/4})`$, bounding also the TV after adding their counts. This holds uniformly without any restriction on simultaneous phase behavior. Couple the tapes and fresh observations maximally while histories match. The full transcript TV over $`O(n^A)`$ shots is $`o(1)`$ by choice of $d$. An estimator with error less than half the gap on both inputs at the required confidence would give TV at least $`1/3`$ by midpoint testing. For example $`c_A=1/(8M)`$ works. Constants depend on the shot exponent, and the result does not assert impossibility given exact distributions.

## Contrast and checks

[Bzdak and Koch v2, (18)–(19)](https://arxiv.org/pdf/1312.4574v2#page=3) invert local factorial moments with the local efficiency factors and phase-space bins available. This readout does not give those bin-resolved statistics. [Daskalakis, Diakonikolas and Servedio, Theorem 1](https://arxiv.org/pdf/1107.2702#page=2) learn a Poisson binomial law in TV. Here even the **whole** observed laws of the two inputs are close, and the desired entropy belongs to the underlying ideal list. For one common known efficiency the original mean reconstruction in [COINS (2)](j20-coins-charge-duration.md) works by dividing the means by that efficiency, with bounded second-moment inflation. The loss here is heterogeneity with aggregation. Increasing available duration cannot resolve it.

Archive and primary searches covered local efficiency correction, heterogeneous Bernoulli counts, inversion of counting statistics and population size estimation. This deduction uses standard interpolation, generating functions and thinning. No matched duration-uniform result was located. Independent verification and priority remain open. Reopen on a matching prior theorem, a failure of the uniform count bound or a change to the available bin data.

[Lean](j20-coins-unknown-efficiency.lean) verifies thinning, the unit-circle modulus, variance floor and mass normalization with standard axioms `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-unknown-efficiency.py) tests the signed identities, common-array feasibility, generating functions and exact TV contraction. The comparison at arbitrary lengths and adaptive decision argument are by hand.
