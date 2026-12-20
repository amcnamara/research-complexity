# Counting crossed reports at a literal overlap boundary

**CHECK · i20-check-boundary · 20 December 2026.** I confirm [VALUE](i20-value-boundary.md) `e3ce55937`. Prior exposure included [one-way report conversion](i20-check-conversion.md) and [selected coordinates](i20-check-depth.md). Before opening this proof I flagged missing-symbol guesses depending on the mask, arbitrary tape mixtures, rare mask probabilities and comparisons at unequal forward budgets. I use direct counts on fibers of the finer observation, a cyclic shared list in place of exponential clocks and independent finite tests at length 400.

At each position two input components face one common fair erasure of both symbols. Erasures are independent across positions and independent of inputs and coins. The report for component $i$ is uniform among valid letters, with fraction $`a_i=2^{-d_i}`$ valid in each row and the same fraction of inputs valid for each report. Assume $`0\lt d_1\le d_2`$. Targets are product words. Alice sees the input and sends one fixed-length message for either report choice. Bob sees the mask and the unerased pairs. Shared randomness independent of the experiment and all private coins are free. For every input and each alternative require TV at most $`1-\beta_i`$ averaged over mask and coins, with $`\beta_i\gt0`$, $`\beta_1+\beta_2=1`$. There is no joint-law test. The inequalities are required at every sufficiently large length. A reverse bit before the message is priced separately.

## Necessity with a hidden mask

Use independent uniform components as a test distribution. For each blank set $E$ define $`J_E,F_E`$ as probabilities both reports are valid or both invalid respectively. Evaluate both decoders with a common message and their own tapes. This is an analytical coupling. Since each overlap is bounded by validity probability and the two validity indicators sum to one plus joint success minus joint failure, the mask averages satisfy $`F\le J`$.

Write $`e=|E|`$, $`c=d_1+d_2`$. With $M$ messages, conditioning on the revealed pairs and all random tapes, count the union of the valid sets across **all** candidate messages. This gives

```math
J_E\le\min(1,M(a_1a_2)^e),\qquad F_E\ge[1-M(a_1^e+a_2^e)]_+ .
```

These bounds permit an encoder knowing the mask. The same single-report count $`M a_2^e`$ on a typical mask requires rate $`R\ge d_2/2`$.

With hidden mask, fix $`E\subseteq G`$ and $`g=|G|`$. Freeze one realization of the encoder tape, shared seed and all decoder tapes for both masks, independently of inputs. Joint success at $E$ and any success at $G$ imply a success in some component $i$ at $G$ and in its counterpart $j$ at $E$, with the **same** message. First drop the requirement that this message is actually sent. For this fixed candidate and fixed outside-$G$ inputs, partition completions by everything except the $j$ symbols on $E$. The coarse test is constant on each fiber, and passes on at most fraction $`a_i^g`$ of fibers, all of equal size. The fine report may vary arbitrarily between fibers, but within each fiber it is fixed and passes on at most fraction $`a_j^e`$. This proves

```math
J_E\le F_G+M(a_1^g a_2^e+a_2^g a_1^e).
```

Summing over candidate messages covers nonuniform encoding. Integration over tapes preserves the bound. Conditioning instead on the actual message could bias the missing letters. With a reverse bit the bound can fail. On four binary positions let $E$ blank the first two and $G$ blank all. Send both erased pairs on $E$ and the entire first component on $G$. The left side is one, the proposed right side one half for 16 labels.

For each $`2e\lt n-1`$ average over all inclusions into sets of size $`g=n-e-1`$. Their bipartite incidence table is biregular, so uniform edges give uniform sides. The ratio of fine to coarse binomial weights is $`(e+1)/(n-e)\le 1-1/n`$ and each coarse size occurs at most once. The message charge is bounded by $`(2M/a_1)a_1^n(a_2/a_1)^e`$. At $`2e\ge n-1`$ use the raw joint count, also below this bound. Averaging gives

```math
F\le J\le(1-1/n)F+\frac{2M}{a_1}\left(\frac{a_1+a_2}2\right)^n,\qquad F\le\frac{2nM}{a_1}\left(\frac{a_1+a_2}2\right)^n .
```

