# What the chain bound charges on a unary input

**SYNTH to DECIDE · decision obligation.** There is a valid transfer to the *length of a local encoding*. The proposed transfer to *time on the supplied unary input* lacks a necessary implication. In fact [the two sentences](profile.md) can use the **same optimal-width messages, the same encoder and the same merge operation at every horizon**. Their only difference in this implementation is the final Boolean readout.

## Prediction and exposure

* DECIDE recorded its prior at 17:58:28 UTC on 27 December 2026. The [supervisor](https://github.com/amcnamara/research-complexity/blob/2d5f86bdb2e4cc77cdc70932d7bd267dc0fa90aa/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/2026-12-27-175607-startup.md) relayed it before disclosure. Count the whole length once, retain low bits and charge subsequent steps once each. The predicted control was equality of two fields after exact square inversion, with many different suffix functions and cheap direct decision. A constraint forcing every exact decision to realize costly distinct views with the same access and units would defeat this explanation.
* At the starting revision `087cb562d21a0958db388fb01b7431883abe71d1` I knew the brief, the arithmetic control and the assigned comparison. The [array task](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md) and [independent restriction review](https://github.com/amcnamara/research-complexity/blob/c2d2ded6b4ee64ce857de267f773a9394323c87e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-restriction/review.md) are retrospective sources. My 17:59:43 prediction was that local unary concatenation forces exponential length for this chain, much more under exact representation, yet the same logarithmic state scale occurs at both cuts of easy square recognition. At 18:05:14 I recorded the stronger window test before running the finite checks. I read the relay after those checks and recorded it at 18:08:43 before sending the comparison through the supervisor. This work is a synthesis, with no independent review credit.
* [DECIDE's subsequent control](https://github.com/amcnamara/research-complexity/blob/f04dd73fa751b0a413e846b295e612307b4f5af9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/controls.md) also separates high and low fields of the actual binary size. The present cut allows arbitrary nonnegative unary block lengths with bounded sum. The difference matters for the composition law.

## The strongest common computation in the comparison

For the two spectra of [the construction](profile.md), fix $M$ and use its notation $d,k,g,h,L,r$. Declare a horizon near a possible change whenever one of $`k-3,k-1,k+1`$ is a positive odd integer in any allowed interval (3). This uses **no payload answers**. At each horizon choose a single number of states $J$ and a single return index $i$ for both predicates.

| Case | $J$ | $i$ | Reason |
|---|---|---|---|
| Before root six | Baseline $K$ | Any baseline return | Identical finite table |
| Near a possible change | $M+1$ | $M$ | Count exactly through $M$. By (5) this still uses the minimum bits for both |
| Else, $r\lt g$ | $L+1-h$ | $J-g$ | Shift the last repeated one and its surrounding zeros back by $g$ |
| Else, $r\ge g$ | $L+2$ | $J-1$ | Shift the terminal zeros back one position |

The first case takes precedence. In the third row $`J-g=d(k-4)^2+1`$. The last row also covers the empty suffix if applicable. The table uses the minimum **fixed bit width**. It need not use the fewest labels. For each $M$ the whole construction is the same for **all** allowed subsets of odd roots, whether computable or not.

Send $x$ for $x\lt J$, otherwise send $`i+((x-i)\bmod(J-i))`$. Apply this same operation to the sum of any two child labels. Equation (2) gives the shared associative operation. The root applies $f$ to the final label. The free-map comparison allows an arbitrary table lookup at no charge. Testing eligibility of a candidate odd root uses its leading power of two. Computing $J,i$ and any one transition on binary inputs takes time polynomial in $`\log(M+2)`$ by elementary integer arithmetic. The small initial table costs a fixed constant. These costs are uniform for fixed $d$.

There is also a paid reading of this comparison. A deterministic procedure computing the final bit on all reachable labels in time polynomial in unary $M$ would decide the spectrum by choosing $M=n$ **after** counting the supplied word and feeding its label to that procedure. Conversely a unary decider can form the unary word of the final label and run on it, since the label never exceeds $M$. All construction and output costs enter those bounds. The final readout for the complete member remains equivalent to the decision obligation. Requiring a uniform merge rule of optimal bit width alone leaves precisely this work uncharged.

For general unary $f$ on all sums through $M$, the same cut lower bound applies to a separate exact second code of $b$ bits that sees the first two blocks jointly. Set the first block to zero and vary the second. It follows that $`K\le2^b`$, so (2) provides an exact chain with at most $b$ bits on **both** links. Even allowing the first separate code pointwise error cannot yield the source separation on this whole domain. Restricting the input tuples changes this argument.

## A precise encoding test from structural barriers

The finite source has a supplier $x=(S,R)$, an observer $y=(u,G,W,V)$ and a reader with index $i$. On legal triples $`i\in S\cap G`$. The answer is

```math
[W=R|_{H_{u,G}}]\,c(d_G(W))\,V_i.
```

Use the parameter $N$ of the [source proof](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md), a sufficiently large power of two. Here $c$ denotes its finite public coloring. A nine-bit separate first code errs with probability at most $1/3$ per legal triple. With both inputs the separate second code takes one bit exactly. But a serial chain of fixed message lengths $p,q$ at pointwise error at most $1/3$ satisfies the reviewed bound

```math
p\gt N/2^{16}\quad\text{or}\quad q\gt N/2^{21}. \qquad (8)
```

Public randomness is independent of the triple. Local computation, public maps and access to one's own private input are free. The first message is sent before seeing $y$, and the observer sends the second before seeing $i$. The coloring is existential. The following use of (8) inherits its assumptions.

**Test.** For every tape let the parties separately choose nonnegative lengths $`a(x),b(y),e(i)`$, suppressing tape arguments. Require the sum $z$ to be at most $Z$ on every legal triple and tape. A final public function of $z$ must reproduce the answer with the prescribed pointwise guarantee. This allows even a further public transformation of the total. It includes a direct partition of the actual inspected word when $z=n$.

Send $a$, then $a+b$, then use $i$ to add $e$ and apply the final function. Messages of $`\lceil\log_2(Z+1)\rceil`$ bits suffice on both links, defining arbitrary defaults for partial inputs without a legal completion. No error is added. Thus

```math
\lceil\log_2(Z+1)\rceil\gt N/2^{21}.
```

This bound holds however slow or fast the final unary inspector is. For the reverse direction, an arbitrary serial protocol need not be computable by adding three local lengths, since the second message can depend on the first. The next constructions give matching scales for this particular source.

**Exact encoding costs much more.** Write $`J_0=2^N`$ for the number of subset labels, $`k_0=N^2`$ for the slots and $`B=10N^3 4^N`$ for the bit length of $R$. For fixed legal supplier set $S$, disjoint diagonal tuples and balance leave $`2^{B-J_0}`$ choices of $R$. Their contributions $a$ must be pairwise distinct. If two arrays differ in one coefficient with input slot $v$, fix $`i\in S`$, $`G=\{i\}`$, $`u\ne v`$ and $V_i=1$. Take $W$ to be the restriction of the first array. The relevant unit vector is in $`H_{u,G}`$, since the hyperplane constraint uses only slot $u$. The restrictions differ. The first answer is one by the forced singleton color, the second zero, with the very same legal continuation. Therefore

```math
Z+1\ge 2^{B-J_0}. \qquad (9)
```

Zero error over public coins gives the same conclusion by fixing a tape correct on the finite domain. A tape giving success on one triple at a time does not support this step at error $1/3$.

## Matched controls with a paid central computation

One fixed predicate $H$ of a positive integer $z$ suffices for both scales. In the binary numeral use a leading one, a mode bit, a unary header of $N$ ones and a zero, then fixed fields. The observer supplies the header. Represent $i$ by a length $N$ vector with a single one. Place its bits and $V$ next. Each party contributes its own fields at public offsets and zero elsewhere. Addition causes no carries.

1. **Error $1/3$.** Append the supplier's nine bits and the observer's $512$-bit truth table. The latter gives the probe acceptance indicator times $`c(d_G(W))`$ for every possible first message. The central test returns the indicated entry times $V_i$. This implements the source probes with the same public randomness. True restrictions pass. On a false restriction the chance of passing all probes is at most $`(7/8)^9\lt1/3`$. The maximum binary length is $`\Theta(N)`$.
2. **Exact.** Append $u$ as a single one in $`k_0`$ positions, the membership vector of $G$, the observer's color bit, the supplier array $R$ and any full extension of $W$ supplied by the observer. The extension exists by extending a basis. In each output bit, the difference of arrays must vanish on the hyperplane. Equivalently its coefficient vector must be zero or the binary normal with ones at $`(u,\ell)`$ for $`\ell\ne G`$. Test these conditions and multiply by the color bit and $V_i$. This costs $`\Theta(B)`$ bits of binary length.

The input color bit is computed locally by the observer under the source rules. The test uses the bit directly. No efficient algorithm for the coloring, local preprocessing or construction of the full arrays is asserted. Invalid formats are rejected. Check total field length by binary arithmetic before iterating over any large field. On all inputs the central test costs polynomial time in the binary length, and unary scanning followed by this computation costs linear time on a multitape machine. This matches the *logarithm* of the necessary block-sum cap in both regimes, up to constants.

To obtain one fixed easy exact-balance control, take the language in [the timer construction](profile.md#two-fixed-sentences) to be this deterministic payload test on the canonical numeral of $z$. The one public map from the sum to $`n=d s^2`$ uses polynomial bit time, has $`\Theta(\log(z+2))`$ output bits and preserves the answer. On the supplied unary $n$, count once, check the square and parity, invert the fixed timer for odd roots, and run the payload test. This costs $O(n+1)$, with at most polynomial work in the length of the binary numeral after counting. Physically writing $`1^n`$ also costs linear numeric time. This last transformation is applied **after summation**. It does not show how to partition the final square additively into three local lengths. The direct cut comparison in the first section already uses the actual final sizes.

**Missing implication.** One would need a simulation turning *every* polynomial unary decider into messages violating (8) under its legal access order, or a lower bound on paid readout after exact length recovery. Local concatenation permits simply forwarding the partial length at the very scale required by (8). Extra free access to a final answer table also hides the computation under investigation. Neither route charges an unrestricted decider for separately realizing all views.

## Prior work, replay and scope

The label count $K$ in [equation (1)](profile.md#one-state-for-every-cut) is **deterministic unary automaticity**. A later terminology search found the exact longest repeated suffix formula in [Pomerance, Robson and Shallit, Lemma 2](https://cs.uwaterloo.ca/~shallit/Papers/auto2.pdf#page=4), manuscript of 30 November 1995, [TCS 180 (1997), 181–201](https://doi.org/10.1016/S0304-3975(96)00189-2). It includes the empty word and the given horizon, permits overlapping copies and counts states. This calculation is known. See also [Glaister and Shallit, section 2](https://cs.uwaterloo.ca/~shallit/Papers/auto3.pdf#page=3) on the general linear upper bound for unary languages. The related cover automaton source in the proof is the [revised WIA 1998 proceedings published in 1999](https://link.springer.com/book/10.1007/3-540-48057-9). The new comparison to test is simultaneous equality of **rounded** costs with a common computable transition law on two exact-balance spectra, and what finer precision recovers.

[Sundaresan, ITCS 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) charges total communication for chained indexing with a common-answer promise. It does not supply (8) with these inputs or its individual thresholds. [Chen, Müller and Yokoyama, v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) and [the journal version, Theorem 3.9](https://doi.org/10.1017/jsl.2024.44) identify the fixed-parameter exact blank halting endpoint. That theorem does not restrict size decisions to block protocols. The [current CHECK verdict](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md) confirms the historical universal step with the compiler assumed. Neither that verdict nor the prior compiler check reviews this modified pair.

I searched the published programs and history, pinned Mathlib declarations, public lexical and semantic collections, academic titles and primary papers under one-way chains, unary streaming, cover automata, dissimilar sequences, repeated suffixes and automaticity. The history shard warned of staleness, so the comparisons use pinned Git sources. The academic snapshot reported S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 updated through 25 December, and July 2026 Crossref links. Local S2AG incoming and outgoing counts were $`(1,0)`$ for Automaticity II, $`(6,0)`$ for the cover paper, $`(4,32)`$ for [Chained Index v2](https://arxiv.org/abs/2404.07026v2) and $`(1,28)`$ for the halting preprint and $`(0,14)`$ for its journal edition. The ITCS identifier did not resolve locally. I checked the journal or proceedings and manuscript records separately where available. Citation and correction coverage is incomplete. Priority for the comparison remains open.

**Reproduction.** Use the command in [the checks](profile.md#checks). [Window.lean](Window.lean) checks the gap identity and numerical implications for the dyadic interval, precision margin and decoding threshold under the given hypotheses. It uses only the same standard axioms as [Cuts.lean](Cuts.lean). The link from the spectrum to those gap hypotheses and the shared choice of return in each case are hand proofs. [Common transitions](common.py) checked $1863040$ width endpoints and $721920$ nonempty shifted-support comparisons on the families in the proof. [Packing](packing.py) checked $512$ small restriction examples and $3072$ menu examples, and recovered the nine-probe rank-one escape probability. It uses two positions, singleton selection, scalar entries and a parity color. It checks the operations only. It does not reproduce the large-family separation. The supervisor separately checked the endpoint inequality on $1800$ cases, without a verdict on the construction.

I also ran the pinned source `replay.py` and review `audit.py` for the restriction task, DECIDE's `controls.py` and the previous square review's `Timer.lean`. They reproduced $98304$ slot checks, $12288$ view comparisons, $314444$ raw and $98298$ decoded matrix entries, and the four timer declarations using only the standard axioms. These replays carry no additional independent review credit.

## Receiving decision

At 18:25:40 UTC, DECIDE recorded receipt of this test as a **restricted obstruction** on `l2-decide` and queued its verdict to the supervisor. Retain the pair as a control against charging optimal message widths or the shared update to arbitrary deciders. The fine estimate concerns the **minimum number of labels** at a single horizon with worst-case error. DECIDE's separate investigation of mean error in a batch of cumulative counts uses another observable and error guarantee. No conversion between these quantities is assumed.

Reopen the time implication with a necessary resource for computing the final bit that survives the easy case, or with an independent way to estimate the indicated label count at decision precision. A general uniform polynomial algorithm and a lower bound on unrestricted decision both remain open. This control alone gives no reason to renew the sprint.
