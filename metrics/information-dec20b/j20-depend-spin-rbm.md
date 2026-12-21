# A typical weak three-spin law needs nearly quadratic RBM width

DEPEND · j20-depend-spin-rbm · 21 December 2026 UTC · start `3e813d95d`. Hand proof with partial Lean and finite checks. Independent review and priority open.

## Statement

Use the [same disorder normalization](j20-depend-spin-description.md) at `3e813d95d`. For $`d=\binom n3`$ let $`\phi(x)`$ be the vector of products of the three signs on each unordered triple of distinct coordinates. Let $`G\sim N(0,I_d)`$, $`\beta=n^{-1/8}`$, $`\kappa=\beta/n`$ and $`v=\kappa^2 d`$. With $U$ uniform on sign words,

```math
 P_G(x)=2^{-n}\exp(\kappa G^\top\phi(x)-\psi(G)),\qquad  \psi(G)=\ln\mathbb E_U\exp(\kappa G^\top\phi).
```

For each realized $G$, allow arbitrary real weights and biases of one restricted Boltzmann machine (RBM) with these $n$ visible sites and $h$ binary hidden sites. All visible-to-hidden edges are allowed, no within-layer edges and no external mixture. Parameters can be chosen using the whole tensor, with no complexity or precision restriction. Price the number of hidden sites. For its minimum $`h_*(G)`$ at whole-word TV at most $`1/8`$,

```math
 \Pr_G\left\{c\,n^2/\ln n\le h_*(G)\le \binom n2+n\right\}\longrightarrow 1 . \qquad (1)
```

Thus the required width at success probability at least $`2/3`$ is $`n^{2-o(1)}`$. The lower bound even allows limits of fixed-width laws. The upper uses finite parameters. The remaining logarithmic factor is open here.

The [private address result](j20-depend-spin-information.md) at `d0625f397` gives a sublinear address selecting an arbitrary visible quadratic component from a known list. An RBM imposes common weights across all its hidden configurations. Bounding the number of terms in an unrestricted mixture after expanding the hidden layer misses the constraint used below. The prediction used that address comparison, the fixed-center pivot calculation at `3e813d95d` and the suggested Gaussian perturbation and polynomial sign tests. The failure test is whether unbounded parameters chosen adaptively can bypass the fixed-center price. All comparisons below are uniform in those choices.

## Upper bound from a prior theorem

