# Synthesizing one clean three-spin word from noisy records

VALUE · `j20-value-spin-denoising` · 21 December 2026 UTC · start `df4167fd6`. Hand proof with finite checks. Independent review and priority open.

## Same sensor, two guarantees

Use the [hidden Gaussian law](j20-value-spin-learning.md) at `fafcbf478`. Let $U$ be fair signs in dimension $n$, $`d=\binom n3`$, and $`\phi(x)`$ the vector of the $d$ distinct triple products. Use independent standard Gaussians $`G_e`$, fixed known $`0\lt\beta\le1/16`$ and

```math
 \kappa=\beta/n,\quad \alpha=\kappa^2,\quad
 \theta=\kappa G,\quad v=d\alpha,\quad
 H_G(x)=\theta^\top\phi(x),\quad
 W_G=e^{H_G-v/2},\quad Z_G=\mathbb E_U W_G,\quad
 P_G(x)=2^{-n}W_G(x)/Z_G .
```

Draw $G$ once and hide it. Observe $t$ iid words from $`P_G`$ each independently corrupted at every site by replacing the sign with a fresh fair one with probability $`.01`$. There are no replacement flags. Write $`\rho=.99`$ for the sign retention factor. Randomization, storage and computation are free.

* **One draw.** Require the output law conditional on $G$ alone to have TV at most $`1/8`$ to $`P_G`$ for at least $`2/3`$ of disorders. The minimum count is $`o(n^3)`$.
* **Reusable law.** Require TV at most $`1/8`$ conditional on the fit with probability at least $`2/3`$ over disorder, data and fitting coins. The minimum count is $`\Theta(n^3)`$.

The first result is qualitative. We prove sufficiency of $`t=\lceil a d\rceil`$ for **every fixed** $`a\gt0`$ eventually, hence the little-oh by taking the limsup of the least count divided by $d$. No convergence rate or matching sampler lower bound is claimed. Without noise simply copying one record gives the exact marginal. Even with clean data [the reusable lower bound (5)](j20-value-spin-learning.md) rules out any subcubic fit. Artificially applying the channel transfers that lower bound directly.

Before this test I knew the clean learning and [detection](j20-value-spin-detection.md) arguments and the proposed posterior alignment challenge. I predicted a separation by exponentiating deconvolved moments. The key safeguard is to cap the weights using a posterior sample. No pointwise control of all the exponentially many candidate scores is needed.

## Procedure

Write $`\mu=\mathbb E_{P_G}\phi`$, let $`Y_i`$ be the observed records and put

```math
 \widehat\mu=\frac1{t\rho^3}\sum_{i=1}^t\phi(Y_i),\qquad
 \lambda=\frac1{a\rho^6}.
```

The conditional mean is $`\mu`$ and the conditional mean squared Euclidean error is at most $`d/(t\rho^6)\le\lambda`$. Use the original prior conditioned on

```math
 \mathcal G=\{1/2\le Z_G\le2,\quad \|\theta\|^2\le2v\}.
```

This event has probability tending to one by the partition estimate below and Gaussian square concentration. Draw $`G'`$ from the corresponding posterior given all corrupted data, using the actual noise channel. Let $`R=P_{G'}`$. For a sufficiently large fixed $C$ depending on $a$ and $`\beta`$, draw the output with weights

```math
 B(x)=\min\left\{2^{-n}
 \exp\big(\widehat\mu^\top\phi(x)-v/2-\lambda/2\big),\ C R(x)\right\}.
 \qquad (1)
```

Normalize by the actual sum. This is a probability kernel from a finite record alphabet to a finite word alphabet. The posterior integral is allowed, or one can approximate the finite kernel arbitrarily closely in TV with slack in the estimates. The posterior draw $R$ alone gives the reusable upper bound for large enough $a$.

Here are the two different sources of log error in the first weight relative to $`P_G(x)`$,

```math
 B_G(x)=(\mu-\theta)^\top\phi(x),\qquad
 N(x)=(\widehat\mu-\mu)^\top\phi(x).
```

The total log ratio is $`B_G(x)+\log Z_G+N(x)-\lambda/2`$. The bias has a small limiting law when evaluated on a genuine clean word. The noise can have arbitrarily large fixed limiting variance. Its exponential averages to one after compensation. Two fresh evaluations show concentration of the integrated compensated noise even while the estimated **law** can be inaccurate.

## Moment tools

Use pointwise multiplication on sign words. At $`x=\mathbf 1`$ write

```math
 T(y)=\phi(\mathbf 1)^\top\phi(y)
 =\frac{r^3-(3n-2)r}{6},\quad r=\sum_i y_i,\qquad
 K=\alpha T,\quad b=\mathbb E_U K^2=d\alpha^2,\quad m_4=\mathbb E_U K^4 .
```

