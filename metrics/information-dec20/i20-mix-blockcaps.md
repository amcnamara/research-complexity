# When a local price and a scalar Gram decide capped block mixtures

MIX · i20-mix-blockcaps · Start `9c90ecaac` · Hand proof with finite checks.

## Question and answer

Use the [finite-feature model](i20-mix-featurecap.md) at `125367664`. Fix a positive law $p$ on a finite alphabet and prescribed real features $W$. The target is $`P=p^{\otimes n}`$. A single label selects one component $Q$ before sampling, with free randomness and no other latent variables. Its log score is a sum of arbitrary linear fields in $W$ and terms $`W_i^\mathsf T A_{ij}W_j`$ for $`i\lt j`$, up to a constant. Matrices may be nonsymmetric. Each combined matrix has entries of magnitude at most $`a_{ij}`$, zero for nonedges. The graph and caps are prescribed across labels and may depend on $n$. Allow limits by approximation at each fixed size. Use natural logs and fixed global TV tolerance $`0\lt\epsilon\lt1`$.

For a local price $`s\gt0`$ consider the scalar test

```math
 G\succeq0,\qquad G_{ii}=1,\qquad s|G_{ij}|\le a_{ij}\ (i\ne j),\qquad\space
 \log\det(I+G)=o(n). \qquad (1)
```

The proposed price is the least entry cap for a symmetric matrix $C$ positive semidefinite on the span of feature differences and satisfying $`\log p=W^\mathsf T C W/2`$ modulo constant and linear functions of $W$. If the price is zero, the target itself is a single component.

* **No fixed local price works in general.** For one six-letter law, complete graphs and a shrinking cap, (1) passes for every finite positive $s$, yet every mixture needs exponentially many labels. On the same law and graphs a growing cap allows $`n+1`$ labels. There is no finite local completion. Even an interpretation of infinite price as impossibility of subexponential count at every finite cap sequence fails.
* A second example has no exact local completion yet permits subexponential count even at a **vanishing** cap.
* **With a finite completion and features independent modulo constants**, (1) at the proposed price is necessary and sufficient for subexponential count. In particular for all nonempty proper sign products on $`d\ge2`$ binary sites it applies with $`s=|J|/(2^{d-1}-1)`$ for a nonzero full log coefficient $J$.
* With redundant features and a finite completion we give two scalar bounds and an obstruction to directly identifying their prices. The universal counterexample needs no redundancy. Whether the two tests can be separated operationally in this narrower finite-completion case remains open.

## Six letters and an unbounded local price

Take $`x\in\{-1,1\}`$, $`y\in\{-1,0,1\}`$, $`W=(x,y)`$ and $`p(x,y)=2^{xy}/7`$. Write $`\kappa=\log 2`$. The required quadratic coefficient is $`C_{12}=\kappa`$ and the $`y^2`$ term forces $`C_{22}=0`$. This is impossible for a positive semidefinite $C$. Equivalently a positive semidefinite quadratic can approximate the table with an unbounded $`x^2`$ coefficient, but cannot match it exactly.

### A large cap succeeds

On the complete graph write $`S=\sum_i x_i`$, $`T_y=\sum_i y_i`$. For each $`k=-n,-n+2,\ldots,n`$ take the unnormalized component with **base-two** score

```math
 k T_y-\sum_{i\ne j} x_i y_j -2n(S-k)^2\space
 =\sum_i x_i y_i+(k-S)T_y-2n(S-k)^2 .
```

On the left $`x_i^2=1`$, so all terms are permitted at natural-log cap $`4n\kappa`$. At $`k=S`$ the right side is exact and at any other $k$ it is at most the target's unnormalized score minus $6n$, since $`|k-S|\ge2`$ and $`|T_y|\le n`$. Add the unnormalized tables and normalize once, equivalently using label weights proportional to their partition functions. The relative error is at most $`n2^{-6n}`$ uniformly.

### A cap passing every fixed-price test fails

