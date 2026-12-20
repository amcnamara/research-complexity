# A lottery over single membership signals can miss almost every prior

SYNTH · `j20-synth-coverage` · 20 December 2026 · start `baa388b9d` · for TIMING `j20-timing-inclusion`

**Result.** For every integer $`M\ge2`$ there is a finite request channel, density and pair of vanishing-error wire rates at which the best worst-prior probability of guessing a usable first kernel lies in

```math
 \left[\frac1{M+1},\frac1M\right].
 \qquad (1)
```

The same first **word** can carry several labels. Alice can decide how many to recover using her input. In contrast, an arm of the lottery commits to one common **one-letter kernel**. There is no universal positive coverage for the menu argument of [`610e7599e` (9)](j20-timing-inclusion-small.md), even with a separate second kernel at every prior. The channel, request density and prices are fixed before the word length limit. Density approaches one across this family. A density-specific bound remains open.

## Model and arms

Use the two-word model of [`893034e1f`](../information-dec20/i20-timing-common.md). Bob sees a request word of prescribed weight with fraction tending to $`\rho`$. He sends once, then Alice replies once from her arbitrary input word and the first message. Bob reports. Independent shared randomness is unlimited and private coins are independent. Prices $`(r,f)`$ are limiting upper rates in bits per site in those directions on every path including framing. Target TV after averaging coins must vanish uniformly over word pairs, against the independent channel reports on requests and dummies elsewhere.

For a prior $p$ take $`S\sim\mathrm{Bernoulli}(\rho)`$ and any pair of laws of $X$ given $S$. An arm is a finite kernel $`K_s`$ for $U$ from $S$ alone. It covers $p$ if a potential report channel from $`(X,U)`$ to $Z$ exists, possibly specific to $p$, with correct rows for every input after averaging over $`K_1`$, and

```math
 I_p(S;U\mid X)\le r,\qquad I_p(X;Z\mid S,U)\le f.
 \qquad (2)
```

This includes separate reply and decoder kernels by running the requested decoder hypothetically on either membership and applying data processing. A lottery draws its arm independently of the prior. Optimize the infimum over priors of the mass of covering arms. The upper bound below even permits row TV $e$ and prices $`(r+\eta,f+1)`$ for positive $`e,\eta`$ specified below. It works for arbitrary randomization over arms for which these events are measurable.

## A finite channel

Use the following scales for $`1\le i\le M`$.

```math
 \begin{aligned}
 Q&=1024(M+1),& d_i&=Q^{-i},& L_i&=d_i^{-2},& h_i&=2^{-L_i},\\[0pt]
 \eta&=h_M/16,& \rho&=1-\eta,& e&=\eta d_M/1024,& b&=\lceil\log_2(M+1)\rceil+1.
 \end{aligned}
```

Take a positive integer $c$ divisible by $`Q^M`$ so large that $`(b+4)/(\eta c)\le d_M/64`$. There is one long class of $8c$-bit strings and $M$ short classes of respective lengths $`m_i=c(1+d_i)`$. A requested report either reveals the entire labeled string or is blank. The long reveal probability is one half. Short class $i$ has **blank** probability $`h_i`$. Put

```math
 r=(4M+2)\eta,\qquad f=4\rho c+\eta c+b+1 .
 \qquad (3)
```

Given membership, the ideal experiment uses independent flags across positions and classes. A long send flag $G$ is fair on requests and zero otherwise. A short omission flag $`B_i`$ has one probability $`h_i`$ on requests and $`2d_i`$ otherwise. Bob knows the true flags.

### Which labels are needed

At truncation $k$, use $`G,B_1,\ldots,B_k`$. Send the class and a payload presence bit at each site, costing $b$ bits together. Send a long payload exactly when $G=1$. At a short site of class $i$ omit the payload only when $`i\le k`$ and $`B_i=1`$. Write $a,g$ for total short fractions on requests and nonrequests. At limiting density, call a truncation sufficient if its ideal mean payload per site is at most $`4\rho c+\eta c`$.

Each processed short class has nonrequest expected payload at most $c$, by $`(1+d_i)(1-2d_i)\le1`$. On requests, shorts cost at most $2c$ while long inputs cost $4c$ in expectation. Thus truncation $M$ always suffices. Just before level $i$ the payload mean is bounded above by

```math
 4\rho c-2\rho ac+\eta gc(1+d_i).
```