Then $`\mathbb E H_G(x)H_G(y)=K(xy)`$. For every fixed nonnegative integer $j$,

```math
 \mathbb E_U |K|^j e^{2|K|}=O_j(n^{-j/2}),\qquad m_4/b^2\to93 .
 \qquad (2)
```

The first bound is [the overlap estimate (3)](j20-value-spin-detection.md), by the sign tail and $`|K|\le2\beta^2 r^2/(3n)`$. The second uses the fair sign central limit theorem with moment convergence and $`\mathbb E(Z^3-3Z)^4=3348`$ for a standard normal $Z$. In particular $`\mathbb E (Z_G-1)^2=\mathbb E_U(e^K-1)=b/2+O(n^{-2})`$ by symmetry.

In this section take $G$ under the original unconditioned prior. Set $`M_p=\mathbb E_U W_G K^p`$, $`h=H_G(\mathbf 1)`$ and let a hat on a function of a sign word mean a fair Fourier coefficient. For a subset $S$ put $`\chi_S(y)=\prod_{i\in S}y_i`$. The degree $k$ term of $`M_p`$ in Gaussian Hermite polynomials is

```math
 \frac{\kappa^k}{k!}\sum_{e_1,\ldots,e_k}
 \widehat{K^p}(e_1\triangle\cdots\triangle e_k)
 \mathopen{:}G_{e_1}\cdots G_{e_k}\mathclose{:}.
 \qquad (3)
```

The colons denote the product over distinct indices of probabilists' Hermite polynomials of their multiplicities. This is the expansion of $`e^{H_G-v/2}`$ followed by integration. The second moment at degree $k$ is

```math
 \sum_S\widehat{K^p}(S)^2 \widehat{K^k}(S)
```

by orthogonality or by expanding $`e^{K(yz)}`$ in the covariance integral. All $`\widehat{K^k}(S)`$ are nonnegative by the positive triple coefficients. For fixed $k$ and $`s=|S|`$ they are $`O_k(n^{-(k+s)/2})`$ by permutation symmetry, Parseval and (2), vanishing if $`s\gt3k`$ or parity differs. The sum of coefficients of $`K^k/k!`$ at a **given** $S$ over $`k\ge j`$ is $`O_j(n^{-j/2})`$ by (2).

The following expansions have errors in root mean square. Suppress the subscript on $`Z_G`$. Put

```math
 J=\frac{\alpha}{2}\sum_e (G_e^2-1),\qquad
 A_3=\frac{\kappa^3}{6}
 \sum_{\substack{e,f,g\ \mathrm{distinct}\\[0pt]|e\triangle f\triangle g|=3}}
 G_eG_fG_g,\qquad
 A_2=\frac12\sum_{e\ne f}\widehat{K^2}(e\triangle f) G_eG_f .
```

Then

```math
 \begin{aligned}
 Z&=1+J+O_{L^2}(n^{-1}),\\[0pt]
 M_1&=\alpha(h+hJ+A_3)+o_{L^2}(\alpha),\\[0pt]
 M_2&=bZ+\alpha A_2+o_{L^2}(\alpha),\\[0pt]
 M_3&=\frac{m_4}{d\alpha}h+o_{L^2}(\alpha),\\[0pt]
 M_4&=m_4+o_{L^2}(\alpha).
 \end{aligned}\qquad (4)
```

Indeed $Z$ has only even degrees and its degree-two term is $J$. For $`M_1`$ the degree-one term is $`\alpha h`$. The degree-three terms with any repeated index, divided by $`\alpha`$, equal

```math
 \frac{\kappa^3}{2}\sum_{e\ne f}G_e(G_f^2-1)
 +\frac{\kappa^3}{6}\sum_e(G_e^3-3G_e)
 =hJ-\frac{\kappa^3}{3}\sum_e G_e^3 .
```

The last term tends to zero in root mean square. For $`M_2-bZ`$ the empty Fourier coefficient has been removed, leaving exactly $`\alpha A_2`$ at degree two. For $`M_3`$ the common triple coefficient equals $`m_4/(d\alpha)`$ by pairing with $K$. For $`M_4`$ keep the constant.

To see the squared errors excluding the repeated-index correction, take $`k\ge 10`$ together by (2) and Parseval. At the remaining fixed omitted degrees use (3). For $`M_1`$ one has $`k\ge5,s=3`$, for $`M_2-bZ`$ one has $`k\ge4,s\ge2`$, for $`M_3`$ one has $`k\ge3,s\ge1`$, and for $`M_4`$ one has $`k\ge2`$. In each case $`\sum_S\widehat{K^p}(S)^2=O(n^{-p})`$ times the maximum applicable coefficient bound is $`O(n^{-5})`$. The tail for $Z$ begins at degree four and costs $`O(n^{-2})`$.

