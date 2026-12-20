# Classical generation near a rational terminal rotation

RANK · `j20-rank-resonance` · 20 December 2026 · start `af2b20e355`. Known laws, externally scheduled, full-word total variation. Hand proof with finite controls and partial Lean checks. Independent review and priority open.

## The threshold

Fix $`\theta=\pi a/h`$ in lowest terms with $`h\ge1`$. At horizon $n$ let $`\delta_n\to0`$, $`\theta_n=\theta+\delta_n`$ and $`c_n=\sqrt n\,\delta_n`$. Emit $n$ fair independent signs followed by one terminal sign with

```math
 S=\sum_{j=1}^n X_j,\quad
 P_n(Y=y\mid X)=\tfrac12(1+\tfrac y2\cos(\theta_n S)).
 \qquad (1)
```

A private classical generator has an arbitrary initial distribution and time- and horizon-dependent joint kernels for the emitted sign and next state, with fresh independent randomness. The clock and horizon are free. The width counts every persistent state. The generator cannot read back outputs or use a persistent external seed. Its law for the first $n$ signs is unrestricted. Take arbitrary real precision and free computation. Let $`e_n(W)`$ be the infimum whole-word TV with width at most $W$.

**A horizon-uniform finite width for each arbitrarily small fixed tolerance exists if and only if $`c_n\to0`$.** In the forward construction $h$ states suffice eventually. For all horizons include a finite enlargement for initial exceptions. More precisely, pass to a subsequence with $n$ fixed modulo $`2h`$ and $`c_n\to c`$ in the extended line. Write $R$ for the number of plus signs modulo $h$, and $`\beta_r=(2r-n)\theta`$ modulo $`2\pi`$. For finite $c$ use the density on the real line with marks $`m=(r,y)`$, relative to Lebesgue and counting measure,

```math
 p_m(x)=\frac{\phi(x)}{2h}\left(1+\frac y2\cos(\beta_r+cx)\right),
 \qquad
 D_c=\min_{\lambda}
 \frac12\sum_m\int\left|p_m(x)-\int\phi(x-t)\,d\lambda_m(t)\right|dx .
 \qquad (2)
```

Here $`\phi`$ is the standard normal density and the nonnegative shift measures $`\lambda_m`$ have **total mass one jointly**. They need not preserve the target mark probabilities. The dependence on the chosen residue of $n$ is implicit. Set $`D_{\pm\infty}=1/(2\pi)`$. Along the subsequence,

```math
 \inf_{W\ge1}\liminf_n e_n(W)=
 \inf_{W\ge1}\limsup_n e_n(W)=D_c .
 \qquad (3)
```

Some fixed width attains the limit. For finite nonzero $c$ the optimizer in (2) is unique with finite support and $`D_c\gt0`$. At either infinity even width one attains the limit. At zero, storing the plus count modulo $h$ and using the rational rotation alone costs TV at most $`|\delta_n|\mathbb E|S|/4\le |c_n|/4`$. When $`c_n`$ fails to tend to zero, a subsequence in (3) with $`|c|\gt0`$ exists. This proves the threshold, including oscillating sequences.

