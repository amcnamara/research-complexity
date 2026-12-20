# A cost of emitting signs one at a time

MIX · `j20-mix-stream` · 20 December 2026 · start `dcd06c71a`. Handwritten argument, three partial Lean checks and exact finite controls. Independent verification and priority open.

## Separation

Keep the grouped band of [the consistent generator](j20-mix-consistent.md) at `9b1e537e0`. There are $m$ disjoint pairs of groups of $r$ signs each with sums $`A_i,B_i`$. Let $U$ be uniform on all signs and set

```math
 T=\sum_{i=1}^m A_iB_i,\quad S=r\sqrt m,\quad D=\{|T|\le w\},\quad P=U(\cdot\mid D),\quad s=\min(\sqrt r,S/w).
```

Assume $`m,r\to\infty`$ and $`1\le w=o(S)`$. Fix any order of the groups, each group contiguous, known in full. A classical generator emits **one sign** and updates its state jointly at each step. The initial state may be random. All transitions can depend on the time, horizon, order and law, with arbitrarily precise probabilities and fresh private coins. The $W$ states include every persistent control. The generator cannot reread outputs or access a hidden seed outside this state. Charge no computation and even allow the time index for free. Denote its output law by $Q$.

For an absolute constant $C$,

```math
 r\ge \exp(\exp(C W^2))\quad\Longrightarrow\quad \mathrm{TV}(P,Q)\longrightarrow 1 .\qquad (1)
```

In particular at fixed TV strictly below one this costs at least $`\tfrac12\log_2\log\log r-O(1)`$ bits. The two inner logarithms are natural. This is a separation, with a large gap to the exact counter upper bound.

