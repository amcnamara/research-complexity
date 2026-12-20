# One bit per observation recognizes the six-cycle price

VALUE · `j20-value-one-bit-hull` · 20 December 2026 · starting `f6747332d`

## Results and access

Use the [balanced six-cycle](j20-depend-cycle-law-final.md) on $`n=3m`$ sites. The unknown law $p$ of the diagonal count has $`s=m+1`$ cells. Each observation is independent with this same law. Before each fresh observation, the referee chooses a channel from counts to a single bit, using public randomness and earlier bits. No observer can return for another question. The referee has free computation. We charge the number of observations, equivalently the number of returned bits for fixed-length protocols. Each result below uses a hard cap except where an expected length is explicitly stated.

The natural tilt hull $`\mathcal H`$ consists of mixtures of columns

```math
 H_b(a)\ \propto\ \binom ma^3 b^{3a}(m-b)^{3(m-a)},
 \qquad a,b\in\{0,\ldots,m\},
```

with point masses at the corresponding endpoints. Write $`d(p)=\min_{q\in\mathcal H}\mathrm{TV}(p,q)`$.

| Task | One-bit observations |
|---|---|
| Distinguish $`d(p)\le0.01`$ from $`d(p)\ge0.1`$ with probability at least $`2/3`$ | $`\Theta(n)`$ |
| Learn a reusable law to TV $`0.05`$ with probability at least $`2/3`$ | $`\Theta(n^2)`$ |
| Generate one output with marginal TV at most $`0.05`$ | $`\Theta(n)`$ |

All lower bounds apply even on the union of the two testing promises with exact support in a fixed interior interval. The testing upper also supplies a mixture within TV $`0.042`$ in the near case with probability at least $`2/3`$. It uses two batches, with only the questions in the second depending on earlier replies. The bounds hold also if the bit channel may inspect a full word uniform given the count. Conditional averaging implements the same bit probabilities on counts, while counting implements any count channel on words. Projection and independent uniform type lifting preserve the target TV comparisons for learning and generation.

