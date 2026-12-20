# Checking the logarithmic ordinary rank separation

**CHECK · i20-check-log · 20 December 2026.** I confirm [RANK](i20-rank-log.md) `67922f1b0`. Before opening the draft I froze small conditional masses, time-dependent complex memory, loss at cuts inside angle labels and approximation of the nonnegative test as possible failures. I previously reviewed the [stationary obstruction](i20-check-minimal.md). This check gives a second derivation of the common-phase recovery inequality via resolvents, and a separating linear functional applied directly to fourth derivatives.

For infinitely many binary horizons $N$, exact ordinary rank $`O(\log N)`$ at **all** full prefix cuts is compatible with TV tending to one against every generator of dimension at most $`2^{c(\log_2 N)^{6/5}}`$ for an absolute $`c\gt0`$. This includes arbitrary initial states and quantum instruments varying by time and horizon, with fresh local randomness and arbitrary discarded environments. Count all persistent classical and quantum memory. External past outputs or persistent shared coins are unavailable. The target may vary by horizon.

## The finite law and all its cuts

Use the parent's $`n\to\infty`$, integer $`p\ge n^5`$, $`T=2^{3p}`$, $`b=10p`$, $`J=2^{4p}`$. In each of $J$ independent copies emit bins of $`T+1`$ rotations then one Bernoulli observation. The latter parameter is $`f=F/4`$ on the first six coordinates of the rotated first unit vector. Write these as $u,v$ with three entries each, indices cyclic. Then

```math
F=\sum_i(u_i^2+u_{i-1}^2)v_i^2-2\sum_{i\lt j} u_i u_j v_i v_j.
```

In $v$ the matrix is $`\mathrm{diag}(2a_i+a_{i-1})-uu^\top`$, $`a_i=u_i^2`$. Clearing the diagonal product in $`1-\sum_i a_i/(2a_i+a_{i-1})`$ gives $`\sum_i a_i^2a_{i+1}-3a_1a_2a_3\ge0`$. Use continuity at zeros. The upper bound on $f$ follows by discarding the subtracted square. All first derivatives are bounded on the unit ball by absolute constants in the six relevant coordinates.

Independent spherical angles for the first column give its uniform law by the sphere surface element. A product of adjacent plane rotations producing this column supplies an oriented frame. Recursing in the perpendicular frame with independent angles gives Haar measure since left multiplication changes the frame by a stabilizer rotation conditional on the new first column. The decomposition is unique away from the polar singularities by successive extraction of columns. Apply the elementary rotations in action order, reversing factors as necessary. Each of $`n(n-1)/2`$ angles has a constant or sine-power density with exponent at most $`n-2`$. Use the actual masses of $`2^b`$ equal bins per angle and the midpoint for the update.

At angle boundaries propagate the prefix mass and mass times the fourth tensor power of the current vector. Terminal probabilities are linear in these $`1+n^4`$ coordinates, including bit zero. Inside one angle the transition entries have frequencies up to four. Bin mass is an integral over a translated interval of a trigonometric polynomial of degree at most $n$, hence still has frequencies at most $n$ in the midpoint. The midpoint is an additive function of the two partial binary indices up to a constant. Splitting each exponential across the cut and indexing by **incoming** coordinate and frequency gives ordinary rank at most $`(1+n^4)(2n+9)`$. Sum the outgoing coordinates in the suffix factor. A real table has the same rank over the complex field. Complete independent copies before and after the split only multiply rows and columns. This includes the cut before the terminal bit.

Refine each output bin by independent conditional angle sampling for analysis on both laws. For the target, the resulting rotations are Haar. Replacing the terminal parameter by that computed on the refined rotations costs $`O((T+1)n^2 2^{-b})`$ in one-copy TV by telescoping orthogonal maps. The competitor is refined by postprocessing alone. Thus one-copy TV at most $`2^{-p}`$ implies ideal-experiment TV at most $`\epsilon=2^{1-p}`$ for large $n$. No rotation is a free input to the instrument.

## A second derivation of recovery

All logarithms inside relative entropy are natural. Let $R,S$ be positive semidefinite, $`\mathrm{supp}\,R\subseteq\mathrm{supp}\,S`$, with finite unnormalized traces. Use either finite partial trace or integration of a bounded matrix field with finite-valued prior $S$. Subscript zero denotes reduction. The trace pairing includes integration when applicable. The trace-dual inclusion $\iota$ preserves products and adjoints. Let $`P_R`$ project onto the support, and use inverse and imaginary powers equal to zero on kernels. A zero total mass for $R$ is trivial.

