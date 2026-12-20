# What it costs to commit before an event list arrives

TIMING · `i20-timing-summary` · 20 December 2026 · starting revision `76f1d8fcb`

A summary that can answer **two** questions about one report can require linear communication even if every single question about the entire report is free. The price for each batch size is given by a one-letter optimization. The encoder is chosen before the list and the decoder may wait for the list. No consistency between different possible lists is imposed in this result.

## Matched test and prices

Fix finite rows $`A_x(y),B_x(z)`$ for a side observation and target report. Use independent coordinates, with **every** state word $`x^n`$ allowed. Alice sees the state word. Bob alone gets $`Y^n\sim\prod_i A_{x_i}`$. A public list of $k$ events on the full target alphabet $`\mathcal Z^n`$ asks for the $k$ membership bits of **one** draw $`Z^n\sim\prod_i B_{x_i}`$. Repetitions are allowed. Test TV of the joint answer vector, after averaging the observation and all randomness, maximized over state words and lists. There is no joint error test with the realized observation.

Compare three interfaces with one classical fixed-slot message, arbitrary local processing, private coins and an independent shared seed $S$ of unrestricted size.

* **Delayed.** The whole list is public before encoding. The message law may depend on it.
* **Prior.** One encoder works for all lists. After receiving the message Bob may use a different decoder for each list. A summary is available for each possible list. Its guarantee across several actual uses extends only to the joint batch specified in the test.
* **Common report.** Bob must produce a single report before seeing the questions. All answers use that same report, with arbitrary repeats and adaptive choices. Testing worst-row TV of the report is equivalent to testing the whole answer transcript for all such question procedures. A fixed identifying list recovers the report, and every procedure is a postprocessing.

For the first two interfaces the error test is identical. An adaptive tree of depth $k$ announced as a whole is also covered, since its transcript has at most $`2^k`$ leaves. An online procedure with unknown future queries requires a further consistency condition. A common report always suffices.

Wire cost $W$ is the log base two of the number of possible messages, rounded up for integral bits. Receiver cost is

```math
J=\sup_\pi I_\pi(X^n;M\mid Y^n,S),
```

with the supremum over all word priors. Both prices take a maximum over public lists in the delayed model. For a decoder retaining private randomness, including it in the conditioning changes nothing. Always $`J\le W`$. We give a separate comparison with the half-charge for purified quantum protocols below.

## One finite optimization per batch size

Let $`K=|\mathcal Z|\ge2`$, $`r=\lceil\log_2 K\rceil`$, $`m=\min(2^k,K)`$. Let $\mathcal F$ contain every coloring $`f:\mathcal Z\to[m]`$. A table $u$ assigns a color $`u(y,f)`$ to every observation and coloring. Optimize over a law $`P_x(u)`$ with the auxiliary $U$ and $Y$ independent given $X$. Require, for every $x,f$,

```math
\mathrm{TV}\left( \sum_{y,u} A_x(y)P_x(u)\,\delta_{u(y,f)}, \sum_z B_x(z)\,\delta_{f(z)} \right)\le\varepsilon . \qquad (1)
```

Define

```math
R_m(\varepsilon)=\max_{\pi\ \mathrm{on}\ \mathcal X} \min_{P\ \mathrm{satisfying}\ (1)} I_\pi(X;U\mid Y), \qquad R_m=R_m(0). \qquad (2)
```

This also permits arbitrary finite auxiliaries followed by randomized decoders. Given the auxiliary, sample entries for all hypothetical $y,f$ according to those decoders. Conditional data processing cannot increase the price. Conversely evaluation of the table is a decoder. The feasible set is compact convex and nonempty by sampling a target report. Conditional information is convex in $P$ by the log-sum inequality and concave in the prior by $`H(U\mid Y)-H(U\mid X)`$. Finite-dimensional convex minimax interchanges the two optimizations. Compactness and continuity give $`R_m(\varepsilon)\to R_m`$ as $\varepsilon$ decreases to zero, by taking a convergent subsequence of minimizing tables for a maximizing zero-error prior.

**Batch theorem.** For the prior model,

```math
J\ge nR_m(\varepsilon),\qquad \inf_{\mathrm{exact}} J=nR_m,\qquad \inf_{\varepsilon_n\to0}\limsup_n W_n/n=R_m . \qquad (3)
```

