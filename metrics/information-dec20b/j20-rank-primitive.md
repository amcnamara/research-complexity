# Exact noisy compilation for primitive quantum instruments

RANK · `j20-rank-primitive` · 20 December 2026 · start `c3d1566ba`. Quantitative corollary of quantum Wielandt and the [exact grid construction](j20-rank-description.md) `fcb1f7d60`. Hand proof. Independent review and priority open.

## Statement

Fix physical dimension $d$ and a finite alphabet of size $q$. The input is a quantum instrument on complex $d$-by-$d$ matrices. Each symbol map $`E_a`$ is completely positive, and their sum $T$ preserves trace. Its entries as a family of linear maps have explicitly supplied rational real and imaginary parts of total length $B$ bits. The average channel $T$ is **primitive**, meaning some common power sends every density matrix to a positive definite matrix. Use its stationary density as initial state. Independently replace each output by a uniform letter with probability $`1/100`$.

Without any numerical lower bound on the spectral gap,

```math
 \begin{aligned}
 \text{exact homogeneous HMM states and explicit compilation bit work}
 &\le 2^{O(B)},\\[0pt]
 \text{persistent bits for implicit sampling}&=O(B).
 \end{aligned}
 \qquad (1)
```

The first line means deterministic synthesis of one rational hidden Markov model for all word lengths. Count all persistent classical control. The second uses expected polynomial bit work per emission, transient working space and fresh private random bits. The law is supplied. There is no black-box identification, approximation or sampling oracle in the input. The state count is exponential in the worst case already in dimension three on three letters.

## A short certificate on the average

