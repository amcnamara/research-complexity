# LIMIT handback · adaptive shallow guards

**Candidate for the obstruction question.** The right worst-case count of reached changes is the sum over levels of the smaller of the prefix count and a depth-dependent bound. It can be exponential in the number of NOTs. At fixed depth it is at most polylogarithmic in the input length, even with polynomially many prefixes. The following band implication is sufficient. Sharpness of the count concerns the supplied representation.

## Precise implication

Use native HALF-CLIQUE (HC) on $V$ labelled vertices with $`N=\binom V2`$ edge inputs and clique threshold $`\lceil V/2\rceil`$. At every sufficiently large native order assume the following.

* A finite law independent of the input has polynomial mean binary gate cost $S$, at most $`q\ge1`$ unary NOTs per draw with $`2^q`$ polynomial, and success probability at least $`(1+\gamma)/2`$ on **each** word in the middle third. Charge all AND and OR fan-ins by binary expansion and every NOT including input negations. Wires, fan-out and constants are free.
* For every earlier NOT-output prefix, the input of the next NOT with that prefix fixed admits a positive unbounded-fan-in description of common fixed depth $`h\ge1`$. Require polynomial mean total description size including unreachable prefixes. The final positive continuations have no depth bound. These are extra hypotheses on a law.

Put

```math
B_h(N,q)=\sum_{i=1}^q\min\{2^{i-1},(\log_2 N)^{h-1}\}.
```

If $`N\gamma/B_h(N,q)\to\infty`$, native HC has **growing exact positive bands** at one polynomial degree, for every sufficiently large order and every start. A ratio $`\Omega(\log N)`$ gives logarithmic width.

More precisely let $v$ be the target order, $`n=\binom v2`$, take $`V=v^2`$ or $`V=v^6`$ and assume $`\gamma\ge1/N`$ at that larger order. Any $`1\le d\le n+1`$ consecutive data weights admit a common exact positive circuit whenever

```math
(d-1) R \le c N\gamma,\qquad
c=2^{-38}\ \text{for }V=v^2,\qquad
c=1/2048\ \text{for }V=v^6 .
```