On Hilbert–Schmidt matrices with right support inside $`P_R`$ take $`\Delta H=SHR^{+}`$ with the pseudoinverse on the right. Use $`\psi=\sqrt R`$ and $`C=\sqrt\Delta`$. Use the same definitions on the reduced space. Pointwise diagonalization on the left in $S$ and right in $R$ gives eigenvalues $`s_i/r_j`$ for positive $`r_j`$. The vector $\psi$ has no weight at zero by the support hypothesis. Consequently

```math
-\langle\psi,\log\Delta\,\psi\rangle=D(R\Vert S).
```

Use two maps on reduced matrices with right support in $`P_{R_0}`$,

```math
W H=\iota(HR_0^{-1/2})\sqrt R,\qquad U H=\sqrt S\,\iota(HR_0^{-1/2}).
```

The codomain of $U$ includes **all** right columns. By trace duality $W$ is isometric and $`U^*U=\Delta_0`$. Positivity and zero trace on the complementary projection give $`W\psi_0=\psi`$. Also $`CW H=(UH)P_R`$. The right projection cannot generally be removed.

For $`t\gt0`$ let $`a=(\Delta+tI)^{-1}\psi`$, $`b_0=(\Delta_0+tI)^{-1}\psi_0`$. Then

```math
\langle\psi,a\rangle-\langle\psi_0,b_0\rangle
=\|Ca-Ub_0\|_2^2+t\|a-Wb_0\|_2^2 .
```

