# Fast count oscillations on the six-cycle

DEPEND · Family 442 · j20-depend-cycle-law · start `ac5d8f935`. Extends [the exact-type bound](j20-depend-cycle.md). Partial result, independent review and priority open. We test a necessary and sufficient criterion, proving the sharp error for a class of oscillating profiles and a general lower bound.

## Test and finite upper bound

The prior results were the exact-type obstruction, the failure of the [rectangle lift](j20-depend-support.md) on this support and the [complete cube law](j20-depend-interior.md). Before testing new profiles we predicted the following. For a fixed error sequence up to vanishing additive slack, subexponential common menu size is possible precisely when mixtures of conditional exponential tilts attain that error. Relabeling the graph leaves the test unchanged and removing requests cannot raise worst-case error. We predicted a product upper bound and a pinned converse at vanishing error for finitely many independent arrays. A high entropy component with an unattainably narrow or oscillatory law could falsify this. The results below exclude fixed lattice aliases as a source of such an advantage. The full fluctuation-scale prediction remains separate.

Take $`n=3m`$ pairs of ternary one-hot vectors. Only the six edges $`(i,i)`$ and $`(i,i+1)`$ modulo three are allowed. Each of three row totals and three column totals is $m$. The multiplicities are $a$ on each diagonal edge and $`m-a`$ on each shifted edge. A request specifies a distribution $w$ of $a$, and conditional on $a$ the target is uniform on the type. Assume $`w([\eta m,(1-\eta)m])=1-o(1)`$ for some fixed $`0\lt \eta\lt 1/2`$, uniformly over requests. The encoder sees the request before sending one private message from a common menu of $K$ visible quadratic Gibbs decoders in closure. Interactions across the entire word, strengths, private draws and computation are unrestricted. Each message specifies one component. This model and common mixtures convert in both directions at zero error by drawing the label, with $`\lceil\log_2 K\rceil`$ fixed-length bits and no common coins. Error is worst-case whole-word TV.

For each integer $`0\lt b\lt m`$ use the column

```math
 H_b(a)\ \propto\ \binom{m}{a}^3 b^{3a}(m-b)^{3(m-a)},\qquad 0\le a\le m .
```

These are obtained by conditioning iid letters with diagonal probabilities $`b/n`$ each and shifted probabilities $`(m-b)/n`$ each on balanced margins. Count the words by factorials. Every edge indicator is quadratic and the margins and legal support are imposed by quadratic penalties. Include the endpoint types too, obtained by banning the opposite matching. Thus any mixture costs at most $`m+1`$ common labels at every size, and any TV upper bound on count laws is exact on words for this construction. Minimum TV over this hull is an LP with polynomial encoding length for rational inputs, since integer column weights take $`O(n\log(n+1))`$ bits. Its value is one-Lipschitz in input TV.

For $`b/m`$ in a compact interior these columns are within $`o(1)`$ TV of a rounded normal of center $b$ and variance $`b(m-b)/(3m)`$. Indeed take the cube of the binomial pmf with success parameter $`b/m`$ and normalize. On bounded multiples of $`\sqrt m`$ about the mean, Stirling gives uniform relative error $`o(1)`$ to the corresponding normal density, also after cubing. The tail sum of cubes is at most the squared maximum pmf, of order $`1/m`$, times the binomial tail probability. The central sum of cubes is of order $`1/m`$, so Chebyshev lets the window grow after the size limit. Cubing divides the variance by three. In particular each column changes by $`o(1)`$ TV on shifting by $`o(\sqrt m)`$ lattice steps, uniformly in this interior. This can also be seen directly by unimodality and the maximum normalized mass $`O(1/\sqrt m)`$.

## A necessary test at several scales

Let $`h\ge1`$ be an integer and assume

```math
 h^2(\log K+\log(n+1))=o(n). \qquad (1)
```

Partition $`\mathbb Z`$ into packets of $h$ consecutive integers, with arbitrary alignment. Extend $w$ by zero. Then **every** such fit has TV at least

```math
 \inf_{v\ \mathrm{flat\ on\ packets}} \mathrm{TV}(w,v)-o(1). \qquad (2)
```

