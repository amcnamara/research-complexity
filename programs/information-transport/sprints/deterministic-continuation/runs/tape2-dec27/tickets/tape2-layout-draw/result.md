# How many extra bits protect a late rejection?

**LAYOUT · candidate for [reuse](../../../../../../OBLIGATIONS.md).** Exactly $H$ extra fair bits suffice for the requested exponential tail. At each planted seed the law is uniform on $2^H$ distinct genuine negatives with **one set of active chunks and one weight profile**. For each fixed included machine of index $i$, any rule designating one actual point per comparison word can catch fewer than $4096i$ entries in a quick eligible rejection, even knowing the seed and the entire list. This gives

```math
\Pr\!\left[\text{eligible rejection with fewer than }
  \frac{ZQ}{2^{24}i}\text{ remaining moves}\ \middle|\ \text{seed}\right]
\le 4096i\,2^{-H}\le 2^{-H/2}.
```

This is a per-rule probability over the extra bits on **every seed**. After seeing the draw one could instead single out the realized word. A prescribed error $`2^{-\delta H}`$ requires at least $`\delta H`$ bits on this recoverable family, even with no literal pins.

## Law, costs and scope

Use [the sprint model](../../../../SPRINT.md#target-and-failure-tests) and [the exact field source](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#marginal-and-protected-work) with fixed rational $`0\lt\mu\lt1/8`$. Logs are binary. For large $n$ put

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\quad t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

Use the [paired list](pairs.md) as the final law. The [simpler construction](base.md) already proves the requested case. The paired version chooses a smaller **fixed** loss in the same inherited pool to accommodate pins. The original $Q^2$ fair bits have their exact law, with no discarded seed. Each selected NO differs from the planted YES on at most $33Z$ suffix bits. This uses binary AND and OR and unary NOT, free primary inputs, output choice and fan-out, and works with free or unit-price constants.

Fix the law before the individual deterministic full-domain exact decider. Use the inherited enumeration, including each fixed machine eventually. Index $i\le n$ allows at most $2^i$ states and as many work symbols. The work tape starts blank, is two-way and has one local head. Input follows increasing binary addresses with pauses and a permanent marker. There is no supplied length, clock, advice, feedback or reset. All work through halt is charged. The existence proof supplies no efficient list generator.

* On the complement of one original seed event of mass $`2^{-\Omega_\mu(H)}`$, for **every** additional draw, **each** execution costs $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ unit work displacements from the common configuration immediately after the zero half. This follows by taking only survivors of [the simultaneous movement construction](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/law.md#remove-words-by-absolute-counts).
* For the later test, let the rule know the machine, law, list and seed before drawing the $H$ bits. The rule can be nonuniform and depend on the actual comparison input. Take one configuration on each required execution at or after marker arrival. Use a single ordered literal strip of length $Q$ per active mask row, with reversal and arbitrary position-dependent tags allowed. Throughout the **entire** weight profile the configuration must realize the target's state, relative layout, codes applied to the comparison bits and the same initial exterior symbols wherever scanned by the target. There are no pins or product restrictions in this case. The test includes all eligible interpretations sharing the one point per comparison word.
* Outside that same failure set, each eligible rejection crosses at least $Z/1024$ distinct physical edges at least $`Q/(2^{30}i)`$ times apiece after the chosen point. This property can be tested without any total move cap. Expensive earlier reads are allowed.

Preparation, reading through arrival, later preparation to the chosen point and the final continuation are disjoint segments on a given execution. The lower bound from the zero half can include later crossings. Use the larger overlapping charge and add only disjoint work. A fast last comparison can follow very expensive computation. The counts concern moves and hence time. They imply no corresponding number of edits. A guessed path need not realize a common comparison configuration or be forced to follow the reconstructed rejecting path.

## Proof and limits

1. [Reduce arbitrary rules to finite tests](tables.md). Among all failures of one rule take the two runs scanning farthest left and right. Their strip descriptions cover every relevant site. Store just the code pairs in logical order. Each table covers many possible exterior strings, placements and preparatory histories. A short visit record at a suitable shift permits independent block replacements on the actual rejecting continuation. [Product synthesis](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md) bounds the size of every such product because a large one would contain a YES. Sampling against all tables retains only a constant number of hits for fixed machine and copy cap.
2. [Pair opposite literals across row halves](pairs.md#match-opposite-bits-across-the-halves). Either half determines the orientation word. Splicing halves of two members bounds the square of the intersection with each product, paying explicitly for blocks that cross halves. Choose one survivor per pattern on $H$ literal label bits, simultaneously controlling all tests.
3. [Allow pins and multiple actual points](menus.md). An auxiliary comparison word meets $p$ pins with probability at least $`2^{-p}`$. Disagreements involving disjoint pair variables expose incompatible descriptions. For each menu point the remaining descriptions can share two padded arrays per extreme strip, with the exceptions paid in each record. Replay still works off the paired cube.
4. [Test the price on a real schedule](prices.md). A fixed machine does the expensive preprocessing and visits all comparison targets, matching last when possible. The external rule only identifies points already reached.

For a cap of $`1\le a\le\lfloor Q/n^2\rfloor`$ ordered copies per row, a menu of at most $h$ actual points per word and up to $`0\le p\le H`$ pins, the upper probability is $`\min(1,16384ia\,h\,2^{p-H})`$. In the heavy-edge test divide the crossing threshold by $a$. Each target is counted once. The schedule attains at least $`\min(1,h\,2^{p-H})`$ on this list. With $d$ fair bits every law on at most $`\lceil33Z/Q\rceil`$ active rows per word needs $`d\ge\delta H+\log h`$ for the menu-only error $`2^{-\delta H}`$. [The further necessity for pins](prices.md#necessity-for-other-laws) adds $p$ bits in the indicated projection range. We have no matching lower bound for every law throughout the larger pin range.

**First missing implication.** A general machine can avoid this ordered representation or carry a [precomputed nonlocal bit](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md#one-unconstrained-bit-can-defeat-the-assertion). The rule here receives no separate choices of cut for different aliases of the very same comparison word. [Fresh indices for permutations](prices.md#sharpness-for-the-paired-list) alone could reveal the draw. The next decision is whether a low-cost read can prepare a summary escaping the pin bound on this list, including the cost of choosing that summary. Since $`ZQ=o(B)`$, the present result localizes work and gives no larger unconditional time exponent. It makes no assertion about the old deterministic tie break.

## Verification and prior work

[Checks and source comparisons](checks.md) give the reproducible commands, comparison with earlier sampling and shattering results, and the coverage of the eight new Lean lemmas. The tape interpretation, asymptotic counts and end-to-end existence theorem remain hand arguments awaiting independent review. Priority is open.