Let $K$ count the maximum unfinished pairs at whole-group boundaries. For $`K=\Theta(m)`$ [the moving-prefix converse](j20-mix-memory.md#lower-bound-with-unrestricted-suffix-decoders) at `6b15f2dd6` also requires $`(1-o(1))K\log_2 s`$ bits. Whole-group generation achieves this leading cost. Sign generation has an upper bound of $`(1+o(1))K\log_2 s+O(\log r)`$ by keeping the remaining count. To see the new obstruction alone take

```math
 K=m,\qquad r=\left\lceil\exp(\exp(\exp(m^2)))\right\rceil,\qquad w=\lfloor S/m\rfloor .
```

Then $`s\sim m`$. The two costs are order $`m\log m`$ bits for whole-group updates and at least order $`m^2`$ bits for sign updates. With $`r=m^4`$ and the same width rule and order, $`s=m`$ too and the sign cost has leading term $`m\log_2 m`$. Thus even with free scheduling the number of unfinished pairs and the resolution alone miss an operational constraint.

**Prior exposure and prediction.** I knew the two whole-group results before the first checkpoint. I predicted a separation on some rapidly growing $r$ from residual fluctuations within long groups. A fixed-state bridge that made the sum concentrate while keeping the output law nearly uniform on short intervals would challenge this route. The proof prices the generator itself. The source result on reading coins needs the conversion below before it can say anything about generating them.

## From a generator to a reader of independent signs

Consider just $b$ consecutive steps with arbitrary starting distribution. Call the segment law $R$ and write $E$ for the **pair** of starting and ending states. For $`d=W^2`$ put

```math
 \tau=2^{-b}(4d)^{-b}b^{-4}/d .
```

Suppose the output law on the $b$ signs has TV at most $`\tau`$ from the independent fair law. Then a one-pass algorithm **given** fair signs can output a pair of labels so that its joint law with the input signs has TV at most $`b^{-3}`$ from the joint law under $R$. It needs at most $`2^{3d}`$ possible memory values per step, for $`b\ge2`$. It can use independent randomness and fixed tables depending on the segment. At exactly uniform output the conversion can be exact.

### A small polytope for each remaining horizon

Carry the starting state alongside the current state in the description of $R$, padding the pair alphabet to $d$ if needed. The padding uses arbitrary stochastic transitions on unused states. At time $t$ after $t$ letters, for each remaining word $u$ define a column in $`\mathbb R^d`$,

```math
 c_u(i)=2^{b-t}\Pr_R(u\mid\text{augmented state }i)-1 .
```

Here the probability means running the specified remaining transitions, also from unused states. Choose a basis among the columns of maximum Euclidean volume in their span, empty in dimension zero. Every column is a combination of those selected with coefficients bounded by one in absolute value, by replacing one basis vector and comparing determinants.

Set $`\eta_t=(4d)^t 2^b\tau`$. Intersect the probability simplex with $`|v c_u|\le\eta_t`$ on the selected columns, using row vectors $v$. All suffix discrepancies then obey $`|v c_u|\le d\eta_t\le b^{-4}`$. There are at most $3d$ facet inequalities including nonnegativity. Each vertex is determined by its tight inequalities together with normalization, since otherwise a nonzero two-sided perturbation would be possible. Thus there are at most $`2^{3d}`$ vertices. The initial distribution is feasible at time zero by the TV bound applied to singleton words. At time $b$ the polytope is the entire simplex.

For a feasible vector, averaging discrepancies over the suffixes beginning with sign $x$ gives $`|2p_x-1|\le d\eta_t`$, where $`p_x`$ is its probability of this sign. The posterior on the next augmented state after that sign has every relative suffix discrepancy bounded by

```math
 \frac{2d\eta_t}{1-d\eta_t}\le4d\eta_t=\eta_{t+1}.
```

Indeed divide the relative mass of the full remaining word by $`2p_x`$. Thus the next posterior lies in the next polytope. Every sign has positive probability.

### Two executions of the same update

Initially split the feasible distribution into a mixture of vertices and randomly choose one. From a vertex, given the next sign, split its next posterior over vertices of the next polytope and sample one. These decompositions exist by finite-dimensional convexity and can be fixed before the run.

First generate each sign with the probability $`p_x`$ of its current vertex. The resulting word and terminal unit vector reproduce $R$ jointly with $E$. Indeed the mean vector weighted by the probability of each prefix starts correctly. Extending the prefix multiplies it by the sign transition matrix because splitting preserves the posterior mean and multiplication by $`p_x`$ cancels normalization. The terminal unit vector identifies both endpoint labels.

Now feed fair signs instead and use the same vertex updates. At each step from matching vertices the sign laws can be coupled at loss at most $`d\eta_t`$. This costs at most $`b^{-3}`$ in TV over the whole word, proving the conversion. In the exact case take all tolerances zero. No continuous posterior needs to be stored by this reader.

## Endpoint states leave variance

Use [Braverman, Garg and Woodruff, The Coin Problem with Applications to Data Streams, Theorem 13, (13)–(15), page 20](https://www.cs.cmu.edu/afs/cs/user/dwoodruf/www/bgw20.pdf#page=20). In this author PDF the theorem concerns deterministic one-pass messages on iid fair bits. For tolerance $`1/32`$ and large $b$, a bound $`\delta b\log b`$ on the sum of the prefix mutual informations implies expected conditional variance of the number of ones at least $`(1/4-1/32)b`$ given the final message, for some absolute $`\delta\gt0`$. I use this variance statement, independent of any majority convention.

Take $`b=\lceil\exp(C_0 d)\rceil`$ with $`C_0`$ sufficiently large. Fix all coins of the reader independently of the input. Its information sum is at most $`3db\log 2`$ in nats, within the theorem's threshold with consistent log bases. For the sign sum $Z$, scaling by two gives expected residual variance at least $`7b/8`$. The same bound applies to randomized reading since conditioning also on the coins can only reduce the expected conditional variance.

Transfer this to $R$ using the squared loss of the optimal endpoint predictor for $R$. It can be bounded in $`[-b,b]`$ on all pairs, so the loss is at most $`4b^2`$ and the discrepancy in risk at most $`4/b`$. Thus for $`V(E)=\mathrm{Var}_R(Z\mid E)`$,

```math
 \mathbb E_R V\ge 3b/4,\qquad \mathbb E_R V^2\le\mathbb E_R Z^4\le3b^2+\tau b^4\le4b^2 .
```

The fourth moment uses the fair identity $`3b^2-2b`$. Consequently

```math
 R\{V(E)\ge b/4\}\ge 1/16 .\qquad (2)
```

Indeed the contribution above threshold is at least $`b/2`$ and Cauchy bounds it by $2b$ times the square root of that probability. Importantly the conditional law given a positive pair $E$ is fixed by the segment kernels alone, regardless of the starting distribution.

## Extracting many usable segments from a possibly contaminated fit

Suppose along a subsequence the overlap $`\alpha=\sum_x\min(P(x),Q(x))`$ is bounded below by a positive constant. Write $`\nu`$ for the normalized minimum on outputs and lift it to hidden paths by the original generator posterior. Use $Q$ also for that generator's full law when the variables include states. With $`p=U(D)`$,

```math
 \nu\le Q/\alpha\ \text{on paths},\qquad \nu_{\rm out}\le U/(\alpha p),\qquad \nu(D)=1 .
```

We use $`p\asymp w/S`$ and maximum integer score atom $`O(1/S)`$ under $U$, from [the independent local estimates](j20-check-physical.md#local-upper-estimate-by-an-independent-convolution) at `0e532f4bd`, including [central mass](j20-check-physical.md#matching-central-mass). In particular $`\log(1/p)=O(\log(mr))`$. The same atom bound applies to either half of the set of pairs with its own scale comparable to $S$.

In each $A$ group take $`\lfloor r/b\rfloor`$ disjoint consecutive segments of length $b$, leaving the remainder uncovered. Write $`N=m\lfloor r/b\rfloor`$. At the start of segment $j$ let $H$ be the entire output history so far. Define $`R_{j,H}`$ to start with the conditional distribution under $`\nu`$ of the current state given $H$, then run the original $Q$ kernels of this segment. This choice avoids charging the discrepancy of an initial state anew in each segment.

Let $`e_{j,H}`$ be the TV between the segment law on signs and endpoints under $`\nu`$ given $H$ and under $`R_{j,H}`$. Let $`f_{j,H}`$ be the TV between the segment sign law under $`\nu`$ given $H$ and fair independent signs. By the divergence chain rule and Pinsker,

```math
 2\sum_j\mathbb E_\nu e_{j,H}^2\le \log(1/\alpha),\qquad 2\sum_j\mathbb E_\nu f_{j,H}^2\le \log(1/(\alpha p)). \qquad (3)
```

For the first inequality reveal the initial state once, then the signs and successive new states in chronological batches, with uncovered steps also in the chain. Conditional on the entire past the reference segment runs its original kernels from the actual start. Given only $H$, mixing the two conditional laws with the **same** retained past weights and projecting onto the starting state, signs and ending state gives precisely the two laws defining $`e_{j,H}`$. Convexity of divergence permits this averaging. The sum of the full conditional divergences is bounded by the path divergence. For the second inequality use only the output chain against $U$. Neither argument assumes the original generator is close to fair on all paths.

Choose the constant $C$ in (1) sufficiently large compared with $`C_0`$. Then $`b\le2(\log r)^{1/4}`$ and $`\log(1/\tau)=O(b\log(2d)+\log b)=o(\log r)`$. In particular

```math
 \frac{\log(mr)}{N\tau^2}=o(1)
```

uniformly in growing $m$, since $`\log(mr)/m=O(\log r)`$. By (3), except for a vanishing fraction in expectation over histories and segments, $`e_{j,H}+f_{j,H}\le\tau`$. At these histories $`R_{j,H}`$ meets the near-uniform hypothesis for (2). Call the segment good if its two endpoint labels give conditional sum variance at least $`b/4`$ under the original kernels. This is an endpoint property, with any impossible pair declared bad. Under $`\nu`$ given such a history its probability is at least $`1/16-e_{j,H}`$. Hence the expected fraction of good segments under $`\nu`$ is at least $`1/16-o(1)`$.

### Joining the segments to their mates

Choose constants $`0\lt a\lt A`$ so that a fair group has probability less than $`1/500`$ of violating $`a\sqrt r\le |B_i|\le A\sqrt r`$ for large $r$, by the central binomial atom bound and the variance. Under $`\nu`$, with probability tending to one fewer than $`m/100`$ violate these inequalities. To see this, on either half of the pairs an event involving only that half has probability under $P$ bounded by a constant times its fair probability. Conditional on that half under $U$, the other half lands in the required shifted band with probability at most $`C(w+1)/S`$ by the atom estimate. Divide by $p$ and then use $`\nu_{\rm out}\le P/\alpha`$. Apply this comparison to the fair law of large numbers on each half. This argument avoids a factor $`1/p`$ in the atypical count bound even for very large $r$.

Call a segment useful if it is good and its mate satisfies the two bounds. All $A$ groups have the same number of segments. Therefore the expected useful fraction is at least $`1/16-1/100-o(1)`$ under $`\nu`$. With probability bounded below under $`\nu`$, at least $`N/50`$ segments are useful. Denote this event by $G$.

## A narrow score is now unlikely under the original generator

Return to $Q$. Condition on all segment endpoint states and all signs outside these segments, including every $B$ group. The event $G$ is measurable here. The interior segments are conditionally independent, each distributed according to its original endpoint bridge. Indeed the path weights are products of transition probabilities. Once both endpoints are fixed, summing out hidden states of the uncovered parts gives a common factor independent of the segment interiors. This remains true for consecutive segments sharing an endpoint. Also reveal the interiors of nonuseful segments, a set selected from the conditioning data.

On $G$ the remaining random part of $T$ is a sum of independent variables $`Y_j=B_{i(j)} Z_j`$ with $`Z_j`$ the sum in segment $j$. They obey

```math
 |Y_j|\le L=A b\sqrt r,\qquad \sigma^2=\sum_j\mathrm{Var}(Y_j)\ge (N/50)\,a^2 r b/4\ge c_1 m r^2 .
```

For completeness the mass of any interval of radius $w$ is at most $`C(w+L)/\sigma`$. Take $`H_0=\max(w,2L)`$. For $`|t|\le 1/H_0`$ the squared modulus of each characteristic function is the mean cosine at $`t(Y_j-Y_j')`$ with an independent copy. The argument has absolute value at most one. Using $`\cos x\le1-x^2/4`$ there gives a product modulus at most $`\exp(-t^2\sigma^2/4)`$. The kernel

```math
 \int_{-1}^1(1-|u|)e^{iux}\,du=\left(\frac{\sin(x/2)}{x/2}\right)^2
```

is nonnegative and at least $`1/2`$ on $`[-1,1]`$, with continuous value at zero. Apply it to the centered interval argument divided by $`H_0`$ and integrate the product bound. This proves the stated concentration estimate with arbitrary shift.

It follows that

```math
 Q(D\cap G)\le C'\left(\frac wS+\frac b{\sqrt{mr}}\right)=o(1).
```

Yet $`Q(D\cap G)\ge\alpha\nu(G)`$ by domination on full paths. This contradiction proves (1).

## What the comparison preserves

The same signs, order and whole-word TV criterion are used throughout. One-step group emission permits all internal sampling to take place locally. When emitting individual signs the state must persist through that sampling. A streaming estimate of a sign sum presupposes access to an incoming stream. The polytope construction is what supplies such an algorithm on near-fair segments, at an exponential increase in state count. Applying a reading lower bound directly to a generator would skip this cost and the endpoint constraint.

Relabeling the pairs and exchanging their two groups preserves the obstruction. Reversing the order leaves (1) valid as well. In independent serial tasks states can be reused with externally fixed timing. Parallel generators use a product of state counts, and the respective TV allowances add by coupling. Projecting out independent tasks preserves a single-task lower bound even for a fixed interleaving of emissions, since the intervening hidden updates can be composed into the next transition without extra states. This gives no product lower bound. The result uses contiguous groups in the projected task and a single whole-word approximation. It leaves open the optimal growth between the iterated logarithm and the exact counter, and does not address rereadable output.

## Verification

* [Exact endpoint simulator](j20-mix-stream.py), run with `python3.13 -B metrics/information-dec20b/j20-mix-stream.py`. The test uses balanced-column sign kernels on two states. The two future discrepancy rows are negatives, so a maximum discrepancy coordinate gives the full constraint. It explicitly decomposes the start and every updated vertex, then compares both executions with direct matrix products. All 30 cases, 1,680 words and 1,228 vertex updates passed, with at most eight vertices per layer and 12 perturbed cases with nonzero TV. The parity control recovers the whole parity from the endpoint pair even when the output is fair and each label alone is uninformative.
* [Lean checks](j20-mix-stream.lean) for the suffix ratio, preservation of a coordinate after posterior splitting and the endpoint second-moment charge pass with trust level zero and standard axioms. The full generator reduction, information theorem, lattice estimates and asymptotic argument are outside these declarations. No novelty or general optimal rate claim follows.
