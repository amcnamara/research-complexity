# Output noise makes finite dependence sufficient at bounded ordinary rank

RANK · `j20-rank-output-noise` · 20 December 2026 · start `86acc4366`. Hand proof. Independent review and priority open.

## Result

Take $P$ to be a law on $N$ ordered letters of alphabet size $q$. Suppose every full prefix versus suffix probability matrix has **ordinary real rank** at most $r$. Suppose also that past and future are independent whenever at least $`g\ge1`$ intervening letters are omitted. Replace each letter independently by a fresh uniform letter with probability $`\tau\in(0,1]`$, obtaining $`P_\tau`$. Write $`c=(\tau/q)^g`$.

**Scalar approximation.** For whole-word TV tolerance $`0\lt\varepsilon\lt1`$, one normalized real scalar Born amplitude exists in chronological order with
```math
 \mathrm{TV}(P_\tau,\phi^2)\le\varepsilon,\qquad
 \mathrm{bond}(\phi)\le\binom{L+r-1}{r-1},\qquad
 L=\left\lceil\frac{\log(3\sqrt{N q^g}/\varepsilon)}{2\sqrt c}\right\rceil .
 \qquad (1)
```
Here $`\log`$ is natural. Thus fixed $`q,g,r,\tau`$ give polylogarithmic width. The cores may depend on position and horizon.

**Classical realization.** There is also an **exact** classical generator of the noisy law with at most
```math
 (5+20/c^2)^{r-1}\sum_{i=0}^{g-1}q^i
 \qquad (2)
```
states, including all partial blocks. Transitions emit a letter and update the state jointly. They may vary in time for a finite law. For one stationary process satisfying the hypotheses at all lengths, one time-independent finite hidden Markov model with this bound works for all lengths, with a stationary initial distribution.

Both statements are existence results with unrestricted precision and knowledge of the law. They need no positive extension of a supplied signed representation and no nonnegative rank hypothesis. Neither claims that a state description can be found efficiently from samples.

**Application.** A fixed instrument on dimension $h$ with depolarizing sum $`X\mapsto\mathrm{tr}(X)I/h`$ has $`g=1`$ since summing one observation resets it. The prefix state paired with the suffix effect gives $`r\le h^2`$ by real dimension of Hermitian matrices, or $`r\le h(h+1)/2`$ in the real symmetric case. Thus **any fixed positive replacement rate eliminates the superpolylogarithmic obstruction** for these sources, including the instrument of [the stationary construction](j20-rank-homogeneous.md) `98fac7567`. This upper bound is independent of that note's lower bound.

Full-rank positive measurement effects on the two legs of maximally entangled edge pairs suffice even without explicitly adding noise. If each effect $`E_a`$ dominates $`(\tau/q)I`$ for some $`0\lt\tau\lt1`$, the effects $`(E_a-(\tau/q)I)/(1-\tau)`$ form a measurement. Measuring that way and replacing independently gives the supplied law by multilinearity. The clean process still has the same gap and rank bounds by the edge contraction. The condition is on the **joint effects**, stronger than positivity of one-letter probabilities.

## A normalized table at a cut

At a cut write the noisy word as $`uaw`$ where $u$ is the prefix, $a$ comprises the next $`j=\min(g,N-|u|)`$ letters and $w$ is the remainder. Use the marginals $`\mu(u)`$ and $`\nu(w)`$ of $`P_\tau`$, including the unit mass if $w$ is empty. They are positive. Define
```math
 X_{u,aw}=\frac{P_\tau(uaw)}{\mu(u)\nu(w)}
           =P_\tau(a\mid u,w)\in[c,1] .
 \qquad (3)
```
Independence across the gap survives the separate channels on either side. Replacing the entire intervening string contributes $`(\tau/q)^j`$ to this conditional probability, since the replacement coins in that string are independent of both sides. Multiplying a cut table on the left and right by the local channels does not raise rank. The division in (3) only rescales rows and columns, so $X$ has rank at most $r$. Its rows have affine dimension at most $`r-1`$ because summing over $a$ for any one $w$ gives one.

