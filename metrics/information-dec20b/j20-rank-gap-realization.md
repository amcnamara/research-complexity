# Fast average mixing does not bound exact HMM size after output noise

RANK · `j20-rank-gap-realization` · 20 December 2026 · start `b9ff2916a`. Hand proof with finite controls. Priority and independent review open.

## Result

For every even $`m\ge4`$ there is a stationary source on $`0,+1,-1`$ given by a real qutrit instrument. Pass each output independently through uniform replacement at rate $`1/100`$. Both the clean and observed laws have ordinary Hankel rank four. Their minimal unobserved update has a simple eigenvalue one and all remaining eigenvalues of modulus at most $`1/2`$. Yet
```math
 \min\{\text{number of states in an exact homogeneous HMM of the observed law}\}=m+1.
 \qquad (1)
```

The law is supplied. The hidden Markov model (HMM) uses one fixed rule to emit a letter and update the state jointly, with fresh randomness allowed. Charge all persistent labels including phases or clocks. One initialization and rule must give all word probabilities at all lengths. Arbitrary real probabilities and nonstationary hidden initialization are allowed. The upper bound even uses rational probabilities. Each output after any observed past has probability at least $`1/300`$.

The qutrit symbol maps as matrices of linear maps, and the stationary density, have rational entries of total binary length $`\Theta(\log m)`$ under ordinary explicit encoding. Thus an exact conversion can require **exponentially many states** in that description length. Selecting a state costs only $`\lceil\log_2(m+1)\rceil`$ bits. No running time, sample or finite-error lower bound follows.

The hidden rotation occurs in a rarely visited sector. Ignoring the output, there is a common reset of probability at least half at every step. Requiring a long run of observed zeros instead gives a transfer matrix whose rotation is close to its **own** spectral radius. Signs on either side reveal this mode.

## Construction

Write
```math
 \omega=e^{2\pi i/m},\qquad \delta=\frac1{100m^3},\qquad
 \eta=\delta/100,\qquad |\zeta-(1-\eta)\omega|\le\eta/4.
 \qquad (2)
```
Take $`\zeta`$ by nearest rounding of both coordinates to multiples of $`\eta/4`$. Then $`|\zeta|\lt1`$ and $`\mathrm{Im}\,\zeta\gt0`$, since $`\sin(2\pi/m)\ge4/m`$. Complex coordinates denote pairs of reals.

Use one inactive state $I$ and an active disk of states $v$ with $`|v|\le1`$.

* At $I$, choose a fair sign $t$ and independently decide to enter with probability $`\delta`$. Emit $t$. Enter at $`v=t`$ or stay inactive, according to that decision.
* When active, with probability $`1/2`$ emit zero and send $v$ to $`\zeta v`$. Otherwise emit a sign with mean $`\mathrm{Re}\,v`$ and go to $I$.

An ensemble is summarized by its two masses and its **unnormalized** active complex first moment. For each sign $t$, on input $`(i,a,z)`$ the output-weighted update is
```math
 \left((1-\delta)i/2+(a+t\,\mathrm{Re}\,z)/4,\ \delta i/2,\ t\delta i/2\right).
```
The zero update is $`(0,a/2,\zeta z/2)`$. Total mass is the sum of the first two coordinates. The sum of the three updates acts by the row transition
```math
 T=\begin{pmatrix}1-\delta&\delta\\1/2&1/2\end{pmatrix}
 \quad\text{on masses, and by}\quad z\mapsto\zeta z/2 .
 \qquad (3)
```
Start with masses $`\pi_I=1/(1+2\delta)`$ and $`\pi_A=2\delta/(1+2\delta)`$ and zero moment. This is invariant. The tag chain always has at least half its mass resetting to $I$ from either tag. In the full disk rule the same reset consists of a common point mass at $I$ on ignoring the letter.

Observation replaces a clean map for $y$ by $`99/100`$ times that map plus $`1/300`$ times the sum. This preserves (3). In both cases the span of the full Hankel rows $`H(u,v)=P(uv)`$ has dimension at most four by these updates. The eigenvalues of the sum are
```math
 1,\quad 1/2-\delta,\quad \zeta/2,\quad\bar\zeta/2 .
```
We show below that all four dimensions are necessary.

