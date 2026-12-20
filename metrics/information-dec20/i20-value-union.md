# One message serving alternative reusable reports

**VALUE · i20-value-union · 20 December 2026.** Seat 3, starting at `0243c9437`. With a fixed finite menu of reports and unlimited independent shared randomness, a lottery over jointly served subsets gives the exact fixed-length rate for asymptotic marginal tolerances. The lottery may need to depend on input frequencies. Requiring each error bound literally at every sufficiently large length can cost strictly more, even with every advance event free.

## Menu and criterion

Alice sees the full state word $`x^n`$. Bob has $`Y^n`$ from the product of the corresponding rows of $A$. Alice sends one fixed-length message before learning which of $m$ reports will be wanted. The parties have private coins and an unlimited uniform seed independent of state and observation. For each choice $j$ Bob has a decoder for a report word $`Z_j^n`$ intended to have law $`\bigotimes_i B_{j,x_i}`$. Each chosen report supports arbitrary later questions about that same draw. Alphabets and the positive menu size $m$ are fixed and finite.

Score each choice separately by TV after averaging observations and coins, maximized over input words. There is no requirement on a joint distribution across choices or with the observation. Write $`\beta_j=1-\epsilon_j`$ for the desired overlap floor, where $`0\le\epsilon_j\le1`$. First require the limsup of the error for choice $j$ to be at most $`\epsilon_j`$, allowing $`nR+o(n)`$ message bits at rate $R$. Logs are base two.

For a subset $S$ let $F$ be a vector of functions $`f_j:\mathcal Y\to\mathcal Z_j`$ for $`j\in S`$. Choose a single law $`P_x(f)`$ at each state, independently of $Y$ given $X$, satisfying

```math
\sum_{y,f}A_x(y)P_x(f)\mathbf1_{\{f_j(y)=z\}}=B_{j,x}(z)\qquad (x,z,\ j\in S).
```

For prior $`\pi`$ set

```math
C_\pi(S)=\min_{P\ {\rm feasible}} I(X;F\mid Y),\qquad C_\pi(\varnothing)=0.
```

Random constant maps always suffice for feasibility. This is a fixed compact set, and continuity of entropy gives continuity of the minimum in the prior. Replacing maps by an auxiliary drawn at Alice and a stochastic decoder for the vector gives the same minimum. Sample the map's values at all possible observations conditionally on the auxiliary and apply data processing. A joint decoder is legitimate because given the same message, seed and observation we can evaluate all alternatives with private coins. We never assume that independently drawn reports have a specified joint law.

Call a family $`\mathcal H`$ of subsets a cover if a probability law supported on it satisfies $`\Pr(j\in S)\ge\beta_j`$ for each $j$. Then the answer is

```math
\boxed{R_*=\max_{\pi}\ \min_{\mathcal H\ {\rm cover}}\ \max_{S\in\mathcal H} C_\pi(S).} \qquad (1)
```

Thus at each prior, keep the subsets costing at most a proposed rate and check whether a distribution on them meets all inclusion probabilities. One distribution need not work for all priors. There are finitely many families, so the maximum in (1) exists.