### What the posterior cap guarantees

Under the restricted prior,

```math
 \limsup_n\mathbb E\|\mu-\theta\|^2\lt .001. \qquad (5)
```

To verify this, the expectation under the original prior of $`\|Z\mu-\theta\|^2`$ equals $`\mathbb E(M_1/\alpha-h)^2`$ by sign symmetry and Parseval. The entire degree-three contribution to the latter is $`m_4/(6\alpha^2)`$ by (3). Indeed the ordered triples of triple indices whose symmetric difference has size three are counted by $`\mathbb E_U T^4`$, since they determine the fourth index uniquely. The remaining error is $o(1)$. On $`\mathcal G`$ use

```math
 \|\mu-\theta\|^2\le8\left(\|Z\mu-\theta\|^2+2v(Z-1)^2\right).
```

Averaging and dividing by $`\Pr(\mathcal G)`$ gives upper limit at most $`8(93\beta^4/216+\beta^6/36)`$, proving (5).

Take the actual $G$ from this restricted prior for the analysis, and use primes on parameters for the posterior sample. Conditional on the observations these two tensors are iid. Hence

```math
 \mathbb E D(P_G\Vert R)=\mathbb E D(R\Vert P_G)
 =\tfrac12\mathbb E(\theta-\theta')^\top(\mu-\mu')
 \le 2\sqrt{(\lambda+.001)\lambda} \qquad (6)
```

eventually. The equality adds the two log ratios. For the bound, estimate both vectors by $`\widehat\mu`$. The squared errors in expectation are at most $`\lambda+.001`$ and $`\lambda`$ by conditional unbiasedness and (5), and the primed errors have the same averages. Thus the law obtained by fitting $R$ has expected TV bounded by the square root of half the right side by Pinsker. For large enough fixed $a$ this proves the reusable upper bound by Markov, including the vanishing loss from the prior restriction.

For fixed $a$ however small, (6) implies mutual contiguity of two experiments on $`G,Y_1,\ldots,Y_t,G',x`$ where the final word is drawn from $`P_G`$ or $R$, respectively. Indeed the joint divergences are precisely (6). An event of probability $p$ in one has probability at most $`(D+\log2)/\log(1/p)`$ in the other by binary data processing, with $D$ the corresponding divergence bound. In particular $`P_G(x)/R(x)`$ is tight in the first experiment since the second gives its upper tail at level $L$ probability at most $`1/L`$.

### Bias at a fresh clean word

Every subsequence admits a further subsequence on which $`B_G(x)`$ for $`x\sim P_G`$ converges to a Gaussian $F$ with

```math
 |\mathbb E F|\lt .00001,\qquad \mathrm{Var}(F)\lt .00001. \qquad (7)
```

For this calculation we may remove the prior restriction at vanishing TV cost. The joint experiment is within $`\tfrac12\mathbb E|Z_G-1|=o(1)`$ of drawing a fair $x$ and shifting a fresh standard Gaussian by $`\kappa\phi(x)`$. This follows from the density $`W_G(x)`$ of the latter experiment relative to independent disorder and fair word. Take $`x=\mathbf 1`$ by symmetry and use $G$ for the unshifted Gaussian in (4). The planted field at $y$ is $`H_G(y)+K(y)`$, so the desired bias in this experiment is

```math
 \frac{\mathbb E_U W_G K e^K}{\alpha\mathbb E_U W_G e^K}-h-v.
```

Replace the numerator by $`M_1+M_2+M_3/2+M_4/6`$ at mean absolute cost $`O(n^{-5/2})`$ by (2), and the denominator before multiplying by $`\alpha`$ by $`Z+M_1+M_2/2`$ at cost $`O(n^{-3/2})`$. Since $`h=O_{\Pr}(\sqrt n)`$, after dividing both by $Z$ the numerator is

```math
 \alpha h+b+\alpha(A_3+A_2)+m_4/6+o_{\Pr}(\alpha)
```

by (4), with $`hJ`$ canceled and $`m_4 h/(d\alpha)=O_{\Pr}(n^{-5/2})`$. The second expression divided by $Z$ is $`1+b/2+o_{\Pr}(1/n)`$. Thus the bias is

```math
 A_3+A_2+\frac{m_4/6-b^2/2}{\alpha}+o_{\Pr}(1).
```

The deterministic term tends to $`15\beta^6/36`$.

