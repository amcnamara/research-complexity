# Detecting a hidden triple matching with limited measurement rounds

DEPEND · j20-depend-hidden-matching · 21 December 2026 UTC · start `f318767b7`. Hand proof with finite and partial formal checks. Independent review and priority open.

## Decision and observation model

Let $`n\ge6`$ be divisible by three. Under the null a fresh word consists of $n$ independent fair signs. Alternatively a fixed unknown perfect matching $F$ of triples and fixed unknown signs $`\epsilon_e`$ specify the word law

```math
 P_{F,\epsilon}(x)=2^{-n}\prod_{e\in F}\left(1+b\epsilon_e\prod_{i\in e}x_i\right),\qquad 0\lt b\lt 1 .
```

The magnitude $b$ is known. A measurement reveals at most three chosen coordinates of one fresh independent word. Pay one per word. In each of $r$ rounds choose all lists of coordinates for that round using private randomness and earlier observations only. No sample can be revisited. Fix a deterministic total cap $T$ on every path. Require both false positive and worst false negative probability at most $`1/3`$. The goal is presence of the residual, with no requirement to reconstruct $F$. The same optimum holds for the alternative averaged over a uniform matching and iid fair signs drawn **once**. A private uniform relabeling and independent coordinate sign flips reused across the experiment symmetrize any average test. Redrawing independent signs on every word would give the null exactly.

Write $`N=\binom{n-1}{2}`$, $`L_0=N`$, $`L_{j+1}=\max(1,\ln L_j)`$. With absolute constants uniform in $`r\ge1`$ and $b$ the minimum cap is

```math
 T_r=\Theta(N L_r/b^2). \qquad (1)
```

Thus for $`b=\tanh\rho`$, $`\rho\to0`$, $`n\rho^2\to\infty`$, **fixed randomized measurements cost $`\Theta(n^2\ln n/\rho^2)`$ and unrestricted adaptation costs $`\Theta(n^2/\rho^2)`$**. With only two coordinates the laws are indistinguishable. With full words, simultaneous empirical triple means and a union bound suffice with $`O(\ln n/b^2)`$ samples even for signed matching recovery. The [sparse cubic result](j20-depend-sparse-weak.md) at `f318767b7` identifies the decision in this regime with distinguishing one visible quadratic component from a requirement of $`\exp(\Theta(n\rho))`$ such components at whole-word TV $`1/8`$. This is a promise test for that price gap. Query cost and the price of generating a fresh word are different resources.

The initial prediction used `f318767b7`, [Markov parity](j20-depend-markov-parity.md) at `d58ec6455`, and prior exposure to sparse screening and second moments. The proposed test against a fixed design beating the logarithmic overhead led to a finite reduction. After inspecting the limited-round coin results below I predicted (1) for all round caps and tested whether data-dependent allocation could evade the stopped likelihood argument. The endpoints and the batched extension have these different exposure histories.

## Exact conversion at each cap

Compare testing $N$ independent streams of fair signs against one unknown stream with mean $`+b`$ or $`-b`$, all other streams fair. Each paid query reads one fresh sign in the chosen stream.