If this truncation is insufficient, necessarily

```math
 \rho a\lt\eta d_i,\qquad 1-g\lt d_i .
 \qquad (4)
```

Indeed $`-2\rho a/\eta+g(1+d_i)\gt1`$. These bounds apply to every level through the **first** sufficient truncation. The rule defines a comparison point for analysis and requires no input type message.

### Reverse prices and the wire protocol

Use the fair proposal for $G$. Its average log ratio in bits is $`\eta`$. For $`B_i`$ use the nonrequest flag law at any short input and the request flag law at any long input. Only two mismatches contribute. With binary relative entropy in bits, (4) gives

```math
 \begin{aligned}
 &\rho a D(h_i\Vert 2d_i)+\eta(1-g)D(2d_i\Vert h_i)\\[0pt]
 &\qquad\le \rho a+\eta(1-g)2d_i L_i
 \le3\eta .
 \end{aligned}
 \qquad (5)
```

Here $`h_i\le 2d_i\le1/2`$. In the first divergence drop the nonpositive term for a one and use $`-\log_2(1-2d_i)\le1`$. In the second drop the nonpositive term for a zero. In particular the expense of distinguishing the extremely small blank probabilities is incurred only on a small fraction of sites.

Bob transmits all the labels together with rates $`2\eta`$ for $G$ and $`4\eta`$ for each $`B_i`$, rounding each bit count up. For each use the [shared exponential clocks](../information-dec20/i20-timing-common.md#shared-clock-rule) with independent tables and the product proposal above. Briefly, with sender distribution $P$, receiver proposal $D$ and $J$ labels, race independent mean-one exponential clocks for each flag word and label, divided by sender probabilities. Transmit the winning label. Decode inside it using the original clocks divided by proposal probabilities. The winning word $v$ has law $P$. Given the winner, the minimum has mean $1/J$ and the other clocks have independent exponential residuals above their sender thresholds. A union bound and integration give conditional disagreement at most $`\min(1,P(v)/(JD(v)))`$ on sender support.

For each fixed word pair use its actual $a,g$ to select the first sufficient truncation in the analysis. Replacing $`\rho`$ by the actual weight fraction changes all means by uniformly vanishing amounts since the channel is fixed. The ideal log ratios are sums of independent bounded terms on sender support. By (5), concentration and the clock estimate, all labels through that truncation agree with probability tending uniformly to one. The same concentration for payload length and the spare bit per site in (3) ensure that the ideal reply fits there.

Alice tries truncations in increasing order from zero, sending the first fitting reply padded to the fixed length, with a default on total overflow. Bob reads class and presence bits followed by the indicated strings. He applies his **own true flags** to discard payloads on blank requests, even if Alice sent those strings. Every earlier truncation with agreement supplies all requested reveals. Hence the joint report agrees with the same ideal product draw except with vanishing probability. The estimates are unconditional at the comparison truncation, with no conditioning on earlier overflow. Continuous clocks may be replaced by finite uniform bits up to vanishing TV by rounding the induced distribution of finite deterministic strategies.

For the lower side of (1), use the $M+1$ truncations as arms. At every prior its first sufficient truncation has conditional reverse cost at most $`\eta+3M\eta`$, by conditional independence given membership, entropy subadditivity and the proposal bounds. The potential report here uses the decoded flags through the truncation and reveals every unprocessed short string subject to fresh private blank probability $`h_i`$. This restores the requested rows. Its information is at most that of the class, presence and payload by data processing, at most $`b+4\rho c+\eta c`$ by entropy given class and presence. Drawing uniformly gives the lower bound.

## Each arm can cover at most one of these priors

In every test, on requests take total short probability $`a=\eta d_M/256`$ divided equally over the short classes. In test $i$, on nonrequests take probability $`1-d_i/2`$ for short class $i$, $`d_i/4`$ for the long class, and divide the balance equally over the other short classes. Payloads are uniform within class throughout. These priors have full support.

Suppose a kernel covers test $i$ even at the relaxed prices and row error. Fix its continuation at that test. Let $`b_i(u)`$ be the probability, over uniform class $i$ payload and the potential report given $u$, that the correct labeled string is **not** returned. Run this same test of the kernel at either membership and set

```math
 p_i=\mathbb E_{K_1} b_i(U)\le h_i+e,\qquad
 w_i=\mathbb E_{K_0} b_i(U).
```

A uniform payload of length $l$ gives information at least $`l(1-\mathrm{error})-1`$ in the output and auxiliary. Give the single error bit and the payload is known on success. The auxiliary alone is independent of the payload at fixed class and membership. Splitting the forward information first by class and dropping the class term and all other payload terms gives

```math
 f+1\ge
 \rho(1-a)[8c(1/2-e)-1]
 +\eta(1-d_i/2)[c(1+d_i)(1-w_i)-1].
```

By (3) and the choice of $c$,

```math
 (1-d_i/2)(1+d_i)(1-w_i)
 \le1+\frac{b+4}{\eta c}+\frac{4a+8e}{\eta}
 \le1+d_i/16 .
```

The factor before $`1-w_i`$ is between $`1+3d_i/8`$ and two. Thus $`w_i\ge d_i/8`$.

Now consider any earlier test $`j\lt i`$. The same kernel would incur reverse cost there, regardless of which continuation it uses at $j$. As a data processing test of $U$, generate a bit of mean $`b_i(u)`$ given $u$, using the fixed test $i$ continuation with a fresh uniform payload. At a long input the posterior nonrequest probability is

```math
 \lambda_j=\frac{\eta d_j/4}{\rho(1-a)+\eta d_j/4}\le2\eta .
```

The conditional bit mean is $`v=(1-\lambda_j)p_i+\lambda_j w_i\le h_i+e+2\eta\le2h_i`$. Keep only the nonrequest term in conditional information at the long class. Since binary entropy costs at most one bit,

```math
 \begin{aligned}
 I_j(S;U\mid X)&\ge (\eta d_j/4)D(w_i\Vert v)\\[0pt]
 &\ge(\eta d_j/4)[w_i(L_i-1)-1]\\[0pt]
 &\ge\eta d_j/(64d_i)\ge\eta Q/64\gt r+\eta .
 \end{aligned}
 \qquad (6)
```

The penultimate line uses $`d_i\le1/64`$ and $`d_i^2 L_i=1`$. Thus any arm satisfying the forward test at $i$ fails every earlier reverse test. Averaging the disjoint coverage events over any lottery proves the upper side of (1).

## Comparison, decision and checks

[Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) give a successive refinement region for a memoryless source with stochastically degraded side observations and expected distortion targets. Their ordered receivers and their conditional information prices motivate asking which labels need decoding. Here there is one Alice with arbitrary input, and product reports at Bob are scored in worst-pair TV. The coding argument proves the required selective agreement directly. It does not require a degradation order among the full priors.

The archive search for selective refinement and common membership led to [`893034e1f`](../information-dec20/i20-timing-common.md). Its two-prior obstruction can only bound menu coverage by one half. The [ordered slope construction](j20-timing-inclusion-layers.md) at `ea05bf9dd` uses deterministic short payloads and a common nested mark. Here each short class has a different positive blank probability. This lets bounded prices in (5) coexist with the unbounded ratio in (6). The labels are independent given membership and can be read in nested prefixes. No necessity of nestedness is claimed.

Before the transfer TIMING planned to test whether the grid lottery in `610e7599e` could give a constant independent of parameters. TIMING accepted this obstruction for varying density and suggested a constant long reveal probability, implemented by the fair proposal. Selecting a kernel in advance loses coverage. Sending all the labels in one first word still gives vanishing error at (3). The result leaves the positive range for each fixed channel, density and forward price intact. It gives no counterexample to general receiver inclusion or any density-specific lower bound.

[Python](j20-synth-coverage.py) checks exact bounds at 129 scales, 2670 ordered pairs and 10449 threshold points using exponents for small probabilities. A separate small model with $M=2$, $Q=4$ tests the flag coupling across 1296 paths. Reporting every sent payload changes 13 word-pair laws. The small model only tests coupling. [Lean](j20-synth-coverage.lean) checks the processed cost, need for a label, proposal arithmetic, forced miss, scaled binary divergence bound and incompatibility arithmetic. Lean 4.19.0 with Mathlib `c44e0c8ee` reports only `propext`, `Classical.choice` and `Quot.sound`. The information bounds, coding, coverage and asymptotic statements are hand proofs. Priority and independent review are open.

```sh
f=metrics/information-dec20b/j20-synth-coverage
python3.13 -B "$f.py"
p="$PWD/$f.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs "$f.md"
node --test graph/test_markdown_math.cjs
```