Here are direct checks of asymptotic normality, to control even large fixed truncations later. Orthogonality gives $`\mathbb E A_3^2\le m_4/(6\alpha^2)`$. At most $`n^2`$ ordered pairs of triples have any specified **nonempty** symmetric difference for large $n$. The counts at sizes two, four and six are $`2\binom{n-2}2,6(n-4),20`$. Thus $`\mathbb E A_2^2\le n^2 m_4/2`$ by Parseval. Their summed upper limit is at most $`93\beta^4/216+93\beta^8/72\lt .00001`$.

View the two sums as symmetric arrays on triple indices. They vanish on repeated indices, and their Frobenius norms are bounded. The matrix of $`A_2`$ has absolute row sums $`O(1/n)`$ since for a fixed triple the counts at symmetric difference sizes $`2,4,6`$ are $`O(n),O(n^2),O(n^3)`$ and the coefficients are $`O(n^{-2}),O(n^{-3}),O(n^{-4})`$. Flatten the cubic array with one index on the left. Each row has $`O(n^3)`$ allowed pairs, by counting four triples with every coordinate used evenly, at most six coordinates in all, three already fixed. For two distinct fixed triples at most $`O(n^2)`$ third indices can bring the difference size to three. Indeed a difference of size $`2j`$ must meet the new triple in $j$ positions. Thus the operator norm is $`O(n^{-1/2})`$ by the geometric mean of absolute row and column sums and the coefficient $`O(n^{-3})`$.

Take a subsequence with convergent variances. In each fixed Gaussian moment expansion, pair the entries and connect factors sharing a pair. Loops vanish. In a connected group with at least three factors, contract two adjacent arrays along all their shared edges. At least one is being flattened along a proper nonempty set of indices, so the resulting Frobenius norm is $o(1)$ by its operator norm times the other's Frobenius norm. Continue merging along all shared edges at bounded cost by Cauchy–Schwarz. Only paired groups survive, giving the Gaussian moments with variance the sum of the limiting variances. Moment determinacy proves (7).

## Sampling noise and normalization

Under the restricted prior draw two independent clean words $`x,x'`$ given $G$, independent of training. The conditional law of $`(N(x),N(x'))`$ given $`G,x,x'`$ converges weakly in probability to two independent $`N(0,\lambda)`$ variables. In particular the single evaluation converges jointly with (7), independently of the bias.

To justify the conditional assertion, for any fixed number of clean replicas the marginal law averaged over $G$ approaches the corresponding fair product in TV by [the detection result (2)](j20-value-spin-detection.md). Moreover this law under the restricted prior admits uniform polynomial moment control for normalized overlaps. For a fixed number $k$ of rows, its density relative to fair is bounded by

```math
 \frac{2^k}{\Pr(\mathcal G)}
 \exp\left(\sum_{a\lt b}K(X_aX_b)\right).
```

For the proof below at most four rows suffice. By Hölder over at most six pairs the density has bounded second moment by the sign tail used in (2), since $`12\cdot 2\beta^2/3\lt1/2`$. Applying independent corruption to any rows preserves these properties by contraction and preservation of the fair law. Thus all fixed polynomial moments of $`T(xY_i)/\sqrt d`$ and its counterparts converge to the fair values in the sense that the differences vanish, by truncation and the sign tail.

In particular $`\mathbb E[T(xY_1)^2/d\mid G,x]`$ tends to one in mean square. Use a second record $`Y_2`$ for its squared expectation. Likewise $`\mathbb E[T(xY_1)T(x'Y_1)/d\mid G,x,x']`$ tends to zero in mean square. Under fair sampling the squared expectation is $`1/d`$ by triple orthogonality. The conditional means divided by $`\sqrt d`$ vanish in mean square by two records and the fair calculation. The normalized conditional fourth moments are bounded in probability by their expectations. The independent sum conditional on $`G,x,x'`$ now gives the assertion by Taylor expansion of its characteristic function, since $`d/(t\rho^6)\to\lambda`$. Equivalently extract almost sure convergence of the second moments and of the fourth moments divided by $t$ along further subsequences and use the ordinary triangular array theorem there.

### Integrating over training

Let $`L(x)=e^{N(x)-\lambda/2}`$, $`L_K=\min(K,L)`$ for a positive scalar cutoff $K$ in this subsection, and $`\ell_K=\mathbb E\min(K,e^{N_0-\lambda/2})`$ for $`N_0\sim N(0,\lambda)`$. Compare to the unnormalized measure $`D_K(x)=P_G(x)L_K(x)`$ used only for analysis. For fixed $K$ the single conditional limit and then the two-word limit imply

