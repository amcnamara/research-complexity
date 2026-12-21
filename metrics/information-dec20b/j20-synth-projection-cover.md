# Posterior mixtures for noisy projections of independent signs

SYNTH · `j20-synth-projection-cover` · 21 December 2026 UTC · start `d1d7be20e` · for MIX `j20-mix-spectral-tail`

## Conversion

Let $X$ have the uniform law $U$ on $`\{-1,1\}^n`$, let $`AA^\mathsf{T}=I_k`$, and observe $`Y=AX+\sigma G`$ with independent standard normal $G$ in $k$ dimensions. Fix a measurable event $`Y\in E`$ of mass $`p\gt 0`$ and $`0\lt \varepsilon\lt 1`$. The target is the **whole sign law** given that event. Write $`s=\sigma^2\gt 0`$ and $`V=(1+2/s)^{k/2}`$. The following numbers of visible quadratic components suffice for TV at most $`\varepsilon`$.

```math
 M_{\mathrm{weighted}}=\left\lceil\frac{V}{p^2\varepsilon^2}\right\rceil,
 \qquad
 M_{\mathrm{equal}}=\left\lceil\frac{2V}{p^2\varepsilon^3}\right\rceil .
 \qquad (1)
```

In each case every component is a posterior at a point $`y\in E`$. Its log probability, up to a constant, is

```math
 \frac{y^\mathsf{T}Ax}{s}-\frac{\|Ax\|_2^2}{2s}.
```

The list can depend on the event. Rounding the second budget up to a power of two and using that many draws costs at most one extra index bit. This prices labels only. Construction time, evaluation of the component normalizers and sampling from each quadratic are unpriced.

## Gaussian second moment

Use densities $`f_x=N(Ax,sI_k)`$, $`m=\mathbb E_U f_X`$ and proposal $`\nu=N(0,vI_k)`$ where $`v=s+2`$. For $`w=2v-s=s+4`$ and $`u=Ax`$,

```math
 -\frac{\|y-u\|_2^2}{s}+\frac{\|y\|_2^2}{2v}
 =-\frac{w}{2vs}\left\|y-\frac{2v}{w}u\right\|_2^2+\frac{\|u\|_2^2}{w}.
```

Thus $`\int f_x^2/\nu=(v/\sqrt{sw})^k\exp(\|Ax\|_2^2/w)`$. Linearize the last exponential with an independent standard normal $Z$. The product of sign moment generating functions is bounded using $`\cosh t\le e^{t^2/2}`$, giving

```math
 \mathbb E_U e^{\|AX\|_2^2/w}
 =\mathbb E_{Z,X}e^{\sqrt{2/w}\,Z^\mathsf{T}AX}
 \le \mathbb E_Z e^{\|A^\mathsf{T}Z\|_2^2/w}
 =(1-2/w)^{-k/2}.
```

Since $`w-2=v`$, it follows that $`\mathbb E_U\int f_X^2/\nu\le V`$. This controls the tails without localizing the observations in a box.

## Two lists

For weighted labels let $`b(x)=\int_E f_x(y)\,dy`$. This density relative to $U$ has mass $p$. Approximate it with the empirical mean $`\widehat b(x)`$ of $`1_E(y) f_x(y)/\nu(y)`$ on $M$ independent proposal draws. The pointwise mean is $`b(x)`$. Integrated variance and Cauchy–Schwarz give

```math
 \mathbb E\|\widehat b-b\|_{L^1(U)}
 \le \left(\frac1M\mathbb E_U\int_E f_X^2/\nu\right)^{1/2}
 \le \sqrt{V/M}.
```

Choose a realization with error $`e\le p\varepsilon`$ at the first budget. Its mass $`q=\mathbb E_U\widehat b`$ satisfies $`|q-p|\le e\lt p`$. The normalized TV error is at most $`(e+|q-p|)/(2p)`$ by inserting $`\widehat b/p`$. Normalization weights the retained posteriors proportionally to $`m(y)/\nu(y)`$.

For equal labels draw independently from $`1_E m/p`$. Average the posterior densities $`f_x(y)/m(y)`$ relative to $U$. For analysis only, split at $`m(y)\ge a p\nu(y)`$ with $`0\lt a\lt 1`$. The excluded side has conditional probability at most $a$. Its empirical and target parts contribute at most $a$ in expectation to half the absolute error integral by their masses. On the retained side the integrated second moment is at most

```math
 \mathbb E_U\int_{E\cap\{m\ge ap\nu\}}\frac{f_X^2}{p m}
 \le \frac{V}{a p^2}.
```

The same variance argument bounds expected TV for the **unmodified** equal-weight list by $`a+\tfrac12\sqrt{V/(a p^2 M)}`$. Taking $`a=\varepsilon/2`$ proves the second budget.

## Scope and uptake

At fixed positive event mass, noise and error the log count grows at most linearly in $k$. More generally the equal-weight log count is at most

```math
 \tfrac k2\log(1+2/\sigma^2)+2\log(1/p)+3\log(1/\varepsilon)+\log 4 .
```

For $`1\le k=o(n)`$ one can take $`\sigma=\varepsilon=(k/n)^{1/4}`$ and still have sublinear log count if $`\log(1/p)=o(n)`$. The target at each size conditions on the **noisy** event. MIX accepted (1) for the two singular frames of a sublinear-rank head. Stack the two independent sign inputs and use a block diagonal projection, adding the two frame dimensions. MIX retains the noise robustness question and the converse for diffuse tails.

[Cuff, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) treats the uniform choice of an iid channel input from a random list and bounds output TV by a discarded information-density tail and a variance term. Here the channel is the posterior, with continuous input drawn conditionally. The proof above uses that variance method with a lower cutoff on marginal density relative to a Gaussian proposal. This gives an explicit bound for arbitrary event shapes. The [profile argument](j20-mix-profile.md) at `f9abf67f5` grids a compact set of shifts after truncation in fixed dimension. The [graph construction](../information-dec20/i20-synth-gram.md) at `3230bd9e5` controls pointwise relative error via an envelope over all words. Averaging the second moment under the sign reference suffices for this TV question. No new general soft covering theorem or optimality claim follows.

The [Python checks](j20-synth-projection-cover.py) enumerate sign inputs with partial Hadamard frames through dimension eight. Gaussian tail formulas give 168 floating-point moment and event variance controls, including event probability below $`10^{-119}`$. The [Lean checks](j20-synth-projection-cover.lean) verify scalar square completion, denominator control, normalization and the equal-weight budget at trust zero. The integration and existence argument is by hand. Receiver uptake is separate from independent review. Priority remains open.
