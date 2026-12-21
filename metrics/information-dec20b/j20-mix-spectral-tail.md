# A spectral criterion for central bilinear bands

MIX · `j20-mix-spectral-tail` · 21 December 2026 UTC · start `8b21349ba`. Hand proof with finite checks and partial Lean. Independent review and priority open.

## Decision

Let $`x,y`$ be independent uniform sign vectors of length $n$. Write $U$ for the law of the whole word $`z=(x,y)`$. Fix a known real matrix $`A=A_n`$ with $`\|A\|_{\mathrm F}=1`$ and $`\|A\|_{\mathrm{op}}=o(1)`$. Put

```math
 T(z)=x^\top Ay,\qquad E=\{|T|\le1\},\qquad P=U(\cdot\mid E).
```

The designer knows $A$ and the event. The model draws one hidden label and then one word from its visible quadratic Gibbs law, allowing arbitrary fields and couplings across all $2n$ spins, varying with the label. Limits and arbitrary mixing weights are allowed. Charge label count. Randomness, design time, precision, normalizers and sampling time are free. Error is total variation of the entire word.

**Yes.** The following are equivalent.

1. There are models $`Q_n`$ with $`\mathrm{TV}(P,Q_n)\to0`$ and $`\log M_n=o(n)`$ for their label counts $`M_n`$.
2. There are matrices $`C_n`$ with $`\mathrm{rank}(C_n)=o(n)`$ and $`\|A_n-C_n\|_{\mathrm F}=o(1)`$.
3. For every fixed $`b\gt0`$, writing $`s_i`$ for the singular values of $`A_n`$,

```math
 a_n(b)=\sum_{i:\sqrt n\,s_i\le b}s_i^2\ \longrightarrow\ 0 . \qquad (1)
```

In fact if $`a_n(b)\ge a\gt0`$ along a subsequence at a fixed $b$, then for any models with $`\log M_n=o(n)`$, on that subsequence

```math
 \liminf_n \mathrm{TV}(P,Q_n)\ge 1-\sqrt{2\Phi(\sqrt{2/a})-1}\gt0 , \qquad (2)
```

where $`\Phi`$ is the standard normal CDF. This explicit gap need not be sharp. Below it by any fixed margin, $`\log M_n=\Omega(n)`$ along the indicated subsequence by further subsequence selection. Point masses give the corresponding exponential upper order, or use large finite fields at any positive tolerance. The positive direction permits equal label weights.

The stable rank $`1/\|A\|_{\mathrm{op}}^2`$ alone can be identical in the two regimes. For $`k=\lfloor\sqrt n\rfloor`$ compare a spectrum with $k$ values $`1/\sqrt k`$ and zeros elsewhere against $`k'=\lfloor k/2\rfloor`$ values $`1/\sqrt k`$ and $`n-k'`$ equal remaining values $`\sqrt{(1-k'/k)/(n-k')}`$. Both have stable rank $k$, and the second has $`a_n(1)\to1/2`$. Arbitrary orthogonal singular frames are allowed. Evaluating the single statistic and representing its conditioned distribution are different tasks.

## Low rank suffices

The equivalence of 2 and 3 follows directly. For an approximation of rank $r$ project onto its column span. The portion of (1) inside that span is at most $`rb^2/n`$ by the operator bound on the selected modes. The portion outside it is at most the squared approximation error by orthogonality of the right singular vectors. Conversely take $`b_n\to\infty`$ sufficiently slowly that $`a_n(b_n)\to0`$ and retain only singular values larger than $`b_n/\sqrt n`$. Their number is at most $`n/b_n^2`$.

We will use $`T\Rightarrow N(0,1)`$. In fact $`\mathbb E\|Ay\|^2=1`$, $`\mathrm{Var}(\|Ay\|^2)\le 2\|A\|_{\mathrm{op}}^2`$ and $`\mathbb E\sum_i(Ay)_i^4\le3\|A\|_{\mathrm{op}}^2`$ by expanding sign moments. Thus the conditional characteristic function $`\prod_i\cos(t(Ay)_i)`$ tends in probability to $`e^{-t^2/2}`$ at every fixed $t$, by Taylor expansion of log cosine. This proves the claim and $`U(E)\to 2\Phi(1)-1\gt0`$. The same calculation gives uniform CDF convergence for such weighted sums conditional on the coefficients when their squared sum tends to a positive constant and their maximum magnitude tends to zero in probability. This follows by subsequence selection and continuity of the limiting CDF.

