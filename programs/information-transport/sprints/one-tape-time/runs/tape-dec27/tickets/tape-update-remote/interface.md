# A finite description with a writable center

**UPDATE · candidate hand proof.** Fix a local table $M$ with finite control and fixed alphabet of size $`G\ge2`$. One work head on the integer line starts at zero after translation. On each step the table sees the state, scanned work symbol and held input letter. It can use a fresh independent fair coin, change that symbol, move at most one site and consume at most one bit of the separate one-way input. The marker is permanent. There is no clock, coordinate or reset. There is one answer at halt. A common preparation specifies the tape and state before any input letter. Fix a single preparation for now.

Allow unlimited changes in the $`H=2R+1`$ central cells. Outside them allow changes at at most $e$ different sites. A restoration leaves the site counted. Kill an overrun even on an answering step. Let $`f(w)`$ be the mass of finite accepting paths within budget, for every word $w$ of length $n$.

## Description lemma

Take $`0\le e\le n`$, $n$ sufficiently large, and binary logarithms. Define

```math
L=\left\lceil\sqrt{n\log(n+2)}\right\rceil,\qquad
F=(e+1)\log(2+n/(e+1))+L.
```

There is a finite substochastic machine whose acceptance probability times a fixed power $`2^A`$ approximates $f$ to within $`1/(2n)`$ simultaneously on all words. Here $`A=O_M(n)`$ is fixed by the bounds alone. Its description has these properties.

1. Store the initial $H$ central symbols once. Besides them, the discrete data cost $`2^{O_M(F)}`$ bits and there are at most $`2^{O_M(F)}`$ real parameters in the unit interval. No exterior coordinates or distances are stored.
2. On each word, the number of states is at most $`G^H (H+1) 2^{O_M(F)}`$. All nonfailure edge weights are nonnegative constant or parameter terms, allowing sums. Thus after specifying the zero pattern the support is fixed. Missing mass is failure.
3. If every finite accepting history of positive mass within budget uses at most $T$ work moves, each positive finite acceptance of this machine uses at most $`T+O(n)`$ transitions at which parameter entries are consulted. This does not bound the number of steps on a central site.