Here $v$ ranges over probabilities uniform within each packet, with any masses across packets. Only packets meeting $`[0,m]`$ are needed in the infimum because moving mass back to these can only increase overlap. No fixed shape or common phase for the target oscillations is needed. The bound is uniform over inputs with a uniform interior promise. For fixed $h$ it applies at any subexponential count, and for growing $h$ it prices loss of resolution in terms of the bit budget.

For a sharp case let a baseline be any mixture of columns in a common compact interior. Draw its packet, then within that packet draw the offset from a common probability vector $`v_*`$ on the $h$ offsets. The negligible mass on packets meeting the exterior of $`[0,m]`$ can be placed arbitrarily inside $`[0,m]`$. Responses may use different baselines and templates. Under (1), the optimal error with subexponential menus satisfying (1), up to $`o(1)`$, is the worst of

```math
 \mathrm{TV}(v_*,\mathrm{Unif}\{0,\ldots,h-1\}). \qquad (3)
```

Indeed contracting to the offset proves the lower bound in (2) for such a profile. Conversely, keeping the true packet masses and flattening achieves exactly this distance before the negligible repair. The baseline itself is $`o(1)`$ away from its flattening by the translation estimate for columns. The common $`m+1`$ menu suffices, which also satisfies (1) whenever any count does. This compares attainable counts under (1), without promising this upper bound with fewer than $`m+1`$ labels. For example, selecting just one representative per packet of fixed size $`h\gt 1`$ gives limiting error $`1-1/h`$ even on a broad macroscopic mixture of tilts. A fixed improvement needs exponential count by passing to any putative subsequence with $`\log K=o(n)`$.

## Proof of (2)

Condition each proposal component on legal words with balanced margins. This can only increase probabilities there. For positive laws this restriction is implementable by the same quadratic penalties as for the columns. Approximate closure components by positive laws first with arbitrarily small TV loss. Use $T$ equal to the count of edge $`(0,0)`$ even off the balanced margins. The positive conditioned laws $`q_l`$ have $`T=a`$ on their support. Let $`\lambda_l`$ be their mixture weights and set $`Q=\sum_l\lambda_l q_l`$.

Take $N$ a power of two between $`16n`$ and $`32n`$. Work on $`\mathbb Z/N`$ with unnormalized measures and their usual $`\ell^1`$ norm. For functions use Fourier expansions in $`e^{2\pi i k a/N}`$, so coefficients are normalized averages. Use $`|k|_N`$ for the distance to zero on this circle. Choose $M$ a power of two between $`\sqrt n`$ and $`2\sqrt n`$. Use nonnegative windows

```math
 w_j(a)=\left|\frac1M\sum_{l=0}^{M-1}  e^{2\pi i l(a/N-j/M)}\right|^2,\qquad 0\le j\lt M .
```

They sum to one by orthogonality and use frequencies of modulus below $M$. For each $a$ the windows with $`|a-jN/M|_N\gt D N/M`$ have total weight $`O(1/D)`$ for $`D\gt 1`$. Indeed the geometric sum and the chord bound for sine give a constant times the inverse square of the distance in window units, and the centers are equally spaced.

Choose parameters

```math
 \delta(\log K+\log(n+1))\to0,\quad  n\delta/h^2\to\infty,\quad D\to\infty,\quad D=o(\sqrt n),\quad  \delta D^2\to0,
```

possible by (1). For each window center choose the representative on $`[-N/2,N/2)`$, clipped to $`[\eta m/2,(1-\eta/2)m]`$, denoted $`b_j`$. Take the iid law $`U_j`$ with diagonal probabilities $`b_j/n`$ and shifted probabilities $`(m-b_j)/n`$ per edge. Its support is the entire six-letter product and every atom of the one-letter law is at least $`\eta/6`$. On an interior type at $a$ with $`|a-jN/M|_N\le D N/M`$, the density of the target $P$ relative to $`U_j`$ is at most

```math
 \exp(O_\eta(\log(n+1)+D^2)).
```

In fact the iid law at the empirical type dominates the uniform type law up to a polynomial by the type mode bound. Its log ratio to $`U_j`$ there is $n$ times Bernoulli divergence between $`a/m`$ and $`b_j/m`$, bounded by $`O_\eta(D^2)`$ by compactness and the center distance. Here the near centers cannot wrap around the representative cut.

Form the measure on words

```math
 R=\sum_{j,l} w_j(T)\,(\lambda_l q_l)^{1-\delta} U_j^\delta .
```