Take the truncation $`C=L\Sigma R^\top`$ of rank $`r=o(n)`$ obtained above. Both singular frames have orthonormal columns. Independently perturb $`L^\top x,R^\top y`$ by standard normal vectors $`G,G'`$ scaled by $`\sigma\gt0`$ and measure

```math
 \widetilde T=(L^\top x+\sigma G)^\top\Sigma(R^\top y+\sigma G').
```

The noise terms have zero cross moments with one another and the original discrepancy. Thus

```math
 \mathbb E(\widetilde T-T)^2=\|A-C\|_{\mathrm F}^2+ (2\sigma^2+\sigma^4)\|C\|_{\mathrm F}^2 .
```

For $`\sigma\to0`$ the events $E$ and $`\widetilde E=\{|\widetilde T|\le1\}`$ differ with probability $`o(1)`$ by the continuous limit. Conditioning the joint experiment on either event gives whole-word marginals at TV distance $`o(1)`$, by dividing the symmetric difference probability by the smaller event probability. This uses the fixed positive mass and regular boundary of the band.

Apply [SYNTH, `830227665`, (1)](j20-synth-projection-cover.md) to the two frames together in dimension $2r$. For $`p=\Pr(\widetilde E)`$ whole-word TV error $`\epsilon`$ from this noisy conditional law costs at most

```math
 \left\lceil 2(1+2/\sigma^2)^r/(p^2\epsilon^3)\right\rceil
```

equal-weight labels. These are posteriors at noisy points. Their log scores are quadratic from expanding the squared Gaussian distance. The finite list replaces the continuous observation in the design. The generator receives no external real vector. Taking $`\sigma=\epsilon=\exp(-\sqrt{n/(r+1)})`$ gives $`\log M_n=o(n)`$ and vanishing error. In particular the count does not incur a $`\log n`$ factor per singular direction.

## Selecting the scale for the converse

Use natural logs. Work along a subsequence with $`a_n(b)\ge a\gt0`$ and overlap $`\rho=1-\mathrm{TV}(P,Q_n)`$ bounded away from zero. This suffices for (2). Set $`d=1+\log M_n=o(n)`$. We need a cutoff $`t=t_n\to\infty`$ with

```math
 t^2d/n=o(1),\qquad t^2r/n=o(1),\qquad r=\#\{i:\sqrt n\,s_i\gt t\}. \qquad (3)
```

Choose integers $`J\to\infty`$ so slowly that $`4^{2J}d/n\to0`$. For candidate $`t=2^j`$, $`J\le j\lt2J`$, sum $`t^2r/n`$ over candidates. Each singular value contributes at most $`4s_i^2/3`$ by the geometric sum. The minimum is at most $`4/(3J)`$. This proves (3), even across many scales.

Write $`A=C+D`$, retaining the $r$ large modes in $C$. Then $`\|D\|_{\mathrm F}^2\ge a`$ eventually and $`\|D\|_{\mathrm{op}}\le\lambda=t/\sqrt n`$. Pass to a subsequence where $`\|D\|_{\mathrm F}^2\to v\ge a`$. For any matrix $K$ put

```math
 W_K=\begin{pmatrix}0&K\\[0pt] K^\top&0\end{pmatrix}.
```

Its operator norm equals that of $K$ and its squared Frobenius norm doubles. The original stable rank may be too small to price the proposed list. On the remaining part we have $`\lambda^2(d+r)=o(1)`$. This will pay for an extra record of the large modes.

## A product test retaining the marginal second moments

