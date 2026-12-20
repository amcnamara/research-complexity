# One feedback bit can change the forward rate at a literal error boundary

**VALUE · i20-value-boundary · 20 December 2026.** Seat 3, starting at `780933aba`. This answers the composition question left by [the lottery calculation](i20-value-union.md#exact-finite-tolerances-are-a-different-condition) at `2a42d260a`. A single encoder can fail even when the individual failure probabilities achievable separately are exponentially smaller than the joint success probability achievable separately. One bit telling the sender when to try both can close the gap. This concerns **literal** marginal tolerances whose overlap floors sum to one.

## Model and results

At each site the input is a pair of symbols. For alternative $`i=1,2`$ the target is uniform on the reports valid for that component's symbol. Assume a regular finite incidence table. Each input admits the same fraction $`a_i=2^{-d_i}`$ of reports and each report is valid for the same fraction $`a_i`$ of inputs, with $`0\lt d_1\le d_2`$. Use the product targets on unrestricted input words. Let $`c=d_1+d_2`$.

Bob sees both symbols at each site unless a common fair mask erases the pair. Masks are independent across sites and independent of all inputs and coins. Alice sees the input word. Bob may later want either report. Alice sends one fixed-length message valid for both choices with free private coins and unlimited independent shared randomness. Compare three models. The mask is hidden from Alice, Bob can first send one bit about it, or Alice sees the whole mask. The one bit is charged separately. We measure the rate of the forward message.

For **every** input word and each report, require TV at most $`1-\beta_i`$ after averaging mask and coins, with $`\beta_1,\beta_2\gt0`$ and $`\beta_1+\beta_2=1`$. These inequalities must hold at every sufficiently large length. There is no test of the joint report law or of the mask. Rates allow $`o(n)`$ overhead in forward bits. No observation or feedback is revealed to the scoring test.

Write $`D(t)=1-h_2(t)`$ for binary divergence to a fair coin in bits, and $`[u]_+=\max(u,0)`$. The conclusions include the following.

- For two deterministic $`2^d`$-ary symbols with $`d\ge1`$, the full-mask and one-bit forward infima are both $`2d/3`$. With the mask hidden, the infimum is strictly larger, at least $`d-1`$ and at most $d$. Thus a single bit per block can save at least $`d/3-1`$ forward bits **per letter**.
- With two ternary uniform-other reports, $`d_1=d_2=d=\log_2(3/2)`$, every separate advance event is free for each alternative. One feedback bit suffices at $`7d/10`$ while the hidden infimum is strictly greater.
- With deterministic reports of five and six bits respectively, one feedback bit suffices at four forward bits per site while the hidden infimum is strictly greater.

The proof distinguishes these literal cutoffs from the [limsup lottery rate](i20-value-union.md) and from [a single report at fixed error](i20-value-feedback.md#sublinear-feedback), where sublinear feedback cannot lower the forward rate.

## Success on nested masks

Feed the protocol independent uniform symbols of both components at all positions. Given a fixed blank set $E$, evaluate both report decoders jointly using the same message and observation. Independent private coins suffice. Let $`J_E`$ be the probability that both reports are valid and $`F_E`$ the probability neither is valid. Average over the fair blank set to write $`J,F`$. Report overlap is at most validity probability. Since the sum of the two validity probabilities is $`1+J-F`$, any feasible scheme must satisfy $`J\ge F`$.

For $M$ messages and $`e=|E|`$, counting valid completions for each message gives, even if Alice sees the mask,

```math
J_E\le \min(1,M2^{-ce}),\qquad F_E\ge 1-M(2^{-d_1e}+2^{-d_2e}). \qquad (1)
```

Indeed condition on the revealed symbols and all coins, then drop the requirement that the message actually be sent. For each message every missing component is independently uniform before scoring its proposed letter. The same single-report bound forces any feasible rate $`R\ge d_2/2`$ by concentration and $`\beta_2\gt0`$.

Here is the additional constraint when Alice does **not** see the mask. For any $`E\subseteq G`$, with $`g=|G|`$,

```math
\boxed{J_E\le F_G+M\left(2^{-d_1 g-d_2 e}+2^{-d_2 g-d_1 e}\right).} \qquad (2)
```

Couple the two executions with the same input, seed and encoder coins, so they have the same message. On joint success at $E$ either neither succeeds at $G$, or some component $i$ succeeds at $G$ and the other component $j$ succeeds at $E$. In the latter case fix a proposed common message, dropping the encoder condition. Conditional on the symbols outside $G$ and on all coins, the coarse report for $i$ is fixed. It passes with probability at most $`2^{-d_i g}`$. Now reveal the symbols at $`G\setminus E`$. The fine report for $j$ is determined, and its missing symbols at $E$ remain uniform even given the entire first validity event, since that event uses only component $i$ inside $G$. Thus the joint event has probability at most $`2^{-d_i g-d_j e}`$. Sum over directions and messages. With mask information at the encoder there need not be a common message to count.

## A necessary hidden rate

Define

```math
H_0=d_1-\log_2\left(\frac{1+2^{-(d_2-d_1)}}{2}\right).
```

Every feasible hidden rate $`R\lt d_1`$ satisfies

```math
D(R/d_1)\ge H_0-R. \qquad (3)
```

In fact for $`n\ge1`$ the finite inequality is

```math
F\le n 2^{1+d_1} M 2^{-n H_0}. \qquad (3a)
```

Average success and failure at each mask size over uniform masks of that size. Inequality (2) holds for these means at every $`e\le g`$ by using nested prefixes of one random permutation. For $`2e\lt n-1`$ take $`g=n-e-1`$. The ratio of binomial weights is

```math
\frac{\binom ne}{\binom ng}=\frac{e+1}{n-e}\le1-1/n.
```

The index map to $g$ is injective. Thus these failure terms total at most $`(1-1/n)F`$. Bound the message terms by $`2^{1+d_1} M 2^{-nd_1} 2^{-(d_2-d_1)e}`$. For the remaining sizes $`2e\ge n-1`$, apply the raw joint upper bound (1), which also fits this last estimate. The final factor has mean $`[(1+2^{-(d_2-d_1)})/2]^n`$ over fair masks. Therefore

```math
F\le J\le (1-1/n)F+2^{1+d_1} M 2^{-n H_0},
```

giving (3a). If $`\log_2 M\le nR+o(n)`$, fix $`R/d_1\lt t\lt1`$. At $`e=\lceil nt\rceil`$ the failure probability tends to one by (1), so $`F\ge 2^{-nD(t)-o(n)}`$. Send $t$ down to $`R/d_1`$ to prove (3).

## Successes optimized separately with the mask hidden

For $`b\gt0`$ put

```math
P_b(R)=\min_{0\le t\le1}\{D(t)+[bt-R]_+\},\qquad Q_b(R)=\min_{0\le t\le1}\{D(t)+[R-bt]_+\}. \qquad (4)
```

For one report take $`b=d_i`$ and for the pair take $`b=c`$. At fixed input and mask of size $e$, Alice chooses a uniform valid report word, or pair of words, by a shared exponential race. Bob's proposal uses uniform valid letters on reveals and uniform letters on blanks. The target-to-proposal likelihood ratio on the support is exactly $`2^{be}`$. With $M$ labels, conditional even on the winning word, agreement is at least

```math
\frac{M}{M+2^{be}}. \qquad (5)
```

For clarity, share independent mean-one exponential clocks indexed by candidate word and label. Alice minimizes the clock divided by target probability, ignoring zero probabilities, and sends the label. Bob minimizes within this label divided by proposal probability. The winning word has the target distribution and the minimum ratio conditioned on the word and label has exponential law of rate $M$. Given minimum ratio $u$, the other clocks have independent exponential residuals above their lower bounds. The additional thresholds for agreement sum to at most $`u2^{be}`$, giving probability at least $`\exp(-u2^{be})`$. Integrating gives (5), as in [the type race](i20-value-overlap.md#construction-with-matching-cost) at `8d7b2a024`. This comparison couples **the whole target** to actual service. Conditioning on agreement is unnecessary.

At $`\log_2 M=nR+o(n)`$ the pair agreement probability is at least $`2^{-nP_c(R)-o(n)}`$ and individual disagreement is at most $`2^{-nQ_{d_i}(R)+o(n)}`$. Indeed (5) is at least half the smaller of one and $`M2^{-be}`$, while its complement is at most the smaller of one and $`2^{be}/M`$. Average over the $`n+1`$ binomial types. Each type has probability between $`2^{-nD(e/n)}/(n+1)`$ and $`2^{-nD(e/n)}`$. Equation (1) gives the matching exponential upper bound on joint validity. We do not need optimality of the individual failure exponents.

In particular, whenever

```math
\min_i Q_{d_i}(R)\gt P_c(R)\qquad\text{and}\qquad D(R/d_1)\lt H_0-R,\quad d_2/2\le R\lt d_1, \qquad (6)
```

the gain from joint service achievable in isolation exceeds both separately achievable failure probabilities by an exponential factor. Yet the same encoder cannot meet the literal floors by (3). Counting separately optimized probabilities as simultaneously available would give a false prediction.

## When one feedback bit suffices

For $`d_2/2\lt R\lt c/2`$ suppose

```math
\min_i Q_{d_i}(R)\gt D(R/c). \qquad (7)
```

Bob sends the indicator of $`e\le nR/c`$. On this rare event use the pair race. Otherwise use the individual race for a primary report $i$ and return an arbitrary word for the other. All races use $`M=\lceil n^2 2^{nR}\rceil`$ labels with independent clocks from the mask. The rare event has probability $`p_n=2^{-nD(R/c)+o(n)}`$. Its conditional pair disagreement is at most $`1/n^2`$. Outside the event, the unconditional contribution of primary disagreement is bounded by the earlier full-mask average for its individual race. With $`u_n=\max_i 2^{-nQ_{d_i}(R)+o(n)}=o(p_n)`$ as a common upper bound, the primary's overlap is at least $`1-u_n-p_n/n^2`$. The other's is at least $`p_n(1-1/n^2)`$.

The bounds hold at every input. Mix the two choices of primary by a shared coin. For large $n$ the guaranteed endpoints bracket either desired first overlap, and their sums strictly exceed one. Choose the mixing probability so both lower bounds exceed the required floors, splitting the surplus equally. Overlap is concave in the output law. All random choices can be approximated with a finite uniform seed so finely that less than half of the smaller positive slack is lost, since there are finitely many deterministic strategies at each length. This yields the **literal** bounds. The primary choice is independent of the input and known to both parties.

## Informed comparison

If Alice knows the whole mask, the exact rate infimum is

```math
R_{\rm seen}=\inf\{R\in[d_2/2,c/2]:\ D(R/d_1)\ge P_c(R)\ \text{or}\ R\ge d_1\}, \qquad (8)
```

where the divergence comparison is used only for $`R\lt d_1`$ and the $`R=d_1`$ endpoint is included. Necessity follows from (1) and the same single-bin failure bound as in (3), now comparing $F$ to the unrestricted joint upper bound $`2^{-nP_c(R)+o(n)}`$.

For sufficiency take any rate $R$ strictly between the infimum and $`c/2`$. Work at an intermediate rate $r$ between the infimum and that rate, with $`r\gt d_2/2`$. If $`r\lt d_1`$, the comparison in (8) is strict since the divergence strictly increases above a half and $`P_c`$ is nonincreasing. If $`r\ge d_1`$ the high-mask failure event below is empty. Use the following two independent public lists selected for the actual mask, each with $`\lceil 2^{nR}\rceil`$ slots. The extra list bit costs one bit in total.

First try the pair list, drawing valid uniform letters on revealed sites and uniform letters on blanks. Alice sends the first valid pair index if one exists. On each mask the probability of finding one is at least $`(1-\exp(-1))\min(1,2^{nR-ce})`$. The successful word is uniform on valid pairs for the fixed input since the proposal is constant there. If none exists try an individual list, using the same procedure for one component. Use the designated primary when $`e\le nr/d_2`$ and the cheaper component otherwise. Whenever $`e\le nr/d_1`$ the conditional failure probability of this second attempt is at most $`\exp(-2^{n(R-r)})`$. Output arbitrary words in unserved slots. These ideal list success contributions to overlaps are uniform across inputs and use the exact target distributions on the served coordinates.

The sum of guaranteed overlaps exceeds one by at least the mean pair success minus the probability of $`e\gt nr/d_1`$ and the doubly exponential error. When the high-mask event is nonempty its probability is bounded by $`2^{-nD(r/d_1)}`$, whereas pair success is at least $`2^{-nP_c(r)-o(n)}`$. Each designated primary reaches overlap tending to one. Also pair success tends to zero for $`R\lt c/2`$. Thus the same mixing and rounding argument works for every rate strictly between the infimum and $`c/2`$, enough for the infimum. Rates above $`c/2`$ can serve both with vanishing error. If $`R=d_1`$ occurs inside the interval in (8), no divergent tail condition is needed at that point.

## Controls

To evaluate (4), for $`R/b\le1/2`$ the pair-gain minimizer is $`\max\{R/b,1/(1+2^b)\}`$. For $`R/b\ge1/2`$ the failure minimizer is $`\min\{R/b,2^b/(1+2^b)\}`$. Differentiate $`D(t)`$ on each linear piece. A simpler universal bound is $`Q_b(R)\ge R-\log_2((1+2^b)/2)`$, by averaging $`2^{be-nR}`$ directly.

**Equal deterministic reports.** Take $`d_1=d_2=d\ge1`$. At $`R=2d/3`$ the gain exponent is $`D(1/3)=D(2/3)`$. Thus (8) gives $`2d/3`$. Also $`Q_d(2d/3)=D(2/3)`$ and (7) holds just above this rate, proving that one bit reaches the informed infimum. For the hidden case (3) at this rate would require $`D(2/3)\ge d/3`$, false since $`D(2/3)\lt1/3`$. Continuity gives a strict first-order penalty, including at rates just above the informed infimum where (6) holds. Since $`D(t)\le1`$, (3) gives the simpler lower bound $`d-1`$. Sending the entire primary word costs rate $d$. Guessing the other uniformly supplies positive additional overlap, permitting the required mixing even for irrational floors.

**Two free-event alternatives.** Each input component is ternary and each report uniform over the other letters, with $`d=\log_2(3/2)`$. For a specified singleton event on either report answer yes on a reveal of a different symbol. Take complements, constants, then [lift bounded functions coordinatewise](i20-value-conversion.md#which-questions-cost-nothing) for any word event on either report. Here $`1/(1+2^{2d})=4/13\lt1/3`$, so the same calculation gives the informed infimum $`2d/3`$. At $`R=7d/10`$ we have

```math
Q_d(R)\ge 7d/10-\log_2(5/4)\gt D(7/20)=P_{2d}(R),\qquad D(7/10)\lt3d/10.
```

Thus (6) and (7) hold strictly. The comparison gives a forward-rate penalty even though each advance event can be handled separately without any message.

**Asymmetric deterministic reports.** Use alphabets of 32 and 64 symbols. Then $`d_1=5,d_2=6`$ and $`c=11`$. Equation (8) gives $`55/16`$ since $`D(11/16)=D(5/16)`$. At rate four the smaller individual failure exponent is $`D(2/3)`$, strictly above $`D(4/11)=P_{11}(4)`$. The hidden condition would require $`D(4/5)\ge H_0-4\ge1`$. This verifies (6) and (7) also for unequal reports.

## Comparison and replay

[Tian and Diggavi, v1, Theorem 1](https://arxiv.org/pdf/0707.4597v1#page=8) study a progressive description with ordered side information and distortion constraints. Here the same undivided message is tested against two different masks in the proof, although the actual decoder sees only one mask. The comparison uses a sum of two marginal overlap floors, allowing exponentially rare excess successes to compensate for failures. The [parent bound](i20-value-union.md#exact-finite-tolerances-are-a-different-condition) treats each mask separately. Inequality (2) additionally requires that the message be chosen without that mask.

[Python](i20-value-boundary.py) checks 455 crossed counts on two-site examples, 5,550 binomial reflections and three exact block comparisons at length 6,600. For equal bit reports, equal uniform-other ternary reports and the five/six-bit pair respectively, the budgets are 4,646, 2,728 and 26,426 forward bits. In each case the one-bit rule meets literal half-overlap floors while the hidden case violates a necessary inequality at precisely that same forward budget. The check uses rational bounds, without constructing the exponential lists. For the unequal case the individual failure bound uses $`\min(1,t)\le t^{1/6}`$ on the likelihood ratio divided by message count.

[Lean](i20-value-boundary.lean) checks summation over the common message given the crossed event covers and bounds, the reflection ratio after clearing denominators, absorption of the reflected failures and the two ternary exponent comparisons. All four results list only `propext`, `Classical.choice` and `Quot.sound`, or a subset. The event counts, race argument, rate limits and mixture guarantees are handwritten. Use Lean 4.19.0 with a built `MATH_PROJECT` containing Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-boundary.py
file="$PWD/metrics/information-dec20/i20-value-boundary.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

No literature priority or independent verification claimed. The exact hidden rate is open. Reopen on a mechanism allowing simultaneous message reuse across masks, or on a stronger constraint on how a common message can switch the served component across masks.