Change to visible bits $`y_i=(1+x_i)/2`$. The log score is a multilinear polynomial of degree at most three. [Montúfar and Rauh, Theorem 8 and Lemma 5](https://arxiv.org/pdf/1508.03606v2#page=9) give arbitrary approximation for the corresponding binary hierarchical model when its nontrivial supports have a reverse-inclusion cover by star tuples. Take one tuple for each pair $`\{i,j\}`$, covering the triples formed by adjoining any third site. Then take one per singleton to cover pairs. This is the upper bound in (1) for every $G$. No new upper construction is needed.

## Why localize the disorder

The fixed-center estimate at `3e813d95d` charges roughly $`d\ln v/2`$ nats for describing the entire law. Real RBM parameters could carry unlimited bits. To compare them to a finite list we localize first. A polynomial density cap relative to a **common background** will let us cover visible distributions using only polynomially many threshold tests. The centers may depend on the background, so we must price a fixed center again under conditional disorder.

Fix $`K=1024`$ and consider sufficiently large $n$ with $`v\gt K^2`$. Write

```math
 G=G_0+\frac K{\sqrt v}\,g,\qquad  G_0\sim N(0,(1-K^2/v)I_d),\quad g\sim N(0,I_d)
```

independently. This gives exactly the required law of $G$. Conditional on any $`G_0`$ write $`P_0=P_{G_0}`$ and $`W(x)=K g^\top\phi(x)/\sqrt d`$. Jensen gives

```math
 P_G(x)/P_0(x)=\frac{e^{W(x)}}{\mathbb E_{P_0}e^W}  \le \exp(W(x)-\mathbb E_{P_0}W).
```

For each word the exponent is a centered Gaussian over $g$ of variance at most $`4K^2`$ since the feature vector and its $`P_0`$ mean have norms at most $`\sqrt d`$. Hence

```math
 \mathbb E_g\sum_x (P_G(x)-nP_0(x))_+  \le \frac1n\mathbb E_g\sum_x P_G(x)^2/P_0(x)  \le e^{8K^2}/n. \qquad (2)
```

Except on a conditional event of probability at most $`64e^{8K^2}/n`$, the excess is at most $`1/64`$. This deliberately asymptotic bound is uniform in the base and uses no high-temperature regularity of the base law. Both the word and the auxiliary tensor are only proof variables.

## Covering all clipped RBMs at once

Fix any strictly positive $`P_0`$ and $`h\le n^2`$. Put $`p=(n+1)(h+1)`$. On bits $y$ the visible mass function has the form

```math
 Q(y)=a \prod_i u_i^{y_i}\prod_{j=1}^h  \left(1+v_j\prod_i w_{ij}^{y_i}\right) . \qquad (3)
```

The scale $a$ absorbs normalization. Counting it as a free positive variable gives $p$ real parameters after exponentiating all biases and weights. At every word this is polynomial of total degree at most $p$. Narrower widths are included by unused units. Define $`q_Q(x)=\min(Q(x),nP_0(x))`$ in sign coordinates.

There is an $`\ell^1`$ cover of these subprobabilities of radius $`1/32`$ and size at most $`n^{12p}`$ for large $n$. Suppose instead we have $`n^{12p}`$ members pairwise farther apart. Draw $`n^6`$ independent tests $`(x,t)`$ with $`x\sim P_0`$ and $t$ uniform on $`[0,n)`$. Return whether $`Q(x)\gt tP_0(x)`$. For each pair the chance that one test distinguishes them is exactly their clipped $`\ell^1`$ distance divided by $n$. By the union bound, except with probability at most

```math
 n^{24p}\exp(-n^5/32)\lt 1,
```

all pairs are distinguished simultaneously. This uses $`p=O(n^3)`$.

But on that fixed test set each answer is a polynomial comparison in the same $p$ parameters. The sign bound of [Goldberg and Jerrum, Corollary 2.1 on page 137, used for Theorem 2.2](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/GJ-ML95.pdf#page=7) allows at most $`(8\mathrm e\,p\,n^6/p)^p\lt n^{12p}`$ patterns, including ties. This is impossible. Greedy packing now gives the cover. No bounds on slopes or logits entered this step.

For each cover entry $q$ form a genuine center $`R=q+(1-\sum_x q(x))P_0`$. If $`P_G`$ is within $`1/8`$ of an RBM limit, choose a finite RBM of that width within $`1/8+1/64`$. Clipping it decreases its overlap with $`P_G`$ by at most the target excess in (2), since only mass needed to match $`P_G`$ above the cap can be lost. Moving to a cover entry costs at most $`1/32`$ more overlap, and adding nonnegative mass cannot decrease overlap. Hence off the exception in (2) some center satisfies

```math
 \mathrm{TV}(P_G,R)\le 1/8+1/64+1/64+1/32=3/16 . \qquad (4)
```

All centers are fixed before drawing $g$. For every fixed $`G_0`$ we only use existence of a finite cover to bound the conditional probability of approximation. The approximation event for the closure is measurable by continuity and compactness in the finite simplex. No jointly measurable choice of covers is necessary.

## A fixed center under local Gaussian perturbation

Let $`\mathcal T=\{G:\max_x|\kappa G^\top\phi(x)|\le2\sqrt{nv}\}`$. Its complement has **unconditional** mass at most $`2^{n+1}e^{-2n}`$ by the Gaussian tail. For every base and every fixed center $R$, we claim

```math
 \Pr_g\{G\in\mathcal T,\ \mathrm{TV}(P_G,R)\le3/16\}\le e^{-d}  \quad\text{for all sufficiently large }n. \qquad (5)
```

Draw $`k=\lfloor d/2\rfloor`$ independent test words from $R$. Given any earlier rows, require each successive row $`\phi(x)`$ to have distance at least $`\sqrt{d/2}/2`$ from their span. On $`\mathcal T`$ failure has $`P_G`$ probability $`o(1)`$ uniformly over histories by [the projection estimate (2)](j20-depend-spin-description.md#geometry-of-the-feature-rows). Its hypothesis holds because the perpendicular rank is at least $`d/2`$. That estimate uses only the uniform bound on the log likelihood supplied by $`\mathcal T`$. Thus at distance at most $`3/16`$ from $`P_G`$, failure has $R$ probability at most $`3/16+o(1)`$.

Also require $`|\ln(P_G(x)/R(x))|\le\ln2`$ on each draw. Failure has $R$ mass at most three times the TV, as the sets $`P_G\lt R/2`$ and $`P_G\gt 2R`$ cost at most twice and once the TV respectively. A word with zero $R$ mass is never drawn. Consequently every step passes both tests with probability at least $`1-4(3/16)-o(1)\ge1/5`$. Conditional on a qualifying tensor the entire test costs probability at least $`5^{-k}`$.

Conversely fix rows passing the geometry requirement. On $`\mathcal T`$ the integer part $l$ of $`\psi(G)`$ has $`O(1+\sqrt{nv})`$ possibilities. For each such integer we merely require

```math
 \left|\frac{K}{\sqrt d}\,g^\top\phi(x)  -\left(l+\ln(2^n R(x))-\kappa G_0^\top\phi(x)\right)\right|\le1+\ln2
```

on the drawn words. Use the unconditioned $g$ for these tests without conditioning on the normalizer. In the Gram–Schmidt frame of the fixed rows the next Gaussian score given the preceding coordinates has standard deviation at least $`K/(2\sqrt2)`$. The normal density bound therefore gives pass probability at most $`4/K`$ at every step, regardless of the shift. All preceding tests for this integer depend on preceding coordinates only. Integrating over the rows and summing over integers bounds the left side of (5) by

```math
 O(1+\sqrt{nv})\,(20/K)^k\le e^{-d}.
```

In particular, proving separation from each real parameter vector before selecting the vector would be insufficient. The local cover reduces the adaptive choice to a union over fixed centers **under the conditional source**.

## Conclusion and limits

Combining (2), (4), (5) and the unconditional exceptional probability gives

```math
 \Pr_G\{h_*(G)\le h\}\le  2^{n+1}e^{-2n}+\frac{64e^{8K^2}}n+  \exp(12p\ln n-d).
```

The common exceptions are paid once. Since $`p=(n+1)(h+1)`$ and $`d=\binom n3`$, this tends to zero when $`h\le c n^2/\ln n`$ for a sufficiently small absolute $`c\gt 0`$. This establishes (1). The lower proof concerns any single fixed-width RBM chosen after seeing the disorder, including a randomized choice evaluated by the TV of the chosen law. Averaging over independently selected RBMs before measuring TV would introduce an external mixture and is outside the claim.

The star-cover upper and the polynomial sign bound are prior results. The additional lower-bound comparison uses local Gaussian perturbations, clipped subprobability covers and the feature-row estimate from `3e813d95d`. A parameter dimension argument for exact universality alone does not control fixed TV on a random weak target. The result gives no learning guarantee, exact optimal width or literature priority claim.

## Checks

The [finite tests](j20-depend-spin-rbm.py) exercise (3), clipping, width padding, 19035 subgraph intervals and 32 conditional variance checks for the local Gaussian strips. The [Lean checks](j20-depend-spin-rbm.lean) at trust zero cover the overlap loss from clipping, the excess bound and the conditional test probability. General asymptotics and the external theorem applications are handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-spin-rbm.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-spin-rbm.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