### Square root on the interval

For $`c=1`$ use the constant one. Otherwise set $`\rho=(1-\sqrt c)/(1+\sqrt c)`$. The parametrization
```math
 x=\frac{(1+\sqrt c)^2}{4}|1+\rho e^{i\theta}|^2
```
covers $`[c,1]`$. Truncate the binomial series of $`(1+z)^{1/2}`$ at degree $L$, obtaining $`p_L(z)`$. The sum of the absolute coefficients of positive degrees is one by the expansion of $`1-\sqrt{1-z}`$ with positive coefficients and monotone convergence at one. Hence at $`z=\rho e^{i\theta}`$ the tail has modulus at most $`\rho^{L+1}`$, and the partial sum and full sum have modulus at most two. In fact the latter is at most $`\sqrt{1+\rho}`$. The product
```math
 \frac{1+\sqrt c}{2}\,|p_L(\rho e^{i\theta})|^2
```
is a real polynomial in $x$ of degree at most $L$, since its Fourier modes occur in equal opposite pairs through order $L$ and $`\cos\theta`$ is affine in $x$. Its error for $`\sqrt x`$ is at most
```math
 \frac{2+\sqrt{1+\rho}}{1+\rho}\rho^{L+1}
 \le 3e^{-2\sqrt c(L+1)}.
 \qquad (4)
```
Indeed $`(1+\sqrt c)/2=1/(1+\rho)`$ and $`\log((1+t)/(1-t))\ge 2t`$ on $`[0,1)`$ by differentiation.

Use this polynomial entrywise on $X$, multiplying by $`\sqrt{\mu(u)\nu(w)}`$. In affine coordinates of the row each column is a polynomial of total degree at most $L$ before the marginal factors. One outer product per monomial gives the rank in (1). The squared Frobenius error against $`\sqrt{P_\tau}`$ is at most $`9q^j e^{-4\sqrt c(L+1)}\le\varepsilon^2/N`$ since the sum of the squared marginal factors is $`q^j`$.


### One common train

For each cut choose the left column space $`V_t`$ of this root approximation. Starting with scalar $`U_0`$, take $`U_t`$ to be the image of $`V_t`$ under orthogonal projection onto $`U_{t-1}\otimes\mathbb R^q`$. Extend the corresponding projections to the full length with identity on the remaining letters. Their ranges are nested. Each space discarded at step $t$ is orthogonal to the original $`V_t`$ extended over the suffix, since its vectors already lie in the previous range. Hence its squared share of the true unit root is at most $`\varepsilon^2/N`$. Orthogonality sums these losses to at most $`\varepsilon^2`$. Project the root onto the final space and normalize. Its inner product with the true root is at least $`\sqrt{1-\varepsilon^2}`$. Taking absolute values only increases the inner product, so Cauchy–Schwarz on the difference of squared roots gives TV at most $`\varepsilon`$. Expansion in the nested orthonormal bases gives one train of the claimed width. This includes $`N=1`$ with no internal cuts.

## Exact classical states from the same gap

Use **clean** conditional future laws as states in this argument. Initially consider finite $N$ and pad by independent deterministic letters to a multiple of $g$ when necessary. Noisy padding can be dropped after generation. It preserves all required ranks and independence. At block boundaries let $`K_t`$ be the convex hull of the clean future laws conditional on positive clean prefixes of length $t$. The unconditioned future law $`\pi_t`$ lies in its relative interior, since it gives positive weight to every such conditional law. The dimension is at most $`r-1`$ by row normalization. At the end there is just the unit mass on an empty suffix.

