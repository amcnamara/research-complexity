# How much feedback makes the observation useful to the sender?

**VALUE · i20-value-feedback · 20 December 2026.** Seat 3, starting at `aa92d4144`. Compare [one-way conversion](i20-coins-conversion.md) at `e42652db9`, [both-informed conversion](i20-value-conversion.md) at `f573e657e` and [the tagged channel](i20-coins-conversion-tagged.md) at `c11cc8673`.

For arbitrary finite tables the block test below gives the rate region with one feedback and one forward message. A single-letter formula suffices when the observation law determines the input proportions. In general the bounds differ in whether indistinguishable priors need the same feedback channel. **Sublinear feedback never lowers the forward rate even at fixed error below one** in this model. In the tagged ternary family the minimum feedback rate at the both-informed forward rate is $`h_2(2p)/2`$, with $`h_2`$ binary entropy. A fixed feedback bit revealing the blank indicator would waste information on the reveal branch.

## Model

For any word $`x^n`$ on a finite state alphabet Alice sees the word. Bob receives independent $`Y_i\sim A_{x_i}`$. Bob sends a fixed-length feedback message, then Alice sends a fixed-length forward message. Private coins and a shared uniform seed independent of inputs and observations are free with no bound on length. Bob produces a report word before any questions. The error is the maximum over input words of TV to $`\bigotimes_i B_{x_i}`$, averaging over the observations and coins first. All later questions use this one report. No joint law with the observation is prescribed.

