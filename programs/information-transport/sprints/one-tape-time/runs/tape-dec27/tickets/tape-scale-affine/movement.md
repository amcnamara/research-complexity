# Movement under adaptive affine tests

**Candidate for [scale](../../../../../../OBLIGATIONS.md).** For each integer $`j\ge1`$ take the powers and **single YES law** in [law.md](law.md). Let $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, $`M=2^{\lfloor\alpha n\rfloor}`$, $`s=\lfloor M^\nu\rfloor`$, $`\sigma=1/(2j+2)`$, $`\mu=1-\sigma/2`$, $`\alpha=(j+2)\sigma`$, $`\nu=1/(j+2)`$. Fix any exact machine in the model below. At each length fix a menu of at most $`2^{sn}`$ tests before drawing the donor. Each test specifies its own $`h=8sn`$ positions of a query and any full-row-rank affine function of the entire last quarter giving those bits. The other positions are unrestricted.

Let $`D`$ be actual unit work-head moves after the three-quarter cut, through halt. For some $`c\gt0`$, uniformly over these menus at all sufficiently large lengths,

```math
\Pr[\text{every submitted call matches some test and }D\lt cNS]
\le 2^{-\Omega(sn)} . \qquad (5)
```

In fact the conclusion allows a sufficiently small constant times $`S/s`$ arbitrary length-$`M`$ exceptions per counted path. Only the paths counted in the probability need meet the hypothesis. Each call may choose a different test after seeing all the data and history. **There is no bound on the number of matching calls.** No common positions, group structure, agreement on other inputs or physical implementation of the test maps is assumed.

The source is $`A=Y_n(S)`$ on every raw table, with one delayed decision. Use [the sequential oracle model](../tape-scale-queries/queries.md) at `69e938735126c4e58ee2eac0151020e14805ebc2`. The deterministic finite control reads the current work and input symbols, writes its old work cell, moves at most one work cell and pauses or advances the one-way raw input. The input has a permanent marker. There is one initially blank two-way work tape over a fixed finite alphabet. The invisible buffer allows an append of one bit, a submission with erasure for one membership bit, or neither. No readback, free length, time signal or reset is available. Each submitted length here is $`M`$ and the positive set is $`B=Y_a(s)`$ with $`a=\log M`$. The machine may use replies with either polarity.

