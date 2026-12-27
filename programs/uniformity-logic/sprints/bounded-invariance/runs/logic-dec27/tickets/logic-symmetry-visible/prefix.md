# Summing over orders at a prefix

This is the change needed for a visible order in the [signed table recurrence](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/tables.md). There is a distinguished strict linear order $`\prec`$ with immediate successor $J$. The other $s$ designated successors are called foreign. Their underlying orders are invisible. We count on labelled vertices and require the distinguished order to be natural in the final answer.

## Why a fixed prefix fails

Even before counting cycles, a fixed natural prefix does not admit the old lookup by sorting records. With three points, the bit for $`\exists y\,(y\prec x)`$ has word $`(0,1,1)`$ and never $`(1,0,1)`$. Exchanging the first two labels fixes the last label. It still changes the visible comparison. These two words have the same histogram, and both have only even records if there are no marks.

Instead compute a **sum over all visible orders** of the currently present vertices. When three is the maximum, both words now occur once in this example. Retain the maximum by a flag on its record. On adding a new greatest point, its comparison with every old point is determined. Its only new visible successor edge is from the flagged point. Thus a new pair needs nothing else from the old order.

## Data and signed coefficients

Use vertex records containing unary and diagonal facts, subformula bits, saturated counts, and incoming and outgoing positions for the foreign successors. Each position can be absent, unmarked or marked. The [table rules](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/tables.md#records-for-partial-tables) process all facts on one unordered pair together. In particular a query involving the visible comparison or $J$ uses their actual values on that same pair. A record also has a flag for the old maximum, used only by the algorithm. Sort by flag first, unflagged records before flagged ones, then by a fixed ordering of the remaining data.

The [endpoint sign](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/signs.md) works as follows. Each marked foreign arc $`a\to b`$ of symbol $i$ contributes the two tokens $`(a,i,\mathrm{out}),(b,i,\mathrm{in})`$ in that order. Sort by **numeric label**, symbol, then direction with outgoing first. This sorting order is independent of $`\prec`$. For the concatenated word $W$ let $`I(W)`$ count inversions. Give a partial table weight

```math
 w(W)=(-1)^{\lvert W\rvert/2+I(W)} .
```

Any ordering of the whole arcs gives this weight since two blocks of length two cross evenly. Tokens are distinct by the degree bounds. Write $`d(r)`$ for the number of marked tokens of a record $r$. Only foreign arcs have tokens.

For any specified record word in numeric label order, a coefficient means the sum of these weights over partial tables realizing **that word**, not a histogram total. Include the actual visible order in the sum. At a complete prefix of length $m$, let $`H_m`$ denote these coefficients with exactly the maximum flagged for $`m\ge1`$. A complete prefix has exposed every pair on $`[m]`$. Completion tests, including whether the arcs span, are deferred until the target size.

A permutation of the labels permutes the possible visible orders along with all the ordinary data and foreign arcs. The flag follows the actual maximum. The old counts do not depend on the order in which the pairs were exposed. Hence permuting the vertices is a bijection between the corresponding sets of tables. For an exchange of two consecutive numeric labels with records $`r,t`$, exactly the comparisons across their two token blocks change. The multiplier is $`(-1)^{d(r)d(t)}`$. This is the same [adjacent law](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/Tokens.lean) as without a comparison.

Thus we can store $`H_m`$ only on sorted words. In a lookup sort stably and multiply by $`(-1)^b`$ where $b$ counts the inversions between odd records. Two equal odd records in one sortable interval force zero by bringing them together and exchanging them. In particular we may store a word with its maximum flag at the last label, even when a lookup needs the flag elsewhere.

## Append one greatest point

Start with the empty coefficient $`H_0=1`$. For the step from $m$ to $`m+1`$ write $`v=m+1`$. During this step fix $v$ as the new visible maximum. Keep the old flag on the previous maximum throughout the step. There is none if $`m=0`$.

At stage $j$ expose all pairs within $`[m]`$ and just the pairs $`\{a,v\}`$ for $`a\in[j]`$. Let $`F_{m,j}`$ denote the resulting signed coefficients with the new vertex kept separate. Sum over all orders on $`[m]`$, extended by $v$ at the end. A table includes only the ordinary and foreign choices made up to this stage. Its counters use only exposed pairs and diagonals. Independent permutations of $`[j]`$ and $`\{j+1,\dots,m\}`$ preserve the exposure pattern and carry the visible order with them. So the signed lookup just proved applies separately to these two intervals, leaving $v$ in place.

1. At $`j=0`$ use $`H_m`$ on the old word. Require a valid new record initialized from its unary and diagonal data. Both visible relations are false on the diagonal. There are no new tokens.
2. For $`j=1,\ldots,m`$, expose $`\{j,v\}`$. At a target word $z$ sorted in the two new intervals, enumerate the two predecessor records and the ordinary and foreign diagram of the new pair. On this pair $`j\prec v`$ always holds and $`J(j,v)`$ holds exactly when the old flag is at $j$. Both reverse facts are false. Do not guess these four bits. Update the two counters for each quantified occurrence in their respective argument orders, and the incident positions of all the foreign symbols. Retain exactly the choices giving the target. The flag stays fixed.
3. Write $y$ for the predecessor word, $`T(y)`$ for its labelled token set and $D$ for the new tokens listed in arc pairs. Each retained choice contributes

```math
 F_{m,j-1}(y)\,(-1)^{\lvert D\rvert/2+I(D)+\sum_{t\in T(y)}\sum_{e\in D}[t\gt e]} .
```

Use signed sorting in the **previous** intervals $`[j-1]`$ and $`\{j,\ldots,m\}`$ for the lookup only. Compute the cross inversions on the original labels of $y$. The exponent counts new marks and all new inversions. It is independent of which history produced $y$. Deleting the last diagram from each history gives a unique predecessor even if some counters saturated. All histories in one predecessor coefficient admit exactly the same local extension choices. In particular, a subtotal of zero cannot conceal a contribution needed later.

## Change the flag

The step above only covers orders whose greatest vertex has label $v$. This suffices to compute **every stored value** of $`H_{m+1}`$, since its sorted words have the flagged vertex last. For a target sorted word strip the new flag, writing the old data as $`r_1,\ldots,r_m`$ and the new vertex data as $u$. These are the updated records after exposing every pair. The old prefix is sorted by data alone. Write $r$ for this prefix and $`r_{\widehat h}`$ for it with entry $h$ deleted. For $`m\ge1`$ we have

```math
 H_{m+1}(r,u^\star)=\sum_{h=1}^m (-1)^{d(r_h)\sum_{\ell=h+1}^m d(r_\ell)} F_{m,m}(r_{\widehat h},r_h^\star,u).
```

Here $`\star`$ denotes a flag. For $`m=0`$ put the flag on the unique vertex without a sum.

Indeed the old maximum occupies exactly one label $h$ in each history. The direct contribution has its old flag there. Moving the tagged record to the end of the old interval crosses precisely the later old records, yielding the displayed sign. This is a lookup on a sorted old interval, with the new vertex still separate. Use token counts **after** the insertion. Every possible old label contributes once, even if several have identical data. The wrap-up requires neither an extra choice of new maximum nor a factor of $`m+1`$. For a different maximum label use the signed symmetry of $`H_{m+1}`$.

[LastFlag.lean](LastFlag.lean) proves the formula for the sum over positions from the adjacent law, as well as cancellation at equal odd records. [prefix_test.py](prefix_test.py) compares both sides on explicit marked histories.

## Return to the fixed visible order

At $`H_n`$ perform the logical and spanning tests, with the latter implemented by signed cancellation. All surviving terminal words have only even records. For each such sorted word $z$ let $`c_r`$ be its multiplicities, **including** the flag in the record type. The all-orders total is

```math
 A_n=\sum_z \frac{n!}{\prod_r c_r!}\,H_n(z).
```

Here the flagged record has multiplicity one and its label is free. This is the only step multiplying by the number of distinct words. Each intended table has a unique maximum and a unique consistent logical expansion.

For any fixed visible order, ranking its vertices gives a bijection with the natural-order instances on $`[n]`$. Transport all the ordinary facts and foreign paths together, including both evaluations of a disagreement. The genuine visible successor is transported automatically. Thus the desired count is $`A_n/n!`$, an exact division. This uses freedom to sum over the ordinary tables and the foreign successors. It does not assume that two different ordinary bases have the same number of true first traversals. No partial coefficient was divided by an orbit size.