**Other models on the same laws.** The [two-dimensional rotation and triangle identity](j20-mix-rotation.md#exact-quantum-law-and-classical-cuts) at `d49c15642` work unchanged with sign angles $`\pm\theta_n/2`$ and the same terminal measurement. Emit each sign with probability one half and rotate a real unit vector initially at $`(1,0)`$. The terminal plus probability is three quarters of its squared first coordinate plus one quarter of its squared second. This gives exact quantum width two. At each bipartition the density against uniform is $`1+u\cdot v/2`$ for unit vectors encoding the two partial phases with the terminal sign included on its side. Averaging $`(1+u\cdot v_j)(1+v\cdot v_j)`$ over three equispaced unit vectors gives this density, hence nonnegative rank at most three. These rotations may change with horizon and need not have rational entries. The [stationary reset model](j20-mix-stationary.md) `fa54cc41e` has a different schedule and criterion.

**Prior exposure and tests.** I knew the endpoint reader and [Gaussian projection](j20-rank-gaussian.md) `7f856c083` and the fixed-phase result before this investigation. I predicted the threshold before evaluating the offset family. I then registered tests of the marked optimum, equality at intermediate residue splits and an odd quarter-turn where modifying the prefix law might remove the first-order loss. The fixed-phase and unmarked results supply the comparisons below.

## Bounded scaled offsets

Under fair signs, $`(S/\sqrt n,R)`$ tends to a standard normal and an independent uniform residue. For the character of residue frequency $j$ and real frequency $u$ the characteristic function is

```math
 \left(\frac{e^{-iu/\sqrt n}+e^{iu/\sqrt n+2\pi i j/h}}2\right)^n .
```

For $`j\ne0`$ modulo $h$ the modulus of the base is eventually bounded below one uniformly in $n$ at each fixed $u$. At zero residue frequency the usual CLT applies. From (1) the marked limiting density is (2).

For the lower bound suppose the word overlap with generators of some fixed width tends to $`\alpha\gt0`$. Include the running residue as an auxiliary coordinate in the analysis of these generators, using width $`hW`$. This remains a fixed bound. Split the first $n$ signs into short segments as in [the Gaussian overlap argument (2)–(6)](j20-rank-gaussian.md#a-gaussian-mixture-covering-the-overlap). We give the checks for the additional data.

* Lift the pointwise word minimum by the generator posterior on state paths. Restrict further to any event of retained mass at least $`b_0\gt0`$ and normalize. The path density relative to the generator is at most $`1/b_0`$, and the density on the first $n$ signs relative to fair is at most $`1/b_0`$. The two divergence budgets are at most $`\log(1/b_0)`$, even for events involving $Y$. Dropping the final transition from the segment chain costs nothing.
* At segment length $`\lceil\sqrt{\log n}\rceil`$, the [online endpoint reader](j20-check-stream.md) `e457f65db` has bounded log-width for fixed $`hW`$. Its fair prefix information sum meets [Braverman, Garg and Woodruff, ECCC TR20-139, Theorem 13](https://eccc.weizmann.ac.il/report/2020/139/download/#page=21) at each arbitrarily small fixed variance loss. The cited Gaussian argument therefore gives total original bridge variance divided by $n$ tending to one in retained probability. This uses a second selection on deviations of that variance, including deviations inside a particular residue class.
* Reveal segment endpoints including residues, uncovered signs, final state before measurement and $Y$ under the original generator. Each bridge still has its own original conditional law and the bridges are conditionally independent by kernel factorization. Both marks are determined. On the endpoint event retaining variance $`1+o(1)`$ after normalization, the centered total has the uniform weak standard normal approximation of that argument. The event loses $`o(1)`$ retained mass. Conditional mean sublaws on this event now carry their mark into the compactification, with one point at infinity per mark.

Consequently on a further subsequence the retained limit in each mark is dominated by both $`p_m`$ and $`\phi*\lambda_m`$ for shift measures of total mass at most one. Their summed overlap is at least $`\alpha`$. A missing mass can be put at zero in a mark with positive remaining target excess, increasing overlap strictly. This proves the lower bound. At equality no mass is lost, and the **full** generator statistic and marks converge on that subsequence to the optimizing mixture. This reasoning also works for a fixed number of macroscopic intervals, recording each interval residue and its standardized sum separately.

For the upper bound choose a finite list of triples $`(r,y,t)`$ with probabilities summing to one. Initialize with the chosen label. Use independent signs of mean $`\tanh(t/\sqrt n)`$ conditioned on the endpoint $`R=r`$, and emit $y$ at the end. The condition has positive probability for $`n\ge h`$. If $`H_i(j)`$ is the unconditioned probability of reaching $r$ from count residue $j$ after $i$ letters, use sign probabilities
```math
 p_t(x)\frac{H_{i+1}(j+\mathbf1_{\{x=1\}})}{H_i(j)}
```
with residue arithmetic and any completion on inaccessible states. Here $`p_t`$ is the biased single-sign law. Backward recursion normalizes the row and the ratios telescope. The paid width is at most $h$ times the list length.

The unconditioned density against fair is $`\exp(t S/\sqrt n)/\cosh(t/\sqrt n)^n`$, bounded in second moment by $`\exp(2t^2)`$. The residue probability tends to $`1/h`$ by the joint CLT and uniform integrability. For the mixture, whole-word TV is half the fair expectation of the absolute density differences summed over $y$. Replacing the finitely many normalizers by their limits costs $`o(1)`$ in mean, and the joint CLT gives precisely the objective (2). This proves an upper bound on words despite the lattice of the statistic. A minimizing shift law exists by compactification and strict filling as in the lower bound, using pointwise convergence of the mixture densities and domination of overlap by $`p_m`$. Finite shift laws approximate it in TV after convolution by truncation and continuity of Gaussian translations.


## Identifiability at the optimum

Suppose $`0\lt|c|\lt\infty`$. No marked Gaussian mixture can equal (2). Bounded density ratios against $`\phi`$ exclude any nonzero shift by growth on one tail, and zero shifts alone give constant ratios. Thus $`D_c\gt0`$.

For an optimal density $`q_m=\phi*\lambda_m`$, apply [the separating test (8)](j20-rank-gaussian.md#why-finitely-many-locations-attain-the-scalar-optimum) in the direct sum of the marked $`L^1`$ spaces. There are functions $`0\le g_m\le1`$ equal almost everywhere to one on target excess and zero on proposal excess, such that

```math
 H_m(t)=\int g_m(x)\phi(x-t)\,dx\le M=\sum_j\int g_j q_j,
 \qquad
 D_c=\sum_j\int g_j p_j-M .
 \qquad (4)
```

Equality in the first bound holds on the support of $`\lambda_m`$. We have $`M\lt1`$ by the positive gap. A missing mark would force $`g_m=1`$ almost everywhere, contradicting this inequality. Hence every $`q_m`$ is everywhere positive, and $`M\gt0`$ by positive target excess. The two densities in each mark are real analytic, distinct by the bounded oscillating ratio of $`p_m`$. Thus each $`g_m`$ is an indicator almost everywhere and cannot be constant by $`0\lt M\lt1`$ and equality on support. As in the scalar proof, $`H_m`$ is entire and nonconstant by Fourier uniqueness. Unbounded shift support on either side would give $`q_m\gt p_m`$ on that tail, forcing $`H_m`$ to tend to zero there. Each support is compact and therefore finite by analyticity.

**Crossings.** Suppose a mark has $k$ optimizing shifts $`t_i`$. The sign of $`p_m-q_m`$ must change at least $`2k`$ times. Indeed $`H_m(t_i)=M`$, $`H_m'(t_i)=0`$ give orthogonality of $`(g_m-M)\phi`$ to all $`e^{t_i x}`$ and $`xe^{t_i x}`$. If there were only $`l\lt2k`$ changes, take the first $`l+1`$ functions ordered in pairs, constant polynomial before linear. A nonzero linear combination can vanish at all $l$ specified points. It has at most $l$ zeros counted with multiplicity. To see this for exponential polynomials of dimension $d$, divide by one of the exponentials and differentiate. The corresponding polynomial degree drops by one, leaving at most $`d-1`$ basis functions. Induct using Rolle's theorem with multiplicities, treating a constant quotient separately. Independence follows by taking the largest exponent and comparing the polynomial on its positive tail. Consequently all prescribed roots are simple, and a choice of sign makes the combination agree almost everywhere in sign with $`g_m-M`$. This contradicts orthogonality.

For two optima take their midpoint as $q$ in (4). Both optima have to saturate the same separating test by linearity. Therefore their densities agree with $`p_m`$ at every sign change of $`p_m-q_m`$, by continuity on the two sides. Dividing their difference by $`\phi`$ gives a sum of at most $k$ exponentials since the midpoint contains both supports. The crossing bound forces the difference identically zero. Independence of the exponentials gives equality of the weights. This proves uniqueness.

**An intermediate cut.** Equality in (3) constrains what can have happened at the cut between two almost equal halves. Record the residues of both halves and their standardized sums as above. Rotate the limiting coordinates to normalized sum $x$ and difference $z$. For each final mark $m$ and each first residue $j$, the target density is $`p_m(x)\phi(z)/h`$. The second residue is determined by $`r,j`$. Filling lost mass would beat the optimum on projection, so the full limiting proposal is a marked unit Gaussian mixture in these two coordinates. Its projection onto $`x,m`$ equals $`q_m`$ and projection preserves TV.

At almost every $x$ with $`p_m(x)\gt q_m(x)`$, equality in integrated absolute differences forces each $`(m,j)`$ density to be bounded above by the target almost everywhere in $z$. Such $x$ exist by the crossings. A nonzero difference shift would make the ratio to $`\phi(z)`$ unbounded, as seen by restricting to a positive mass of bounded sum shifts and difference shifts bounded away from zero on one side. Hence the difference shifts vanish. At each crossing the projected component for first residue $j$ must equal $`p_m(x)/h`$ by the same equality and continuity on both sides. Subtract $`q_m(x)/h`$ and divide by $`\phi(x)`$. The exponential zero count again forces identity. The limiting shift weights therefore split **uniformly** over first residues at each total residue, shift and output sign.

For example write $`A_t(j,l,y)=\lambda_{j+l,y}(\{t\})`$ as a matrix with rows $j$ and columns $`(l,y)`$. Every fixed width attaining (3) satisfies

```math
 \sum_t \mathrm{rank}(A_t)\le W\quad
 \text{and some attaining width is at most}\quad
 h\sum_m |\mathrm{supp}(\lambda_m)|.
 \qquad (5)
```

For the lower bound augment the characteristic matrix of [the half-sum test (9)](j20-rank-gaussian.md#why-a-moving-state-cannot-save-a-location-at-equality) by the indicators of $j$ on the left and $`(l,y)`$ on the right. Use as many frequencies as distinct shifts over all marks, with small spacing to separate their phases. The finite matrix factors through the paid state at the cut. Its limit, after removing invertible Gaussian diagonal factors and applying inverse Vandermonde changes of basis to the frequency indices, is block diagonal with blocks $`A_t/h`$, up to permutations. Rank cannot rise above $W$ in the limit by minors. The upper bound follows from the conditioned construction. No equality between the two width bounds is presumed.

## Why the first signs may have to change

Take $`\theta=\pi/2`$ with $n$ odd and pass to a fixed class modulo four. Write $`\cos(\beta_r+cx)=s_r\sin(cx)`$ with $`s_r=\pm1`$. First require **exactly fair iid** initial signs. On words the proposal is bounded by four times the target because every target conditional terminal probability is at least one quarter. Hence retained mass dominates one quarter of the whole proposal. The good event in the lower bound has full proposal probability asymptotically, and the standardized sum is tight with Gaussian marginal. The full marked mixture limit must have that marginal. Nonzero shifts are impossible by tail growth. The optimum with the fair constraint is therefore

```math
 \tfrac14\mathbb E|\sin(cG)|,\qquad G\sim N(0,1).
 \qquad (6)
```

Indeed in each residue a constant terminal probability is best at the median, one half by symmetry, and fair independent output attains this. The cost is of order $`|c|`$ as $`c\to0`$.

In contrast $`D_c=\Theta(c^2)`$ as $`c\to0`$ through nonzero values. Choose each mark uniformly with shift $`y s_r c/2`$. The ratio of the shifted density to $`\phi`$ is $`e^{t x-t^2/2}`$ at $`t=y s_r c/2`$. Its first derivative at zero matches the linear part of $`1+y s_r\sin(cx)/2`$. The second derivative of $`\phi(x-t)`$ has uniformly bounded integral of its absolute value by translation, and the sine remainder is bounded by $`c^2x^2/2`$. This gives the upper bound.

For a candidate in (2) of TV error $d$, let $T$ be its random shift and let $X$ denote the limiting real coordinate. Compare $`\cos X`$ and $`Y s_R\sin X`$ under target and proposal. Gaussian characteristic functions give

```math
 \begin{aligned}
 1-\mathbb E\cos T&\le 2e^{1/2}d,\\[0pt]
 \left|\tfrac12 e^{-c^2/2}\sinh c-\mathbb E[Ys_R\sin T]\right|&\le 2e^{1/2}d .
 \end{aligned}
```

The absolute proposal expectation on the second line is at most $`\sqrt{2(1-\mathbb E\cos T)}`$ by Cauchy–Schwarz. Since $`d\le1`$, this proves the matching lower bound. The comparison takes the horizon limit first and then varies $c$. The sharp distinction is between allowing an altered input law and enforcing the exact one, with the same paid-state convention.


## Divergent scaled offsets

Here $`\delta_n\to0`$ and $`n\delta_n^2\to\infty`$. Under fair signs the phase $`Z=\exp(i\theta_n S)`$ converges to uniform circular measure. Indeed at every fixed positive harmonic $`\ell`$, the Fourier coefficient is $`\cos(\ell\theta_n)^n`$. It vanishes either by a fixed modulus gap or by $`n\delta_n^2\to\infty`$ when $`\ell\theta`$ is an integer multiple of $`\pi`$.

For a fixed width competitor with positive limiting overlap, use the same selected variance argument **with residue augmentation** but segment length

```math
 b=\left\lfloor\min\{\sqrt{\log n},|\delta_n|^{-1/2}\}\right\rfloor .
```

It tends to infinity and the endpoint reader still has fixed log-width, with its required inverse TV threshold $`\exp(O_{h,W}(b+\log b))=n^{o(1)}`$. Thus (3)–(5) of the [Gaussian proof](j20-rank-gaussian.md#selecting-twice) still apply. Keep the endpoint event on which the sum of bridge variances is at least $`n/2`$. It loses $`o(1)`$ retained mass.

Conditional on the revealed information under the original generator, the rational phase and $Y$ are fixed. If $`L,L'`$ are independent sums from one conditional bridge with variance $V$, then eventually $`|\ell\delta_n(L-L')|\le2\ell|\delta_n|b\le1`$. Consequently

```math
 1-\left|\mathbb E e^{i\ell\delta_n L}\right|^2
 =\mathbb E[1-\cos(\ell\delta_n(L-L'))]
 \ge \ell^2\delta_n^2 V/2.
```

We used $`1-\cos u\ge u^2/4`$ on $`[-1,1]`$. Independence given the revealed information on this endpoint event under the original generator bounds the full conditional harmonic by $`\exp(-\ell^2 n\delta_n^2/8)`$. Thus the generator sublaw on this event has subsequential weak limits on the circle and terminal sign with uniform phase independent of the terminal sign, allowing total mass below one. This follows by trigonometric polynomial approximation, including conjugate harmonics.

The retained limit is dominated by both this sublaw and the limiting target. Fill missing proposal mass with independent uniform phase. Under the resulting product law the event $`Y\,\mathrm{Re}\,Z\gt0`$ has probability one half, while under the limiting target it has probability $`1/2+1/(2\pi)`$. Hence the limiting TV is at least $`1/(2\pi)`$. The one-state fair generator has TV $`\mathbb E|\mathrm{Re}\,Z|/4\to1/(2\pi)`$ by circular convergence. This proves (3) at infinity. Also $`D_c\to1/(2\pi)`$ as $`|c|\to\infty`$ in (2). Conditional on a shift and mark, harmonic $`\ell`$ of $`\beta_r+cX`$ has modulus $`e^{-\ell^2 c^2/2}`$. Apply the same limiting event and fair comparison. No exclusion of exact ties at finite horizons is needed.

## Arbitrary frequency schedules

As a consequence, for any supplied sequence of terminal angles modulo $`2\pi`$, uniform bounded width at every fixed tolerance holds exactly when **some finite set** $F$ of rational multiples of $`\pi`$ satisfies

```math
 \sqrt n\,\mathrm{dist}(\theta_n,F)\longrightarrow0
 \qquad (7)
```

with circle distance. In this case the maximum of the denominators suffices asymptotically with the schedule free. Conversely an irrational accumulation point would give the limiting error $`1/(2\pi)`$ along a subsequence. For this last assertion take the segment length $`W^2`$ and count lists in [MIX (4)–(6)](j20-mix-rotation.md#contraction-with-unknown-possibly-biased-emissions). For each fixed harmonic the gaps

```math
 \min_{1\le j\le W^2}(1-\cos(2\ell j\theta_n))
```

are eventually bounded below by a positive constant along that subsequence, by irrationality and fixed $W$. This supplies exactly the spacing needed for the list proof. Under fair signs each nontrivial harmonic vanishes as well. The sign test in the limit is unaffected by possible finite ties. Thus every accumulation point must be rational. If there were infinitely many, take distinct ones $`\theta^{(j)}\to\theta^*`$, also an accumulation point. At arbitrarily late horizons the angle is within half the distance from $`\theta^{(j)}`$ to $`\theta^*`$ of $`\theta^{(j)}`$. Pick these horizons increasing so that the distance to $`\theta^*`$ times $`\sqrt n`$ exceeds $j$. This contradicts (3) at infinity. The accumulation set is therefore finite, and failure of (7) for this set contradicts the nonzero-offset cases by subsequence selection.

Independent copies in succession reuse a state budget by resetting. Their upper errors add by coupling. If one copy has error uniformly above $`d\gt0`$ for a given fixed width, even a generator carrying state over $k$ consecutive copies has TV at least $`1-(1-d^2)^{k/2}`$ against the product. Each incoming state distribution conditional on earlier words is allowed by the one-copy lower bound. Its conditional affinity is at most $`\sqrt{1-d^2}`$, and multiplying backwards proves the bound, as in [the terminal rotation check](j20-check-rotation.md) `af2b20e35`. For concatenated sign segments before a single measurement the phases multiply exactly. The same observed task must be used on both sides of either comparison.

## Prior art and scope

The local search covered terminal cosine phases, residue tests and conditional variance. The closest primary comparisons I checked are as follows.

* [Monràs and Winter, v1 Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) report the exact positive realization criterion via a pointed polyhedral cone invariant under the defining maps, with prescribed boundary conditions. The same maps there describe all words. It does not imply a fixed TV threshold for separate horizon-dependent machines.
* [Feng and Meng, v1 Theorem 4.2(i)](https://arxiv.org/pdf/2611.13760v1#page=11) lower-bound expected forward KL using quantization of one-step predictors for a deterministic-state generator, allowing time-varying state counts. Here different hidden paths can emit the same history. Whole-word TV is weaker than a forward KL guarantee. A lower bound on that KL alone would not give (3).
* The fair-bit variance theorem cited above bounds a reader's conditional variance loss from its cumulative message information. The conversion to private generation uses the retained-path argument and joint endpoint reader. The varying offsets require retaining the lattice residue, recovering the marked law in (2) and tolerating arbitrary prefix rewrites. The fixed irrational bound in `d49c15642` alone loses its uniform spacing when the limit is rational.

The result prices the width of a supplied, externally scheduled law. It gives a complete feasibility criterion (7) and a sharp limiting error on the specified subsequences. The exact attaining width between the bounds in (5), resource costs of computing an optimal list and the width growth for beating a positive gap remain open. No general exponential width claim follows. Literature priority is unassessed.


## Reproduction and verification

[Python](j20-rank-resonance.py) verifies 11,260 conditioned words by rational arithmetic. Numerical probes check 90 nonuniform bridge harmonics within residue classes and three diverging schedules with exact phase collisions possible at finite sizes. At $`n=16385`$ and $`c=0.025`$ the ratio of fair-generator TV to $c$ is about 0.19943. For the specified altered generator the ratio of TV to $`c^2`$ is about 0.06049. These are direct whole-word calculations via fair count probabilities, without optimizing numerically. The fixed-phase parent replay also passed its 43,688 cut cells and 1,800 bridge controls.

[Lean](j20-rank-resonance.lean) checks the two-copy variance identity for finite bridges, a scalar bound giving $`c^2\le768d`$ from the two moment tests when $`|c|\le1`$, and normalization of a positive residue transition. For the scalar inputs use $`|\tfrac12 e^{-c^2/2}\sinh c|\ge|c|/4`$ and $`2e^{1/2}\le4`$. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. The probability transfers, limiting optimization, crossing argument, residue splitting at a cut and classification of schedules remain hand proofs. The parent review `af2b20e35` concerns fixed rotations only.

```sh
python3.13 -B metrics/information-dec20b/j20-rank-resonance.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-resonance.lean)
```