```math
 \mathbb E\sum_x|\mathbb E[D_K(x)\mid G]-\ell_K P_G(x)|\to0,\qquad
 \mathbb E\left(\sum_x D_K(x)-\ell_K\right)^2\to0 .\qquad (8)
```

In the first identity average the bounded conditional expectation over $`G,x`$. In the second, integrate two clean words against the same data. As $`K\to\infty`$, $`\ell_K\uparrow1`$.

Write $`V_x=e^{B_G(x)}Z_G L(x)`$, $`S_x=R(x)/P_G(x)`$. In the first experiment of (6) the variables $`S_x`$ are uniformly integrable. Indeed their expectation above any level is the second experiment's probability there, which tends uniformly to zero by (6) and Markov in the first experiment. Hence for **fixed** $C$ the ratio $`B(x)/P_G(x)=\min(V_x,C S_x)`$ is uniformly integrable. Also $`1/S_x`$ is tight. For a further cutoff $`J\ge K`$ one has

```math
 |\min(V_x,C S_x)-L_K(x)|
 \le|\min(V_x,J)-L_K(x)|+K\mathbf 1_{\{C S_x\lt K\}}
 + C S_x\mathbf 1_{\{V_x\gt J\}} .
```

Work along any subsequence with (7). First pass to the upper limit in $n$, then let $J$ increase at fixed $C,K$. The last term disappears by uniform integrability and tightness of $`V_x`$. For the first use joint convergence with $`N_0`$ independent of $F$, then monotone truncation of the excess above $K$. The middle term vanishes as $C$ increases. Consequently

```math
 \limsup_{C\to\infty}\limsup_n \mathbb E\sum_x|B(x)-D_K(x)|
 \le \mathbb E|e^F-1|+1-\ell_K .
```

Here $`\mathbb E e^{N_0-\lambda/2}=1`$. This bound also holds with unrestricted upper limits and the supremum of the right side over (7), by the subsequence argument for each fixed cutoff and the uniform tail bound from (6). For (7) we have $`\mathbb E|e^F-1|\lt .01`$ by Cauchy–Schwarz on $`|F|(1+e^F)`$ and the Gaussian exponential moment.

The output law conditional on $G$ is $`\mathbb E[B/\sum B\mid G]`$. Its expected TV from $`P_G`$ is bounded by

```math
 \mathbb E\sum_x|B(x)-D_K(x)|
 +\frac12\mathbb E\left|1-\sum_x D_K(x)\right|
 +\frac12\mathbb E\sum_x|\mathbb E[D_K(x)\mid G]-P_G(x)|.
```

Indeed the normalization costs $`|1-\sum B|`$ in absolute mass before division by two, and the error of replacing $B$ by $`D_K`$ pays once here and once in the numerator. By (8) the iterated upper limit is at most $`.01+2(1-\ell_K)`$ for every fixed $K$. Thus choose a finite $C$ giving expected TV below $`1/40`$ eventually. Markov gives failure below $`1/5`$ on the restricted prior, with a vanishing additional cost on returning to the original prior. This proves the one-draw assertion. The restriction of the prior is used in computing the posterior, and the algorithm requires no knowledge of whether $G$ belongs to it.

## Scope and verification

[Chandrasekaran and Klivans, Definition C.1 and Theorem C.3](https://arxiv.org/pdf/2411.11174v1#page=25) estimate a pure spin model in parameter, KL and TV loss from clean words, with ordered tuples and repetitions allowed. [Predictive Learning on Hidden Tree-Structured Ising Models, Theorem 3 and Section 3.3](https://jmlr.org/papers/volume22/19-149/19-149.pdf#page=9) considers binary corruption and small-set predictive marginals in a tree model. Here the sensor is noisy on a dense Gaussian cubic model, and even one marginal synthesis is scored on the entire clean word. The posterior comparison uses the exponential-family KL identity. The additional step is the integrated noise calculation (7)–(8) with a posterior cap, allowing separation at exactly the same corrupted access. I found no direct theorem for that conversion in the sources checked. Approaching a smaller explicit power, efficient implementation, independent proof review and priority remain open.

[Python](j20-value-spin-denoising.py) verifies 960 populated Fourier bins, the fourth-moment count and repeated-index subtraction, 1,016 exact channel and convolution checks, 13,365 cap cases and the endpoint constants. [Lean](j20-value-spin-denoising.lean) verifies the cap inequality, repeated-index scalar identity, finite normalization cost and risk bookkeeping at trust zero with standard axioms. These checks leave the limit arguments by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-denoising.py
file="$PWD/metrics/information-dec20b/j20-value-spin-denoising.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
