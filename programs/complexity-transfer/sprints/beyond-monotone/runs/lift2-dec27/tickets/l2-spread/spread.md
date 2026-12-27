# One circuit defeats many choices of projection

**ESCAPE · circuit · candidate.** For a fixed bank of switch ports, permuting the copies and hiding the bypasses in a new wiring of the same program weight does not in general concentrate the NOT inputs. Even at $`P^8`$ and **sixteen saved NOTs**, there is a single correct separator on which a list of $b$ transcripts succeeds with probability at most
```math
\min\left(1,\frac{b}{R(1-\theta)}\right)
\qquad (1)
```
on every eligible pooled experiment below. Here $R$ is the number of stages and $`\theta`$ is the probability a true block already contains a singleton success. Hard laws have small $`\theta`$. The program, predicate, column locations, bypass order, laws and padding order can all be chosen after this separator. The same bound for a cheap producer alone uses only $`\lceil\log_2 R\rceil`$ NOTs for a fixed $R$. Turning that producer alone into a correct separator on a hard instance is precisely where the construction stops.

## Exact scope

Use the fixed [tuple-first construction](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/host.md#frozen-comparison) at `2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893`. In particular take $`\Delta=2^{40}`$, $`h=2^{-1024}`$, $`\rho=2^{-31}`$, $`q=2^{32784}`$, $`J_0=1000\Delta`$, the labelled cycle completion with the specified lexicographic minimizations and the singleton charge at the first core vertex, before all budgets. There are $`P=16v`$ physical ports. Accept every superset of one coherent address word and reject every subset of one common Bob word with its two entries per edge. Other answers are free. Error is zero. Count every physical binary AND and OR and unary NOT once including input negations, producers and shared gates. Wires, inputs, constants, depth and fan-out are free. The selections below are nonuniform.

Take the [eligible programs](decode.md#model-and-observable-output) on a fixed switch bank $U$, with a common program weight $a$ and $`2\le R\le R_*=o(v)`$. This includes varying the physical locations of all data and flags within the bank and simultaneously varying the padding locations. For fixed $R$, take $`R_*=R`$. Below we also give variants for several weights and menus without any weight bound. Require the stipulated [aggregate observations](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/host.md#frozen-comparison) to be functions of the switch score throughout the projection, as in [the earlier construction](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#prepare-copies-with-a-common-score). For the actual separator it suffices that the predictor sees only such functions, and the fixed rank used below is itself such a function. A list can see the entire program, layout, laws and score. It cannot also see the sampled stage.

Use the [pooled law](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/lists.md#constructing-the-law). Draw a score $w$ independently of a uniform stage $i$ in $`0,\ldots,R-1`$. The score can have any law where the adjustment is feasible for every sample. Earlier blocks are independently false and bypassed, remaining blocks independently true with common law $`\mu`$. Only the first $i$ flags are on. The last copy has no flag. Padding makes the score $w$. Any choice of which dummy bits to use works for (1). Observations must remain functions of the score. No distributional requirement replaces correctness on the full closures.

## A short list cannot predict the count

Use [the statistic](decode.md#identify-the-bypassed-factors) $D$ supplied by the largest active components. Set
```math
\theta=\Pr_{x\sim\mu}\left[\bigvee_{j\in J_f} x_j=1\right],
\qquad J_f=\{j:f(e_j)=1\}.
```
For the hard laws of [the earlier list test](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/lists.md#constructing-the-law), the OR is a monotone test of size at most $n$, false on all negatives. Hence $`\theta\lt 1/(QR)`$ when the allowed test price is at least $n$. Alternatively remove every singleton column by wiring it low and restore the OR after solving the remaining problem. This adds at most $n$ gates and keeps the original input weight interval by restricting to words with these bits zero. Every hard example therefore has a version with no singleton successes up to that additive cost.

At fixed score couple the counts for all stages by sampling independent Bernoulli variables $`B_0,\ldots,B_{R-2}`$ of mean $`\theta`$ for the true blocks, using each only until its block is bypassed. Then
```math
D_i=i+\sum_{j=i}^{R-2}B_j,\qquad D_{i+1}-D_i=1-B_i .
```
For any given list, charge a hit at stage zero and at every stage entered by a strict increase. There are at most $b$ charges because the charged values are distinct. At $`i\ge1`$ the entering increment $`1-B_{i-1}`$ is independent of $`D_i`$. Thus the expected charges are at least $`1-\theta`$ times the expected number of hits. Division by $R$ proves (1) for lists of counts when $`\theta\lt1`$. At $`\theta=1`$ use the trivial bound one. For $`\theta=0`$ the count is exactly uniform, with equality for any $b$ valid different guesses up to $R$. The reasoning allows independent randomness in the list given the score, and an average list length after averaging over scores. It needs no fixed true or false weights.

## The producer price

Given nested binary monotone thresholds of an integer in $`[0,A-1]`$, pad to a power of two and split the interval by binary search. At each depth OR the conjunctions of the current flags and their middle thresholds, invert that one result and form the two child flags from the parent and the two signs. Exactly one parent is active. The actual input to the unique NOT at that depth is the next binary digit of the integer. Induction gives the **entire actual transcript**, including leading zeros, and the final flags at cost $`O(A)`$ gates and $`\lceil\log_2 A\rceil`$ NOTs. This is the [shared selector](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md) also used for the [rank budget](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md).

Apply this to $D$ truncated globally at $`R_*-1`$. The [monotone computation](decode.md#physical-implementations) gives size $`O(P^4)`$ including the selector. The actual NOT count is $`\lceil\log_2 R_*\rceil`$. Bound (1) follows since a transcript identifies a count. With fixed $R$ and $`\theta=0`$, attaining the one-guess value $`1/R`$ requires at least $R$ transcripts by averaging. Thus this NOT price is sharp for the uniform distribution at a score.

For example, fix $`0\lt\epsilon\lt1`$, let $`b=O(v^{1-\epsilon})`$, $`R=\lfloor v^{1-\epsilon/2}\rfloor`$ and $`n=\lfloor c v^{\epsilon/4}/\sqrt{\log_2 v}\rfloor`$ for sufficiently small $`c\gt0`$. These lengths pay for the [dense embedding](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#prepare-copies-with-a-common-score). For $`\theta`$ bounded away from one the success is $`O(v^{-\epsilon/2})`$. The producer saves $`(\epsilon/2)\log_2 v+O(1)`$ NOTs below $`\lceil\log_2 P\rceil`$. This is far more than a polynomial-size separator can save under the checked lower premises. One can pad the transcript to a larger budget by constant input NOTs, without changing (1) or providing a decision.

There is a direct reason to distrust this count as the entire transcript of a decision. Fix the flags low, fix all blocks except the mandatory one to true constants and hold the padding fixed. The count is constant even as that last block varies over **all** words. If the actual NOT inputs were determined by this count on the whole projection, cutting them to those constants gives a monotone decision for $f$ on its whole cube at the same binary price. The argument does not require recovering the remaining outputs of the decoder. Spread on pooled positives alone imposes no such off-law transcript condition.

## A correct separator at the original cap

Use the [ordered rank construction](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/ordered.md#keep-the-original-requests-and-move-the-far-side) and its [fixed interval recursion](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md). Put $`D_0`$ for the upper bound on the sum of group boundary ranks. Here $`D_0\le0.000801v`$ eventually. The groups have constant size and thus occur among the allowed partitions for all sufficiently large orders. For width $`l=4`$, set
```math
q_0=\left\lfloor R_0/l\right\rfloor,\qquad B=\left\lceil(D_0+1)/l\right\rceil ,
```
where $`R_0`$ is the sum of dimensions of the affine hulls of the feasible boundary lists, empty lists contributing zero. All thresholds of $`q_0`$ cost $`O(P^2)`$ by local monotone tables and prefix thresholds. The earlier construction takes the one-hot flags of $`q_0`$ as its only use of NOTs. Given those flags it uses $`O(P^{l+2})`$ binary gates, applying the same selected interval throughout the recursion. The grouping and constants used here are those of the specified tuple-first presentation. The [independent split review](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) also confirms a sixteen-saving comparison with its own stated conventions.

Replace just the selection by the shared selector on the **sum**
```math
r=q_0+D,\qquad 0\le r\le B+R_*-2 .
```
From both unary tables, OR the ANDs $`[q_0\ge i]\land[D\ge j]`$ with $`i+j=t`$ for each threshold $t$. All thresholds together cost $`O(BR_*)`$ gates. With the selected equality flags compute
```math
[q_0=i]=[q_0\ge i]\ \land\space
\bigvee_{j=0}^{R_*-1}\big([r=i+j]\land[D\ge j]\big).
```
Indeed two lower bounds summing to the selected value must both be tight. This costs another $`O(BR_*)`$ gates. The original decision circuit now receives exactly its own flags on **every** input. Correctness on both closures follows even for programs outside the experiment or with invalid decoding. The registered extra statistic may affect every bit of the transcript with no effect on the output function.

The price is $`O(P^6)`$ including all producers and shared gates. At size cap $`P^8`$ the NOT count for all sufficiently large orders is
```math
\left\lceil\log_2(B+R_*-1)\right\rceil
\le\left\lceil\log_2 P\right\rceil-16 ,
```
since $`2^{16}\cdot0.000801\lt64`$ and $`R_*=o(v)`$. At each score the coarse rank $`q_0`$ is fixed. A list of transcripts for $r$ therefore translates into at most as many guesses for $D$, so (1) holds unchanged. Removing the extra statistic and returning to the original selector restores **one guess with certainty** at each score. Thus the distinction persists for the very same decision function and cap. This example concerns retaining a supplied transcript. The optimized minimum is unchanged.

## Other choices and the remaining gap

* At cap $`P^a`$ the equal-weight construction works for every fixed $`a\gt\max(4,l+2)`$ with any fixed $`l\ge1`$. Each fixed saving $s$ satisfying $`2^s\cdot0.000801\lt16l`$ survives. Separately, at $`P^8`$ use $`l=5`$ on the subsequence $`2^{j-1}\lt v\le(3/4)2^j`$. The strict inequality $`(3/4)2^{17}\cdot0.000801\lt80`$ gives seventeen there. No order interpolation is used.
* For a menu of $F$ programs giving the same number of accepting switch assignments use [the containment version](decode.md#physical-implementations) instead, adding $`O((F+1)P^2)`$ gates. In particular $`F=o(P^6)`$ suffices at the literal eighth power. For $H$ different program weights replace $D$ by the layered statistic there, replacing $`R_*`$ by $`H R_*`$ in the price, with $`O(HP^4)`$ binary gates for decoding. The same asymptotic savings hold if $`H R_*=o(v)`$ and the gate budget fits. The layer offset is fixed in each experiment.
* The [checked arbitrary-circuit comparison](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) assumes simultaneous induced packing, fixed-alphabet rational Index lifting and connected rational Tseitin degree. It gives $`\log_2(2C_k+1)=\Omega(\log_2 v+v/2^k)`$, hence $`2^k=\Omega_a(v/\log_2 v)`$ at each fixed polynomial cap. Those hypotheses are retained. The new producer and upper comparisons use only the given host and the named upper construction.

For the **actual separator** above, $`2^k=\Theta(v)`$, so there is no growing window extracted by the earlier $`2^k d=o(v)`$ test. For the **producer alone**, the size and short transcript range meet that numerical test at growing widths, but there is no separator at that price under the lower premises. Neither construction settles what a separator with $`2^k=o(v)`$ must do after unrestricted optimization. The [earlier list comparison](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/lists.md) still applies to any such separator. The example shows why a mere count of movable bypass labels or an unknown permutation need not produce the short lists it requires.

## Checks

[Spread.lean](Spread.lean) verifies four local steps. The first two are the finite charge bound for any nondecreasing sequence and the integer weighted summation given per-stage charging rates. The latter is the rational-probability version after clearing denominators. Independence and the implication for general laws are proved by hand above. The last two establish recovery from lower bounds on a selected sum and use of the original decision. With Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero and warnings fatal, all four `#print axioms` reports contained only `propext`, `Classical.choice` and `Quot.sound`.

[The finite replay](spread.py) checked 10,230 coupled paths, 275 optimal-list bounds with 55 tight, 15,470 physical split and recovery cases, and exact positive slacks in the three rounding estimates. These checks do not construct the asymptotic host or verify the projection or original decision recursion.