By subadditivity of the power, each sum over $l$ dominates $`w_j(T)Q^{1-\delta}U_j^\delta`$. As in [the exact-type argument](j20-depend-cycle.md#from-phases-to-overlap), summing near windows gives $`R\ge (1-o(1))\min(P,Q)`$ on the interior types. Total mass tends to at most one. Indeed put $`d_{jl}=\lambda_l\mathbb E_{q_l} w_j(T)`$. Hölder bounds each mass by $`d_{jl}^{1-\delta}`$, whose sum is at most $`(KM)^\delta=1+o(1)`$. We next show that $`R_T`$, its count projection, is insensitive in $`\ell^1`$ to shifts of size up to $h$. Both the overlap retention and the normalization of the next strip test matter for arbitrarily many occupied windows.

### A test on an interval of frequencies

Choose a power of two $`B_0`$ with

```math
 (n\delta)^{-1/2}\ll B_0/N\ll 1/h ,
```

where $`\ll`$ means little-oh. In particular $`M\le B_0/24`$ eventually and $`n(B_0/N)^2\gg\log N`$. For $`B_0\le B\le N/4`$ test against any complex $f$ of supremum norm at most one whose frequencies lie within $`B/8`$ of a center $C$ with $`|C|_N\ge B`$. We claim for some $`c\gt 0`$ depending only on $`\eta`$ that

```math
 \left|\sum_a f(a)R_T(a)\right|  \le (KM)^\delta \exp(-c n\delta (B/N)^2). \qquad (4)
```

Consider one pair $`j,l`$, with $`d=d_{jl}\gt 0`$, and write $`g=f w_j`$. To justify imaginary powers first use a strictly positive law $q$ on the six-letter product obtained by finite margin penalties in place of $`q_l`$, and compute $d$ with that law. Use the strip function

```math
 F(z)=d^{-z}\mathbb E_{U_j}\left[g(T)  \left(\frac{\lambda_l q}{U_j}\right)^z\right].
```

Its modulus is at most one on the closed strip by Hölder with weight $`w_j`$. Expand $`F(iu)^2\overline{F(2iu)}`$ on three independent reference words. In each factor use the Fourier series of $g$. All its coefficients have modulus at most one. For each triple of frequencies $`k_1,k_2,k_3`$ the common angle on the agreement marks is $`2\pi(k_1+k_2-k_3)/N`$. The terms from $`H=\log(q/U_j)`$ cancel on marks except for affine fields, as in [the three-copy calculation](j20-depend-cycle.md#why-three-copies-work). The constants involving $`d,\lambda_l`$ cost nothing on this boundary.

Each frequency is within $`B/8+M\le B/6`$ of $C$. The three-frequency combination stays at distance at least $`B/2`$ from zero even if the interval straddles the cut. This is why a broad interval away from zero need not suffice. For example, $`3+3-6=0`$. The cycle vector has squared norm six and pairing one with the indicator used by $T$. The mark loss of the parent proof, with floor $`\eta/6`$, therefore gives

```math
 |F(iu)|^2|F(2iu)|\le N^3 \exp(-c_1 n(B/N)^2)  \le \exp(-c_1 n(B/N)^2/2).
```

The polynomial Fourier expense is absorbed **before** interpolation. The [scalar strip comparison](j20-depend-cycle.md#moving-off-the-boundary), using [Theorem 3.1 of Sutter, Berta and Tomamichel, v3](https://arxiv.org/pdf/1604.03023v3#page=6), now bounds $`|F(1-\delta)|`$ by $`\exp(-c_1 n\delta(B/N)^2/10)`$. Restore $`d^{1-\delta}`$, take the limit of the penalties and sum over $`j,l`$. Zero $d$ terms have zero mass and are ignored. This proves (4).

### From frequency intervals to lattice variation

For dyadic $`B\le N/2`$ write $`\Phi_B(k)=(1-|k|_N/B)_+`$. Its convolution kernel on measures is the probability vector

```math
 K_B(a)=\frac{1}{NB}\left|\sum_{l=0}^{B-1} e^{2\pi i la/N}\right|^2
```

by expansion and orthogonality. Translating this multiplier in frequency only modulates the kernel, keeping its absolute sum one. Thus the $`\ell^1`$ norm of $`R_T`$ after applying a translated tent with width $`B/8`$ and center as in (4) has the same bound as (4). Indeed by duality the adjoint acts on a bounded test by convolution of norm at most one, restricting its frequencies to that interval or its reflection.

Set $`P_B=2\Phi_{2B}-\Phi_B`$ for $`B\le N/4`$. It is one through radius $B$ and zero from $`2B`$ onward. Decompose the identity into $`P_{B_0}`$ plus the successive differences $`P_{2B}-P_B`$ for dyadic $B$ from $`B_0`$ through $`N/8`$, then $`1-P_{N/4}`$. Regard the last difference as having scale $`N/4`$. Each difference is a linear combination of at most 64 translated tents of width $`B/8`$ with coefficients bounded by one and centers at distance at least $B$. To see this, interpolate its values at the mesh $`B/8`$ on the circle. Every break is on this mesh and the nonzero values occur strictly between radii $B$ and $`4B`$, or in the last case beyond $`N/4`$. Consequently, using multiplier notation for the action on measures,

```math
 \|R_T-P_{B_0} R_T\|_1\le  64(KM)^\delta\sum_{j\ge0}\exp(-c\,4^j n\delta (B_0/N)^2)=o(1).
```

For a shift $s$, the $`\ell^1`$ translation cost of $`K_B`$ is at most $`4\pi B |s|/N`$. The normalized complex sum whose squared modulus is the kernel has $`\ell^2`$ norm one. Its translate differs in $`\ell^2`$ by at most $`2\pi B |s|/N`$ by orthogonality. Apply Cauchy–Schwarz to the difference of squared moduli. Thus translating the low part by at most $h$ costs $`O(hB_0/N)=o(1)`$, proving the claim.

On unwrapping to $`\mathbb Z`$ the translation bounds persist since $`R_T`$ is supported on $`[0,m]`$ and $`m+2h\lt N`$. Replacing masses by their average on each packet changes $`\ell^1`$ by at most twice the maximum translation cost, by summing over all differences of offsets with weight $`1/h`$. Normalize this flat measure if its mass exceeds one and otherwise add a flat filler. The correction loses $`o(1)`$ overlap at most. Since $R$ retained all but $`o(1)`$ overlap, projection and flattening prove (2).

## Scope and checks

With finitely many independent arrays conditional on the requested tuple, product constructions multiply message counts and add at most the sum of TV errors. At vanishing error the necessary test passes separately to each reachable row even if a joint decoder couples arrays. Pinning the others gives a mixture at error at most $`2\epsilon/(1+\epsilon)`$ for joint error $`\epsilon\lt 1`$, by [the pinned overlap bound](j20-depend-support.md#what-composes). This use needs only the row-wise lower bound, so pins may depend on the input. For templates with fixed packet widths it proves the predicted vanishing-error equivalence across fixed independent outputs. No assertion about sharp joint error for positive tolerances follows from the pin alone.

These tests are insensitive to smooth narrowing by a constant factor at the scale $`\sqrt n`$. For instance a rounded normal at $`m/2`$ with half the center column variance is asymptotically unchanged by every shift permitted in (1). After truncation and normalization on $`[0,m]`$ it passes (2) at vanishing error. Yet the tilt hull stays a fixed TV distance away. Test an interval of one center column standard deviation on each side of $`m/2`$. On subsequences of centers with $`b/m\to1/2`$ the asymptotic column probability is at most the centered normal probability by unimodality and the local comparison above. For separated centers it tends to zero. To see this even near endpoints, a binomial has exponentially small probability in the interval by Hoeffding, and the sum of the cubes is at least $`(m+1)^{-2}`$ by convexity. The narrower law puts strictly more mass in the interval. This shows a gap **between the tests**. It does not produce a cheap quadratic law with that profile.

[Lean](j20-depend-cycle-law.lean) checks the positive-center frequency inequality, flat part of the multiplier and template contraction at trust zero with standard axioms. [Python](j20-depend-cycle-law.py) checks 40,960 dyadic frequencies with exact binary arithmetic, 14,336 numerical window sums plus translation bounds and 648 rational template comparisons. The strip application, localization and menu conclusions are handwritten. The archive searches included lattice fluctuation and high entropy convolution. The Fourier kernels here follow by finite expansion. The primary interpolation input is the one identified in the parent note. No independent verification or priority claim.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
