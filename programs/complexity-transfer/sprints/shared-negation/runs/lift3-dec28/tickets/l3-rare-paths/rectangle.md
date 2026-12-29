# Two simultaneous windows for a hidden split

Here is a second way a large [generalized weight defect](erasure.md) can be harmless. The interaction across the split may have **linear** dimension. The two coordinates of the window consume different numbers of steps along a path. Paying the smaller of the two widths on **all** the steps would lose the desired bound.

Use the [same full model](pairs.md) and a binary space $K$ of length $m$ after the following data-only operations. Preserve the zero-change tree case first. Otherwise apply the six-position compressions and identifications in [the balanced observation](balanced.md#selecting-the-pieces-from-data). If its marked part has at most one bit of interaction and that part's two guards can be obtained by complete pair reduction as there, keep those guards and use the projection off the marked part for $K$. Otherwise use the entire current space. There is at most one external bit to query. In particular, if no such short supports exist and no pairs apply, these operations leave the original space unchanged. If there is an external bit, use each possible value separately and combine by the exact corresponding guard. We will always impose the queried value when testing local feasibility.

At a live list let $S$ be its ambiguous set. If the original opened mask is independent then
$`\dim K_S\le1`$, where the subscript denotes directions supported on the indicated positions. This is [the interface argument](erasure.md#two-schedules-and-where-to-hide-the-second). It also holds on submasks. The single-bit uncertainty is allowed even if the query itself is already answered.

Divide the remaining positions into two sets $`V_1,V_2`$ by any fixed data-only calculation within the price below. A choice using no layout is [given here](planted.md). Write $`m_i=|V_i|`$, $`d_i=\dim K_{V_i}`$, $`d=\dim K`$, $`h=P/\ell`$, $`t=\lfloor\ell/8\rfloor`$. Use these sufficient conditions on supports.

1. For each $i$, every $t$-dimensional subspace in $`K_{V_i}`$ has support larger than $`m_i-d_i-32h`$.
2. Every $t$-dimensional subspace in $K$ projecting injectively to **both** sides has support larger than $`m-d-32h`$.

The data procedure need not certify either condition. With these hypotheses one sufficient full observation has height $`O(P/\ell)`$ through **every** individually independent path at fixed data. It retains the earlier height guarantees, including the [defect estimate](erasure.md) even without these hypotheses. The joint monotone cost is $`O(P^{31/4})`$. No timing on the path or bound on its probability is assumed.

## Schedule

Let $`r_i`$ count pairs in part $i$, $`k_i=m_i-r_i`$, and put

```math
 s_i=k_i-d_i,\qquad s=k_1+k_2-d .
```

Only the increasing ranks $`r_i,r_1+r_2`$ supply actual threshold gates. The three slacks are at least $`-1`$ on the tested paths, by restricting the direction space to the singleton positions globally and on each side. Give an overflow branch to the old observation when any slack drops below $`-1`$. With total slack between $`-1`$ and $`128h`$ use individual total ranks. Obtain both signs of all lists at the exact rank by omitted-flag counts, and decide by elimination. This costs $`O(1+h)`$ events.

For larger $s$ let the total level be $`a=\lceil\log_2(P/s)\rceil`$. At that level, on each side $i$ do the following separately.

* If $`-1\le s_i\le128h`$, use singleton windows with the entire side exterior to the terminal. Its actual rank will be known.
* For larger $s_i$ group by $`a_i=\lceil\log_2(P/s_i)\rceil`$. Put $`b_i=\max(a,a_i)`$. For the side use windows of length at most $`g_i+1`$ within this group, where
```math
 g_i=\left\lfloor\frac{\ell}{32(b_i+12)}\right\rfloor,\qquad
 B_i=2^{b_i+7}g_i .
```
  Run the [split recursion](../l3-dependent-switches/windows.md#stop-at-large-unions) to $B_i$ bins on $P$ slots, with dummy singletons outside the side. These levels satisfy $`2^{b_i}=O(\ell)`$, so $`B_i=O(\ell^2)\lt P`$ and $`g_i\ge1`$ eventually. Every terminal set of actual positions $U_i$ satisfies
```math
 |U_i|\le 3P/2^{b_i+7}\le 3\min(s_i,s)/128 .
```

The two windows form a rectangle at their active total level. Only the order of the levels and the thresholds are used. Half-open endpoints, rounded integer intervals and truncated last windows give an unambiguous partition, with the overflow cases kept separate.

## The terminal and induction

Try an anchor in **each** side window. Use the first-side recursion on ranks in that side, then at each first-side terminal apply the second-side recursion, still remembering the first exterior. At a terminal for both, read each exterior with its guessed pair count $`e_i`$ equal to the anchor minus the current node index in that side. A singleton-window side just uses its whole list set and its anchor as $`e_i`$. On a match obtain both signs of both exteriors, restrict the affine system including the bit query, and project onto $`U_1\cup U_2`$. Enumerate at most $`\sqrt P`$ points and otherwise emit zero below and one above.

Fix the actual lists and a matched first exterior. With the first terminal held fixed, the [sum of maxima induction](../l3-dependent-switches/windows.md#passing-both-answers-upward) on the second side has exactly its usual hypothesis. At a true exact anchor the upper bit passes, and on a false word at permitted surplus the lower bit fails. OR the gated second-side anchors. This supplies the required two bits whenever the first exterior matches. Now apply the same induction on the first side and OR its gated anchors. The two claims hold even when any other exterior readings are wrong. Whenever all doubly matched terminals fit the cutoff, each bit has **both** guarantees. No independence of two experiments or multiplicative success assumption is used.

To verify the cutoff under the stated conditions, let $J$ be the space of differences satisfying all exterior constraints. Every word in $J$ is supported on $`S\cup U_1\cup U_2`$. On a singleton-window side $`U_i=\varnothing`$, so $`\dim J_{V_i}\le1`$. On a larger side
$`|S\cap V_i|+|U_i|\le m_i-d_i-(125/128)s_i\lt m_i-d_i-32h`$,
so $`\dim J_{V_i}\lt t`$ by condition 1. Also

```math
 |S|+|U_1|+|U_2|\le m-d-(122/128)s\lt m-d-32h .
```

If $`\dim J\ge3t`$, a complement in $J$ to the sum of the two one-side spaces has dimension at least $t$. It meets each projection kernel trivially, so any $t$-space in it contradicts condition 2. Thus even the unprojected list has size less than $`2^{3t}\le\sqrt P`$. This argument expressly permits one side to have reached its own independent boundary long before the other.

## Charging changes along one path

Clip outputs to the two rank windows successively, and then to the total level and the matched data weight. Use the positive clip $`[r\gt b]\lor([r\ge a]\land Y)`$ at an interval $`[a,b]`$. Supply the corresponding rank thresholds to locate the active cell, clipping the side thresholds to the total level too. If an overflow is reached, use the indicated fallback on its cell. The entire new layer has only $`O(1+\log\ell)`$ changes of level, even with inactive side schedules. For the small-slack part of a side, that side makes at most $`O(1+h)`$ individual changes in total. For the large part, divide the path into segments on which the total and both side levels are fixed. There are $`O(1+\log\ell)`$ segments since all three levels advance. On such a segment a run of $x_i$ openings in side $i$ costs $`O(1+x_i(b_i+12)/\ell)`$ events in its schedule even if interleaved with the other side.

For a step opening side $i$, $`\min(s_i,s)`$ decreases by one, and it never increases at any other step. Thus steps of this side at $`b_i=j`$ number at most $`P/2^j+1`$ in total. Sum $`(j+12)2^{-j}`$ over levels, charging a constant for each truncated segment. This bounds all boundary changes by $`O(P/\ell)`$. Inside a cell there are only constantly many monotone answer rises regardless of the support assumptions. A long plateau in the first rank cannot cause repeated charges of that side's small width on openings in the other side.

Form the two global answers from the local answers and guards by positive gates. The live test hides all payload until the lists are nonempty. Give the old [sufficient record](erasure.md#one-observer-by-monotonicity-of-the-defect) under the new two-answer mask on every cell, with the same clips. On disagreement it remains available, ensuring full sufficiency. With agreement the current cell repeats the exact result. On arbitrary paths the cost in changes is at most the old cost plus the new events, since after all boundary and answer events are charged, any other change is a change of the **same** old record. For complete tree elimination select its zero-height guard before both layers. This gives the simultaneous claims.

## One joint cost

There are $`O(P)`$ data weights. At one weight there are at most $`O((1+\log\ell)^3)`$ triples of levels, counting the small ranges. The rank intervals and active-slot lists can be indexed using the data, with thresholds and clips formed by ordinary counts. Use the fixed $P$ dummy-padded slots on both sides. Per side the total number of unions at its level is at most $`B_i(e2^{b_i+7})^{g_i}=O(P^{1/8})`$. Take one union when using the whole exterior at exact rank.

The essential cost saving is to share terminal work by the **exterior counts**, not by the two anchor-index pairs. For fixed terminal sets and fixed $`e_1,e_2`$ the two decisions are independent of all four other indices. This needs $`O(P^2)`$ pairs of counts, each with $`O(P^3)`$ gates including the signed linear operations and enumeration. At internal nodes even retaining two anchor-index pairs costs $`O(P^4)`$ index choices. For each use at most $`O(P^2)`$ gates for the maxima and sum. In fact each side split has $`g_i+1`$ terms with a combined unary length bounded by $`P+g_i+1`$ by capping the guesses by bin sizes. Counting, masks and selection fit these prices. Thus all these terms over both union sets, triples of levels and data weights fit $`O(P^{29/4}(1+\log\ell)^3)`$ gates. The fixed-data discovery cost in [the example](planted.md) is smaller.

For clarity the full old gate DAG is never copied per cell. The number of its **output flags** per data slice can be kept at $`O(P^4\log P)`$: across $`O(P\log P)`$ length and ordinal slots, each has $`O(P)`$ balanced windows, $`O(P)`$ outer windows and at most $`O(P)`$ inner flags. Direct fallbacks and data-only flags fit too. Only the old payload for that same slice needs masking. Even $`O(P^2(1+\log\ell)^3)`$ cells per slice thus cost $`O(P^7\log P(1+\log\ell)^3)`$ extra masks overall. This and the old gate cost fit the claimed $`O(P^{31/4})`$. This is a sufficient observation. Its two-dimensional order has not been encoded into a short common NOT selector.