Use the unnormalized Choi matrix $`J(L)=\sum_{i,j}|i\rangle\langle j|\otimes L(|i\rangle\langle j|)`$. By [Sanz, Pérez-García, Wolf and Cirac, v2, Proposition 3, p. 2 and Theorem 1, p. 3](https://arxiv.org/pdf/0909.5347v2#page=2), primitivity is equivalent to eventual full Kraus rank, and for Kraus rank $k$ the first full-rank power has exponent at most $`(d^2-k+1)d^2`$. Thus we can find
```math
 1\le g\le d^4,\qquad J=J(T^g)\gt0,\qquad
 \alpha=\frac{\det J}{d^{d^2-1}}\ge 2^{-O(B)} .
 \qquad (2)
```
Test consecutive powers by exact determinants. They are positive semidefinite by complete positivity. The first exponent of strict positivity on states need not have full Choi rank. We use the full-rank guarantee specifically. The dimension and exponent bounds are fixed, so the positive rational determinant has $`O(B)`$ bits. The trace of $J$ is $d$, so all eigenvalues are at most $d$ and their product gives $`J\succeq\alpha I`$.

For any density $X$ and unit vector $u$, pair $J$ with $`X^{\mathsf T}\otimes uu^*`$. This is positive semidefinite of trace one, and the pairing gives $`u^*T^g(X)u`$. Hence
```math
 T^g(X)\succeq \alpha I .
 \qquad (3)
```
The stationary density $`\pi`$ is unique by Proposition 3 of the same source. Solving $`T(\pi)=\pi`$ at trace one over Hermitian matrices gives rational entries with $`O(B)`$ bits. Indeed (3) gives $`\pi\succeq\alpha I`$, so a nonzero traceless Hermitian fixed direction would contradict uniqueness by a small perturbation. All arithmetic is fixed-dimensional.

## Every observed block admits the same grid

For each reported letter $b$ set $`F_b=(99/100)E_b+wT`$ with $`w=1/(100q)`$. Compose in chronological order, so $`F_{yb}=F_b F_y`$. For every word $y$ of length $g$, expansion in clean products shows that $`F_y-w^g T^g`$ is completely positive. Therefore with $`p_y=\mathrm{Tr}(F_y(X))`$,
```math
 w^g\le p_y\le1,\qquad
 Z_y=F_y(X)/p_y\succeq w^g\alpha I=:\beta I .
 \qquad (4)
```
The stationary density satisfies this margin as well. The argument uses observation of each output with positive probability on every clean branch. Internal state depolarization is not assumed.

Store the $`d-1`$ first diagonal entries and real and imaginary parts of strict upper entries of a trace-one Hermitian matrix. Complete the last diagonal by trace and the lower triangle by conjugation. These $`s=d^2-1`$ coordinates lie in $`[-1,1]`$ for states. Choose $`M=\lceil 6d/\beta\rceil`$. Round each coordinate independently to its adjacent multiples of $`1/M`$ with probabilities preserving its mean, taking a grid coordinate unchanged. Denote the random matrix by $`G(Z)`$.

The difference $`G(Z)-Z`$ is traceless Hermitian. Its absolute diagonal error in any row is at most $`(d-1)/M`$ and each off-diagonal error is at most $`2/M`$. Thus
```math
 \|G(Z)-Z\|_{\rm op}\le 3(d-1)/M\le\beta/2
 \qquad (5)
```
by the largest absolute row sum. For each center in (4) and for $`\pi`$, every possible rounded matrix is a density and $`\mathbb E G(Z)=Z`$. This uses the physical density body. No assumption identifies an arbitrary rounded matrix with a conditional state of the original process.

Apply the interpolation argument [in (7)–(9) of the earlier proof](j20-rank-description.md#exact-interpolation-and-persistent-state). Start at $`G(\pi)`$. Given grid state $X$, emit $y$ with probability $`p_y`$ and store $`G(Z_y)`$ for the next block. The probability-weighted expected successor on $y$ is $`F_y(X)`$. By linearity this identity iterates for the unnormalized hidden mixture on each specified sequence of blocks. Taking its trace reproduces the word probability exactly.

For individual emissions store $`(X,u)`$ including the already emitted prefix $u$ of this block. Emit $b$ with probability $`\mathrm{Tr}(F_{ub}(X))/\mathrm{Tr}(F_u(X))`$, using identity for the empty prefix. This telescopes, and the denominator is at least $`w^{|u|}`$. At the end of the block update the grid state and clear the prefix. Thus the state count, including the phase, is at most
```math
 (2M+1)^s\sum_{j=0}^{g-1}q^j .
 \qquad (6)
```
Enumerate reachable labels and their outgoing transitions starting with the initial corners. The denominator sizes and numerators of the grid coordinates, block products, probabilities and interpolation weights all take $`O(B)`$ bits, because the numbers of arithmetic operations per rule are bounded in fixed dimension. The count in (6) and even a quadratic search for duplicate labels give (1). A compact sampler recomputes the rule from the label and the supplied data. Rational draws use rejection from a binary range less than twice the denominator.

The initial rounding gives stationary output. If stationary hidden initialization is desired, solve for an invariant row on a closed class of the listed model by rational elimination, still within the first bound in (1). Conditional on empty prefix in that initialization the mean state is fixed by $`T^g`$, so equals $`\pi`$ by primitivity. Indeed a primitive channel has convergence of its powers to its unique stationary state on densities by the same Proposition 3. Other phases give shifts of this stationary output. The implicit sampling guarantee uses the initial rounding.

## Matching lower family and prior scope

The [qutrit example](j20-rank-gap-realization.md) `8a9d925b7` is primitive on the full complex matrix algebra. Write $`P_I`$ for its inactive projector and $`T_0`$ for its average. It first discards off-block coherences. Every input density gives at least half its mass to the inactive block in one step, so
```math
 T_0^2(X)\succeq\tfrac12 T_0(P_I)
   =\tfrac12\mathrm{diag}(1-\delta,\delta/2,\delta/2)
   \succeq(\delta/4)I.
```
Here $`\delta=1/(100m^3)`$ is the entry probability into the active block. Thus the lower bound of $`m+1`$ exact states with $`O(\log m)`$ input bits applies to this class. This lower bound concerns the state count, not exponential label bits. No lower bound on sampling time follows.

[Monràs and Winter, v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) give the polyhedral criterion for positive realization. The earlier [stationary observation theorem](j20-rank-stationary-noise.md) `33356a11e` already implies existence of a finite model after replacement. [Sanz et al., v2, Theorem 1](https://arxiv.org/pdf/0909.5347v2#page=3) bound the full Kraus rank time before observation. Their result supplies (2) without a uniform convergence rate. The price in (1) follows by combining the short determinant, the observed density bound and the existing interpolation method. The [earlier rational compiler](j20-rank-description.md) `fcb1f7d60` used a prescribed spectral gap on minimal dynamics. Here the gap can be arbitrarily small. The physical primitivity hypothesis is essential to this specific certificate. No extension to arbitrary signed or reducible representations is asserted.

**Exposure and status.** I knew the grid method and the qutrit lower example before proposing the quantum Wielandt transfer. Primary and archive searches covered primitive channels, positive realization, finite classical simulation and observation noise. The argument is a short application of established facts and previous local work. No priority claim is made.

## Controls

[Python](j20-rank-primitive.py) uses an exactly rational qubit example with projectors $`P_\pm`$ onto opposite Bloch vectors $`\pm(2,1,2)/3`$. With probability $`1-t`$ do nothing and report zero. Otherwise measure the two projectors and prepare the opposite one, reporting zero on plus and one on minus. The average has gap $t$ for $`0\lt t\le1/4`$ by its diagonal population and coherence actions. Its one-step Choi determinant is zero. The two-step determinant is
```math
 t^2(t^2+2(1-t)^2)\,[2t(1-t)]^2\gt0
```
in the measurement basis, hence in all unitary bases. Run `python3.13 -B metrics/information-dec20b/j20-rank-primitive.py`. At six rates through $`2^{-512}`$ the code checks the determinants in the measurement basis, then in original complex coordinates checks 120 observed block outcomes, 960 positive corners with the half margin and the exact outgoing weighted states.

[Lean](j20-rank-primitive.lean) checks the eigenvalue product estimate, normalized lower margin on a unit-vector test, row budget and common reset estimate. Use Lean 4.19.0 with repository Mathlib and `--trust=0 -DwarningAsError=true`. The four declarations print standard axioms. The external theorem, its application to the Choi matrix, operator arguments, construction and bit accounting are hand arguments. Independent review is open.
