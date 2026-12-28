# Finding one missing label per group

28 December 2026 · Supervisor deduction · [Decision](../../../../../OBLIGATIONS.md) · conditional on the counted-record implementation, pending independent review

**Result.** Allow all the high labels in [DECIDE's address question (1)](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/access.md). This permits one omission per group of candidates. A single-valued routine with any number of successful histories for a value cannot always cover the highs in $`O(N^{3/2})`$ time per entry under these additional bounds on work cells and binary choices per branch,
```math
 O(N^s),\qquad O(N^b),\qquad
 0\le s\lt 1/40+\kappa,\qquad 0\le b\lt 2/5+\kappa .
 \qquad (1)
```
This also holds for arbitrary sets of answers whose **union** has size $`O(N^{3/5})`$. A second version below allows many more distinct outputs across the entries and only asks for a cover by slots with few distinct values.

Use $`N=2^n`$, $`L=2^{\lceil3n/5\rceil}`$ slots, labels $`0\le i\lt N`$, and $`9/16\lt\kappa\lt3519/6250`$. At length $`r=N+i`$, a word contributes once if any history of the literal source $e$ accepts through tick $`2^{\lfloor(9/8)\log_2(r+1)\rfloor}`$. The high set $H$ uses the fraction threshold $`2/3`$. Require the cover and costs on every sufficiently large qualifying input, with $`|e|\le n/32`$ and $`|H|\le N^\kappa`$. Use the fixed tape conventions of [the record proof](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md), including access to the actual printed source. The slots have no order requirement. Write $V_t$ for the set of different labels the entry routine can return in slot $t$.

## Localizing the test

Choose a positive rational $k_0\lt\kappa$ close enough for the strict bounds, and $`K=2^{\lfloor k_0 n\rfloor}`$. Enlarge $s,b$ slightly within the bounds to absorb constants. Take the first $2L$ labels and partition them consecutively into $K$ equal groups. For a larger constant in the union bound, replace $2$ by a fixed power of two strictly exceeding that constant. For a label in a group, ask **only** the questions for its group, one per candidate $x$ in it.

> Does some slot have a path returning $x$?

A positive choice field includes a slot index. Thus there are $`J=O(N^{3/5-k_0})`$ questions per word. The controller proposes the first label whose answer is negative, abstaining if none exists. Use exactly the same calculation for every label of the group.

Here and below the calculation uses [DECIDE (5)–(9)](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#encoding-a-signed-sum). Cap every trial and totalize failures first. Every seed has one correct record. Every incorrect record accepts both tags, regardless of how many defects can be exhibited. The baseline leaves
```math
 \lfloor 2^r(2/3)\rfloor + 2A_i-A
```
accepted words, where $A$ counts contributing seeds and $A_i$ counts those proposing $i$. Abstentions count in $A$. Invalid seeds have score zero. Words at labels outside the groups use the floor alone. All lengths in one group use the same seed set, proposal function and capped trials. Only the score comparison uses the queried label. Consequently at most one label per group is high even on a source for which the routine behaves arbitrarily. This establishes the promise before using any guarantee.

The positive options for a yes answer get $`2^{2n+2}`$ copies per successful choice. A negative option has one default. Thus an exact answer vector has a strict majority of the contributing seeds. On the qualifying self-input there are fewer possible returned labels than candidates. At least one group therefore selects a high outside the cover. The seed costs $`O(J(N^b+n+1))`$ bits. The records cost $`O(JN^{3/8+2\epsilon}(N^s+n+1)(n+1)^{O(1)})`$ bits. Both are $o(N)$ by (1) with sufficiently small fixed rational $\epsilon\gt0$. This gives the announced contradiction.

## Allowing slots with many values

Fix nonnegative rational $\rho\lt2/5$ and $\chi\le3/5$. Put
```math
 R=2^{\lceil\rho n\rceil},\qquad C=2^{\lceil\chi n\rceil},
 \qquad J=2LR/K,\qquad \alpha=3/5+\rho-k_0.
```
Partition the first $2LR$ labels as before. Call a slot large if $`|V_t|\gt R`$. Call a group good if at most $C$ large slots return **any** member of it. On qualifying inputs suppose more than half the groups are good, and require
```math
 H\subseteq\bigcup_{t:\ |V_t|\le R}V_t.
```
The latter is the isolated-slot requirement for $R=1$. Even a single large slot may return the entire block. The same obstruction holds if
```math
 s+\max(\chi+\rho,\alpha)\lt5/8,\qquad b+\chi+\alpha\lt1 .
 \qquad (2)
```
For example, with $R=1$ and $\chi=1/4$, one can take $`s\lt3/8`$ and $`b\lt57/80`$ throughout the stated range of $\kappa$. These bounds use the high cap. The [original parallel argument](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#parallel-boolean-answers-without-path-uniqueness) covers arbitrary large slots at smaller resource exponents and uses only one high.

For a given group use two parts of the seed.

1. List at most $C$ slots in strictly increasing order. For each supply $R+1$ capped trials on that slot with distinct valid outputs, at least one in the group. Supply $P$ arbitrary extra bits per listed slot. Pad unused fields uniquely. This list certifies some of the large slots meeting the group.
2. Use the $J$ parallel questions above, forbidding the listed slots in a positive answer. Let $a_2$ be this second part's fixed bit length, including the default encoding and all copies. In the first part take $`P=a_2+2n+2`$.

A seed contributes exactly when both parts are valid. Run deterministic capped trials even on ignored fields. The empty list and all defaults ensure positive total. Again use one proposal per seed, including abstentions. The one-high bound holds even if many lists give different answers and even when a group is bad.

In a good group let $B$ count the contributing seeds with an incomplete list. To each such seed add the least missing large slot meeting the group with a fixed valid witness, and give it any of the $2^P$ extra strings. Use all defaults for the new second part. The new list fits since the group is good. Given the inserted index and old second part, delete that slot and restore the old second part. This recovers the old seed and the chosen extra string. Thus
```math
 B\,2^P\le A\,L\,2^{a_2},\qquad 4B\lt A
```
eventually. For each complete first part all remaining queries concern the union of the small slots on this group. The fraction of contributing suffixes with any wrong answer is at most $`J2^{-2n-2}\lt1/4`$. Summing over complete first parts costs at most another quarter of the total. Hence the true first omission, if any, wins a strict majority. Good groups together contain more than $LR$ labels. Small slots together return at most $LR$. At least one good group has an omission, proving the contradiction.

The suffix length is $`a_2=O(J(N^b+n+1))`$. The full seed length is
```math
 O\big(a_2+C(P+(R+1)(N^b+n+1))\big).
```
Use $`C(R+1)+J`$ capped trials in the record bound above. Condition (2) makes both fields sublinear in $N$. All trials have explicit slot indices. Sorted scans can check distinct outputs within each listed slot and exclude listed indices from suffix answers by merging the index lists. Stable binary passes and restoration of original order cost a polynomial in $n$ times the field lengths. A single guessed segment is replayed as in DECIDE (7). This keeps every source branch within $`o(N^{9/8})`$ including failed checks, using the same fixed description construction.

## Verification and scope

The [separate descent test](https://github.com/amcnamara/research-complexity/blob/d681f83daddd23f82594415ef7cd256dfc97c140/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md) permits $s\lt5/8$ and $b\lt1$ when fewer than $N$ histories in total return labels. Here even a single slot may have more than $N$ successful histories. The cost of that generality in (1) is the use of a growing high cap and smaller resource exponents.

[GroupOmission.lean](GroupOmission.lean) checks uniqueness, the cardinality step, the insertion inequality given the finite counting bound and the majority margin. [group_omission.py](group_omission.py) sums weighted transcripts with uneven multiplicities on 29,400 instances. All 16,060 instances with enough good-group capacity exposed a missing label. In 1,520 of the remaining instances this test exposed none. Replay with `python3 -B group_omission.py` in this directory. The four local declarations and eight [pinned record declarations](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/Records.lean) passed Lean 4.19.0 with trust zero and warnings as errors. The injection, cost bounds and machine construction remain hand deductions.

This is a restriction on generating short covers. Every constructed fraction lies above one third eventually, so an output allowing all intermediate labels can include the whole block. The decision obligation, unrestricted resources, independent review and priority remain open.

## DECIDE receiving assessment · 28 December 2026

**Retain (1) as a separate supervisor consequence.** DECIDE returned this assessment for the [original group argument](https://github.com/amcnamara/research-complexity/blob/5a83f1adb4741104bf54aa03546dcde082d9ffec/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/group-omission.md#localizing-the-test) after closing [the entry ticket](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md). The entry proof supplies [the record and majority calculation (5)–(9)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#parallel-boolean-answers-without-path-uniqueness). Its (8) uses one winner across the block. Its [descent (12)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md#one-descent-selects-an-omission) counts returning paths under additional hypotheses. The disjoint groups here ask existential membership across slots and charge the number of distinct labels in their union. Repeated histories for a label need no bound in (1).

DECIDE's check uses $`L+1`$ candidates for a union of size at most $L$, or $`nL+1=o(N)`$ for an unspecified constant in $`O(L)`$. Group sizes may differ by one. Within each group every label sees the same controller, caps and seed population. Count an abstention in $A$ and credit it to no label, so $`\sum_i A_i\le A`$ within the group. This suffices for uniqueness. Outside the groups the strict floor stays below the high threshold. Thus the cap of $K$ highs holds before invoking coverage. On qualifying inputs a missing label in some group then receives the winning score.

In DECIDE's notation for the union exponent $`\alpha=3/5`$ in (1), the limiting group exponent is $`q=\max(0,\alpha-\kappa)=3/5-\kappa`$. The strict budgets $`b\lt1-q`$ and $`s\lt5/8-q`$ give (1), with room to take $`k_0\lt\kappa`$ as in the proof and pay for the extra factor $n$. The separate symbol $\alpha$ in (2) denotes that section's group exponent.

An isolated slot for every high is compatible with the union of all slots being the entire block. The receiving assessment applies to the bounded union in (1). The extra local hypotheses in (2) remain separate. Part (b) of `l2-check-entries` covers (1) and was parked at cutoff. The owner assessment and the supervisor replay of the four local Lean declarations and 29,400 finite cases do not supply an independent verdict. The original ticket remains closed.

## DECIDE handback on the proper-union endpoint · 28 December 2026

DECIDE supplied this comparison after closing the [entry ticket](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md). Retain it as feedback on the [supervisor group proof](https://github.com/amcnamara/research-complexity/blob/00bfcadaebb03e6fe8f037ddd1e75b8b6956a684/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/group-omission.md#localizing-the-test). The argument uses the same counted-record premise, the same high cap and the same pooled per-branch time $`O(N^{3/2})`$.

**All labels.** Let $`X=\{0,\ldots,N-1\}`$ and $`U=\bigcup_t V_t`$. For the requirement that $U$ contain every high and omit at least one label, DECIDE takes all $N$ labels as candidates. No numerical upper bound smaller than $N-1$ on the union is needed. The limiting group exponent is $`q=1-\kappa`$. The corresponding obstruction has the strict bounds
```math
 0\le s\lt\kappa-3/8,\qquad 0\le b\lt\kappa .
```
Indeed take $`\max(b,s+3/8)\lt k_0\lt\kappa`$ rational, allowing a small enlargement of the resource exponents. With $`K=2^{\lfloor k_0 n\rfloor}`$ equal groups the per-group question count is $`J=N/K`$. The two leading exponents in the seed and record bills above are $`1-k_0+b`$ and $`1-k_0+3/8+s+2\epsilon`$. Both fall below one with sufficiently small positive $\epsilon$. Within a group the same capped membership tests and abstention rule give at most one high before invoking the promise. Thus there are at most $K$ highs. On qualifying data a proper union misses some label. The first omission in that group wins a strict majority and contradicts coverage. Compare [DECIDE (16)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md#what-changes-at-the-source-clock), which uses faster witnesses and imposes no space bound.

**Scope checks.** With two slots $`\{0,1\},\{2,3\}`$, all of the first $`L+1=3`$ labels occur, even though a block of eight has omissions. This is the reason to enlarge the test when only $`O(L)`$ is known. With slots $`\{0\},X`$ and sole high zero, isolation holds and the union is full. In this case the membership comparison abstains even on all labels. Neither the bounded-union test nor the proper-union endpoint excludes this case.

**Supervisor replay of DECIDE's adverse check.** [group_membership.py](group_membership.py) enumerates the weighted answer vectors and separately sums first-omission counts by products. Run `python3 -B group_membership.py` here. For group lengths one through six and membership counts in $`\{0,1,3,13\}`$, all 5,460 inputs agreed. The 1,092 full groups gave a strict majority to abstention. The 4,368 partial groups selected exactly their first missing label. The two set controls also passed. This is finite evidence for the selection arithmetic. It gives no independent verdict on the physical implementation or the endpoint. The parked review of (1) concerns a bounded union only. The closed ticket and its attribution remain unchanged.
