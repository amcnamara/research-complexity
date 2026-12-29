# Shared monotone tests of ambiguity on an interval

**PRIOR · compare · candidate.** Keep the [fixed experiment](regions.md#fixed-installation). The following positive circuit admits adjacent unresolved regions and an input-dependent set of singleton sites that separate them. It rejects **all** of $V$ within the interval. It needs neither reference outputs nor a mask naming a solution. It uses near-linear size at sublogarithmic widths under a local restriction on the positives. One selector and one set of tests work across all intervals. The same raw inputs feed the reviewed pair.

## What the circuit promises

Fix the tuple positions of interest at each of the $N$ sockets in advance. These may be all $q$-ary tuples, all binary tuples, or just zero and unit tuples on a prescribed subgraph. All other permission positions may vary without restriction. Include all $D$ pinned ones in every acceptance test. Ignore pinned zeros as constraints. Allow either ordinary coherent rows or the full odd marginal model of [the placement](regions.md#fixed-installation) on the chosen tuples. Every global solution using these positions puts the raw word above a successful image.

Call a socket ambiguous if at least two of its chosen positions are enabled. Let $b(S)$ count ambiguous sockets in $S$. In the interval $`[a,a+w-1]`$, take integers $`1\le w\le t\le N`$. At a word of actual raw weight $z$, the circuit accepts **exactly** if the pins and global solution pass and

```math
 z-b(S)\ge a+w-t\qquad\text{for every connected set of }t\text{ sockets }S .\qquad (1)
```

The connectivity graph can include all logical edges. At success every such set has at least one singleton. At the bottom weight it suffices to have $w$ singleton sites in each such set. There can be a linear number of ambiguous sites. All permissions at an ambiguous site may be enabled. There is no total edit bound.

**Why (1) suffices.** The upper endpoint forces $b(S)\le t-1$. Any connected set of at least $t$ sites contains a connected set of exactly $t$, by growing a tree. So every component induced by ambiguous sites has size less than $t$. Make one positive test for each connected set of sizes one through $`u=\max(1,t-1)`$. Require compatible local strings on that set and its immediate neighbors, checking all edges within their union. Use an OR over legal choices and an AND of their local table bits. Each socket must have a nonempty list by the singleton tests. At a nonambiguous site there is then only one possible local string in either model. For each component use the test on the component. Its boundary consists only of unique sites. The choices agree on all overlaps and all edges between unique sites pass the singleton tests. This gives a solution. A global solution passes every such local test.

This gluing is the [earlier connected-component construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/alice.md#quantitative-extension). There one NOT of the existence of a large multiple component suffices on **all** weights. Here the acceptance test itself must be monotone on the given interval so it can be combined with other alternatives. The stronger [local excess argument](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md) permits large sparse components with one NOT and a different size bound.

## Share all the guards

The counts in (1) admit positive circuits. Sort the chosen input positions at each socket in descending order. Use a comparator made of OR and AND. Keep **every** sorted position and every untouched raw port. The multiset still has sum $z$. The second bit of the sorted list is the ambiguity bit, padding a short list by zero if needed. The designated second bits occupy distinct positions, adding at most $2N$ zero slots. For a single $S$ omit precisely its second bits before testing the threshold. Sorting the entire remaining list separately for each $S$ would pay for the same background many times.

Color the connected $t$-sets in advance so that intersecting ones have different colors. A socket belongs to at most $`9^{t-1}`$ sets, by a visiting walk on a spanning tree of length $2(t-1)$ starting at that socket. Greedy coloring uses at most $`1+t9^{t-1}`$ colors. For one nonempty color do the following.

1. Sort the designated second bits within each set of this color to obtain the unary digits of its load $b(S)$. These lists are disjoint.
2. For each unary level sort the bits of that level across all sets. Omit the first sorted bit. Its value is one if and only if some load reaches this level. Thus precisely $`\max_S b(S)`$ ones have been omitted, with the maximum taken over the color.
3. Combine the remaining sorted bits with all positions that did not participate in step 1. Sort once. The output is the unary representation of $`z-\max_S b(S)`$. Its cut at $a+w-t$ checks (1) for this whole color.

No copy of an overlapped input is subtracted twice. Only fixed wires are omitted. Coordinatewise AND of these final unary counts supplies all thresholds across all colors. For a shorter last interval use its own number of weights in (1). Negative or zero cut indices mean true, indices above the array mean false.

## Total price and scale

Sort a length $m$ by padding to $`2^j`$, $`j=\lceil\log_2 m\rceil`$, and using [Batcher's bitonic network, Figures 6–7](https://doi.org/10.1145/1468075.1468121). At $`j(j+1)/2`$ layers with $`2^{j-1}`$ comparators per layer it costs $`2^j j(j+1)/2`$ binary gates. Empty and singleton arrays need no gates. The total length of the arrays in each sorting step of a color is $O(P)$. Padding and discarding trailing zeros preserve the count. Thus all guards cost $`O((1+t9^{t-1})P\log_2^2(P+1))`$.

For alphabet size $A$ as in [the two local models](regions.md#fixed-installation) include the local tables at cost $`H_0`$. A simultaneous test on at most $4s$ sites costs at most $`4s A^{12s}`$ gates, including all possibilities on unused incidences of boundary sites. Including the pins and conjunctions, an upper bound for the entire monotone part, **shared over all starts**, is

```math
 H_0+D+O\left((1+t9^{t-1})P\log_2^2(P+1)\right)+N\sum_{s=1}^{u}9^{s-1}(4sA^{12s}+1) .\qquad (2)
```

A single interval requires zero NOTs. For the full range choose all raw buckets of $w$ weights from zero, feed the selected cut of (1) by masking and OR, and keep the local gates once. To retain both reviewed outputs, refine the reviewed buckets as in [the one-price return](paths.md#one-price-for-the-pair-and-both-closures), using each actual subinterval length. At most $R$ original flag restoration gates, $2R$ gates to select the guarded cut and two final gates suffice beyond the selector and the pair. The selector costs at most $`P(P+1)+4(2^k-1)+k`$ with $`k=\lceil\log_2 R\rceil`$. The pair remainder costs $`O(P^{7/2})`$. With the resulting bit $G$, $`F_-\lor(F_+\land G)`$ rejects all of $V$ and accepts all of $U$ outside $Z$ and the covered positives inside $Z$. The circuit makes no assumptions on the rank, markers or order of tests supplied from outside.

Take $t=2w$. The monotone cost (2) is $`P^{1+o(1)}`$ at $`w=o(\ell)`$. At $`w=\lceil c\ell\rceil`$ it is at most $`P^{1+2c\log_2(9A^{12})+o(1)}`$. Choose a single fixed $`c\gt0`$ with $`2c\log_2(9A^{12})\lt 5/2`$. Both that choice and $`w=\lceil\sqrt\ell\rceil`$ fit with the selector and pair at $`O(P^{7/2})`$, eventually below $P^8$. They use respectively $`\ell-L+O(1)`$ and $`\ell-L/2+O(1)`$ NOTs. These are restricted guarantees at all large orders. A single restricted test across all weights can already use the earlier one-NOT method. The role of (2) is positive composition, including OR over many different sets of relevant positions on an interval. For $J$ arbitrary choices, multiply the monotone cost by $J$ and add at most $J$ further OR gates to combine the flags on a fixed interval. Across all subintervals budget $2RJ$ for selection. For example $`J\le P^3`$ still fits at the displayed choices with the same selector.

A simpler variant requires at least $a-N-h$ enabled raw positions **outside** the chosen lists. There are then at most $N+h+w-1$ inside. With nonempty lists, at most $h+w-1$ sites are ambiguous. Run the same local tests through $`\max(1,h+w-1)`$ and replace (1) by that one exterior threshold. Every positive witness with at most $h$ extra chosen positions passes, irrespective of extra permissions off those lists.

## Verification

[Exposure.lean](Exposure.lean) proves unary counting, the maximum removed by the level tests, the exact threshold equivalence and the two interval implications. Each report uses only `propext`, `Classical.choice` and `Quot.sound`. The comparator implementation, disjoint coloring and gluing are hand proofs.

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions
python3 -B "$ticket/overlap.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Exposure.lean")
```

Use [the pinned toolchain](regions.md#checks). On the four-cycle [overlap.py](overlap.py) checks all 17-bit inputs, including a free exterior bit, with three or four chosen positions per socket and both row and odd semantics. For every size and threshold it compares the shared computation with omitting each set independently. It also tests the one-NOT alternative and the single exterior threshold at $h=2$. Each model and mask used 1,256,967 word and interval comparisons. In the three-position row case 25,856 accepted comparisons were outside the simpler exterior test. Gate counters concern the finite test networks only.
