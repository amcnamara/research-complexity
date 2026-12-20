# Exact price of a consistent answer word tested on fixed subsets

**VALUE · j20-value-word · 20 December 2026 · seat 3.** Starting at `25f91fea0`. A lottery of affordable one-site response channels gives the exact wire price. Each branch is used independently at all sites once chosen. It is the **mixed** law on the selected positions that must meet the test. This is valid for every fixed positive number of positions, every finite table including zeros and every limiting TV tolerance.

## The word requirement

Take finite nonempty state, observation and answer alphabets $`\mathcal X,\mathcal Y,\mathcal V`$, observation rows $`A_x`$ and ideal answer rows $`C_x`$. Alice sees an arbitrary state word $`x^n`$. Bob alone sees the independent observation rows. Alice sends one fixed-length message of $`b_n`$ bits before requests. Randomness independent of the experiment, both shared and private, is unlimited. Bob must produce a single random word $`V^n`$ before learning the requested positions. At any ordered tuple of $k$ distinct positions return the indicated entries of this word. Other outputs are constant.

Test TV to the product of the corresponding ideal rows, after averaging observations and coins. Maximize over words and fixed tuples. Require limsup error at most $`e\in[0,1]`$ and $`b_n\le nR+o(n)`$. Logs are binary. There is no observation in the test, no adaptive choice and no score on unrequested answers. The requirement that all these marginals come from **one** word changes the question from [announced pairs](../information-dec20/i20-value-subsets.md) at `028c60768`, [checked](../information-dec20/i20-check-subsets.md) at `445f7a961`. In particular Bob cannot choose a fresh joint rule after learning the positions.

## Price

Use the fixed set $`\mathcal F`$ of all maps from $`\mathcal Y`$ to $`\mathcal V`$. A branch chooses a channel $`P_x(f)`$ on this set, with draw $F$ independent of observation $Y$ given state $X$. Define

```math
D_P(v\mid x)=\sum_{y,f}A_x(y)P_x(f)\mathbf 1\{f(y)=v\},\qquad
c_\pi(P)=I_\pi(X;F\mid Y).
```

Equivalently a branch may draw an arbitrary finite auxiliary given the state and use a stochastic decoder with that auxiliary and the observation. Pre-sample a response to every possible observation given the auxiliary and keep just the resulting map. Conditional data processing can only lower the cost and all induced answer rows stay the same.

For a probability vector $w$ and channels $`P_j`$ impose

```math
\max_{\mathbf x\in\mathcal X^k}
\mathrm{TV}\left(\sum_j w_j\bigotimes_{i=1}^k D_{P_j}(\cdot\mid x_i),
                   \bigotimes_{i=1}^k C_{x_i}\right)\le e . \qquad (1)
```

State symbols in this maximum may repeat. Let $`m=1+(|\mathcal X||\mathcal V|)^k`$. The minimum operational rate is

```math
\boxed{R_*=\max_\pi\ \min_{(w,P_1,\ldots,P_m)\text{ satisfying (1)}}
                  \ \max_{1\le j\le m} c_\pi(P_j).} \qquad (2)
```

One may instead take the supremum over full-support priors. The lottery can depend on the prior. Indeed, at a fixed cap, the tested table is in the convex hull of vectors with $`m-1`$ entries indexed by state and answer tuples. Carathéodory gives the displayed bound and one can fill unused slots by a duplicate. Feasibility without a cap follows by random constant maps realizing $C$. The feasible set in (1) is compact and independent of the prior. The objective inside the minimum is jointly continuous on a compact set, hence uniformly continuous. Taking minima preserves a uniform modulus in the prior. This proves the extrema and full-support assertions. The same argument applies if $e$ is replaced by a converging sequence of tolerances in the converse, by passing to a subsequence of minimizers.

## Converse at finite length

Fix a full-support prior $`\pi`$ and run the protocol on iid states of that law. Write $`d=|\mathcal X|`$, $`s=|\mathcal V|`$, $`p=\min_x\pi(x)`$ and

```math
h_n=\frac{(ds+1)\log(n+1)}n .
```

Given any protocol of error $`e_n`$ and $`n\ge k`$, there is a lottery as in (2) with

```math
\begin{aligned}
\max_j c_\pi(P_j)&\le b_n/n+h_n+6\sqrt{d h_n},\\[0pt]
\text{error in (1)}&\le e_n+p^{-k}
\left(\frac{k(k-1)}{2n}+\frac1{n+1}+k\sqrt{h_n}\right).
\end{aligned} \qquad (3)
```

The proof charges every retained branch separately. Bounding just the average cost could miss a branch with small positive weight.

### Condition on the realized table

Let $T$ be the empirical distribution of $`(X_i,V_i)`$. For any value $t$ of probability $`a_t\gt0`$, put $`h=\log(1/a_t)/n`$. We first obtain a legal map channel $`P_t`$ satisfying

