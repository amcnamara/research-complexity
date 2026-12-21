# When strong interactions can be removed by conditioning

04:00 UTC audit · Supervisor check of [weak visible pairs](j20-depend-quartic-weak-pairs.md) at `7d22d4c5f` and its converse boundary. This is a hand argument on issued evidence through `273679732`. [Exact controls](j20-supervisor-quartic-converse.py) and [partial Lean checks](j20-supervisor-quartic-converse.lean) accompany it. Independent review and priority remain open.

## Decision

Use the same known Gaussian quartic, arbitrary disorder-dependent list and weights, no shared seed and whole-word total variation as in [the product comparison](j20-depend-quartic-address.md). On $n$ signs with uniform law $U$ let

```math
 F(x)=n^{-3/2}\sum_{|e|=4}G_e\prod_{i\in e}x_i,\quad
 G_e\ \text{independent standard normals},\qquad
 \frac{dP}{dU}=\frac{e^{\beta F}}{\mathbb E_U e^{\beta F}},
 \quad\beta=n^{-1/8},\quad b=n\sqrt\beta=n^{15/16}.
```

Give each component a binary decision tree. Each node fixes one more visible spin by conditioning on its value. Its choice may depend on earlier answers. At a leaf let $C$ be the matrix on the remaining sites whose entry $`C_{ij}`$ is the largest TV change of the one-site conditional law at $i$ on flipping $j$ in the conditioning word, with zero diagonal. Use strictly positive laws on the free cube, allowing limits of qualifying laws. Call a leaf admissible if

```math
 \|C\|_{2\to2}\le 1-\delta_n,\qquad
 0\lt\delta_n\le 1,\qquad
 n^{-3/8}\sqrt{\log n}=o(\delta_n). \qquad (1)
```

The sequence of margins is fixed. Include deterministic leaves. There is an absolute $`c\gt0`$ such that with probability tending to one, **any collection of at most $`\exp(cb)`$ admissible leaves has total mixture weight at most $`\mathrm{TV}(P,Q)+o(1)`$** for the implemented mixture $Q$. Count leaves with their parent labels. Thus for $M$ labels and depth at most $d$ everywhere with admissible leaves,

```math
 \ln M+d\ln 2\ge cb \qquad (2)
```

at TV $`1/8`$ eventually on that event. In particular the optimal bit cost remains $`\Theta(b)`$ if $`d=o(b)`$, even allowing nonquadratic components subject to this test. Products give the upper bound. At $`\ln M=o(b)`$ the claim also forces mass at least $`7/8-o(1)`$ to reach depth greater than $`cb/(2\ln 2)`$ or fail (1). This is a statement about the mass of realized branches. A single hard but rarely used label would be insufficient.

For visible quadratics with symmetric edge matrix $J$, use the checkable sufficient bound $`C_{ij}\le\tanh |J_{ij}|`$ off diagonal. Indeed the largest difference between plus probabilities at fields $`u+J_{ij}`$ and $`u-J_{ij}`$ occurs at $`u=0`$. Pins change the fields freely. Hence removing even label-specific $`o(b)`$ exceptional sites with unrestricted incident couplings does not change the price if the remaining nonnegative matrix passes (1). The old absolute row test implies this criterion with $`\delta_n=3/4`$ and no pins. A star with $`\tanh |J|=1/(2\sqrt{n-1})`$ on its spokes has comparison norm $`1/2`$ despite unbounded maximum row sum.

## Common-point estimate

Write $T$ for the symmetric polarization of $F$, dividing each distinct tuple coefficient by 24 and setting repeated entries to zero. Simultaneously with high probability,

```math
 \|T\|_{\rm inj}\le K/n,\qquad
 \sup_{z\in[-1,1]^n}\left(\sum_i\max_j|\partial_{ij}F(z)|^2\right)^{1/2}
 \le K\sqrt{\log n}. \qquad (3)
```

The first estimate follows by the Gaussian net in [the product proof](j20-depend-quartic-address.md). For the second choose any row selector $`j(i)`$ and unit vectors $`u,v,w`$. The centered Gaussian $`\sum_{i,k,l}u_i T_{i,j(i),k,l}v_k w_l`$ has variance at most $`1/(24n^3)`$ by grouping the at most 24 permutations and summing squared weights. Union over $`n^n`$ selectors and three Euclidean $`1/6`$-nets of size at most $`13^n`$ gives a bound $`O(\sqrt{\log n}/n)`$ by the normal tail. Replacing the three arguments successively loses at most half the unrestricted trilinear supremum. Take the last two vectors along $z$, multiply by $`12\|z\|^2`$ and optimize the first vector. This proves (3) uniformly before any leaves are chosen. It strengthens the row estimate in [the weak-pair comparison](j20-depend-quartic-weak-pairs.md) by allowing nonuniform weights of fixed Euclidean norm.

## Verification of the interpolation and its variance bound