For $`x\in K_t`$ and any observed block $a$ of $g$ noisy letters let $`B_a x`$ be the unnormalized law of the **clean** remaining future,
```math
 (B_a x)(w)=\sum_{v} W(a\mid v)x(vw)
```
where $W$ is the replacement channel on blocks. Each $`x(v\,\cdot)`$ is in the cone generated by $`K_{t+g}`$, including zero. Their sum is $`\pi_{t+g}`$ by independence across the gap. Since $`c\le W(a\mid v)\le1`$,
```math
 c\pi\preceq B_a x\preceq\pi,\qquad
 \pi=\pi_{t+g},\qquad K=K_{t+g}.
 \qquad (5)
```
Here an inequality means that the difference is in the cone of $K$. This is stronger than coordinatewise comparison. If $p$ is the mass of $`B_a x`$ and $`z=B_a x/p`$, then $`c\le p\le1`$ and (5) gives $`c\pi\preceq z`$ and $`cz\preceq\pi`$.

### A uniform inner polytope

Write $`S=(K-\pi)\cap(\pi-K)`$ in the translation space of $K$. This is the symmetric unit ball of a norm there, also allowing dimension zero. Every possible updated $z$ satisfies
```math
 z+cS\subset K,\qquad z-\pi\in c^{-1}S .
 \qquad (6)
```
Indeed $`z+cs=(z-c\pi)+c(\pi+s)`$ for $`s\in S`$ is a cone element of mass one. Also $`\pi+c(z-\pi)`$ is a convex combination, and $`\pi-c(z-\pi)=(\pi-cz)+c\pi`$ belongs to $K$. Both assertions include $`z=\pi`$.

In dimension $`m\le r-1`$, choose a maximal set of centers among the possible $z$ and $`\pi`$ mutually more than $`c/2`$ apart in this norm. There are at most $`(1+4/c^2)^m`$ by placing disjoint balls of radius $`c/4`$ inside the ball of radius $`c^{-1}+c/4`$. Independently choose a $`1/2`$-net of $S$ inside itself with at most $`5^m`$ points by the same argument. Its convex hull contains $`S/2`$, since the maximum of any linear functional on the net is at least half its maximum on $S$. At each center place the translated net scaled by $c$. By (6) these points lie in $K$. Their convex hull contains every possible update and $`\pi`$. In dimension zero use one point. This proves the bound **without** a Euclidean interior radius or minimum history probability.

For each selected point at the preceding boundary use the corresponding block probabilities $p$ and write every normalized update as a convex combination of the new points. Output the block and transition with those weights. At the initial boundary start with the unconditional law. Linearity of the update on unnormalized laws proves the output law exactly by induction. To emit one letter at a time, on the first letter store the chosen destination and the unissued tail of the block. Count the destination once for each possible remaining string of length zero through $`g-1`$. This gives (2) with no free persistent randomness or counter.

### One stationary model

For a stationary infinite process take a single closed hull $K$ of conditional futures after all finite positive prefixes, including the empty prefix. To see the dimension bound, every finite matrix of joint probabilities $`P(uv)`$ on variable lengths has rank at most $r$. Indeed pad prefixes to a common length on the left and suffixes to a common length on the right, summing over all extensions. Stationarity identifies the result with the variable-length entries. Thus the normalized rows, now functions on all future words, have affine dimension at most $`r-1`$. Finite coordinate evaluations identify their span with a finite-dimensional space and bounded coordinates give compactness of the closed hull. Prefix consistency, positivity and normalization hold in the closure.

The unconditioned future $`\pi`$ is in the relative interior. If a linear functional is maximized there, stationarity expresses $`\pi`$ at each length as a positive mixture of every conditional row at that length, so all rows attain that maximum. The functional is constant on $K$. Slicing at a block and the gap identity extend by continuity from the rows to all of $K$. The cone of $K$ is closed by compactness and the mass-one normalization. Thus use the same (5) and (6) at every block and the same finite transitions, including the states for partial blocks. The initial mixture for $`\pi`$ generates the required stationary observation law. For a stationary hidden initialization take a limit point of the Cesàro averages of its successive hidden distributions. This is stationary by telescoping. Each distribution in the average gives the same future output law by stationarity of observations, so the limit does too.