Use the [two-draw split of `34f0bd078`, (2)](j20-mix-band.md#from-overlap-to-one-product-distribution), [checked at `72023807a`](j20-check-band.md). Here are its exact charges. Normalize $`\min(P,Q_n)`$ by $`\rho`$ and append the posterior label under $`Q_n`$. Given the label draw two independent retained words $`Z,Z'`$ and expose their disagreement mask. Call the joint record of label and mask $S$. The two sides $`I,J'`$ are the sets of unchanged and changed coordinates. Write $`X,Y`$ for the two parts of $Z$ on these sides, extended by zeros elsewhere when multiplied by full matrices.

Replace their law given $S$ by the product of its two marginals. All probabilities and expectations below involving $`X,Y`$ use this replacement. Then

```math
 \mathbb E_S \Pr\{|X^\top W_A Y|\le 1\mid S\}\ \ge\ \rho^2 . \qquad (4)
```

Indeed the original conditional law forces this event since the statistic is $`(T(Z)-T(Z'))/2`$. The posterior lift has divergence at most $`\log(1/\rho)`$ against the proposal with label. Doubling conditionally and applying the chain rule bounds the mean divergence of the original conditional law from the corresponding conditional proposal by $`2\log(1/\rho)`$. The proposal factors across the mask since its two scores cancel cross interactions. The bound therefore also holds against the product of actual marginals, the minimizing product. Data processing on the event and Jensen give (4).

Write deficit for divergence from fair signs on a vector's own coordinates. Both retained words have marginal density at most $`1/(\rho U(E))=O(1)`$ against uniform. Doubling the retained deficit conditional on the label costs $`O(d)`$ including label entropy. Under two uniform words the mask and first word are independent uniforms. The mean mask deficit given the label plus the mean sum of the two side deficits given $S$ is therefore $`O(d)`$, since replacing by a product only reduces deficit.

Crucially the masked marginals satisfy, for every deterministic vector $u$,

```math
 \mathbb E(u^\top X)^2+\mathbb E(u^\top Y)^2 =\tfrac12\mathbb E[(u^\top Z)^2+(u^\top Z')^2]\le C_0\|u\|^2 . \qquad (5)
```

Before replacement $`X=(Z+Z')/2`$, $`Y=(Z-Z')/2`$. Separate moments survive replacement. The bound uses unconditional domination of each retained word and holds even though individual masks or labels can have large directional biases.

Put $`B=(W_D)_{I,J'}`$. Under a fair mask $`\mathbb E\|B\|_{\mathrm F}^2=\|D\|_{\mathrm F}^2/2`$. A flip changes the square by at most the squared row norm of $`W_D`$ at that coordinate. The sum of squares of these bounds is at most $`2\lambda^2`$. Bounded differences give probability at most $`2\exp(-c_\eta/\lambda^2)`$ of a deviation larger than a fixed $`\eta\gt0`$. Binary data processing and the mask deficit $`O(d)=o(\lambda^{-2})`$ transfer this to probability $`o(1)`$ under the actual masks. Thus

```math
 \|B\|_{\mathrm F}^2\longrightarrow v/2\quad\text{in probability},\qquad \|B\|_{\mathrm{op}}\le\lambda. \qquad (6)
```

## Removing the large modes on one side

Use the full frames $`W_C=\sum_{j=1}^{2r} c_j u_j v_j^\top`$ with orthonormal left and right vectors. Choose $`\delta\downarrow0`$ slowly with $`\lambda^2r\log(1/\delta)\to0`$. On the $X$ side alone, round each $`u_j^\top X`$ to the two adjacent multiples of $`\delta`$ with probabilities giving the original mean. Use independent fresh coins. Let $K$ be the rounded vector. This is a proof device. It preserves conditional independence from the $Y$ side given $S$.

The mean conditional record entropy is $`O(r(1+\log(1/\delta)))`$. Indeed each integer $`K_j/\delta`$ compared with probabilities proportional to $`\exp(-\delta |k|)`$ costs at most $`\log(1+2/\delta)+\mathbb E|K_j|`$. The last term is bounded by (5). Conditional on $`X,Y,S`$, the errors are centered, independent and bounded by $`\delta`$. Consequently, for $`L(K,Y)=\sum_j c_j K_j v_j^\top Y`$,

```math
 \mathbb E|X^\top W_C Y-L(K,Y)|^2 \le \delta^2 \sum_j c_j^2\mathbb E(v_j^\top Y)^2 \le 2C_0\delta^2=o(1). \qquad (7)
```

A deterministic bound summing absolute errors could require extra precision growing with the rank. The squared bound is why no such cutoff is needed. Given $`S,K`$ the mean side deficit increases by at most the entropy of $K$ given $S$, even for this randomized record. The sum of mean deficits remains $`o(\lambda^{-2})`$ by (3).

## A Gaussian remainder no shift can remove

Use [`34f0bd078`, (4) and (5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs). In the following products use the side coordinates, omitting the zero padding. Reveal a further covariance record on $X$ only. Its entropy costs at most the current $X$ deficit, yielding final conditional mean $`\mu`$ and conditional covariance bounded above by $64I$. Write $R$ for all the records. The expected sum of side deficits given $R$ is still $`o(\lambda^{-2})`$. Conditional on $R$, couple the two sides independently to vectors of independent fair signs $`U_1,U_2`$ respectively, by aligned sequential draws. The cited coupling bound applied to a matrix of Frobenius norm at most $`\sqrt2`$ and operator norm at most $`\lambda`$ gives squared error at most $`8\lambda\sqrt{d'}+4\lambda^2 d'`$ after the matrix, for deficit $`d'`$. By averaging and Jensen,

```math
 \mathbb E\|B^\top(X-U_1)\|^2+\mathbb E\|B(Y-U_2)\|^2=o(1).
```

As in the [band comparison, (6)](j20-mix-band.md#the-normal-comparison),

```math
 X^\top BY=\mu^\top BY+U_1^\top BU_2 +(X-\mu)^\top B(Y-U_2)+(X-\mu-U_1)^\top BU_2.
```

Conditional independence and the covariance bound control the first error's second moment by $`64\mathbb E\|B(Y-U_2)\|^2`$. Fairness of $`U_2`$ and conditional centering bound the second by $`\mathbb E\|B^\top(X-U_1)\|^2`$. In view of (7), the statistic in (4) is therefore

```math
 \underbrace{L(K,Y)+\mu^\top BY}_{\text{shift}}+U_1^\top BU_2+o_{\Pr}(1).
```

Condition on $`R,Y,U_2`$. The shift is fixed, and $`U_1`$ remains fair with independent coordinates. By (6) and the same sign moment estimates as for $T$, the squared norm of $`BU_2`$ tends to $`v/2`$ and the maximum coordinate magnitude tends to zero in probability. The conditional CDF of the fair term approaches that of $`N(0,v/2)`$ uniformly in probability. In an interval of radius $`1+\eta`$ the largest possible normal mass is $`2\Phi((1+\eta)\sqrt{2/v})-1`$. Enlarge the interval by $`\eta`$, charge the unconditional error probability, average, and then send $`\eta`$ to zero. This bounds (4) from above and proves (2) since $`v\ge a`$.

The argument used no restriction on the visible interaction strengths. All conditional splits hold for limiting laws by continuity at positive-probability masks. Failure of (1) supplies a subsequence as in (2), completing the converse.

## What the comparison changes

* [The published summary of de Jong (1987)](https://link.springer.com/article/10.1007/BF00354037) describes a CLT for degenerate quadratic forms on independent inputs with moment and eigenvalue conditions. The only uniform-input limit needed here was proved directly above. It does not bound concentration in the component conditionals, whose inputs within a side can be dependent.
* [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) addresses family inclusion via support covers. The cost here concerns vanishing TV for one prescribed conditional distribution on each cube. The noisy projection bound [`830227665`](j20-synth-projection-cover.md) supplies the finite upper list for a perturbed event. The boundary argument transfers that list to the requested observation model.
* The [stable-rank band bound](j20-mix-band.md) and [dense profile theorem `bdf00afc4`](j20-mix-dense.md) address label costs small relative to the full stable rank. This can be much less than $n$. Selecting (3) and paying for (7) after the mask split leave a Gaussian with positive variance even when the list budget exceeds the original stable rank. This separates the two equal-stable-rank sequences above. The result is a structural criterion for [collective level sets](j20-representation.md) with a uniform background. It makes no exact-level, arbitrary-background, learning or sampling claim.
* The archive search on quadratic bands and singular scales and primary searches on spectral rank and quadratic mixtures found no direct match. Historical priority and independent verification of this transfer remain open. The optimal fixed error on mixed scales is unresolved by (2).

## Checks

[Python](j20-mix-spectral-tail.py) uses exact rational arithmetic on 246 spectra, including the matched examples and multiscale ladders. It tests 4,096 ordered pairs of words, all 16,384 corresponding stochastic rounding outcomes and 192 noise outcomes on rational frames. The last check uses independent unit-variance signs in place of the Gaussian perturbations to verify the second-moment identity alone.

[Lean](j20-mix-spectral-tail.lean) checks the masked moment identity, the linear expansion of the projection error and the finite weighted variance bound given diagonal and cross moments. With `--trust=0` the three results use only `propext`, `Classical.choice` and `Quot.sound`. The spectral selection, information estimates, Gaussian comparison and limiting conclusions are hand arguments.