The description serves to count vectors of probabilities. It supplies no extra operation to the actual head. The proof extends the [ordered interval](../tape-update-choice/intervals.md) and [density](../tape-update-choice/density.md) arguments at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c`. The [supervisor note](../../reports/2026-12-27-103044-scratch.md) at `7de3d5f2065acb5a4237dc783a288c0a4375c63e` separates exact silent returns from conditional responses for an unchanged exterior. Here the exterior can also keep, rewrite and restore symbols. We have to describe the **new positions** on which all subsequent interactions can depend.

## Live sites and first events

Trim the line to a finite interval containing the center. Kill on leaving it. This loses at most $`n^{-2}`$ acceptance on each word for some common interval, since each finite acceptance stays in a finite region and the set of words is finite. No bound on that interval's size is used.

Call the central interval and the set $U$ of previously changed exterior sites live. Keep the current assignment on them. Execute all local steps on live sites exactly, including every coin, consumption and rewrite. A gap is a nonempty component of the remaining line. It still has its initial symbols. When an exterior cell first changes, it remains live forever, even when restored. Call this a split, allowing an empty child on either side.

Stop a gap visit upon reaching a live site, **before** using its symbol. Put a bit consumption or first change at the scanned site, with any work move pending as a compulsory instruction. Take the answer after accounting for any simultaneous change. Thus on a split we can start the next live computation at the new cell. If an answering action ends computation, no subsequent move is needed. This convention preserves the positive finite histories relevant here.

Specify entry into a gap by its side and arriving control with the held letter, including the marker. The first event within the gap is a consumption, change or answer. An attempted advance on the marker consumes nothing. The exact entry row gives

* each possible return to a live endpoint and control before an event, and
* the total probability of reaching a first event before return.

A path escaping the trimmed interval or stalling forever contributes nothing. An immediate reject may also be sent to failure. We can include both answers as events. Use the second alternative, called **productive entry**, only at positive mass. Its conditional first-event law is independent of the unread letters beyond the held letter and of every live symbol. This follows by summing finite first-event histories inside the untouched gap. No success probability is rounded or charged per silent attempt. A very small entry probability can matter after very many excursions. A change on an old exterior site can affect all future departure decisions, which are executed on the live configuration.

## Cutting a productive trip into pieces

Begin the first piece with the conditional first event, retaining its position and outcome. Continue within that gap until a return, change, answer, failure or the $L$-th consumption of this piece. A simultaneous change takes priority, then an answer. If the $L$-th consumption has neither, **pause** the description at the scanned site, with the work move pending. Start another piece there. A pending move onto a live cell can give an immediate return. The pauses are only for analysis.

In a piece, the only reports requiring the identity of an interior position are

* a split after $`h\lt L`$ earlier consumptions in the piece, excluding any simultaneous one, and
* a pause, for which set $`h=L`$.

Other outcomes need at most the return endpoint, control, consumption count and answer. All these response probabilities depend on at most the next $L$ letters padded by the permanent marker. In particular reaching the pause does not inspect the letter following the last consumed bit.

Let

```math
t=\lfloor n/L\rfloor,\qquad B=e+t,\qquad N=n+e+1+t .
```

On a retained path there are at most $t$ pauses, at most $B$ position reports, and at most $N$ pieces. Indeed each productive entry uses at least one consumption, a new exterior change or a terminal event, and each pause creates at most one more piece. Overruns and lost mass can be sent to failure without a report. These counts hold even when the number of silent returns is unbounded.

## Sampling a position in a piece

For a fixed gap, start specification and report kind with count $h$, let $`P_w(y,\xi)`$ be the piece's subprobability of this report at $y$ with finite ending data $`\xi`$, on the current unread word $w$. Write $`R_w(y)=\sum_\xi P_w(y,\xi)`$. No conditioning on the report itself is allowed. The start is either a productive entry as above or a fixed paused position with pending control and current letter.

By the [common sampling law](../tape-update-choice/density.md#one-distribution-covering-every-accuracy-scale), there is a probability $`\pi`$ depending on this physical gap, start and report specification but independent of the remaining word. It covers all report supports. For some constant $`C_M`$ and all integers $`j\ge0`$,

```math
R_w\{y:a_w(y)\gt C_M(\log(h+2)+j)\}\le 2^{-j},\qquad
a_w(y)=\left\lceil\log\max\{1,R_w(y)/\pi(y)\}\right\rceil .
\qquad (1)
```

Only positive report atoms need a charge. To check the hypotheses, kill the event kernels on contact with either live endpoint. A jump runs to the next consumption, first change or answer, recording its scanned position before the pending work move. The first crossing of any intervening cut before this event has one of a fixed number of arrival labels. Condition on that crossing. Its ensuing first-event law gives exact mass on the far side and a contribution to the original law everywhere, including returns to the near side. The held letter stays fixed until the event. Thus the [crossing property](../tape-update-choice/intervals.md#statement) holds for the killed kernels. A forced pending move is allowed in the starting label. The first conditional event for a productive entry is a fixed starting distribution with auxiliary outcomes. A resumed piece starts at a point. From either start at most $`h+1`$ jumps are needed for this report. Decline to report on every incompatible outcome. Adjusting the constant for the extra jump gives (1). In particular no factor for the number of possible assignments of the core occurs in (1).

## Limiting total sampling weight

On a report charge

```math
b=1+3\lceil\log(h+2)\rceil+a_w(y).
```

All other outcomes cost zero. The charge depends only on this piece's prefix, since the subprobability used for it is that of the report. There is a fixed integer $`K=O_M(F)`$ such that discarding paths with total charge above $K$ costs at most $`n^{-2}`$ probability on each word.

To see this, for a report let $Z$ be the least nonnegative integer with $`b\le C'_M(\log(h+2)+Z)`$, and set $`Z=0`$ otherwise. At every piece start, (1) at scale $`j+3\lceil\log(h+2)\rceil`$ gives

```math
\Pr[Z\gt j\mid\text{history}]\le
\sum_{h=0}^L 2^{-j}(h+2)^{-3}\le 2^{-j}.
```

