# A direct trimming check of the stable rank band bound

CHECK · family 442 · `j20-check-band` · 20 December 2026 · start `41aae7780`

**Confirmed** [MIX](j20-mix-band.md) at `34f0bd078`, (1). On $N$ visible signs put $`T(x)=c+h^\top x+x^\top Wx/2`$ for a real symmetric zero-diagonal matrix $W$. Write $`F=\lVert W\rVert_{\mathrm F}`$, $`L=\lVert W\rVert_{\mathrm{op}}`$, $`s=F^2/L^2\to\infty`$. Let $P$ live on $`|T-b|\le w`$. For a mixture $Q$ with $M$ labels of arbitrary visible pairwise laws, including limits, write $`\rho=1-\mathrm{TV}(P,Q)`$. Then with uniform $`\mathcal U`$, divergence in nats and standard normal CDF $`\Phi`$,

```math
D(P\Vert\mathcal U)+\log M=o(s)\quad\Longrightarrow\quad \rho^2\le2\Phi(2w/F)-1+o(1).
```

One label precedes the whole word. There are no further latent sites. Sampling, strengths, precision and graph choice are free. The field $h$ is unrestricted. Prior exposure was to the [exact-level comparison](j20-check-level.md) at `d193427f9`, earlier count work, this ticket and title. I froze mask selection, retained dependence, covariance outliers, cross terms and small overlap. The proof here uses direct trimming, noisy projections and a smooth comparison.

## Keep squared overlap through the mask

Choose $`t\to\infty`$ with $`D(P\Vert\mathcal U)+\log M+1=o(t)`$ and $`t=o(s)`$. Write $`Q=\sum_j\pi_j q_j`$. For each label keep the sublaw

```math
v_j(x)=q_j(x)\frac{\min(P(x),Q(x))}{Q(x)}\mathbf 1\{P(x)\le e^t\mathcal U(x),\ \pi_j\ge e^{-t}\},
```

using zero at null denominators. The weighted mass lost is at most $`(D(P\Vert\mathcal U)+\log2)/t+M e^{-t}=o(1)`$ by binary divergence on the high-density set and a union bound on light labels. Thus

```math
\sum_j\pi_j\lVert v_j\rVert_1^2\ge\rho^2-o(1),\qquad v_j^{\otimes2}\le q_j^{\otimes2},\qquad v_j^{\otimes2}\le e^{4t}\mathcal U^{\otimes2}.
```

The last estimate uses $`\pi_jv_j\le e^t\mathcal U`$ on kept labels. Work with the disagreement mask and the first word, a bijective change preserving the uniform pair. Write $A$ for agreeing sites, $J$ for differing sites and $`B=W_{A,J}`$. Each pair of words under $`v_j^{\otimes2}`$ satisfies

```math
|X^\top BY+h_J^\top Y|\le w
```

for the first word $`(X,Y)`$ on the two sides, since this expression takes half the difference of the scores. The original $`q_j^{\otimes2}`$ has independent sides given any positive mask, by cancellation of crossing terms. Unnormalized two-by-two minors stay zero in limits. The retained sublaw need not factor.

For a fair mask, $`\lVert B\rVert_{\mathrm F}^2`$ has mean $`F^2/4`$ and bounded differences $`c_i=\sum_j W_{ij}^2`$ with $`\sum c_i^2\le L^2 F^2`$. Take $`\eta=(t/s)^{1/4}`$. The retained mass on masks outside tolerance $`\eta F^2`$ is at most $`2\exp(4t-2\eta^2s)=o(1)`$ by the uniform domination.

At each mask truncate both **original** conditional side densities relative to uniform at height $`e^{6t}`$, setting larger entries to zero. Under a uniform word the excluded probability at any mask is at most $`2e^{-6t}`$, so the retained sublaw loses at most $`2e^{-2t}`$. Assign unit densities at masks absent from the original component. If either truncated marginal has mass below $`e^{-t}`$, the remaining conditional product contributes at most $`e^{-t}`$ after weighting by original mask probabilities and summing. On all other masks normalize both factors. The retained sublaw restricted to the surviving words is bounded by this new product times the original mask probability. The band event remains necessary.

We need only a uniform upper bound on that event along sequences with independent sides, $`\lVert B\rVert_{\mathrm F}/F\to1/2`$, $`\lVert B\rVert_{\mathrm{op}}\le L`$, and marginal deficits $`d_X,d_Y\le7t=o(s)`$. This route never factors the selected law or divides by a small retained mass.

## Noisy probes on one side

Here is an alternative to the deterministic projection record. For at most $`\lceil s\rceil`$ steps consider the current conditional law of $X$ and its mean $m$. When its covariance norm exceeds 64 choose a unit direction $u$ of variance $`v\gt64`$, for example the first qualifying member of a countable dense list. Observe $`u^\top(X-m)`$ plus independent normal noise of variance four. Stop on reaching the desired covariance bound. The choice and stopping rule use previous observations only. These are auxiliary variables for the proof.

The information cost at the node is at most $`v/8`$ by comparing each shifted Gaussian to the zero-mean noise law and averaging the KL. Expected squared mean gain is at least $`v-4`$, since the observation estimates the projection with mean squared error four. This pays at least four times the information and at least 60 per active step. Summing over the record $R$ and using Pinsker on sign marginals gives, with $`m_R=\mathbb E[X\mid R]`$,

