# Visible RBM scores for state-dependent emissions with an unknown start

MIX · `j20-mix-output` · start `f6747332d` · 20 December 2026. Restricted result. General hidden transitions remain open in this note. Independent verification and historical priority open.

## Decision

A known model has $q$ states and emits $n$ binary symbols. The initial state has an arbitrary distribution. At each time the current state gives a distribution for the emitted bit. **Given that state and bit the next state is determined** (a unifilar model). All probabilities and maps may depend on the time and horizon. Include zeros, specifying arbitrary successors on impossible emissions.

For fixed $q$ and fixed whole-word TV error $`\epsilon\in(0,1)`$, in particular $`1/32`$, one binary restricted Boltzmann machine on exactly these visible bits suffices with

```math
 \log(m+1)\le n\exp\left(-c_q\frac{\log n}{\log\log n}\right) \quad\text{for all sufficiently large }n. \qquad (1)
```

The $m$ hidden bits are independent conditional on the word. Visible biases may be zero, interaction magnitudes $`O(n)`$ and hidden biases $`O(n^2)`$. Count all hidden units, including repeated ones. There is no external mixture or shared random tape at use time. The known formula, real parameters and unrestricted design time are available. This is neither a learning nor an efficient synthesis statement. All logs are natural.

[The terminal weight result](j20-mix-state-tilt.md) at `f6747332d` takes uniform input bits. Here a probability multiplier is incurred **at every step**. A fixed start would only require recording the visited states and adding the corresponding log probabilities. With an unknown start, a mixture of those scores in probability space is necessary for the visible law. A single RBM adds log factors. We give a polynomial lower approximation of the log of that mixture, accurate with high probability. Its global one-sided error protects the normalization even when two incorrect starting hypotheses have wildly miscalibrated likelihood ratios.

## Smoothing and likelihood comparisons

Put $`\eta=\epsilon/20`$. Mix the initial law with uniform with probability $`\eta`$ and each emission law with a fair bit with probability $`\eta/n`$. A coupling charges at most $`2\eta`$ TV. Write $`\pi_a`$ for the resulting initial probabilities and $`P_a`$ for the resulting law from start $a$. The smoothed law is $`P=\sum_a\pi_a P_a`$. Define

```math
 \ell_a(x)=\log(\pi_a P_a(x)),\qquad K=\max\{1,\log(2n/\eta)\},\qquad M=nK+\log(q/\eta).
```

Then $`-M\le\ell_a\le0`$. Along any word let $`p_{a,i}`$ be the distribution predicting bit $i$ from start $a$ after its actual prefix. Define the predictable pair cost

```math
 h_{ab,i}=1-\sum_{z=0}^1\sqrt{p_{a,i}(z)p_{b,i}(z)}, \qquad H_{ab}=\sum_i h_{ab,i}.
```

The square roots $`\sqrt{H_{ab}}`$ obey the triangle inequality at each word by Euclidean distance of concatenated square roots.

If the sampled start is $a$, then except with $`P_a`$ probability at most $`\eta`$, simultaneously for every $b$,

```math
 2H_{ab}-C\le \ell_a-\ell_b\le C K(1+H_{ab}), \qquad (2)
```

where $`C\ge1`$ depends only on $`q,\eta`$. Indeed the conditional expectation under $a$ of $`\exp(h_{ab,i})\sqrt{p_{b,i}(z)/p_{a,i}(z)}`$ is at most one. Iteration bounds the lower tail of the log ratio by Markov's inequality. For the other direction use, for $`v\ge e^{-K}`$,

```math
 v^{-1/K}-1+(v-1)/K \le 576(\sqrt v-1)^2 .
```

For $`v\le1/4`$ the left side is at most $`e-1`$. For $`v\ge4`$ it is at most $`v-1`$. Between these cutoffs the second derivative is at most $128$ and the value and derivative vanish at one. Taylor's bound gives the displayed estimate. Substituting $`v=p_{b,i}(z)/p_{a,i}(z)`$ gives conditional mean of $`v^{-1/K}`$ at most $`1+1152h_{ab,i}`$. Thus the exponential of the cumulative log ratio divided by $K$ minus $`1152H_{ab}`$ has mean at most one. Both tail bounds follow using threshold $`2q/\eta`$ on the exponentials, a union bound and the prior bound $`|\log(\pi_a/\pi_b)|\le\log(q/\eta)`$.

