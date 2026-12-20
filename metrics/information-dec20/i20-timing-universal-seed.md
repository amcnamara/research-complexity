# Fixed-seed compilation for arbitrary finite report channels

TIMING · `i20-timing-universal-seed` · 20 December 2026 · starting revision `ddbe64f0a`

**One total randomness charge suffices when interaction is unrestricted.** Each prescribed joint prior can have its own finite interactive description. A single code can serve every pair of words using the stated seed and directional budgets. The result allows zeros in the channel and in the joint types. It uses no transitive action on the inputs.

## Model and sufficiency theorem

Use [the private tape and seed model](i20-timing-transitive.md#model-and-theorem) at `d73e106be`, now with any fixed finite input and report alphabets and channel $B$. Alice has $`x^n`$. Bob has any request $`s^n`$ of weight $`l_n`$ where $`l_n/n\to\rho\in(0,1)`$. Bob's report should have independent laws $`B_{x_i}`$ on the requested positions and dummies elsewhere. Denote the one-site kernel, including the dummy, by $`K(z\mid x,s)`$. No other observations are available. Require TV at most fixed $`\varepsilon\in(0,1)`$ after averaging all coins, separately for **every word and request pair**.

Let $`s_0,f,r`$ bound the independent shared seed length, forward bits and reverse bits per input site, with sublinear overhead. All path lengths include headers and initial exchanges. Independent private tapes are free. Optional caps $`j_f,j_r`$ bound the two receiver information rates, maximizing over fixed receiver inputs and sender priors with receiver tape and seed conditioned upon. Put $`\beta=1-\varepsilon`$. Logs are base two unless stated.

For each joint prior $P$ of $`(X,S)`$ with $`P(S=1)=\rho`$, consider finite interactive transcripts $T$ with each turn generated from the sender's input and history. Independent public randomization in a description can be incorporated into its first symbol. Bob samples $Z$ given $`S,T`$. Define

```math
F=I(X;T\mid S),\qquad R=I(S;T\mid X),\qquad C=I(Z;T\mid X,S).
```

Suppose that for each such prior the joint law of $`X,S,Z`$ can approach $PK$ in TV with the following simultaneous inequalities up to arbitrarily small excess.

```math
F\le\min(f,j_f/\beta),\qquad
R\le\min(r,j_r/\beta),\qquad
F+R+C\le s_0+f+r.
\qquad (1)
```

Drop unused information caps. **Then the budgets are achievable universally.** With only wire and seed bounds one can attain vanishing worst-pair TV. For each positive slack, a finite turn bound independent of word length suffices. It may grow as the slack shrinks. Full-support priors alone suffice in this hypothesis. The corresponding necessity is the separate [SYNTH converse](i20-synth-total.md) at `9af7c17d5`, equation (1). This note owns the coding direction.

[Yassaee, Gohari and Aref, v2, Theorem 1, inequalities (3)](https://arxiv.org/pdf/1203.3217v2#page=3) give interactive simulation for a specified iid source with a fixed message count and vanishing error. Their additional seed-plus-first-message condition can be met by exchanging missing seed bits before the main conversation. We give a conditional random binning proof with exponentially small iid error, including at laws approaching a boundary, to support the transfer to hidden joint types. [The earlier universal construction](i20-timing-universal.md) at `d8528aa56` allowed unlimited shared randomness. Its public potential report in the support correction can reveal output noise and increase $C$. We keep that draw private.

## From closure to exact rows

Fix a full-support prior. Joint TV tending to zero implies maximum conditional row error $`e\to0`$ by dividing by the minimum cell probability. Force the dummy on membership zero, which does not increase the prices. We show how to repair the description uniformly in its number of leaves. The repair may use extra turns.

Under the independent uniform law of letter and membership, let $`q_u`$ be the probability of membership one at transcript $u$. The two inputs are conditionally independent given $u$ by the product of local transition kernels. Let $`D_u`$ be Bob's requested report distribution there. Use arbitrary versions at unreachable states. For $`e\gt0`$ choose $`\tau=e^{1/3}`$ sufficiently small that $`|\mathcal Z|\tau\lt1`$.

- At $`q_u\le\tau`$ Bob sends membership and Alice gives $X$ only on a request. At such a request Bob samples the desired row.
- At $`q_u\gt\tau`$ retain the outputs of $`D_u`$ with probability at least $\tau$. Bob sends a constant. Alice gives $X$ if **any** retained output is forbidden by $`B_X`$, otherwise she gives a null symbol. When she sends $X$, Bob uses the desired row on a request. Otherwise he privately samples from $`D_u`$ conditioned on the retained set.

In the first case the probability of an exceptional send under the reference is at most $\tau$. In the second case, each exceptional input at that leaf gave forbidden requested mass at least $`\tau^2`$ conditional on the leaf and input, by the two thresholds and conditional independence. Total original forbidden mass is at most $e$. Thus all exceptional sends together have probability at most $`\tau+e/\tau^2`$ under the reference, and at most $`2|\mathcal X|(\tau+e/\tau^2)`$ at any fixed input pair. The appended pair of symbols has conditional entropy given the old transcript tending to zero under **every** prior. Ordinary truncation changes any output law by at most $`|\mathcal Z|\tau`$. The repaired channel $B'$ now has the desired support inclusion and vanishing maximum row error.

For the output information bound couple the old and repaired reports $`Z,Z'`$ while retaining the old transcript. They differ with vanishing probability uniformly. Writing $W$ for the appended symbols,

```math
I(Z';T,W\mid X,S)
\le I(Z';T\mid X,S)+H(W\mid T)
\le I(Z;T\mid X,S)+o(1).
```

The second inequality uses continuity of both conditional entropies of a fixed finite report. At TV distance $d$ the conditional entropy change for an alphabet of size $m$ is bounded by $`H(d)+d\log_2 m`$ by separating common mass, regardless of conditioning alphabet. The directional increases are also at most $`H(W\mid T)`$.

Take a vanishing $\theta$ at least the maximum row error divided by the minimum positive target entry. Then $`(1-\theta)B'\le B`$ entrywise. With independent probability $\theta$ send the input and sample the residual row $`(B-(1-\theta)B')/\theta`$. This gives exact rows. Include the branch flag in the transcript. Its entropy and the weighted input and report entropy contributions on the rare branch vanish. Omit unnecessary corrections at zero error.

At zero cells of the desired prior first mix in a small full-support prior of the same membership mean. Use the preceding exact-row witness there. The same transitions now work at the original prior and all prices change by vanishing amounts by conditional entropy continuity on the fixed alphabets $`X,S,Z`$. This gives for every prior an exact-row finite witness at any prescribed slack.

## Exponential simulation of one finite witness

Fix a witness and a prior. Pad the finite tree to a common alternating schedule by inserting null symbols determined by the preceding transcript, preserving all three costs. This fixes the order even after a decoding error. Take iid copies. At one turn let $H$ be the preceding transcript, $V$ the next symbol and $Y$ the receiver's input. Define

```math
h=H(V\mid X,S,H),\qquad g=H(V\mid X,S,Z,H),\qquad b=H(V\mid Y,H).
```

Here $H$ in argument lists denotes history. We have $`0\le g\le h\le b`$. The price $`b-h`$ is that turn's directional information by the sender restriction, and $`h-g`$ its contribution to $C$. Summing $`b-h`$ on all Alice turns gives $F$, and summing on Bob turns gives $R$, by the chain rule.

Fix $\delta$ positive. For each history word, independently assign each possible next symbol word three independent uniform labels. The assignments are made once for the proof of existence and the final tables are fixed. The rates per letter are

```math
\begin{array}{ll}
\text{label to fix later} & J=(g-\delta)_+,\\[0pt]
\text{shared random label} & K-J,\qquad K=(h-\delta)_+,\\[0pt]
\text{transmitted label} & b-K+\delta .
\end{array}
\qquad (2)
```

Round the first two lengths down and the transmitted length up. The genuine shared cost is at most $`h-g`$ per letter and the wire rate at most $`b-h+2\delta`$, up to rounding. The labels to fix are only temporary in the construction.

### Uniform tail and bin estimates

The following estimates have exponential accuracy at fixed $\delta$ with exponent bounded away from zero uniformly over the prior for this finite witness. In natural logs, for a letter $V$ with $m$ values and any finite data $D$, let $`Y'=-\ln P(V\mid D)`$ on the support. Then $`\mathbb E e^{Y'}\le m`$, $`\mathbb E Y'\le\ln m`$ and $`\mathbb E e^{|Y'-\mathbb E Y'|}\le m^2`$. For $`|\lambda|\le1`$, expanding the exponential about its centered variable gives

```math
\mathbb E\exp(\lambda(Y'-\mathbb E Y'))\le\exp(\lambda^2 m^2).
```

Indeed the absolute sum from degree two is bounded by $`\lambda^2\exp(|Y'-\mathbb E Y'|)`$. The exponential Markov bound on iid sums with either sign gives the claimed uniform tails at any fixed gap in bits. No positive lower bound on nonzero probabilities is needed.

For a random label of rate at most $`H(V\mid D)-\delta`$ consider a fixed conditioning word. Retain probabilities of $`V^n`$ up to $`2^{-n(H(V\mid D)-\delta/2)}`$. The expected discarded mass over the conditioning word is exponentially small. With $M$ labels and retained masses $`p_i`$, each label's retained probability has mean total retained mass divided by $M$ and variance at most $`\sum_i p_i^2/M`$. By Cauchy–Schwarz the expected sum of absolute deviations across labels is at most $`\sqrt{M\sum_i p_i^2}`$, exponentially small. This proves independence from the conditioning data and uniformity in expected TV. A zero-bit label needs no estimate.

Apply this twice in the ideal iid experiment that samples the witness and then reads the assigned labels.

1. The pair of nontransmitted labels of total rate $K$ is approximately uniform independent of $`X^n,S^n,H^n`$.
2. The first label alone of rate $J$ is approximately uniform independent of $`X^n,S^n,Z^n,H^n`$.

Both conditionings include the history, so choosing tables separately by history preserves the estimates. Testing independence only of the inputs in the second step could fix randomness still visible in the report.

For decoding, the receiver knows $`Y^n,H^n`$ and all three labels. Among words with conditional probability at least $`2^{-n(b+\delta/2)}`$, select the unique one matching all labels if it exists. The true word misses the cutoff with exponentially small probability. At most $`2^{n(b+\delta/2)}`$ alternatives meet it, while the combined labels have at least $`n(b+\delta)-2`$ bits. A union bound on collisions proves exponentially small expected error.

### From bin estimates to a protocol

Initially use independent uniform labels for both nontransmitted parts of every turn, available to both parties. Ignore future labels until their turn. The sender samples the symbol word from its product transition kernel conditioned on those two labels at the current history. This uses only local data. Send its transmitted label, decode as above and continue. Use arbitrary responses at null conditionings. Sample Bob's private report from the final kernel.

To compare with the ideal iid experiment, first suppose every receiver learns the true symbol word. At each turn replace the ideal conditional law of the two current nontransmitted labels by uniform independent labels, keeping the ideal posterior draw of the symbol word. This posterior is exactly the sender's rule since the ideal past labels are functions of the history and the transition depends only on that sender's input and history. Replacing from the last turn backwards charges the first TV estimate at each ideal history. Allowing actual decoding adds at most the error probability of some incorrect decode on the true-history simulation, bounded by the sum of ideal errors plus its TV from the ideal law. This charges no conditioning on previous success.

Under the ideal law the entire sequence of labels to fix is exponentially close to independent uniforms jointly with the target input and report. For each turn earlier such labels are functions of its history, so the second TV estimate bounds the cost of appending that label in the chain comparison. The expected sum of all TV and decoding errors over all turns is exponentially small. Choose deterministic tables attaining this bound. The actual simulation with temporary uniform labels therefore has joint law of those labels, inputs and report exponentially close to their uniform product with the ideal input and report law. In the actual simulation the temporary labels are uniform, so this distance is the average conditional error over their values. **Fix one good vector of those labels** as part of the protocol. Only the shared labels of rates $`K-J`$ remain random.

This proves an iid code with joint TV at most $`2^{-\kappa n}`$ for some $`\kappa\gt0`$ and all sufficiently large $n$. At fixed witness and slack the exponent can be chosen before the prior, by the uniform tail bounds. The selected tables and fixed labels may depend on the prior. All private probability draws can be approximated to exponentially small TV using finite private tapes.

## Universal use at unknown joint types

Fix a small positive budget slack. At each prior $P$ on the slice of membership mean $\rho$ choose an exact-row witness as above, using only a portion of the slack. Take the per-turn slack small enough that the finite sum of overheads fits. Obtain a uniform exponent $\kappa$ for this witness. Now choose a full-support coding law $`P^+`$ sufficiently close to $P$, retaining the intended prices by continuity and satisfying

```math
D(P\Vert P^+)\lt\kappa/4.
```

For instance mix a sufficiently small amount of an independent full-support prior into $P$. The order matters here. It avoids comparing an unknown exponent to the cost of conditioning a rare cell. At $`P^+`$ use the preceding iid simulation with the chosen exact witness.

Every empirical joint type $Q$ with $`D(Q\Vert P^+)\lt\kappa/2`$ now has exponentially small **average** error in this code, uniformly. The type has probability at least

```math
(n+1)^{-|\mathcal X||\mathcal S|}2^{-nD(Q\Vert P^+)}
```

under the coding law, by the multinomial type bound. The iid joint TV is the average of conditional report errors since the input law agrees. Conditional on its type the input pair is uniform, and the exact-row witness gives the required target on each pair. The conclusion includes empirical types with zero counts.

Uniformly permute both words together before using the code and invert the output permutation. At each fixed pair of a covered type, expected report error over the permutation is that type average. As in [the transitive proof](i20-timing-transitive.md#from-iid-to-worst-word-pairs), a fixed table of between $`n^3`$ and $`2n^3`$ permutations of power-of-two size suffices. For each pair the probability the sample average exceeds its expectation by $`n^{-1/2}`$ is at most $`e^{-2n^2}`$ by Hoeffding. Union over at most $`(|\mathcal X||\mathcal S|)^n`$ pairs gives simultaneous success. Alice pays $`O(\log n)`$ bits to share a fresh permutation index drawn privately. No letter symmetry is used.

To select a code, take the smaller open neighborhoods $`D(Q\Vert P^+)\lt\kappa/3`$ around their respective priors $P$. Compactness gives a finite subcover of the slice. Their union covers all sufficiently close slices. Each closure stays inside the corresponding larger coding neighborhood. There is thus a positive common tolerance within which an estimate in a smaller neighborhood guarantees that the true type is covered by its code.

Use $`\lceil\sqrt n\rceil`$ independent uniform positions with replacement. Alice transmits the positions and her letters there. Bob estimates the joint type and returns a menu index for any smaller neighborhood containing the estimate, or a fallback. The estimate is uniformly accurate in probability by the variance bound for each cell. The sample and reply cost $`O(\sqrt n\log n)+O(1)`$ bits. Even conditional on the menu, the original word pair is fixed and the chosen code uses fresh randomness. Thus the estimation failure probability and the maximum pair error on covered types add to a vanishing worst-pair TV. The sample need not be part of the output.

## Accounting for replacement randomness

For the chosen coding law and tree the genuine shared labels total at most $`n C`$ bits up to rounding. Use the available external seed first. Pay for remaining independent fair bits by preliminary sends using the forward and reverse surpluses over the main word totals. This is possible by (1) and the slack. In particular at $`s_0=0`$ every bit of shared randomness is supplied by paid communication. The chosen menu index publicly determines all lengths. Pad to the common directional caps. The seed, permutation and replacement randomness are independent of the sample. Each fixed slack uses finitely many witnesses and hence a common finite turn bound after padding. Decreasing the slack by diagonalization gives the claimed rates.

To include receiver caps let Alice send a charged independent activation bit, active with probability approaching $\beta$ from above to absorb the vanishing simulation error. On inactive paths use fixed messages. The sample and menu cost sublinear information. Fresh independent random prefixes add zero input information conditional on receiver data and previous path. Each remaining incoming word costs at most its length in information. For each direction, along every active path the main words sum to at most the corresponding information allowance divided by $\beta$ times $n$ plus the chosen slack, by (1) and (2). This yields both receiver bounds while retaining fixed physical charges.

## Checks and scope

The [Lean checks](i20-timing-universal-seed.lean) prove the positive-part rate arithmetic, retained square mass bound, forbidden-output threshold multiplication and residual lottery inequality. All four declarations report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-universal-seed.py) use 512 rational two-turn tables including correlated and singular input laws. In 128 cases a temporary label is independent of the inputs while still correlated with the report. The script checks the TV comparisons, 7,084 rate triples with slack and 441 exact private support corrections.

```sh
p="$PWD/metrics/information-dec20/i20-timing-universal-seed"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The entropy, binning, compactness and coding arguments remain hand proofs. Independent replication and priority are open. The theorem is for unrestricted interaction. It does not preserve a prescribed number of messages or a specified first speaker.
