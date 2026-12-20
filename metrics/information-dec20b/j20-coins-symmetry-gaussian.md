# Exact feedback removal for normalized interactions with a hidden input

**COINS · j20-coins-symmetry · 20 December 2026.** A hidden input can interact with a noisy report through its fluctuations of order $`\sqrt n`$. For arbitrary fixed positive channels, the class below admits an exact test for vanishing TV with sublinear communication. The test is a mixture of Gaussian laws in fixed dimension, with covariance constraints from single-site deterministic response maps. **A single sublinear forward message suffices whenever an interactive sublinear protocol works.** At identical reference channels, two cosine perturbations of amplitude one half fall on opposite sides of the test.

The earlier [smoothing theorem](j20-coins-symmetry-smoothing.md) at `6afbee2b2` treats count residues below this scale. It allows unrestricted input components. Here the step that reaches the fluctuation scale uses an extra conditional independence.

## Experiment and exact test

The input letters are pairs $`(H,D)`$ drawn iid with $`\Pr(H=h)=\pi_h`$ and $`\Pr(D=d\mid H=h)=p_h(d)`$. Only Alice sees them. Bob sees independent letters through a channel $`A_h(y)`$ that ignores $D$. The reference report has letters $`Z`$ through a channel $`B_h(z)`$ also ignoring $D$, plus an independent fair bit $L$ per letter. All these fixed finite probabilities are positive. Private coins and independent shared seed are free. Score the joint law of the input and report in TV. No observation is scored. Allow a total of $`o(n)`$ worst bits including both directions.

For letters $d,z$ let $`e_d,e_z`$ be indicator vectors with one reference entry dropped in each alphabet. Use the same omission in probability vectors. For any categorical law $v$ let $`C(v)=\mathrm{diag}(v)-vv^\top`$ on retained entries. Use the following concatenated vector over $h$, and the tag sign

```math
W_{n,h}=n^{-1/2}\sum_{i:H_i=h}(e_{D_i}-p_h)\otimes(e_{Z_i}-B_h), \qquad J=(-1)^{\sum_i L_i}.
```

Take a fixed continuous function $g$ with $`|g|\le1/2`$. The target density relative to the reference input-report law is

```math
1+Jg(W_n).\qquad (1)
```

This is permutation invariant and within the required bounds. Every proper projection given the input is exactly product by averaging at least one omitted fair bit.

For a deterministic map $`f:\mathcal Y\to\mathcal Z`$ write $`b_{hf}`$ for its output distribution under $`A_h`$. Use probability vectors $r$ on this finite set of maps satisfying the full row constraints $`\sum_f r_f b_{hf}=B_h`$ for every $h$. Set

```math
\Sigma=\bigoplus_h \pi_h C(p_h)\otimes C(B_h),\qquad G_r=\bigoplus_h \pi_h C(p_h)\otimes\sum_f r_f C(b_{hf}).\qquad (2)
```

Write $`\Phi_V`$ for the centered Gaussian of covariance $V$, allowing singular laws. The limiting joint distribution of $`(W_n,J)`$ under (1) is

```math
\nu(dw,j)=\tfrac12(1+jg(w))\Phi_\Sigma(dw),\qquad j=\pm1 .
```

This follows from the ordinary central limit theorem and bounded continuity. Our criterion is the existence of a distribution of a location $a$, a feasible $r$ and a sign $J$ such that

```math
(a+N,J)\sim\nu,\qquad N\mid a,r,J\sim\Phi_{G_r}.\qquad (3)
```

The potential locations are unconstrained apart from this identity. We prove necessity even on any successful subsequence of block lengths, and sufficiency for one-way coding at all sufficiently large lengths with vanishing normalized communication. Thus failure gives a positive asymptotic TV gap at sublinear total cost.

## A two-copy fact about observation responses

Draw iid triples $`(H_i,Y_i,Y'_i)`$ with two independent observations given each $`H_i`$. Use any two fixed deterministic block responses, one on each observation word. Except with probability exponentially small at any fixed positive tolerance, the empirical law of the hidden letter, the two observations and the two responses is within that tolerance of

```math
\mathrm{conv}\left\{ \mathcal L(H,Y,Y',f(Y),f'(Y')):\ f,f'\text{ deterministic letter maps}\right\}.\qquad (4)
```