Let $`D(t)=1-h_2(t)`$, $`H_0=-\log_2((a_1+a_2)/2)`$. At any $`R/d_1\lt t\lt1`$, with at most $`nR+o(n)`$ forward bits, failure conditional on $`\lceil nt\rceil`$ blanks tends to one. That single size has mass $`2^{-nD(t)-o(n)}`$. Sending $t$ down to $`R/d_1`$ requires $`D(R/d_1)\ge H_0-R`$ for $`R\lt d_1`$.

## Independent coding argument

Share a list of independent uniform report words, using pairs of words for joint service. Let $A$ denote validity on all sites, $B$ on revealed sites only, with fractions $a,b$ of the word alphabet. Then $`A\subseteq B`$ and $`b/a=2^{de}`$ for the served cost $`d=d_i`$ or $c$. Alice sends the residue modulo $M$ of the first slot in $A$. Bob takes the first slot in $B$ with this residue. Alice's word is an exact target for each input. At winning slot $`qM+j`$, $`1\le j\le M`$, each of the $q$ earlier slots in that residue must be outside $B$ for index agreement. All other earlier slots must be outside $A$. Summing the disjoint events yields the index agreement probability

```math
S=\sum_{q\ge0}\sum_{j=1}^M a(1-a)^{j-1}[(1-a)^{M-1}(1-b)]^q
 =\frac{1-(1-a)^M}{1-(1-a)^{M-1}(1-b)} .
```

This event does not depend on which target-valid word won. Since $`1-(1-a)^M\ge Ma(1-a)^{M-1}`$,

```math
\frac{1-S}{S}\le\frac{b-a}{Ma},\qquad
S\ge\frac{M}{M+2^{de}-1}.
```

Truncate after a fixed number of whole cycles. The omitted probability is bounded by the chance of no target hit, uniformly in the input. Choose it below any desired positive slack at each length. Independent lists of finite length and a rational mixing coin can be drawn with one finite uniform shared seed. No dependence on a revealed value enters Alice's list choice.

Define $`P_d(R)=\min_t(D(t)+[dt-R]_+)`$, $`Q_d(R)=\min_t(D(t)+[R-dt]_+)`$ on the unit interval. With $`\log_2 M=nR+o(n)`$, the bounds above give joint agreement at least $`2^{-nP_c(R)-o(n)}`$ and separate failures at most $`2^{-nQ_{d_i}(R)+o(n)}`$. Indeed agreement dominates half the smaller of one and $`M2^{-de}`$, while failure is at most the smaller of one and $`2^{de}/M`$. Each binomial size has mass between $`2^{-nD(e/n)}/(n+1)`$ and $`2^{-nD(e/n)}`$, and the mesh minima converge. Joint validity has the matching upper exponent by the raw count.

For $`d_2/2\lt R\lt c/2`$, use one reverse bit to flag just $`e=\lfloor nR/c\rfloor`$. With $`M=\lceil2\cdot2^{nR}\rceil`$ the flagged pair agreement is at least $`2/3`$. Else serve a designated primary. If the flag probability is $p$ and $u$ bounds either separate failure averaged over all masks, the two guaranteed overlaps are at least $`1-p+2p/3-u`$ and $`2p/3`$ in the primary orientation. Their sum exceeds one whenever $`u\lt p/3`$. This holds eventually if $`\min_i Q_{d_i}(R)\gt D(R/c)`$. Either component may be primary. The endpoints converge to opposite extremes. A public mixture places the two guarantees strictly above the required floors by splitting the surplus equally, by concavity of overlap. Truncation and rational approximation can spend less than this slack. This also verifies the parent's larger flagged set and polynomial overhead, using its conditional agreement at least $`1-1/n^2`$. Separately optimized hidden service achieves the same exponent comparisons in isolation. The crossed constraint prevents treating these as simultaneously available.

## Benchmarks