There is only one report kind at each $h$. Increase $`C'_M`$ to absorb the deterministic terms. The conditional mean of $`2^{Z/2}`$ is at most $`1+\sum_{j\ge1}2^{j/2+1-j}\lt 6`$. Pad out to $N$ piece indices with zero on termination or no further piece. One can expose the intervening live and silent work first, conditioning at a productive entry before its conditional outcome is drawn.

At most $B$ indices have nonzero $Z$. For each fixed set of $B$ indices, iterated conditioning bounds the exponential moment of their sum by $`6^B`$. Union over the sets and Markov's inequality show that except with probability $`n^{-2}`$,

```math
\sum Z\le 2\left(\log\binom NB + B\log 6 +2\log n\right).
```

The $h$ values on reports sum to at most $n$. Concavity with zero padding bounds the sum of their logarithmic terms by $`B\log(2+n/B)`$. Both this and $`\log\binom NB`$ are $`O(F)`$, since $`t\log(n+2)=O(L)`$ and $`N=n+B+1`$. This proves the cap. It pays only for a sparse set of reported positions, even if every input bit begins a new trip.

## Fixed samples for splits and numbered pauses

Use independent draws for the following keys. A key consists of the physical gap, the start specification above and $h$. The case $`h=L`$ also includes the **ordinal of this pause among all pauses** on the path, starting at one. Sample one site $Y$ from the corresponding $`\pi`$ for every key, before evaluating any word. The trimmed instance has only finitely many keys. Only the reachable part of the resulting table will be represented.

For a report replace its transition weight by

```math
{\bf1}_{Y=y}\, P_w(y,\xi)/\pi(y).
\qquad (2)
```

Use the same charge cap on paths. Keep every nonreport weight unchanged, including returns. In particular, a response that returns without splitting does not obtain its probability by subtracting the sampled split weight. Keep every live operation and the exact entry rows. The score is the sum over retained finite acceptances of products of the resulting weights.

**Mean.** Expand along a fixed original path first, with all its positions, ending data and pause numbers specified. In this expansion a split key cannot occur twice. Splitting permanently destroys its open gap, even after restoring the cell. A pause need not change anything. Two pauses still use different keys by ordinal, and no pause shares a key with a split. Drawing a position at a resume start reached by a previous sample causes no dependence in this calculation. On the fixed path that start is already specified. The product of the independent indicator factors divided by the proposal probabilities has mean one. This recovers the trimmed, charge-capped acceptance when summing over paths by nonnegativity. Arbitrary reuse of the same sample across different histories is allowed.

**Range.** Discount each report by $`2^{-b}`$ for analysis. In a row, for one $h$, the sum of these discounted weights over the selected destination and ending data is at most $`(h+2)^{-3}/2`$ by (2) and the charge. Thus the report part has mass at most one, and so does the unchanged nonreport part. For each specified subset of the $N$ piece indices requiring reports, keep only reports at those indices and only nonreports elsewhere. Each such process is substochastic, including the unchanged entry and live rows. Acceptance earlier than the last required index may be discarded. Undoing the discounts, the score for **any** draw and word is therefore at most

```math
V=2^K\sum_{i=0}^B \binom Ni=2^{O_M(F)} .
```

Use $`S=\lceil 8n^2 V^2 \ln(4\cdot 2^n)\rceil`$ independent tables and average their scores. By the [bounded-variable estimate](../tape-update-choice/sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones), applied after division by $V$, some list approximates all $`2^n`$ expectations within $`1/(4n)`$. With trimming and charge loss this gives error at most $`1/(2n)`$ for large $n$. The list length is $`2^{O_M(F)}`$.

## Counting the reachable part

Fix one full sample table and the underlying preparation. We count possible exterior sets $U$ across **all** inputs and paths with these samples. A split history gives an ordered binary tree for each of the two exterior rays. In each gap the first split is its root, and subsequent splits lie in the resulting left and right gaps. The pair of shapes costs $`O(e+1)`$ bits, by preorder with nulls. Record the following data at each split.