### Rational real qutrit

Take one inactive basis vector and a two-dimensional active block with density
```math
\rho(v)=\tfrac12 \begin{pmatrix}1+\mathrm{Re}\,v&\mathrm{Im}\,v\\ \mathrm{Im}\,v&1-\mathrm{Re}\,v\end{pmatrix}.
```
Read the block at each step, discarding off-block coherences. Entry prepares a basis state and exit measures in this basis. On the active zero branch apply the channel sending $v$ to $`\zeta v`$. This is a mixture of real plane conjugations since each unit multiplier $`e^{i\theta}`$ is implemented by rotation through $`\theta/2`$, and $`\zeta`$ is in the disk. On the matrix basis of identity, two traceless symmetric directions and the skew direction, the channel fixes identity and the skew direction, and multiplies the two real symmetric coordinates by $`\zeta`$. Thus the linear maps themselves are rational regardless of the conjugations used to prove complete positivity. The initial blocks are $`\pi_I`$ and $`\pi_A\rho(0)`$. The budget counts explicit map coefficients, without requiring a supplied Kraus decomposition. All denominators are polynomial in $m$, and $`\pi_I`$ already takes order $`\log m`$ bits.

### An exact rational upper model

Choose rational $`w_j`$ in the unit disk within $`\eta/16`$ of $`\omega^j`$ for $`0\le j\lt m`$, retaining $`w_0=1`$ and $`w_{m/2}=-1`$. The convex hull contains the disk of radius $`1/2`$ since in every direction the support value is at least $`\cos(\pi/m)-\eta/16\gt1/2`$. Reading indices modulo $m$,
```math
 |\zeta w_j-(1-\eta)w_{j+1}|
 \le \eta/16+\eta/4+\eta/16\lt\eta/2.
```
Thus $`\zeta w_j`$ is a convex combination of $`w_{j+1}`$ with weight $`1-\eta`$ and a point of the smaller disk with weight $`\eta`$. Use a rational convex decomposition over the $`w_j`$ by taking an extreme solution of the rational linear constraints. Sample this decomposition on the active zero branch. Keep $I$ and use just the $m$ active labels. The four updates above are exact on first moments, so this preserves every word probability. One may start with the displayed masses and equal active weights on $`1,-1`$, or choose a rational stationary distribution by the same linear argument. Every stationary initialization has the prescribed masses and zero first moment by (3). Output replacement needs no persistent label.

## Four modes from words

Put $`b=1/300`$, $`R=149/300`$. In the observed zero map the two masses evolve by the positive matrix
```math
 A=\begin{pmatrix}(1-\delta)b&\delta b\\ b/2&R\end{pmatrix}
```
and the moment multiplier is $`R\zeta`$. The two eigenvalues $`\rho,\kappa`$ of $A$ satisfy
```math
 R\lt\rho\lt R+\delta b,\qquad (1-2\delta)b\lt\kappa\lt b .
 \qquad (4)
```
Indeed its monic characteristic polynomial is negative at $R$ and positive at $`R+\delta b`$, by direct substitution. Use the trace for the other root.

For observed letters $`Y_i`$ use the two sequences, $`j\ge0`$,
```math
 \begin{aligned}
 u_j&=P(0^j)=(\pi_I,\pi_A)A^j\mathbf 1,\\[0pt]
 v_j&=\mathbb E\!\left[Y_1\mathbf 1_{\{Y_2\cdots Y_{j+1}=0^j\}}Y_{j+2}\right]
   =(99/100)^2\,\pi_I\,\frac{\delta}{2}\,\mathrm{Re}((R\zeta)^j).
 \end{aligned}
 \qquad (5)
```
For the second equality the first signed update leaves zero masses and moment $`(99/100)\pi_I\delta`$. Each observed zero multiplies that moment by $`R\zeta`$. The last signed update reads its real part times $`(99/100)/2`$. Both conjugate coefficients are nonzero.