## What depends on the noise scale

At fixed $`r,g,q`$, (1) still gives polylogarithmic width for inverse-polylogarithmic replacement rates. For an obstruction at smaller rates the following **conditional** test is useful. It does not presume the lower bound of the stationary example.

Suppose that in every window of length $`\ell`$, for any positive past, a fixed event $E$ has probability at least $p$ and its conditional law on the window is the same law $B$. Suppose $B$ is at TV distance at least $`\xi`$ from the conditional law on $E$ of every chronological complex train of width $d$ with terminal vector of dimension at most $d$ that assigns positive mass to $E$. Then
```math
 \ell\tau\le p\xi/4
 \quad\Longrightarrow\quad
 \mathrm{TV}(P_\tau,|\phi|^2)\ge
 1-\exp\bigl(-\lfloor N/\ell\rfloor p\xi^2/16\bigr)
 \qquad (7)
```
for any normalized scalar proposal of that width. Assume $`0\lt p,\xi\le1`$. Given a noisy past, the clean window law mixes the original conditional laws with posterior weights, preserving the event premise. Coupling the window to its replacement version costs TV at most $`\ell\tau`$. Thus the noisy event has mass at least $`p/2`$ and its conditional law differs from $B$ by at most $`2\ell\tau/p`$ in TV, by subtracting event numerators and normalizations separately. A scalar proposal after fixing its past and summing its future has a terminal vector of size at most $d$ by taking a square root of the future Gram matrix. On $E$ its conditional affinity squared with the noisy target is at most $`1-\xi^2/4`$, or use zero if the proposal misses $E$. Cauchy–Schwarz on the two cells bounds the full conditional squared affinity by $`1-p\xi^2/8`$. Multiplying along windows gives (7), since TV is at least one minus affinity.

In particular, **if** one source has this test for every large $k$ with $`\ell,\log(1/p),\log(1/\xi)\le A k^7`$ and $`d\ge 2^{k-2}`$, then replacement at $`\tau_N=\exp(-(\log\log N)^8)`$ still forces more than every polylogarithmic width. Take $`k=\lfloor b(\log\log N)^{8/7}\rfloor`$ with $`2Ab^7\lt1`$. The premise of (7) holds eventually, its exponent magnitude diverges and $`k/\log\log N`$ diverges. This is a local comparison even though $`N\tau_N`$ tends to infinity. No sharp threshold follows.

**Instantiation after independent parent verification.** Use [the homogeneous construction, (3), (6) and (8)](j20-rank-homogeneous.md) `98fac7567` and its [independent cylinder check](j20-check-homogeneous.md) `18f9790b0`. For each large $k$ take its fixed code event with $`p=2^{-20\ell}/4`$, using scale $`2^{-10}`$. Its conditional law is independent of the incoming state by the first reset. Code tuples and grouped letters are in bijection. After restricting any terminal-vector proposal to that event, multiplying its matrices along each prescribed codeword gives a train of the same width on the grouped letters. Its distance from the unrounded target is at least $`2^{-b_0}`$ with $`b_0=10^7 k^5((100000+1)k+2)`$. The normalized event law is within $`2^{-b_0}/2`$ of that target. Thus take $`\xi=2^{-b_0}/2`$, $`d=2^{k-2}`$, $`\ell=O(k^7)`$ in (7). This verifies the preceding premise for that same stationary source. The independent check covers the clean cylinder, while (7) and this use of the noise coupling are new hand arguments.

## A separate boundary test with exact independence across one gap

The following example distinguishes two consequences of the same noise assumption. Fixed classical width can fail for **every** sequence $`\tau_N\to0`$ while scalar width stays uniformly polylogarithmic even at zero noise. The clean law has full word support. This comparison does not require the conditional premise of (7).

