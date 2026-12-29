# Checking the joint circuit and the eighth-power cap

**Confirmed for both assigned claims.** At the [pinned revision](https://github.com/amcnamara/research-complexity/tree/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost), the [interval construction](../l3-residual-cost/interval.md) and [gate count](../l3-residual-cost/price.md) support one circuit with at most

```math
 h+3\ \text{NOTs},\qquad (2d+3)u+O(P^{7/2})\ \text{physical gates in total}.
```

The circuit returns $G$, $`F_-`$ and $`F_+`$ exactly everywhere. Two of the counted gates give a separator. **The literal cap holds eventually** if $`s=o(P^8/\log_2\ell)`$. The existence of such a small residual circuit remains a premise. This verdict covers just those two assertions in [the parent decision](../l3-residual-cost/decision.md) and [result](../../results/l3-residual-cost.json). The other variants, obstructions and the general linear-size question are outside the review.

## Setting and challenge

Keep the [ordered split family](../../../../SPRINT.md#one-fixed-comparison), including the first-core singleton charge and all labels, fixed before any circuits. For $P=16v$ ports take $U$ upward from coherent rows and $V$ downward from common table words satisfying the local parity conditions. Use deterministic nonuniform circuits, zero error, paid binary AND and OR and unary NOT including input complements. Inputs, constants, wires, fan-out and depth are free. Put

```math
 \ell=\log_2 P,\quad w=\lfloor c\ell\rfloor,\quad R=\lfloor |x|/w\rfloor,\quad
 m=1+\lfloor P/w\rfloor,\quad k_0=\lceil\log_2 m\rceil .
```

Fix $`c\gt0`$ and take sufficiently large orders. Assume a positive network of size $`O(P^{7/2})`$ with raw thresholds of $R$ and two outputs on raw bits and rank flags. The hypotheses are $`F_-|_V=0`$ and $`F_+|_U=1`$. The raw circuit $G$ has $u$ binary gates, $`k\le\lceil\ell\rceil`$ NOTs and $`s=u+k\le P^8`$. Require the correct sign from $G$ only on the two closures intersected with $`Z=\{x:(F_-,F_+)=(0,1)\}`$. The rank flags must be generated internally.

I previously checked the two-output merge, scores, windows, cover, formula and projection results and the band selector. I knew the disagreement reduction, the earlier replay cost linear in $k$ and some related summaries. Before disclosure I froze a test involving a producer feeding many later NOTs, collisions between ranks and transcripts, arbitrary errors after a mismatch, and full-cube outputs. I checked the 15 pinned hashes, including the result, after the freeze. My independent calculation charges **entire layers** even if a round uses only one wire. I also changed the direction of the comparison scan and the final rank decoding.

## Why equal totals are safe

Order the NOT inputs topologically, most significant first, and pad on the right with zeros to form the word $p$. Write $`h=\max(k,k_0)`$, $`d=\lceil\log_2(h+1)\rceil`$, $`D=2^d`$, $`N=2^h`$, $`H=h+3`$. The target integer is $`Y=A(p)+R`$ with

```math
 A(p)=p+\sum_{t=0}^{h-1}\left\lfloor 2^t/D\right\rfloor
                      \left\lfloor p/2^t\right\rfloor .
```

Each summand is nondecreasing and at most $p/D$, so $`A(p)\lt2N`$. For $`q=2^b\lfloor p/2^b\rfloor`$, truncating to $q$ loses at most $`2(p-q)`$ in score. For $`t\le b`$, rounding both arguments down to multiples of $`2^t`$ leaves $q$ unchanged and can only decrease or preserve $p$. For $`t\ge b`$ both round to the same value. Thus each term loses at most $`(p-q)/D`$. At any boundary with $`2^b\mid z+1`$ and $`b\lt h`$, term $b$ alone gives

```math
 A(z+1)-A(z)\ge 1+\lfloor 2^b/D\rfloor .
```

Start with $`L=0`$ and $`W_0=3N-1`$, so the target lies in $`[L,L+W_0]`$ since $`0\le R\lt m\le N`$. For $`0\le j\lt H`$ let $`a=\min(h,j+d)`$, $`B=\max(0,j-d-3)`$, and let $q$ retain the first $a$ digits of $p$ with remaining bits zero. Ask if $`A(q)+R\ge T=L+\lfloor W_j/2\rfloor+1`$. A yes sets $L$ to $T$. A no keeps $L$. In either case $`L\le Y\le L+W_{j+1}`$ with

```math
 W_{j+1}=\lfloor W_j/2\rfloor+e_j,\qquad
 e_j=\begin{cases}2^{h-a+1}-1 & a\lt h,\\[0pt] 0 & a=h.\end{cases}
```

This follows from the old interval on a yes and the one-sided truncation bound on a no. Each nonzero $`2^{j+1}e_j`$ is below $`4N/D`$. There are at most $h$ such terms. Hence $`2^j W_j\lt7N`$ throughout and $`W_H=0`$.

Before round $j$ settle all digits through $B$ in order. For digit $i$ starting at one, let $z$ be the last full word with the known earlier bits and a zero here. The actual producer gives $`[p\gt z]`$. Its complement is $`[A(z)+R\ge L]`$. Indeed a left word makes this true. On the right the jump exceeds $`W_j`$ since $`2^{h-i}/D\ge8N/2^j`$, so the test fails. At the finish settle every remaining digit by strict increase and zero width. This is how two inputs with the same $Y$ can recover different words. The unary rank thresholds still participate. The endpoint by itself would be insufficient.

## A forward scan and a count by layer

In one round traverse the first $a$ producers. At position $i$ take the last **truncated** word $z$ extending the tentative prefix with a zero, ones up to $a$, then zeros. Pair the current producer $C$ with $`S=[A(z)+R\ge T]`$. Use permanent wires through $B$ and thereafter use $S$ in place of the NOT. Extend tentative prefix flags with $S$ for zero and $C$ for one.

Until the first equal pair all these substitutions are exact, by induction on the original gate order. On such a prefix $`C=[q\gt z]`$. A pair of ones forces yes and two zeros force no by monotonicity. Either opposite pair passes on the decision. To check the parent's reverse fold independently, start $`J=0`$, $`K=1`$ and update in the forward direction with

```math
 J'=J\lor(K\land C\land S),\qquad K'=K\land(C\lor S).
```

If the first equal pair is two ones, the answer stays yes. Two zeros at the first equal pair prevent all future wins. Finish with $`J\lor(K\land [A(q)+R\ge T])`$, using the tentative word at the terminal. Only an entirely opposite sequence needs a correct terminal. This also handles no digits, consecutive NOTs and padding. Later inconsistent flags may activate many entries or none. No conditional choice of physical gates is needed.

Group each binary gate by the index $i$ of its last NOT ancestor, with zero for none. A gate in layer $i$ reads only raw bits, constants, earlier layers, earlier gates of the same layer and NOT outputs through $i$. The next NOT input is available after this layer. Build layer zero once. Build each later layer permanently when its index settles. In a round make one temporary copy of **all** layers satisfying $`B\lt i\lt a`$, in order, with arbitrary fan-out within the pass. Thus a temporary copy requires

```math
 i-d+1\le j\le i+d+2 .
```

This permits at most $`2d+2`$ copies in addition to the permanent one. It covers every copy charged by the parent's more selective test using the first NOT descendant. Neither candidate prefixes nor consumers multiply this charge. This schedule is acyclic because a round reads only earlier decisions and earlier producers in topological order. The permanent output is exactly $G$ even if its last wire is itself a NOT output.

All path endpoints are hardwired functions of the answer history. At every level, split all history flags by the common answer and its complement, paying one NOT per round. Prefix flags also split with two ANDs. For a lookup at history length $j$ and prefix length $t$, each pair specifies one threshold of $R$ or a constant. For each prefix OR the conjunctions of history flags and their thresholds, then AND with that prefix flag and OR across prefixes. This costs $`2^{j+t+1}+2^t-1`$ binary gates. A surviving prefix and history select one entry. No current answer feeds its own lookup. Summing over $`0\le t\le a`$ and all rounds costs $`O(2^{H+h})`$ by two geometric sums. Permanent lookups fit the same bound by summing once per digit. Flag trees and the five gates per scan step plus two at the terminal fit too.

At the end route the conjunction of each history flag and permanent word flag to the bucket $`r=L-A(p)`$ if $`0\le r\lt m`$. OR within buckets. Only one pair is active, giving exactly the desired $`[R=r]`$ indicators in $`O(2^{H+h})`$ gates. The parent's separate lookups per bucket also fit at $`O(m2^{H+h})`$. Indeed $`m\le N=O(P)`$ since $`w\ge1`$ eventually and $`k\le\lceil\ell\rceil`$. Pay once for the assumed positive network including raw rank thresholds. Substitution of the exact indicators gives both original bits on every input.

## Readout and cap

Pay two more gates for $`F_-\lor(F_+\land G)`$. On $U$ either the first bit accepts or the pair is $`(0,1)`$ and $G$ accepts. On $V$ the first bit is zero and either the second bit rejects or $G$ rejects. The pair $`(1,0)`$ can occur off the promise, where each of the three outputs must still match its original value. No membership test is used.

For the fixed family $`k_0=\ell-\log_2\ell+O_c(1)`$, whence $`d=\log_2\ell+O(1)`$. Dividing the proved price by $`P^8`$ gives at most

```math
 O\left(\frac{s\log_2\ell}{P^8}\right)+O(P^{-9/2})=o(1)
```

under the assigned little-o premise, so the total is eventually below the literal integer cap. Even a big-O version of that premise alone gives no slack from this estimate. For instance, take $`\ell=h=2^t`$ and $`u=\lfloor P^8/(2t)\rfloor`$. The numerical term $`(2t+5)u`$ already exceeds the cap for large $t$. This is a limit of the sufficient estimate. It gives no lower bound against redesign or cheaper schedules.

## Replication and scope

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/verify.py` from the repository root with the pinned Git object and local Lean libraries available.

- [Independent controls](controls.py) evaluated seven small circuits on 71,328 raw rows, constructing the threshold table by positive sorting. They cover singleton and partial ranks, padding, adjacent negations and a shared producer with $`5\binom{9}{4}=630`$ gates feeding later cuts. All eight output triples occurred. For the 16-bit test, 38,480 rows had an incorrect temporary producer later in a scan. The fold still gave exact final outputs. Separate checks paired endpoints across every carry length through 36 bits in 5,182 scalar rows and enumerated the readout truth table. Some tests deliberately use more NOTs than the host allowance to exercise deeper settling. These circuit tests use sample local functions. They do not test the graph construction.
- [Code.lean](Code.lean) verifies truncation loss, strict increase and the carry inequality for the actual score. Lean 4.19.0 with Mathlib `c44e0c8ee`, trust zero and warnings as errors reported `propext` alone for strict increase, plus `Quot.sound` for the other two.
- [The runner](verify.py) also replays the pinned `replay.py` (11,221 packed cases and 38,344 scalar cases) and `Interval.lean` (five lemmas on the interval step, scaled error, recovery, comparison and copy window). Those proofs use `propext` and `Quot.sound`, with `Classical.choice` additionally in `narrow`, `recover` and `copied`. The general circuit induction, gate ledger and asymptotic application are hand proofs.

## Comparison

The [earlier reduction](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md#uniform-price-of-the-reduction) used the [two-circuit comparison](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) with $`h+1`$ NOTs and a worst-case replay cost linear in $h$. The change here is the short interval of rounds before each layer settles, using direct positive access to unary rank thresholds. Supplying the positive network or solving the remaining promise is a separate question.

[Fischer, April 1996 revision, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) gives Markov's system inversion count. [Theorem 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) gives a size bound allowing $`\lceil\log_2(P+1)\rceil`$ NOTs, which may exceed $`h+3`$. [Amireddy, Jayasurya and Sarma, v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) controls monotone decision tree height. The shared gate count needs its own argument.

I searched the program and historical indexes lexically and semantically for replay, sharing and inversion complexity, and checked the academic index for both citation directions under `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `2301.00136` and `10.1007/978-3-030-58150-3_23`. The latter pair returned the same citations. S2AG CS v2 is dated 10 November 2026 with citing years from 2020, Crossref to arXiv July 2026, and arXiv metadata through 25 December. The local index warned of staleness. The graph did not resolve [Beals, Nishino and Tanaka](https://doi.org/10.1137/S0097539794275136), whose abstract covers inversion of raw inputs. I used the Yale revision for the Markov comparison and did not reconcile every publication version. Priority is open.