With a constant observation, $`C_\pi(S)`$ is exactly [Kolchinsky, 2022, equations (28) and (31), Appendix G](https://artemyk.github.io/assets/pdf/papers/Kolchinsky_2022_Novel_Approach_to_the_PID.pdf#page=14), Blackwell union information for the selected reports under a fixed prior. Indeed the maps are just a coupling of report values given the state, with the required individual laws. Any experiment dominating those reports can generate such a vector by separate postprocessing, and any such vector dominates each report by projection. With side data the encoder law still cannot depend on $Y$. The conditional cost here retains that restriction.

## Constructing one message

Given input type $`\pi`$, Alice chooses a cover and a lottery in (1). Send the type and drawn subset in a header of $`O(\log(n+1))`$ bits since the menu is fixed. Fix minimizing kernels by prior and subset as part of the code. In the ideal procedure Alice draws independent maps from these rows, and Bob applies them at each observation. For every served report this gives its entire product target at each input, regardless of the other reports.

Here is the uniform coding argument to transmit those maps with high probability. Use the [one-way exponential race](i20-coins-conversion.md#sufficiency) on whole map words with target $`\prod_i P_{x_i}`$ and proposal $`\prod_i P_{F\mid Y_i}`$ under the type prior. Alice minimizes independent mean-one exponential clocks indexed by map word and label divided by target probability. Bob minimizes within the transmitted label divided by proposal probability, skipping zeros. The winning word has the ideal law. With $N$ labels, conditional on the winner and observation the disagreement probability is bounded by the target-to-proposal likelihood ratio divided by $N$. This follows from the independent residual clocks and the winning ratio of mean $`1/N`$.

The log likelihood ratio is a sum of independent variables with mean sum $`n C_\pi(S)`$. Its variance is $`O(n)`$ uniformly over types and selected kernels. Average the second moments over positions, which equals averaging under the type prior. Each log probability then uses its own conditional distribution on a fixed finite alphabet. For any distribution on $k$ values the second log moment is bounded by $`k\max_{0\le t\le1}t\log^2 t`$, using zero at zero. Bound the square of a difference by twice the sum of the squares. With $`\lceil nR_*+2n^{3/4}\rceil`$ payload bits, Chebyshev at slack $`n^{3/4}`$ and the race bound give vanishing disagreement. The zero-cost empty set can use any fallback. Finite deterministic strategy mixtures at fixed lengths allow dyadic approximation of clocks and lotteries with arbitrarily small additional error.

Unserved alternatives may return any words. Coupling to an ideal word on each served branch gives worst-row error at most $`1-\beta_j+o(1)`$. This proves achievability and gives literal eventual tolerances whenever the inclusion floors can all be increased by a common positive amount at the same rate.

## Why simultaneous service is necessary

Fix a prior $`\pi`$ and feed the protocol independent inputs of that law. Sample all alternative outputs using the one message $M$, observation word and shared seed $D$. Write $`O_{j,x^n}`$ for the actual marginal report law at the input. Attach a flag for each $j$ with conditional probability

```math
\min\left\{1,\frac{\prod_i B_{j,x_i}(z_i)}{O_{j,x^n}(z^n)}\right\}
```

when the sampled report is $`z^n`$ on a positive cell. The flags may use independent extra coins given the record. These are bookkeeping devices requiring the state, analogous to the hidden component in [the earlier comparison](i20-value-conversion.md#the-price-of-a-hidden-component). They are not observable protocol successes. Each probability averaged at a given input equals its row overlap. Let $W$ be the set of flagged choices.

For every nonempty $S$ with $`\alpha=\Pr(W=S)\gt0`$ let $Q$ denote the record law conditioned on this event, keeping the reports in $S$ as the vector $`Z^n`$. With $`P_{XY}(x,y)=\pi(x)A_x(y)`$, $`P_{j}(x,z)=\pi(x)B_{j,x}(z)`$ and $`P_0`$ the original unconditioned record law, we have simultaneously

```math
D_{\rm KL}(Q\Vert P_0)\le n\kappa,\qquad D_{\rm KL}(Q_{X^n Z_j^n}\Vert P_j^{\otimes n})\le n\kappa\quad(j\in S),\qquad n\kappa=-\log\alpha. \qquad (2)
```

The original record omits the added flags. The first bound follows by domination on restriction. For each served marginal the event is contained in that individual flag, so its unnormalized input-report law is bounded by the corresponding target. There is no product restriction across $j$ in (2).

**A single restriction suffices.** We give the needed version of the [one-way strong converse](i20-coins-strong-general.md) at `6fd1be078`, using [Tyagi and Watanabe, v2, Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=12). The latter treats excess distortion. Here separate marginal divergences replace the distortion condition. Write $`J=(D,M)`$, let $i$ be an independent uniform coordinate under $Q$, and take $q$ to be the law of $`X_i,Y_i,U=(i,J,X_{\lt i},Y_{\gt i}),Z_i`$. Suppress the letter indices. For a message of $b$ bits we claim

```math
\begin{aligned}
D_{\rm KL}(q_{XY}\Vert P_{XY})+I_q(Y;U\mid X)+I_q(X;Z\mid U,Y)&\le\kappa,\\[0pt]
D_{\rm KL}(q_{XZ_j}\Vert P_j)&\le\kappa\quad (j\in S),\\[0pt]
I_q(X;U\mid Y)&\le b/n+\kappa.
\end{aligned} \qquad (3)
```

The marginal bounds follow by entropy subadditivity and concavity. For the first line use the chain rule on (2), retaining the source divergence $`D_0=D_{\rm KL}(Q_{X^nY^n}\Vert P_{XY}^{\otimes n})`$ and the two conditional information costs $`I_Q(Y^n;J\mid X^n)`$ and $`I_Q(X^n;Z^n\mid J,Y^n)`$. These costs arise because the original message and seed use only the input, and the output uses only the observation and that record. With $`\ell=\mathbb E_q[-\log P_{XY}(X,Y)]`$ their sum including $`D_0`$ expands under $Q$ to

```math
n\ell-H(X^n)+H(X^n\mid J)-H(Y^n\mid J)-H(X^n\mid J,Y^n,Z^n).
```

Replacing observations by inputs in coordinate order gives the middle difference $`n[H_q(X\mid U)-H_q(Y\mid U)]`$. Bound the two subtracted entropies above by $`nH_q(X)`$ and $`nH_q(X\mid U,Y,Z)`$ respectively, dropping earlier observations and other report sites in the latter chain expansion. The lower bound on the expression is exactly $n$ times the first line of (3).

For the last line,

```math
nI_q(X;U\mid Y)\le nH_q(X\mid Y)-H_Q(X^n\mid Y^n,J)\le D_0+I_Q(X^n;D\mid Y^n)+b.
```

Indeed the excess of $`nH_q(X\mid Y)`$ over the block conditional entropy without $J$ is at most $`D_0`$ by comparison with the original product input posterior. The source divergence and seed dependence together cost at most $`n\kappa`$ by (2) since the seed was independent before restriction. Thus (3) holds without assuming independence after selection.

If the pattern has probability bounded below along a subsequence, then $`\kappa\to0`$. Replace $q$ by $`P_{XY} q_{U\mid X}q_{Z\mid UY}`$ with arbitrary completions on null cells. The first line of (3) is its divergence from $q$ in the direction with $q$ first. Hence TV tends to zero. The conditional information in the last line changes by $`o(1)`$ even for growing $U$ since it is a difference of conditional entropies of the fixed alphabet $X$. To see this decompose both laws into their common part and residuals with a bit marking the part. The conditional entropy change is bounded by the binary entropy of TV plus TV times $`\log|\mathcal X|`$.

On this replacement law sample the entire response map given $U$ and keep it as the auxiliary. Its information cost cannot increase. By (3) its individual output rows tend to their targets on every positive-prior state. At zero-prior states insert random constant maps giving all target rows. Compactness on this fixed map alphabet gives a limiting feasible kernel and $`C_\pi(S)\le R`$ for a rate upper bound $R$. The same reasoning works for any subexponentially likely pattern.

Finally take a convergent subsequence of the distributions of $W$ under this prior. Each inclusion probability in the limit is at least $`\beta_j`$, since the row guarantees hold before sampling the input. Every positive-probability subset has cost at most $R$, including the empty set. The support is therefore a cover. This holds for every prior and proves the converse to (1).

## Input frequencies can change the optimal lottery

With no observation, let the six states be the nonconstant binary triples. The three deterministic reports are their three bits. Require overlap $`1/2`$ for each report. For deterministic reports the cost at a prior is the joint entropy of the selected bits. Every cover must include some pair or larger set since expected cardinality is at least $`3/2`$. Conversely the cheapest pair and the remaining singleton with probability one half each suffice, the singleton costing at most one bit. At the uniform prior each pair has probabilities $`(1,2,2,1)/6`$ and entropy $`1+h_2(1/3)`$, with $`h_2`$ binary entropy. At any prior some pair agrees with probability at most $`1/3`$ since exactly one pair agrees per state. Record the agreement bit and one more bit to bound that pair entropy by $`1+h_2(1/3)`$. Therefore

```math
\max_\pi\min_{\mathcal H\ {\rm cover}}\max_{S\in\mathcal H} C_\pi(S)=1+h_2(1/3)\lt 2=\min_{\mathcal H\ {\rm cover}}\max_{S\in\mathcal H}\max_\pi C_\pi(S).
```

Indeed each particular pair projects onto all four assignments. A fixed family required to serve every subset in its support uniformly over inputs must pay two bits. With type-dependent choices even the exact one-half floors hold by sending the selected output sequence's index within its conditional menu of projected words of that type, of cardinality at most two to the power of length times projected entropy. The header identifies the input type and selected subset.

## Exact finite tolerances are a different condition

Here are two controls with the same calculation. A state consists of two symbols. The sensor reveals both with probability one half or erases both. The mask is independent across sites.

- For two binary symbols, each report is one of them, deterministically. Put $d=1$.
- For two ternary symbols, each report is uniform on letters different from the corresponding symbol. Put $`d=\log(3/2)`$. For each report separately every advance word event is free. A singleton is answered yes on a reveal of a different symbol at that position. Use complements and constants, then [lift one coordinate at a time](i20-value-conversion.md#which-questions-cost-nothing).

Under uniform independent state symbols the subset costs for one and two choices are respectively $`d/2`$ and $d$. Indeed, at a blank the state of each selected component must be compatible with its response. Given the map, each selected binary symbol has only one possibility and each selected ternary symbol at most two. Thus the conditional entropy drops by at least $d$ per component at a blank. Reveals determine both symbols. Conversely draw the selected target letters independently given the input and use constant response maps. The conditional cost at blanks is at most $d$ per component under every prior by the output alphabet and conditional entropies. Hence for two equal overlap floors $`\beta`$ the rate in (1) is zero at zero, $`d/2`$ for $`0\lt\beta\le1/2`$, and $d$ above one half. Positive joint probability is forced exactly above that breakpoint.

Now demand **literal** TV at most $`1/2`$ for each report at each sufficiently large length. Even rates through $`11d/20`$ are excluded in both examples. Use the uniform independent source. Call a binary report valid when correct, and a ternary one valid when every letter avoids its corresponding symbol. Overlap with the target is at most validity probability, so the two probabilities must sum to at least one.

Write $`K\sim\mathrm{Binom}(n,1/2)`$ for the common blank count and $M$ for the number of messages. Given the observation and seed, evaluate the two decoders jointly. Before learning the message the missing symbols are independent uniform. Dropping the message probabilities, each report is valid with probability at most $`M2^{-dK}`$, and both together with probability at most $`M2^{-2dK}`$. For randomized decoders condition on the private output coins in this calculation. Thus the conditional sum of validity probabilities is at most

```math
\min\{2,\,2M2^{-dK},\,1+M2^{-2dK}\}. \qquad (4)
```

For $`\log M\le11dn/20+o(n)`$, on $`K\ge3n/5`$ this is less than one half eventually. On $`K\ge7n/20`$ the positive excess over one is always bounded by $`2^{-3dn/20+o(n)}`$. Consequently the unconditional sum minus one is bounded above by

```math
\Pr(K\lt7n/20)+2^{-3dn/20+o(n)}-\tfrac12\Pr(K=\lceil3n/5\rceil).
```

For binary divergence to a fair coin, $`D_2(7/20\Vert1/2)\gt1/20`$ while $`D_2(3/5\Vert1/2)\lt1/25`$. The lower-tail Chernoff bound and the single-type binomial lower bound up to a factor $`n+1`$ make this expression negative for all sufficiently large $n$, since $`d\gt1/2`$. This proves a strict boundary gap. It does not determine the exact eventual-cutoff rate. Serving both with vanishing errors gives an upper bound $d$.

## Scope and replay

[Observation-sensitive payoff tests](i20-value-tester.md) at `0243c9437` minimize the target reward over compatible couplings to avoid silently scoring the observation. The same issue arises here between alternatives. A vector of maps is allowed, but a separate target comparison for each projection is all the error test supplies. The flag construction only uses that information. A prescribed joint target, a growing menu or a charged seed could change (1). Reopen the boundary question if literal finite tolerances or a specified rate of approach to them is required.

[Python](i20-value-union.py) checks 12,288 simultaneous flag restrictions, 18,563 input types in the projection control, and strict integer bounds from (4) at length 1,000 for both examples. [Lean](i20-value-union.lean) checks the domination of each selected pattern on a served cell, the two validity sum inequalities and the two strict divergence comparisons after clearing logarithms. All three list only `propext`, `Classical.choice` and `Quot.sound`, or a subset. The coding, information and asymptotic arguments are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-union.py
file="$PWD/metrics/information-dec20/i20-value-union.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```
