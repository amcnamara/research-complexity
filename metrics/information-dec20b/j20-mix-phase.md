# Bounded quantum generation of the positive sign law

MIX · `j20-mix-phase` · start `a3b5a518d` · 20 December 2026. Hand proof with partial Lean, exact integer and numerical controls. Independent review and priority open.

## Same law, order, horizon and error

Take the [fully supported law](j20-mix-exact-cuts.md#defining-and-factoring-the-law) at `a3b5a518d`. On $`N=2mr`$ signs there are $`m\ge2`$ pairs of groups of $`r\ge m^2`$ signs. Use the specified order of contiguous groups, first one side then the other. One sign is emitted at a time with no access to earlier outputs. Both models allow an externally given time index and transitions depending on time, horizon and the known law. Every persistent control counts. A quantum step is an instrument on the paid memory with two output letters. A classical step jointly samples a sign and the next state using fresh independent coins.

For $`n=m^{16}`$ let $`D=n^{2m}`$. The **same** target $`P^*`$ admits

* exact generation with algebraic complex instruments of dimension $D$, or real algebraic instruments of dimension $2D$,
* whole-word TV at most any $`0\lt\eta\lt1`$ with real rational instruments of dimension $2D$ having entry bit lengths $`O(\log(DN/\eta))`$ in their Kraus lists.

In both cases the log dimension is $`O(m\log m)`$ independent of $r$. The tables may grow with the horizon. No classical label, phase estimate, grid point, random seed, time counter or previous sign persists outside the counted state. There is no runtime postselection.

By [the fixed-rank consequence](j20-mix-exact-cuts.md#fixed-rank-growing-horizon) of the [checked sign obstruction](j20-check-stream.md) at `e457f65db`, for each fixed whole-word error below one and each sufficiently large fixed $m$, the required classical state count is unbounded as $r$ increases. This comparison relies on the separate construction of `a3b5a518d`. Its rank bound permits an exact classical factorization across every individual sign partition. The new statement concerns a generator that updates across **all** times.

### Prior information and conversion

The initial checkpoint predicted the dimension using the earlier law's squared trigonometric polynomials and the supervisor's suggestion to carry phase registers and absorb a terminal measurement. Possible failures included retaining the grid, conditioning on a singular effect, or paying dimension growing with the horizon to achieve finite precision. The [rational terminal-filter construction](j20-synth-condition.md) at `a848740f3` handles singular effects but its general exact rational dimension bound includes the input bit budget. Here the positive floor gives a uniform spectral bound, and we round **after** compiling the instrument. For related terminology see [Microscopic biasing of discrete-time quantum trajectories, v2, Section IV, (11)](https://arxiv.org/pdf/2007.15659v2#page=4), which describes a discrete Doob transform for a long-time tilted counting law. We need the finite terminal weight at the specified horizon. We give the complete conversion.

## The terminal weight has a small phase representation

Restate the finite law. Take $`q=4n`$, $`L=8m\lceil\sqrt r\rceil`$ and $`\lambda=m^{-3}`$. For phase $t$ and label $j$ modulo $q$ put

```math
 p_t(j)=\frac1{nq}\left|\sum_{a=0}^{n-1}e^{2\pi i a(t-j/q)}\right|^2,\qquad H_t=p_t*p_0 .
```

The convolution is circular. For each full word $x$ with group sums $`X_g`$, draw independently $`l_g\sim H_{X_g/L}`$. Decode $`z(j)=(L/\sqrt r)\langle j/q\rangle`$ with representative in $`[-1/2,1/2)`$. Define

```math
 f(l)=\lambda+{\bf1}\left\{\left|\sum_{i=1}^m z(l_i)z(l_{m+i})\right|\le m^{-1/2}\right\}, \qquad g(x)=\mathbb E[f(l)\mid x],\qquad P^*(x)=2^{-N}g(x)/\mathbb E_U g ,
```

where $U$ is the fair law. All labels in this calculation can be eliminated before deployment.

Use one register with basis $`0,\ldots,n-1`$ per group, initialized in the uniform unit vector. Let $`\psi`$ denote the tensor product of these vectors. For sign $`a=\pm1`$ at position $t$ in group $g$, let $`U_{t,a}`$ multiply coordinate $k$ of that register by $`\exp(2\pi i a k/L)`$ and act as the identity elsewhere. The trial matrices are $`A_{t,a}=U_{t,a}/\sqrt2`$. Their paths have uniform probabilities, and the normalized vector on a word has in each register the entries $`\exp(2\pi i k X_g/L)/\sqrt n`$.

The vectors $`v_j`$ with coordinates $`\exp(2\pi i k j/q)/\sqrt q`$ give a rank-one measurement with $`\sum_j v_j v_j^*=I`$ by the finite geometric sum. At the normalized path vector their product measurement has independent probabilities $`p_{X_g/L}(j_g)`$. Write $`v_{\mathbf j}`$ for the tensor product. Set

```math
 b_{\mathbf j}=\sum_{\mathbf h} f(\mathbf j+\mathbf h)\prod_g p_0(h_g), \qquad E_N=\sum_{\mathbf j} b_{\mathbf j} v_{\mathbf j}v_{\mathbf j}^*, \qquad \lambda I\preceq E_N\preceq(1+\lambda)I.
```

This operator is a terminal **weight**. To use it as an acceptance effect one could divide by $`1+\lambda`$, which cancels in normalization. By construction its expectation at the normalized path vector is $`g(x)`$. The two label arrays occur only in the offline sum.

## Compiling the ordered path into sign instruments

Recurse backward and define

```math
 E_{t-1}=\sum_{a=\pm1} A_{t,a}^* E_t A_{t,a},\qquad G_t=E_t^{1/2},\qquad B_{t,a}=G_t A_{t,a}G_{t-1}^{-1}.
```

The same spectral interval holds at every time because the update is an average of unitary conjugations. No arbitrary choice on a null space is needed. The new instrument satisfies $`\sum_a B_{t,a}^*B_{t,a}=I`$ by substitution. Start it in $`G_0\psi/\|G_0\psi\|`$. Its probability of $x$ is

```math
 \frac{\|B_{N,x_N}\cdots B_{1,x_1}G_0\psi\|^2}{\|G_0\psi\|^2} =\frac{\|G_N A_{N,x_N}\cdots A_{1,x_1}\psi\|^2}{\|G_0\psi\|^2} =\frac{2^{-N}g(x)}{\mathbb E_U g}.
```

The intermediate factors cancel and the denominator follows by the backward recursion. Thus it suffices to apply these $N$ instruments, emitting their letters directly. The exact entries are algebraic since the phases are roots of unity and positive square roots of positive definite algebraic matrices can be expressed using their spectral projections. Writing real and imaginary parts of vectors as two real blocks and using the corresponding real block matrices preserves multiplication, adjoints as transposes and vector norms. This gives the real implementation.

**Singular control.** For another nonnegative weight with nonzero total mass one may use the pseudoinverse of $`G_{t-1}`$. On its kernel every $`G_t A_{t,a}`$ vanishes by the sum-of-squares identity. Thus the telescoping still holds on reachable vectors and the instrument Gram sum is the projection onto the support of $`G_{t-1}`$. Add the complementary projector as a separate Kraus operator assigned to one sign. It annihilates the reachable state. This recovers the [support calculation](j20-synth-condition.md#the-conditioning-operation) and does not extend the following conditioning estimate to an arbitrarily ill-conditioned input.

## Rational deployment at the same real dimension

Put $`d=2D`$. Stack the two real Kraus blocks of a step into an isometry $V$ of size $2d$ by $d$. Include the initial unit vector as an additional isometry from one dimension with only one output block. Set $`\gamma=\eta/(8(N+1))`$. Replace $`(1-\gamma)V`$ by a dyadic matrix $Y$ of entry error at most $`\gamma/(100d^2)`$, using a common denominator $`2^p`$ with $`p=O(\log(d/\gamma))`$. Then

```math
 \|Y-(1-\gamma)V\|_{\rm op}\le \gamma/(50d),\qquad \|Y-V\|_{\rm op}\le2\gamma.
```

Use the Frobenius bound for the first inequality. Every singular value of $Y$ lies in $`[1-2\gamma,1]`$. The defect $`R=I-Y^\top Y`$ therefore satisfies $`0\preceq R\preceq4\gamma I`$. More precisely its distance in operator norm from $`(2\gamma-\gamma^2)I`$ is at most $`3\gamma/(50d)`$ by expansion. Every row has absolute entry error sum at most $`3\gamma/50`$, giving strict diagonal dominance.

For $`i\lt j`$ take the outer product of $`e_i+\mathrm{sign}(R_{ij})e_j`$ with itself at weight $`|R_{ij}|`$, omitting zeros. The residual after these terms is diagonal nonnegative. Each weight, including each diagonal remainder, has denominator dividing $`2^{2p}`$. Expand the numerator in binary, writing each even power of two as one integer square and each odd power as two, then divide the roots by $`2^p`$. This gives a decomposition $`R=\sum_l u_l u_l^\top`$ with $`O(d^2 p)`$ rational vectors of at most two nonzeros and $`O(p)`$ bits per entry.

Use the blocks of $Y$ as the main Kraus operators. Add reset Kraus operators $`e_1 u_l^\top`$ to one output block. This restores exact completeness and keeps the memory dimension $d$. The tag of a reset is discarded immediately. For initialization the same prescription gives a trace-one rational density from a scalar input. This avoids rounding a normalized vector and assuming the rounded vector still has norm one.

For a positive input $`\rho`$ of trace one, the unmeasured stacks differ in trace norm by at most

```math
 \|Y\rho Y^\top -V\rho V^\top\|_1 \le (\|Y\|_{\rm op}+\|V\|_{\rm op})\|Y-V\|_{\rm op}\le4\gamma .
```

Separating the output blocks is trace-norm contractive. The reset contributes at most $`\mathrm{Tr}(\rho R)\le4\gamma`$. The same bound applies with trace weights to a classical mixture over earlier outputs. Summing over the preparation and $N$ steps by contractivity gives trace norm at most $`8(N+1)\gamma`$ and hence whole-word TV at most $`\eta`$. No horizon-dependent hidden labels are required.

### Description and accuracy

Using the sparse reset description gives $`O((N+1)d^2 p^2)`$ bits of tables including indices. This is polynomial in the explicit horizon, dimension and $`\log(1/\eta)`$, without a claim of a horizon-independent description or synthesis over fixed gates. Here are details that allow the dyadic choices to be made without a spectral gap between distinct eigenvalues.

* There are $`q^{2m}\le D^2`$ grid outcomes since $`q=4n`$ and $`n\ge4`$. The test on decoded scores uses rational multiples of $`L^2/r`$ and comparison with $`1/\sqrt m`$, decidable by squaring nonnegative quantities. Approximate the required roots of unity by elementary power series on bounded arguments. For example obtain $`\pi`$ from $`16\arctan(1/5)-4\arctan(1/239)`$ and use the exponential series after reducing angles. The sums for $`E_N`$ have polynomially many bounded factors and terms in $D$. The backward update is entrywise multiplication by a cosine of a phase difference in the basis of the registers, so errors from approximating these bounded factors and entries accumulate at most polynomially in $`N,D`$ at adequate precision.
* Normalize each $`E_t`$ by two. The eigenvalues of $`I-E_t/2`$ lie in $`[0,1-\lambda/2]`$. For an inverse square root, use the binomial series with coefficients $`\binom{2j}{j}/4^j\le1`$ at this matrix. For rational symmetric approximants within $`\lambda/4`$ in operator norm to the normalized matrix, the same series has tail bounded after degree $k$ by $`4(1-\lambda/4)^{k+1}/\lambda`$. The change due to perturbation is at most $`16/\lambda^2`$ times the operator error by telescoping powers and summing the geometric derivative. Obtain square roots by multiplication. The scalar normalization at initialization has squared norm at least $`\lambda`$ and can be treated the same way.
* These bounds permit precision polynomial in $`N,D,\log(1/\eta)`$, including guard digits before rounding. For instance one can use dyadic approximants to the phase and terminal entries, carry the backward products and truncated series by exact rational arithmetic and round only at the final dyadic grid. Common power-of-two denominators grow in bit length at most linearly with the degree of these products, which is polynomial in the displayed parameters. Use half of the allowed entry error for preliminary approximation and half for the grid. None of this requires rounding to a particular nearest value at an exact tie.

## Transfer and limits

The quantity used for the upper bound is the product of the phase register sizes, read from the finite trigonometric representation. Reordering signs or exchanging mates changes the sequence of updates while preserving this product. In independent parallel tasks tensor the memories, multiplying dimensions and adding whole-word error bounds. In series the externally fixed schedule permits reinitialization and reuse at the larger dimension. No external record of the earlier outputs is needed. A product lower bound cannot follow from this accounting when the tasks are serial.

The [checked interval decoder](j20-check-decoder.md) for `17a669243` permits polynomial dependence on $N$ and exponential dependence on nonnegative cut rank. It learns from additional conditional examples. Here the law is supplied and the paid quantum dimension depends on the finite phase representation alone. This does not convert arbitrary low-rank data to a small quantum generator or bound the optimal quantum dimension from below. The classical comparison allows arbitrary precision as well. It uses the same observations and the same one-sign clock at fixed TV. Neither model receives an oracle for a group sum.

## Checks

* [Python with NumPy](j20-mix-phase.py), run with `python3.13 -B metrics/information-dec20b/j20-mix-phase.py`. Small grids replace the large theoretical sizes. On 832 words including two rank-one singular terminal controls, direct scoring and compiled generation differed by less than $`5.4\cdot10^{-14}`$ in numerical TV. The two floored runs also exercised dyadic correction at budget $`0.01`$, with numerical TV below $`0.00035`$. Integer arithmetic verified the Gram defect decompositions with 67,750 reset squares. Matrix square roots and trajectory probabilities in this test are floating point.
* [Lean](j20-mix-phase.lean) verifies full-rank instrument normalization, the ordered matrix cancellation and a scalar singular-value deficit bound with standard axioms at trust zero. The Fourier identity, spectral estimates, rounding and bit accounting are handwritten. The separation inherits the lower-bound premises above.
