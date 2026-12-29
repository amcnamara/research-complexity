# One extra read per selected gate

**Intermediate result for lift.** In the [earlier directional count](../bit-unbalanced-selectors/asymmetry.md#3-a-directional-estimate-for-an-earlier-interval), a parent with two weak names can read two records with four full names between them. Only two names' worth of active occurrences fit in the combined test. What about the remaining positions? We show that each inactive gate can use essentially **one such block** among blocks with many active slots. We also give the variant needed when one of the children itself has a weak name.

This argument uses [the gate estimates](../bit-unbalanced-selectors/activation.md) and [directional experiments](../bit-unbalanced-selectors/asymmetry.md) at `554c30bd441df99195af41b76e3e565e9a48e0a0`, [the joint test](../bit-packed-names/joint.md) and [packing](../bit-packed-names/packing.md) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364`, and the [six-edge controls](../bit-leading-length/six.md) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`. All are prior author arguments.

## 1. Common circuit for both experiments

Use [the same ordered print](../bit-unbalanced-selectors/asymmetry.md#1-exact-hypothesis-and-the-two-guarantees) with three source inputs, $`s=2^k`$ wires, a fixed projection with at most three literal uses per source position, two lists of $m=O(s)$ locality-two records, $`w=\lceil\log_2 m\rceil=k+O(1)`$ and $`w\ge k`$ eventually. Assume only correct first bit on unique six-edge controls, including target legality and validity. A good argument position has three occurrences in names in three distinct records. We use the prior result that all but $o(sk)$ argument positions are good.

Fix $`0\lt\epsilon\lt1/1024`$, a dyadic fraction $`\tau\le\epsilon^4`$, $`t=\tau s`$, and reserve the first $256t$ and last $16t$ wires as before. A weak name has fewer than $`2\epsilon k`$ copies of source argument positions. A full record has no weak names and a mixed record has exactly one. These names describe field types, without assuming the fields are filled to capacity.

Use either one family of $t$ selectors or two disjoint families of $t/2$ selectors each. For each family write $R$ for the observed map and $J$ for the other. The letters interchange between families. Every selector copies one argument with at least $`\eta k`$ good positions of majority $R$ for fixed $`\eta\gt4\epsilon`$. Every family has its own set of $`\Omega(s)`$ earlier ordinary gates into which its choices form a uniform injection. Both ordinary sets exclude all selectors. They can overlap. Sample the two injections independently. The ordered intervals used in the length proof supply enough gates.

Use the [single common restriction](../bit-packed-names/packing.md#1-fixing-a-family-of-experiments) for the whole set of $t$ selectors, with the following details.

1. For each selector forbid its possible dominant field in its own opposite list when choosing the $6t$ controls. Such a field contains over half the marked majority positions and there is at most one, by the copy cap. The [control pool](../bit-leading-length/records.md#realizing-the-test-in-ordered-pairs) allows $t$ forbidden fields and at most one distinct control per target name. Use the same truth bits for ordinary XOR gates, selectors, role comparisons and output gates throughout.
2. The [three roles](../bit-leading-length/six.md#wiring) have codes $00,01,10$. Give the other family code $11$ at every selector for that test. No label uses this code, so its comparison is ignored. This uses only the same controls and works even with coinciding selections between families. Within the tested family a selector can demand the bit of a single varied address by offsetting its comparison by the table bit at the other address. Hits give the red path. Nonempty errors confined to one role give a blue path. Different tests need not use the same demands or roles.
3. Treat **all** selector and control positions as reserved together. Restrict ordinary addresses simultaneously in both lists. Outside $`O(t/\epsilon)+o(s)`$ exceptional fields, every nonweak field is concentrated in a common set $Q$ of $o(s)$ indices under every choice and control and the permitted sparse reopening. Use the prior budget $`\epsilon k/100`$ of additional slots per concentrated field. A usable record has no control literal or exceptional field. This includes its truth table. For a given family use the candidate pool $M$ of good low positions in its ordinary set, avoiding weak names in either map, nonusable records and failures of [concentration within records](../bit-packed-names/joint.md#4-concentration-within-records). Exclusions cost $`O(\epsilon sk+tk/\epsilon)+o(sk)`$ positions, and a record sees at most $`D_0`$ candidate source arguments for fixed $`\epsilon`$.

A weak field of a usable record therefore has the **same value** for a fixed pair of completed injections in either experiment. Its literals have no controls and none of its arguments are reopened. A usable full record has both input names in $Q$, including after reopening. The truth bits of records touched by candidates are fixed. The membership and sign of every printed copy are unchanged. We use no common vertex pair between different tests.

### Free choices and blocks

Fix a family and the entire opposite injection. Use [one or two free choices](../bit-unbalanced-selectors/activation.md#one-or-two-free-selectors) within the family. Choose ordered free selectors $i,j$ independently of the completed injection $z$, uniformly among distinct pairs whose varying arguments touch disjoint sets of $J$ fields. Only $`O(k^2)`$ partners per selector are excluded. Both marginals have probability at most twice uniform for large $k$.

Reveal the remaining choices. Use the multiset $F$ of indices named by weak $J$ fields in usable records omitting any field touching a free choice. A paid $R$ index belongs to $F$. Use the [exclusion set](../bit-packed-names/packing.md#3-leaving-selectors-free) $B$ containing $Q$, the remaining nonconcentrated fixed possibilities and the ranges of nondominant free fields. Its size is $`O(t/\epsilon)+o(s)`$. Outside $B$ all possible reads are in $F$ or the at most two extra indices from the dominant fields. Write $`p_i(g)`$ for the possible extra index of $i$ choosing $g$, or an absent value. The dominant field has no control, and disjointness gives **independence of the choice at the other free selector**. A concentrated dominant field may be ignored. Even a dominant read duplicating a paid index must be included if outside $B$.

From $M$ remove gates chosen by the revealed selectors of this family and positions having an $R$ occurrence in $B$, leaving $`M_*`$ at an additional cost of $`O(tk/\epsilon)+o(sk)`$. For $g$ write $`b_g`$ for the largest number of its remaining candidate occurrences in a single unpaid $R$ record. Fix a maximizing index $`x_g`$ when positive. Positions there are distinct. A gate is active if $`b_g\ge\epsilon k`$. All its candidates are then active. For each gate the number of unpaid slots away from its maximum is $`d_g`$. The [earlier estimate](../bit-unbalanced-selectors/activation.md#2-one-large-unpaid-coordinate-per-gate) gives $`\mathbb E\sum_g d_g=o(sk)`$.

An ordinary block consists of a usable $J$ parent with $d=1$ or $2$ weak names in all, each contributing to $F$, and the $R$ children they read. Require the children to be distinct, uniquely read in $F$, outside $B$, usable and full. Blocks are disjoint. Let $`A_C`$ count active occurrences in its records, with repetitions. We use

```math
\mathbb E\sum_{C\ \mathrm{ordinary}} (A_C-2k)_+=o(sk).
```

All inherited estimates hold here. Conditional on the other family's injection its fields of choice are fixed, and that family can be disabled for every table and role assignment. The restriction costs used $t$ total selectors. The active family still has $`\Omega(s)`$ selectors. Thus [the uniform conclusions for completed injections](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) and the [proof for partial injections](../bit-unbalanced-selectors/activation.md#3-activating-all-the-positions-of-a-gate) apply unchanged. In particular an unread occurrence outside $B$ makes its position small, with at most two observations. At a completed injection there are uniformly $o(sk)$ small positions in selected gates. A bounded-degree graph of selected pairs with a linear matching of positions sharing a combined observation has $o(s)$ edges. Here and below a linear matching means at least $`\nu k`$ disjoint pairs of positions from a single argument on each side for some fixed $`\nu\gt0`$.

## 2. The second selector must usually supply its own read

In a two-free experiment call an active $h$ exceptional for selector $j$ when $`p_j(h)\ne x_h`$. The expected number of these exceptions is $o(s)$, and likewise for $i$.

It would be insufficient to know just that **one** extra index hits $`x_h`$. For example, if the extra of $i$ hits $`x_h`$ and that of $j$ hits a paid child of the proposed block, both the maximum and a bypass are possible.

To prove the assertion let $n$ be the number of available gates and $`b=\lceil\epsilon k\rceil`$. Condition on the partial injection. Give $i$ any available gate $g$. This removes at most one exceptional $h$ from eligibility for $j$. Among the others, $`p_i(g)`$ can cover at most $2w/b$ maxima, since each accounts for at least $b$ distinct slots of that same record. If the exceptional count is $D$, choosing $j$ uniformly from the remaining $n-1$ gates now gives expected small positions in its chosen gate at least

```math
\frac{b}{n-1}\big(D-1-2w/b\big)_+ .
```

Indeed all those uncovered maxima are missed, with every candidate occurrence there unread. The same lower bound holds after averaging over $g$. But averaged also over the partial injection and selector pair the expected number of small positions at $j$ is $o(k)$, by the completed-injection bound and the marginal weight of $j$. Since $`n\le s`$ and $`b\ge\epsilon k`$, this proves the assertion. The estimate allows the exceptional set to depend on the entire partial injection.

## 3. Inactive occurrences in ordinary blocks

Call an ordinary block high if $`A_C\ge\epsilon k`$. Write $`I_C`$ for its inactive candidate occurrences. For each inactive gate $g$ allow as its exception the one ordinary block with a child at $`p_i(g)`$, if any. The index determines at most one block by unique reading. We claim that the expected number of inactive occurrences in high blocks **outside their own gate's exception** is $o(sk)$.

Fix $`\xi\gt0`$. In a high block with at least $`\xi k`$ such occurrences choose an inactive gate $g$ contributing at least $`\nu k`$ distinct such positions in one argument and an active gate $h$ contributing at least $`\nu k`$ distinct active positions in one argument. A constant $`\nu\gt0`$ suffices since at most $`3D_0`$ arguments occur and repetitions cost at most three. These gates are different. Discard blocks with $h$ exceptional for $j$. Their expected number is $o(s)$ by Section 2 since each $h$ has at most $6k$ slots in disjoint blocks.

Propose the ordered choice $`i\mapsto g,j\mapsto h`$. On success $`p_j(h)=x_h`$ is unpaid. The other extra $`p_i(g)`$ misses this block's children by construction. Thus the children remain uniquely read and the parent and children are substituted in [the completed partition](../bit-packed-names/packing.md#2-observations-on-a-completed-injection). Matching the two sets of positions gives at most five observations per tied variable. No assertion that the inactive gate itself needs to spend a read was used.

Here are the probability details, also used below. For a fixed completed injection, every successful block is among the disjoint blocks obtained by looking for unique children among **all** weak fields of usable parents. The omitted weak fields touching a free choice are nondominant and can only read in $B$. Each proposed gate uses at least $`\nu k`$ occurrences in its block. There are at most $6k$ occurrences per gate, only $O(1)$ eligible gates per block, and the injection determines the ordered selector pair from the ordered gate pair. The multigraph of successes therefore has bounded degree, uniformly over all free pairs at that completion. The completed pair bound gives $o(s)$ successes. Averaging over $`\Omega(s^2)`$ allowed pairs gives expected successes $o(1/s)$. But every proposal has conditional probability at least $`1/s^2`$ of success. Thus the expected number of proposed blocks is $o(s)$. Each has $O(k)$ slots. Letting $`\xi`$ tend to zero proves the claim.

For $`L_0`$ inactive gates in the ordinary set, including any that lost all candidates, the consequence we need is

```math
\mathbb E\sum_{C\ \mathrm{high}} I_C
\le 2w\,\mathbb E L_0+
\mathbb E\sum_{C\ \mathrm{high}}(2w+e_C-A_C)+o(sk),
\qquad e_C=(A_C-2k)_+. \qquad (1)
```

Indeed at most $`L_0`$ different high blocks can receive exceptional occurrences. Each has at most $4w$ candidate slots, hence at most $`2w+(2w+e_C-A_C)`$ inactive occurrences. The added term is nonnegative even on unchosen blocks.

## 4. When a child has a weak input

Call a block extended when the parent has two weak names, one child is full and one mixed. Use all the same usability, membership, uniqueness and exclusion conditions as for an ordinary block. Require in addition that the mixed child's weak name avoids the varying positions of the free selectors and reads a **usable full** $J$ record $U$. Thus this address is fixed throughout the free choices and reopenings. $U$ is kept separately and is not counted in the block. There is no uniqueness requirement on $U$. Let $`A_C`$ again count active occurrences in the parent and two children. We claim

```math
\mathbb E\sum_{C\ \mathrm{extended}}(A_C-2k)_+=o(sk). \qquad (2)
```

### Completed observations with a separately retained record

Fix $z$. Consider disjoint proposed extended blocks for which both children are read only at the indicated parent among all possible $J$ readers in the completed test. Each child is outside $Q$. Suppose there are $`\Omega(s)`$ different such blocks each exhibiting one of the following patterns, of a common type.

1. At least $`\nu k`$ distinct candidate positions from one argument of a selected gate are repeated in the two children.
2. Two different selected gates have at least $`\nu k`$ distinct candidate positions each, one argument per gate, with an occurrence in the children.

The positions here are from the fixed pool $M$ before conditioning on free choices. We show that these patterns are impossible. The constants can be arbitrary fixed positive numbers. The same conclusion holds counting proposals with bounded multiplicity per block.

First choose $`\Omega(s)`$ proposals with disjoint gates and blocks by the degree bound of Section 3. Each proposal will give one word of the joint test, using the repeated positions or tying the matched positions. Draw an arrow from a word to every other word with proposed free positions in its parent, children or $U$. There are at most $`4D_0`$ outgoing neighbours, even if many words point to the same $U$. The underlying graph has average degree at most $`8D_0`$ in every induced subgraph. Repeatedly keep a vertex of degree at most this bound and remove it and its neighbours. This preserves $`\Omega(s)`$ words and eliminates every cross-word dependence of those four records. Frozen gates get correct comparisons, or can be disabled. As in [the sparse reopening](../bit-packed-names/packing.md#2-observations-on-a-completed-injection), sample and trim for the change budget per concentrated field and separate the two address images in a paired word. These steps only remove variables or fix bits of the same words. There remain $`\Omega(s)`$ words with a linear number of variables each.

Substitute just the two children at each retained parent. Keep **all** other records separately, including every $U$. A full $J$ record cannot be a substituted parent. For old vertices $x,y$ satisfying $R(x)=y,J(y)=x$, the mixed input at index $a$ of $x$ equals $U(y)$ where $`U=J_a`$. Form the parent's filter by evaluating its children on $x$, using **$U(y)$ in place of $`x_a`$**. This uses only $x,y$ on $Q$. Both names of $U$ remain in $Q$, all the other leaf reads are concentrated, and all four tables are control-free. Ordering either argument first in the mixed child or parent is allowed by permuting the two inputs to its Boolean function.

At a hit this filter is exactly the parent's old output. At an accepted change, separate retention of $U$ forces $`U'(y)=U(y)=x_a`$. Thus the computed filter is again precisely the parent's output through the two new child values at the old input $x$. Agreement of the filter is sufficient for [mutual-pair substitution with the original failure and colour pins](../bit-packed-names/joint.md#2-substituting-outputs-in-a-mutual-pair). No value at the new input is used to infer the old one. If $U$ is used by several parents it is still checked once.

There is no increase in word supports from this replacement. Every retained variable of the word already touches one of its two children, so the common parent is in its support anyway. The arrows excluded all variables from other words at this filter. Even if $U$ contains positions of the same word, its own observation remains counted separately. In case 1 there are at most two observations per variable. In case 2 there are at most five. At a designation the new filter is one joint bit per word determined by the old vertices on $Q$. All other observations are original records subject to the same single-record rule. Thus the [grid partition, small pre-role filter collection and rectangle argument](../bit-packed-names/joint.md#3-joint-test-lemma) apply with just this change in how the designated parent's bit is evaluated. More explicitly, the substituted observation contains all variables of its word and may be designated first. The other designations and one-sided tests are unchanged. The collection has size at most $`2^{2|Q|}`$ before roles. The same at most nine original records are pinned. This contradicts the joint test for either pattern.

### Passing to partial injections

For one free selector use activity threshold $`\epsilon k/2`$. We first bound repeated active occurrences in extended blocks. For each active gate with repetitions, count its slots beyond the first occurrence per position per block. If their total over gates has expectation $`\Omega(sk)`$ along a subsequence, there is a constant $`\xi\gt0`$ with an expected $`\Omega(s)`$ gates each having at least $`\xi k`$ repetitions, since each gate has at most $6k$ slots.

There is a detail here. The repetitions of such a gate could be spread over many blocks. Each block involves candidates from at most $`3D_0`$ arguments. Over all blocks there are at most $`3D_0m`$ incidences of gates with blocks. Thus for any fixed large $D$ at most $`3D_0m/D`$ gates occur in more than $D$ blocks. Choose $D$ so that an expected $`\Omega(s)`$ of the gates remain. For each such gate some block has at least $`\xi k/(2D)`$ distinct repeated positions in one argument. Good positions cannot repeat within an original record, and the two weak parent names have no candidates.

The free selector chooses one of these gates with probability bounded below on average. A missed maximum gives at least $`\epsilon k/2`$ small positions in the selected gate, an event of probability $o(1)$ by the one-free bound. A hit spends the selector outside $F$ and the two children remain uniquely read. For a fixed completion all such successes are among the disjoint blocks described in Section 3, with the full outside record determined by the actual mixed input. By pattern 1 only $o(s)$ selected gates can exhibit such a block. Indeed at most constantly many gates per block meet the threshold. The random free selector therefore succeeds with probability $o(1)$, another contradiction.

Pass to two free selectors at threshold $`\epsilon k`$. Relative to just $i$ free in the same completion, the [change-of-list argument](../bit-unbalanced-selectors/activation.md#repetitions-in-a-block) changes $o(sk)$ candidate and unpaid incidences and $o(s)$ ordinary block conditions. The added restriction on the mixed weak input can change at only $O(k)$ additional records touching $j$'s varying argument. All other such inputs have identical fixed addresses. An active gate in the two-free test was active at the half threshold in the one-free test except for $o(s)$ gates. The marginal weight bound on $i$ therefore gives $o(sk)$ expected repeats for two choices.

Lastly take blocks with at least $`(2+\xi)k`$ distinct active positions. Two different active gates contribute linear sets of distinct positions, one argument per gate, since there are at most $2k$ distinct positions per gate and at most $`3D_0`$ represented arguments. Propose them in that order. By Section 2 discard an expected $o(s)$ blocks with an exceptional gate for its own selector. In a success both extras are spent on unpaid indices, even if the two indices coincide. Each child remains uniquely read. The bounded-degree success count of Section 3 now uses pattern 2. Thus only an expected $o(s)$ blocks reach the threshold. Use $O(k)$ slots per such block, at most $`\xi k`$ excess per remaining block before repetitions, and take $`\xi`$ arbitrarily small. This proves (2).

## 5. Verification

Run `python3 -B switch_check.py` here. The [finite checks](switch_check.py) give four swaps among 36 read pairs and test 98,304 conditional choices with repeated maximizing indices. For the mixed-child substitution they range over both Boolean tables and every pair of triples of full output, local input and outside input. There are 5,632 agreeing cases with the outside bit retained and 768 failures of the implication if that check is dropped. In [the ordered fixture](../bit-leading-length/six_check.py) both families point to the same two earlier gates. Only the control positions for roles and demands change. All 96 tests give the specified paths, 24 red and 72 blue.

[Selector.lean](Selector.lean) verifies block uniqueness for the possible bypass once the second extra hits, the conditional capacity arithmetic and the restoration of the mixed input. From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-child-charge/Selector.lean` under Lean 4.19.0. `Child.bypass` and `Child.restore` report no axioms and `Child.rescue` reports `propext`. These are local author checks. The sampling, asymptotic bounds, inherited rectangle tests and the implementation for arbitrary sizes require mathematical review.