For an admissible leaf law $R$ let $`m=\mathbb E_R X`$ include its fixed signs. On its $s$ free sites let $L$ update one uniformly chosen coordinate from the conditional law. For a function $f$ use the vector $a$ of half oscillations per site. Coupling two updates at inputs differing at one site gives entrywise

```math
 a(Lf)\le [(1-1/s)I+C^\top/s]a(f).
```

The transpose matters when fields vary. The Euclidean norm contracts by a factor at most $`1-\delta_n/s`$. Since $L$ is an average of conditional expectation projections, every nonconstant eigenfunction has eigenvalue at most $`1-\delta_n/s`$. Its Dirichlet form is the average conditional variance, so for multilinear $f$,

```math
 \mathrm{Var}_R f\le\delta_n^{-1}\mathbb E_R\|\nabla f\|^2 .
```

Put $`D=(I-C)^{-1}`$. Telescope $`X_i-m_i=\sum_{k\ge0}(I-L)L^k X_i`$. Convergence follows by oscillation contraction and invariance. Pairing against $g$ gives single-site conditional covariances, bounded in absolute expectation at site $j$ by $`a_j(L^k X_i)\mathbb E_R|\partial_j g|`$ for multilinear $g$. Summing over updates and times gives $`|\mathrm{Cov}_R(X_i,g)|\le\sum_j D_{ij}\mathbb E_R|\partial_j g|`$. This also follows from the [averaged comparison](j20-synth-quartic-concentration-prior.md) via [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8). Its influence tail vanishes by (1). A separate supremum over conditioning words for each derivative would discard (3).

Differentiate the mean of $`F(m+t(X-m))`$ along $`0\le t\le1`$. Apply the covariance estimate to each first partial at this same interpolated point. A further derivative contributes $t$. The nonnegative row sums satisfy $`\|D\mathbf 1\|_2\le\sqrt n/\delta_n`$. Cauchy–Schwarz with (3) and integration now give

```math
 |\mathbb E_R F-F(m)|\le K\sqrt{n\log n}/(2\delta_n)=o(n\beta). \qquad (4)
```

For $`s=0`$ the two estimates are immediate. Since the estimates are uniform they pass to limits.

## Counting the leaves once

Set $`w=n^{-3}\binom n4`$. By [the checked quartic calculation](j20-check-quartic-address.md) the event $`E=\{F\ge\beta w/2\}`$ has target mass tending to one. If $`F(m)\lt\beta w/4`$, (4), the variance bound and $`\|\nabla F\|\le4K\sqrt n`$ on the cube imply $`R(E)=O(1/(n\beta^2\delta_n))=o(1)`$. Otherwise (3) gives $`\|m\|^2\ge c_0 b`$ for an absolute positive constant. Then $`A_m=\{m^\top X\ge\|m\|^2/2\}`$ misses at most $`4/(\delta_n c_0 b)=o(1)`$ under $R$ and has uniform mass at most $`e^{-c_0 b/8}`$ by the sign moment bound.

Union only those latter halfspaces in the selected collection. Since $`|F|\le Kn`$ and the normalizer is at least one, their combined target mass is at most $`\exp(cb+Kn\beta-c_0 b/8)=o(1)`$ for $`c=c_0/16`$. Subtract the union from $E$. The resulting event has mass $`1-o(1)`$ under $P$, uniformly $`o(1)`$ under each selected leaf and at most one elsewhere. This proves the mass claim and (2). Label-dependent pins require no union over their choices because (3) holds for all means and words. The conclusion transfers to the rounded model of [the implemented sampler](j20-depend-quartic-optimal-implementation.md) by its uniform log perturbation on the unclipped event.

## Failure test and scope

The [spectral construction](j20-check-quartic-spectral-pairs.md) uses $`o(b)`$ bits with vanishing signed spectral width. Thus most of its mass must resist the preceding deletion test. In particular, with a common width bound $`\rho`$ and maximum free degree $k$, row Cauchy gives absolute off-diagonal sums at most $`\rho\sqrt{k}/2`$ after centering the spectrum by a diagonal shift. If this is uniformly below one by a fixed margin after a small deletion, the saving is impossible. This gives a necessary spreading condition. Failure of (1) alone gives no upper construction.

For a direct boundary example take the symmetric Walsh matrix of order $n$ a power of two, scale it by $`n^{-3/4}`$ and drop the diagonal. Restoring that diagonal gives width $`2n^{-1/4}`$. The absolute hyperbolic tangent matrix has norm $`(n-1)\tanh(n^{-3/4})`$ diverging. Even deleting $`o(n)`$ vertices leaves that explicit sufficient test unavailable. Strong fields can still reduce actual influence. The example only distinguishes the two matrix tests.

Run the Python file with Python 3.13. It checks 1,302 exact covariance inequalities on pinned stars and 4,096 signed Gram entries. With the project Mathlib environment at Lean 4.19 run `lake env lean --trust=0 -DwarningAsError=true` on the Lean file. It checks leaf counting, common-point summation, eigenvalue rearrangement and the final mass implication. The Gaussian and asymptotic arguments remain by hand. This check does not determine the optimum for unrestricted visible pairs.