## Computing coarse scales

Take levels $`j=0,\ldots,\lceil\log_2 n\rceil`$. For each pair and level simulate its two deterministic state paths. At each time fire a flag with probability $`1-\exp(-h_{ab,i}/2^j)`$, using independent design coins indexed by time, pair, level and current states. The flag persists once fired. Let $`d_{ab}`$ be the largest $`2^j`$ that fired, or one if none did. For a fixed word, the no-hit probability at a level is $`e^{-H_{ab}/2^j}`$. For fixed $`C_0\ge4`$,

```math
 \Pr\left\{d_{ab}\notin[(1+H_{ab})/C_0,\ C_0(1+H_{ab})]\right\} \le 2/C_0+e^{-C_0/4}. \qquad (3)
```

For the upper tail sum $`H_{ab}/2^j`$ over the excessive levels. For the lower tail, when the lower endpoint exceeds one, the first power of two at or above it is at most twice that endpoint, and must have missed. Choose $`C_0`$ large enough for a union bound over all pairs of distinct starts to cost at most $`\eta`$. Average over $P$ and freeze the coins. Every flag is now a deterministic finite-state computation on the word using at most $`2q^2`$ states.

## Fitting the mixture on all accurate records

Fix one assignment of the scales, temporarily treating the $`\ell_i`$ as variables. For a nonempty set $A$ of starts, write

```math
 F_A=\log\sum_{i\in A}e^{\ell_i}.
```

At actual log scores $`-M\le F_A\le0`$. Construct a polynomial $`G_A`$ satisfying $`G_A\le F_A`$ on **all** actual scores, for any scale assignment. When (2) and the simultaneous good estimates in (3) hold with $`a\in A`$, it will also satisfy $`F_A-G_A\le 3|A|\rho`$ for a small fixed $`\rho\gt0`$ chosen so $`3q\rho\le\eta`$. Degrees and logs of one plus absolute coefficient sums are bounded by fixed powers of $`\log(n+2)`$. All choices are uniform over assignments. For singletons take $`G_A=\ell_i`$.

For larger sets take a farthest pair $`i,j`$ under $d$ within $A$, and put $`D=d_{ij}`$. On good events with $`a\in A`$,

* all score differences within $A$ are at most $`C_1 K D`$ in magnitude by (2) and (3),
* when $D$ exceeds a sufficiently large constant, at least one of $`\ell_i,\ell_j`$ is below $`\ell_a`$ by at least $cD$, for a fixed $`c\gt0`$.

Indeed $`H_{ij}\ge D/C_0-1`$ and one distance from $a$ is at least half $`\sqrt{H_{ij}}`$. Use the lower bound in (2). Take the large constant $`D_0`$ above that threshold and large enough that $`\exp(-cD_0/2)\le\rho/4`$.

### Bounded scales

If $`D\le D_0`$, use one anchor $i$ and put $`t_j=(\ell_j-\ell_i)/(2B)`$ for $`j\in A\setminus\{i\}`$, with $`B=C_1KD_0`$. Write $`k=|A|-1`$. The correction to the anchor is

```math
 f(t)=\log\left(1+\sum_{j=1}^k e^{2Bt_j}\right)
```

after numbering the other starts. On $`[-1,1]^k`$ this is between zero and $`V=2B+\log q`$, with coordinate derivatives bounded by $2B$. Form the tensor Bernstein polynomial $`P_s`$ using $s$ trials per coordinate, probability $`(1+t_j)/2`$ and grid $`2i/s-1`$. The binomial standard deviation gives uniform error at most $`2Bk/\sqrt s`$. Put

```math
 G_A=\ell_i+P_s(t)-2Bk/\sqrt s -V\sum_{j=1}^k t_j^{2ks}.
```

Outside that cube, for $`R=\max_j|t_j|\gt1`$, the sum of absolute Bernstein basis coefficients at the evaluation point is $`\prod_j\max(1,|t_j|)^s\le R^{ks}`$. The last penalty dominates $`V R^{ks}`$, so $`G_A\le\ell_i\le F_A`$. Inside, the error correction suffices. On the good half cube $`R\le1/2`$ the loss is at most $`4Bk/\sqrt s+Vk\,2^{-2ks}`$. Taking $s$ a sufficiently large constant times $`(K+1)^2`$ makes this at most $`\rho`$. Degree and log coefficient bounds follow directly from the binomial expansion and affine substitutions.