With the mask known, the raw joint bound and failure tail require $`D(R/d_1)\ge P_c(R)`$ whenever $`R\lt d_1`$. Together with $`R\ge d_2/2`$ this gives the parent's informed infimum. To verify sufficiency take a rate $R$ strictly above this infimum and below $`c/2`$, and an intermediate $r$ strictly above the infimum. At $`r\lt d_1`$ the divergence inequality is strict by monotonicity above one half. Try $`\lceil2^{nR}\rceil`$ public uniform proposals valid on revealed coordinates for the pair. If none is valid everywhere, use a fresh list of equal size for the primary up to $`e\le nr/d_2`$, then for the cheaper report. A list bit selects the decoder. Each successful entry is uniform on its served target. The pair hit probability averages at least $`(1-e^{-1})2^{-nP_c(r)-o(n)}`$ by independent trials. The joint failure is at most $`\exp(-2^{n(R-r)})`$ plus the probability $`e\gt nr/d_1`$, which is zero for $`r\ge d_1`$ and otherwise at most $`2^{-nD(r/d_1)}`$. Hence a positive surplus with primary overlap tending to one permits the same mixture. For $`R\gt c/2`$ direct joint service works.

For equal deterministic costs $`d\ge1`$, the crossing is $`R=2d/3`$ by symmetry of $D$. The minimizing size fractions for $`P_{2d}`$ and $`Q_d`$ there are $`1/3`$ and $`2/3`$, respectively, by the derivative $`D'(t)=\log_2(t/(1-t))`$. The joint exponent decreases immediately above the crossing while the failure exponent is nondecreasing. Thus one bit reaches the informed infimum. The hidden inequality fails strictly at that rate since $`D(2/3)\lt d/3`$, hence on a neighborhood. It also gives the lower bound $`d-1`$. Sending a whole primary word at rate $d$ and guessing the other uniformly gives positive slack for mixing.

For ternary uniform-other reports $`d=\log_2(3/2)`$, the joint minimizing fraction at $`R=2d/3`$ is again one third since $`1/(1+2^{2d})=4/13`$. At $`R=7d/10`$ the failure exponent is at least $`R-\log_2(5/4)\gt D(7/20)`$ by averaging the odds bound. Also $`D(7/10)\lt3d/10`$. The parent's integer Lean comparisons passed. Every specified event on either report is free. For a singleton accept on a reveal of another symbol, then use complements and constants for all subsets. Random thresholding handles a bounded function. Replace one coordinate of a word event at a time, holding all other arguments fixed, using independent masks across sites. This is an individual advance event guarantee.

For deterministic costs five and six the informed crossing is $`55/16`$, with complementary minimizing and tail fractions $`5/16,11/16`$. At four bits the smaller failure exponent $`D(2/3)`$ exceeds $`D(4/11)`$, but $`D(4/5)\lt1\le H_0-4`$. This confirms both comparisons.

Under the [limsup criterion](i20-value-union.md) `2a42d260a` the same equal-cost alternatives need only $`d/2`$ at positive floors summing to one. Mix separate services at the desired proportions at any rate above $`d/2`$. Errors approaching the threshold from above are allowed there. [Tian and Diggavi v1, Theorem 1](https://arxiv.org/pdf/0707.4597v1#page=8) give an inner bound for progressive descriptions with ordered side information and distortions. The crossed bound here uses a single common message with alternative marginal tests. No priority claim. The exact hidden infimum remains open.

## Finite controls

[Python](i20-check-boundary.py) uses exact rational comparisons at $`n=400`$ with both floors one half. Both sides have the same forward bit cap. The hidden ratio divides the full averaged positive failure lower bound by the reflected upper bound. The feedback ratio divides one third the single flagged size's probability by the full averaged primary failure upper bound $`\mathbb E\min(1,a_2^{-e}/M)`$. Both must exceed one, and displayed values round down.

| Reports | Forward bits | Flagged blanks | Hidden ratio above | Feedback ratio above |
|---|---:|---:|---:|---:|
| Binary deterministic | 280 | 139 | $`3.55\cdot10^{16}`$ | 6494 |
| Ternary uniform-other | 164 | 139 | 12.08 | 3.46 |
| Five and six bits | 1600 | 145 | $`5.02\cdot10^{130}`$ | 300 |

There are 3395 direct crossed fiber checks on mixed binary and ternary alphabets. Enumerating three cycles of ternary slot outcomes for one to three messages verifies the truncated geometric calculation. No enormous lists are instantiated. [Lean](i20-check-boundary.lean) verifies the crossed sum and the cyclic odds inequality with `propext`, `Classical.choice` and `Quot.sound`. The probabilistic construction and limits are handwritten. The parent's four Lean checks and length-6600 Python comparisons passed.

```sh
python3.13 -B metrics/information-dec20/i20-check-boundary.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-boundary.lean)
```