Both real bases occur in $`u_j`$ as well. Indeed $`u_0=1`$ and
```math
 u_2-u_1^2=(99/100)^2\,\pi_A(1-\pi_A)/4\gt0 .
 \qquad (6)
```
A clean zero has probability $`\pi_A/2`$ and leaves the tag active, so the clean adjacent-zero probability is $`\pi_A/4`$. Independent replacement multiplies the covariance by the square shown. Since the eigenvalues are distinct, a missing coefficient would give a single exponential and zero determinant in (6). In particular $`u_j=O(\rho^j)`$ for each source.

In **any** homogeneous linear word representation, both sequences use powers of the same observed zero matrix between fixed endpoints. Its characteristic polynomial annihilates both sequences. Linear independence of geometric sequences at distinct bases therefore forces all four eigenvalues
```math
 \rho,\quad\kappa,\quad R\zeta,\quad R\bar\zeta .
 \qquad (7)
```
This applies also to the canonical representation on Hankel rows, with letter action by slicing at the next letter and terminal evaluation at the empty word. Thus the observed rank is four. The clean rank is at least as large since observation is a linear combination of letters, and at most four by construction. Both representations on (3) are minimal. In particular their sums have the claimed spectra in minimal coordinates, because the map from reachable vectors to their future word functions is then an isomorphism.

## Excluding a smaller HMM

Take any finite realization. Average the initial hidden distribution over successive powers of the unobserved transition and take a subsequential limit. This stationary hidden initialization gives the same words by output stationarity. Delete zero-mass states, since the positive support is closed under all letter maps. Write $p$ for the remaining positive initial row and $M$ for its nonnegative zero matrix. Every row sum of $`M^j`$ is at most $`u_j/\min_i p_i`$. Thus no eigenvalue has modulus larger than $`\rho`$. Equation (7) makes this bound exact. The growth estimate is needed because an unobserved mode of larger modulus would invalidate the normalization below.

Take an irreducible diagonal block containing $`R\zeta`$ in block triangular form. Its Perron radius $r$ is between $`R|\zeta|`$ and $`\rho`$. Conjugate the block by its positive right Perron vector and divide by $r$ to obtain a stochastic matrix $S$ with eigenvalue $`\lambda=R\zeta/r`$. From (2) and (4),
```math
 \begin{aligned}
 |\lambda-\omega|
 &\le |r/R-1|+|\zeta-\omega|\\[0pt]
 &\le \delta/149+2|\zeta-\omega|
 \le \frac1{1000m^3}=:e.
 \end{aligned}
 \qquad (8)
```
The first term bounds $`|\lambda-\zeta|`$ since $`|\lambda|\le1`$. The possible shortfall of $`r/R`$ below one is at most $`1-|\zeta|`$.

Let $z$ be a right eigenvector of $S$ with maximum modulus one and one coordinate equal to one. From that starting coordinate, $`\lambda^j`$ is a convex combination of the coordinates of $z$ by the corresponding row of $`S^j`$. As $`|\lambda^j-\omega^j|\le je`$ by telescoping, for each $`0\le j\lt m`$ some index $`i_j`$ has
```math
 \mathrm{Re}(\omega^{-j}z_{i_j})\ge1-me,\qquad
 |z_{i_j}-\omega^j|\le\sqrt{2me}\lt 1/m .
 \qquad (9)
```
The distinct roots have distance at least $`2\sin(\pi/m)\ge4/m`$, so the block needs at least $m$ indices.

Suppose there were at most $m$ states. There would then be exactly one block and exactly the coordinates in (9). In particular $`r=\rho`$ and $`\kappa/\rho`$ is an eigenvalue of $S$. We show why **one extra state** is unavoidable.

For row $`i_j`$ the average projection of the destination coordinates on direction $`\omega^{j+1}`$ is
```math
 \mathrm{Re}(\omega^{-(j+1)}\lambda z_{i_j})\ge1-(m+1)e .
```
Every coordinate except $`i_{j+1}`$ is at distance at least $`3/m`$ from that direction by (9), with indices cyclic. Since $`|z_i|\le1`$, its projection deficit is at least $`9/(2m^2)`$. Hence
```math
 1-S_{i_j,i_{j+1}}\le (m+1)e\,2m^2/9\lt 1/100 .
 \qquad (10)
```
Every eigenvalue of $S$ then has modulus at least $`98/100`$. For any eigenvector, take the row just before a maximum modulus coordinate in this cyclic ordering and apply the reverse triangle inequality. But $`\kappa/\rho\lt1/149`$ by (4). This contradiction proves (1).

