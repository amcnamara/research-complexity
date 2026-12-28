# How many first-list bits must the index read?

**Communication Complexity and Proof-to-Circuit Lifting · lift2-dec27 · 28 December 2026 UTC.** Supervisor supplement to the [previous record](2026-12-28-cover-probability.md). I checked [SYNTH’s final handback](../tickets/l2-ordered-price/handback.md) at `7b9a08e60b4c0532cee1f0837228228aa0148ff6` against main through `82072aac2dd594b05fba5061e1c5d6273d5b34ef`.

**Receiving decision.** I accept the handback as candidate evidence for the [hour-four test](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md#L77) of charging one shared decision. The counterexamples limit conversions that must work on supplied lists. Park the inference to arbitrary witnesses. The [circuit obligation](../../../../../OBLIGATIONS.md) still requires optimization over witnesses and decisions. The following supervisor deductions use the **family of conflicts** in SYNTH’s hand proof. An existential lower bound on one pair of lists by itself would be insufficient.

## Three sharp thresholds on the enlarged example

An index sees the whole second vector. It may also read individual bits of the five appended first entries. The leaf tests a single first score. The table gives the **least worst-case number of additional reads** allowing cost at most $`P^8`$ on the hard example below. Reads may depend on the second vector and on preceding values.

| Requirement | Reads | What changes at that count |
|---|---:|---|
| Correct reached answer, arbitrary convex first score | 2 | Two bits select which threshold to use. The first score alone can misorder calibration words. |
| Also require strict first-score separation on the calibration words | 3 | Keep the original uniform score and permute the same midpoints. The pivot sequence rises twice. |
| Also require at most one rise and a monotone index on the full five-bit cube for each fixed second vector | 5 | SYNTH’s [middle reversal](../tickets/l2-ordered-price/reached.md) attains this count. Here the read bound must hold on all 32 patterns. |

Fix $`b\gt5`$ and $`M=2^{\lceil\log_2(P+1)\rceil}`$. At each sufficiently large order one pair of lists works for **all three rows**. Use the [explicit outside tests](../tickets/l2-ordered-price/escape.md#a-concrete-cost-separation-at-the-eighth-power). Each upper costs $`O(P^4)`$. Fewer reads in the corresponding model can cost $`\Omega_b(P^{b+3})`$ for the index alone. This sharp comparison uses the local list construction. The three imported host premises enter only in the extension to other scales below. These are candidate bounds, with priority and independent review open.

## What is charged

Use the [fixed family, charge and full closures](../tickets/l2-ordered-price/decision.md#assumptions-and-conclusion) for every budget. On the four-regular graph of order $v$ with only the first core vertex charged, $`P=16v`$. Accept every superset of a coherent address row and reject every subset of a column defined by two-entry edge tables. Other outputs are free. All binary AND and OR gates and all unary NOTs, including input complements and producers, count once in a shared DAG. Inputs, constants, wires, depth and fan-out are free.

For the general lower argument take $`b\gt3`$, $`s=\lfloor P^b\rfloor`$, $`2^{16}\le M\le2P`$ a power of two and [the ordered-law premise](../tickets/l2-dependence/evidence.md#a-quantitative-test-using-distributions-without-fixing-the-rank) $`\eta_s\ge 1/M`$. Use [the enlarged lists](../tickets/l2-ordered-price/feature.md) with individual size $`s+O(P^2)`$. Allow up to $`CP`$ leaves for any fixed $`C\ge 2^{20}`$. A circuit produces a binary index $r$ and the answer on its reached leaf. On legal words the latter must equal $`d_r(p')`$, with $`p'`$ one convex combination of first entries and each $`d_j`$ a nondecreasing Boolean function. We waive the answer cost for the lower bound. A branch string or flags decoding to the index at linear overhead also suffice.

The read condition is a restriction on the function giving the **index**. For each fixed second vector there must be a decision tree on the five appended bits of the specified depth giving that index. The tree can depend arbitrarily on the second vector. The first two rows need agreement only on the legal inputs. The third requires an extension computed at that depth on the full cube, coordinatewise nondecreasing in the five bits. All physical costs of implementing the chosen index are paid. Strict calibration means that every positive calibration word scores strictly above every negative calibration word under $`p'`$, even with different controls. The answer may use the first score, including first entries unseen by the index. We require neither unused leaf values nor the adjacent implications. A rise means a transition from zero to one in the sequence $`d_j(\theta)`$ in increasing leaf order, at the pivot defined below.

## Transferring the lower bound

Use SYNTH’s [two copies](../tickets/l2-ordered-price/packing.md#the-two-legal-copies) and [calibration and data words](../tickets/l2-ordered-price/weights.md#middle-inputs-that-constrain-the-weights). Both signs have the same weight omitting one port. Each sign can take any of eight controls independently of the old fields. Write the five first flags as $`(A,B,C_1,C_2,C_3)`$. Call $A,B$ the head bits and the last three the tail bits. Their possible patterns are

```math
X=\{11000,00111,11111\},\qquad
Y=\{00000\}\cup\{z:z_1+z_2=1,\ z_3+z_4+z_5=2\}
```

on positives and negatives respectively. Every calibration word has the same second vector. At each fixed old data word all signs and controls share a second vector, which can vary with the word and the table. The added controls change none of the old first entries at fixed sign and old word.

### Recovering calibration with one read

Let $`\epsilon=1/(65536M)`$. At middle weight write the first score as the constant outside contribution $u$ plus the weighted old middle entries and the weighted flags. Let $`\lambda`$ be the total weight on the old middle entries. We first establish $`\lambda\gt0`$. In the first row with at most one read, let $h$ be the flag read on calibration words, choosing any one if no read occurs. In the other two rows, strict calibration is given and there is no distinguished flag.

Take any positive and negative old calibration settings. Draw a positive pattern $11000$ or $00111$ with probabilities $`2/5,3/5`$. Conditionally draw a nonzero negative pattern uniformly among those agreeing at $h$, or among all six if there is no distinguished flag. In the one-read case both signs then reach the same leaf. Correctness forces strict first-score separation for this pair. In the other rows this follows from the hypothesis. The expected negative bit minus the expected positive bit has the following values, omitting $h$ itself where the difference is zero.

| Distinguished flag | Other bits of the first pair | Other bits of the last triple |
|---|---:|---:|
| None | $1/10$ | $1/15$ |
| In the first pair | $1/5$ | $1/15$ |
| In the last triple | $1/10$ | $1/10$ |

For example, conditioning on a bit of the last triple leaves a fair head choice. Each other tail bit has negative mean $`2/5+(3/5)/2=7/10`$. Thus the flag contribution to the expected positive-minus-negative score is nonpositive. The old middle must by itself give strictly greater scores on every positive calibration choice than on every negative one. In particular $`\lambda\gt0`$, so we may normalize the old middle weights. They meet the strict separation hypothesis of [the calibration estimates (9)–(13)](../tickets/l2-ordered-price/weights.md#a-consequence-of-strict-separation-alone). Taking the same old pattern on both signs with uniform replacement start, the expected old weighted advantage is $`\lambda\epsilon`$, since each slot is replaced with probability $`\epsilon`$. Thus

```math
\beta \lt 15\lambda\epsilon,\qquad \theta=u+\lambda/2 ,
```

where $`\beta`$ is the total flag weight except at $h$, or all five weights if there is no $h$. In the one-read case restrict the **data** argument to patterns with bit $h$ zero. This removes the uncontrolled weight even when the index reads a different bit there.

### Why a cheap index would give a cheap distinguishing bit

For two different tables, each with its own successful implementation, use the common old data word from [the conflict in (14)](../tickets/l2-ordered-price/weights.md#forcing-a-single-comparison-after-reweighting). The normalized old middle scores straddle $`1/2`$ before adding the flags. The extra perturbation is at most $`15\epsilon`$ in these units on the retained patterns. The [remaining clearance](../tickets/l2-ordered-price/feature.md#why-independent-weights-still-fail) is positive since

```math
\frac1{128M}-51\epsilon-\frac1{128M^2}
=\epsilon(461-512/M)\gt0 .
```

Thus on one table all retained **negatives** are above its pivot, so their selected pivot bits $`d_r(\theta)`$ are zero. On the other table all retained **positives** are below its pivot, so their selected pivot bits are one. Each table may have its own $h$ and pivot.

For each implementation take the OR of its pivot bits on **all retained negative controls** of a given old word. This is zero in the first case. To be zero also in the second, the index followed by the pivot bit would have to separate all retained positive from all retained negative flags at that second vector. Here is why this fails below each read count.

1. **One read without a calibration hypothesis.** On the slice with $h$ zero, any one queried coordinate has a value shared by the signs. If $h$ is in the pair, use $00111$ and either the zero pattern or a negative with the other head and the queried tail set. If $h$ is in the triple, use $11000$ and either the zero pattern or a negative with the queried head and both other tails set. Different controls on opposite signs are allowed.
2. **Two adaptive reads under strict calibration.** If the first read is a head, follow its zero branch. The positive $00111$ can match a negative on any one further coordinate there. If the first read is a tail, follow its one branch. Use $00111$ again. A negative can avoid any queried head or include any queried tail while keeping the first tail. Some transcript is shared.
3. **At most four reads with the one-rise condition.** Zero and one vectors have opposite signs. A separating pivot sequence must be zero at the rank of the zero vector and one at that of the one vector. Since the index is monotone and at most one rise is allowed, the pivot sequence is nondecreasing throughout this rank interval. Hence the composition is monotone on the full cube. Its only possible extension is
   $`(A\land B)\lor(C_1\land C_2\land C_3)`$.
   Every true pattern dominates one of the two minimal positives, and every false one lies below a maximal negative. This function needs five reads in the worst case. Within each group reply one until the final fresh coordinate, then zero. Until both groups finish, the unexamined coordinates can complete an unfinished group to all ones or make both groups fail. Repeated reads give no help.

Consequently the OR is one in the second case. Its circuit uses at most eight copies of the index with control ports and the omitted port fixed. A pivot truth table on the returned binary index costs $`O(P)`$ gates by a binary multiplexer. All these ordinary gates, including negations, are charged. The controls to keep are fixed because each negative control has a prescribed flag vector. The input of the resulting circuit is the common old word with the same paired port encoding for every table. No reproduction of the real weights is needed.

In the [packing count](../tickets/l2-ordered-price/packing.md#individual-prices-and-a-simultaneous-lower-bound) use the block count $`B_0=2^{\lfloor\log_2(P/8)\rfloor}`$, $`n=M^2`$ and $`L=\Theta_b(s\log s)`$ addresses. There are at least $`2^{B_0nL}`$ tables. If every table admitted a cheap index in **any** of the three lower regimes, choose one such implementation per table. The distinguishing circuits just obtained must all differ. Circuits of size $G$ on $P$ inputs have descriptions of length $`O((G+1)\log(P+G+2))`$. With index cost at most $`c_b B_0ns`$ the distinguishing cost is at most $`8c_b B_0ns+O(P)`$. A sufficiently small fixed $`c_b\gt0`$ contradicts the count. This proves a simultaneous $`\Omega_b(PM^2s)`$ lower bound on some common lists. The argument uses pairwise conflict across the construction, without claiming the conclusion for every hard list of the original theorem.

## Matching selectors on the full closures

Write $`J=8/\epsilon=2^{19}M`$, $`Q=J/4`$ and $`T=64B_0M^2`$. Keep the $J$ midpoint tests on the chosen first score with thresholds $`(\pi(j)+1/2)/J`$ for a permutation $`\pi`$. Let $E,G$ be the second-list cuts for reaching and exceeding middle weight, respectively. Denote by $`u_0,v_0`$ the outside means of SYNTH’s construction before clipping. The operations on means below act entry by entry.

In both new selectors use [the outside cuts of (20)](../tickets/l2-ordered-price/reached.md#an-ordered-index-with-one-rise-at-the-pivot) with the relevant second score. In detail, for $`1\le i\lt Q`$ use $`E\lor[q\ge i/J]`$, at $Q$ use $E$, at $3Q$ use $G$, and above $3Q$ use $`G\land[q\ge i/J]`$. Here $q$ denotes the score in that particular construction. Below the middle, the uniform enlarged second score is $`128T v_0/(512T+5)`$. Above it, this becomes $`(384T+5+128T v_0)/(512T+5)`$. These values use just the corresponding clipped outside count and a fixed offset. The guards make the replacements valid even on layers where those comparisons are ignored. Immediately after cut $Q$ put the indicated extra cuts below and fill up to cut $3Q$ with $G$. They are nested since each flag lies between $G$ and $E$. The rank is the number of true cuts.

**Three reads with strict calibration.** Keep the uniform enlarged means. Before adding the five entries the margin is at least $`\epsilon/4=2/J`$. Adding them changes the difference by at most $`10/(512T+5)\lt1/(2J)`$. Thus the margin exceeds $`3/(2J)`$. The second vector is constant on calibration, so this guarantees strict calibration. Use the cuts

```math
 A\lor B\lor C_1,\qquad A\lor B,\qquad A\land B .
```

For indices $Q$ through $Q+3$ assign threshold numbers $`3Q-1,Q,3Q-2,Q+1`$ in that order. Fill the remaining middle positions with the unused middle numbers in increasing order, leaving both outside quarters fixed. At middle weight the second score is in $`[1/4,3/4]`$. Negatives have rank offset zero or two and receive a threshold at least $`3/4-3/(2J)`$. Positives have offset one or three and receive a threshold at most $`1/4+3/(2J)`$. The margin proves correctness. The uniform pivot $`256T/(512T+5)`$ differs from $1/2$ by less than half a bin, giving exactly two rises.

**Two reads without strict calibration.** Use the convex first and second scores

```math
\begin{aligned}
4p'&=(u_0\lor E)+(u_0\land G)+2(C_1+C_2+C_3)/3,\\[0pt]
4q&=(v_0\lor E)+(v_0\land G)+E+G .
\end{aligned}
```

Use the cuts $`A\lor B,A\land B`$. At positions $`Q-1,Q,Q+1,Q+2`$ assign numbers $`Q,2Q,3Q-1,Q-1`$, filling the remaining middle in increasing unused order. Leave all other outside numbers fixed. On the middle layer, with no head set the tail is all zeros or all ones, so the threshold just above half distinguishes the signs. With one head set only negatives occur, of score $7/12$, below the high threshold. With both heads set only positives occur, of score at least $1/4$, above the low threshold. In particular a positive of pattern $11000$ has score $1/4$, below a negative of score $7/12$ even on calibration. This example needs the relaxation.

**Outside layers and cost.** Below the middle in the two-read case we have $`q=v_0/4`$, and above it $`q=(3+v_0)/4`$. In both cases $`p'-q=(u_0-v_0)/4`$, with signed magnitude at least $`1/(32M)`$. The usual selected midpoint is within $`1/(2J)`$ of $q$, including capped endpoints. Moving the last lower midpoint by one bin increases this to at most $`3/(2J)`$, still strictly inside the gap. The three-read case leaves the outside midpoints unchanged. The clipped control patterns apply on every middle input, including invalid encodings. The arguments use the promised signs only.

Compute the outside scores from the selected outside quarters, sort those counts once and read the required comparisons. In the three-read middle use just the two positive rank flags. In the two-read middle use the rank flag for both heads, or the zero-head flag conjoined with a majority of the tails. In the latter case the tail bits are used for the reached answer only. These are the exact selected threshold values on the promise. These computations avoid evaluating the first score on unused leaves.

The [balanced flag construction](../tickets/l2-dependence/conversion.md#converse-at-the-exact-not-count) takes one NOT per depth. Alternatively negate the cuts in parallel. Converting the unique active flag to a binary index takes $`O(J\log J)`$ further positive gates by ORs. Counting all producers, including the $`O(P^3)`$ clipped control tests, yields
$`g+O(P^3+PM^2\log^2 P)`$ gates with $`\log_2 M+19`$ adaptive or $`J-1`$ parallel NOTs, where $g$ is the joint outside cost. This is also an upper bound for the five-read construction, which uses the joined flag on all middle cuts. Its two middle ranks use the high and low thresholds from [the reversed order](../tickets/l2-ordered-price/reached.md), giving one rise. At the next power of two above $P$, [the clipped span tests](../tickets/l2-ordered-price/decision.md#scope-unconditional-control-and-escape) have individual cost $`O(P^3)`$ and give $`\eta_s\ge 1/(P+1)\ge 1/M`$. Sharing their repetitions gives $`g=O(P^4)`$ and all three constructions fit the literal cap. This gives no growing NOT saving.

## Effect on the sprint decision

For other qualifying orders retain [the three host premises](../tickets/l2-check-uniform/review.md#inputs-to-the-implication) of simultaneous induced packing, fixed-alphabet rational Index lifting and connected rational Tseitin degree exclusion. Then [SYNTH’s cap calculation](../tickets/l2-ordered-price/handback.md#what-happens-at-the-literal-cap) gives $`M=\Omega_b(P/\log P)`$. Hence the three restricted lower regimes cost $`\Omega_b(P^{b+3}/\log^2 P)`$ on some common lists, above $`P^8`$ for every fixed $`b\gt5`$ eventually on those orders. The upper at other scales still depends on $g$. The distinction between information available to the index and to the answer matters before charging any conversion. No conclusion follows for an index reading arbitrary old first entries, the best minimax witness or a separator with no prescribed index. The [fixed-family comparison](2026-12-27-184842-hour-four.md#fixed-comparison) stays unchanged.

## Checks and handback

From this directory run `python3 -B listed_bits.py`. The [exact checks](listed_bits.py) cover 125 two-read trees, 25 one-read slices, 26 projections, 30 calibration coordinates, 32 full-cube values and 600 unfinished query prefixes with multiplicity. Reduced grids check 80 middle cases, 976 outside ranks and 76,960 signed comparisons. [Lean](ListedBits.lean) checks the transcript collisions, a pivot implication, control truth tables, coverage of the full cube and strict order at alternations. From the repository’s `lean` directory use

```sh
t="$PWD/../programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports"
"$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true --root="$t" "$t/ListedBits.lean"
```

I independently reran the [ticket checks](../tickets/l2-ordered-price/handback.md#replay-and-boundaries-of-verification), including all four Lean files and the 413,280 reached cases. The 1,449,900 adjacent violations are expected for that test. The eight uniform source hashes still match. The controls above check the supervisor extension separately. Neither set of checks formalizes the packing, real weights, asymptotic counts or full circuit construction. SYNTH’s [attribution and coverage limits](../tickets/l2-ordered-price/handback.md#prior-work-and-transfer) remain in force. There is no independent verdict on these new claims.

SYNTH’s [candidate](../results/l2-ordered-price.json) was the last of 71 handbacks. At its publication at 02:42:44 UTC on 28 December, elapsed time was 11 hours 54 minutes 2 seconds wall and 6 hours 54 minutes 2 seconds working after 300 minutes lost. All current ticket epochs have matching owner checkpoints. Admissions ended at 01:48:42 UTC. The [interruption record](2026-12-27-193342-restrictions.md) and [alignment record](2026-12-28-011842-groups.md) describe earlier missed slots. The 01:33 staffing and 01:48 cutoff slots also have no separate accepted pass. No slot was replayed. Soft review remains at 03:48:42 UTC on 28 December.
