# Hidden edges and the price of a cubic Gibbs marginal

DEPEND · j20-depend-spin-hidden-couplings · 21 December 2026 UTC · start `9f9a14e15`. Working proof. Independent verification and priority open.

## Model and comparisons

Let $`d=\binom n3`$ and $`\phi(x)`$ be the signs $`x_i x_j x_k`$ on the unordered triples of distinct coordinates of $`x\in\{-1,1\}^n`$. Draw $`G\sim N(0,I_d)`$ and fix $`0\lt \beta\le1/16`$ independently of $n$. The target is

```math
 P_G(x)=2^{-n}\exp\left(H_G(x)-\psi(G)\right),\quad  H_G(x)=\frac{\beta}{n}G^\top\phi(x),\qquad  \psi(G)=\ln \mathbb E_U\exp H_G,
```

where $U$ is uniform. A representation is the visible marginal of one joint binary quadratic Gibbs law on $n$ visible and $h$ hidden sites. The designer knows the entire disorder before choosing the graph and all real parameters. Sampling and precision are free. There is no extra mixture. The score is evaluated at the whole resulting visible law, with tolerance $`1/8`$ in total variation.

Let $E$ count edges with both endpoints hidden. With probability tending to one, simultaneously over the graphs and weights, including limits for each graph, every successful representation satisfies

```math
 p=1+n+h+\binom n2+nh+E\ \ge\ c\, n^3/\ln n .\qquad (1)
```

Consequently the hidden width is at least $`c' n^{3/2}/\sqrt{\ln n}`$. With no hidden edges, even allowing arbitrary visible pairs, it is at least $`c''n^2/\ln n`$. A polynomial saving in width would require a hidden graph with $`\Omega(n^3/\ln n)`$ edges. More generally the latter edge requirement holds whenever $`h=o(n^2/\ln n)`$.

