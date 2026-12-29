# Matching the persistent-list price on the independent edges

The loss in [the adaptive test (12)](channels.md) can be attained on its own independent edge domain. For any fixed integer $`C\ge2`$ and $`1\le u\le c_C\ell`$, one raw circuit gives at every test word

* a nonempty set of live names among $`J=2^{O_C(u)}`$ possibilities,
* a nonempty Cartesian product of retained edge choices for each live name, respecting every pin and ambiguous on at most $`n/C+u`$ edges, and
* persistence of the live bits and choices at equal NOT record.

It uses $`\ell-\log_2 u+O_C(1)`$ NOTs and $`O_C(P^5)`$ total gates. Choose $C$ large enough to make the ambiguity as small a **fixed** linear fraction as desired. This gives the midpoint at $`u=\lceil\sqrt{\ell}\rceil`$ and the rival upper at $`u=\lfloor c_C\ell\rfloor`$, for this restricted test. It can also return [the mixed decision](readout.md) jointly at this price. The upper uses the fixed independent edge domain $W$ for its extra outputs. The mixed decision still requires no identification of the tasks. There is no claim of small ambiguity on the rest of the graph.

## A count for each group without announcing a vector of counts

Let $o$ be the number of open edges of $E$. Determine permitted bit values at an edge by OR over enabled stars at one endpoint. On this test domain these are exactly its permitted values. An AND of the two bits detects openness. Use the ordinary shared rank $`r=\lfloor o/u\rfloor`$, and put $`H=n-ru`$. Partition $E$ into $`g=Cu`$ groups as evenly as possible. Let $`n_i`$ be the group size and $`p_i`$ its number of pins. We do **not** compute the $`p_i`$ as binary numbers. We have

```math
 0\le H-\sum_i p_i\lt u .
```

Consider integer vectors $`p_i\le c_i\le n_i`$ with $`\sum_i c_i=H`$. At least one exists by distributing the slack. Two such vectors have difference of sum of absolute values at most $`2u`$. We need only give different names to such nearby vectors.

Here is a fixed coloring computed by a small table. The number of nonzero integer differences of sum of absolute values at most $`2u`$ is less than $`M=2^{g+4u+1}`$ by counting the nonnegative magnitudes with a slack coordinate and the at most $`2u`$ signs. Choose weights $`w_i`$ independently from $`1,\ldots,M`$. For each nonzero difference, conditional on the other weights, a weight at a nonzero position has at most one value making the dot product zero. By the union bound there are fixed weights avoiding every such zero. The color is

```math
 \sum_i w_i c_i\ \bmod J,\qquad J=2uM+1 .
```

The difference has absolute dot product at most $`2uM`$, so two distinct allowable vectors at one input get different colors. This construction concerns small integer count tables only. Choose $`c_C\gt0`$ small enough that $`J\le P`$ eventually.

## Positive computation after the rank

Use all threshold bits for group open counts. The test for $`p_i\le c_i`$ is at least $`n_i-c_i`$ opens. Make a table indexed by prefix length, total up to $n$ and color. Start at zero total and zero color. For each group and every $`c_i`$ from zero to $`n_i`$, pass the old entries by AND with this test to the new total and the predetermined new color, taking ORs at coincidences. Overflow in the total is discarded. This costs $`O(gP^2J)`$ binary gates for **all** final totals.

Repeat the table forcing a specified $`c_i`$ in one specified group. With at most $`n+g`$ copies this costs $`O(gP^3J)`$. Select the total $H$ in every final table using the same rank flags. The main table gives the live bit for each name. The forced tables indicate all its group counts, with **exactly one** per group on a live name, by the color separation. These flags are computed, not supplied.

For an edge $e$ in group $i$ retain its available zero on every live name. Retain its available one on a live name with group choice $`c_i`$ only if the open count **omitting that edge** is at least $`n_i-c_i`$. OR this rule over the forced tables with the corresponding count flags. If pinned, the sole bit is always retained. At an open edge in a tight group only zero remains. A slack group may keep both. Fewer than $u$ groups have slack, so at most $`u\lceil n/g\rceil\le n/C+u`$ positions can vary. Taking independent choices gives a joint feasible assignment on $W$. Each is extendible there even when some pins are one. All the omitted counts cost $`O(P^3)`$, and producing all live bits and lists is within the same total bound $`O_C(P^5)`$.

Only one flag selector uses NOTs, on the $`1+\lfloor n/u\rfloor`$ rank values. Raw bits and threshold tables are positive. The selected rank is fixed on a record, so every output bit persists upward at equal record. The same proof works if one adds the ranked computation in (9) by [selecting their sum once](../l3-merge/merge.md#recover-the-sum-and-pay-once-for-each-physical-gate). That rank range is $`O(P/\ell)`$, the combined range is $`O_C(P/u)`$, and both summands are increasing, hence individually fixed at comparable words of the same summed rank. The summed cuts and recovery use $`O(P^3)`$ gates even by direct enumeration. Here $W$ is bridgeless with minimum internal degree two and contains no guest anchor. Its unused crossings stay zero, so no path from a selected anchor can enter it. Thus (9) continues to decide the mixed signs with these independent edges and pins, including the two generated closures by monotonicity. The extra ambiguity guarantee is only for the test words.

## First missing implication

The independent groups put **no constraint on simultaneous choices across groups**. For general raw lists a loose count is not exact, and a local choice may fail to extend. For example, two sites requiring equality of two edge bits admit both values at each, but retaining the default zero at the first can fail when the second is forced one and the first appears open. The default step here would need a joint argument.

More generally one can use the same table at fixed raw weight interval, with the number of missing ports playing the role of the pin count. On a tight group, omitted counts recover every complement. On a slack group, both signs can appear where an input is one. A sufficient strategy would have a positive continuation for every possible set of fewer than $u$ slack groups, using both signs outside that set and only raw inputs within it. Require all those continuations at a live color. On positives the extra signs can only help. On negatives use the continuation for the actual slack set, with exact exterior signs. There are at most $`2^{Cu}`$ slack sets. One would still have to budget every copy and prove the continuations. The [support obstruction](support.md) tests requiring correctness with one group hidden **uniformly over the entire disagreement**. It is important to distinguish that demand from one valid only on an indicated short interval with the other counts known.