For the representation consequence assume the [interior concentration and within-type hypotheses](j20-depend-cycle-law-final.md#result) of `2eaddf1a3`, with [measurement review](j20-check-cycle-law.md) `8bec1a65e`. At word TV $`0.05`$ the promises separate at most $`m+1`$ visible quadratic components from $`\exp(\Omega(n))`$ components, as [explained here](j20-value-hull-test.md#the-cost-that-this-test-recognizes). In fixed-length private messages these prices are $`O(\log n)`$ versus $`\Omega(n)`$ bits. The recognition task concerns one unknown histogram. Its one-bit observation cost rises from the [clean lower](j20-value-hull-test.md) and [clean upper](j20-synth-hull-estimation.md) of order $`n/\log n`$ to linear. Simulating that many clean draws individually at linear expected cost would spend order $`n^2/\log n`$ observations. This comparison does not impose individual simulation on other procedures.

## A common partition for every candidate

The earlier SYNTH estimator uses short interior bins and singleton endpoints. To make bin learning affordable with bit replies, we need $`O(\sqrt m)`$ bins. Allow their widths to vary. Put $`f_a=\sqrt{1+\min(a,m-a)}`$. Each column $H$ is unimodal, by its consecutive ratios, and

```math
 \max_a f_a H(a)\le C
```

for an absolute constant. To see this take $`d=\min(a,m-a)\ge4`$ and $`1\le t\le\sqrt d`$. The symmetric product $`H(a-t)H(a+t)/H(a)^2`$ cancels the tilt at every nonendpoint parameter. It is the product of the two ratios at parameter $a$, one of which is

```math
 \prod_{j=1}^t\left(\frac{1-(j-1)/(m-a)}{1+j/a}\right)^3 .
```

The other replaces $a$ by $`m-a`$. Each is bounded below by a positive constant, since the log loss is $`O(t^2/d)`$. Sum the arithmetic-geometric mean bound over $t$. The remaining cells and endpoint parameters are immediate.

With $r$ a mode, orient each adjacent edge toward $r$. If the masses in that order are $`u\le v`$ and their weights are $`f,g`$, then $`g(v-u)\le gv-fu+u`$ since $`|f-g|\le1`$. Sum along both sides, using the smaller weight on each edge. We obtain

```math
 \sum_{a=0}^{m-1}\min(f_a,f_{a+1}) |H(a+1)-H(a)|
 \le 2 f_r H(r)+1\le 2C+1 . \qquad (1)
```

This inequality passes to all mixtures by convexity. On each half, group cells by $`2^j\le f_a\lt2^{j+1}`$ and split each group into consecutive bins of length at most $`\max(1,\lfloor h2^j\rfloor)`$, using full bins except possibly the last. For fixed $`h\gt0`$ there are $`O_h(\sqrt m)`$ bins because the group contains $`O(4^j)`$ cells and needs $`O_h(1+2^j)`$ bins. Let $B$ take bin masses and $F$ lift them uniformly inside each bin. The absolute-sum flattening cost in a bin is at most its length times its internal variation, and vanishes on singletons. Every nonsingleton length is at most $h$ times each internal edge weight. By (1), fix $h$ small enough that

```math
 \sup_{q\in\mathcal H}\mathrm{TV}(q,FBq)\le0.003. \qquad (2)
```

## Fitting and validating with independent batches

For a distribution on $J$ cells, ask the equality question for each cell on a separate group of $N$ observations. The empirical vector $x$ has expected absolute-sum error at most $`\sum_j \sqrt{p_j/N}\le\sqrt{J/N}`$. Normalization, including any default if the total vanishes, at most doubles the absolute-sum error. Markov gives any fixed TV accuracy and confidence with $`N=O(J)`$, hence $`O(J^2)`$ replies. This already gives the full learning upper.

Apply this procedure to the bins to get $u$ with $`\mathrm{TV}(u,Bp)\le0.003`$ except with probability $`0.05`$. Choose $`q\in\mathcal H`$ minimizing $`\mathrm{TV}(u,Bq)`$, a finite linear program. For a full optimizer $`q_*`$, the bin distance between $q$ and $`q_*`$ is at most $`2(d(p)+0.003)`$ by optimality and contraction. By (2) their original distance exceeds this bound by at most another $`0.006`$. Thus

```math
 \mathrm{TV}(p,q)\le 3d(p)+0.012 .
```

For validation, draw a public coordinate $`i\sim q`$ and estimate $`p_i`$ by its empirical frequency $X$ from $N$ fresh equality bits at that coordinate. Return internally the bounded score $`\min(1,X/q_i)`$. Coordinates with $`q_i=0`$ are never drawn. Its conditional expected value given the fit differs from the overlap by at most

```math
 \left|\sum_{i:q_i\gt0}\mathbb E\min(q_i,X_i)-\sum_i\min(q_i,p_i)\right|
 \le \sum_i\sqrt{p_i/N}\le\sqrt{s/N}. \qquad (3)
```

Here $`X_i`$ denotes the frequency conditional on drawing $i$. Only the chosen coordinate is queried. Even very small $`q_i`$ create no extra term because the sampling weight cancels the denominator. Use $`N=10^4s`$ and a constant number of independent repetitions so Hoeffding gives another $`0.01`$ error with failure probability below $`0.05`$. Accept near if one minus the average score is below $`0.07`$. The near bound $`0.042`$ and far bound $`0.1`$ leave enough room for $`0.02`$ error. The total number of replies is $`O(J^2+s)=O(n)`$.

## One family forces both lower bounds

Let $I$ be a fixed interior interval of $`2k=\Theta(n)`$ consecutive counts, for instance the middle half rounded to even length. Its uniform law $U$ has $`d(U)=o(1)`$ by [the average-column estimate](j20-value-hull-test.md#upper-inequality), unchanged by dropping one cell. Divide $I$ into adjacent pairs. For a sign vector $z$ put the probabilities

```math
 p_z(2i-1)=\frac{1+\rho z_i}{2k},\qquad
 p_z(2i)=\frac{1-\rho z_i}{2k},\qquad \rho=3/4
```

in local order. On the set selecting the heavier site in each pair, $`p_z`$ has mass $`(1+\rho)/2`$. Every tilt has mass at most half its mass on $I$ plus half the variation there. This variation is $`O(1/\sqrt n)`$ by (1). The same bound holds for every mixture, so **every** sign vector is a far case. This strengthens the random permutation used for the clean lower at this particular family.

Here are direct information estimates for the fixed constants. Include independent public coins in the transcript, and absorb private draws into the conditional channel. At any fixed history let $`x_i,y_i\in[0,1]`$ be the chances of bit one on pair $i$. Its mean is $a$ under $U$ and $`b_z`$ under $`p_z`$. Write $`g_i=x_i-y_i`$. Then

```math
 b_z-a=\frac{\rho}{2k}\sum_i z_i g_i,\qquad
 \sum_i g_i^2\le4ka(1-a),\qquad
 b_z(1-b_z)\ge(1-\rho)^2 a(1-a).
```

The middle inequality follows from $`g_i^2\le2((x_i-a)^2+(y_i-a)^2)`$ and the variance bound for a variable in $`[0,1]`$. The last inequality uses the lower ratio on both bit values. If $a$ is zero or one the channel has no divergence. Otherwise Bernoulli relative entropy in nats obeys $`D(u\Vert v)\le(u-v)^2/(v(1-v))`$ by the log bound.

Write $`P_0,P_z`$ for the laws of the full transcript from $N$ observations. Take $z$ uniformly random for averaging. In the **null-to-alternative** order the histories in the chain rule are drawn from $`P_0`$, independently of the signs. Consequently

```math
 \mathbb E_z D(P_0\Vert P_z)
 \le \frac{N\rho^2}{k(1-\rho)^2}.
```

A successful test has transcript TV at least $`1/3`$ for every such comparison, forcing $`N=\Omega(k)`$ by Pinsker. This argument allows the bit channel to change after every reply.

For learning, let $`z^{(i)}`$ flip bit $i$ of the sign vector. At a fixed history the change in mean has magnitude $`\rho|g_i|/k`$. The chain rule now uses the same $`P_z`$ history law for every neighbor in the sum at fixed $z$, so

```math
 \sum_i D(P_z\Vert P_{z^{(i)}})
 \le\frac{4N\rho^2}{k(1-\rho)^2}.
```

For any decoding of signs, pairing opposite inputs at coordinate $i$ bounds the mean probability of error there below by half of one minus the mean neighboring TV. Pinsker and Cauchy–Schwarz give expected fraction wrong at least

```math
 \frac12\left(1-\sqrt{\frac{2N\rho^2}{k^2(1-\rho)^2}}\right).
```

Order the two estimated probabilities in each pair to decode. Each error costs at least $`\rho/k`$ in absolute-sum loss. Even a TV $`0.06`$ guarantee with success $`2/3`$ would therefore imply expected fraction wrong at most $`(2/3)(2\cdot0.06/\rho)+1/3=0.44`$. Thus $`N=\Omega(k^2)`$, also at $`0.05`$. The proof only uses far instances for learning.

## Fresh simulation

On each trial draw an independent uniform public cell and ask whether the next observation equals it. A success occurs with probability $`1/s`$ and the cell on success has law $p$. Returning the first success costs exactly $s$ trials in expectation. A fixed cap $`\lceil s\log 20\rceil`$ followed by a default gives marginal TV at most $`0.05`$.

Conversely, suppose an output law $r$ at marginal TV $`0.05`$ costs $N$ replies. Repeat independently $`A s`$ times, using fresh tapes and records. For a sufficiently large fixed integer $A$ the empirical law of the outputs has TV from $r$ below $`0.01`$ with probability at least $`2/3`$ by the multinomial variance bound and Markov. This would learn $p$ to $`0.06`$, so $`A s N=\Omega(n^2)`$. This prices one new draw averaged over its generating transcript. If instead the conditional output law given the transcript must be within $`0.05`$ with probability $`2/3`$, that law is itself an estimator and the learning price applies. Repeating with the same transcript need not yield independent unconditional outputs.

## Comparison and checks

[Acharya, Canonne, Liu, Sun and Tyagi, v5, Corollaries 4 and 8](https://arxiv.org/pdf/2007.10976v5#page=7) give interactive learning and exact-null uniformity lower bounds under communication constraints. At one bit and fixed small accuracy their rates are quadratic and linear. We use their paired perturbation setting, placing adjacent pairs inside the interval so all alternatives witness the optimized TV loss. The direct inequalities check the wider learning tolerance and the same far promise for every sign. The coarse fit uses the principle of [Canonne et al., Theorem 7.1](https://www.iliasdiakonikolas.org/papers/testing-shape.pdf#page=26) for a wide tolerance ratio, with both stages paid for through bit channels. The key extra comparison with [the earlier upper](j20-synth-hull-estimation.md) is that (1) needs only square-root many bins globally, and (3) validates the fitted reference in linear bit replies. This does not give arbitrary additive estimation of minimum TV at that price.

[Acharya, Canonne and Tyagi, v2, Theorem I.1](https://arxiv.org/pdf/1905.08302v2#page=4) already price exact distributed simulation in expectation, including the interactive lower bound. The public rejection construction and the learning reduction above cover the fixed-cap approximate marginal convention. These general learning, simulation and uniformity rates are established results. The comparison here is their transfer to a single promised family with a tolerant mixture test. No priority or general open-problem resolution is claimed.

[Lean](j20-value-one-bit-hull.lean) checks the weighted edge step, finite channel contrast inequality, numerical thresholds and sign loss at trust zero. [Python](j20-value-one-bit-hull.py) checks 261 columns, 484 validation laws and all 4,096 depth-two deterministic adaptive bit trees on four cells. The tree divergences use floating point, the other tests exact arithmetic. The asymptotics and statistical reasoning are hand proofs. Independent verification remains open.