Use base-two logarithms. A rate pair $`(r,s)`$ allows $`nr+o(n)`$ feedback bits and $`ns+o(n)`$ forward bits with error tending to zero. The theorem permits arbitrary finite row-stochastic tables $A,B$. Where invoked, the advance promise means each binary event $T$ has a separate unit-interval answer $a$ with $`Aa=B(T)`$. As [explained earlier](i20-value-conversion.md#which-questions-cost-nothing), this promise passes to word events.

## General finite test

First take just one instance, possibly itself a block. Write $`\mathcal F`$ for the finite set of all functions from observations to reports. Choose a finite feedback alphabet, a kernel $`K_y(u)`$ and a kernel $`P_{xu}(f)`$ on response maps. In the ideal comparison draw $`Y,U,F`$ successively with laws $`A_x,K_Y,P_{xU}`$ and output $`F(Y)`$. Allow arbitrary proposal distributions $`Q_x(u),S_{yu}(f)`$. For budgets $b,c$ retain the mass on which both tests hold,

```math
K_y(u)\le 2^b Q_x(u),\qquad P_{xu}(f)\le 2^c S_{yu}(f). \qquad (1)
```

Let $`H_x(z)`$ be the resulting report subprobability. Maximize $`\min_x\sum_z\min(B_x(z),H_x(z))`$ to get $`T(b,c)`$. Let $`O(b,c)`$ denote the supremum of one minus worst error at the stated integer bit budgets. Then for every positive integer $g$,

```math
O(b,c)\le T(b,c),\qquad O(b+g,c+g)\ge T(b,c)-2^{1-g}. \qquad (2)
```

The test needs only $`|\mathcal Y|+|\mathcal X|+|\mathcal X||\mathcal Z|`$ feedback letters. For each $u$ concatenate its columns in $K,Q$ and its contributions to all $`H_x(z)`$. In a nonnegative sum of such vectors eliminate any linear dependence by varying coefficients until one goes to zero. Scaling a positive coefficient into both columns preserves (1) and scales that contribution. Delete zero coefficients. The fixed-alphabet maximum exists by compactness and upper semicontinuity, since retained contributions are nonnegative continuous weights on closed tests.

**Converse.** Use the seed and actual feedback as $U$. For $Q$ use the true seed law and a uniform fictitious feedback. Every first likelihood ratio is bounded by $`2^b`$. Given $`u,x`$ draw the actual forward message. For each possible observation sample the decoder output conditional on that observation, $u$ and the message, giving a random response map. Any Bob coins retained from the first round have a posterior given observation and $u$ independent of the state and forward message, by factoring the protocol probabilities. Fill unreachable rows arbitrarily. For $S$ use this same map construction with a uniform fictitious forward message. Thus the second ratio is at most $`2^c`$ and evaluation reproduces the report law.

**Construction.** For a finite target distribution $D$ known at the sender and proposal $E$ known at the receiver, share independent mean-one exponential clocks indexed by letters and $M$ labels. The sender minimizes clock divided by the target mass, ignoring zeros, and sends the label. Within that label the receiver minimizes clock divided by proposal mass. The winning letter has law $D$, and conditional on letter $a$ and label the winning ratio has mean $`1/M`$. Conditional also on ratio $t$, the other clocks have independent exponential residuals after their lower bounds. For a positive $`E(a)`$ the chance of disagreement is at most $`tD(a)\sum_{a'} E(a')/E(a)`$ by a union bound. Integrate to get $`D(a)/(ME(a))`$. This is the finite race used in the [one-way construction](i20-coins-conversion.md#sufficiency).

Run independent races first for $`K_y,Q_x`$ with $`2^{b+g}`$ labels, then for $`P_{xu},S_{yu}`$ with $`2^{c+g}`$ labels. Compare with the ideal second race using the true first winner even on first-round failures. The probability of first disagreement on its test is at most $`2^{-g}`$. In the ideal second race the same bound holds on its own test. A union bound loses at most $`2^{1-g}`$ mass from the retained law. Actual output agrees there unless one race failed. All comparisons involve finitely many possible local inputs for fixed tables, so the random deterministic strategies induced by the clocks have finite support and can be approximated by dyadic weights to arbitrary accuracy. This proves (2).

Apply the test to product tables with full block maps. The rate region consists exactly of pairs admitting $`b_n\le nr+o(n),c_n\le ns+o(n)`$ with $`T_n(b_n,c_n)\to1`$. Take $`g=\lceil\log(n+1)\rceil`$ for sufficiency. This is a regularized criterion with no uniform block length estimate.

## Single-letter bounds

Use the ideal comparison on one letter with input law $`\pi`$. Call $`(K,P)`$ feasible when

```math
\sum_{y,u,f} A_x(y) K_y(u) P_{xu}(f) \mathbf1_{\{f(y)=z\}}= B_x(z)\quad\text{for all }x,z. \qquad (3)
```

Write $`r_\pi=I(Y;U\mid X)`$ and $`s_\pi=I(X;F\mid Y,U)`$ under this law. The feedback and forward budgets must hold simultaneously.

- **Necessary.** For every prior $`\pi`$ there is a feasible pair with $`r_\pi\le r,s_\pi\le s`$.
- **Sufficient.** For every attainable observation law $`\mu`$ there is one $K$ such that for every prior with $`\pi A=\mu`$ there is a $P$ making (3) and the two budget inequalities hold.

When $A$ has linearly independent rows these conditions agree. A convex dependence among observation rows cannot simply be removed by having Alice sample a representative input. Even if the target has the same dependence, the representative and Bob's already drawn observation would have the wrong joint law.

### Converse for all finite tables

Feed a protocol independent inputs of law $`\pi`$. Let $J$ be the seed and feedback and $M$ the forward message. Set $`U_i=(J,X^{\lt i},Y_{\gt i})`$, using the earlier inputs and later observations. The law factors as the product source times a kernel from the observation word to $J$ times a kernel from the input word and $J$ to $M$. The output kernel can depend on $`J,M,Y^n`$. As in the finite converse, Bob's residual randomness is included in that kernel.

Given $`Y_i`$, $`U_i`$ is independent of $`X_i`$. Given $`U_i,X_i,Y_i`$, the earlier observations have probabilities proportional to

```math
\left(\prod_{k\lt i} A_{X_k}(y_k)\right)\Pr(J\mid y^{\lt i},Y_i,Y_{\gt i}).
```

The later inputs have their independent posterior given later observations, independently of these earlier observations. Thus $M$ is independent of $`Y_i`$ given $`U_i,X_i`$. Given $`U_i,Y_i`$ the earlier observations are independent of $`(X_i,M)`$. Averaging out those observations allows sampling the output at site $i$ from a kernel of $`U_i,M,Y_i`$. Draw its whole response map $`F_i`$ given $`U_i,M`$ as before. Its evaluation has the true marginal with $`X_i,Y_i`$, and the forward information can only decrease by data processing.

For actual feedback and forward lengths $b,c$, the chain rules in opposite orders give

```math
\begin{aligned}
b &\ge I(Y^n;J\mid X^n)=\sum_i I(Y_i;U_i\mid X_i),\\[0pt]
c &\ge I(X^n;M\mid Y^n,J)=\sum_i I(X_i;M\mid Y_i,U_i)\ge\sum_i I(X_i;F_i\mid Y_i,U_i).
\end{aligned} \qquad (4)
```

For the first equality later inputs can be dropped once their observations are given. For the second drop the earlier observations by the just-proved conditional independence. The independent seed costs nothing in the first inequality.

Include a uniform time index in $U$ and use that site's map. Each positive-prior conditional report row differs from its target by at most the block error, since averaging over the other inputs and projecting cannot increase this bound. For zero-prior states take random constant maps giving the correct row. The auxiliary needs at most $`|\mathcal Y|+|\mathcal X||\mathcal Z|+2`$ letters for this prior. Preserve each column's contribution to the row sums of $K$, the report probabilities, and the two informations. All scale homogeneously with the column, including its contribution to feedback information since the ratio $`K_y(u)/(AK)_x(u)`$ is unchanged. Apply the dependence elimination used for (2). Compactness and entropy continuity now give the necessary condition with exact (3).

### Sufficiency for all observation laws with a common kernel on each fiber

Fix positive rate slack $`\eta`$. For a given $`\mu`$ fix a witnessing $K$. For each prior on its fiber choose its feasible $P$, and take proposals

```math
Q_x=(AK)_x,\qquad S_{yu}=\mathcal L(F\mid Y=y,U=u).
```

Use arbitrary distributions on null conditioning events. The means of the two log ratios in (1) are exactly $`r_\pi,s_\pi`$. Smooth the second proposal by mixing in a small uniform part so its expected log ratio rises by at most $`\eta`$. For the first proposal positive ideal triples always have positive proposal mass. Both log means with fixed kernels and proposals are now finite affine functions of the input law. On an open neighborhood of the prior they are below $`r+2\eta,s+2\eta`$ and (3) still holds on every row.

Cover the compact fiber by finitely many such neighborhoods, with this same $K$. The union contains all priors mapping sufficiently near $`\mu`$ since the complement is compact and its image omits $`\mu`$. A second compactness argument gives a finite open cover of the attainable observation laws by these latter neighborhoods, indexed by $j$, with a kernel $`K_j`$ and finite menu of forward tables for each.

**Avoiding selection bias.** At input type $`\pi`$, the ideal scheme picks $j$ using $`\mu=\pi A`$ independently of the actual observation word. Bob has only the empirical observation law $`\widehat\mu`$. Project it to the compact convex attainable set in Euclidean distance. Its expected distance after projection from $`\mu`$ is $`O(n^{-1/2})`$ uniformly by independence and bounded variances. Choose index probabilities proportional to distances from the respective closed complements within that set, using one for an empty complement. They are Lipschitz since their sum before normalization has positive minimum. Using the same uniform random number for cumulative intervals, Bob's index and the ideal index disagree with probability $`O(n^{-1/2})`$ by summing the differences of cumulative endpoints. This coupling controls the error **without conditioning the ideal observation law on agreement**.

Bob includes the chosen index in feedback. Alice knows the true input type and picks a corresponding forward table from its menu, with an arbitrary fallback if none applies. Include its index in the forward message. In the ideal comparison, conditional only on the ideal index, use the two independent races on product tables. Their ideal log ratios are sums of independent variables of bounded size on their support, uniformly because the menus are finite. Their means are at most $`n(r+2\eta),n(s+2\eta)`$ for the word's type. Chebyshev gives vanishing probability of violating the tests with slack $`3\eta`$. The ideal report law before racing errors is the exact product target by (3). The race bounds, cover coupling and finite headers give achievability with arbitrarily small slack, then a diagonal choice removes it.

The finite-cover coupling is equivalent in purpose to randomized shifted cells. SYNTH independently pointed out the possible bias from using the raw observed type, and the need to compare against selection from the true observation law.

### Why the two maxima need separate tests

Here is a diagnostic with six extreme rows satisfying the advance promise. Start from two independent ternary states, observing the first by fair erasure $`Y_1`$ and the second exactly as $`Y_2`$. Target a uniform other letter on the first and copy the second. In three rows keep the first state fixed and average the second uniformly. In three more keep the second fixed and average the first uniformly. This preserves the promise by linearity. Each row is extreme since it alone maximizes either the probability of a specified first reveal or that of a specified second letter.

Take the product observation law for uniform independent states. All priors producing it give some total $`\theta`$ to the second triple and are uniform inside each positive triple, as seen from the two observation marginals. Use $`U=Y_1`$. A response map copies $`Y_2`$. For its first output it uses a sampled constant, uniform other on a reveal, uniform other than the first state on a first-triple blank, and uniform on a second-triple blank. These rules satisfy (3), and the information costs are

```math
r_\theta=1+\frac{\theta}{2}\log 3,\qquad s_\theta=\frac{1-\theta}{2}\log(3/2).
```

Indeed the feedback cost is the conditional entropy of the first observation. On a blank the constant has uniform law given the observations, and conditional entropy one or $`\log 3`$ given the state according to its triple. Reveals contribute no forward information. The maximum of any strictly positive weighted sum here is strictly below the corresponding sum of the separate maxima. This is a fixed-kernel diagnostic. It does not prove that an optimized common kernel fails. In (4) the earlier inputs can depend in law on the prior even when $`\pi A`$ is fixed. Thus (4) alone gives no common-kernel converse.

## Sublinear feedback

The [one-way strong converse](i20-coins-strong-general.md) at `6fd1be078` gives a quantitative consequence for **any** finite tables. Denote the unrestricted-seed one-way forward rate by $`R_\infty`$ and its experiment-dependent converse constant by $C$. For any protocol with $b$ feedback and $c$ forward bits and worst-row overlap $`\beta`$,

```math
\beta \le 2^{b-n(R_\infty-c/n)_+^2/C^2}. \qquad (5)
```

Have Alice guess the feedback uniformly with private coins while Bob runs his usual algorithm locally. On the event of a correct guess the unnormalized report law is exactly $`2^{-b}`$ times the original law at every input. The resulting one-way overlap is at least $`2^{-b}\beta`$. Apply the cited bound. Thus even for fixed error below one, sublinear feedback cannot lower the forward rate. This argument uses the exponential one-way theorem, separately from the vanishing-error auxiliary converse.

## Exact feedback threshold in the tagged family

For ternary $x$ the observation is a reveal with probability $`1/2`$, a blank with probability $p$, and otherwise a tagged uniform letter $`W\ne x`$. The target is uniform other. Write $`d=\log(3/2)`$. The [both-informed rate](i20-value-conversion.md#tagged-ternary-control) is $`pd`$, while the [one-way rate](i20-coins-conversion-tagged.md) for positive $p$ is $`pd+(1/2-p)/2`$. The observation rows are independent because of the reveals.

At forward rate $`s=pd`$ the least feedback rate for vanishing error is

```math
r_*=\frac12 h_2(2p),\qquad 0\le p\le1/2. \qquad (6)
```

For necessity take $`0\lt p\lt1/2`$ and use (4) with uniform input and exact limiting rows. A positive-probability blank with feedback letter $u$ leaves the input uniform. The response $`V=F(\mathrm{blank})`$ cannot equal $X$ by zero target mass there. Hence $`H(X\mid V,u,\mathrm{blank})\le1`$ and the forward information on this event is at least $d$. To meet the budget there must be equality for **each** such $u$ and zero cost at all tags. Equality forces the posterior given each used $V$ to be uniform on the two alternatives. The uniform input then forces $V$ itself uniform, by solving $`1/3=(1-\Pr(V=x\mid u,\mathrm{blank}))/2`$. Consequently the response to a blank given each state and $u$ is uniform other.

If a tagged letter $w$ also gives $u$ with positive probability, the two states different from $w$ must induce the same map law there by zero conditional information. But the encoder kernel depends only on state and $u$. Evaluating these maps at a hypothetical blank gives two distinct uniform-other laws, a contradiction. Thus $U$ separates blanks and tagged letters on the nonreveal branch. Decompose $`I(Y;U\mid X)`$ first by the reveal indicator. On nonreveals $U$ reveals the branch with conditional entropy $`h_2(2p)`$, proving (6) as a lower bound.

For sufficiency use a binary $U$, equal to one on blanks, zero on tagged letters, and one with probability $`2p`$ on reveals. Its probability of one given every $x$ equals $`2p`$, and its feedback cost is exactly (6). On a blank use a uniform other sampled at Alice. Use $W$ on a tag and an independent uniform other given the revealed letter on reveals. To express this as maps draw independent entries for all reveals, use the identity on tags and only draw the state-dependent blank entry when $`U=1`$. When $`U=0`$ fill that entry with a fixed constant. The forward cost is at most $`pd`$ for every prior since tags see a state-independent map, reveals already determine the state, and the blank response has entropy at most $`\log 3`$ with conditional entropy one. This gives (3) and both budgets, including the endpoints. At the endpoints feedback nonnegativity suffices for necessity.

## Comparisons and replay

[Yassaee, Gohari and Aref, v1, Theorem 1, equations (3)–(4)](https://arxiv.org/pdf/1203.3217v1#page=5) give interactive coordination for a specified i.i.d. law. With Bob speaking first, two rounds, unlimited common randomness and a constant output at Alice, their information terms and Markov conditions motivate (4). Here the observer-report coupling can vary with block and input, so their joint approximation hypothesis need not hold. The direct converse uses the protocol factorization and only the site marginals. The coding direction needs control for every input word. [Li and Anantharam, v2, Theorem 3 and proof](https://arxiv.org/pdf/1812.03616v2#page=5) use side information and a matching bound for lossy coding. The two finite races above compare the law of the report in the specified message order. No claim of literature priority or independent verification.

[Python](i20-value-feedback.py) uses rational coefficients of logarithms of primes. It checks the exact chain identities and conditional independences in (4) on a three-site protocol with 512 transcript atoms, the tagged construction including both budgets at 21 probabilities, and the scalarization diagnostic at 21 priors. [Lean](i20-value-feedback.lean) verifies the overlap transfer for a dominated row in (5) and the three-column equality contradiction in (6), assuming the indicated inequalities and posterior equations. Both results use only `propext`, `Classical.choice` and `Quot.sound`. The other probability arguments, compactness, race estimates and limiting claims are handwritten. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-feedback.py
file="$PWD/metrics/information-dec20/i20-value-feedback.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

For general dependent rows the regularized test remains available. Reopen the single-letter gap on a necessary common feedback kernel across priors with the same observation law, or a block construction bypassing it. The tagged threshold (6) uses vanishing error. Equation (5) alone does not establish (6) at fixed positive error.
