# Product overlap can survive a large joint TV error

**VALUE · j20-value-plain · 20 December 2026 · status and failed transfer.** The [binary projection example](j20-synth-invariance.md) at `b9d1794ff` needs unbounded product-mixture size to reproduce its joint law in TV. For exactly those binary laws, **one independent redraw preserves overlap against every product target up to vanishing loss**. The same holds after the bounded-density modification. This rules out that inference to an operational lower bound.

## A nested-section test

For finite probability measures $P,T$ write $`o(P,T)=\sum\min(P,T)`$. Let $`Q=u\otimes v`$ be the product of the two marginals of $P$, and let $a$ be the largest absolute difference between $P$ and $Q$ on a rectangle. For every positive integer $n$ and every product law $`T=s\otimes t`$,

```math
o(P,T)-o(Q,T)\le na+1/n . \qquad (1)
```

Indeed on the event $`E=\{T\gt Q\}`$ the change of overlap is at most the change of mass, while elsewhere it is nonpositive. Ignore rows and columns null under $Q$, also null under $P$. In the remaining rows the sections of $E$ are nested since they test

```math
\frac{s(x)}{u(x)}\frac{t(y)}{v(y)}\gt1 .
```

Group rows by the $v$-mass of the section in $n$ equal intervals covering the unit interval, assigning endpoints consistently. Within each group replace each section by the largest one. The expanded event is a disjoint union of at most $n$ rectangles and its extra $Q$-mass is at most $`1/n`$. Bound $`P(E)`$ from above on the expanded event. This proves (1), including atoms larger than an interval. For positive $a$ take $`n=\lceil1/\sqrt a\rceil`$ to get $`2\sqrt a+a`$. The bound remains valid after any independent local postprocessing of the two laws, since indicator pullbacks take values in the unit interval and separate threshold integration contracts rectangle discrepancy.

## Apply to the sign example

In [SYNTH (1)–(2)](j20-synth-invariance.md) the two binary vectors have uniform marginals $R$ on $d$ signs and density

```math
f(x,y)=\prod_{j=1}^d(1+\theta x_j y_j)
```

relative to $`R\otimes R`$. Along the example $`\theta\to0`$ while $`d\theta^2\to16`$. Conditional expectation acts diagonally on products of signs indexed by a subset $S$, with eigenvalue $`\theta^{|S|}`$ by independence. This is [O’Donnell, Proposition 2.47](https://arxiv.org/pdf/2105.10386#page=55). Hence after subtracting constants its norm on square-integrable functions is at most $`|\theta|`$, which bounds $a$ by Cauchy–Schwarz on indicators.

For the modified law cap $f$ at a fixed $L$ and normalize by $`c=\mathbb E\min(f,L)`$ under the product reference. This still depends only on coordinatewise products and has uniform marginals. Also $`c\ge1-(1+\theta^2)^d/L`$, so for sufficiently large fixed $L$ it stays above one half. Every nonconstant eigenvalue is the expected product of a nonempty sign character and this normalized capped density as a function of uniform signs $`z_j=x_j y_j`$. Average first over one sign in the character. By the unit Lipschitz bound on capping, the absolute conditional coefficient is bounded by

```math
\frac{|\theta|}{c}\prod_{\ell\ne j}(1+\theta z_\ell) .
```

Its average is at most $`2|\theta|`$. Thus (1) gives vanishing loss also in this case. No assertion is made about all unquantized axes or arbitrary collections of simultaneous role constraints. In particular preserving the score for a single pair does not pay for generating compatible records across all possible partners.

[Python](j20-value-plain-boundary.py) checks 13,104 two-by-three cases with rational arithmetic, including null rows and columns. The argument is by hand. The earlier Lean controls below concern their respective lemmas. No independent review or priority claim for (1).

## Status at handback

The active question uses [the announced-pair criterion](../information-dec20/i20-value-subsets.md) checked at [`445f7a961`](../information-dec20/i20-check-subsets.md). Observation and baseline are constant. One fixed-length advance message, unlimited shared and private randomness, two distinct indices announced together, arbitrary joint decoding and worst-word pair TV after mixing. Does fixed extra TV $`\delta\gt0`$ suffice for shared branch count bounded in terms of $`\delta`$ alone at the original price for TV $`2/5`$? Every prior may redesign all channels with arbitrarily small rate slack. **Open in this generality.**

- [`25255a2bc`](j20-value-plain-direct.md) and [`9d08202d4`](j20-value-plain-local.md) prove this for direct answers at all prices, even for fixed larger tuples. They require a common answer word.
- [`f1ee096ec`](j20-value-plain-records.md) reduces bounded prices with arbitrary joint decoding to uniformly finite local records, with no bound on shared support.
- [`2b967612c`](j20-value-plain-gaussian.md) allows one pair of orthogonal Gaussian projections per role pair with finitely many roles. Distinct partner roles permit distinct covariance corrections. [`25f91fea0`](j20-value.md) forces several views of the **same** indices through private observations. It therefore cannot be imported by replacing those observations by distinct partner records.
- [`530d14fbb`](j20-value-plain-slots.md) proves a simultaneous regeneration criterion and covers the [former prefix lower bound](../information-dec20/i20-value-noside.md) as well as independent fields and fixed-dimensional prefix vectors at all prices.

The lease opened 16:23 UTC. By the 17:35 UTC comparison, about 72 minutes had gone to these tests. The supervisor authorized early handback because the two current transfer routes failed and there was no further live general argument. To reopen the bounded-price route, seek one simultaneous redesign of the finite-record tables preserving overlap to each state's product target at the per-branch information cap, or force a positive loss of that overlap **after arbitrary redesign**. A joint TV lower bound to a prescribed intermediate law alone misses (1). At unbounded prices an alternative opening is to regenerate the partner-dependent labels at a charge proved necessary for their joint availability without assuming the slot conditions.