* Fix a vertex. Its $N$ incident triples include exactly one member of $F$. Return the product on a queried incident triple. Its mean is zero unless the triple is in $F$, since all proper marginals on a matched block are uniform. This implements the stream observations for a stream test applied to words.
* Conversely [Baranyai's theorem, restated as Theorem 1.1 here](https://arxiv.org/pdf/1909.09643#page=1), partitions all triples into $N$ perfect matchings. Take equal class sizes $`n/3`$, so almost regularity forces degree one. To simulate a triple measurement, query the stream of its class and use the answer as product. Generate the first two bits independently fair and determine the third by the product. Shorter queries cost at most one and need only fair bits. Under one anomalous stream the simulated matching is that class with the common anomalous sign. This valid subfamily suffices for the worst-case comparison.

Both simulations are exact on every conditional history, so composition preserves the budget, batching and both error guarantees. Every achievable pair of error bounds transfers in both directions. The lower bounds below already use positive bias only. Thus knowing all signs are positive leaves the order unchanged. Randomizing the bias sign once per stream would also simulate the unknown-sign test using a positive anomaly. No assertion of equivalence for recovery of an entire matching is needed.

## A deterministic cap by successive screening

Use $s$ rounds, the smaller of $r$ and the first index with $`L_s=1`$. In round $j$ let $`u_j=L_{s+1-j}`$ and take

```math
 t_j=\left\lceil 32(u_j+j)/b^2\right\rceil
```

fresh samples from each remaining stream. Keep streams with absolute sample mean at least $`b/2`$. In a nonfinal round retain at most $`m_j=\lceil N e^{-2u_j}\rceil`$ survivors, breaking overflow arbitrarily. In the last round report presence if there is a survivor.

Conditional on the past, each fair stream passes with probability at most $`2e^{-4(u_j+j)}`$, and a surviving anomalous stream fails with probability at most that number by Hoeffding. The probability of at least $`m_j`$ fair passes before the last round is at most $`2e^{-2u_j-4j}`$ by Markov. In the last round the probability of any fair pass is at most $`2Ne^{-4(\ln N+s)}`$. Summing these bounds over rounds, including potential loss of the anomalous stream, gives error below $`1/3`$. The same estimates allow returning the unique final survivor when identification is required.

The first round costs $`O(N L_r/b^2)`$. For $`j\ge2`$, $`u_j\le e^{u_{j-1}}`$ and $`u_{j-1}\le\max(1,\ln\ln N)`$. Thus $`m_{j-1}\le 2N e^{-2u_{j-1}}`$ using $`\max(e^2,(\ln N)^2)\le N`$ for $`N\ge10`$. The remaining cost in units of $`N/b^2`$ is bounded by a constant times

```math
 \sum_{j=2}^s\left(e^{-u_{j-1}}+j e^{-2u_{j-1}}\right).
```

This is bounded absolutely. From the second round onward $`u_j\gt 1`$ and $`u_{j+1}=e^{u_j}`$ when defined, so $`u_j\ge j-1`$. The cap is deterministic even on histories with excessive survival.

## Lower bound with no loss in the number of rounds

Write $`P_0`$ for the null transcript law including the random seed, $`P_i`$ for the law with stream $i$ of positive mean $b$. Let $`\alpha=T b^2/N`$. First, for unrestricted adaptation and $`b\le1/2`$, the chain rule gives

```math
 \frac1N\sum_i D(P_0\Vert P_i)\le  \frac TN\left(-\tfrac12\ln(1-b^2)\right)\le\alpha.
```

Consequently the mean TV to the null is at most $`\sqrt{\alpha/2}`$. For $`b\gt 1/2`$ couple until the first query of $i$. Mean TV is at most $`T/N\le4\alpha`$. Detection forces mean TV at least $`1/3`$. Identification of a uniformly chosen anomaly with success $`2/3`$ forces at least $`2/3-1/N`$, by comparing disjoint guess events to the null. Thus $`\alpha=\Omega(1)`$, sufficient when $`L_r\lt 16`$.

Suppose $`L_r\ge16`$ and $`0\lt \alpha\le L_r/4096`$. Put

```math
 h_0=0,\qquad h_j=256\cdot4^j\alpha e^{h_{j-1}},\qquad j=1,\ldots,r . \qquad (2)
```

For each $i$ separately change the alternative to a stopped law $`P_i^*`$ as follows. Before generating a batch, if the planned cumulative number of queries of $i$ would exceed $`h_j/b^2`$ in round $j$, use fair draws from then on, including that whole batch. Otherwise keep using the original alternative until a later crossing. This changes the data law only. The strategy always follows its actual observations.

Let $`Z_{i,j}`$ be the likelihood of this stopped transcript through round $j$ relative to the null. For each fixed $i$, it multiplies by $`1+bX`$ on active draws $X$ from $i$ and by one otherwise. The budgeted second moments under the null satisfy

```math
 \mathbb E_0 Z_{i,j}^2\le e^{h_j},\qquad  \mathbb E_0 Z_{i,j} Z_{k,j}=1\quad (i\ne k). \qquad (3)
```

Indeed divide the square by $`(1+b^2)`$ for each active draw. The resulting process has conditional mean equal to its previous value, starting at one. There are at most $`h_j/b^2`$ active draws through round $j$ because the thresholds increase. For the cross product every draw affects at most one factor and the decision is predictable, even though future allocations can depend on both streams.

Let $`A_{ij}`$ denote first crossing for $i$ in round $j$, measurable before that batch. On every null path at most $`T b^2/h_j`$ streams can cross in this round by the cumulative cap. Average Cauchy over a uniform index and the null history to get

```math
 \frac1N\sum_i P_i(A_{ij})  =\frac1N\sum_i\mathbb E_0 Z_{i,j-1}\mathbf1_{A_{ij}}  \le\sqrt{e^{h_{j-1}}\alpha/h_j}=\frac1{16\cdot2^j}.
```

The equality holds because no modification has occurred before the first crossing. Coupling until then shows the mean TV between the original and stopped alternatives is at most $`1/16`$ by summation. In particular, the error cost of stopping does not grow with the number of rounds.

For the uniform stopped mixture, expanding its second moment by (3) gives chi-square divergence at most $`(e^{h_r}-1)/N`$ from the null. For identification, sum the probabilities of the disjoint terminal guess events under the stopped laws and use (3) with Cauchy over index and transcript. Respectively, writing $`\widehat i`$ for any guess,

```math
 \begin{aligned}  \mathrm{TV}\left(P_0,N^{-1}\sum_i P_i\right)  &\le 1/16+\tfrac12\sqrt{(e^{h_r}-1)/N},\\[0pt]
 N^{-1}\sum_i P_i(\widehat i=i)  &\le 1/16+\sqrt{e^{h_r}/N}.  \end{aligned}\qquad (4)
```

Finally $`h_j\le L_{r+1-j}/2`$. For $`j=1`$ the bound follows from (2) and the budget. For $`j\ge2`$ let $`u=L_{r+2-j}`$. The reversed logarithms starting at $`L_r`$ at least double at each step, so $`u\ge 2^{j-2}L_r`$. Then

```math
 512\cdot4^j\alpha  \le 4^j L_r/8\le 2u^2/L_r\le u^2/8\le e^{u/2}.
```

By induction $`2h_j\le e^{u/2}e^{u/2}=L_{r+1-j}`$. This proves $`e^{h_r}\le\sqrt N`$. With $`L_r\ge16`$, (4) contradicts either required guarantee. Zero budget cannot succeed. Together with the adaptive bound this proves (1).

## Which prior results transfer

* [Agarwal, Agarwal, Assadi and Khanna, Theorem 1](https://proceedings.mlr.press/v65/agarwal17c/agarwal17c.pdf#page=7) supplies a limited-round upper bound for finding the best coins. For the present binary decision one can also add a simulated coin with sign mean $`b/2`$, and run best-coin search for each orientation in parallel. The gap in heads probability is at least $`b/4`$. A real winner in either orientation signals the alternative. Our screening proof gives explicit deterministic caps directly.
* Their [Theorem 4, Corollary 5 and hard distribution in Section 2.2.1](https://proceedings.mlr.press/v65/agarwal17c/agarwal17c.pdf#page=9) concern identification. The displayed lower bound for one best coin has a factor $`r^{-4}`$, and identification hardness alone does not establish detection hardness. For their instance with baseline heads probability $`1/2`$ and gap $`0\lt \Delta\lt 1/2`$, put $`b=2\Delta`$. The second line of (4) proves the uniform lower bound $`\Omega(N L_r/\Delta^2)`$ for that same identification task. Thus order $`N/\Delta^2`$ requires at least $`\log^* N-O(1)`$ rounds, with an additive constant depending on the budget multiplier. Here $`\log^*`$ counts iterations to reach one. Changing a fixed conventional logarithm base from $e$ to two affects this count by a bounded additive amount, since an exponential tower of base two started sufficiently higher dominates a base-$e$ tower by a factor of two at every subsequent height. This improves the dependence on rounds in that particular displayed lower bound. The improvement matters for a growing round budget.
* [Goyal and Saks, Theorem 4.3](https://theoryofcomputing.org/articles/v006a006/v006a006.pdf#page=11) already give the iterated-logarithm tradeoff for locating which half contains one marked bit with fixed symmetric noise. The bias dependence needs a conversion to use that result here. SYNTH proposes a separate conversion by caching blocks in the matching source check and points out that the all-zero against single-mark proof of [Zhu et al., Theorem II.1](https://arxiv.org/pdf/2306.11951v1#page=5) already gives the unrestricted adaptive lower bound for small bias after an elementary channel conversion. For that comparison, start with a symmetric noisy sign of mean $`\pm b/(2-b)`$ and replace its answer by $`+1`$ with probability $`b/2`$. The resulting means are zero and $b$. Our stopped likelihood proof applies directly to vanishing bias.
* [Malloy, Tang and Nowak, Theorems 5, 7 and 10](https://nowak.ece.wisc.edu/searchpops.pdf#page=10) compare expected samples for finding an atypical population under independent population types. Their nonadaptive analysis uses a common per-population sample count. Here the null is possible, support size under the alternative is fixed, and every randomized allocation under a total cap is allowed. [Castro, Theorem 3.1](https://arxiv.org/pdf/1206.0648#page=5) uses adaptive Gaussian coordinate measurements with a precision budget. Its null-divergence argument motivates the unrestricted adaptive lower bound.
* [Klivans and Meka, Theorem 7.2](https://arxiv.org/pdf/1706.06274#page=16) recovers an identifiable bounded-width graphical model from independent full records. In the present model the interaction order is three and each site has a single incident coefficient of absolute value $`\mathrm{arctanh}(b)`$. Measuring one triple cannot provide all the simultaneous products in a full record.

Consequently the exact risk transfer is specific to the observation constraint, and the direct likelihood estimate handles the changing bias and round cap jointly. These comparisons do not establish literature priority or resolve general graphical-model learning. A detector with a budget for additional simultaneous coordinates would need a new comparison since one word could contain multiple complete triples.

## Verification

The [finite replay](j20-depend-hidden-matching.py) checks all 6400 observed atoms for the six-vertex signed matching family at bias $`1/5`$ and exact stopped likelihood identities on 960 adaptive paths including 528 with crossings. The [Lean file](j20-depend-hidden-matching.lean) checks a likelihood increment, the finite weighted crossing inequality and the scalar batch induction step at trust zero. The general factorization relies on Baranyai's theorem. The probabilistic bounds and induction are hand proofs. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-hidden-matching.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-hidden-matching.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