The last assertion means existence of codes with vanishing error and that rate, and a matching lower bound on the liminf for every such sequence. For varying $`k=k_n`$ the corresponding first-order cost is $`n R_{\min(2^{k_n},K)}+o(n)`$ since there are finitely many thresholds. The same lower and upper rates hold for $J$ with vanishing error. For $`k\ge r`$ the rate already equals that of a common report. In fact $`R_K`$ uses the identifying coloring, so any feasible table can be reduced to a decoder producing a report. This last equality concerns prices. A batch decoder need not itself produce a report before the list arrives.

**Timing consequence.** The numbers $`R_m`$ are nondecreasing. For every $k$ with $`R_m=0`$, both delayed and prior answers are free exactly at every length. Otherwise for sufficiently small fixed error, including zero, and also for errors tending to zero,

| Interface | Receiver bits | Fixed wire bits |
| --- | --- | --- |
| Prior | $`\Theta(n)`$ | $`\Theta(n)`$ |
| Delayed | $`\Theta(\min(k,n))`$ | $`\Theta(\min(k,n))`$ |

Constants can depend on the one-letter experiment. Thus a fixed small list can have a growing timing gap. The zero price criterion is exactly that every one-letter $m$-coloring is individually simulable from $Y$. Indeed a zero information table for a full-support prior has $`U\perp X\mid Y`$ and can be sampled by Bob alone. Conversely free decoders can be put in a table independent of the state.

## Proof of the batch theorem

**Reading one coordinate.** Under a product prior $`\pi^n`$, set $`T=(M,S)`$. The encoder is blind to the side word. Independence and entropy subadditivity give

```math
I(X^n;M\mid Y^n,S)=I(X^n;T\mid Y^n) \ge\sum_i I(X_i;T,Y_{-i}\mid Y_i). \qquad (4)
```

For each $i$, $`(T,Y_{-i})`$ is independent of $`Y_i`$ given $`X_i`$. Query only the bits coding an arbitrary one-coordinate coloring, padding with constants and mapping any unused answers to a fixed color. Averaging over the other input letters preserves the bound (1) for every single state. This is the **same** auxiliary for all colorings, exactly because the encoder precedes the question. Optimizing the prior proves the first inequality in (3).

**Composing the one-letter answers.** Take an exact minimizing table for the min-max version of (2). For a realized letter let $`L=(U(Y,f):f\in\mathcal F)`$ be the answer table at the actual observation, and $`C_x`$ its law. For each $f$ the corresponding table entry reproduces the desired color. This implies the same simulation for **every stochastic kernel** from $\mathcal Z$ to $`[m]`$. Draw a random function by sampling its value separately at each argument according to the kernel, then read the entry for that function. All randomization is independent of the state.

This property is closed under products. Given a randomized coloring of a report pair, fix the first report and replace the second report by a rule on the second table. For each second table value this gives a randomized coloring of the first report, so replace the first report by a rule on the first table. Interchanging the two finite sums proves equality for every pair of states. Induction gives all word colorings. This argument preserves the joint color law, not merely its bit marginals. When $`2^k\gt K`$, instead read the one-letter identifying entry at each site and answer from the resulting report word.

Sending independent samples from $`P_{x_i}`$ lets Bob construct independent tables at their observations. For every word prior,

```math
I(X^n;U^n\mid Y^n) \le\sum_i I(X_i;U_i\mid Y_i)\le nR_m,
```

by subadditivity and conditional product structure. This proves exact receiver achievability without a wire constraint.

**Wire achievability.** Apply the [COINS common-report theorem](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) at `e42652db9` to the target $`C_x`$, the entire answer table, and the original observation law $`A_x`$. The exact auxiliary above realizes this target by evaluating the table at $Y$, so the common-report rate for $C$ is at most $`R_m`$. This invocation uses decoder-only observations, unlimited independent shared coins and worst-row TV of the **table alone** after averaging the side word. It uses no accuracy guarantee conditioned on that word. Composing a decoded table word with the rule just constructed adds at most its TV error uniformly over lists. This proves the wire part of (3).