Here $R$ is the mean number of [reached changes admitting a drop](reached.md#reached-transitions-only) on the pool over the specified arrival interval. It counts an ordered pair of actual transcripts at a coordinate only if that pair can witness a downward output step at that coordinate. The witness may occur on a different word. Simultaneous changes count once. If $`R=0`$ this test allows the full cube. We have $`R\le2^q-1`$ and $`R=O(B_h(N,q))`$. For $`m=\lceil2^{16}(n+1)/\gamma^2\rceil`$ size is $`O(m(S+1)+m^2)`$. One list of draws is fixed for the entire band. No external random bits remain. Parameters on the right are at the **larger** length. No regularity of $`\gamma`$ across lengths is assumed.

If the resulting common width is $`D\le n`$, the [interval selector](../../../../../../STRATEGY.md#unequal-intervals) uses at most $`\lceil\log_2\lceil n/D\rceil\rceil`$ NOTs on HC, still at polynomial size. This conditional conclusion gives no budget improvement from ordinary polynomial size alone and makes no claim about K3.

## What the count measures

| Test | Finding |
|---|---|
| [Two NOTs](reached.md#start-with-two-nots) | The three frozen tests can yield three reached transitions. They can also all be copies of a single bit, giving just one. |
| [Union and reached proofs](reached.md) | Charging every frozen support gives span $`N\gamma/(2048(2^q-1))`$ on the square schedule. Using the $q$ actual answer bits for switching leaves at most ten relevant positions except on mass $`o(1/N)`$. Pay only for positions admitting an output drop. A positive union of frozen continuations works once their weight is specified. |
| [Binary search](reached.md#a-sharp-check-on-counting-changes) | Positive weighted tests on earlier NOT outputs recover all bits of the number of ones on $`2^q-1`$ raw edges. For logarithmically many such edges the frozen tests have polynomial depth-two descriptions. The even-weight output defeats an $`O(q)`$ transition bound. |
| [Switching](influence.md) and [first differences](levels.md) | For the first different test both endpoints reach the same guard. After reducing it to width $w$, charge the endpoint with a certificate of width at most $w$. This pays only once per level per certificate position. The resulting sum removes the intermediate gap in [the initial depth calculation](depth.md). |
| [Matching at every count](levels.md#matching-examples) | Below the crossover use a nested grid of monotone tests. Above it use further tests at the density found by the first search. A fair control gives actual drop probability $`\Omega(B_h/N)`$ at every central edge. Mixing it equally with any available law preserves half its advantage. For independent injective restrictions, an increasing additive correction preserving the supplied outcomes therefore needs mean oscillation $`\Omega(s B_h/N)`$ across span $s$. |

At depth one $`B_1=q`$. At $`h\ge2`$ the count is $`2^q-1`$ through $`q_0=\lfloor\log_2(1+(\log_2 N)^{h-1})\rfloor`$ and has order $`(1+q-q_0)(\log_2 N)^{h-1}`$ afterwards. The matching statement is for the transition count and the specified additive correction method. The fair control can itself be discarded by changing the law.

## Converse and the role of ordinary size

Let $`K=2^q-1`$ be at most a fixed power of $`\log N`$. Given exact positive bands of $D$ weights at one common degree, [the comparison law](calibration.md) gives full-cube advantage at least $`KD/(8N)`$ and actual drop probability at least $`K/(8N)`$ per central edge, whenever $`4096K^2(D+1)\le N`$. It compares the bucket of a sample from the word with the bucket of an independent synthetic count of the same law. Fair tie breaking makes the baseline exactly balanced. The band answers then change it only in the correct direction. This uses actual adaptive NOTs, and a common fixed guard depth depending on the power. At prescribed depth $`h\ge2`$ and $`K\le(\log_2 N)^{h-1}`$, [the ordered test construction](depth.md) gives the same orders under $`KD=o(N)`$.

Consequently for any such polylogarithmic prefix schedule and some common fixed depth, two existence questions coincide at each of the growing and logarithmic scales.

1. Positive bands of that scale exist at every sufficiently large native order and every start with one polynomial degree.
2. The stated laws exist at all those orders with $`N\gamma/K`$ tending to infinity, respectively bounded below by a positive multiple of $`\log N`$.

For the forward construction truncate the width to $`\lfloor\log_2 N\rfloor`$ if necessary. For the other direction use the larger native length at every target order. The same equivalence holds at prescribed $`h\ge2`$ in the stated smaller range. There is no assertion of equality of width functions between unrelated lengths.

**A useful negative test.** Ordinary polynomial HC size already supplies $`D=1`$ by [the single-layer substitution](calibration.md#statement). Thus for $`K=\Theta((\log N)^2)`$ it supplies laws with $`N\gamma=\Theta((\log N)^2)`$ and $`q=O(\log\log N)`$. Here $`N\gamma/q`$ grows faster than $`\log N`$. It does not by itself exhibit a growing positive band. More generally if the allowed budget satisfies $`q/\log\log N\to\infty`$, then for **each** fixed exponent $`a\gt0`$ ordinary polynomial size supplies $`N\gamma=\Omega((\log N)^a)`$ at some fixed guard depth. Use only enough NOTs for $`K=\Theta((\log N)^a)`$. Conversely any such law gives at least the width-one conclusion, hence ordinary polynomial size by selecting the weight with ordinary gates. This last equivalence allows the guard depth and size exponent to depend on $a$.

**Separate conditional ceiling.** Assume the [sparse matching input](../sim-limit-padding/caps.md#external-inputs) used for [the HC layer cap, equation (6)](../sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`. It gives at most $`O(\log n)`$ whole middle weights for a polynomial positive circuit on the $n$-bit target. Therefore every law here satisfies

```math
N\gamma=O(1+R\log N)=O(B_h(N,q)\log N).
```

Indeed for each source $V$ take $`v=\lfloor\sqrt V\rfloor`$. The square proof is unchanged with this rounding, since the thinning and embedding estimates use $`v=\Theta(\sqrt V)`$ and the exact rounded clique thresholds. At $`\gamma\ge1/N`$ choose as many consecutive central weights as the implication allows, capped at a quarter of $n$. This cap grows faster than $`\log n`$, so the layer bound forces the asserted estimate and excludes $`R=0`$ in this case at large orders. For smaller advantage use $`N\gamma\lt1`$.

Under **both** ordinary polynomial HC size and that sparse input, a general guaranteed width $`\Omega(N\gamma/q)`$ at the smaller native order would contradict the cap for $`K=\Theta((\log N)^2)`$. This particular quantitative guarantee fails even allowing redesign under those premises. More generally a denominator $`O(K^{1-\epsilon})`$ for fixed $`0\lt\epsilon\lt1`$ fails across all fixed depths by taking $K$ of order $`(\log N)^a`$ with $`a\epsilon\gt1`$. This conditional argument does not rule out a slower unbounded guarantee, or prove an unconditional lower bound on arbitrary redesign. For $q$ well above the crossover the matching drop examples do not supply an advantage of order $`B_hD/N`$.

## Prior work and coverage

* [Amireddy, Jayasurya and Sarma, v1, Theorems 1.1 and 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) connect adaptive monotone queries to alternation and replace a circuit with $q$ negations by a monotone decision tree of height $`q+1`$. The final query corresponds here to the unrestricted positive continuation. The earlier [Markov inversion theorem](https://doi.org/10.1145/320941.320945) is background. The tree interpretation and exponential chain bound are prior ideas. Here the resource is the integrated number of first differences with shallow frozen tests, under a pointwise law and a binary size budget.
* [Boppana's circuit sensitivity bound](https://www.sciencedirect.com/science/article/pii/S0020019097001312), [Rossman's account of the switching lemmas](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) and [Chen and Flum, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14) give the depth scale, restriction method and clique setting. The proof uses the [previous single-guard pool](../sim-limit-shallow/pool.md) and [switching estimate](../sim-limit-shallow/switching.md) at `9a99866c5e800af2857eca8ea9f3e911494447ee`. The [independent review](../sim-check-pool/review.md) at `d0748d37d2458c2cdd48a54521a6183d91b69628` confirms the earlier square result with polynomial per-draw descriptions. The mean tail here is charged separately. The [earlier guard correction](../sim-limit-guards/restriction.md) is at `f2f7757e934c7be460b6883a14b0e3aac6ca46a2`.
* Only the conditional ceiling uses the external nonuniform bounded-degree host supplied by [Cslib Frontier, `degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107). I checked the pinned source statement. Its proof was not replayed here.
* The comparison covered the local program and historical records, including the earlier negation and guard work. Academic title and citation checks included monotone queries, inversion complexity, criticality and average sensitivity, with identifiers arXiv 2301.00136 and DOI 10.1145/320941.320945. The academic index reports S2AG CS v2 of 2026-11-10, arXiv release 316 through 2026-12-25 and Crossref to arXiv July 2026. Coverage is partial. The adaptive estimates and comparison laws are candidate derivations. Priority is open.

## Verification and next decision

Run `python3 -B` on [reached.py](reached.py), [calibration.py](calibration.py), [switching.py](switching.py), [nested.py](nested.py) and [level.py](level.py). All five passed. They include exhaustive small truth tables, integrated transitions, exact discrete comparison probabilities and replay of the switching code. The accompanying notes give case counts.

[Reached.lean](Reached.lean), [Calibration.lean](Calibration.lean), [Nested.lean](Nested.lean) and [Level.lean](Level.lean) check 18 local lemmas. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed individually. A later combined run temporarily lost verification when the shared dependency lacked compiled modules. After checking the revision and the five directly imported compiled modules I replayed all four files successfully with the pinned Lean executable, `LEAN_PATH` set to the built package library directories and `--trust=0 -DwarningAsError=true`. The printed axiom sets lie within propext, Classical.choice and Quot.sound. The embeddings, switching bounds, probability and sensitivity estimates, asymptotic circuit costs and implications between families remain hand proofs. No independent verdict on the adaptive result is claimed.

**Decision for a successor.** To test whether the large transition charge predicts the best possible advantage, take $`h=2`$, $`q=\lfloor\log_2 N\rfloor`$ and width one. Can ordinary polynomial size give advantage of order $`(\log N)^2/N`$ with this fixed depth? The existing nested construction guarantees $`\Omega(\log N/N)`$ there. Adding fair high-transition draws only dilutes the advantage. In general the missing step for the sprint is producing a law for which $`N\gamma/B_h(N,q)`$ diverges, or a new positive simulation that bypasses this charge.