The [restricted comparison](j20-depend-spin-rbm.md) `7687dc336` was at $`\beta=n^{-1/8}`$. Its upper bound $`\binom n2+n`$ works at every temperature by [Montúfar and Rauh, Theorem 8](https://arxiv.org/pdf/1508.03606v2#page=9), using stars based at every pair and then at every singleton. Its local geometry used a vanishing inverse temperature. Here we use the geometry of [the training result](j20-value-spin-learning.md) `fafcbf478` at fixed temperature. Before testing I expected a coupled width $`n^{3/2+o(1)}`$ and knew the pivot and polynomial sign suggestions. A parameter count for exact images alone would give no probability bound at fixed TV.

## From arbitrary hidden summation to simultaneous fitting

Fix a budget $`b\ge n^2`$ polynomial in $n$, restrict to $`p\le b`$ and denote the finite-parameter family by $`\mathcal Q`$. In bit coordinates $`z=(y,u)`$ of lengths $`n,h`$, every visible probability is

```math
 Q(y)=a\sum_{u\in\{0,1\}^h}  \prod_i t_i^{z_i}\prod_{ij\in F}w_{ij}^{z_i z_j} .  \qquad (2)
```

Here $F$ is the edge set including every allowed visible pair and cross edge. The biases, edge factors and normalizing constant are exponentiated. Counting $a$ as free, this is a polynomial of degree at most $b$ in at most $b$ variables, despite the $`2^h`$ summands. The number of possible graphs, including the choice of width, is at most $`(b+1)^{2b+2}`$ by recording a padded list of hidden pairs.

Consider all sets $`\{y:Q(y)\gt Q'(y)\}`$ with $`Q,Q'\in\mathcal Q`$. On any $`m\gt 2b`$ words and each fixed pair of graphs the tests are polynomial signs in at most $`2b`$ real parameters, padding as necessary. By [Goldberg and Jerrum, Corollary 2.1](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/GJ-ML95.pdf#page=7), including ties, the number of traces is bounded by

```math
 (b+1)^{4b+4}(4\mathrm e\,m)^{2b}.
```

For $m$ a sufficiently large constant times $`b\ln b`$ this is smaller than $`2^m`$. The class therefore has VC dimension $`O(b\ln b)`$.

Draw $t$ independent words from $`P_G`$ only in a proof experiment. Write $`D(P,Q)`$ for the supremum absolute difference on the comparison sets. Let $`\widehat P`$ be empirical and return a member $R$ minimizing $`D(\widehat P,R)`$ up to additive $`1/n`$. The domain of data is finite, so a choice for each possible data sequence suffices. On $`D(\widehat P,P_G)\le\delta`$ every $`Q\in\mathcal Q`$ satisfies

```math
 \begin{aligned}  \mathrm{TV}(P_G,R)&\le \mathrm{TV}(P_G,Q)+D(Q,R)\\[0pt]
 &\le 3\,\mathrm{TV}(P_G,Q)+2\delta+1/n .  \end{aligned}\qquad (3)
```

The equality $`D(Q,R)=\mathrm{TV}(Q,R)`$ holds by the comparison of the two candidates. Taking an infimum handles the closure. For $`\delta=1/128`$ the right side at distance $`1/8`$ is at most $`2/5`$ for large $n$. By uniform VC convergence this good empirical event has conditional probability at least $`1/2`$ for every $G$ at $`t=\lceil C b\ln b\rceil`$ for a sufficiently large absolute $C$. This reduction does not require the target to belong to the model.

## The probability paid by the fitter

Here is a strengthened use of `fafcbf478`. Reveal $A$ in $`G=A+L W/\sqrt v`$, where $`L=1024`$, $`v=(\beta/n)^2 d`$, $W$ standard Gaussian and $A$ independently Gaussian with covariance $`(1-L^2/v)I_d`$. Work at sufficiently large $n$. Under a reference law draw the training words from $`P_A`$ while keeping the disorder and fitting rule unchanged. Put $`\Delta=H_G-H_A`$. By `fafcbf478` (2)–(3), except with unconditional probability $`\exp(-\Omega(n))`$, $`0\le\psi(G)\le n/1000`$ and every projection $`\Pi`$ of rank at least $`19d/20`$ satisfies

```math
 P_G\{\|\Pi\phi(x)\|\lt \sqrt d/10\}\le e^{-0.0006 n}.
```

Call this event typical. This simultaneous bound uses orthogonality of the cubic characters and bounded differences for distance to the large-projection set under $U$, followed by a second moment density comparison. No geometry of $`P_A`$ is assumed.

Conditional on $A$, a reference fit $R$ is independent of $W$. Hold it fixed. For $`k=\lfloor d/20\rfloor`$ successive independent draws from $R$, test that each row $`\phi(x)`$ has distance at least $`\sqrt d/10`$ from the previous row span and $`1/8\le P_G(x)/R(x)\le8`$. For a typical disorder at TV at most $`2/5`$ the first test fails at each step with conditional probability at most $`2/5+e^{-0.0006n}`$ by the projection estimate. Deficit and surplus each total at most $`2/5`$, so the two ratio tails cost at most $`(8/7+1/7)2/5`$. The remaining probability is at least $`3/35-e^{-0.0006n}\gt 1/12`$. Draws of zero $R$ mass never occur.

Conversely fix any such row sequence passing the geometry tests. For a fixed candidate integer part $l$ of $`\psi(G)`$ we must have on each row

```math
 |\Delta(x)-l-\ln(2^n R(x))+H_A(x)|\le1+\ln 8 .
```

Reveal $W$ on earlier row spans. The next score has conditional standard deviation at least $`L/10`$, and the preceding intervals are measurable. Its interval probability is at most $`(2+2\ln 8)/(102.4\sqrt{2\pi})\lt 1/40`$. Use this on the original $W$, without conditioning on a normalizer bin. Union over at most $`n+1`$ bins, average over rows and divide by $`12^{-k}`$. The reference probability of typical success at TV $`2/5`$ is at most $`(n+1)(3/10)^k`$. The supervisor supplied this wider window and constants.

### A fixed small constant at the training scale

The expected KL transfer of `fafcbf478` suffices at $`t=o(d)`$. To exclude even a sufficiently small **constant** times $d$ with high probability, use a likelihood second moment. For $`j=0,1,2`$ write $`Z_j=\mathbb E_U \exp(H_A+j\Delta)`$ and $`v_j=v+(j^2-1)L^2`$. Simultaneously,

```math
 Z_j/e^{v_j/2}=1+o_{\Pr}(1).
```

Indeed each ratio has mean one and second moment $`\mathbb E_{x,y\sim U}\exp((v_j/v) K(x,y))`$ for independent words, where

```math
 K(x,y)=\frac{\beta^2}{6n^2}(r^3-(3n-2)r),\qquad r=x^\top y .
```

This follows from the Gaussian exponential moment and the distinct-triple expansion. Use [the overlap estimate (3)](j20-value-spin-detection.md) at `b363cfcc9`. For completeness $`|K|=O_{\Pr}(n^{-1/2})`$ since $`r=O_{\Pr}(\sqrt n)`$, and integrality and $`|r|\le n`$ give $`|K|\le 2\beta^2r^2/(3n)`$. As $`v_j/v\le2`$ eventually and $`\Pr(|r|\gt s\sqrt n)\le2e^{-s^2/2}`$, exponentials in the second moment are bounded in $`L^2`$. Their expectations thus tend to one. This proof only needs simultaneous convergence of three scalars.

It follows that, with probability tending to one over the disorder pair,

```math
 \sum_x P_G(x)^2/P_A(x)  = Z_2 Z_0/Z_1^2  = e^{L^2}(1+o_{\Pr}(1))  \le e^{2L^2}. \qquad (4)
```

On the event of this bound the conditional second moment of the training likelihood ratio is at most $`\exp(2tL^2)`$ by independence. The extra disorder remains distributed identically under the two experiments. Restrict to this event and typical success, and apply Cauchy–Schwarz under the reference law. Including the exceptions gives

```math
 \Pr_{\rm actual}\{\mathrm{TV}(P_G,R)\le 2/5\}  \le o(1)+\sqrt{e^{2tL^2}(n+1)(3/10)^k}. \qquad (5)
```

This tends to zero at every $`t\le c_0d`$ for sufficiently small fixed $`c_0\gt 0`$. Take $`b=\lfloor c n^3/\ln n\rfloor`$ with $c$ small enough for the fit in (3) to use that few training words. A disorder admitting a successful representation would give conditional training success at least $`1/2`$. Averaging proves (1). The proof does not charge the designer for training data.

## What a smaller construction would have to change

The prior [comparison by SYNTH](j20-synth-hidden-spin-prior.md) `eed9a5a28` checks [Anthony et al., Theorem 6](https://personal.lse.ac.uk/anthony/Quadratization_web.pdf#page=19) and the second manuscript. I confirmed the power-of-two premise in the displayed argument. Its general statement would suggest $`O(n^{3/2})`$ for minimization, but at degree three its two-subset cover must contain a pair for every triple, hence at least $`\binom n3/(n-2)`$ pairs. And a minimum taken over hidden states determines the log marginal only after accounting for the multiplicity and weights of all hidden states. Equation (1) in the SYNTH note gives the exact correction.

## A larger obstruction for deterministic lifts

Allow a list of arbitrary real functions on the visible cube, including its coordinate signs and the constant. Expand each in Walsh characters $`\chi_S(x)=\prod_{i\in S}x_i`$. Let $`\mathcal A`$ be the union of all their Fourier supports and write $`m=|\mathcal A|`$. The list and the quadratic score in its values can depend arbitrarily on $G$. Impose one restriction on the **output** of this construction. The resulting visible log weight has degree at most three on the cube, or we use only its terms through degree three. This includes exact polynomial reproduction with deterministic auxiliary values and constant multiplicity. It also permits any cubic approximation within the given TV tolerance.

With probability tending to one even this class requires

```math
 m\ \ge\ c_1 n^2/\ln n .\qquad (6)
```

Thus $h$ deterministic parity coordinates of arbitrary lengths, or $h$ coordinates each using at most $`n^{o(1)}`$ Walsh characters, cannot save a polynomial factor under this output condition. No cost for implementing those coordinates has been charged. Without the degree condition this also gives an obstruction when removing all higher terms changes the normalized law by at most $`1/256`$. Indeed (3) still fits under $`2/5`$ at distance $`1/8+1/256`$ by taking $`\delta=1/256`$ instead.

To prove (6), first any approximating cubic log score must contain at least $`c_2d`$ nonzero triples with high probability. Include all lower terms and permit any subset of at most $`s=\lfloor c_2d\rfloor`$ triples. Each comparison is a linear sign test in the characters on at most $`2s`$ triples plus the lower terms. At most $`\sum_{j=0}^{2s}\binom dj`$ such supports occur. Their total is at most $`\exp(2s\ln(\mathrm e d/(2s)))`$ when $`2s\le d/2`$. For every fixed $`c_2`$ in this range and large $n$, the affine dimension including the constant is bounded by $`3s`$. On $`a\gt 3s`$ words the comparison family therefore realizes at most

```math
 \exp(2s\ln(\mathrm e d/(2s)))\,(8\mathrm e a/(3s))^{3s}
```

patterns by the same sign bound with degree one. For $a$ a large enough constant times $`s\ln(\mathrm e d/s)`$ this is smaller than $`2^a`$. Since $`c_2\ln(\mathrm e/c_2)`$ tends to zero with $`c_2`$, (3)–(5) give the assertion for sufficiently small fixed $`c_2`$. This allows adaptive choice of every support and coefficient.

On the other hand $`\chi_S\chi_T=\chi_{S\triangle T}`$, so each nonzero output triple requires a pair in $`\mathcal A`$ at Hamming distance three. [Rashtchian and Raynaud, Theorem 3](https://arxiv.org/pdf/1909.10435#page=4) with $`t=1`$ bounds the number of internal edges at distance **at most** three by $`O(n m\ln m)`$ when $`n+1\le m\le n^2`$. Their auxiliary parameter $`\ell`$ is bounded in this regime. Larger $m$ already satisfies (6). This proves (6) directly. I initially counted paths with each new triple sharing at most one old coordinate. The published edge estimate gives the stronger comparison used here.

A marginal over hidden states takes a logarithm of a sum of exponentials. Neither sparse Fourier support of deterministic encodings nor truncation of the log score with small TV cost follows from that operation.

## A barrier for latent variables that select linear measurements

Here is a different test for constructions which keep a small random record and use deterministic copies of visible signs. Unlike (6) it puts **no degree bound** on the conditional visible log score. It limits what that score can see of the disorder.

Before the disorder draw, specify $`J=\exp(o(n))`$ candidate rules. Each may observe at most $`\lfloor d/20\rfloor`$ exact real linear measurements of $G$, then return **any** visible probability law $`Q_j`$ based on its transcript. The direction of each measurement can depend on earlier answers of that rule. Use measurable rules. Independent design coins can be fixed first and counted in the success probability. Sampling from each returned law can use unlimited fresh randomness. A coordinator sees all of $G$ and chooses arbitrary mixture weights $`\lambda_j`$ after the individual fits. Each branch uses its own observations, with any observations shared across branches counted at every receiving branch. One can instead grant every branch the whole disorder **outside** a fixed tripartite block $`I\times J_0\times K`$ of disjoint sets of equal size $`m=\lfloor n/3\rfloor`$ and charge only $`\lfloor m^3/20\rfloor`$ linear measurements inside that block.

In either case, with probability tending to one, simultaneously for all choices of the mixture weights,

```math
 1-\mathrm{TV}\left(P_G,\sum_j\lambda_j Q_j\right)  \le \exp(-c_\beta n),\qquad c_\beta\gt 0 .\qquad (7)
```

In particular a rule for fitting a single law to fixed nontrivial TV needs order $`n^3`$ linear measurements, even with adaptive directions. Reading every coefficient suffices. The resource here is exact measurements before returning a probability law. This does not price a new randomized interrogation of $G$ on each sample.

**Proof.** Let $`D=d`$ or $`m^3`$ be the size of the unrevealed block before the measurements. Write $`u(x)`$ for the restriction of $`\phi(x)`$ to it. For every orthogonal projection $`\Pi`$ of rank at least $`19D/20`$ there,

```math
 P_G\{\|\Pi u(x)\|\lt \sqrt D/10\}\le e^{-0.0006n}  \qquad (8)
```

on the **same** typical event used in (5). For the second case, orthogonality and the rank bound give uniform mass at least one half at norm at least $`9\sqrt D/10`$. Changing $s$ bits changes squared distance between feature rows by at most $`4 s m^2`$ in the sense that $`\|u(x)-u(y)\|^2\le4s m^2`$. So high and low sets are separated by at least $`0.16m\ge n/20`$ flips eventually. Distance to the high set has mean at most $`n/100`$ eventually by bounded differences and mass one half at zero. Its upper tail gives uniform mass at most $`e^{-0.0032n}`$ on the low set. The typical second moment comparison $`P_G(E)\le e^{n/1000}\sqrt{U(E)}`$ from `fafcbf478` yields (8). This is uniform even over random final projections.

For a single rule, condition on its transcript $`\mathcal F`$, including any free exterior. The residual disorder is a standard Gaussian on the orthogonal complement of the measurement span. Indeed, conditional on each history subtract the known part of the next direction. Either the remaining direction vanishes or one Gaussian coordinate is revealed independently of the other remaining coordinates in the resulting frame. Induct, padding by zero directions. This is the same Gaussian conditioning used for a [scalar adaptive menu](j20-coins-adaptive-menu.md) at `941e38525`. Write $`\Pi`$ for the residual projection. Before conditioning on any typical event the conditional variance of $`H_G(x)`$ is

```math
 V_x=(\beta/n)^2\|\Pi u(x)\|^2 .
```

Use unnormalized masses $`B_x=2^{-n}\exp(H_G(x)-v/2)`$. Their sum converges in probability to one by the proof of (4). By the conditional Gaussian exponential moment,

```math
 \mathbb E[\sqrt{B_x}\mid\mathcal F]
 =e^{-V_x/8}\sqrt{\mathbb E[B_x\mid\mathcal F]} .  \qquad (9)
```

On the transcript-measurable set of words outside the low set in (8), $`V_x\ge\gamma=(\beta/n)^2 D/100=\Omega_\beta(n)`$. Sum (9) against $`\sqrt{Q_j(x)}`$ there. By Cauchy–Schwarz on words and then Jensen on transcripts, the resulting unconditional expected restricted affinity is at most $`e^{-\gamma/8}`$, since $`\sum_x\mathbb E B_x=1`$. Markov and a union bound give at most $`e^{-\gamma/16}`$ per branch simultaneously, with failure probability at most $`J e^{-\gamma/16}`$. Now restrict to typical disorder and $`\sum_x B_x\ge1/2`$. Renormalizing costs at most a factor $`\sqrt2`$. The omitted affinity costs at most $`e^{-0.0003n}`$ per branch by (8) and Cauchy–Schwarz. The mixture affinity is at most $`\sum_j\sqrt{\lambda_j}`$ times the largest branch affinity, hence at most $`\sqrt J`$ times it. Overlap is bounded by affinity, proving (7). In particular the proof allows correlations between different transcripts and does not treat the coordinator's weights as Gaussian observations.

### A concrete attempted saving and its failure

Arrange $K$ in a rectangle padded with zeros, with both sides at most $`a=\lceil\sqrt m\rceil`$. Denote a site there by $`(p,q)`$. Consider guessing a record of $r$ pairs of sign vectors $`(s^b,t^b)`$ of length $a$. Attach copies of $`x_i s_p^b`$ and $`x_j t_q^b`$ to sites $`i\in I,j\in J_0`$. With these products fixed correctly, summing the pair scores

```math
 \sum_{b,i,j,p,q}G_{ij,(p,q)}(x_i s_p^b)(x_j t_q^b)  =  \sum_{b,i,j}x_i x_j C_{bij},\quad  C_{bij}=\sum_{p,q} G_{ij,(p,q)}s_p^b t_q^b
```

uses $`O(r n^{3/2})`$ copies. Padding entries of $G$ here are zero. This includes very dense hidden edges. Even granting exact copies for free, any construction whose conditional visible law given the record uses only the exterior and these contractions fails at $`r=o(\sqrt n)`$. There are at most $`2^{2ar}=\exp(o(n))`$ records and $`r m^2=o(m^3)`$ measurements per record. The branch law can use arbitrary further processing of those measurements, including a new partition function or additional latent variables. The distribution of the record can depend on the full tensor. For a purely quadratic branch the [earlier pairwise mixture bound](j20-depend-random-three-spin.md) at `4ca5a0418` already rules out this saving. Equation (7) also rules it out for arbitrary conditional scores with this measurement restriction. Any approximation to such a mixture within $`o(1)`$ TV still has TV tending to one.

An unrestricted joint quadratic model can choose weights by inspecting the entire disorder. A direction chosen after inspecting the entire tensor can itself carry the missing information. Also, a sum over all hidden configurations can have exponentially many distinct records even at linear width. Neither premise of (7) follows from a subquadratic hidden count. The unrestricted question remains open.

## Current decision and checks

The number of trainable edges rules out narrow sparse hidden graphs even with arbitrary summation. The deterministic lift argument separately excludes a polynomial saving by sparse parity features when the visible score remains cubic. There is a gap between $`n^{3/2-o(1)}`$ and $`O(n^2)`$ for unrestricted hidden couplings. An upper construction must account for the full partition sum. The geometric transfer needed for the second lower bound is missing when higher order visible terms can be large. Reopen for a normalized subquadratic construction outside (6)–(7), or a reduction of unrestricted hidden graphs to one of the obstructed families with TV loss tending to zero. These are representation statements. They give no efficient fitting, simulation or inference routine.

[Python](j20-depend-spin-hidden-couplings.py) checks 128 direct sums against hidden elimination, including 112 with hidden edges, 65536 three-draw events for the second moment bound, 1254 cubic coefficients of quadratic scores in parity features and 256 fixed-record contractions with a mixture affinity test. [Lean](j20-depend-spin-hidden-couplings.lean) at trust zero checks the window and fitting arithmetic, variance shift, finite partition identity, likelihood transfer and restricted affinity inequality with standard axioms. The Gaussian asymptotics, VC reasoning and external theorem applications are hand proofs. Independent review and priority open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-spin-hidden-couplings.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-spin-hidden-couplings.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