Counting all rounds $`R`$ and all elapsed steps $`T`$, one has $`T\ge\max(D,R(M+1))`$. Even granting the [proposed conditional price](../tape-scale-queries/scale.md#test-of-the-simulator-degree),

```math
G_j=T+R M\max(2,a,s)^j\ge D,\qquad
NS=\Theta(N^{1+\mu})=\Theta(N^{2\mu+\sigma/2}) .
```

Thus the mass requested at $`G_j\le N^{2\mu-\epsilon}`$ vanishes for every fixed $`\epsilon\gt0`$. Even a fixed constant times $`N^{2\mu}`$ works. The movement conclusion uses no free composition of two work heads, or lower bound on a hypothetical subroutine.

## First check by individual certificates

By (4) of [the law lemma](law.md), outside mass $`2^{-6sn}`$ all matched calls have negative certificates of size $`h`$ on the same path. The earlier [negative-certificate argument](../tape-scale-queries/polarity.md#another-price-for-unrestricted-negative-calls) puts the marked positions and values only in the packets that wrote them. Common positions before the cut are fixed already. A pending call can be submitted at any time, including after the input marker. The post-cut positions cost $`O(n)`$ bits each to name and fix, besides $`O(n)`$ per visit. Thus for matched calls alone the extra cost is $`O(Rhn)`$.

Since $`\alpha+j\sigma=1`$, the proposed extra price per call is $`\Theta(N)`$. The specified bill bounds $`R`$ by $`O(N^{1-\sigma-\epsilon})`$, giving $`Rhn=O(N^{1-\epsilon}n^2)=o(N)`$. The earlier proof then forces $`\Omega(NS)`$ moves outside a further $`2^{-\Omega(Sn)}`$ mass. The marginal argument uses the unconditioned law as detailed below. This suffices for the question about a fixed exponent saving. To remove the count hypothesis altogether we use a stronger exclusion and **replace only one class of packets at a time**.

## Patterns made from several positives

The following constants are chosen after the degree.

```math
k=2/\sigma+1=4j+5,\qquad
1/k\lt\eta\lt\sigma/2,\qquad m=\lceil N^\eta\rceil .
```

First consider the given full rank. Put $`r=h`$ and choose $`\gamma=1/256`$. Below, one can instead take a fixed independent set of $`r=\Theta(sn)`$ of the tested rows of each map. Always order their corresponding query positions by **physical position in the word**, reordering the affine forms in the same way. Permit at most $`e`$ bit errors in the full test, initially $`e=0`$. A matched call is one meeting this condition.

On the selected $`r`$ positions, consider strings formed by choosing $`k+1`$ words in $`B`$ with repetition. At each position take the bit of one of those words at that exact position. The choice of word index along the positions may have at most $`s+1`$ runs, where a run is an interval of constant index. Put $`V(r,u)=\sum_{i=0}^{\min(r,u)}\binom ri`$. For one test there are at most

```math
|B|^{k+1} (k+1)^{s+1} V(r-1,s)
```

such strings. The last two factors have log $`O_j(s\log n)=o(sn)`$, since $`r\le8sn`$. Include all words at Hamming distance at most $`e+\lceil\gamma r\rceil`$ from this list. By (3) of [law.md](law.md), for a menu of size $`H`$ the probability that **any** selected affine value is in its corresponding enlarged list is at most

```math
H\,|B|^{k+1}(k+1)^{s+1} V(r-1,s)
\,V(r,e+\lceil\gamma r\rceil)\,(2^{-r}+2^{-h-2}) . \qquad (6)
```

All lists are fixed before sampling. This union includes all choices of runs that the machine might induce. For the given parameters the log of (6), divided by $`sn`$, is at most

```math
1+(k+1)\sigma+8 H_2(1/256)-8+o(1)\lt -4
```

eventually. Here $`H_2`$ denotes binary entropy and $`(k+1)\sigma=2+2\sigma\le5/2`$. We will only use a bound $`2^{-\Omega(sn)}`$. Call a seed avoiding this union good. On a good seed every matched word, even with the allowed errors, differs on more than $`\gamma r`$ selected bits from every such string. In particular every matched reply is NO.

## A finite grouping lemma

Suppose $`Q`$ queries each have $`r`$ slots assigned to owners in a common finite set. There is no limit on repetition or interleaving. Use $`d=\lceil\gamma r/2\rceil`$. If

```math
Q r^{k+1}\lt m^k d^{k+1}, \qquad (7)
```

the owners can be colored with $`m`$ colors so that, for each query and color, deleting at most $`k`$ owners of that color leaves fewer than $`d`$ slots of the color. The owners to delete may vary by query and color. The coloring is common.

**Counting proof.** Suppose every coloring fails. For each coloring fix a failing query and color. Sequentially choose $`k+1`$ slots of this color, discarding all slots of each chosen owner before the next choice. Even after $`k`$ deletions at least $`d`$ slots remain. Use a fixed order at each step and only the first $`d`$ choices. The sequence therefore encodes $`k+1`$ indices in $`[d]`$. Overwrite the colors of the $`k+1`$ distinct owners by arbitrary new colors. From the query, old color, sequence of slots and modified coloring one recovers all overwritten data and the original coloring. The original coloring then determines the choices indexed by the slots. With $`P`$ owners this injection requires

```math
m^P d^{k+1} m^{k+1}\le Q m r^{k+1}m^P,
```

contradicting (7). [Grouping.lean](Grouping.lean) proves this statement, including the sequential selection with repeated owners.

## Local records on a fast reference

Consider good seeds satisfying the path condition with $`D\lt cNS`$ for $`c\le1`$. Drain any unread input silently with stationary work head after deciding. Cut before inspecting the first tail bit. The prefix is fixed, so determinism gives a common state, head, old tape and pending buffer at the cut. Include all later motion and stationary steps. Since $`NS=o(N^2)`$ record heads relative to the cut position within the quadratic cap.

Use the [earlier packet partition](../tape-scale-queries/queries.md#group-visits-as-in-the-single-output-proof). With $`g`$ the ceiling binary logarithm of the work alphabet size (at least two symbols), $`b,J`$ the row parameters of (2), set

```math
K_0=\lfloor J b/4\rfloor,\qquad W=\lfloor K_0/(16g)\rfloor,\qquad
d_0=\lfloor K_0/16\rfloor .
```

Choose a shift of the width-$`W`$ work slabs with at most $`D/W`$ crossings by averaging. Use the slab of the old head. In each slab's local order split just after each $`K_0`$ input consumptions there, keeping even a final piece without consumption if nonempty. A visit is a maximal consecutive interval of steps of one piece. Take whole pieces in first-visit order, closing a packet as soon as it has consumed at least $`K_0`$ bits. Keep any remainder. With $`V_*`$ visits and $`P_*`$ packets,

```math
V_*\le1+D/W+L/K_0,\qquad P_*\le1+L/K_0 .
```

Each packet consumes at most $`2K_0`$ bits. Give it its ordered visits, slab, shift, piece, entry and exit states, heads, cursors and **current input symbols**, end flags and the two adjacent copies of each successive-piece slab snapshot as in the earlier proof. Initial slab contents are common. Snapshot cost totals at most $`2gWL/K_0`$.

For the buffer use [the earlier name and count fields](../tape-scale-queries/queries.md#what-crosses-a-visit-boundary). A submitted query pending at the cut is named zero. Name each subsequent submitted query spanning a visit boundary by the ordinal of the visit writing its first bit. Only one such new name can leave the visit. Record visit ordinal, empty or pending status, name, pending bit count and reply at any submission of a query pending on entry. A never-submitted final partial word can instead be flagged as discarded at the boundaries it meets. Its contents and length are invisible and there is no later submission. All post-marker steps still count.

For each named query $`i`$ the ordered positions $`U_{ip}`$ written by packet $`p`$ are locally determined from those fields. An unchanged name gives the interval between the two counts, an incoming name that ends gives the remainder through $`M`$, and a new name on exit gives its initial interval. The common pre-cut part is fixed. Internal queries started and submitted in a visit remain the donor's own. A visit contributes to at most two named queries, so there are at most $`2V_*`$ nonempty incidences $`(i,p)`$ and at most $`2V_*`$ contributing visit intervals. Even including a query completely written before the cut there are at most $`1+2V_*`$ named queries.

### Which fragment information to store

For every matched named call choose one witnessing test on that path. The proof chooses the following flags retrospectively, like the slab shift. Only the local record uses them.

* For each nonempty incidence, flag whether the **whole** fragment on $`U_{ip}`$ occurs in $`\pi_{U_{ip}}(B)`$. If outside, the flag alone keeps the assembled query negative. For a listed fragment include a second flag indicating whether its exact rank among the listed projections is stored. This rank costs at most $`\lceil\log(|B|+1)\rceil=O(sn)`$ bits.
* A matched call with at most $`s`$ contributing visits needs no exact ranks. Here a contributing visit writes at least one post-cut bit of the call. For one with more than $`s`$ contributing visits store the rank at each listed incidence that supplies at least $`\gamma r/(2k)`$ of its selected positions. There are at most $`2k/\gamma`$ of these incidences per such call and at most $`2V_*/s`$ such calls.
* For any unmatched named query store the exact rank at **every** listed incidence. With $`E`$ unmatched calls the extra cost here is at most $`O(sn P_* E)`$. The outside flag suffices also in this case.

The record does not carry the menu index, the selected positions, a coloring, or identities of the exceptional owners in (7). The visit fields already determine which incidences need flags and which projection lists to use for ranks. Fix their order by query name. Local records are prefix-free via end flags and the fixed or determined field lengths. In particular rank flags need not be computed again from a replacement donor. With $`\ell_p`$ the record lengths there are constants $`F=O(n)`$, $`F\ge2b`$, and $`C_1`$ such that

```math
\sum_p\ell_p\le F V_*+2gWL/K_0+C_1 sn P_* E . \qquad (8)
```

Pad the basic visit fields to at least $`2b`$ per visit. The extra exact ranks for matched queries use $`O((V_*/s)(k/\gamma)sn)=O(nV_*)`$. This aggregate bound does not require a separate pointwise upper bound on any one packet record. All constants may depend on the fixed machine and parameters.

## Why one color at a time preserves the replies

For a reference path give each selected position of each matched named query to its writing packet, using a dummy owner for any pre-cut positions. Thus $`Q\le1+2V_*=O(N)`$ because $`D\le NS`$ and $`W=\Theta(Sn)`$. As $`m^k\ge N^{\eta k}`$ with $`\eta k\gt1`$, (7) holds. Color the owners accordingly. The dummy is never changed.

Fix one color. Independently for each packet of this color take another occurrence of the identical record among the counted paths, and use its entire sequence of visits in the reference order. Freeze all other packets. Consider any named query in the proposed splice.

1. A fragment flagged outside still cannot occur on a positive word. Otherwise every fragment on the reference was listed. Every stored rank forces equality with that fragment. This handles every unmatched call, also when the whole call is positive. Pending positions written before the cut always agree.
2. For a matched call with more than $`s`$ contributing visits, at most $`k`$ owners of the chosen color can be set aside with fewer than $`d`$ slots left in the color. Of those set aside, any owner changing a selected bit supplied fewer than $`\gamma r/(2k)`$ slots by the rank rule. The other owners of this color together supply at most $`d-1\lt\gamma r/2`$ slots. Thus strictly fewer than $`\gamma r`$ selected positions can change. A positive splice would contradict (6) using that single positive word.
3. For a matched call with at most $`s`$ contributing visits again set aside at most $`k`$ owners of the color as in (7). Suppose the splice is positive. Use this supposed positive word for index zero. For each real owner set aside choose one positive word extending that owner's reference fragment. Such a word exists because the fragment was listed. On its slots use the index of that extension. Use index zero everywhere else, including the pre-cut positions. This pattern has at most $`s+1`$ runs on the selected positions, because each contributing visit writes a contiguous interval of this query and dropping unselected positions cannot increase the run count. It reproduces the reference selected bits except possibly at the fewer than $`d`$ remaining slots of the changed color. Since the reference matches the affine value up to $`e`$ errors, this contradicts the good-seed exclusion (6). No agreement of the **hybrid** with any test has been assumed.

[Splice.lean](Splice.lean) proves the local implication for a matched query. In `negative` use the selected positions as vertices and successive pairs as edges. The pre-cut portion contributes at most one extra run. A positive hybrid would give an extending word for every owner by the flags, taking the hybrid itself for pre-cut or empty fragments. Use $`d=\lceil\gamma r/2\rceil`$ and per-owner mismatch allowance $`a_*=\lceil\gamma r/(2k)\rceil-1`$. Since $`d+k a_*\lt\gamma r+1`$, the integer $`e+d+k a_*`$ is at most $`e+\lceil\gamma r\rceil`$. Hence (6) implies the required separation from every allowed pattern. For few visits the number of owner changes is at most $`s`$. For many visits, under hypothetical positivity, each exceptional owner's differences number at most $`a_*`$ by its size or the stored rank.

These word comparisons are on the assembled append histories. As in [the packet replay](../tape-scale-queries/queries.md#replay-and-count), they justify every transition by induction. A visit starts with the correct state and head, and its slab follows its donor until the next visit to that piece, with snapshots matching at piece changes. It sees the tuple of consumed bits and possibly a symbol on which it paused at exit. Matching entry and exit symbols through later visits fixes that symbol up to the eventual consumption or marker. Before submission there is no feedback from the buffer. At submission the preserved membership bit agrees with the recorded donor reply. Internal queries are wholly reproduced. The argument permits different visit durations, changed numbers of internal queries, arbitrary use of the replies and one final bit. Every such splice is therefore a genuine accepting execution. Global soundness applies even when the splice is slow.

## Count on the original law

Let $`J_p`$ be the consumed positions fixed by a record, and let $`T_p`$ be the set of distinct tuples consumed there by any counted donor realizing it. For each color the different tuple choices produce distinct accepted tails by the preceding argument, so their product is at most $`|A|`$. Multiplying these **separate inequalities**, including empty classes if necessary, gives

```math
\prod_p|T_p|\le |A|^m,\qquad m\log |A|=O(N^{\eta+\mu}n)=o(L) . \qquad (9)
```

No simultaneous replacement of different colors is needed. Coloring and the exceptional owners were chosen for the reference after forming the sets $`T_p`$. Nothing was added to their local records.

A realized record is deficient when $`|T_p|2^{\ell_p+d_0}\lt 2^{|J_p|}`$. Then $`2b v_p\le\ell_p\lt |J_p|`$ for its $`v_p`$ visits. Its half-open consumption intervals meet at most

```math
|J_p|/b+2v_p\le 2|J_p|/b\le4K_0/b\le J
```

rows. For this fixed projection, **before any path or goodness conditioning**, each tuple has probability $`2^{-|J_p|}`$ by (2). Thus occurrence on the counted set has mass below $`2^{-\ell_p-d_0}`$. Prefix-freeness bounds the union of all deficient records by $`2^{-d_0}`$. This is the [earlier finite count](../tape-scale-stream/Packets.lean) with catalogue bound $`|A|^m`$ and the new charges.

Any remaining counted path yields

```math
L\le m\log |A|+F(1+D/W+L/K_0)+2gWL/K_0+
C_1 sn P_* E+(1+L/K_0)d_0 . \qquad (10)
```

The snapshot and deficiency terms sum to at most $`3L/16+o(L)`$. The other terms besides movement and exceptions are $`o(L)`$. Since $`P_*=O(N/(Sn))`$, the last two resources contribute at most $`O(D/S+N s E/S)`$. Taking sufficiently small fixed $`c,c'\gt0`$ makes (10) impossible for $`D\lt cNS`$ and $`E\le c'S/s`$. Thus the mass of such paths is at most (6) plus $`2^{-d_0}`$, proving (5) and the exception claim. This is one movement test on one law, with no union over an execution's complete sequence of adaptive choices.