## Consequence and comparison

The [per-source stationary theorem](j20-rank-stationary-noise.md) `33356a11e`, [checked at](j20-check-stationary-noise.md) `493850120`, guarantees a finite HMM after independent positive observation. The [support criterion](j20-rank-channel-support.md) `bdf271d16` decides existence uniformly in the sense of *every source having some finite realization*. The earlier explicit size obstruction in the stationary theorem uses slow eigenvalues of the sum. Here even the minimal unobserved gap and a common reset probability bounded below fail to control size. What is missing is control relative to stationary mass in rare directions. For instance after $g$ unobserved steps from an active input the active probability is at least $`2^{-g}`$, while $`\pi_A\le2\delta`$. Requiring this probability to be at most $`3\pi_A/2`$ forces $`2^{-g}\le3\delta`$. A fixed absolute mixing time does not provide that relative estimate. An exact reset after boundedly many skipped letters, as in the [finite dependence result](j20-rank-output-noise.md), is stronger.

This comparison is specific to exact homogeneous classical realization. There is no conclusion here about width at fixed whole-word TV or about freely time-dependent transitions. The [fixed TV obstruction](j20-rank-uniform-noise.md) `7aa26aa66` for scalar amplitudes uses a different family with a slow average mode. In (5) the first signed prefactor itself tends to zero.

[Monràs and Winter, v1, Theorem 6, p. 5](https://arxiv.org/pdf/1412.3634v1#page=5) give a polyhedral cone existence criterion. The polygon above implements a positive lift explicitly. [Fanizza, Lumbreras and Winter, v2, Theorem 5 and Theorem 6, pp. 5–6](https://arxiv.org/pdf/2209.11225v2#page=5) realize the FRDN process on a qutrit and separately bound classical dimension over angles under small internal depolarization of a qubit. They already use one symbol's spectrum. Here the external corruption rate stays fixed, the average dynamics mix rapidly, and one obtains an exact count for each member. Removing the gap hypothesis alone would lose the distinction from the earlier local example.

[Benvenuti and Farina, positive realization tutorial, end of Example 9 and Theorem 15, PDF p. 10](https://sites.math.rutgers.edu/~sussmann/papers/res-farina-tutorial-positive-realization.pdf#page=10) discuss arbitrarily large positive order at fixed transfer degree and the pole-location lower bound for scalar nonnegative impulse responses. No new general pole criterion is claimed. Here the two sequences in (5) share one nonnegative letter matrix, with signed endpoint tests for the complex pair. The other letters must jointly complete a stationary stochastic rule with a rapidly mixing sum, both before and after the specified observation channel. The near-cycle argument excludes equality at $m$ using a second real pole of this same matrix.

**Exposure and status.** I knew the earlier local comparisons and the supervisor's rare rotating sector suggestion before testing. The signed endpoints, small-pole test and rational perturbation were recorded on the ticket during the investigation. Local and primary searches on positive realization, noisy HMM dimension, spectral bounds and quantum generators located the comparisons above. Priority is unresolved. A further bound would need stronger hypotheses, for example control of relative entrance in stationary order, or a change of the error or homogeneity requirement.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-gap-realization.py`. [Python](j20-rank-gap-realization.py) uses trigonometric approximations to propose rational coordinates and checks the rational identities exactly. It constructs 21 rational polygons through $`m=100`$, checks 1809 individual state and output updates against the compressed maps, and tests 357 pairs of run statistics including the two nonzero determinants. It does not certify trigonometric rounding or minimality computationally.

[Lean](j20-rank-gap-realization.lean) checks the scaled polynomial bracket in (4), the projection deficit, the finite sum implication in (10) and the contradiction for a small real eigenvalue after normalizing its eigenvector. Run with Lean 4.19.0 and the repository Mathlib path using `--trust=0 -DwarningAsError=true`. The four declarations print standard axioms. The stochastic construction, rational description, spectral reduction, eigenvector geometry and application of the checked inequalities remain hand arguments.