Indeed the first squared norms of each pair sum with their weights to the corresponding resolvent forms. The mixed inner products add to $`\langle\psi,Wb_0\rangle`$ because $Ca$ has right support in $`P_R`$. [Lean](i20-check-log.lean) checks this identity on realifications in weak form. This is related to [Carlen and Vershynina, Lemma 2.1](https://arxiv.org/pdf/1710.02409#page=14), with the extra right columns retained here.

Integrate in $t$ on the positive axis. On the left use $`-\log\lambda=\int_0^\infty((\lambda+t)^{-1}-(1+t)^{-1})\,dt`$ on positive spectrum. The identity terms cancel by equality of masses. Absolute integrability after this scalar subtraction follows from the finite spectral mean of $`|\log\lambda|`$, since the nonzero prior eigenvalues have a positive minimum at each finite experiment and $`r|\log r|`$ is bounded near zero. The result is exactly the entropy drop.

Keep the first squared norm on the right. Under $`t=e^v`$ take the Fourier transform in $v$ after multiplying each vector by $`e^{v/2}`$. With transform kernel $`e^{-iuv}`$, $`z=1/2+iu`$, the beta integral gives

```math
\int_0^\infty \frac{t^{-1/2-iu}}{\lambda+t}\,dt
=\pi\,\mathrm{sech}(\pi u)\lambda^{-z}.
```

Each vector separately is square integrable with squared integral equal to the mass by $`\int_0^\infty\lambda(\lambda+t)^{-2}\,dt=1`$ and $`U^*U=\Delta_0`$. For fields one may therefore use the scalar transform on each pointwise spectral term and Plancherel in the product space. The transformed difference after removing the common scalar is

```math
C\Delta^{-z}\psi-U\Delta_0^{-z}\psi_0
=S^{-iu}R^z-\sqrt S\,\iota(S_0^{-z}R_0^z).
```

Both ranges are in the support of $S$. Left multiplication by $`S^{iu}`$ preserves this norm. Plancherel supplies the factor $`1/(2\pi)`$. Thus for the probability measure $`d\mu=(\pi/2)\mathrm{sech}^2(\pi u)\,du`$,

```math
\int\|R^z-S^z\iota(S_0^{-z}R_0^z)\|_2^2\,d\mu
\le D(R\Vert S)-D(R_0\Vert S_0).
```

This proves (1) without a condition-number loss. In the parent's strip proof I also checked the boundary derivative. At zero the support projections disappear from each differentiated trace using $`R=RP_S=R\iota(P_{R_0})`$ and nested reduced supports. The Poisson kernel divided by the interior coordinate tends to $`\pi\,\mathrm{sech}^2(\pi u)`$, and the right-edge defect is half a squared norm. [Junge et al., Theorem 2.1](https://arxiv.org/pdf/1509.07127#page=7) concern fidelity recovery. Here the linear action on complex powers is what matters.

## The actual state fields

The map $`V_z H=S^z\iota(S_0^{-z}H)`$ satisfies $`V_z^*V_z H=P_{S_0}H`$ by direct multiplication and reduction. For a channel use its Stinespring isometry into a larger system followed by partial trace. Apply $`V_z^*`$ to the estimate, then keep diagonal outcome blocks. The resulting forward map on input powers is a contraction depending only on the channel and prior. The reduced target power is unchanged by the support projection.

In the refined simulation let $`R_j(x)`$ be the unnormalized memory density relative to sphere probability after rotation $j$, where $x$ is the current rotated vector. Define $`S_j=\int R_j`$ and $`I_j=\int D(R_j\Vert S_j)`$. Integration gives $`I_j\ge0`$. The first rotation has density at most the inverse minimum Haar bin mass. Each polar bin has a middle half with sine bounded below by a constant times $`2^{-b}`$. Multiplying the bin bounds gives log density at most $`O(n^3 b)`$, still valid after pushing to $x$. Thus $`I_0\le\log d+O(n^3 b)`$ for memory dimension $d$. Later fields are bounded at each finite step by the finite bin updates. A uniform pointwise bound across horizons is unnecessary.

For one step use $R,S$ for its input and primes for its output. On rotation bin $i$ of Haar mass $`w_i`$ set $`A_g(x)=\mathcal C_i(R(x))/w_i`$ and $`B_g=\mathcal C_i(S)/w_i`$ using the actual composite instrument. Then $`R'(y)=\int A_g(g^{-1}y)\,dg`$, $`S'=\int B_g\,dg`$. Insert $`\iint D(A_g(x)\Vert B_g)\,dx\,dg`$. Its drop from the input is the channel loss by scaling both arguments, and its excess over the output is the integration loss after changing variables to $`y=gx`$. In particular the second prior $`B_g`$ does not depend on $y$. The simulated bin probabilities can differ from $`w_i`$.

Choose a step with drop at most $`I_0/T`$ by telescoping. Integrate both recovery errors in the **same** phase law $\mu$, and then select one phase with sum at most twice the mean. Put $`X=R^z,Y=(R')^z,Z_g=A_g^z`$. Taking a channel output block and multiplying by $`w_i^{-z}`$ defines $`L_g`$. Its squared scaling cancels the Haar mass. Write $`C_g H=B_g^z(S')^{-z}H`$. In sphere and Haar squared norms this gives

```math
\|Z_g(x)-L_g X(x)\|_2^2+\|Z_g(x)-C_g Y(gx)\|_2^2
\le\delta=O((\log d+n^3 b)/T),\qquad
\int C_g^*C_g\,dg=\Pi .
```

Here $\Pi$ projects onto matrices with range in the support of $S'$. The estimate is integrated in $g,x$. Neither linear map varies with $x$.

## Rotation and the remaining measurement

Let $`L=\lfloor 2^{p/1000}\rfloor`$ and let $P$ project onto sphere harmonics above degree $L$. Their minimum complex dimension per degree is

```math
H=\binom{n+L}{n-1}-\binom{n+L-2}{n-1}
\ge\binom{n+L-1}{n-2}\ge 2^{np/2000}.
```

The last inequality follows already from $`(L/(n-2))^{n-2}`$ for large $n$. Use [Dai and Xu v1, Theorem 1.3 and Corollary 1.4](https://arxiv.org/pdf/1304.2585v1#page=3) for decomposition and dimensions and [Theorem 7.2](https://arxiv.org/pdf/1304.2585v1#page=18) for irreducibility. Over the complex field the stabilizer-fixed harmonic line is still one dimensional by the Laplacian recursion. Any invariant projection takes the evaluation vector at a pole to a scalar multiple of that vector. The scalar is the same at every pole by transitivity, and evaluation vectors span. Distinct degrees have distinct dimensions.

The entries of $PX$ span a space $V$ of dimension at most $`d^2`$. The Haar average of the conjugated orthogonal projection onto $V$ has trace at most $`d^2`$, is positive, commutes with rotations and hence has operator norm at most $`d^2/H`$ on high degrees. Indeed each degree receives a scalar and no distinct degrees intertwine. This works for unrestricted $V$ by taking the trace in an orthonormal harmonic basis and summing nonnegative terms. Consequently projecting the entries of $`(PY)(g\,\cdot)`$ onto $V$ costs at most $`d^2/H`$ in mean squared norm since $`\|Y\|_2^2=1`$.

The maps $`C_g`$ can still be very large. Remove rotations with squared operator norm above $`d^2/\gamma`$, $`\gamma=2^{-p}`$. Their Haar probability is at most $\gamma$ by the trace of $\Pi$. Their **simulated** probability is at most $`\gamma+\epsilon`$ by TV, and is exactly the squared mass of $`Z_g`$ there. On those rotations the squared mass of $`C_g(PY)(gx)`$ costs at most $`2(\gamma+\epsilon)+2\delta`$. On the remainder its projection onto $V$ costs at most $`d^4/(\gamma H)`$, by first projecting the input in the function coordinate. Its orthogonal part costs at most $`2\delta`$ by comparison to $`L_g(PX)`$. Matrices act on entries and commute with function projections, while $P$ commutes with rotations. Integrating the full squared mass gives $`\|PY\|_2^2`$ by $\Pi$ and invariance. With $`d\le 2^{np/20000}`$,

```math
\|PY\|_2^2\le 4\delta+2(\gamma+\epsilon)+2^{p-3np/10000}=O(2^{-p}).
```

The last term is small for all sufficiently large $n$. The dimension counts the memory matrix entries, regardless of the number of channel outcomes or the environment.

All remaining rotations $h$ and the bit form a POVM density on the current state. Compose the future instrument adjoints on the identity and divide by the product of refined bin masses. Then $`\sum_a\int E_{h,a}\,dh=I`$. With $`k_h`$ their ordered rotation product, the actual joint density for bit one is $`\|E_{h,1}^{1/2}Y(y)\|_2^2`$, compared to ideal $`f(k_h y)`$ in integrated absolute error at most $`2\epsilon`$. This uses unnormalized current memory. Replacing $Y$ by $`(I-P)Y`$ costs at most $`2\|PY\|_2`$ by Cauchy–Schwarz and completeness over **all** future outcomes. Some fixed $h$ has sphere absolute integral error $`O(2^{-p/2})`$. Rotate back by $`k_h`$ and separate real and imaginary entries. The simulator would produce an approximation to $f$ by a sum of squares of polynomials of degree at most $L$. There is no division by a rare simulated history.

## Independent quartic test

Define a functional $\Lambda$ on homogeneous degree-four polynomials in $u,v$. Set the pure fourth moments to six, products of two different squares within one triple to one, and $`\Lambda(u_i u_j v_i v_j)=1`$ for distinct indices. Give $`u_i^2v_j^2`$ values $`1,1/2,2`$ according as $`j-i`$ is $`0,1,2`$ modulo three. All other moments vanish.

On the 21 homogeneous quadratics the moment matrix is PSD. The six squares give diagonal six and absolute off-diagonal row sum $`2+1+1/2+2=11/2`$. The terms $`u_i u_j,v_i v_j`$ form all-ones two-by-two blocks. The three $`u_i v_i`$ give an all-ones block. Each opposite pair $`u_i v_j,u_j v_i`$ gives diagonals one half and two, off-diagonal one. These blocks exhaust the basis. Yet

```math
\Lambda(F)=3+3/2-6=-3/2.
```

To test approximation, suppose a sum of squares as above has sphere absolute integral error at most $`n^{-2}L^{-100}`$. Set $`a=1/(4\sqrt n)`$ and the first six coordinates to $at$ on the unit cube $`[-1,1]^6`$. The density there is bounded below by an absolute constant. Its radial factor $`(1-a^2\|t\|^2)^{(n-8)/2}`$ stays bounded below and $`a^6\Gamma(n/2)/\Gamma((n-6)/2)`$ is bounded above and below by positive constants. Average over the remaining sphere direction. Powers of its radius split into even and odd parts, with cross terms vanishing by sign symmetry. Multiplying by $`4/a^4`$ yields a polynomial

```math
G(t)=\|A(t)\|^2+(1-a^2\|t\|^2)\|B(t)\|^2,\qquad
\int_{[-1,1]^6}|G-F|\le O(L^{-100}).
```

Vector coefficients can live in the finite span of their direction functions. The radial coefficient stays above a fixed positive constant. For the difference of degree at most $`2L`$, Markov on each coordinate gives at least half the maximum absolute value on a one-sided box of side $`c_0/L^2`$ inside the cube. Thus the supremum error is $`O(L^{-88})`$. Both vector polynomials are uniformly bounded. Put $`Z=(A,\sqrt{1-a^2\|t\|^2}\,B)`$ and denote its homogeneous Taylor terms at zero by $`Z_j`$.

Use coefficient norms in these fixed six variables through order four. Iterated Markov gives $`O(L^{-88+2j})`$ on each Taylor part of degree $j$ of $`G-F`$. Applied after testing against unit vectors it gives $`\|Z_j\|=O(L^{2j})`$ since the radial square root has uniformly bounded derivatives through order four. The constant term also gives $`\|Z_0\|=O(L^{-44})`$. In the quadratic part of $G$, each diagonal coefficient of $`\|Z_1\|^2`$ is bounded by $`O(L^{-84})+O(L^{-44}L^4)`$ after subtracting the constant-times-quadratic term. Hence $`\|Z_1\|=O(L^{-20})`$. The quartic part gives

```math
F=\|Z_2\|^2+O(L^{-80}+L^{-20}L^6+L^{-44}L^8)
```

coefficientwise. Applying the fixed functional contradicts $`\Lambda(F)=-3/2`$ for large $L$. This is uniform in the number of summands and the ambient dimension. At the chosen cutoff $`2^{-p/2}=o(n^{-2}L^{-100})`$, ruling out the proposed simulator.

## Quantifiers and checks

The one-copy conclusion holds from every memory state and for every time-dependent schedule of the given width. At each common positive history the next target copy is independent and the competitor starts in a normalized state of the allowed dimension. Conditional affinity is at most $`1-2^{-2p}/2`$ by the TV bound and Cauchy–Schwarz. Null histories contribute zero. Iteration over $J$ copies bounds overlap above by $`\exp(-2^{2p-1})`$. In particular no repeated step needs to reuse a channel, a recovery map or a favorable phase.

The length $`N=J((T+1)bn(n-1)/2+1)`$ has $`\log_2 N=7p+O(\log p)`$. Taking $`p=n^5`$ proves the stated result. The checked bounds are uniform for $`p\ge n^5`$. For a horizon $M$ and ceiling $`r_M`$ along a divergent subsequence, take $`p=\lfloor(\log_2 M)/8\rfloor`$ and $`n=\lfloor\min(p,r_M/C)^{1/5}\rfloor`$ with $C$ covering the rank bound. Then $`N\le M`$ eventually, and padding with deterministic zeros changes neither the rank upper bound nor the lower bound by marginalization. This gives the parent's worst-case log dimension lower bound $`\Omega(\log M\cdot\min(\log M,r_M)^{1/5})`$. The [fixed-rank upper bound](i20-rank-realization-cost.md) gives the converse for bounded ceilings at fixed positive error. [Spacing](i20-rank-spacing.md) `dd45963fc` holds rank fixed while varying errors. [Stationarity](i20-rank-stationary.md) `895f317ad` excludes fixed width at constant rank. The present family has exact cuts and varies by horizon. There is no stationary or algorithmic claim.

[Python](i20-check-log.py) verifies the moment matrix by exact symmetric elimination, rank 13 and functional value $`-3/2`$. For complex singular input and prior matrices of ranks two and four on dimension six, it numerically compares partial-trace losses with both log-resolvent integrals and the averaged complex-power error. Three seeds agreed within $`10^{-8}`$. In each case omitting the extra right columns would lose more than 0.11 of the squared integral in absolute units. These quadratures are diagnostics. [Lean](i20-check-log.lean) verifies the weak resolvent norm identity, reporting `propext`, `Classical.choice` and `Quot.sound`. The parent checks at `c3cbb7ac5` replayed successfully. The matrix instantiation, integral transforms, representation theory, statistical comparison and approximation bounds are handwritten. No priority finding.

```sh
python3.13 -B metrics/information-dec20/i20-check-log.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-log.lean)
```