### Large scales

If $`D\gt D_0`$, put $`t=(\ell_i-\ell_j)/(2C_1KD)`$ and let $`p_s(t)`$ be the binomial majority polynomial for $s$ odd trials with probability $`(1+t)/2`$. Use

```math
 u=p_s(t)+t^{2s},\qquad v=1-p_s(t)+t^{2s},\qquad G_A=uG_{A\setminus\{j\}}+vG_{A\setminus\{i\}} .
```

For $`|t|\le1`$ the uncorrected weights are probabilities. For $`|t|\gt1`$ each uncorrected weight has absolute value at most $`|t|^s`$ by summing the absolute binomial terms. Thus $`u,v\ge0`$ everywhere and $`u+v\ge1`$. Since the two child logs are at most $`F_A\le0`$, induction gives the required one-sided bound. Using a signed combination with negative extrapolated weights here could destroy normalization.

For the good case, call a deletion safe when the removed score is at most $`\ell_a-cD/2`$. It then retains $a$, and replacing $`F_A`$ by its child log loses at most $`\exp(-cD/2)\le\rho/4`$. At least one deletion is safe. If the other deletion is unsafe the scores differ by at least $`cD/2`$. The binomial gate favors the safe choice and $`|t|\ge c/(4C_1K)`$. By Hoeffding the unsafe weight is at most

```math
 r_s=\exp(-s c^2/(32C_1^2K^2))+4^{-s}.
```

In both cases $`|t|\le1/2`$, so $`u+v-1\le 2\cdot4^{-s}`$.

To price arbitrarily wrong child fits, let $`M'`$ bound $`M+1`$ and both child absolute values throughout $`[-M,0]^q`$, including inputs where the sampled start was deleted. If a child polynomial has degree $d$ and coefficient sum in absolute value $`B'`$, its absolute value is at most $`B'(1+M)^d`$. Thus $`\log M'`$ can be bounded by a fixed power of $`\log(n+2)`$ using the inductive degree and coefficient bounds. Choose $s$ odd of order $`O(K^2\log(2M'/\rho))`$ sufficiently large that $`r_s\le\rho/(20M')`$. Subtract the polynomial fit from $`F_A`$ and expand the loss into

```math
 (u+v-1)(-F_A) + u(F_A-G_{A\setminus\{j\}})+v(F_A-G_{A\setminus\{i\}}).
```

The first term costs at most $`2r_s M'`$. An unsafe branch costs at most $`2r_s M'`$. All safe branches together cost at most $`(1+2r_s)(3(|A|-1)\rho+\rho/4)`$. This gives the asserted $`3|A|\rho`$ bound. Expansion of the binomial weights after the affine substitution adds $`O(s+1)`$ to the degree and log coefficient bounds at each of the at most $q$ stages. In particular these remain bounded by fixed powers of $`\log(n+2)`$. A single polynomial for each scale assignment works for every possible sampled start.

## Compiling and controlling errors

We now compute the records and charge the cost. Use the ordered matrix truncation and consistency checks in [the preceding proof, (2)–(3) and its rare conditioning test](j20-mix-state-tilt.md). Simulate the start states on every prefix and the flags on the full word. These are $`O_q(n+\log n)`$ separate deterministic computations with at most $`2q^2`$ states. Pad prefixes by identities. With $`\mu=P`$ and failure budget $`\eta`$, its fan-in is still $`\Theta_q(\log n)`$ for fixed $`\eta`$. Write $`D_*`$ for its root degree bound $`r^h`$.

All record entries are integer polynomials of degree $`O_q(D_*)`$ and absolute coefficient sum at most $`\exp(O_q(D_*))`$. Summing the squared local matrix consistency checks gives an integer polynomial $`V_*`$ of degree $`O_q(D_*)`$ with $`\log(1+\lVert V_*\rVert_1)=O_q(D_*+\log n)`$, using coefficient norm throughout. The defaults can be fixed with $`P(V_*\ne0)\le\eta`$. When $`V_*=0`$ every record is exact. A nonzero defect costs at least one.