The bound is uniform in the block maps. Here the word hidden in the game is $H$, since neither of its two players sees it. In the protocol Alice does see $H$.

To justify this use [Rao, Parallel Repetition in Projection Games and a Concentration Bound, Theorem 7, p. 6](https://homes.cs.washington.edu/~anuprao/pubs/parrep.pdf#page=6). It gives exponential upper tails above the optimal one-game score for any fixed two-player classical game with a binary winning predicate and a fixed positive excess. If (4) fails, compactness and separation give one of finitely many payoffs in $`[0,1]`$ whose empirical score exceeds the one-letter maximum by a fixed amount. Given the two observation words, the hidden letters are independent, so replace each payoff by its expectation given both observations and response letters at exponentially small error probability, using part of the excess. The resulting payoff is a bounded function of the two questions and two answers.

Here is an explicit passage from real payoffs to that binary theorem. Add independent uniform labels from $`\{1,\ldots,M\}`$ to each player's question. Draw an independent binary entry of the prescribed mean for each pair of enlarged questions and answers. For any fixed pair of original questions and any functions of the local labels into answers, the average over the $`M^2`$ label pairs concentrates within a small prescribed tolerance of its mean, with failure probability exponentially small in $`M^2`$. This beats the exponential in $M$ number of such functions. Fix a successful predicate with $M$ a sufficiently large constant. Its optimal value exceeds the original optimum by at most that tolerance, since the comparison means average deterministic original strategies. For repeated original strategies ignoring labels, conditional on the original records the labels give independent scores with means within the same tolerance of their payoffs. Hoeffding and Rao's theorem now give the required claim.

## Conditioning and a bound on the covariance of a word

Fix all independent tapes in the interactive simulation. For a transcript, including the final sign Bob sends for this proof only, the records form a rectangle. Given $`H^n`$, the two sides $`D^n`$ and $`Y^n`$ remain independent on this rectangle. The first is a product with rows $`p_{H_i}`$ restricted to an event. The second is a product with rows $`A_{H_i}`$ restricted to an event, and the response $`Z^n`$ is a fixed function of that word for the chosen transcript and tapes. The negative log probability of either event, conditional on $`H^n`$ and tapes, is at most a deterministic $`b_n=o(n)`$ with probability tending to one. Indeed sum over the subexponential leaf count, taking $`b_n`$ above its natural logarithm by $`\sqrt n`$. Include an extra $`O(\log(n+1))`$ allowance below.

We shall condition the observation side further by a field of conditional entropy $`o(n)`$. For clarity, a bounded vector $`V\in\mathbb R^{O(n)}`$ of squared norm at most $n$ can be split so that its conditional covariance has operator norm at most $l$, with entropy at most $`O(n/l)`$. We only use finite support vectors. While the top eigenvalue $v$ exceeds $l$, quantize the centered projection on a unit eigenvector into intervals of width $`\sqrt v`$. The quantized integer has bounded second moment and hence bounded entropy, for example by comparison to probabilities proportional to $`(1+|k|)^{-2}`$. Expected trace of the covariance drops by at least $`3v/4`$, since residual variance in the chosen direction is at most $`v/4`$ within each interval. Every split is proper so the finite tree terminates. Sum expected trace losses to bound expected depth, then use the entropy chain rule.

Apply this to the concatenated vector of retained report indicators $`V_i=e_{Z_i}`$. Choose $`l=l_n\to\infty`$ sufficiently slowly that $`l_n\sqrt{b_n/n}\to0`$. Include the split index in the conditioning. By Markov applied to conditional self-information, with probability approaching one the final observation event still has probability $`\exp(-o(n))`$ or greater given the signal word and tapes. This index can depend on the signal word. It is used in the proof only, and does not change the fixed response map on the rectangle.

Write $`m_i=\mathbb E[V_i]`$ on this record. Additionally condition the first side on the location vector

```math
a_{n,h}=n^{-1/2}\sum_{i:H_i=h}(e_{D_i}-p_h)\otimes(m_i-B_h)
```

rounded to a mesh of $`1/n`$. This has polynomial range so the first-side restriction still costs at most $`b_n`$ with high probability, enlarging the logarithmic allowance. For each observation split sum the probabilities of the discarded input events, then average over splits before summing over transcripts. The two sides are still independent on the record.


## The residual fluctuations

The rounded location leaves, up to vanishing error, the same expression with $`V_i-m_i`$ in place of $`m_i-B_h`$. On a retained record couple the restricted hidden word $`D^n`$ to a fresh product word $`D^{0,n}`$ with rows $`p_{H_i}`$, independently of the observation side. The expected Hamming distance is at most $`\sqrt{n b_n/2}`$. Indeed take maximal couplings of the successive conditional letters to the product factors, and apply Pinsker and Cauchy–Schwarz to the chain rule for divergence in nats. Conditional on the two words the change of each residual coordinate has mean zero and second moment bounded by $l$ times the fraction of disagreements, by the operator norm bound. The total mean square tends to zero.

With the fresh word, condition on the report. This gives a sum of independent centered bounded terms divided by $`\sqrt n`$. Its covariance in block $h$ is

```math
 C(p_h)\otimes \frac1n\sum_{i:H_i=h}(V_i-m_i)(V_i-m_i)^\top .
```

The latter empirical matrix concentrates about its conditional mean. Products of indicators of two letters at one site are zero or a single indicator, so each entry is an affine function of the concatenated vector with squared coefficient norm $`O(1/n)`$. Its variance is $`O(l/n)`$. Write

```math
G_n=\bigoplus_h C(p_h)\otimes \frac1n\sum_{i:H_i=h}C(m_i) .
```

For each fixed Fourier argument, conditional characteristic functions of $`W_n`$ on retained records differ by $`o(1)`$ from those of a Gaussian with the rounded location and covariance $`G_n`$. This is uniform by the preceding bounds and Taylor expansion of each fresh factor with third-order errors summing to $`O(n^{-1/2})`$. It includes singular covariances.

### Comparing the covariance to deterministic responses

Take two independent observation replicas on the conditioned record, producing $`V_i,V'_i`$. Their expected half squared outer difference is $`C(m_i)`$. We claim the empirical joint law in (4) approaches its stated convex hull in probability under this replication. To see this, bound the conditional probability of failure for each signal word by the corresponding unconditional-on-observation-event probability given that signal word, divided by the square of the observation event probability. On the retained records this divisor is at least $`\exp(-o(n))`$. The numerator depends on the transcript and tapes but does **not** require a union over the extra split, which did not alter the response map. Average over the retained splits at each signal word, then sum over the $`2^{o(n)}`$ transcripts, integrate the original iid signal word and tapes, and use the exponential bound in (4). This proves the claim. Conditional expected empirical laws consequently approach the same convex hull in probability by boundedness and convexity. Both response marginals with $H$ approach $`\pi_h B_h`$, since taking one replica preserves the original law when averaged over records and the target has bounded density.

For a pair of letter maps in (4), conditional on $h$, the expected half outer difference equals

```math
\tfrac12\big(C(b_{hf})+C(b_{hf'})+ (b_{hf}-b_{hf'})(b_{hf}-b_{hf'})^\top\big) .
```

Take the mixture of either map chosen with equal probability. Discarding the positive semidefinite last term and using the two marginal limits shows that every limiting covariance is at least some feasible $`G_r`$ in positive semidefinite order. More explicitly, choose for each record nearest convex combinations in (4) for its conditional expected empirical law and keep the resulting distribution $`r_n`$ of one of the two maps. The row constraint errors and negative eigenvalue deficits for $`G_n-G_{r_n}`$ converge to zero in probability. Approximate choices from finite nets suffice.

The locations are tight because $`W_n`$ is tight and the residual after coupling has bounded second moment on the retained records. Assign arbitrary bounded values on discarded records. Extract a joint limit of location, sign, covariance and map distribution. The characteristic function conclusion shows that $`\nu`$ is the mixture with that limiting location, sign and covariance. Almost surely the latter dominates $`G_r`$ for the accompanying feasible $r$. A Gaussian with the excess covariance can be added independently to the location conditional on this limiting record. This proves (3).

## One-way construction

Assume (3). We first allow a fixed small fraction $`\delta\gt0`$ of input letters to be sent, and then take a diagonal sequence with $`\delta\downarrow0`$. Use the first $`\lfloor\delta n\rfloor`$ sites as a reserve, the rest as the core. Sample $`(a,r,J)`$ publicly as in (3), independently of the input. At each core site draw an independent public map from $r$, denoted $`f_i`$. Bob uses $`Z_i=f_i(Y_i)`$. Alice sends the core counts by $`(H,D,f)`$ using $`O(\log(n+1))`$ bits and all reserve inputs. The counts let Bob compute the conditional core mean of $W$,

```math
M_h=n^{-1/2}\sum_{i\ \text{core}:H_i=h} (e_{D_i}-p_h)\otimes (b_{hf_i}-B_h) .
```

In the reserve generate independent letters from $`B_{H_i}`$. Inside each $h$ prescribe shifts of the $`(D,Z)`$ count table on the retained entries equal to the nearest integers to $`\sqrt n(\sqrt{1-\delta}\,a_h-M_h)`$. Balance each row and column using the reference entries. Make the required changes within each input letter. They leave the report counts by $h$ fixed and change $`W_n`$ by the prescribed shifts divided by $`\sqrt n`$. The shifts are tight on that scale by independence of the core maps and their row constraints, and all reserve cells grow linearly in probability. On infeasibility allow arbitrary actions at vanishing cost. Generate the bit word uniformly given its chosen sign. A common uniform permutation and inverse permutation as in [the residue construction](j20-coins-symmetry-residues.md) give uniformity within the orbits of the input-report table for the main letters. Conditional on these letters and the input, both bit words are uniform given their sign. Thus joint TV reduces to the count table and sign. All simulation choices after sampling $`(a,r,J)`$ depend only on finitely valued maps, rounded tables and signs for each length. A sufficiently accurate finite shared draw of the public maps, sign and rounded location suffices. In particular one can round $a$ to mesh $`1/n`$ on growing compact boxes first, assigning the negligible tails an arbitrary value.

### Checking the count law in TV

Work along any sequence of fixed input words for which both parts have empirical input laws converging to $`\pi_h p_h(d)`$. Atypical words cost vanishing probability by the law of large numbers, equivalently one may couple all input words as prefixes and work almost surely. Given the input, use the two statistics $W_n$ and

```math
U_{n,h}=n^{-1/2}\sum_{i:H_i=h}(e_{Z_i}-B_h) .
```

These are a fixed invertible linear transformation of the table of centered report counts by input, with the reference output column dropped, divided by $`\sqrt n`$. Indeed the individual retained $D$ rows are recovered by adding $`p_h(d)U_{n,h}`$ to the respective $W$ rows, then the last row by subtraction.

Under the product reference the limiting pair has independent Gaussian components of covariances $`\Sigma`$ and $`\Lambda=\bigoplus_h\pi_h C(B_h)`$. This follows by independence and the empirical input frequencies, since the centered $D$ coefficients average to zero within $h$. Under the core construction, conditional on the fixed branch $`(a,r,J)`$, take core $W$ minus $M$ and core $U$ with the displayed normalization. They have limiting independent centered Gaussian laws of covariances $`(1-\delta)G_r`$ and $`(1-\delta)\Lambda`$. Indeed for $W$ the per-site noise is $`e_{Z_i}-b_{hf_i}`$, while for $U$ the full letter has marginal $`B_h`$. Their cross covariances again average to zero by centering in $D$. Apply the bounded-summand central limit theorem. The formal shift adds $`\sqrt{1-\delta}\,a`$ up to rounding. The independent reserve adds the centered Gaussian limit with covariances $`\delta\Sigma,\delta\Lambda`$.

These limits hold in TV after returning to the original count lattice by cell integration. To spell this out, jitter the dropped-column integer counts by an independent vector uniform in the unit cube before centering, scaling and applying the linear map. This preserves TV when done to both laws. For the reserve alone the jittered centered counts converge in TV to their nonsingular Gaussian limit, by the multinomial formula and Stirling on bounded normalized boxes, and tightness outside. Each input row has positive limiting proportion and every retained and reference probability is positive. The same applies to the whole reference. The reserve jitter is the jitter for the final integer table. Convolution with the limiting reserve density takes weak convergence of the shifted core to convergence in TV, by pointwise convergence of densities and Scheffé's lemma. This proves the claim even for a singular core. Average over branches by dominated convergence. For the target use (1) on the reference and bounded continuity of $g$, since jitter changes $W_n$ by $`O(n^{-1/2})`$.

Consequently the limiting constructed law has the correct independent $U$ factor, and its remaining variables have law

```math
(\sqrt{1-\delta}\,W+\sqrt\delta\,N_0,J),\qquad (W,J)\sim\nu,\quad N_0\sim\Phi_\Sigma\ \text{independently}.
```

This converges in TV to $`\nu`$ as $`\delta\downarrow0`$, by continuity of dilation and translation of integrable densities on each sign. If the residual dimension is zero, the sign alone suffices. This gives the required diagonal sequence with one forward message of sublinear worst length and no feedback.


## A sharp frequency cutoff

Take $H$ and $D$ independent fair bits, binary observations with crossover $`1/4`$ from $H$, and binary reference reports with crossover $`3/8`$ from $H$. Use the $`h=0`$ component $w$ of the two-dimensional $W$, with one binary indicator retained per coordinate. Set $`g(W)=\alpha\cos(tw)`$, $`0\le\alpha\le1/2`$. The reference variance in each component is $`S=15/512`$. In a feasible template mixture the probabilities of the identity and the complement must differ by $`1/2`$, by comparing the two report rows. Hence at least half the weight is on nonconstant maps. Half identity and one quarter on each constant attain the minimum simultaneously in both coordinates. This gives $`G_r\succeq v\,\mathrm{Id}`$ with equality possible, $`v=6/512`$.

Thus (3) is equivalent to a representation with exactly that minimum covariance. Necessarily the unmarked first location has Gaussian law of variance $`S-v`$, by division of characteristic functions. The unique signed difference between the two sign submeasures of this location must have density relative to that Gaussian equal to

```math
\alpha\exp\!\left(\frac{t^2 Sv}{2(S-v)}\right) \cos\!\left(\frac{t S}{S-v}a_0\right).
```

Indeed, conditioning the location on its sum with the independent normal gives conditional mean $`(S-v)w/S`$ and variance $`v(S-v)/S`$. The displayed density gives the required posterior sign mean. Uniqueness follows because Gaussian convolution is injective on finite signed measures by Fourier transformation. Such a sign exists exactly when the amplitude is at most one. The other component can then be generated with independent Gaussian location of the same variance. Thus the exact criterion is

```math
\alpha\le \exp(-5t^2/512).
```

At amplitude one half, $`t=8`$ is achievable by one-way simulation while $`t=9`$ has strictly positive limiting lower error even allowing sublinear interaction. The existence of a gap follows since any subsequence approaching zero would satisfy (3).

## Scope

The [hidden count theorem](j20-coins-symmetry.md) at `29cc87205` controls transcripts, but an entire report word may have linear entropy. The proof here uses a conditional split of the report and two observation copies. The [earlier count covariance check](../information-dec20/i20-check-covariance.md) at `32a39edb2` gives a related smoothing argument for product simulation. Here both signs must be approximated in TV with their own generally nonnormal densities. Neither the parity example at `5525e6a75` nor its [permuted selector control](j20-synth-orbit.md) at `c80f3effc` decides this fluctuation test. The distinction from general $`(X,Z)`$ counts is the exact product conditional on $H$ before restricting to a rectangle. The proof does not characterize the remaining fluctuations involving $H$ itself against an unrestricted report. Those can be part of a general symmetric perturbation. The unrestricted symmetry question and the separate iid feedback comparison remain open. No priority or independent verification is claimed.

## Reproduction

[Python](j20-coins-symmetry-gaussian.py) checks all 32 binary map-pair and signal cases, nine feasible weight vectors on the denominator-32 grid, the exact probability of failure for balanced shifts on three two-row reserves, a rational bracket around $`\log 2`$ in nats and 82 conditional Gaussian sign means by quadrature. [Lean](j20-coins-symmetry-gaussian.lean) checks the replica identity, trace budget, balanced shift, binary covariance lower bound and attenuation algebra with `propext`, `Classical.choice` and `Quot.sound`. The parallel repetition transfer, probability limits, necessity and coding proof are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-symmetry-gaussian.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-symmetry-gaussian.lean)
```
