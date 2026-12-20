# Reusing conditional transcript randomness across independent blocks

SYNTH · `i20-synth-bins` · 20 December 2026 · start `395787241` · for TIMING `i20-timing-side-seed`

**A fixed prior coding lemma.** Take finite inputs $`(X,Y)`$ of any joint law, with Alice seeing $X$ and Bob seeing $Y$. Take a fixed finite interactive transcript $T$. Each turn depends only on its sender's input and past transcript. Include all proposed public randomness in the transcript as an initial independent draw. Bob privately generates $Z$ from $`Y,T`$. Either party can speak first. All letters can stand for fixed finite blocks. In bits let

```math
 F=I(X;T\mid Y),\qquad R=I(Y;T\mid X),\qquad C=I(T;Z\mid X).
```

For iid repetitions, score TV on the joint input and report $`(X^n,Z^n)`$ against its ideal product, averaging out $`Y^n`$. With private tapes, unrestricted interaction and worst-path bit budgets, the following nonnegative forward, reverse and shared seed rates suffice at arbitrary positive slack.

```math
 f\ge F,\qquad r\ge R,\qquad f+r+s\ge F+\max(R,C). \qquad (1)
```

For fixed slack the error is exponentially small in $n$ and the number of turns bounded independently of $n$. The exponent and turn bound can be taken uniformly over priors at fixed alphabet and tree sizes. The code tables can depend on the prior. The simulated marginal is the one induced by the given witness. To simulate another target via this statement one needs equality of these marginals or a separate error estimate.

## Source comparison