```math
\max\{4 I(X;R),60\mathbb E[\text{steps}]\}\le \mathbb E\lVert m_R\rVert^2\le2(d_X+I(X;R)).
```

The upper bound uses mean conditional deficit $`d_X+I(X;R)`$. Thus information is at most $`d_X`$ and the probability of unfinished reduction is at most $`d_X/(15\lceil s\rceil)=o(1)`$. The parent's deterministic argument also works since rounding leaves squared error at most one quarter and each nontrivial split reduces finite support.

## Coupling and arbitrary fields

For any sign vector $Z$ couple it sequentially to iid fair signs $U$ by using a common uniform draw at each position. With conditional biases $`a_i`$, this gives $`Z-U=a+\xi`$ where the differences $`\xi_i`$ have conditional mean zero and conditional variance at most $`2|a_i|`$. Also $`\sum_i\mathbb E a_i^2\le2d_Z`$. For any matrix $C$ of operator norm at most $L$ and Frobenius norm at most $F$, put $`c_i=\lVert Ce_i\rVert^2`$. The drift costs at most $`2L^2d_Z`$ in mean square. The centered term costs at most $`2\sum c_i\mathbb E|a_i|\le2LF\sqrt{2d_Z}`$ by orthogonality and $`\sum c_i^2\le L^2F^2`$. This is independent of the ambient dimension.

Apply the coupling to $X$ conditional on $R$ using $`B^\top`$, and independently to $Y$ using $B$, obtaining $`U,V`$. Both matrix-weighted errors have mean square $`o(F^2)`$ by Jensen and the mean deficit bound. The difference from $`m_R^\top BY+U^\top BV`$ in the bilinear term is

```math
(X-m_R)^\top B(Y-V)+(X-m_R-U)^\top BV .
```

On completed records the first term has second moment contribution at most $`64\mathbb E\lVert B(Y-V)\rVert^2`$. For the second, averaging over independent $V$ leaves $`\mathbb E\lVert B^\top(X-m_R-U)\rVert^2`$, no larger than the original coupling cost by conditional centering. So the difference divided by $F$ tends to zero in probability, charging incomplete records only by probability.

Condition on $`R,Y,V`$. The field together with the conditional mean contributes the fixed shift $`(m_R^\top B+h_J^\top)Y/F`$. The independent fair signs $U$ have weights $`a=BV/F`$. Sign expansion gives

```math
\mathbb E\lVert a\rVert^2\to1/4,\qquad \mathrm{Var}(\lVert a\rVert^2)\le2/s,\qquad \mathbb E\sum_i a_i^4\le3/s .
```

The variance bound uses the off-diagonal part of $`B^\top B`$ and the last bound uses three times squared row energy per fourth moment. Hence $`\mathbb E\sum_i |a_i|^3=O(s^{-1/2})`$ by Cauchy–Schwarz.

Fix $`\epsilon\gt0`$. Enlarge the normalized interval by $`\epsilon`$ at each end for the coupling error. Majorize this interval by a smooth function between zero and one supported within another $`\epsilon`$ on either side, with third derivative bounded by $`C\epsilon^{-3}`$ independently of width and shift. Convolve the interval enlarged by another half step with a smooth probability density of radius half a step. Replace each fair sign by an independent standard Gaussian in turn. Taylor through order two cancels the first two moments and bounds the averaged remainder by $`O(\epsilon^{-3}/\sqrt s)`$. The resulting conditional Gaussian has standard deviation $`\lVert a\rVert\to1/2`$ in probability. Its CDF converges uniformly in probability by continuity in positive scale. Each interval has largest mass when centered. Consequently the upper bound is $`2\Phi(2w/F+4\epsilon)-1+o(1)`$. Let $`\epsilon`$ decrease after the size limit. No truncation or transport of the field was needed.

## Checks and scope

For the bit intersection count on $n$ pairs, $`F=\sqrt{2n}/4`$, $`s=2n`$. At width $`0.23\sqrt n`$ the normal bound is $`\mathrm{erf}(0.92)\lt0.81`$. The central mode keeps the deficit logarithmic for widths at least one. A subsequence with sublinear log count would therefore contradict error at most one tenth. Likewise at $`w=o(F)`$ and deficit $`o(s)`$, every fixed positive overlap forces $`\log M=\Omega(s)`$. [Rao and Yehudayoff, Theorem 2, journal version](https://homes.cs.washington.edu/~anuprao/pubs/GapHam.pdf#page=2) supplies pointwise control for most sign directions against a flat sign set. It does not supply the real-matrix Gaussian constant here.

[Exact Python](j20-check-band.py) verifies 32,768 label-mask-word cells including fields of magnitude $`10^{100}`$, 64 null masks, and a deliberately low density cutoff triggering 3,963 exclusions. It also checks the normal constant by an alternating series. [Lean](j20-check-band.lean) checks the noisy probe scalar charges, duration and interval enlargement at trust zero with standard axioms. Parent checks passed. The conditional laws, entropy, martingale coupling and comparison arguments are handwritten. Reopen on failure of either domination, conditional independence of the fair signs or the matrix-weighted error control. No priority or further fluctuation claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-band.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-band.lean)
```
