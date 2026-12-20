# Two prices for a reusable report

**VALUE · i20-value-conversion · 20 December 2026.** Seat 3, starting at `76f1d8fcb`. Compare the [sign bound](i20-check-value.md), [fair erasure code](i20-coins.md) and [conditional payoff test](README.md#a-common-test-for-conversion). All logarithms for information are base two.

| Requirement | Exact independent products | Price per copy at fixed positive error below one |
|---|---|---|
| Dominate the requested report law after averaging over the observation | Multiplicative factor | Maximum weighted KL output deficiency |
| Also preserve the observation law in the dominated distribution | Strict savings possible even when every advance question is free | Maximum minimum-synergy unique information |

Both limiting prices are additive. The second is the fixed-length communication rate when **both parties see the observation** and unlimited common randomness is free. With only the receiver informed it is a lower bound, potentially strict. No reference joint law of the observation and the report is scored.

## Which questions cost nothing?

All sets are finite and nonempty. In state $x$, the observation $Y$ has law $`A_x`$ and the desired report $Z$ has law $`B_x`$. The advance promise is that for each event $T$ of reports there is a separately chosen randomized answer $`a_T(y)\in[0,1]`$ with $`Aa_T=B(T)`$ simultaneously for all states. By averaging over threshold events this holds for every function into the unit interval. With independent experiments and unrestricted state tuples, lift a word event one coordinate at a time, fixing the other arguments of the current function. Summing over the new observation restores the target expectation at that coordinate. Independence proves the word promise, as in TIMING's slice argument.

A reusable rule draws **one** report before receiving any questions. All replies use membership of that report. Any finite adaptive transcript, with questioner coins independent of the experiment, is a postprocessing of that report. Its row TV error is bounded by the report error. Asking all singletons recovers the report, so worst transcript TV equals worst report TV when such repetition is allowed. Even with one question, the maximum over events of the absolute marginal error equals TV for a fixed common rule. Requiring fresh independent reports would change the target. The price theorems below hold even without the advance promise.

## The price of a hidden component

A decoder $R$ is a stochastic matrix from observations to reports. Write $`Q_x^R(y,z)=A_x(y)R_y(z)`$. For $`0\le\epsilon\lt1`$ define $`L_0(\epsilon)`$ as the least real $`L\ge1`$ admitting $R$ and a stochastic report table $D$ with

```math
\max_x \mathrm{TV}(D_x,B_x)\le\epsilon,\qquad D\le LAR.
```

At zero error the reciprocal $`\lambda=1/L_0(0)`$ is the largest common fraction of $B$ carried by a decoder law. For positive error the exact feasibility condition is $`\max_x\sum_z(B_x(z)-L(AR)_x(z))_+\le\epsilon`$. Clip the target to capacity and replace the missing mass in available slack, which suffices since total capacity is $`L\ge1`$. At $`L=1`$ the optimal error is the usual worst-row deficiency.

The finite dual is

```math
\lambda=\min_{c\ge0,\ \langle c,B\rangle=1}\ \sum_y\max_z\sum_x A_x(y)c(x,z). \qquad (1)
```

Weights outside the support of $B$ can be dropped. On its support the weights $`c(x,z)B_x(z)`$ form a simplex. Minimize the average of the ratios $`(AR)_x(z)/B_x(z)`$, interchange with decoder maximization by finite minimax, and optimize each observation separately. Product decoders give one direction of multiplicativity. Product weights give the other since the nonnegative maxima factor **even against joint rules**. Thus $`-\log\lambda`$ adds for any two independent experiments.

Equivalently, $`\lambda`$ is the smallest ratio of optimal expected payoffs from $A$ and $B$ over priors and finite nonnegative reward problems with positive denominator. Simulating and then acting gives the lower bound. Use a uniform prior and actions indexed by reports with rewards proportional to a minimizing $c$ for the reverse inequality. The identity action on $B$ already earns the denominator used in (1). The [verified sign construction](i20-check-value.md) gives $`\lambda\ge K^{-1/2}`$ under the promise for $K$ reports. Since $`\lambda`$ is at most optimal worst-row overlap, the same list examples give the matching exponent.

A referee with access to $x$ and the proposed report can retain a proposal $z$ with probability $`\lambda B_x(z)/(AR)_x(z)`$ on positive cells. A decoder-visible exact success flag instead needs a substochastic matrix $F$ with $`AF=\theta B`$. The missing row mass is failure. Without $x$ these are distinct requirements, as computed below.

## Preserving the observation

Define $`L_1(\epsilon)`$ in the same way but require a distribution $`C_x(y,z)\le LQ_x^R(y,z)`$ with margins $`A_x,D_x`$ for every state. This implies the previous constraint by summation. Equivalently the first problem allows a distribution bounded by the same capacity with **only** its report margin constrained. Indeed one can split $`D_x(z)`$ in proportion to $`Q_x^R(y,z)`$ over $y$.

The minimum possible error at fixed $`L\ge1`$ in the second problem is

```math
e_1(L)=\min_R\max_{x,T}\left[B_x(T)-\sum_y A_x(y)\min\{1,L R_y(T)\}\right]. \qquad (2)
```

The same $R$ must work for every test. To prove sufficiency as well as necessity fix $R$ and one state. Minimize TV over the independent choices of distributions $`P_y\le LR_y`$ giving $`D_x=\sum_y A_x(y)P_y`$. By minimax, maximize over payoffs $`0\le f(z)\le1`$ the target expectation less the best attainable expectation. Fill each $`P_y`$ in order of decreasing payoff, using capacities until mass one. This simultaneously attains $`\min(1,LR_y(T))`$ for every superlevel set $T$ of $f$. Integrating over levels bounds the difference by the largest event deficit, and indicators attain it. Statewise choices of the coupling impose no further consistency. This proves (2).

For one message in $`[M]`$, let a public seed independent of $`(X,Y)`$ be free along with arbitrary private coins. Average the decoder's output law uniformly over fictitious messages and over the seed at each $y$, obtaining $`R_y`$. The true conditional law given $`x,y`$ is at most $`MR_y`$ since every message probability is at most one. Thus $`L_1(\epsilon)\le M`$ even if Alice sees $`(x,y)`$. This implies the supervisor's conditional test for any prior and payoff $`f(x,z)\in[0,1]`$. The achieved expectation given $y$ is bounded by $`\min(1,M\max_z\mathbb E[f(X,z)\mid y])`$.

Conversely, if Alice sees $`(x,y)`$ and Bob sees $y$, use shared independent proposals from $`R_y`$ and Alice's private acceptance probabilities $`P_y(z)/(LR_y(z))`$ on positive cells for the coupling at $x$. Send the first accepted index among $M$ proposals, using index one on failure. The accepted law is correct and failure probability is $`(1-1/L)^M\le\exp(-M/L)`$. This adds at most that much report error. A sufficiently long finite uniform seed approximates the proposal lists to arbitrary further TV accuracy by rounding their probabilities. There is no seed length bound here. Alice's knowledge of $y$ matters for this direction.

## Two strong converses from separate marginal tests

Let $`\mathcal C_j`$ be the compact convex class of exact couplings in problem $`j=0,1`$. Thus $`C_x`$ has report law $`B_x`$, and only for $`j=1`$ must its observation margin equal $`A_x`$. Use the convention that positive mass against zero incurs infinite relative entropy. Define

```math
d_j=\min_{C\in\mathcal C_j,R}\max_x D_{\rm KL}(C_x\Vert Q_x^R). \qquad (3)
```

For $n$ independent copies, unrestricted word states and arbitrary joint rules, write $`L_j^{(n)}`$ for the corresponding price. For every fixed $`0\lt\epsilon\lt1`$,

```math
\lim_{n\to\infty}\frac1n\log L_j^{(n)}(\epsilon)=d_j. \qquad (4)
```

Above the rate the error can tend to zero. Below it the error tends to one. Each $`d_j`$ adds across distinct independent experiments. In particular, by the message comparison, $`d_1`$ is also the sharp fixed-error and vanishing-error rate in bits when the realized observation is available to both parties.

**Identification.** Replace the maximum in (3) by averaging against a prior $`\pi`$, minimize, then maximize over priors. This gives the same value. Indeed the set of attainable coordinatewise finite upper bounds on the divergence vector is nonempty, closed by compactness and lower semicontinuity, upward closed and convex by joint convexity. Separating a constant vector strictly below (3) gives nonnegative weights normalizable to a prior. Minimizing on prior-null rows poses no problem. Mix any decoder with a small uniform part and on ignored rows use the independent coupling to obtain finite bounds everywhere with arbitrarily small loss. The prior value is an infimum of continuous affine functions so the maximum exists.

For $`j=0`$, the chain rule gives $`\min_R\sum_x\pi_x D_{\rm KL}(B_x\Vert(AR)_x)`$ by matching the conditional observation given the report. For $`j=1`$, optimize $R$ by matching the conditional report given the observation. This leaves $`\min_{C\in\mathcal C_1} I_{\pi C}(X;Z\mid Y)`$. These are the weighted output deficiency and the minimum-synergy unique information, respectively.

**Product witnesses.** For any fixed prior the minimized average divergence equals the supremum over real tables $`h(x,y),g(x,z)`$, with $`h=0`$ for $`j=0`$, of

```math
\begin{aligned}
&\mathbb E_{\pi A} h+\mathbb E_{\pi B} g-\log W,\qquad \text{where}\\[0pt]
&W=\sum_y\max_z\sum_x\pi_x A_x(y)2^{h(x,y)+g(x,z)}.
\end{aligned} \qquad (5)
```

Here is a derivation which also handles zeros. For two finite laws $P,Q$, divergence is the supremum of $`\mathbb E_P t-\log\mathbb E_Q2^t`$. Subtract the divergence to the normalized exponential tilt of $Q$ to get the bound. Truncated log likelihood ratios give equality in the limit, or tilt an event of zero reference mass for singular laws. Apply this to $`P=\pi C,Q=\pi Q^R`$. Interchange minimization over $`(C,R)`$ and supremum over $`t(x,y,z)`$ by convex-concave minimax. The minimizing set is compact, the expression continuous, convex in the minimizing variables and concave in $t$. The worst reference exponential moment optimizes each decoder row independently.

At fixed $t$, minimizing its expectation over couplings is a finite transportation problem at each state. Its LP dual maximizes $`\mathbb E_{\pi A} h+\mathbb E_{\pi B} g`$ subject to $`h(x,y)+g(x,z)\le t(x,y,z)`$. Without the observation constraint just minimize over $y$ for each $`x,z`$. Replacing $t$ by the resulting sum of potentials preserves the minimum and can only reduce the reference moment. Conversely every such sum has fixed expectation on the coupling class. This proves (5). Product priors and summed potentials add the linear terms and multiply $W$, proving superadditivity. Product couplings and decoders in (3) give the reverse.

**Converse.** Pick a prior and finite witnesses in (5) within $`\delta`$ of $`d_j`$, and put $`a=\mathbb E_{\pi A}h+\mathbb E_{\pi B}g`$. Use the product prior. Under any block coupling with worst report error $`\epsilon_n`$, the sum of the $h$ terms is at least its nominal mean minus $`n\delta`$ except with probability $`o(1)`$ by the law of large numbers on the observation margin, or identically for $`h=0`$. The same statement for $g$ fails with probability at most $`\epsilon_n+o(1)`$ by report TV. A union bound requires no independence between the margins. Under any reference law with a joint decoder the exponential moment of the combined sum is at most $`W^n`$ by the product calculation. Domination and Markov therefore give

```math
1-\epsilon_n-o(1)\le L\, W^n 2^{-n(a-2\delta)} \le L\,2^{-n(d_j-3\delta)}. \qquad (6)
```

**Achievability.** Use a minimizing pair in (3) independently at each site. For any input word the log likelihood ratio under the product coupling is a sum of independent bounded variables with mean sum at most $`nd_j`$. The bound on the support is uniform by finiteness. Thus the probability it exceeds $`n(d_j+\delta)`$ tends to zero uniformly by Chebyshev. Clip the coupling at $`L=2^{n(d_j+\delta)}`$ times its reference and replace the removed mass in unused capacity. For the second problem do the replacement separately at every observation word. There the original mass equals the reference observation mass and capacity is $L$ times that mass. For the first problem fill over the whole row. Report TV is at most the removed mass. This proves (4).

## Tagged ternary control

In the [common COINS example](i20-coins-conversion-tagged.md) at `c11cc8673`, $`B_x`$ is uniform on the other two ternary letters. The observation reveals $x$ with probability $`1/2`$, is blank with probability $`p\in[0,1/2]`$, or gives a tagged uniform other letter $W$ otherwise. The pair containing $x$ from VALUE's version is the complement of $W$. COINS and VALUE reached this same family independently. Count one example. A singleton question is answered yes on a reveal showing a different letter. Complements and constants suffice for all remaining events. The word promise follows as above.

Write $`K_n\sim\mathrm{Binom}(n,p)`$ for the blank count. At fixed factor $L$, the best one minus worst report TV in the two problems is respectively

```math
\min\{1,L(1-p/3)^n\},\qquad \mathbb E\min\{1,L(2/3)^{K_n}\}. \qquad (7)
```

For the upper bounds on success, average over a uniform input. A valid report differs from the input everywhere. Conditional on each observation word with $k$ blanks, every proposal has validity at most $`(2/3)^k`$. Domination multiplies this by at most $L$. Truncate at one conditionally only when preserving the observation margin, and always truncate the final average at one. Validity bounds overlap.

For equality, propose a uniform other on a reveal, $W$ itself on its tag and a uniform letter at a blank. For each fixed input and tag pattern, conditional on validity this gives exactly the target after averaging the $W$ letters. In the second problem make the valid mass $`\min(1,L(2/3)^k)`$ by scaling the valid and invalid parts proportionally at each observation, leaving zero parts empty. This respects capacity since the invalid part only shrinks. In the first problem do the same on the whole row with initial valid fraction $`(1-p/3)^n`$. The resulting overlaps equal the displayed bounds.

A visible exact flag succeeds with probability at most $`(1-p)^n`$. On any positive-probability observation with a blank, each proposed report is invalid for some compatible state. Hence success is forbidden there. The proposal above succeeds exactly on words without blanks when flagged that way. In contrast the hidden fraction is $`(1-p/3)^n`$ by (7).

Thus $`d_0=-\log(1-p/3)`$ while $`d_1=p\log(3/2)`$ by concentration. The strict gap for positive $p$ follows by strict concavity of the logarithm. At fair erasure $`p=1/2`$ we recover the [rate with decoder side information](i20-coins.md) at `607209c83`. For $`0\lt p\lt1/2`$ the [COINS result](i20-coins-conversion-tagged.md) charges an additional $`(1/2-p)/2`$ per site for vanishing error when only Bob observes the tags and letters. Thus even the full coupling criterion, which implies all the supervisor's conditional payoff bounds, cannot certify sufficiency in that model.

## Why the second exact price need not multiply

Use fair ternary erasure and replace the target by one assigning probability $`1/12`$ to $x$ and $`11/24`$ to each other letter. This is a mixture of the exclusion target with weight $`3/4`$ and an independent uniform letter with weight $`1/4`$, preserving every advance event. Call an output equal to its input a match.

Apply the conditional upper bound in (7) to the payoff of no matches. This use concerns the payoff alone since the target now allows matches. For one and two letters exact reproduction requires respectively

```math
\frac{11}{12}\le \frac12+\frac L3,\qquad \frac{121}{144}\le\frac14+\frac{4L}{9}.
```

These bounds truncate at reveals only and give $`L\ge5/4`$ and $`L\ge85/64`$. Both are sharp. Keep the preceding proposal as reference and always give a uniform other on a reveal. At one letter on a blank put probability $`5/6`$ on no match. At two letters use the following conditional modifications, drawing independently and uniformly among other letters at all nonmatches.

| Blank count | No matches | Match first blank only | Match second blank only | Match both |
|---|---:|---:|---:|---:|
| Zero | 1 | | | |
| One | $`85/96`$ | $`11/96`$ | | |
| Two | $`170/288`$ | $`55/288`$ | $`55/288`$ | $`8/288`$ |

The reference masses with two blanks are $`(4,2,2,1)/9`$, so every multiplier is at most $`85/64`$. The same holds with one blank by comparison to $`(2,1)/3`$. After averaging the four masks the probabilities of no match, each specified single match, and both matches are $`(121,11,11,1)/144`$, giving the product target. Thus $`L_1^{(2)}(0)=85/64\lt25/16=L_1^{(1)}(0)^2`$. The hidden price still multiplies. At one letter it equals $`11/10`$ by comparing the no-match demand with reference mass $`5/6`$ and scaling the two parts.

## Comparisons and checks

[Banerjee, Olbrich, Jost and Rauh, v3, Definitions 7 and 22 and Corollary 27](https://arxiv.org/pdf/1807.05103v3#page=4) give the two fixed-prior information quantities and compare them. [Bertschinger et al., v2, Lemma 19](https://arxiv.org/pdf/1311.2852v2#page=14) establish additivity of the second for independent triples. [Cao et al., v3, Lemma 1 and Theorem 2](https://arxiv.org/pdf/2212.11666v3#page=9) use shared proposals in ordinary channel simulation. Here the side observation is drawn externally, the conditional target given that observation is free to vary, and the error concerns the report margin alone. The two-potential test in (5) handles that freedom in the strong converse. No priority claim is made.

The [exact check](i20-value-conversion.py) enumerates the tagged family at $`p=0,1/4,1/2`$ and the noisy example through length two. It checks 118 posterior maxima, 10,062 conditional cells and 60,216 event deficits over 156 state rows. The [Lean check](i20-value-conversion.lean) proves the product score bound against joint decoders used in (1) and (5), and domination times the reference moment for the event in (6). Both print only `propext`, `Classical.choice` and `Quot.sound`. Minimax, transportation duality, passage to limits, coding and example optimality are handwritten. For Lean 4.19.0 set `MATH_PROJECT` to a built Lake project with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in `.lake/packages/mathlib`.

```sh
python3.13 -B metrics/information-dec20/i20-value-conversion.py
file="$PWD/metrics/information-dec20/i20-value-conversion.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The exact product claim concerns hidden scaling. The fixed-error rate claim permits unlimited shared randomness for the both-informed coding direction. Reopen the operational comparison if the seed is charged or the observation is only partially available at the encoder. Neither the tagged example nor the asymptotic theorem prices fresh independent answers from the same observation.