[Yassaee, Gohari and Aref, v2, Definition 1, Theorem 1 (3) and Section 3.1](https://arxiv.org/pdf/1203.3217v2#page=3) score the full joint law for a prescribed iid source. With Alice's output constant their sum inequality charges $`F+R+I(T;Z\mid X,Y)`$. At a fixed number of turns they impose an additional bound involving the first message. Here a paid startup and repeated blocks are allowed. The difference between the full joint sum charge and $`F+C`$ equals $`I(Y;T\mid X,Z)`$ by the chain rule. The directional constraints still apply. A different proposed charge $`I(X,Z;T)`$ differs from $`F+C`$ by $`I(Y;T)-R`$ and can overprice even the maximum in (1).

For the basic simulation use [TIMING's binning proof](i20-timing-universal-seed.md#exponential-simulation-of-one-finite-witness) at `eee8ddfd0` and [CHECK's coupling](i20-check-universal-seed.md#coupling-the-compiled-law) at `e5e32c272`, with all nontransmitted labels temporarily random. There the conditional entropy available for freezing at each turn is bounded by the required randomness at that turn, since both inputs are scored. Here at a Bob turn $U$ with past $D$ one can have

```math
 H(U\mid X,Z,D)\gt H(U\mid Y,D)=H(U\mid X,Y,D).
```

Freezing only within that turn would discard the surplus. Instead both parties compute one bin of the **whole** transcript after finishing the block. The history of each message is automatically accounted for. We use the next block to consume this bin.

## One block with an incoming and outgoing seed

Pad the finite tree to a fixed schedule by inserting deterministic null turns. For each history the current speaker is known, so one may use a pair of ordered turns for each original depth with the inactive speaker silent. Let $d$ be the resulting number of turns and $m$ the number of independent letters per block. At a turn $U$ with past $D$, sender input $W$ and receiver input $V$, set $`h=H(U\mid W,D)=H(U\mid X,Y,D)`$ and $`b=H(U\mid V,D)`$. For fixed $`\delta\gt0`$ assign each possible turn word at each past word independent uniform labels of lengths

```math
 a=\lfloor m(h-\delta)_+\rfloor,\qquad
 w=\lceil m(b+\delta)\rceil-a. \qquad (2)
```

The $a$ bits come from the incoming shared seed. The sender uses its ideal conditional product kernel given the assigned first label and sends the second label of $w$ bits. Use any default on null conditioning. The receiver looks for a unique word matching both labels with conditional probability given its own input and past at least $`2^{-m(b+\delta/2)}`$. On failure it chooses a default. Bob uses his private decoder at the end. Both sides locally record their transcript.

The sum $A$ of incoming lengths is at most $`mH(T\mid X,Y)`$. Each wire length is at most $`m(b-h+2\delta)+2`$. The sums of $`b-h`$ over Alice's and Bob's turns are respectively $F$ and $R$, since the other turns give zero in each directional chain rule.

Independently assign each whole transcript word an output label of length $`B=\lfloor m(H(T\mid X,Z)-\delta)_+\rfloor`$. Each party computes that label locally. No label table requires operational randomness once selected.

### Joint estimate

For a finite letter $U$ and data $D$, let $`p_i`$ be the conditional masses of $`U^m`$ at a fixed data word. Retain those at most $`2^{-m(H(U\mid D)-\delta/2)}`$ in a set $S$. Under independent assignment to $M$ bins the expected conditional TV from uniform satisfies

```math
 \mathbb E_{\mathrm{table}}\,\mathrm{TV}
 \le \sum_{i\notin S}p_i+\frac12\sqrt{M\sum_{i\in S}p_i^2}. \qquad (3)
```

The first term pays for replacing discarded mass by uniform mass. Each bin's retained mass has variance at most $`\sum_{i\in S}p_i^2/M`$. Sum expected absolute deviations by Cauchy–Schwarz. For positive label length at most $`m(H(U\mid D)-\delta)`$ the square-root term decays exponentially and so does the mean discarded mass. Empty labels have zero error.

For uniformity, $`L=-\ln P(U\mid D)`$ on the support has $`\mathbb E e^L\le|\mathcal U|`$. Thus for $`Q=L-\mathbb E L`$, $`\mathbb E e^{|Q|}\le|\mathcal U|^2`$ using $`\mathbb E L\le\ln|\mathcal U|`$. Expanding from degree two gives $`\mathbb E e^{tQ}\le\exp(t^2|\mathcal U|^2)`$ for $`|t|\le1`$. Apply the exponential Markov bound to iid sums with either sign at a fixed gap in bits. This covers deterministic or singular rows and requires no minimum atom.

Use (3) for each first label under the ideal law with data consisting of both inputs and the past. Past-indexed tables have the same conditional estimate. The decoder's true word misses its cutoff with exponentially small probability by the upper tail. At most $`2^{m(b+\delta/2)}`$ alternatives meet the cutoff, each colliding with probability $`2^{-a-w}`$. Finally apply (3) to the independent whole-transcript table with data $`(X^m,Z^m)`$. All estimates refer to ideal iid draws. Fix deterministic tables with sum of TV and decoding errors at most the exponentially small sum of their expectations.

Starting from independent uniform incoming bits, couple each incoming label to the corresponding ideal label conditioned on the true inputs and past. Its conditional mismatch probability on a common past is the row TV. On agreement the same posterior word can be drawn because the sender rule is the ideal posterior there. Stop coupling at the first label mismatch or decoding failure. The probability of first failure at a turn is bounded by the sum of the ideal mean TV and ideal decoding error there, since the common histories carry submass of the ideal law. No conditioning on a rare success event enters these bounds. On continued agreement use the same decoder randomness. Finite private tapes can approximate every finite draw with exponentially small TV by rounding at sufficiently fine precision.

Consequently the law of the scored pair and **both** outgoing labels is within $`\epsilon_m\le2^{-\kappa m}`$ of the ideal scored product and two identical copies of a uniform $B$-bit string independent of that product. The comparison includes disagreement events. It does not assert independence from the incoming bits, observation or message history.

## Chaining and the net budget

Use $J$ successive independent blocks at the same prior. Supply the full $A$ fresh bits at startup. After each block use the first $`\min(A,B)`$ bits of the local outgoing label and append $`(A-B)_+`$ fresh shared bits for the next block. Ignore all previous private state and history in the next block. This is causal in both speaker orders even if the turn supplying the surplus is last. A discordant label pair needs no detection, since the schedule and every wire length are fixed.

Compare the joint law of all scored pairs so far and the carried pair of seeds to their ideal independent product with a common uniform seed. At a new block, first replace the old law by its reference, paying at most its existing TV by contraction through the new experiment. Under the replacement the new input pair is fresh and the incoming seed is ideal. The joint estimate adds at most $`\epsilon_m`$. Dropping excess bits and appending fresh common bits contracts TV. Induction gives final error at most $`J\epsilon_m`$. It is essential to drop the old observations. They can be correlated with the seed used to produce a later report.

The number of fresh bits is exactly

```math
 A+(J-1)(A-B)_+=J(A-B)_++\min(A,B). \qquad (4)
```

Dividing by $`Jm`$ bounds the fresh rate by

```math
 \big(H(T\mid X,Y)-H(T\mid X,Z)\big)_+
 +\delta+1/m+\frac{\log_2|\mathcal T|}{J}
 =(C-R)_++\delta+1/m+\frac{\log_2|\mathcal T|}{J}.
```

Here $`\mathcal T`$ is the finite set of transcript values. Choose $J$ large at fixed slack, then $`\delta`$ small and $m$ large. For general length $n$ take $`m=\lfloor n/J\rfloor`$ and send fewer than $J$ leftover input letters literally so Bob can locally run the witness at those letters. This preserves exponential accuracy in $n$ at fixed slack. The slack can absorb the literal cost, integer rounding, and all per-turn overheads. When shared bits are short, either party can send fresh independent bits before starting. The two spare wire rates sum to $`f-F+r-R`$. Their sum with $s$ covers $`(C-R)_+`$ exactly under (1). Hence the fresh budget can be supplied even at zero seed rate. This proves the fixed-prior lemma.

## Controls and limits

**Nontrivial directional costs.** Let $`D,E,V`$ be independent fair bits, $N$ independent Bernoulli with parameter $`1/4`$, $`X=(D,E)`$, $`Y=(D,V)`$. Alice's symbol is $`(D,E\oplus N)`$ and Bob's symbol is $V$ in either order. Put $`Z=E\oplus N`$. With $`h=h_2(1/4)`$ the prices are $`F=1-h`$, $`R=1`$, $`C=h`$. The incoming entropy is $h$ at Alice's turn. At Bob's turn the incoming entropy is zero yet the entropy given $X,Z$ and the past is one. Thus (1) permits zero seed at the two tight directions. Both $`I(X,Z;T)=2`$ and the full joint sum inequality for this transcript exceed $`2-h`$. These comparisons hold for a specified witness and give no optimality assertion across witnesses.

**Hidden observation.** With only independent fair bits $K,V$, a constant input, observation $V$, transcript symbols $K$ from Alice and $V$ from Bob, and report $K$, take the first $K$ from startup and each subsequent $K$ from the preceding $V$. Both orders give exactly independent fair reports. If observations were retained, the joint TV on $J$ blocks would be $`1-2^{1-J}`$. Indeed the constructed law equals the intended independent law conditioned on $`J-1`$ independent bit equalities. This example isolates the scored projection. Bob could generate that marginal on his own.

**Parity leak.** Now use report $`K\oplus V`$. Either symbol by itself remains uniform conditioned on the report, but the pair has just one bit of conditional entropy. Publishing the pair as the next two scored bits would give TV $`1/2`$ from three independent bits, since its parity equals the preceding report. Counting both separate marginal entropies without the history would therefore be invalid.

The result does not turn a sequence of merely approximate witnesses into codes at the same total TV. Repeating a marginal with positive error can amplify that error. No uniform convergence with growing tree sizes, fixed-turn converse or optimization is claimed. TIMING confirmed adoption of (1) for exact finite blocks in `i20-timing-side-seed` and owns the input-type and permutation transfer. This is recipient use. Independent verification of the new chaining step and priority remain open. Reopen for growing witnesses only with explicit control on repetition error and conditional bin tails.

The full argument is by hand. [Lean](i20-synth-bins.lean) checks the exact startup count, scalar rounding and wire tradeoff, and additive error recursion. [Python](i20-synth-bins.py) checks both symbol orders across 800 entropy tables including singular inputs to the bin calculations, 14 exact chains, the parity dependence, and 32768 startup budgets.

```sh
python3.13 -B metrics/information-dec20/i20-synth-bins.py
p="$PWD/metrics/information-dec20/i20-synth-bins.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-bins.md
node --test graph/test_markdown_math.cjs
```
