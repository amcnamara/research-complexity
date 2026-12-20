# Learning a reusable rare-event sampler from separate pair readings

MIX · `j20-mix-learn` · start `644c89734`. [Structural prediction](../../PROGRAM.md#testing-a-structural-prediction) following [grouped simulation](j20-mix-simulate.md) at `284e608f3` and [the mean criterion](j20-mix-background-drift.md) at `859ea2172`. Handwritten proof, finite experiments and partial Lean support. Independent review and priority open.

## Observation protocol and predictions

There are $N$ labeled signs and one unknown background $`P_\theta`$ with zero fields. Let $`p=\binom N2`$, $`v(x)=(x_ix_j)_{i\lt j}`$, and let $`C(\theta)`$ be the symmetric zero-diagonal matrix of edge parameters. The log score is $`\theta^\top v(x)=x^\top C(\theta)x/2`$. Assume a diagonal adjustment of $`C(\theta)`$ lies between zero and $`I/64`$ in PSD order. No sparsity, sign pattern or rational bit length of the true matrix is assumed.

Before any restriction is given, choose one pair of distinct labels per observation. Receive just the two signs on that pair in a fresh independent background word. The learner can use private coins. It gets no further data at query time. Even the products of the readings suffice. After training, one may choose any ordering and partition of the sites into $m$ pairs of groups of common size $r$, $`2mr=N`$, and any band

```math
 D=\left\{\left|\sum_{i=1}^m A_i B_i\right|\le w\right\}, \qquad 1\le w\le r\sqrt m ,
```

where $`A_i,B_i`$ are the left and right group sums. The same learned description must work for all such choices, with TV measured on the whole labeled word.

**Prior exposure.** The supplied-matrix sampler, the high-temperature variance proof and a full-word regression lead were known when this task began. Before testing the pair protocol the epoch-one checkpoint predicted polynomial learning through oscillation of the log likelihood ratio, including composition under products, with failure under removal of site identities. Indistinguishable labeled pairs with a fixed conditional gap would have falsified it. The sharper rate for a stronger measurement was recorded in a later checkpoint after proposing the rank-one example and inverse linearization. It is not a blind second prediction.

**Result.** For $`0\lt\epsilon\le1/32`$, $`0\lt\delta\le1/4`$, there is a polynomial randomized learner using

```math
 O\left(\frac{N^4(N+\log(1/\delta))}{\epsilon^2}\right) \qquad (1)
```

pair readings. With probability at least $`1-\delta`$ its rational output gives a polynomial-time sampler of TV error at most $`\epsilon`$ **simultaneously for all subsequent grouped queries**. The guarantee concerns the law of each fresh run given a successful learned description. It does not require that every realized draw be typical. Both training and subsequent simulation have polynomial bit cost.

The same learner preserves the conditional law for **every** nonempty restriction, as distributions. No efficient sampler for arbitrary sets is claimed. Already for all two-word restrictions, which can be simulated efficiently, (1) is necessary up to constants for large $N$, even allowing adaptive pair choices. That lower bound uses a stronger query class than the grouped task. We do not claim the grouped sample rate is sharp.

## Common invariant and the conversion it controls

On positive laws define the Hilbert projective distance

```math
 H(P,Q)=\max_x\log(P(x)/Q(x))-\min_x\log(P(x)/Q(x)).
```

It is invariant under common positive reweightings with renormalization and under common relabeling, is nonincreasing under a common restriction on its surviving support, and adds exactly on independent products. It also contracts weakly under a common stochastic map by averaging likelihood ratios. For any common nonnegative weight with positive total, the TV of the two normalized tilts is at most $`\tanh(H/4)\le H/4`$, by [Cohen and Fausti, Theorem 5.1](https://arxiv.org/pdf/2309.02413#page=24) with TV equal to half the one-norm. On finite spaces, if the normalized ratio ranges from $a$ to $b$ with $`a\lt b`$, the positive part above one has mean at most $`(1-a)(b-1)/(b-a)`$ by the chord bound. Maximizing at fixed $`b/a`$ gives the stated formula. It is attained by weighting just a minimum and a maximum with tilted ratio endpoints reciprocal to one another. Thus the invariant exactly controls the worst common reweighting.

For these Ising laws $H$ is simply the range of the difference of the two quadratic scores, independent of partition functions. This is a structural guarantee on all simultaneous queries, even when the restriction probability is exponentially small. Independent learned models with respective bounds $`H_i`$ therefore tolerate any subsequent common joint restriction with error at most $`\tanh(\sum_i H_i/4)`$. This allows a joint restriction coupling the factors as a distributional statement. Simulation of a joint restriction needs a separate algorithm. With separate samplers, the TV losses of successive calls add as an upper bound by coupling, including adaptive choices with the same past. One can train to a smaller error for a fixed call budget. The training data can be reused without repeated estimation.

## Uniform conditioning of the inverse problem

Write $`\psi(a)=\log\sum_x\exp(a^\top v(x))`$, $`M(a)=\nabla\psi(a)`$, $`G(a)=\nabla^2\psi(a)`$. Use Euclidean norms on edge vectors. Thus $`\|C(a)\|_{\mathrm F}=\sqrt2\|a\|`$. We first show on $`\|C(a)\|_{\mathrm{op}}\le1/16`$ that

```math
 \tfrac12 I\preceq G(a)\preceq\tfrac32 I . \qquad (2)
```

In general suppose the diagonally adjusted interaction lies between zero and $`\kappa I`$, $`\kappa\lt1`$. The [Gaussian representation and variance argument](j20-mix-background-drift.md#recentering-by-one-quadratic-tilt) use independent signs given a latent field $`g=Dz`$ with $`D^2`$ the adjusted interaction and $D$ symmetric PSD. The density of $z$ is proportional to $`e^{-\|z\|^2/2}\prod_i\cosh(g_i)`$ with negative log Hessian at least $`(1-\kappa)I`$. Write $`b_i=\tanh g_i`$, $`s_i=1-b_i^2`$. By symmetry and [Brascamp–Lieb, (1.3)](https://arxiv.org/pdf/1106.0709v2#page=2),

```math
 \mathbb E g_i^2\le\frac{\kappa}{1-\kappa},\qquad \mathbb E bb^\top\preceq\frac{\kappa}{1-\kappa} I .
```

For the latter use the gradient bound on a linear combination of the $`b_i`$. For a unit edge direction $u$ the Hessian quadratic form is the variance of $`u^\top v`$. Its conditional variance equals

```math
 \sum_i s_i(C(u)b)_i^2+\sum_{i\lt j}u_{ij}^2s_i s_j .
```

The second term has mean between $`1-2\kappa/(1-\kappa)`$ and one. The first has mean at most $`2\kappa/(1-\kappa)`$. The conditional expectation $`b^\top C(u)b/2`$ has variance bounded by $`\kappa/(1-\kappa)`$ times $`\mathbb E\|C(u)b\|^2`$ by the same inequality. Hence the total variance is at most $`1+2\kappa/(1-\kappa)^2`$. Shifting the diagonal by $`1/16`$ permits $`\kappa=1/8`$, proving (2).

There is also a universal constant $C$ bounding the trilinear norm of $`\nabla^3\psi`$ on this domain. For a unit direction $u$, a further tilt of magnitude $`|t|\le1/32`$ adds at most $`2\sqrt2|t|`$ to the spectral width. The preceding variance upper bound still holds with $`\kappa=1/4`$. Integrating twice bounds both exponential moments at $`t=\pm1/32`$ of the centered score by an absolute constant. Thus third absolute centered moments are bounded. The three-direction derivative is the joint centered third moment, so Hölder gives the claim. In particular the Taylor remainder of $M$ on any segment inside the domain is bounded in Euclidean norm by $`C\|\Delta a\|^2`$.

## Separate readings and simultaneous accuracy

For every pair take $k$ independent product readings, with

```math
 k=\left\lceil C_1 N^2 (N+\log(1/\delta))/\epsilon^2\right\rceil .
```

Average separately to get $`\widehat M=M(\theta)+e`$. The schedule is deterministic, no pair identities are transmitted if known in advance, and at most two response bits are received per reading. An explicit query transmitting the two indices costs $`O(\log N)`$ bits. Each entry of $e$ uses disjoint data. For every fixed vector $a$, $`a^\top e`$ is centered subgaussian with variance proxy $`\|a\|^2/k`$. With probability at least $`1-\delta/2`$ both bounds hold,

```math
 \begin{aligned} \|e\| &\le C_2\sqrt{(p+\log(1/\delta))/k},\\[0pt]
 \max_x |v(x)^\top G(\theta)^{-1}e| &\le C_2 N\sqrt{(N+\log(1/\delta))/k}. \end{aligned}\qquad (3)
```

The first uses a one-half net of the unit sphere of size at most $`5^p`$ by disjoint balls. The second takes a union over $`2^N`$ fixed vectors of norm at most $`2\sqrt p`$ by (2). This second, directional estimate saves a factor $N$ in readings over multiplying the norm error alone by $`\sqrt p`$.

The unadjusted $`\|C(\theta)\|_{\mathrm{op}}\le1/64`$ because the original PSD matrix and its diagonal both lie between zero and $`I/64`$. On the ball of radius $`2\|e\|`$ around $`\theta`$, (2) holds and all matrix norms are below $`5/256`$ for $`C_1`$ large. On this ball the map $`a\mapsto a+\widehat M-M(a)`$ has Lipschitz constant at most one half and moves the center by $`\|e\|`$. It maps the ball into itself. Its fixed point $`a_*`$ satisfies $`M(a_*)=\widehat M`$. The preceding Taylor estimate gives

```math
 \|a_*-\theta-G(\theta)^{-1}e\|\le C_3\|e\|^2 .
```

By (3), $`\sqrt p\,C_3\|e\|^2\le C_4\epsilon^2/C_1`$. The directional bound in (3) is at most $`C_2\epsilon/\sqrt{C_1}`$. Choose $`C_1`$ sufficiently large that their sum is at most $`\epsilon/2`$. Thus approximating $`a_*`$ to Euclidean error $`\epsilon/(4N)`$ gives absolute score error at most $`3\epsilon/4`$ for every word, and $`H\le3\epsilon/2`$. All conditional laws therefore cost less than $`\epsilon/2`$ in TV.

## Polynomial bit implementation

This step uses no unknown full-word samples. The learner simulates its **own** iterates. Initialize $`a=0`$ and repeat the following.

1. Estimate all entries of $`M(a)`$ using fresh independent approximate simulations, to Euclidean accuracy $`\xi/4`$ where $`\xi=\epsilon/(32N)`$.
2. Form $`C(a+\widehat M-\widetilde M(a))`$, where the tilde denotes the estimate. Clip its eigenvalues to $`[-5/256,5/256]`$ and approximate the resulting matrix with symmetric rational entries to Frobenius error at most $`\min(\xi/4,1/2048)`$.
3. Keep the full clipped approximation for output and take its off-diagonal vector as the next iterate.

Spectral clipping is nonexpansive in Frobenius norm. In the input eigenbasis dropping off-diagonal entries of a candidate in the spectral ball stays feasible and decreases distance, so clipping is the Euclidean projection onto that convex ball. Orthogonal projection onto off-diagonals also contracts distance. The ideal composite fixes $`a_*`$. The full output matrix always has operator norm below $`1/48`$, and deleting its diagonal gives operator norm below $`1/24`$. Thus all segments between iterates and the fixed point satisfy (2). The implemented iteration has error to $`a_*`$ at most half the previous error plus $`\xi`$. Here the edge-to-matrix and matrix-to-edge factors cancel for the exact projection. Since the initial error is $`O(\sqrt N)`$, $`R=O(\log(N/\epsilon))`$ rounds suffice.

For step 1 use $`O(p\,\xi^{-2}\log(2pR/\delta))`$ simulated words per round and average their pair products. Hoeffding and a union bound suffice for the ideal samples with failure at most $`\delta/4`$ over the rounds, adjusting the absolute constant. If $B$ is the total simulation budget, each sample at TV $`\delta/(4B)`$ suffices by adaptive coupling. All iterates have spectral width at most $`1/12`$. Use the [random scan bit bound](j20-mix-background-drift.md#what-information-is-needed-for-the-test) with this constant. In particular $`O(N(N+\log(B/\delta)))`$ updates per word suffice. This takes polynomial time, bits and randomness in $`N,\epsilon^{-1},\log(2/\delta)`$, including numerical precision.

For step 2 no separation of eigenvalues is needed. The input matrix has norm at most $4N$ by its entry bounds. On $`[-4N,4N]`$ use the Bernstein polynomial for the scalar clipping function. The approximation error is at most $`4N/\sqrt d`$ for degree $d$, by its unit Lipschitz constant and the binomial standard deviation after rescaling. The spectral theorem multiplies this by at most $`\sqrt N`$ in Frobenius norm. Choose polynomial $d$ giving half the required error. Evaluate by rational matrix arithmetic using powers of the rescaled matrix and its complement. A common denominator for matrix entries raised to degree $d$, times a common denominator for the clipped grid values, suffices. The grid values are rational grid points or the two endpoints of clipping. Coefficient and entry bit lengths grow polynomially, since products have polynomial degree, polynomial input bit length and at most exponential-in-degree many summands with base polynomial in $N$. Round the symmetric output to a common dyadic mesh costing the other half of the error. This last rounding keeps the per-entry bit lengths $`O(\log(N/\epsilon))`$ between rounds. The learned matrix needs $`O(N^2\log(N/\epsilon))`$ bits and the observation counts can be accumulated online.

## Converting the estimate to a sampler

The full stored matrix admits a diagonal shift into $`[0,I/24]`$. The [grid sampler](j20-mix-simulate.md) was stated for $`I/64`$. We verify the required margin explicitly.

On $`|t|\le1/8`$ the adjusted grid interaction has upper bound $`\kappa I`$ with $`\kappa=7/24`$. For $`F=T/r`$ the background mean magnitude is at most $`m/23`$ by the [covariance calculation](j20-mix-background-drift.md#recentering-by-one-quadratic-tilt) at parameter $`1/24`$. At every grid slope, for distinct sites,

```math
 \mathbb E[s_i s_j]\ge\mathbb E e^{-g_i^2-g_j^2} \ge e^{-2\kappa/(1-\kappa)}=e^{-14/17}\gt 8/23 .
```

Here $`\cosh u\le e^{u^2/2}`$ and Jensen suffice. The centered pair contribution to the variance of $F$ therefore exceeds $`8m/23`$ and the general upper variance estimate above gives $`O(m)`$. Integrating the derivative of the tilted mean crosses zero in the grid interval, with a nearest grid mean of order $`O(\sqrt m)`$ in $F$ units. The local mass proof needs only that bounded multiple of the fluctuation scale, the fixed positive lower pair variance, joint subgaussian estimates and a fixed spectral gap to one. These all hold unchanged in order. The scan bound likewise holds. Consequently the stored matrix can be used with polynomial work for any of the grouped queries. Run the sampler with TV allowance $`\epsilon/2`$, giving total TV at most $`\epsilon`$ on the successful training event.

The sampler returns a labeled word. The stored description is also sufficient for sampling on any supplied pair of complete words by evaluating the two scores. A logistic Bernoulli of absolute accuracy $`\epsilon/2`$ takes polynomial bit cost by the same exponential approximation, now allowing exponents of magnitude $`O(N)`$.

## A matching lower bound for simultaneous two-word restrictions

Give even an adaptive learner both signs of its chosen pair per independent observation. Allow unlimited computation. Require with probability at least $`1-\delta`$ a reusable rule whose returned laws are within TV $`\epsilon`$ for **every** two-word restriction, as distributions conditional on that trained rule. This is stronger than success for a single query chosen before the data.

Take a collection of $`\exp(\Omega(N))`$ sign words $z$ with pairwise absolute inner product at most $`N/2`$. Such a collection exists by the independent sign tail and a union bound for a small enough exponential rate. For $`a=32\epsilon`$ define

```math
 J_z=a zz^\top/N^2 .
```

The operator norm $`a/N`$ obeys the promise for $`N\ge64`$. At the restriction to $`\{z,z'\}`$, the two candidate laws swap the odds. Writing $`c=z^\top z'/N`$ gives conditional TV

```math
 \tanh(a(1-c^2)/4)\ge a(1-c^2)/8\ge3\epsilon .
```

Indeed $`\tanh u\ge u/2`$ on $`[0,1]`$. Thus successful reusable rules for different codewords are disjoint, allowing information-theoretic decoding. No polynomial-time decoding is required.

Under $`J_z`$ the gauge change $`x_i\mapsto z_i x_i`$ makes the signs exchangeable with zero means and common pair correlation $b$. For the all-positive direction the normalized sum has second moment $`1+(N-1)b`$. This is at least one by monotonicity of its square under the nonnegative square tilt, and at most $`1/(1-a/N)`$ by the covariance estimate. Hence

```math
 0\le b\le\frac{a}{N(N-1)(1-a/N)} .
```

A query of sites $`i,j`$ has mass $`(1+z_i z_j b\,uv)/4`$ at signs $`u,v`$. Its KL divergence to a fair independent pair or to the same query under another codeword is $`O(\epsilon^2/N^4)`$ by the chi-square bound. This holds for each possible choice given any past, including private randomness. By the chain rule, $n$ query responses and the returned rule cost at most $`O(n\epsilon^2/N^4)`$ in KL under either comparison.

With uniform codeword prior compare the joint law to one using independent fair responses. There the decoder is independent of the codeword, succeeding with probability inverse to the code size. Binary data processing of the success event forces KL at least $`(1-\delta)\log|\mathcal C|-\log2=\Omega(N)`$, where $`\mathcal C`$ is the code. Comparing just two hypotheses gives at least $`(1-\delta)\log(1/\delta)-\log2=\Omega(\log(1/\delta))`$ for $`\delta\le1/4`$. This proves the lower order in (1). The two-word targets have a direct one-bit choice of output once the probabilities are known. Their sample cost reflects simultaneous accuracy after a query is chosen.

## Removing coordinate identities

Fix a single grouping with $`m,r\to\infty`$ and $`w=1`$. Suppose one sees the whole vector of labeled group sums on each background draw but cannot distinguish sites inside groups. This includes pair readings made by choosing groups and receiving uniformly sampled distinct sites within them with their site identities hidden. It excludes repeatable site addressing.

Compare a single edge of strength $`\beta\in(0,1/128]`$ on sites $`1,2`$ in the first group to the same edge on $`1,3`$. The spectral widths are $`2\beta`$. The two observations of all group sums have identical laws by permutation. Let $`U_D`$ denote the fair law conditioned on the band and put $`c=\mathbb E_{U_D}x_1x_2`$. All within-group correlations equal $c$ by symmetry. The conditional TV between the two backgrounds is

```math
 \frac{\tanh(\beta)\Pr_{U_D}(x_2\ne x_3)}{1+c\tanh(\beta)} \ \longrightarrow\ \tfrac12\tanh(\beta).
```

Indeed $`c=(\mathbb E_{U_D} A_1^2-r)/(r(r-1))=o(1)`$. The [grouped norm tail](j20-mix-grouped.md#constructions-and-central-mass) bounds $`\|A\|^2\le mr\log r`$ outside conditional probability $`o(1)`$, since the fair mass is at least $`c_0/(r^2\sqrt m)`$ and the unconditional exception is at most $`2^{m/2}r^{-m/4}`$. Divide the norm by $`mr^2`$ and use symmetry and boundedness. Thus below half the limiting TV gap, even unlimited such observations cannot supply confidence strictly above one half uniformly. This failure already concerns one fixed grouped query. Erasing labels after an experimenter chose the actual sites but remembers them would not have this effect.

## Comparison and verification

[Gaitonde and Mossel, Corollary 6.3](https://arxiv.org/pdf/2311.09197#page=30) give simultaneous entry estimation from iid **whole** configurations for zero-field Ising models with bounded row Euclidean norms and bounded covariance operator norm. For constant bounds the displayed sample guarantee scales as $`O(N\log(N/\delta)/\epsilon^4)`$ at entry accuracy $`\epsilon`$. Their nodewise logistic objective uses joint observations of other sites. It cannot simply be evaluated on the disjoint pair stream. We instead use the exact moment gradient and simulate the candidate side. The partial observation and Hilbert metric searches give comparison points, not a priority conclusion.

These resources concern learning and answering restrictions with labeled coordinate access. At even the fair background, [the static grouped theorem](j20-mix-resolution.md#scope-and-comparison) can require superpolynomially many visible pairwise labels. Returning a short algorithmic sampler does not require emitting that static representation. The matching lower bound on readings applies to the stronger two-word query family. Reopen for a sharp grouped-only sample comparison.

[Lean](j20-mix-learn.lean) checks scalar contraction accumulation, the inverse error budget with scaled noise, the spike score margin and cancellation of common normalization. Trust zero and standard axioms. [Python](j20-mix-learn.py) uses NumPy to enumerate 16 small dense backgrounds and fit independently simulated binomial pair counts using exact-state moment sums in floating point. It checks 173,120 two-word restrictions and 3,488 spike pair correlations in floating point. A separate exact enumeration matches 256 group-total cells and finds conditional TV $`11/5052`$ on a 944-word band. The iteration probes use exact-state sums in place of random scan and stay inside the clipping range. These finite controls do not establish the asymptotics or bit complexity. The probability and complexity proofs remain handwritten.
