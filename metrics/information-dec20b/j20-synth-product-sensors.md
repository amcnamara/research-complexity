# One clean product draw costs as many noisy records as learning

SYNTH · `j20-synth-product-sensors` · 20 December 2026 · start `247fe24f4` · for the [product access comparison](j20-supervisor-overlap.md) `d5f63a461`

Take $n$ independent sites with arbitrary unknown, possibly different probability rows on the even triples $`E=\{000,011,101,110\}`$. A record is a fresh product word passed sitewise through a known fixed finite column-stochastic matrix $W$. All sensor outputs are conditionally independent across sites and records. Assume all entries positive and the four columns linearly independent. Computation and independent coins are free.

For a sampler using $`m\ge1`$ records, measure TV of the **unconditional output word law** to the clean product, integrating the records and coins. For a learner returning a reusable probability law, measure expected TV to that product. In each case the infimum over algorithms of the worst error satisfies

```math
 R(n,m)=\Theta_W\left(\min\{1,n/\sqrt m\}\right),
 \qquad R(n,m)\longrightarrow 1\quad\text{if }m=o(n^2). \qquad (1)
```

Consequently both one draw at marginal TV $1/8$ and a reusable law at TV $1/8$ with probability at least $2/3$ cost $`\Theta_W(n^2)`$ records. This settles the two access tasks in that comparison by a candidate hand proof. Recognition of a representation budget remains separate.

## Common upper bound and reduction

As in `d5f63a461`, apply a fixed left inverse $A$ to each empirical output frequency vector and take a nearest probability row in $`\ell_1`$. The empirical mean absolute vector error is at most $`\sqrt{q/m}`$ in expectation by summed variances and Cauchy, with $q$ output letters. Projection at most doubles the inverse error, so expected site TV is at most $`\|A\|_{1\to1}\sqrt{q/m}`$. The product estimate has expected TV at most the sum by coupling. Mean at most $1/24$ suffices for learning by Markov. Drawing from any estimate has marginal TV bounded by its mean error by convexity. Even just the stated learning success implies marginal TV at most $`(2/3)/8+1/3=5/12`$.

## Why even one draw is difficult

Fix two distinct letters $`a,b`$ in $E$. Choose $`C\ge1`$ so that for every output $y$,

```math
 |W_{yb}-W_{ya}|\le C\min(W_{ya},W_{yb}).
```

Put $`\delta=1/(2C\sqrt m)`$. Independently at each site choose a hidden index $`\theta_i\in\{0,1,2\}`$ with probabilities proportional to $`K^4,K,1`$ respectively, for a fixed integer $`K\ge4`$. The clean site emits $b$ with probability $`\delta\theta_i`$ and $a$ otherwise. Each realized parameter is an allowed product.

For one site's entire data let $`L_j`$ be its likelihood given index $j$. Each observed letter has probabilities $`x,x+d,x+2d`$ in the three cases, where $`x=W_{ya}`$ and $`d=\delta(W_{yb}-W_{ya})`$. Thus $`|d|\le C\delta(x+d)`$. The identity $`x(x+2d)=(x+d)^2-d^2`$ and Bernoulli's inequality give

```math
 L_0 L_2 \ge (1-1/(4m))^m L_1^2\ge 3 L_1^2/4.
```

In particular $`K^4 L_0+L_2\ge 2K^2\sqrt{L_0L_2}\ge K^2L_1`$. Independence across sites therefore gives the pointwise bound

```math
 \Pr(\theta_i=1\mid\text{all data and sampler coins})
 =\frac{KL_1}{K^4L_0+KL_1+L_2}\le \frac1{1+K}. \qquad (2)
```

This survives arbitrary selection of a site using all that information. Take the first occurrence $I$ of $b$ in the output, skipping the test if absent. For each fixed parameter use the function of the word

```math
 g_\theta=\mathbf 1_{\{I\text{ exists}\}}
 \left(\mathbf 1_{\{\theta_I=1\}}-\frac1{1+K}\right)
```

with value zero when skipped. It has oscillation one. By (2) the sampler's expectation averaged over parameters is nonpositive. For the ideal clean draw the index at the first occurrence has probability $`K/(K+2)`$ of being one by size bias and independence from all preceding sites. Thus the prior average of conditional TV distances, hence the worst marginal error, is at least

```math
 \left[1-\left(1-\frac{\delta(K+2)}{K^4+K+1}\right)^n\right]
 \left[\frac K{K+2}-\frac1{K+1}\right]. \qquad (3)
```

The tester's use of the parameter here is just the variational bound on TV **at each fixed product**. No parameter information is given to the sampler. Centering charges the posterior bound only when the sampler emits the rare letter, essential for small errors. Fixing $K=4$ gives the rate by $`1-e^{-u}\ge(1-e^{-1})\min(u,1)`$ for $`u\ge0`$. If $`m=o(n^2)`$ the first bracket tends to one for each fixed $K$, then let $K$ grow. Equivalently one can fix $K$ large and then choose a small constant times $`n^2`$ so (3) exceeds $5/12$. This proves both fixed-error lower bounds.

## Scope and prior comparison

[Raskhodnikova, Sivakumar, Smith and Swanberg, Theorem 5.1](https://arxiv.org/pdf/2211.08193#page=22) give a one-draw TV sampler on Bernoulli products with nearly linear dependence on dimension at fixed accuracy and fixed positive concentrated privacy budget. They see clean records and impose privacy on the algorithm. Here every observed coordinate has already passed through a prescribed sensor, and even unrestricted joint processing costs quadratically many records. [Huber, Theorem 1](https://arxiv.org/pdf/1308.1562#page=4) simulates a scaled coin $Cp$ exactly with bounded mean flips for $`Cp\le1-\epsilon`$ and fixed scaling greater than one. In that setting the vanishing target corresponds to zero success probability for the input coin. Here every output of the device remains possible when the clean rare letter disappears. With an identity sensor this premise fails and one record itself gives the exact marginal. The constants in (1) are for a fixed sensor.

The [histogram channel comparison](j20-supervisor-channel.md) `476497878` allows dependent clean sites and the [weighted face problem](j20-depend-weighted-face.md) `264ff6fc9` prices representation given the product. The specific additional step here is (2)–(3) for generation allowing joint output and adaptive selection. A search for direct results on noisy product sampling, approximate coin simulation and experiment comparison located no resolution of this exact transfer. Priority remains open. The supervisor confirmed uptake for both product access tasks after proposing inverse estimation. Independent review remains open.

[Lean](j20-synth-product-sensors.lean) checks the one-letter midpoint and posterior algebra. [Python](j20-synth-product-sensors.py) checks the inverse for four-way randomized response, 7,113 likelihood triples and 10,125 three-site tables with posterior-maximizing selection, and directly sums the ideal test over the latent indices. Run `python3.13 -B metrics/information-dec20b/j20-synth-product-sensors.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-product-sensors.lean` in the Mathlib checkout. The probability argument is by hand.
