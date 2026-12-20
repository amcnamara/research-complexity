# Learning with imperfect fits by pricing the reuse of sampled prefixes

RANK · `i20-rank-robustposterior` · 20 December 2026 · start `8696a7d39` · [exact posterior method](i20-rank-exactpath.md) · [inverse trace check](i20-check-exactpath.md) · [reverse sampler transfer](i20-rank-robustposterior-transfer.md) · [trimming tests](i20-synth-trim.md)

## Result

Fix the alphabet bound $`q\ge2`$. An unknown law $P$ on $N$ ordered sites has, at each full prefix cut $t$, a possibly unrelated joint probability fit of nonnegative rank at most $r$ and TV error $`\alpha_t`$. Write $`A=\sum_t\alpha_t`$. Neither fits nor errors are supplied. Training has independent original words and fresh independent suffix repeats only at prefixes of original words. A repeat confers no right to sample at its descendants.

For $`0\lt\varepsilon,\beta\lt1/2`$, a learner returns rational quantum instruments producing a law $G$ with

```math
\Pr\left\{\mathrm{TV}(P,G)\le C_q\sqrt A+\varepsilon\right\}\ge 1-\beta .
\qquad (1)
```

The constant depends only on $q$. Sample counts, bit work, description length and paid dimension are polynomial in $`N,2^r,1/\varepsilon,\log(1/\beta)`$ and input bit lengths, for fixed $q$. Thus logarithmic nonnegative ranks suffice. Every persistent control is charged. Time may select the instrument. This addresses [the exponential search gap](i20-rank-pathquantum.md#comparison-and-open-step) at `bfae5e133` for fixed alphabets.

I first learn one evaluable reverse law. This step only uses **ordinary rank of nonnegative joint probability fits**. The key is a replacement for the exact-rank stopping proof. Represent each prefix by signed interpolation weights on sampled prefixes called anchors. At each round the posterior fit has small log correlation with those weights. If the true log score is bad, use new suffix tests to update the interpolation. The empirical loss takes a maximum over those tests. Dual prices prevent the average interpolation from concentrating on unreliable anchors. Both the existence of a cheap comparator and the detection of a bad score use constant-factor convex hull coverage in the hidden rank space.

## Two uses of sampling in a low-dimensional space

Let a random vector have finite support in a space of dimension at most $r$. For $`0\lt\tau,\omega\lt1/2`$ take $m$ independent vectors, with $m$ polynomial in $`2^r,1/\tau,\log(1/\omega)`$. Except with probability $`\omega`$, simultaneously for every subset $I$ of sample indices,

```math
\Pr\{x\notin 2K_I\}\le 1-|I|/m+\tau,\qquad
K_I=\mathrm{conv}(\{0\}\cup\{\pm x_j:j\in I\}).
\qquad (2)
```

Indeed in the span of $K_I$ take a half-net of the polar unit ball in its own norm, of size at most $`5^r`$ by disjoint quarter-balls. Requiring the absolute values of the net functionals to be at most one, and imposing membership in this span, gives a set containing $K_I$ and contained in $`2K_I`$. This follows by approximating a norming functional and moving half the norm to the left. The complement is a union of at most $`k=2\cdot5^r+2r`$ open halfspaces, allowing two per linear equation for the span. This also handles zero span.

For clarity, halfspaces label $s$ points in at most $`(2s+2)^{r+1}`$ ways. Shift strict thresholds to avoid boundary ties on this finite list and count regions in parameter space, where each new hyperplane adds at most the previous region count in one lower dimension. For unions raise this bound to $k$. For $`m\tau^2\ge8`$, a violation of uniform deviation by $`\tau`$ leads with conditional probability at least half to a discrepancy larger than $`\tau/2`$ against a second sample, by Chebyshev for a fixed witness. Swap matched pairs in the two samples by independent coins. Conditional on the unordered pairs, Hoeffding and the labeling bound give failure at most

```math
4(4m+2)^{k(r+1)}\exp(-m\tau^2/8).
```

Doubling $m$ until this bound is below $`\omega`$ takes only polynomial final size, using conservative bit-length estimates. The representation and tests here are entirely for analysis.

**Prices.** On the event (2), give sample $j$ any price $`w_j\in[0,4]`$, even after seeing the sample. For each $x$ choose the smallest level $s$ with $`x\in 2K_{\{j:w_j\le s\}}`$, defaulting to level four if uncovered. Use a representation $`x=\sum_j c_j x_j`$ at that level with $`\sum_j |c_j|\le2`$, and choose zero for an uncovered point. The uncovered mass is at most $`\tau`$. Integration of (2) for the sublevel sets gives

```math
\mathbb E\sum_j |c_j| w_j\le 2\mathbb E s
\le 2m^{-1}\sum_j w_j+8\tau .
\qquad (3)
```

**Testing.** With all indices, a fresh vector lies in twice the absolute convex hull of the samples except on mass $`\tau`$. On that event every linear functional on this space is bounded in absolute value by twice its maximum absolute sample value, even for a functional chosen as a function of the fresh vector.


## One cut and its validation score

Use a current grouping of the sites into consecutive blocks, with block alphabet bound $Q$. Write $u$ for a prefix of whole blocks and $w$ for the remaining suffix. Let $`\pi,\mu`$ be the respective true marginals, $`P_u`$ the true suffix row, $`p(u,w)=P_u(w)/\mu(w)`$ on positive supports. At an internal cut with error $`\alpha`$, the fit can be adjusted to have marginals exactly $`\pi,\mu`$. Apply independent stochastic maps from each fitted marginal to its target by maximal coupling. Each map changes the joint law in TV by at most $`\alpha`$ and neither increases matrix rank. Denote adjusted conditional rows by $`x(u)`$. Then

```math
d(u)=\|P_u-x(u)\|_1,\qquad
\delta=\mathbb E_\pi d(u)\le6\alpha,\qquad
\mathbb E_{\pi\otimes\mu}(x(u)(w)/\mu(w))^2\le r .
\qquad (4)
```

The last inequality follows from summing squared singular values of the adjusted conditional expectation, a contraction of rank at most $r$.

Let $`\tau=2^{-E}`$ be an inverse polynomial specified below, $`R=\tau^{-2}`$, $`L=4E`$, and write $`[z]=\min(R,\max(1/R,z))`$. Given a baseline $`q_0(u,w)\in[1/R,R]`$ frozen at this cut, we seek a compressed predictor $v$ with small increase in

```math
\mathcal D(v)=\mathbb E_{\pi\otimes\mu}[p\log(p/v)-p+v].
```

Use $m$ iid anchors $`u_j`$ drawn from $`\pi`$ and satisfying (2) for $`x(u_j)`$. Enlarge $m$ by Hoeffding so $`\bar d=m^{-1}\sum_j d(u_j)\le\delta+\tau`$ with high probability. At round $i$ the prefix features are a simplex vector $`a_i(u)`$ with $2m+1$ coordinates, consisting of two signs per anchor and one null coordinate. Define

```math
c_j=a_{j,+}-a_{j,-},\qquad
\rho_j=a_{j,+}+a_{j,-},\qquad
C_j=2c_j,\qquad D_i(u)=2\sum_j \rho_j d(u_j).
```

Here these weights are from $`a_i(u)`$. The initial vector is concentrated at the null coordinate. Later vectors will use only expectations of stored suffix probes conditional on $u$.

Use the [exact posterior gradient solver](i20-rank-exactpath.md#the-gradient-solver) at `6192b2ea7` with `6c1011ea1`, changing the feature vector to $`a_i`$. Set $`J=2m+1`$, $`\zeta=\tau/(4m)`$, $`B=64RL/\zeta`$ and $`\kappa=\zeta/(16B)`$. For each suffix use

```math
h=b_i(w)\cdot a_i(u),\qquad v_i=[h],\qquad H_i=\log(v_i/q_0)/L .
```

Obtain $`\|b_i(w)\|_2\le B`$ and $`\|\mathbb E_\pi[a_i L H_i]+\kappa b_i\|_2\le\zeta/(10B)`$. Since $`|L H_i|\le2\log R\le L`$, all bounds in the solver hold. The clipping sign and the gradient equation imply, for every $w$,

```math
\left\|\mathbb E_\pi a_i H_i\right\|_\infty\le\tau,\qquad
\mathbb E_\pi(v_i-q_0)\le\mathbb E_\pi v_i L H_i
\le\mathbb E_\pi h L H_i\le\tau.
\qquad (5)
```

Thus $`\mathcal D(v_i)-\mathcal D(q_0)\le\tau-L\mathbb E_P H_i`$. A fresh original and its repeats permit validation of this last joint score.

### From a joint score to a loss on observable probes

After freezing the round, draw independent original prefixes $`v_k'`$ from $`\pi`$. Store probes $`g_k(w)\in[-1,1]`$ within $`\tau`$ uniformly of $`H_i(v_k',w)`$. The number of probes is chosen by (2) for the random functional

```math
x\longmapsto\sum_w x(w)H_i(v',w)
```

restricted to the span of the adjusted rows, with $`v'\sim\pi`$. This space of functionals has dimension at most $r$. For a simplex action $a$ define

```math
M_i(u,a)=\max_k \left|\left(P_u-\sum_j C_j(a)P_{u_j}\right)g_k\right|
```

where a row times a function is its expectation. The action $`a_i(u)`$ precedes these probes. By (2), outside mass $`\tau`$ of $u$, the absolute evaluation of $`H_i(u,\cdot)`$ against $`x(u)-\sum_j C_j x(u_j)`$ is at most twice its maximum absolute evaluation at the sampled tests. Replacing the latter evaluations by the stored tests and actual rows costs at most $`3\tau+d(u)+D_i(u)`$ before doubling. Replacing the original signed row costs at most $`d(u)+D_i(u)`$. On the exceptional set the actual signed evaluation costs at most three.

By (5), integrating $`\sum_j C_j(u)P_{u_j}H_i(u,\cdot)`$ costs at most $`4m\zeta/L\le\tau`$ using the raw gradient bound. We have proved

```math
|\mathbb E_P H_i|
\le 2\mathbb E_\pi M_i(u,a_i(u))+3\delta+3\mathbb E_\pi D_i(u)+10\tau.
\qquad (6)
```

This step uses no small singular value and no estimate of a cross-prefix likelihood. A single exceptional anchor could have large $`d(u_j)`$. The next step controls its total use.


## Interpolation with a charge for anchor reuse

Run projected gradient descent separately at each $u$ on the simplex and projected gradient ascent on one shared price vector $`\lambda_i\in[0,2]^m`$, starting at zero prices. The per-round objective to minimize in $a$ and maximize in prices is

```math
M_i(u,a)+2\sum_j\lambda_{ij}\big(\rho_j(a)-1/m\big).
\qquad (7)
```

The actual primal update uses a smooth approximation. If there are $l$ probes, write the $2l$ signed expressions inside the maximum as $`s(u)+Fa`$. Replace the maximum by

```math
\max_{z\in\Delta_{2l}}\left\{z^\top(s(u)+Fa)-\tau\|z\|_2^2/2\right\},
```

where $`\Delta_k`$ denotes the probability simplex with $k$ coordinates. Its gradient in $a$ is $`F^\top z`$ for $`z=\Pi_{\Delta_{2l}}((s(u)+Fa)/\tau)`$, by completing the square and the unique maximizer. Use fixed estimates of the anchor probe means to accuracy $`\tau`$, clamped to the unit interval with signs. These means determine $F$ and its entries have modulus at most two. The analyzed $`s(u)`$ uses true probe means. The resulting smooth loss differs from $M_i$ by at most $`3\tau`$, pointwise on the simplex. The price update uses estimates of $`\mathbb E_\pi\rho_j(a_i)`$ to accuracy $`\tau/(8m)`$ from fresh original prefixes and their repeats.

One explicit choice, with common probe count $l$ in each round, is

```math
\eta=\tau/(10^4 J(l+1)),\qquad
T=\left\lceil 100m/(\eta\tau)\right\rceil .
```

The primal update subtracts $`\eta`$ times the smoothed gradient including prices and projects onto the simplex. The dual update adds $`2\eta`$ times the estimated mean usage minus $`1/m`$ inside the same multiplier and projects into the box. This order uses pre-update actions for both gradients.

Denote averages over rounds by an overline and let $`\mathcal L_i(a,\lambda)`$ denote (7) integrated over prefixes for a function $`a(u)`$. For any fixed comparator $`a_*(u)`$ and any fixed $`\lambda_*`$ in the box,

```math
\overline{\mathcal L_i(a_i,\lambda_*)}
\le \overline{\mathcal L_i(a_*,\lambda_i)}+10\tau.
\qquad (8)
```

Indeed, expanding the squared distance after a gradient step and using contraction under projection gives average regret at most squared diameter divided by $`2\eta T`$ plus $`\eta/2`$ times the maximum squared gradient norm, by convexity. Apply this separately at each prefix then average, and also apply it with the opposite sign to prices. The squared diameters are at most two and $4m$, and the squared gradient norms at most $`36J`$ and $`4m`$ with estimated usages clamped to $`[0,1]`$. Returning to the actual maxima costs $`6\tau`$. The price gradient error paired with any price difference costs at most $`\tau/2`$. These bounds give (8) pathwise. The losses may depend on the actions, since the inequality compares both actions on each same realized loss.

Take $`\lambda_{*j}=d(u_j)`$. Choose the comparator by (3) for prices $`w_j=d(u_j)+\overline{\lambda_{ij}}`$. Express its signed coefficients as $`C_j(a_*)`$ with no cancellation, putting leftover probability at the null coordinate. Except on the uncovered set, its row error on every test is at most $`d(u)+\sum_j |C_j(a_*)|d(u_j)`$. On the uncovered set the null choice has error at most one. Hence

```math
\begin{aligned}
\overline{\mathbb E_\pi(M_i(u,a_i)+D_i)}
&\le 2\bar d+\delta+\tau+\mathbb E_\pi\sum_j |C_j(a_*)|w_j
-2m^{-1}\sum_j\overline{\lambda_{ij}}+10\tau\\[0pt]
&\le 4\bar d+\delta+19\tau\le5\delta+23\tau.
\end{aligned}
\qquad (9)
```

In particular the average absolute score in (6) is at most $`18\delta+79\tau`$. Estimate each joint score within $`\tau`$. Retain the round of highest estimated score and its predictor $v$. Then

```math
\mathcal D(v)-\mathcal D(q_0)\le L(18\delta+82\tau).
\qquad (10)
```

The comparator, the clean rows and the comparison prices in (8) need never be computed.


## Reverse training and the whole-word budget

Use $`b=\lceil\log_2(2N(r+1)/\varepsilon)\rceil`$ and $`Q=q^b`$. Group letters into blocks by retaining all internal cuts of one residue modulo $b$ and the two endpoints. Every block has length at most $b$, and one residue has sum of retained errors at most $A/b$. Try every residue. We may reduce the rank parameter to $`\min(r,q^N)`$. For the bound on the logarithm of precision, take

```math
Z=2NQ(r+1)/\varepsilon,\qquad E=\lceil 12\log_2 Z\rceil,\qquad \tau=2^{-E}.
```

We have $`E=O_q(b)`$, with $`Q`$ polynomial in $`N,r,1/\varepsilon`$ for fixed $q$.

At the last cut use the exact constant predictor one, with zero loss. Process cuts backwards. At a current cut write the remaining suffix as $`(a,w)`$, with $a$ the next block, and use a plus superscript for the predictor at the next cut. Put

```math
\begin{aligned}
z_a(u)&=\Pr(a\mid u),\qquad y_a(u,w)=z_a(u)v^+(ua,w),\qquad B_a(w)=\mathbb E_\pi y_a(u,w),\\[0pt]
c_a(w)&=\widehat B_a(w)+\tau/Q,\qquad q_0(u,a,w)=[y_a(u,w)/c_a(w)] .
\end{aligned}
```

Here $y_a=0$ on a missing child. Estimate each $B_a$ by fresh records to within $`\tau/Q`$, with nonnegative estimates bounded by $R$. Use $`c_a/\sum_j c_j`$ as the learned reverse probabilities at suffix $w$. Store the estimator as a function of $w$. At internal cuts apply (10) with this baseline. At the empty prefix use just the learned probabilities.

For fixed $w$, write $`s_a=\Pr(a\mid w)`$ and $`\ell(s,c)=s\log(s/c)-s+c`$, with zero log term at $s=0$. Before clipping, the weighted change of generalized relative entropy from the next predictor to the conditional predictions at this cut, per letter, is

```math
s_a\log(c_a/s_a)+s_aB_a/c_a-B_a
=(c_a-B_a)(1-s_a/c_a)-\ell(s_a,c_a)
\le 2\tau/Q-\ell(s_a,c_a).
\qquad (11)
```

This follows by writing the next target and prediction as densities $`z_a p^+`$ and $y_a$ relative to $`\pi`$ times counting measure on letters, then dividing by $s_a$ and $c_a$ respectively and weighting by $s_a$. For $s_a=0$ the change is $`-B_a`$. Summing the removed losses gives the KL divergence of the true reverse probabilities to the normalized learned ones plus $`\ell(1,\sum_a c_a)`$. At the empty prefix any conditional loss left over before clipping is nonnegative and can be discarded.

For an internal cut raising the floor costs at most $1/R$. Capping increases the loss only where $`p\gt R`$, there by at most $`p\log(Q/\tau)\le p L`$, since the uncapped prediction is at most $`RQ/\tau`$. By (4),

```math
\mathbb E_{\pi\otimes\mu} p\,\mathbf1_{\{p\gt R\}}
\le 2\delta+4r/R .
```

Indeed where the adjusted density is less than $p/2$ charge twice the absolute discrepancy, and elsewhere use four times its square divided by $R$. Using $`r/R\le\tau`$, (10), (11) and the reverse KL chain rule therefore give, on the cheap residue, for the reverse law $S$,

```math
\mathrm{KL}(P\|S)\le 120 L(A/b+N\tau).
\qquad (12)
```

The sum includes every block prediction, including the first and last. The estimates for $c_a$ on the realized training data define a single law, so the chain rule uses the **true** suffix marginal at each cut. No bound on conditional loss at a specified suffix is needed.


## Access and polynomial arithmetic

Here are details ensuring (5)–(12) describe an algorithm rather than an oracle for unknown functions. Use rational tolerances and round constants upwards when bounding sample counts. No conditional samples are needed at a prefix formed by extending a repeat.

**Order of choices.** For one residue allow failure at most $`1/10`$ before forward synthesis. Take $`\omega=1/(1000N)`$ for anchor coverage and for the anchor mean. Pick $m$ first. Take the test count $l$ by (2) with failure $`1/(1000NT)`$ per round, where $T$ is as in (8). This can be done by doubling $l$, since $T$ grows only linearly up to rounding in $l$ and the failure bound decays exponentially in $l$ after a polynomial threshold. All comparisons in the bounds can use integer bit-length upper bounds for positive logs. Thus $m,l,T$ are polynomial in $`N,2^r,1/\tau`$. Conditional on previous data use fresh originals for each new batch, except that fixed anchors can use fresh independent repeats. The tests at a round come from new prefixes after the predictor is fixed. Uniformity in (2) is over subsets of the sample, so adaptivity of the comparator prices in (3) is allowed.

**Evaluating the actions.** For a given prefix the only nonconstant inputs to its simplex recursions are conditional means of previously stored bounded probes. In the primal step the price and anchor matrices are fixed training data. With $`z,z'`$ the two simplex maximizers at actions $`a,a'`$, the projection inequality gives

```math
\langle a-a',F^\top(z-z')\rangle\ge\tau\|z-z'\|^2.
```

Hence the unprojected gradient step is nonexpansive in the action since $`\eta\|F\|_{\rm op}^2\le8\eta lJ\le2\tau`$. The simplex projection keeps that bound. Perturbing the probe inputs by $`\Delta s`$ changes the step by at most $`\eta\|F\|_{\rm op}\|\Delta s\|/\tau`$. Iterating gives a Lipschitz bound $`1+4T lJ/\tau`$ from the sup error in probe means to Euclidean action error. This bound concerns evaluation of already fixed records. There is no need for stability of the entire training algorithm under changes to old data.

Simplex projections can be computed by sorting and subtracting a common threshold from the active entries, flooring the rest at zero. Use dyadic clamped anchor means and dyadic estimates of aggregate usages. In the rational recursions a common denominator at a step need only be multiplied by the denominators of the fixed data, step and smoothing constants, and the sizes of the active sets. Each product involving the action is linear in that action between projections. This gives polynomial bit lengths through $T$ rounds, with rounding of the stored input records to the stipulated tolerances. Prices use only additive updates and box clipping.

**Looking ahead one block.** For the retained next action, its required probe means at $ua$ need not be estimated by conditioning there. At the original prefix $u$, estimate $z_a$ and all joint means of

```math
\mathbf1_{\{\text{first block}=a\}}\,g_k^+(\text{remaining suffix})
```

for the stored probes from the next cut, including preceding rounds used to build its action. If the frequency vanishes, set the empirical $y_a$ to zero. Otherwise divide the joint means by the frequency, evaluate the next action, then its clipped predictor, then multiply by that frequency. There is no chain of small denominators. In fact if a function $f$ on the probe cube is bounded by $R$ and Lipschitz with constant $K$ for sup distances, its perspective $`z f(x/z)`$ on $`\|x\|_\infty\le z`$ obeys

```math
|z f(x/z)-z' f(x'/z')|\le
(R+K)|z-z'|+K\|x-x'\|_\infty .
```

Use the smaller mass on the difference of function values, with zero value for zero mass. Here $`K=B(1+4T lJ/\tau)`$ suffices. The next predictor uses its action and coefficient vector alone. The next baseline at $ua$ is never requested. This last property is why probe functions at **sampled** test prefixes are stored as suffix evaluators.

**Uniform errors.** For completeness, use the following implementation of the estimates. Build records for the normalizer on one batch per cut before all rounds there. The perspective bound controls their values uniformly. The only suffix-dependent quantity in a normalizer average besides the letter is a next-cut coefficient vector independent of the batch. There are at most $`q^N`$ suffix words, so a union over them costs only $`N\log q`$ in the sample bound. The algorithm evaluates averages only on request.

For the gradient in (5) use the [damped iterations and perturbation budgets](i20-rank-exactpath.md#the-gradient-solver) with the displayed $J,B,L,R,\kappa,\zeta$. In detail, use $`M_0=RJ+\kappa`$, step $`\sigma=\kappa/M_0^2`$, contraction bound $`1-c`$ with $`c=\kappa^2/(2M_0^2)`$, and $`a_*=\zeta/(10B)`$. The zero has norm at most $B/2$ since $`h L H_i\ge[h] L H_i\ge-RL`$. After $`\lceil c^{-1}\log(4BM_0/a_*)\rceil`$ steps from zero, with Euclidean error at most $`\nu=c a_*/(8M_0)`$ per step, the gradient has norm at most $`a_*`$. Clamp iterates to the coordinate cube of radius $2B$ and return zero on final norm exceeding $B$, a fallback unused on success. Uniform scalar gradient accuracy $`\nu/(4J(1+\sigma))`$ and step rounding within $`\nu/(4J)`$ per coordinate suffice.

Use a fresh batch of prefixes per round for gradients. With fixed earlier records and probes, take a union over suffix words and a mesh of possible trial coefficients in that cube. Only the latter depend on this batch during evaluation. To make all precision choices explicit, one common upper bound on the sup Lipschitz constants for normalizer values, gradient integrands, $`H_i`$ and action coordinates, in trial coefficients and record means, is

```math
U=10^5 (1+T lJ/\tau)^2(B+1)^2(J+1)^2(R+1)^3(1+Q/\tau)^2.
```

This follows from the action and perspective bounds, the dot product with coefficients bounded by $2B$, the lower denominator $`\tau/Q`$ and log slope at most $R$ on the clipped interval. In taking these bounds keep the already stored normalizer fixed during gradient evaluation. To attain any requested scalar accuracy $`0\lt s\le1`$, use mesh at most $`s/(16U)`$, use all record means to that sup accuracy, and round numerical evaluations to within $s/8$. For the averages use Hoeffding to $s/4$ on the mesh. For a batch of $D$ scalar tests bounded by $L$, $`\lceil32L^2 s^{-2}\log(2D/\gamma)\rceil`$ samples suffice with failure at most $`\gamma`$. Here the gradient count is bounded by $`J q^N(3+64BU/s)^J`$ and the mesh exists only for analysis. Record means use Hoeffding with a second union over entries and records, at most $`\lceil2t^{-2}\log(2D'/\gamma)\rceil`$ repeats to tolerance $t$ on $`D'`$ bounded unit entries. Joint means and frequencies for a perspective use the same repeats. Exact rational sample averages may be used there.


Use $`s=\tau/Q`$ for normalizers, **replacing $L$ by $R$ in the sample count** since $`0\le y_a\le R`$, with $`D\le Qq^N`$. Use the preceding gradient accuracy for gradient averages, $`s=\tau/(8m)`$ for the aggregate usages $`\rho_j`$ estimated directly and $`s=\tau`$ for validation. Validation averages on fresh original words, evaluating the score using independent repeats at the prefix of that same original. For stored test probes, keep the sampled prefix records to evaluate $H_i$ uniformly to $`\tau`$ before clamping to $`[-1,1]`$. The same Lipschitz bound applies without a sample average. Store anchor means for these frozen probes using new repeats at the anchors. Assign $`\gamma=1/(10000N(T+1))`$ to each batch deviation or record failure. Fewer than $`20N(T+1)`$ such events, plus the coverage and anchor events, give the asserted confidence by conditional union bounds. Inputs to logarithms are clipped rationals, so the [rational series and rounding argument](i20-rank-exactpath.md#bit-work-and-access-audit) applies.

To evaluate learned functions on one suffix, cache the suffix values one block later. At the current cut compute its normalizer from stored records, then its round coefficients and probe values in chronological order. Evaluating a stored probe at a new suffix uses the stored test address means and the current and next coefficient vectors at this suffix and its tail. It never invokes an unknown conditional expectation at the new suffix. A vector of reverse probabilities for all preceding blocks uses the same next vector. Rounding stored probe values and coefficient iterates to the stated budgets bounds bit lengths independently at each cut. Evaluating a frozen function on an observed repeat uses this same cache order. The work is a sum of polynomial costs, including training all batches, even when no statistical guarantee holds.

## Physical realization

Round the learned reverse rows to dyadic rows as in [the transfer](i20-rank-robustposterior-transfer.md#transfer) at total coupled TV cost at most $`\varepsilon^2/10^4`$. The Euclidean distance between the true and rounded root vectors is at most

```math
\sqrt{120 L(A/b+N\tau)}+\sqrt{2}\,\varepsilon/100
```

by (12), the root bound by KL and the root bound by twice TV for squared distances. Use [the checked direct projection](i20-check-reverse.md#measure-the-discarded-part-of-the-target-directly) at `cf212a380` with synthesis tolerance $`\varepsilon/8`$ and confidence failure $`1/10`$. For example, take

```math
D=\left\lceil(2^{14}Nr2^r/\varepsilon^2)^2\right\rceil.
```

At each retained cut the squared root tail after $D$ directions is at most $`4\alpha_t+8r2^r/\sqrt D`$ by the [nonnegative fit tail bound](i20-rank-lifts-nonnegative.md#a-probability-table) and the triangle inequality squared. Thus the checked direct projection yields TV bounded by $`C_q\sqrt A+\varepsilon/2`$ on the successful cheap residue. Here $`120LN\tau\le\varepsilon^2/10^4`$ by the choice of $Z$ and $E$. The same conclusion with adjusted constants also follows from `84d24f4d7` alone. The physical dimension in blocks is at most $`\lceil16ND/(\varepsilon/8)^2\rceil`$. To emit a block letter by letter, apply its instrument on the first site and store the remaining letters as a classical label of at most $Q$ values. Release these deterministically at the scheduled sites. This multiplies the paid dimension by at most $Q$ and preserves rationality. No price, anchor, transcript, latent fit or external seed is available at deployment.

Train $`O(\log(2/\beta))`$ independent candidates per residue so with probability at least $`1-\beta/2`$ one good cheap candidate is present. Use [the original-path validation rule](i20-rank-pathquantum.md#a-check-of-any-proposed-generator) on fresh data, with selection loss $`\varepsilon/2`$ and failure $`\beta/2`$. It requires only the word probabilities of the explicit rational candidates and samples at original prefixes. This proves (1).

## Distinctions

* In the [gated table](i20-rank-pathquantum.md#two-laws-with-different-affinities), $`N=n+3`$ and $`A\le2(n+2)/(5n^2)`$ from the product fit. Equation (1) allows vanishing TV with polynomial work while [the generations lower bound](i20-rank-generations.md) still prevents learning the requested active-address overlaps this way. The proof only scores actual joint observations and samples probes on original prefixes.
* The exact-rank [inverse trace stopping proof](i20-check-exactpath.md) bounds a potential by the dimension of a common feature space. Under approximation the observed probe means need not lie in that space. Equations (6) and (9) replace that potential by integrated error with prices on the actual anchor usage. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) use chosen prefixes and exact ordinary rank. Here the tests and clipping address both weaker access and imperfect fits, with exponential dependence on the rank parameter. No priority claim is made.
* The fixed alphabet matters in this proof. Blocking pays a logarithmic score factor while keeping the block alphabet polynomial. The [copied-block test](i20-synth-trim.md) at `0b2dc1e0f` rules out a direct vanishing untrimmed capped entropy bound after polynomial-alphabet contiguous grouping for growing alphabets. It leaves generator accuracy open there. The present result requires polynomially many fresh repeats, gives square-root aggregate dependence and allows time-dependent instruments.


## Verification

[Lean](i20-rank-robustposterior.lean) checks six scalar steps at trust zero. In namespace `PricedPosterior`, `polar` closes the half-net bound, `detect` combines the two row discrepancies, `price` cancels prices in (9), `choose` bounds the selected score, `stable` controls squared distance before projecting a smooth step, and `chain` removes the letter loss in (11). The declarations use only the standard axioms. The uniform geometry, vector optimization, sampling and runtime proofs are by hand.

[Python](i20-rank-robustposterior.py) checks 4,096 exact price configurations and their sublevels. A floating-point simplex game starts at a tie placing one third of aggregate absolute coefficient on a corrupted anchor. Without prices it remains there, with prices this usage drops to zero over the final 500 steps. Both observed residuals are below $`10^{-12}`$ there. This control uses deliberately chosen anchors and adaptive row signs in place of posterior tests. It illustrates why exact interpolation on observed rows alone gives no bound on the contamination charge. A separate gated-table replay checks 207,324 block-letter and tail cases for (11), both active overlaps, product-fit TV and the exact chain rule for the product law. These are component checks. They do not run the full learner at the proof budgets.
