# Charging a whole installation of losing words

Here is a second extension of [the crossing bound](capacity.md). It covers **every** variable projection leaf starting below threshold, with unrestricted repetitions and fixed ones below that threshold, when the fresh leaves in the trees are true constants. It applies to much more general layouts subject to an explicit count of nodes. It also applies with positive shared gates under a score hypothesis. This test and the [weighted isolation test](charge.md) have different strengths.

Use the same model, including the arbitrary graph data, proposals, positive postprocessing and eight-gate wrapper. Write $S$ for the total tree score. Let $`S_0`$ be its value at zero and $`S_*`$ its maximum over inputs where all source words lose. The score is computed on the actual encoded data.

## A bound on the maximum losing score

Choose a maximizing input $X$ and let $`X^{-i}`$ clear word $i$. Write $`1_i`$ for an isolation with all $m$ bits of that word on. Put

```math
\Delta=\min_i\left\{S(1_i)-S_0+S_*-S(X^{-i})\right\}.
```

Assume $`r\ge D/2`$, since smaller $r$ already gives the desired bound. For any successful recovery,

```math
S_*-S_0\le D/2+2U+\Delta+1. \qquad (19)
```

Indeed vary a minimizing word $i$ from zero to an arbitrary word $y$ in both the zero installation and $`X^{-i}`$. The two targets equal $`h(y)`$ on the entire cube. The low weight is at most $`Q(S(1_i)+U)`$ and the high weight at least $`Q S(X^{-i})`$. Violation gives separation by a full $`P_0`$. The [fixed cut comparison](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#what-the-reply-permits) then gives a polynomial positive computation of $h$ on the low cube. This contradicts the [seed separation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate).

For projections choose a source of fewest occurrences. It occupies at most $`(4D-2)m/r`$ positions and each of the two differences is at most that number, since an increase in a parent score is at most the sum of the child increases. Thus $`\Delta=O(m)=o(D)`$ even with arbitrary constants. For shared circuits it suffices, for instance, that some word can affect only $`o(D)`$ physical leaf scores on these two comparisons. The actual gate costs remain charged in full.

## Which thresholds need preserving?

Choose a fixed $z$ as in [the density comparison](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#two-successive-cutoffs), small enough that a product mask on **all** $`rm`$ bits at density $z$ makes every word lose with probability $`1-o(1)`$. Fix any $`\eta\in(0,1)`$. Call a base-zero score leaf active if its threshold passes on this product mask with probability greater than $`1-\eta`$. For this argument a base-zero score is the score at the all-zero source input.

Consider a positive probe as in [the graph stages](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md#minimizing-supports-in-nested-masks), on a uniformly chosen source among any deterministic set of $`\Omega(D)`$ sources. Use the original random polynomial image $Y$ on $k$ arguments. Take $`2p\le z^{200}`$. It suffices that the nonzero word is $`S'`$ obtained by a fresh uniform affine map of any set of size at most $k$ within $`R_p\cup Y`$, selected before that map. Here $`R_p`$ is the word mask in that experiment, independent of $Y$. Then

```math
\Pr[\text{some inactive base-zero leaf passes its threshold on the probe}]=o(1). \qquad (20)
```

This uses only polynomial positive gates for each physical threshold, which follow by composing the encoding with the unary table. In fact the proof works for any $`O(D)`$ such positive tests that each pass the joint mask with probability at most $`1-\eta`$.

To prove this, restrict one test to a single word, obtaining $g$. Set $`q=\Pr[g(R_z)=1]`$. We have $`q\le 1-\eta`$. First we show that $`\Pr[g(S')=1]=o(1)`$ uniformly. Given any fixed $`\rho\gt0`$, the [bounded-set clearing argument](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/pivots.md#within-the-bounded-set) gives a deterministic set $A$ of bounded size with

```math
\Pr[g(R_{2p}\setminus A)=1]\le\rho.
```

Indeed take a junta of error $`\xi`$ at an intermediate density between $`2p`$ and $z$ by the [intermediate density lemma](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/pivots.md#an-intermediate-density). The probability the junta is zero is at least $`\eta-\xi`$. Clearing its coordinates makes the resulting test independent of the junta and a pass still forces a pass before clearing. Thus the pass probability after clearing is at most $`\xi/(\eta-\xi)`$, which can be made at most $`\rho`$. Decrease the density to $`2p`$.

By affine uniformity $`\Pr[S'\cap A\ne\varnothing]\le k|A|/m=o(1)`$. The transformed mask and image are independent with their original laws. By [the multiplicative comparison](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant), after fixing the transformed mask of density $p$, compare the image with an independent mask of density $p$ in the test with $A$ cleared. Their two masks together have density at most $`2p`$. We obtain

```math
\Pr[g(S')=1]\le 2\rho+o(1).
```

Take the limsup and then let $`\rho`$ decrease. All constants for each fixed $`\rho`$ are independent of the test, word and choice of the sparse set.

For small $q$ also use the bound $`2q^2+n^{-\omega(1)}`$ from [the two-density comparison](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant). For one inactive test write $`q_i`$ for the probabilities over the different isolated words. Positivity and independence give

```math
\eta\le\Pr[\text{joint failure}]\le\prod_i(1-q_i)
       \le\exp(-\textstyle\sum_i q_i).
```

For any fixed $`\alpha\gt0`$, summing the probe success probabilities over $`q_i\lt\alpha`$ costs at most $`2\alpha\ln(1/\eta)+o(1)`$. There are at most $`\ln(1/\eta)/\alpha`$ remaining indices and each costs $`o(1)`$. Thus the sum is $`o(1)`$ for each test uniformly. Sum over $`O(D)`$ tests and divide by the number of eligible words to get (20). There is no conditioning on a good stage, a successful clique or a particular set of deleted positions.

## Counting physical positions

At each tree node $v$ let $`b_v`$ be the base score. Compute $`a_v`$ by setting all active leaf scores to one and keeping all other leaf scores at base, then applying the same score recurrence. Let $`S_a`$ be the sum at the two roots. The joint mask misses at most $`4\eta D`$ active thresholds in expectation. The score can drop by at most the number missed, and ignoring the event of some source winning costs $`o(D)`$ in expected score. Therefore

```math
S_a\le S_*+4\eta D+o(D). \qquad (21)
```

For each node form a set $`J_v`$ of possible isolated source indices. At a leaf of base score one allow every index. At an inactive base-zero leaf allow none. At an active leaf allow $i$ if its threshold passes on $`1_i`$. At a parent allow the indices present at two or more children. Whenever the probe avoids the failures of (20), actual truth at $v$ implies membership of the selected word in $`J_v`$. Also $`J_v`$ is empty if $`a_v=0`$.

At leaves of base score one allow the [common signals of (13)](high.md#positive-information-sufficient-on-isolated-inputs). Write $t$ for their number, now allowing $`t=O(Q)`$. Always possible is the use of every variable physical position of these leaves as its own signal, with constants in the readout. Any constant leaf needs no signals.

Count additional units of $m$ positive signals by the following integers $`C_v`$. A base-high leaf costs zero further units. A low leaf costs one if $`J_v`$ is nonempty, zero otherwise. At a parent with children $u$ take

```math
C_v=\min\left(|J_v|,\sum_u C_u\right).
```

The second choice takes the union of the children's lists. The first choice takes the original $m$ input positions of each word in $`J_v`$. At a paid low leaf one can simply use the $m$ encoded physical positions. These lists are fixed before the probes. Preserving every true signal from the positive to the proposed negative preserves every true tree answer. Indeed the input-word choice preserves the entire isolated input whenever this node passes, because the selected source belongs to $`J_v`$ and other words of the positive are zero. The other choice uses monotonicity of the majority. At high leaves use (13). Duplicated signals may be shared.

Write $C$ for the sum at the roots. Count an internal node toward $`H_\eta`$ just when

```math
\sum_{u\text{ child of }v} b_u=0,\qquad
a_v\ge1,\qquad |J_v|>a_v . \qquad (22)
```

Then $`C\le S_a-S_0+H_\eta`$. To see this inductively, whenever the child base scores have positive sum, all increments add. For zero sum, a zero $`a_v`$ needs no units. If $`a_v\ge1`$ the increments add with one unit lost. When $`|J_v|\le a_v`$ the word choice absorbs this loss. Otherwise count it in $`H_\eta`$. This is an upper estimate. The recurrence for $C$ can give a smaller count.

## Capacity and examples

Include all these $`t+Cm`$ positive signals beside the graph edges in [the simultaneous transfer](capacity.md#accounting-for-the-extra-positions). The argument gives

```math
rm\le Q/4+t+Cm+o(Q). \qquad (23)
```

In detail, take zero and one cofactors in the **whole** K3 answer as in (10), leaving all sources free. A fixed fractional excess in (23) leaves a positive fraction of unmarked positions after adding the signals to the list of at most $`(1/4+o(1))Q`$ physical edges. The [original graph stages](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md#choosing-the-stage-and-the-two-probes) now suffice with the original image, since there are no row constraints. The number of positive outputs is $`O(Q)`$. The two cutoffs, label arguments, reserve cost per output and deletion bounds apply to the extra signals individually just as in (11). Use the set-pair bound on physical edges alone. The good event has probability bounded away from zero at a uniformly chosen stage, and the eligible sources number $`\Omega(D)`$ since their positions exceed $`Q/4`$ in the contradiction. By (20) we may also assume every inactive low leaf fails on that positive. Signal preservation therefore preserves the tree answers in the required direction. A passing clique also persists, contradicting the two cofactor conclusions. This proves (23).

Combining (19), (21) and (23) gives for each fixed $`\eta`$

```math
rm\le (D/2+2U+\Delta+H_\eta+4\eta D)m+Q/4+t+o(Q). \qquad (24)
```

In particular if $`\Delta=o(D)`$, $`t=o(Q)`$ and $`H_\eta=o(D)`$ for every fixed sufficiently small $`\eta`$, take the limsup and then let $`\eta`$ decrease to recover (9). All physical data may be jointly computed by polynomial positive gates under these three hypotheses.

* On projections with all fresh leaves true constants, (22) never occurs. Every variable bottom with fewer than $`s=\lceil k/2\rceil`$ fixed ones is allowed. The other bottoms may be constant or use (13). This includes, at every bottom, $`s-1`$ fixed ones and roughly half each of two unrelated words. Both can raise the threshold on isolation using just one slot. The [older exception number](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#two-quantities-for-unrestricted-encoders) can be of order $D$ even without any high variable leaf.
* A node with zero base sum can also be free of the penalty when the active child tests overlap on few sources. For example a pair of mixed children with distinct source sets intersecting in one index and a fresh zero costs at most one unit on isolation. The bound applies even to linearly many such nodes, with true fresh leaves above them.
* For the limit of the count take a pair with a fresh zero, $`s-1`$ fixed ones in each bottom and the same two sources each supplying a positive fraction of the remaining slots of each. On the joint mask both thresholds pass with probability tending to one. The parent has $`a_v=1`$ and two possible indices. The recurrence pays two units. Keeping one passing child alone would not in general preserve an AND. This example tests the count only. No successful encoding follows.

Thus literal constancy of the trees is unnecessary also for this second argument. The first unpriced case in (24) for projections is a large collection of high signals or multiple isolated sources competing at the nodes (22). Equation (6) independently handles many such competing nodes.