* Give the side and arriving label of the productive trip that ends in this split. Give $h$ for the final piece. The sum of these $h$ values is at most $n$. Integer codes of length $`O(1+\log(h+2))`$ and concavity cost $`O(F)`$ bits in all.
* If there were pauses within that trip, give their ordered list of global ordinals and the label at each resumption, including pending move and held letter. The list lengths can be terminated by flags. With at most $t$ such pauses in all these lists combined, the additional cost is $`O_M(e+1+t\log(n+2))=O_M(F)`$.

Given its physical gap, a node's data first recover the successive sampled pause sites and then the sampled split position. Each key is determined before retrieving its site. The children now have known gaps. A previous unsuccessful trip in the same gap may have used earlier pause numbers. Its sites are unnecessary because the ordinals used here are specified explicitly. Sites in other gaps, the assignment of symbols on live cells, and the order of splits in disjoint gaps are unnecessary for this recovery. Hence there are only $`2^{O_M(F)}`$ possible sets. The same argument works for intermediate sets. To name a paused position in a still open gap, include that gap's rank among the current gaps and the data of one partial trip. This costs at most another $`O_M(F)`$ bits. A pause at the very end of a word can use the marker on resumption.

This is a counting argument for fixed samples. To encode the machine, number the reachable exterior sets and possible paused starts instead of giving their physical coordinates. For each set list its exterior sites in order and its adjacencies, empty gaps and trimmed edges relative to the two ends of the center. Store which gap or adjacent site is reached in either direction at a live boundary. A split transition gives the new set number, insertion rank and updated symbol. Thus the old assignment is transported by inserting one symbol in the list. A return gives the appropriate live endpoint and state. Neither operation copies the central assignment into a table index.

For each numbered exterior situation give the entry rows and the piece rows for the next at most $L$ letters, including shorter suffixes padded by the marker. The entry rows themselves need only the held letter. A piece row can list all possible responses after sampling. For each $h$ there is just one possible sampled report position with finitely many action types. Nonreports need only terminal data or endpoint, control and consumption count. Store the successor indices, consumed counts, pending instructions, charges up to $K$ and real weights. Ignore outcomes that exceed the budgets. Finite indices can also track the number of pieces and pauses. Hence the table size including names and weights is bounded by $`2^{L+O_M(F)}=2^{O_M(F)}`$, counting each real as one parameter. Taking the list of $S$ tables preserves this bound.

The current $H$ central symbols and at most $e$ old exterior symbols remain ordinary machine state, as does the head when at a live position. A fixed rule handles any number of rewrites on those cells. At the center, interior movement uses the actual consecutive indices, and only the two endpoints need the exterior tables. Thus the description needs the initial central word once, regardless of how many central assignments can arise or how many sampled tables are used. For a fixed input the current offset suffices to read any required prefix in the decoder. This is a mathematical evaluator, not an online simulation with the original head. Its state count is at most $`G^H (H+1)2^{O_M(F)}`$.

## An ordinary probability for the weighted score

Select the table uniformly at the start. Keep live and entry rows unchanged. In each piece row discount reports as before and multiply **all** entries by $`1/2`$. The resulting row has sum at most one. Use these discounted entries as the actual parameters, so they lie in the unit interval even when an individual ratio in (2) is large. If an acceptance has used $j$ pieces and total charge $k$, retain it with the further fixed probability

```math
2^{j+k-N-K}.
```

The counts are tracked in the state. Thus $`A=N+K`$ works in the lemma. The transition graph uses only discrete information and which parameters are positive. Charge truncation on a row is by its stored labels, without renormalizing surviving entries.

Every positive finite acceptance lifts to a positive original finite acceptance. In each gap a positive entry or outcome probability has a witnessing finite local history. The actual sampled position and action are in the support, the live symbols are unchanged while away, and the next state is the real successor. Concatenating these histories is legitimate because the samples fixed positions, while each new physical transition uses independent coins. The work-head move into each gap is charged once in the witness. A return followed by a fresh departure requires another move. There are at most $T$ such entries under the move hypothesis, and at most $N$ piece responses. Examining a parameter row is one step of the evaluator even when its physical witness is very long. This proves the last property and completes the description lemma.