For the same target assume $`\max_{ij}a_{ij}\le C\log n/\sqrt n`$ with $C$ fixed. We prove exponential count even on the complete graph. For instance take equality on every edge with $`C=1`$. Every fixed finite positive $s$ then satisfies (1) by [the real frames](i20-synth-frames.md#real-frames-for-every-size) of `264764470`, since the permitted coherence times $`\sqrt n`$ diverges.

Define the bounded statistic

```math
 f(x,y)=\space
 \begin{cases}
 -2 & y=0,\\[0pt]
 2^{-xy} & |y|=1,\space
 \end{cases}
 \qquad T=\sum_i f(x_i,y_i).
```

It has mean zero per pair under the target. Choose $B$ so the target mass outside $`\mathcal E=\{|T|\le B\sqrt n\}`$ is less than $`(1-\epsilon)/2`$ by Chebyshev.

In any component write $`h_i`$ for the conditional natural-log coefficient of $`y_i`$ and $`F_i`$ for that of $`x_i`$. Both depend only on other pairs. Conditional on their exterior the two variables in this block are independent, with probabilities proportional to $`e^{F_i x_i}`$ and $`e^{h_i y_i}`$. Conditional also on $`x_i`$, putting $`z=e^{x_i h_i}`$ gives

```math
 \mathbb E_Q[f(x_i,y_i)\mid X_{-i},x_i]
 =\frac{2/z-2+z/2}{1/z+1+z}
 =\frac{(z-2)^2}{2(1+z+z^2)}
 \ \ge\ \tfrac16\mathbf1_{\{x_i h_i\le0\}} . \qquad (2)
```

Here $`X_i=(x_i,y_i)`$. Let $`w(t)`$ equal one on $`|t|\le(B+1)\sqrt n`$, zero for $`|t|\ge(B+2)\sqrt n`$ and interpolate linearly. Set $`w_i=w(T-f(x_i,y_i))`$, a function of the exterior alone, equal to one on $`\mathcal E`$ for large $n$. Then $`|w_i-w(T)|\le2/\sqrt n`$. Write $`f_i=f(x_i,y_i)`$. We have

```math
 \sum_i\mathbb E_Q w_i\mathbf1_{\{x_i h_i\le0\}}
 \le 6\sum_i\mathbb E_Q w_i f_i
 \le 6\left(\mathbb E_Q w(T)T+4\sqrt n\right)=O(\sqrt n).
```

The bound is uniform in all fields. If $`|F_i|\le L=(\log n)/8`$, the conditional probability of $`x_i h_i\le0`$ is at least $`1/(1+e^{2L})\ge n^{-1/4}/2`$. For $`|F_i|\gt L`$ the conditional probability of $`x_i F_i\lt L`$ is at most $`e^{-2L}`$. It follows that

```math
 \mathbb E_Q\left[\mathbf1_{\mathcal E}\#\{i:x_i F_i\lt L\}\right]
 \le O(n^{3/4}),\qquad
 \sum_i\mathbb E_Q(-x_i F_i)_+\le n . \qquad (3)
```

The second inequality uses $`u/(1+e^{2u})\le1`$ for $`u\ge0`$. This controls arbitrarily unfavorable fields on exceptional words.

### From overlap to a single distribution with aligned fields

Suppose a mixture $`Q_*=\sum_j \pi_j Q_j`$ with $`\exp(o(n))`$ labels meets the tolerance along a subsequence. It suffices to consider positive components by slightly enlarging the fixed tolerance while keeping it below one. Put

```math
 r(X)=\mathbf1_{\mathcal E}\min(1,P(X)/Q_*(X)).
```

Then $`\sum_j\pi_j\mathbb E_{Q_j}r\ge b=(1-\epsilon)/2`$. Labels with $`\mathbb E_{Q_j}r\lt b/4`$ contribute at most $`b/4`$, as do labels of weight below $`b/(4M)`$ for $M$ the label count. Pick a remaining label and set $`\nu=r Q_j/\mathbb E_{Q_j}r`$. Calling that component $Q$, we have

```math
 \nu\le (4/b)\mathbf1_{\mathcal E}Q,\qquad
 \nu\le (16 M/b^2)P,\qquad D(\nu\Vert P)=o(n).
```

Hence (3) gives $`o(n)`$ expected failures of $`x_i F_i\ge L`$ under $`\nu`$ and an $`O(n)`$ bound for the sum of negative parts.

### Covariance cannot sustain those fields

Reveal the pairs under $`\nu`$ in a uniformly random order. When $m$ remain write $u$ for their conditional law. By [the uniform reveal calculation](i20-mix-polynomial.md#a-section-with-bounded-total-pair-information), applicable to any finite alphabet,

```math
 \sum_{m=1}^n \frac2m\mathbb E\sum_{i\lt j\ \mathrm{remaining}}
 I_u(X_i;X_j)\le D(\nu\Vert P).
```

Indeed $`\sum_i D(u_i\Vert p)`$ drops in expectation on revealing $j$ by $`D(u_j\Vert p)-\sum_{i\ne j}I_u(X_i;X_j)`$, and the first terms sum in expectation to the divergence. Fix $`m\ge n/2`$ with expected sum of pair mutual informations $`o(n)`$. Also $`\mathbb E\sum_i D(u_i\Vert p)\le D(\nu\Vert P)=o(n)`$ by the chain rule. All sums below are on remaining pairs. Since $p$ has fair first sign, Pinsker gives $`\mathbb E\sum_i\mu_i^2=o(n)`$ for $`\mu_i=\mathbb E_u x_i`$.

Under this reveal, all but $`o(n)`$ pairs in expectation have $`|\mu_i|\le1/2`$ and $`x_i F_i\ge L`$. On these pairs $`(x_i-\mu_i)F_i\ge L/2`$. On every other pair it is at least $`-2(-x_i F_i)_+`$. Thus

```math
 \mathbb E\sum_i (x_i-\mu_i)F_i=\Omega(n\log n). \qquad (4)
```

But conditional on the revealed pairs, the score field $`F_i`$ is a constant plus a linear combination of the other remaining features, with each coefficient bounded by $`C\log n/\sqrt n`$. The constants cancel after centering. Each remaining covariance of $`x_i`$ with a feature at $j$ is at most $`\sqrt{2I_u(X_i;X_j)}`$ in magnitude by Pinsker, because both variables lie in $`[-1,1]`$. Cauchy–Schwarz over all ordered entries and histories bounds the absolute left side of (4) by

```math
 O(\sqrt n\log n)\left(\mathbb E\sum_{i\lt j} I_u(X_i;X_j)\right)^{1/2}\space
 =o(n\log n),
```

a contradiction. This proves the exponential bound and rules out any fixed finite price. The large-cap construction rules out declaring all sequences impossible for this target.

## Vanishing caps can accommodate a diverging local completion

Let $x$ again be a sign and $`y\in\{-2,-1,0,1,2\}`$. Set $`W=(x,y,xy^2)`$ and $`\log p=xy+\mathrm{constant}`$. These three functions are independent modulo constants. No positive semidefinite completion exists. Indeed equality on five distinct values of $y$ identifies each coefficient through degree four for each sign. The fourth power forces $`C_{33}=0`$, hence row three vanishes. The second power then forces $`C_{22}=0`$, hence row two vanishes, precluding the required $xy$ term.

Nevertheless the following rank-one approximation works,

```math
 \frac t2\left(x+y/t-xy^2/(2t^2)\right)^2\space
 =\frac t2+xy-\frac{xy^3}{2t^2}+\frac{y^4}{8t^3}. \qquad (5)
```

Use this as a local log score and normalize to get $`p_t`$. The divergence $`D(p\Vert p_t)=O(t^{-4})`$ since the nonconstant score error is uniformly $`O(t^{-2})`$. Indeed the divergence is the log moment generating function of that centered error at one, bounded by a constant times its second moment by Taylor's formula. At $`t=n^{1/3}`$ the product divergence vanishes, so TV vanishes too.

On the complete graph take the [affine-plane frame](i20-synth-frames.md#real-frames-for-every-size) with the least power of two $`q\ge n^{2/5}`$. For large $n$ it supplies $n$ unit columns in dimension $`d=q^2=O(n^{4/5})`$ of coherence at most $`1/q`$. Let $B$ denote these columns as a matrix and $`G=B^\mathsf T B`$. For local value $`f=\sqrt t(x+y/t-xy^2/(2t^2))`$, give the word a conditional standard-covariance Gaussian field with mean $`B(f_i)_i`$. The [Gaussian construction](i20-synth-gram.md#a-pointwise-finite-mixture) cancels (5) and creates cross terms $`-G_{ij}f_i f_j`$ with entry magnitudes at most $`t/q\le n^{-1/15}`$.

For clarity, the growing scale changes the label cost. Using proposal covariance $`I+nt BB^\mathsf T`$, the log density ratio is bounded above by

```math
 \tfrac12\log\det(I+nt G)+\frac{\sum_i f_i^2}{2nt}
 =O(d\log n)+O(1)=o(n)
```

by completing the square and using trace $n$. As in `3230bd9e5`, sample from the proposal, estimate all conditional density ratios simultaneously to relative accuracy $`1/n`$ by multiplicative Chernoff, and weight by unconditional field density divided by proposal density. The sample count needed is at most the ratio bound times $`O(n^3)`$ by a union bound over $`10^n`$ words. Normalization preserves vanishing relative error to $`p_t^{\otimes n}`$. Thus $`\exp(o(n))`$ labels suffice at vanishing cap without a finite completion. Both counterexamples use full-support tables. They exploit the difference between a fixed local identity and approximations with unbounded local coefficients.

## What does work when the local price is finite

Suppose a finite positive price $s$ exists. It is attained by compactness on bounded sets after taking the quotient by constants and linear features. The following argument proves (1) sufficient, and necessary when $W$ has independent coordinates modulo constants.

### Sufficiency with or without redundancy

Take coordinates $Z$ forming an orthonormal basis for the centered feature space under the uniform letter law. Write $`W=w_0+B Z`$ with $B$ of full column rank. A symmetric capped representative $C$ is feasible when $`D=B^\mathsf T C B\succeq0`$ and $`\log p=Z^\mathsf T D Z/2`$ modulo affine functions. See [the polynomial criterion](i20-mix-featurecap.md) at `125367664`, independently [checked](i20-check-featurecap.md) at `d6579429e`. Use $C$ with cap $s$. In [the block Gaussian construction](i20-mix-blockgram.md#construction-on-every-supported-gram) at `7ea6486de` take local signal $`D^{1/2}Z`$ and the scalar Gram of (1). The local quadratic cancels exactly, and $`-G_{ij}C`$ in the original features implements every cross term up to free fields. Its entries have magnitude at most $`a_{ij}`$. Fixed signal dimension and bounded norm give vanishing relative error with $`\exp(o(n))`$ labels from the cited Gaussian envelope.

### Necessity for independent features

Assume $B$ is square invertible. Positive semidefiniteness then holds in the original coordinates, and the entry cap of a positive semidefinite matrix is its largest diagonal entry by the two-by-two principal minors. From a successful mixture take a positive component with affinity at least $`e^{-o(n)}`$ to the product, by overlap, Cauchy–Schwarz and positive approximation. Apply the [finite-block comparison](i20-mix-blockgram.md#score-coordinates-and-the-large-scales) checked at [`8d33ab1f2`](i20-check-blockgram.md). We detail why its hypotheses persist and how to retain the exact caps as in [the sign-pair repair](i20-mix-cappedgraph.md) at `9c90ecaac`, [checked](i20-check-cappedgraph.md) at `f7febcdde`.

Complete $Z$ to an orthonormal basis of all nonconstant functions under uniform measure, setting all additional interaction rows and columns to zero. The distance identity on the letter simplex, activation by a uniform letter with probability $`|\Omega|\min p`$, and the two comparison walks use only this complete basis, a score linear within each block, and the sublinear divergence budget. These remain valid on any finite alphabet and in any orthonormal basis. A cross block in the reduced coordinates is $`J_{ij}=B^\mathsf T A_{ij}B`$. Taking an exterior section changes only fields. Write $J$ for the full symmetric interaction array with these blocks above the diagonal and transposes below, with zero diagonal blocks.

Let $`L=\max_{\|v\|=1}\|Bv\|_1`$, where $v$ uses the reduced coordinates. Then $`|v^\mathsf T J_{ij}w|\le L^2 a_{ij}`$ for unit vectors, also after padding and projecting to the used coordinates. Choose the fixed bottom scale of [the scale extraction](i20-mix-blockgram.md#summing-and-extracting-groups) at least $`4sL^2`$. In every extracted group the parent compresses to one unit vector per block, with resulting diagonal at least one quarter the current scale. The off-diagonal entries are negated compressions of $`J_{ij}`$. Thus unit normalization enforces (1) with no tolerance, leaving the parent's rank and trace estimates unchanged. Taking a larger bottom scale only improves the discard bound. This leaves the bounded upper spectrum case.

On any linear-sized terminal group take an exterior section of the original component with at least the original affinity, and call its size $m$. A sublinear group costs at most its size by identity directions. We use [the bounded upper spectrum proof](i20-mix-blockgram.md#bounded-upper-spectrum-on-a-terminal-group) through the estimate for shifted local laws. Its inputs are the positive finite table, independence of the retained features modulo constants, linear fields and bilinear cross scores. Here linear independence gives uniformly bounded inverse covariance near the target, the orthonormal basis gives the signed letter tilts used there, and all shifts annihilating constants and $Z$ preserve every linear mean. The proof uses no additional product property of the alphabet.

After preliminary deletions of $`o(m)`$ blocks that proof gives a block diagonal price $`D_i\succeq0`$ of uniformly bounded norm with

```math
 \mathrm{diag}_{i}(D_i)-J=H-R,\quad H\succeq0,\quad\space
 \mathrm{rank}(H)=o(m),\quad \|R\|_*=o(m),\quad R\preceq C_0 I.
```

The diagonal blocks of $R$ vanish. For any signed vector $v$ on letters annihilating constants and $Z$, any subset $S$ of blocks and sufficiently small fixed $`t\gt0`$, the parent's shift comparison gives

```math
 t\sum_{i\in S}\sum_x v(x)\space
 \left(\tfrac12 Z(x)^\mathsf T D_i Z(x)-\log p(x)\right)\space
 \le O_v(t^2)|S|+o(m).
```

Use both signs of each vector in a fixed basis of the annihilator and choose the subsets of indices with positive and negative pairings separately. Let $m$ grow and then send $t$ to zero. The projected errors modulo affine functions of $Z$ tend to zero in mean norm. This recovery of all contrasts is also in [CHECK's finite-block argument](i20-check-blockgram.md).

Set $`C_i=B^{-\mathsf T}D_iB^{-1}`$. By compactness the deficits $`(s-\max_j(C_i)_{jj})_+`$ sum to $`o(m)`$. Otherwise a fixed positive fraction with a fixed deficit would include a sequence converging to an exact completion of cap strictly below $s$. Compress each block to $`B^{-1}e_j`$ at a maximizing coordinate $j$ for that block. These vectors have uniformly bounded norm and disjoint supports. The diagonal prices become $`(C_i)_{jj}`$, and every off-diagonal becomes a negated actual scalar entry of $`A_{ij}`$ with magnitude at most $`a_{ij}`$.

The compressed residual still has vanishing diagonal, upper spectrum bounded by a fixed constant and nuclear norm $`o(m)`$. As in [the terminal diagonal repair](i20-mix-cappedgraph.md#bounded-upper-spectrum-at-the-terminal-group), add exactly the diagonal deficits. For each fixed small $`\alpha\gt0`$ the principal restriction argument of [`cf6ba9129`](i20-check-completion.md) permits deletion of at most $`\alpha m`$ indices and partition into boundedly many groups on which a further diagonal $`O(\alpha)I`$ makes the remainder positive. Its total trace is $`o(m)+O(\alpha)m`$. The partitioned positive first term still has rank $`o(m)`$. Normalize the entire matrices by their diagonals, now at least $s$. This gives (1) entrywise. The cost $`\mathrm{tr}(G(I+G)^{-1})`$ is at most the first rank plus the normalized remainder trace, and the deleted indices cost at most their count. Taking $`\alpha`$ arbitrarily small gives sublinear minimum terminal cost. As in the parent this effective cost is equivalent to sublinear log determinant on unit Gram matrices.

The remaining steps are unchanged. The large-scale groups and discarded blocks cost at most any prescribed positive fraction of the size plus a sublinear error after fixing the parameters. A fixed number of fresh sections covers all but an arbitrarily small fraction because each uniform activation captures a fixed positive proportion. Direct sums between groups preserve all caps. This proves necessity.

For all proper nonconstant sign products, $B$ may be the identity. Each complementary pair contributes one entry to the full coefficient $J$ of the local log law. There are $`2^{d-1}-1`$ such pairs. Equal allocation with two-by-two positive rank-one blocks attains $`s=|J|/(2^{d-1}-1)`$ as in [the complete-graph calculation](i20-mix-featurecap.md#binary-control-at-every-order). Hence this same explicit price works on all graphs and for all edge caps.

## Redundant features with a finite price

The finite-price sufficiency proof used no invertibility. For necessity with a rectangular $B$, define

```math
 s_-=\inf_D\max_{\|Bv\|_1=1} v^\mathsf T Dv ,
```

where $D$ runs over positive semidefinite matrices in reduced coordinates with $`Z^\mathsf T D Z/2`$ agreeing with $`\log p`$ modulo affine functions. For a feasible nontrivial table, $`0\lt s_-\le s`$. Indeed $B$ has full column rank, so the objective controls the operator norm up to a fixed factor. Zero would imply an affine table by compactness, and a capped lift at price $s$ bounds each quadratic test by $s$. This definition is invariant under invertible changes of reduced coordinates.

The necessity proof gives (1) at $`s_-`$. Choose a maximizing vector for each $`D_i`$ in place of $`B^{-1}e_j`$. Its length is uniformly bounded by injectivity of $B$ and its pairings with cross blocks are bounded by $`a_{ij}`$ by the two unit one-norm constraints. Compactness and the same projected error argument control the sum of deficits from $`s_-`$. This proves the two bounds. In particular when the nonzero caps are uniformly bounded away from zero these prices give equivalent tests by [SYNTH's uniform reduction](i20-synth-recap.md) at `0bb1072a0`. That result replaces an uncapped supported Gram of sublinear cost by one whose largest off-diagonal magnitude tends to zero. It does not imply proportional reduction at arbitrarily small edge-dependent caps.

### Why a directional price can be smaller

Take the ten equally spaced angles $`\theta_j=2\pi j/10`$, $`0\le j\le9`$. Let $B$ have orthonormal columns with entries $`\cos(\theta_j)/\sqrt5`$, $`\sin(\theta_j)/\sqrt5`$ and $`(-1)^j/\sqrt{10}`$. On the alphabet $`z\in\{-1,0,1\}^3`$ take $`W=Bz`$. Let $`X_{ij}=\mathrm{sign}(\cos(\theta_i-\theta_j))`$. Direct summation gives

```math
 B^\mathsf T X B=\mathrm{diag}(\lambda,\lambda,2)=D_0,\qquad\space
 \lambda=2+4(\cos(\pi/5)+\cos(2\pi/5))=2+2\sqrt5.
```

The first two columns are the real and imaginary parts of the first Fourier mode up to normalization. The last column is the alternating mode. The first row of $X$ has plus signs at indices $`0,\pm1,\pm2`$ and minus signs elsewhere, yielding the stated eigenvalues.

Use $`D=\mathrm{diag}(\lambda,\lambda,0)`$ and $`\log p(z)=z^\mathsf T D z/2+\mathrm{constant}`$. This reduced quadratic is unique modulo affine terms, by finite differences on the ternary cube. There is a finite lift, for instance $`B D B^\mathsf T`$. Since $`D\preceq D_0`$, every vector test in $`s_-`$ is at most one by the capped representative $X$ of $`D_0`$.

In contrast take $`L=\mathrm{diag}(1,1,-1/4)`$. Each entry of $`BLB^\mathsf T`$ equals $`\cos(\theta_i-\theta_j)/5-(-1)^{i+j}/40`$ and has the sign of $`X_{ij}`$, since the smallest absolute cosine is $`\cos(2\pi/5)\gt1/8`$. For every representative $C$ of $D$ at cap $s$,

```math
 2\lambda=\langle D,L\rangle=\langle C,BLB^\mathsf T\rangle\space
 \le s\langle X,BLB^\mathsf T\rangle=s(2\lambda-1/2).
```

Thus $`s\gt1`$. Even positive semidefinite test matrices in place of the individual directions cannot witness the larger price by this route, since $`D_0`$ dominates $D$ in every such test and has an entry-one lift. This is a separation of **local prices**. It gives no graph on which the two fixed multiples of the cap are operationally different. A uniform proportional shrink theorem for every individual Gram entry would settle this finite-price gap.

## Verification boundary

[Lean](i20-mix-blockcaps.lean) verifies `BlockCaps.curvature`, `wrong` for the conditional gap, `aligned` for the centered field gain and `approximation` for (5). Lean 4.19.0 on prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `lean --trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. The measure change, reveal argument, transfer, spectral comparison and asymptotics are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-blockcaps.py`. The [exact finite tests](i20-mix-blockcaps.py) check 258 conditional rows, 5,184 four-block words under skew scores with 9,261 positive weighted error terms, 54,120 count-section scores, and 30 rank-one identities. Independent verification of the new deductions and priority are open.

The six-letter separation uses the same local features and target throughout. It rules out a price fixed by those data, including a rule that insists on exact local completion. No impossibility is asserted here for a price depending on the horizon or a test using the desired approximation accuracy. For finite feasible redundant features the unresolved issue is proportional reduction or a graph separating the two prices. No class obligation changes.
