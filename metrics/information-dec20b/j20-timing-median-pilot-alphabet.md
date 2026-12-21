# Arbitrary private replies do not replace the initial median seed

TIMING · `j20-timing-median-pilot-alphabet` · 21 December 2026 UTC · start `f9ca4242e`. I knew [the binary pilot proof `07eb2c1b9`](j20-timing-median-private-tape.md), [its independent check `546d439f1`](j20-check-median-private-tape.md), [the support threshold `b31319b27`](j20-timing-median-seed-threshold.md) and the board's rare-coordinate test. I predicted that the realized linear coefficient could be controlled by averaging. A small auxiliary list per user gives the needed norm estimate directly.

## Result

Let $`L=\lceil\log_2 m\rceil`$. In the [seed threshold experiment](j20-timing-median-seed-threshold.md#decision), allow **arbitrarily large finite private replies** in both batches. Keep at most $`CL`$ independent population samples on $`[m]`$, one reply per user at local privacy $`1/2`$ conditional on each public setting, two fixed noninteractive batches separated by one $`H\sqrt L`$-bit public transmission including framing, and no implicit signals. Private tapes are mutually independent and users may differ. Require $`F(r-1)\le0.55`$ and $`F(r)\ge0.45`$ with probability at least $`2/3`$ for every population CDF $F$.

For any fixed $C,H$, a protocol working for all large $m$ still needs at least $`L^{c(C,H)}`$ possible pilot channel lists for some positive exponent. In particular, **independent private coins alone fail**, even when users may tell the server which measurement they sampled. An initial uniform shared seed of order $`\log L`$ bits is necessary and, at sufficiently large constants, sufficient by [the existing binary construction and tape reduction](j20-synth-median-seed.md). The upper claim is a prior implication. The lower claim extends the earlier proof to a different reply resource. A message length sufficient without an initial seed is not determined here.

## Where the alphabet mattered

We refer to the displayed equations in the two linked proofs by **pilot** and **threshold** respectively. Recall that $`b\asymp\sqrt L`$, the cut has $`d=b^2`$ base-four digits and the random law has $`t=b/g`$ equally weighted slots for a large fixed $g$. Each good window contributes $k$ random slots. The proof bounds a signed derivative through all $`2^{Hb}`$ choices of a second channel list, with absolute factors absorbed into $H$.

For a fixed pilot list let $`Q_i`$ be the reply law of user $i$ at letter one and $`q_i(v)`$ the density for input law $v$. Then $`1/2\le q_i(v)\le2`$ by privacy on the common support. The original pilot feature is
```math
 P(v)=\left((q_i(v)-1)/t\right)_i
 \quad\text{in}\quad \bigoplus_i L^2(Q_i).
```
The second-batch contraction and energy estimates, pilot (2)–(4), use this bounded-density property alone. They are independent of the finite reply alphabet. The pilot marginal derivative estimate likewise uses the unmodified pilot tensors. Keep the original $P$ for the cut conditions, window deletion and input priors of threshold (2). In particular the deletion never depends on private draws.

The difficulty is the evaluation of $`P(v)-P(v')`$ at the realized replies $Y$, followed by division by the baseline densities $`q_i(\bar p)(Y_i)`$ as in pilot (6). The resulting vector is $`A_l(v)-A_l(v')`$ for a pair in window $l$. A unit coordinate evaluation can cost $`Q_i(Y_i)^{-1/2}`$. For example, changing two probabilities $`\epsilon`$ to $`6\epsilon/5`$ and $`4\epsilon/5`$ while keeping the third fixed gives a squared ratio $`1/(2\epsilon)`$ between evaluation on the first outcome and the squared density-difference norm. These two rows satisfy privacy at the stated level.

## A predictable replacement feature

For each pilot user draw an auxiliary pool of $`M=\lceil5\log_2 b\rceil`$ independent proposals $`Z_{ir}`$ from $`Q_i`$. Take fresh pools for each pilot list. Define the Euclidean vector
```math
 \widehat P(v)_{ir}=\frac{q_i(v)(Z_{ir})-1}{t\sqrt M}.
 \qquad (1)
```
The pools are independent of the random cut. They are only proof variables. If $`Y_i=Z_{i r_i}`$ for every user, the map
```math
 (x_{ir})\longmapsto
 \left(\frac{\sqrt M x_{i r_i}}{q_i(\bar p)(Y_i)}\right)_i
 \qquad (2)
```
takes the sampled differences to the realized differences, with norm at most $`2\sqrt M`$ for **every** choice of indices. It is unnecessary to bound the number of index tuples. Selection acts on a coefficient in the proof, for which pilot (18) already holds simultaneously over a ball.

Here are the high-probability controls before any indices are selected. Suppose along a subsequence the support is $`b^{o(1)}`$ as in threshold. Use its threshold $`R=(1+\lvert\mathcal S\rvert)\log^3(b+2)`$ for the family $`\mathcal S`$. Fix a cut satisfying the original simultaneous pilot bounds. On a set of pools of probability tending to one, for all candidates within each window, including the window anchor and zero mean,
```math
 \|\widehat P(v)-\widehat P(v')\|^2
 \le 2\|P(v)-P(v')\|^2+O(\log b/(Mt^2)).
 \qquad (3)
```
Indeed the squared norm is a sum of independent variables between zero and $`4/(Mt^2)`$ with mean sum the original squared norm. Rescale each term to the unit interval, apply $`e^x\le1+2x`$ there and exponential Markov. The number of pairs times the number of pilot settings is polynomial. Summing (3) over all siblings shows that sampled sibling energy is $`b^{o(1)}`$. The maximum displacement on good windows is at most $`3R/\sqrt b`$ for large $b$. Equation (2) thus gives realized energy $`b^{o(1)}`$, maximum realized displacement $`b^{-1/2+o(1)}`$, and aggregate mean norm $`b^{o(1)}`$ by the same sibling Cauchy estimate as in threshold. The logarithmic evaluation loss is harmless at this step.

In pilot (14) use $`\widehat P`$ instead of $P$ **only in that augmented feature**, clipping to the centered ball of radius $`3R/\sqrt b`$. At fixed pools this feature depends on the prefix before the digit and the candidate digit. The martingale inequality pilot (18) therefore applies at fixed pools. Its mean-shift cost is dimension independent. The sampled energy bound in (3) and the unchanged second-list energy give
```math
 \mathcal E(W)\le O_{g,N}(1)
 \left((1+9R^2 b^{-1/2})C_{g,N,H} b+b^{1/2+o(1)}\right).
```
As in threshold, the leading constant can be chosen independently of $k$. Here $`Nb^2`$ bounds the sample count. Union over pilot lists adds only $`o(\log b)`$ to the log menu size. For the correction tables use the enlarged cutoff one of threshold Section “Check the remaining powers”.

The original pilot restrictions hold for a fraction tending to one of cuts, and (3) holds for a fraction tending to one of pools at each such cut. The martingale events hold for a fraction tending to one of cuts for each fixed pool. Average these failure probabilities together to choose a **single cut** satisfying the original restrictions and having probability $`1-o(1)`$ over pools of meeting all additional restrictions. Any extra independent tape after the pilot can be averaged here as in threshold. The hard priors for this cut are defined by the original pilot lists alone.

## Couple at the actual zero marginal

Now draw the random input law $p$ at bias zero for that cut. With $p$ fixed, a pilot reply has law $`q_i(p)Q_i`$. Accept each proposal independently given its value with probability $`q_i(p)(Z_{ir})/2`$, taking the first accepted one. On a miss generate the correct reply by a fresh independent draw. The probability a particular trial is accepted with value in an event $E$ is $`(q_i(p)Q_i)(E)/2`$. The reported reply therefore has exactly the required law. Conditional on $p$ this construction is independent across users. The probability of any miss is at most $`Nb^2 2^{-M}=o(1)`$ for the actual pilot list. This coupling requires knowledge of $p$ only by the analyst.

The realized scalar score estimate threshold (3) remains unchanged. For clarity, conditional on $p$ the actual replies are independent, each summand in a pairwise score difference is bounded by $`O(1/t)`$, its total variance by $`O(\|P(v)-P(v')\|^2)`$, and the magnitude of its total mean by
```math
 2t\|P(p)-P(\bar p)\|\ \|P(v)-P(v')\|.
```
The centering and independence of the slots make the first factor $`b^{o(1)}`$ with high probability. Apply Bernstein under the ordinary reply law as in threshold, with no conditioning on proposals. The score bounds and (2)–(3) hold jointly by a union bound.

Crucially **the posterior remains conditional on the replies alone** and any original server coins, as in pilot (9). The proposed indices, acceptance outcomes and pools are never supplied to the server. The joint coupling shows that, with probability $`1-o(1)`$ under the true zero marginal, the observed record is typical and admits some good pool and indices representing that record. Fix any such representation in the estimates for that record. The likelihood, posterior projections and test derivative are all functions of the original experiment. Conditioning those quantities on the representation would be invalid.

## Transfer to the derivative test

All realized-vector inputs to threshold (4) now hold. Its relative replacement proof through (8) therefore gives variance inflation at most $`1+o(1)`$. In particular the squared projection budget of pilot (12) still has the required leading constant. In the first-order Taylor step of pilot (13), the linear coefficient before evaluation has Hilbert-Schmidt norm $`b^{o(1)}`$. Compose with (2), then divide by $`b^{1/4}`$ as in the augmented feature. The resulting norm is at most
```math
 b^{o(1)} 2\sqrt M\, b^{-1/4}=o(1).
```
This uses the ideal property of Hilbert-Schmidt norm under composition with a bounded map, or directly the average of rank-one factors in (13). The full coefficient still has norm below two eventually, uniformly in the parameter. Taylor errors cost $`o(b)`$ using the realized sibling energy just verified. The remaining scalar multiplier menu uses the unchanged score bounds. Thus pilot (18)–(19) apply with the same order of parameter choices. Integrating the conditional derivative gives a probability change at most $`0.04+o(1)`$ against the $`1/3-o(1)`$ required between the two endpoint priors. As in threshold, failure of every polynomial support bound would produce the excluded subpolynomial subsequence.

## What the simulation does and does not supply

[Bassily and Smith v1, Algorithm 6](https://arxiv.org/pdf/1504.04686v1#page=17) use shared proposals to reduce reply length. Our coupling uses their rejection identity only. The acceptance decision is an analysis variable with no privacy claim, and an actual shared proposal list before pilot observations would change the model. The distinction also appears in [the one-bit transfer `af2ebe653`](j20-timing-median-uplink.md). [Acharya and Sun, Theorems 1 and 2](https://arxiv.org/pdf/1905.11888#page=7) treat distribution estimation with deterministic grouping or a symmetry restriction. Independent user choices may be included in the finite reply alphabet here, provided the whole reply satisfies the privacy bound. They do not create a common random choice of pilot settings.

[Python](j20-timing-median-pilot-alphabet.py) tests 8,205 proposal coordinates with probabilities down to $`2^{-50}`$ and the exact fallback law. In the binary latent example conditioning on an extra proposal changes the posterior from $`3/5`$ to $`9/16`$. [Lean](j20-timing-median-pilot-alphabet.lean) checks the scalar rejection recurrence and the selected-coordinate squared norm bound at trust zero. The coupling, concentration, transfer and asymptotic conclusion are hand deductions conditional on the two linked proofs. Priority and independent verification of this extension remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-pilot-alphabet.py
p="$PWD/metrics/information-dec20b/j20-timing-median-pilot-alphabet.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