For exact records each $`\ell_i`$ is the log prior plus a sum of per-time log emission tables applied to the recorded state and next bit. Write the lookup as a sum over states using the corresponding state indicators, affine in the next bit. A prescribed dyadic scale is selected by the hit at that level and misses above it, or only the misses above level zero for scale one. Products over pairs select an entire assignment. Multiply each assignment's polynomial by its selector and sum. This yields a polynomial $G$ in the bits. The assignment count is at most $`(2+\lceil\log_2 n\rceil)^{q^2}`$. By the product and sum bounds on coefficient norms, for some fixed $`C_2`$,

```math
 \deg G+\log(1+\lVert G\rVert_1)\le O\big((D_*+\log n)(\log(n+2))^{C_2}\big).
```

At nonzero defects $G$ need not be negative. Use the score

```math
 G_* = G-(\lVert G\rVert_1+n\log 2+\log(1/\eta))V_* .
```

The same degree and log norm bound applies, and on any defective word $`e^{G_*}\le\eta\,2^{-n}`$. Elsewhere $`e^{G_*}\le P`$. On a set of $P$ mass at least $`1-3\eta`$, we have $`e^{G_*}\ge e^{-\eta}P`$. Indeed the failure probabilities of (2), (3) and consistency sum to at most $`3\eta`$ under the joint draw of start and word. Projection of the good event suffices since the score and $P$ depend only on the word. The absolute difference summed over all words is at most $`3\eta+(1-e^{-\eta})+\eta\le5\eta`$. Normalizing costs at most this in TV. Adding smoothing gives at most $`7\eta`$.

Finally each signed multilinear coefficient is split into pieces of magnitude at most one, and each corresponding local log table is realized up to a constant by [the finite RBM construction](j20-mix-rbm.md), [checked at `4239468a3`](j20-check-rbm.md). On a scope of size $k$ padded to at least three, this uses at most $`2^k`$ units with interaction magnitudes $`O(k)`$ and biases $`O(k^2)`$. Use ignored bits from the same word as padding. Adding all units in a single layer adds their scores. With $`d=\deg G_*`$ there are at most $`\lVert G_*\rVert_1+(n+1)^{d+1}`$ pieces. Thus $`\log(m+1)`$ costs at most $`D_*`$ times a fixed power of $`\log(n+2)`$, absorbed in (1) using the preceding proof's equation (3). The large penalty coefficient is fully charged by the split.

## Comparison, controls and gap

* [SYNTH](j20-synth-filter.md) at `2ac4a4120` applies [Golowich et al., Theorem 4.7](https://arxiv.org/pdf/2201.04735) under its fixed block observability assumption. It gives at most $n$ local log scores on windows of $`O(\log n)`$ bits and with $`O(\log n)`$ magnitude at fixed parameters. Splitting each such table into $`O(\log n)`$ scaled copies with values of magnitude at most one and using the same local construction gives **polynomial** width at TV $`1/32`$. This allows fresh hidden randomness. The theorem here requires no observability. A copied endpoint with fair interior violates the block observability hypothesis but has a deterministic update given its occupied state and bit.
* [Chen et al., Section III](https://arxiv.org/pdf/1701.04831#page=7) study the tensor-network conversion for a specified architecture. [Martens et al., Theorems 9–10](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=8) require a pointwise margin. [The earlier IP example](j20-mix-ip-tv.md) shows why changing to TV matters. I checked the local archive and screened primary work on HMM, matrix product and RBM conversions. No direct match for (1) emerged from the bounded search. Priority remains unresolved.
* [Lean](j20-mix-output.lean) checks one-sided weighted recursion, loss with a wrong branch and exponential suppression given a nonpositive starting score. For the last check apply it to $`G-\lVert G\rVert_1 V_*`$ on defective words. Pinned `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic, approximation and resource bounds are hand arguments.
* [Python](j20-mix-output.py) tests 516 exact guarded weight pairs, including the failure of unguarded extrapolation, 3,072 adaptive word comparisons with smoothed zeros, 3,084 dyadic estimates and 291 Bernstein evaluations. These are controls, with no claim of efficient parameter finding. Independent proof review remains open.

The open step for a general hidden Markov generator is to deal with a fresh unobserved state choice at each time. Treating all hidden choices as a single initial variable gives an exponentially growing number of hypotheses. The polynomial degrees and the finite map alphabets above rely on **fixed** $q$.