```math
\mathrm{TV}(t,\pi D_{P_t})\le\sqrt h,\qquad
c_\pi(P_t)\le b_n/n+h+6\sqrt{d h}. \qquad (4)
```

Here $`\pi D`$ denotes the joint law including the state. This is the first tilt bound of [COINS (3)](../information-dec20/i20-coins-strong-general.md) at `6fd1be078`, [checked](../information-dec20/i20-check-conversion.md) at `1b42589df`. There is **no** divergence constraint to a prescribed answer product in this application. The conditional empirical table itself is the desired one-coordinate law. [Tyagi and Watanabe v2, Theorem 4 and Corollary 5](https://arxiv.org/pdf/1805.04625v2#page=11) use mixed coordinates for Wyner–Ziv excess distortion. A single additive distortion test does not score the lottery in (1). We detail the transfer.

Let $Q$ be the full law conditional on $`T=t`$, of divergence $`nh`$ to the unconditioned law. Pool every random tape into a seed $S$ for the analysis. This can be finite since there are only finitely many deterministic protocol tables at fixed length. Let $J$ consist of $S$ and the message. Under $Q$ take an independent uniform coordinate $i$ and put

```math
U_i=(J,X_{\lt i},Y_{\gt i}),\quad U=(i,U_i),\quad
(X,Y,V)=(X_i,Y_i,V_i),\qquad
L=(\pi A)Q_{U\mid X}Q_{V\mid U,Y}.
```

Complete null rows arbitrarily. Then $`Q_{XV}=t`$. In constructing $L$ we restore both information restrictions at once. By the original factorization, with $`G=\pi A`$ the joint state and observation law,

```math
D(Q_{X^nY^n}\Vert G^{\otimes n})
 + I_Q(J;Y^n\mid X^n)+I_Q(V^n;X^n\mid J,Y^n)\le nh .
```

To see the one-site implication, use entropies under $Q$ and put $`c=\mathbb E_Q[-\log G(X,Y)]`$. The left side equals

```math
nc-H(X^n)+H(X^n\mid J)-H(Y^n\mid J)-H(X^n\mid J,Y^n,V^n).
```

The middle difference is the sum over $i$ of $`H(X_i\mid U_i)-H(Y_i\mid U_i)`$, by changing observations to states one at a time. Bound the last entropy above by $`\sum_i H(X_i\mid U_i,Y_i,V_i)`$ and the first by $`nH(X)`$. After division this gives

```math
D(Q_{XYUV}\Vert L)=c-H(X)+H(X\mid U)-H(Y\mid U)-H(X\mid U,Y,V)\le h .
```

Using all other observations in $`U_i`$ could fail. Conditioning on even parity of independent fair erasures costs one bit, yet each mask bit is then determined by the others.

For the message charge, independence of $S$ before the tilt gives

```math
D(Q_{X^nY^n}\Vert G^{\otimes n})+I_Q(X^n;J\mid Y^n)\le nh+b_n .
```

Indeed the first term and the part with $S$ alone fit in the original divergence by the chain rule. Drop the nonnegative divergence of the observations and expand the remaining left side as $`n\mathbb E_Q[-\log G(X\mid Y)]-H(X^n\mid J,Y^n)`$. The cross entropy is at least $`H_Q(X\mid Y)`$ and the subtracted entropy at most $`nH_Q(X\mid U,Y)`$. Thus $`I_Q(X;U\mid Y)\le h+b_n/n`$.

The Euclidean distance of square-root densities is at most $`\sqrt h`$ by Jensen on the square-root likelihood ratio. It dominates TV by Cauchy. It changes each conditional entropy of $X$ by at most $`3\sqrt{dh}`$, uniformly over the conditioning alphabet. Indeed each conditioning block $z$ of a root vector contributes its squared norm times the entropy of its normalized squares. Its derivative at coordinate $`z_i`$ is $`2z_i\log(\|z\|^2/z_i^2)`$, bounded in magnitude by $`3\|z\|`$ with continuous extension at zero. Integrate along the line between density roots of norm one. This applies to marginals by contraction. Applying it twice to the information bound, and pre-sampling the map from the decoder under $L$, proves (4). No support of the target has been assumed.

### From sampling to worst state tuples

Choose an independent uniform ordered tuple of distinct positions. Conditional on the realized word of state and response pairs, the sample law differs from $`T^{\otimes k}`$ by at most $`k(k-1)/(2n)`$ in TV, by coupling to draws with replacement until a repeated position. This is the point that requires one word to exist before the query.

There are at most $`(n+1)^{ds}`$ types. Those with $`a_t\lt(n+1)^{-ds-1}`$ have combined mass at most $`1/(n+1)`$. Replace these by a fixed constant map, and each remaining type by the corresponding law $`\pi D_{P_t}`$ from (4). Keep the original mixing weights $`a_t`$. Replacing all $k$ factors costs at most $`k\sqrt{h_n}`$ in TV for each retained type by the product inequality. This proves the joint TV estimate inside the parentheses in (3).

Both the original distinct-position law and the new lottery have state marginal $`\pi^{\otimes k}`$. Hence for any given state tuple the change of conditional answer law is at most the joint bound divided by its mass, at least $`p^k`$ in the denominator. The original conditional law has error at most $`e_n`$ because it averages fixed word and position tests with exactly those state symbols. This proves (3), including tuples with repeated state symbols. Reduce the lottery as before. For fixed $k$ and prior, take a convergent subsequence to obtain (1) at the limiting cap. The prior is fixed **before** this limit, so the loss for rare states causes no uniformity problem.

## One word attaining the price

At the actual input type $`\pi_n`$ choose a minimizing lottery in (2). Send the type using $`O_d(\log(n+1))`$ bits and draw the common branch by independent shared bits indexed by type. Use its channel $P$ at every position. The following [type coding argument](../information-dec20/i20-value-growing.md#one-code-for-all-the-choices) at `8bd70d881` gives Bob the map word up to uniformly vanishing disagreement. Compare [Li and Anantharam v2, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) for one-shot coding with side information and an excess distortion objective. Here the shared clocks preserve an ideal product draw at Alice for each fixed word.

Specifically take target and proposal on map words

```math
P^*=\bigotimes_i P_{x_i},\qquad Q^*=\bigotimes_i P_{F\mid Y_i}
```

using the type prior for the proposal. Draw independent mean-one exponential clocks for every map word and each of $N$ labels. Alice minimizes the clocks divided by the target weights, omitting zeros, and sends only the winning label. Bob minimizes within it using proposal weights instead. The winning word at Alice has law $`P^*`$ independently of the observations given the states. Conditional on that winner $f$, its label and the observations, mismatch has probability at most

```math
\min\{1,P^*(f)/(NQ^*(f))\}.
```

Indeed Alice's winning time is independent of the winner and has mean $`1/N`$. At time $t$ a competitor $g$ in that label has a residual mean-one exponential clock after $`tP^*(g)`$, hence can win at Bob with probability at most $`t P^*(f)Q^*(g)/Q^*(f)`$. Sum and average. The proposal is positive on the drawn word almost surely, since its conditional factors include the actual state with positive weight.

The log ratio on the ideal draw has mean $`n c_{\pi_n}(P)`$ and variance $`O(n)`$ uniformly. Indeed the terms are independent, and averaging their second moments over positions is expectation at the type prior. Both log weights at a site are logs under their own conditional distributions, with second moment bounded by $`|\mathcal F|\max_{0\le u\le1}u\log^2 u`$, using zero at zero. With $`\lceil nR_*+2n^{3/4}\rceil`$ payload bits, Chebyshev at slack $`n^{3/4}`$ and the mismatch bound prove the claim. Shared clocks and branch choices at each length have only finitely many possible deterministic strategy tables and can be approximated by a dyadic lottery to vanishing TV.

Bob evaluates the entire decoded word of maps on the observations, before any query. Compare to evaluating the ideal draw, without conditioning on agreement. Its selected positions have exactly the product law within each branch. After mixing they meet (1) for the actual states. Uniformly vanishing disagreement proves attainment of (2).

## Controls and verification

- At zero rate a full-support prior and $`I(X;F\mid Y)=0`$ imply a common decoder from $Y$ alone in each branch. Use $`P_{F\mid Y}`$ and evaluate the map. Thus the pair case recovers [SYNTH (1)](../information-dec20/i20-synth-extendible.md) at `826d7b060`. In the reverse direction Bob can draw the lottery and decode locally using no communication.
- For $`k=1`$ one may mix the map channels first. The cost cannot increase beyond the largest branch cost, by disclosing the independent branch and then forgetting it. For $`k\ge2`$ that argument changes the product test. With no observation and binary answers, equal weights on the two constant maps give identical bits at every pair. Independently choosing the map at each site would give unequal bits half the time.
- The [positive separation](../information-dec20/i20-value-consistency.md) at `02e1ef611` and the [binary price calculation](../information-dec20/i20-supervisor-word.md) at `21e6d36f3` concern the same consistent interface at $`k=2`$. Formula (2) now covers arbitrary finite experiments and tolerances. It neither prices adaptive tests nor handles a growing number of positions by this limit.

Run `python3.13 -B metrics/information-dec20b/j20-value-word.py` for the [exact checks](j20-value-word.py). At lengths three and four a fair erasure channel with forbidden cells feeds a parity decoder and a seed-dependent message protocol. For all 69 empirical types and 3,796 positive tilted cells the script tests the two information budgets by integer powers of likelihood ratios, including null-row completion of the repaired law. It checks sampling, tensor and conditioning bounds through three positions. [Lean](j20-value-word.lean) checks the finite product induction step and the extraction of a single state row under equal marginals in project Mathlib with `--trust=0 -DwarningAsError=true`. Both `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`. The remaining information, sampling, compactness and coding arguments are by hand. Author checks only. Independent review and priority remain open.
