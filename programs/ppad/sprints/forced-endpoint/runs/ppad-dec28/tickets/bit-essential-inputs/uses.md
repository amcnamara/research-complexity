# Physical use in each direction

Here is a separate consequence on a larger set of old graphs. Suppose $`n=O(m)`$ and require the same [exact subdivision conditions](width.md) on all source-valid acyclic blue-endpoint prints of the [fixed essential template](template.md), still with paths of length at most two. Allow many detached paths. One fixed literal layout must cover the different **name** choices. If $L$ counts all old printed bits, then

```math
          \#\{\text{old positions failing to occur in both maps}\}
                        =O(L/\log\log m).
```

In this formula a position is counted as a failure if **either** map omits it. Multiple occurrences with either sign are allowed. Count one physical printed position for every use, regardless of how many named inputs subsequently read the same vertex coordinate. No comparable claim for the reverse direction on just three old edges is needed for [the width theorem](width.md).

## Many address pairs, with the same truth tables

This adapts the [paired test](../bit-linear-subdivision/control.md#many-independent-name-choices) and [arbitrary-copy count](../bit-linear-subdivision/bounds.md#4-what-if-the-printer-repeats-bits) at `dd920eac518286780f7b67a218f8b4541a422786`. We use smaller batches so the same truth vectors also admit the width tests. There are more batches, which matters when counting the repeated positions.

In one batch take $`s=2^k`$ distinct indices of $U$, one old map and one column in that map. Choose any perfect pairing of these indices. Turn on block five of the template as follows. At each index $j$ there change the successor from $`t\land z`$ to $`t\land j`$. The return remains $`C(j)`$. Thus at tag zero these bits are all forced zero. At tag one they agree across a mutual edge and can be an arbitrary binary string $x$ of length $s$ before testing the flag.

Each selected row can independently name any cell of that block using its chosen column. Let $`A_i`$ be the low $k$ digits of the name. Use the following wiring.

- If the old map is the successor, use NOR of the selected bit and a zero anchor on the required side of the block. Take $`P_i=t\land i`$. At tag one this gives value $`\neg x_{A_i}`$ on both words.
- If it is the predecessor, use AND of the selected bit and the low or high tag copy. Use a separate relay $l$ for each $i$ as in [the two-digit test](template.md#two-chosen-digits-any-two-rows), with $`S_i=\mathrm{NOR}(l,z)`$, $`S_l=\mathrm{NOR}(i,z)`$ and $`P_l=t\land l`$. At tag one the two values at $i$ are both $`x_{A_i}`$.

Use the $`s/2`$ successor XORs in block seven on the paired data, then its $`s/2-1`$ successor ORs as a binary tree. Each tree row copies itself with $C$ in the predecessor. Take $`S_f`$ to be the XOR of the root and $z$. Keep $`u=z`$ in $`S_r`$. These settings change only names. All pairs of tree arguments are distinct, and the flag sees an index distinct from its anchor.

At tag zero every selected index and relay has departure zero and arrival one. The XORs on their departure data are all zero and the remaining tree is forced zero. Hence the common source edge and all source equations persist. At tag one, once $x$ is specified the selected data, relays, tree, flag and remaining bits are forced in that order. The only remaining test for the two path edges is that the flag passes. This happens precisely when some pair reads different bits of $x$. The middle data agree, so each passing $x$ gives just one blue–red–blue path. Distinct strings give disjoint paths. All other words are isolated by the same forced equations.

When every paired address agrees, the source edge is the whole nontrivial graph. Otherwise one can assign different values to the two different addresses of some pair. At least one detached path exists. This gives the same strict crossing shortfall on the source path as the earlier comparison, with the exact same tables in all batches and pairings.

## Why the terminal labels must differ

The [two-position comparison](width.md#2-force-digits-and-concentrate-many-fields) works for $`n=O(m)`$ and shows that at most $`O(\sqrt m\log m)`$ digits are absent from $F$. No digit in these batches can be absent from both maps. Indeed switching one such digit in that comparison could never create the required difference in available source crossings.

Consider the digits in this batch absent from $G$ and occurring in at most $`b_0`$ different records of $F$. Each has a nonempty set of such records, its support. For a given pairing of addresses, colour the successor **records** with two colours. Select pairs of corresponding digits whose supports lie entirely in opposite colours. Let $g$ count the selected pairs. Set the bits of each selected pair equal but choose their value independently, and set all remaining low digits in the batch to zero. Every other old bit is fixed. These $`2^g`$ settings have the same $G$ and all crossings on the source path.

Suppose two different settings had the same terminal word. Traverse the two paths backwards with $G$ from that word. At each step through the shorter path, both successor maps return the previous word. Thus any mixture of their whole successor records preserves that segment, which ends at zero with the full crossing total. Taking one colour from each setting gives a legal print. Every varying digit has all copies in one colour and no copy in $G$. A selected pair on which the settings differ is now unequal. This requires a detached path and contradicts the surviving segment. It does not matter whether the original terminal is still terminal. This is the backward use of [the segment lemmas](../bit-linear-subdivision/Segments.lean) at the same pin.

The terminal words are therefore all distinct, so $`g\le n`$. For two disjoint supports of sizes $`d,e\le b_0`$, a uniform record colouring separates them with probability $`2^{1-d-e}\ge2^{1-2b_0}`$. Hence a pairing has at most $`2^{2b_0-1}n`$ unordered same-level digit pairs with disjoint supports. This step counts arbitrary repetitions in each record only once for the purpose of separation.

## Sum over the smaller batches

Write $A$ for the number of digits under consideration in a batch, $`a_j`$ for their numbers at each digit level and $`l_v`$ for their numbers within each successor record. Use all $`s-1`$ nonzero XOR shifts to pair the $s$ indices. Every pair of different indices occurs exactly once. Count ordered pairs of digits at a common level. Those that share a record, including identical digits, are covered by the sum of squared record loads. The disjoint ones are covered by the shift count. With $`C=2w+O(1)`$ the record length, we have $`l_v\le C`$ and $`\sum_v l_v\le b_0 A`$. Thus

```math
 \begin{aligned}
 A^2&\le k\sum_j a_j^2
       \le k\left(\sum_v l_v^2+4^{b_0}(s-1)n\right)
       \le k\left(b_0 C A+4^{b_0}(s-1)n\right),\\[0pt]
 A&\le kb_0 C+2^{b_0}\sqrt{k(s-1)n}.
 \end{aligned}
```

The last line follows by squaring $`A-kb_0 C`$ when positive. The [incidence estimates](../bit-linear-subdivision/Mass.lean) at the same pin apply here.

Cover $U$ by batches of size $s$, filling the last one with other distinct indices if needed. Use both old maps and both columns. This gives $`O(m/s)=O(\ell^{1/4})`$ batches. For $`b_0=\lfloor(\log_2 k)/4\rfloor`$, the low-multiplicity bound summed over all batches is

```math
  O\!\left(\ell^{9/4}\log\ell+m\ell^{7/8}\right).
```

Higher multiplicities are charged **once globally**, at most $`nC/(b_0+1)=O(m\ell/\log\ell)`$ digits missing from $G$. The positions outside these batches, including the other name digits, auxiliary records and metadata, cost $`O(m\ell^{3/4}+m\log\ell)`$. Combining with the omissions from $F$ proves the claimed bound since $`L=4m\log_2m+O(m)`$. The two-direction use requirement alone gives a weaker length bound than the width calculation.

## Verification

[Batches.lean](Batches.lean) proves the address witness equivalence and the two-colouring count given the per-colouring terminal cap. The latter uses an injection saving overwritten colours of a pair's supports and counting both orientations. Both reports use `propext`, `Classical.choice` and `Quot.sound`. The printed template, graph interpretation and combination over batches are hand arguments.

[batch.py](batch.py) exhausts all $`4^4`$ address assignments for four chosen rows, all three pairings, both maps and both columns using [the same printed fixture](template.py). The four witness bits are varied in addition to the original tail choices. All $`3{,}072`$ graphs agreed with the explicit list, including $192$ assignments with just the source edge and $`60{,}672`$ mutual edges across all prints.