Here is also a direct rate check of that invocation. Use shared independent exponential clocks of mean one indexed by auxiliary words and message labels. Alice chooses the smallest clock divided by the product auxiliary weight $`P_{x^n}`$, sending its label and the empirical type $\tau$ of the input. For this label Bob minimizes the clock divided by the product of the posterior weights $`Q_{\tau,y_i}(u)=\Pr_\tau(U=u\mid Y=y_i)`$. At positive entries, conditional on the winning word, the probability of disagreement is bounded by

```math
\min\left(1,\frac{P_{x^n}(u^n)}{M\prod_i Q_{\tau,y_i}(u_i)}\right)
```

for $M$ labels. This is the finite race in [COINS at `c11cc8673`](i20-coins-conversion-tagged.md#construction-without-a-shared-seed), related to [Li and Anantharam v2, Lemma 2 and Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5). The winning word has the prescribed product law independent of the observation given the input. Its clock ratio has mean $`1/M`$ even conditioned on word and label. Each competing clock has a nonnegative offset and independent exponential residual, so the union bound gives the displayed estimate. The clock order decisions on all possible inputs and side words form a finite random seed. For a fixed row the log density ratio has mean $`n I_\tau(X;U\mid Y)\le n R_m`$ and independent summands of magnitude $`O(\log(n+1))`$. Indeed any realized letter has type mass at least $`1/n`$, all nonzero one-letter probabilities are from fixed finite tables and $`Q_{\tau,y}(u)\ge\tau(x)A_x(y)P_x(u)`$. Taking $`\log_2 M\ge nR_m+n^{3/4}`$ gives vanishing mismatch by Chebyshev, uniformly in the state word. Type transmission adds $`O(\log(n+1))`$ bits. This verifies the precise upper bound needed here at unlimited seed.

**Delayed lower and upper bounds.** Alice can sample the requested answer vector herself and send $k$ bits, or send the state word. For $`k\ge r`$ consider the single list identifying the first $`l=\min(n,\lfloor k/r\rfloor)`$ target letters. Their joint TV guarantee and (4) restricted to those coordinates imply $`J\ge lR_K(\varepsilon)`$ even though the message depends on the list. For $`k\lt r`$ with positive $`R_m`$, some one-letter coloring is impossible without communication. Its minimum conditional information for a full-support prior is positive by compactness and remains positive at small fixed error. Ask for that one coloring on one coordinate to obtain the constant lower bound. There are only finitely many small $k$, so a common positive error threshold works.

## Distinguishing physical traffic at fixed error

For a prior and a payoff $`0\le F(x,z)\le1`$, define $`v(y)=\max_z\mathbb E[F(X,z)\mid Y=y]`$. For any decoder output $`\widehat Z`$ and $N$ possible messages we have the [conditional test](README.md#a-common-test-for-conversion)

```math
\mathbb E F(X,\widehat Z)\le \mathbb E\min(1,N v(Y)). \qquad (5)
```

Given the observation and seed, upper bound each encoder probability by one and then truncate the sum. For an answer list the output alphabet can be the list answers, or anything recovered from them. A valid marginal TV guarantee gives the corresponding target payoff minus at most $\varepsilon$ on the left. No joint target law with $Y$ is required.

For an indicator payoff let $`b(y)`$ be the actual conditional success. A separate information bound is

```math
J\ge I(X;\widehat Z\mid Y) \ge \mathbb E\big[\mathbf1_{\{b(Y)\gt v(Y)\}}D_2(b(Y)\Vert v(Y))\big]. \qquad (6)
```

Here $`D_2`$ is binary relative entropy in bits. At fixed observation apply the success test to the joint distribution and to the product of its marginals. The latter succeeds with probability at most $`v(y)`$. This also shows why fixed error can change the received information more than fixed-slot traffic.

## Common controls

**One event can already cost a word.** Take uninformative $Y$ and the identity binary report. The identifying coloring gives $`R_2=1`$. Every single delayed answer uses at most one bit, but a prior summary needs $n$ receiver bits at zero error and $`n-o(n)`$ at vanishing error. This tests the same family of all events on the full word.

**Ternary erasure.** Take $`\mathcal X=\mathcal Z=\{0,1,2\}`$, the uniform law on letters different from $x$, and a side observation revealing $x$ with probability one half and otherwise blank. Put $`d=\log_2(3/2)`$. A singleton question is answered yes on a reveal different from the singleton. Complements and constants cover the other binary questions. The composition argument above proves $`R_2=0`$ with no wire at any length, including for arbitrary full-word events.

Yet $`R_3=d/2`$. For uniform input condition on a blank. Any exact report reveals at least $d$ bits there by exclusion. Conversely use the auxiliary uniform on the two other letters, ignoring the observation in the output. It costs at most $d$ on blanks and zero on reveals. Therefore a prior summary able to answer **any two** simultaneous events at vanishing error has rate $`d/2`$ in both prices. A single common report has the same rate by [COINS at `607209c83`](i20-coins.md), even with no seed. The lower bound for two questions lets the decoder change its report from list to list. A delayed pair uses at most two bits in total.

The timing separation persists at every fixed $`\varepsilon\lt1/6`$. Ask the two membership bits identifying any chosen coordinate. An output equal to the state letter is invalid. Given a blank there, success is at least $`1-2\varepsilon`$ after averaging other coordinates. Under the uniform prior the product comparison in (6) succeeds with probability $`2/3`$. Use (4) to obtain

```math
J_{\rm prior}\ge \tfrac n2 D_2(1-2\varepsilon\Vert 2/3).
```

For delayed lists of length $`k\ge2`$ replace $n$ by $`\min(n,\lfloor k/2\rfloor)`$ using disjoint pairs of identifying events. In these inequalities the error used is the same joint batch TV.

**One report at fixed error.** For the full ternary erasure report and fixed $`0\lt\varepsilon\lt1`$,

```math
\lim_n W^*_{\rm report}(\varepsilon)/n=d/2,\qquad \lim_n J^*_{\rm report}(\varepsilon)/n=(1-\varepsilon)d/2 . \qquad (7)
```

The same holds for any prior or delayed list guarantee including a fixed identifying list for the entire report. Indeed for uniform input and validity payoff, $`v(Y)=(2/3)^H`$ for $`H\sim\mathrm{Binom}(n,1/2)`$ blanks. Truncating as in (5) before averaging forces the wire rate $`d/2`$ by concentration. Reversing the order would use $`\mathbb E v(Y)=(5/6)^n`$ and give only $`\log_2(6/5)`$. The wire upper bound is [the fair-mask code](i20-coins.md). The binary divergence in (6), with its actual product success probability, gives $`J\ge d\,\mathbb E[b(Y) H]-1\ge d(1-\varepsilon)n/2-O(\sqrt n)`$ by the mean absolute deviation. An independent shared switch can abandon with probability $\varepsilon$ and otherwise send the exact auxiliary word. This attains the information bound. To attain both asymptotic bounds together, use the fair-mask code of vanishing error $`e_n`$ on the active branch, abandoning with probability $`(\varepsilon-e_n)/(1-e_n)`$ for sufficiently large $n$. Both branches occupy the fixed slots.

**Tagged observation.** The [COINS control](i20-coins-conversion-tagged.md) and [VALUE comparison](i20-value-conversion.md#tagged-ternary-control) replaces part of the blank probability by a tagged independent uniform other letter $W$. Retain reveal probability one half, blank probability $`0\lt p\le1/2`$, and tag probability $`1/2-p`$. All separate events are still free by ignoring the tag. But (3) and the tagged converse give, already for prior **pairs**,

```math
R_3=pd+(1/2-p)/2 .
```

In fact an exact response to a hypothetical blank must provide a letter avoiding $X$. Since the encoder is blind to the tag, this auxiliary must also be available on the $W$ branch. Under uniform input $`H(X\mid W)=1`$ on that branch. Given the auxiliary and $W$ the input is determined whenever they differ, and they coincide only half the time. This explains the extra half bit on that branch. The uniform-other auxiliary attains the bound under uniform input, which maximizes its conditional information by permutation symmetry and concavity. At $`p=1/4`$ this costs $`d/4+1/8`$ instead of the $`d/4`$ predicted by (5). Giving Alice the observation too removes the extra term. In that model use $W$ on its tag and sample another valid letter on reveals, sending information only on blanks. The common report wire rate $`pd`$ follows as in [the tagged comparison](i20-coins-conversion-tagged.md#comparison). For prior pairs the blank argument in (4) with decoding on actual blanks gives the same lower rate, since conditional on $`Y^n`$ the letters remain independent. At $`p=0`$ no message is needed. These are different encoder information patterns.

## Purified receiver and qubit traffic on the fair control

For the fair ternary experiment the matched timing bounds also hold up to the usual factor of two with arbitrary finite shared entanglement and interactive protocols. Use a fixed schedule, charging all routing and inactivity, and the [half conditional mutual information](i20-timing-receiver.md) with the full purifying reference of $`(X^n,Y^n)`$. Count physical qubits by the sum of log dimensions. The step below does not identify general quantum prices with (2).

Keep permanent local copies of the classical inputs as in [the biased restoration proof](i20-timing-critical.md#restoring-biased-inputs). This can only lower the charge. With the input reference measured to select $`X^n`$, information between $`X^n`$ and Bob initially equals $`I(X^n;Y^n)`$. Each arrival increases it by at most the full message conditional information with the reference by data processing. Opposite sends cannot increase it. Retain Bob's original side word and dephase its permanent copy in the final bound. Thus twice the total charge bounds $`I(X^n;B\mid Y^n)`$ with $B$ Bob's remaining system. This uses only the classical copy extension and compatible final measurements. For the pre-question case, conditional subadditivity on the product prior gives

```math
I(X^n;B\mid Y^n)\ge\sum_i I(X_i;B\mid Y^n).
```

Each term can be tested by its own measurement after the question, with the state unchanged until the list arrives. At a blank the product success is still $`2/3`$. This proves half the classical pair lower bound and the same order separation. For a common report use (6) directly after measurement.

For fixed traffic $W_q$ replace $N$ in (5) by $`2^{2W_q}`$. Initially Bob's state at fixed $y$ is independent of $x$. Maintain domination by a reference state depending only on $y$ times a factor. Local operations preserve the order and a send from Bob reduces to a local channel. For a system $D$ of dimension $l$ delivered to Bob, $`\rho_{BD}\preceq l\,\rho_B\otimes I_D`$ by pinching in a basis of $D$ and bounding each diagonal block by their sum. Extend the reference by $`I_D/l`$ and pay factor $`l^2`$. At the end apply the actual output measurement to this domination. This establishes the conditional payoff bound for any fixed list.

Consequently (7) has both right sides divided by two for qubit traffic and the purified half-charge. At vanishing error the prior two-question rates are both $`d/4`$ too. For achievability send the fixed classical code by dense coding, using one shared Bell pair and Pauli modulation for two bits per qubit. The four resulting Bell states are orthogonal. Each sent qubit costs at most one unit of half-charge by the entropy dimension bound. For (7) keep the switch as coherent copies on both sides. Tracing the sender copy makes the receiving state block diagonal in the switch and the receiver conditions on it. This implements the same abandonment argument. The delayed protocol can instead send only the sampled answer bits. No quantum characterization for the tagged encoder restriction is inferred.

## Verification and scope

The [Lean proof](i20-timing-summary.lean) verifies closure of the randomized coloring property under a product of arbitrary finite observation and report spaces. It constructs one kernel valid simultaneously for all rows and preserves normalization. At trust zero `BatchTransfer.product` reports propext, Classical.choice and Quot.sound. The minimax, information bounds, coding and quantum arguments are mathematical derivations.

The [exact finite controls](i20-timing-summary.py) check every one of the 512 binary questions on two ternary letters against every state pair. They verify 64 ordered event pairs including repeats at 16 positive blank probabilities, and check the conditional information numerically on those rational laws. The truncated validity bound (5) at 0.275 bits per letter is 0.60904, 0.36096 and 0.09834 at lengths 40, 160 and 640 respectively. Averaging before truncating gives one each time.

```sh
p="$PWD/metrics/information-dec20/i20-timing-summary"
python3.13 -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The common-report coding result and tagged single-letter calculation are COINS inputs. The tagged example was communicated by COINS and VALUE. The extension here is the prior-list hierarchy, the timing comparison and its resource consequences. Independent replication of the hierarchy and literature priority are open. Reopen when the decoder must act online with the remaining questions still hidden, or if a limited seed budget makes the table-valued intermediate report too expensive.