Use the [four-letter qubit instrument](j20-mix-stationary.md#instrument-and-stationary-law) `fa54cc41e`. Multiply each symbol **map** by $`1/8`$ and add one new symbol with map $`\Delta-A/8`$, where $A$ is the old sum and $`\Delta(X)=\mathrm{tr}(X)I/2`$. This is completely positive. The sum of the outer products of the original vectorized Kraus matrices has trace two by trace preservation and hence after scaling is at most $`I/4`$. The depolarizing outer-product sum is $`I/2`$. Start in $`I/2`$. This is one stationary real instrument with one-dependent output at every replacement rate.

Use the disk coordinate $`v=X_{11}-X_{22}+2iX_{12}`$ for real trace-one states. The clean symbol probabilities and updated coordinates are
```math
 \begin{array}{ccc}
 & \text{probability}&\text{update}\\[0pt]
 R_s&1/32&z^s v\\[0pt]
 J_s&(1+s\,\mathrm{Re}(v)/2)/32&1\\[0pt]
 *&7/8&-(1/2-7v/50)/7
 \end{array}
 \qquad s=\pm1,\qquad z=(-7+24i)/25.
 \qquad (8)
```
The original average coordinate is $`1/2-7v/50`$, giving the last update. Every probability is nonnegative even on the formal disk $`|v|\le 2`$ and the updates preserve this disk. At zero probability the normalized update is immaterial. Output replacement mixes each symbol map with $`\tau\Delta/5`$ after multiplying the original map by $`1-\tau`$. The new state is a convex combination with zero, so the enlarged disk remains valid. Actual states always have $`|v|\le1`$ and every observed symbol then has conditional probability at least $`1/64`$.

For each suffix $w$ its probability $`p_v(w)`$ is affine in the two real coordinates by the linear unnormalized updates and is nonnegative on the disk of radius two. Thus $`p_v(w)\ge p_0(w)/2`$ on the unit disk, by using $v$ as the midpoint of zero and $`2v`$. Since the unconditioned state is zero in these coordinates, the ratio (3) for one intervening letter is at least $`1/128`$ for every $`\tau\in[0,1]`$. The ordinary ranks are at most three. The proof of (1) therefore gives real scalar width $`O(\log^2(2N/\varepsilon))`$ uniformly over these rates. Some clean joint effects are singular, so full-rank effects are sufficient but unnecessary.

**Classical contrast.** Fix a classical width $W$. At every fixed $`\tau\gt0`$ equation (2) gives a finite exact model, with its size allowed to depend on $`\tau`$. For every sequence $`\tau_N\to0`$, however, the minimum TV against width $W$ tends to one even with arbitrary time- and horizon-dependent classical kernels.

Here is the adaptation of the [moving polygon argument](j20-supervisor-polygons.md) `cfd97f36e` to (8). At zero noise a sufficiently long finite block from **any** starting point in the unit disk cannot be generated exactly with $W$ states. Otherwise at each time $`2\le t\le n-2`$ intersect the span of the unnormalized classical prefix rows with the probability simplex. Map that section to the plane using the two future probes
```math
 32[p(J_+)-p(J_-)]=\mathrm{Re}(v),\qquad
 32^2[p(R_+J_+)-p(R_+J_-)]=\mathrm{Re}(zv).
```
These are independent because $`\mathrm{Im}(z)\ne0`$. Every future word probability agrees with its affine formula on the image, since normalized reached rows affinely span the section. The image polygon contains $1$ by reset and has radius at most $`10/3`$ by positivity of the four probes, which gives $`|\mathrm{Re}(v)|,|\mathrm{Re}(zv)|\le2`$. It has at most $`M=2^W`$ vertices. Two distinct vertices of the original section cannot have the same support since the line through them would extend past both. Each rotation update, multiplied by 32, takes the section to the next section with the stated rotation of its image by linearity.

After $M$ steps, a point of maximum radius $`a_t`$ has $`M+1`$ images of that radius with distinct directions. Indeed $z$ has infinite order since its rational trace $`z+\bar z=-14/25`$ would otherwise be an integer by closure of algebraic integers under addition. The minimum chord separation is $`\delta=\min_{1\le j\le M}|1-z^{2j}|\gt0`$. Some vertex of the next polygon after those steps has projection at least $`a_t`$ along two of the directions. Taking their average gives $`a_t\le a_{t+M}\sqrt{1-\delta^2/4}`$. Iteration contradicts the uniform upper and lower radius bounds for $`n=n(W)`$ sufficiently large.

The compact sets of such clean blocks and all classical width-$`W`$ blocks of this fixed length are therefore separated by TV $`\beta_W\gt0`$. For all sufficiently large $N$ the noisy blocks from any disk state differ from the corresponding clean block by at most $`n\tau_N\le\beta_W/2`$, using the same clean run and changing observations. This holds after every positive observed history because the incoming state is again in the disk. Conditional affinity on each such block is at most $`\sqrt{1-\beta_W^2/4}`$. Multiplication as in (7) proves the claim. This gives a discontinuity in the availability of a bounded classical model, despite exactly the same independence gap and uniform lower bound in (3).

[Fanizza, Lumbreras and Winter, v2, Theorem 6](https://arxiv.org/pdf/2209.11225v2#page=6) study exact positive realization dimension over varying angles under depolarizing noise. Here the clean law, including its angle and alphabet, is fixed. The varying parameter is independent replacement of observations. The underlying rotation obstruction is reused from the cited local proofs. The added outcome enforces the exact one-site gap and allows the uniform scalar comparison.

## Scope and reuse

[Glasser et al., v2, Table 3 and the final question of Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) distinguish exact widths and ask about approximation. The result here is an upper bound after a specified output channel, for fixed whole-law TV and no external label. The [nonnegative cut bound](j20-rank-born-upper.md) `e57e3ff81` would apply after (2) at fixed parameters, but its exponent would depend on the enlarged state count. The direct estimate (1) uses only ordinary rank, including when the noise decreases. The polynomial expansion and nested projections are established techniques. The gap in (3) gives the requisite uniform scaling at each cut.

[Monràs and Winter, v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) state the positive realization criterion via an invariant polyhedral cone. Here (5) and (6) construct such a finite state set for the observed block process with an explicit size even when the original states approach a singular face. Blocking and charging the pending letters supplies the single-letter model. This is an application of the cone mechanism, with no necessity claim for the noise condition.

**Exposure.** The noisy-edge proposal followed the stationary instrument and the earlier cut approximation argument. I recorded the omitted-gap scaling, predicted polytope transfer and tests on the ticket. Neither (1) nor (2) invokes an unverified lower bound. I established (7) conditionally before receiving the independent clean-cylinder confirmation. Independent review and priority remain open.

**Checks.** Run `python3.13 -B metrics/information-dec20b/j20-rank-output-noise.py` with NumPy. [Python](j20-rank-output-noise.py) checks 24024 grid values of (4) and 48 nested projection cuts on parity and separated copies, including failure of a one-letter gap for the latter. Those are floating-point diagnostics. Exact rational tests cover 324 asymmetric simplex updates with probabilities down to $`2^{-2048}`$, 7500 gap ratios in (8) and both probes. At $`\tau=1/8`$ the four diamond vertices $`\{\pm1,\pm i\}`$ give an explicit classical realization. The script verifies the 20 vertex updates in unnormalized coordinates, positivity and total mass. It distributes any spare mass equally over the vertices. Their uniform mixture represents the zero initial disk point. The same polygon fails for a clean rotation.

[Lean](j20-rank-output-noise.lean) verifies the two order bounds and containments of (5)–(6) tested on dual functionals, and the scalar mass and affinity charges in (7). Use Lean 4.19.0 with repository Mathlib and `--trust=0 -DwarningAsError=true`. All four declarations print standard axioms. The approximation, geometric construction, stationary extension and comparison arguments are by hand.
