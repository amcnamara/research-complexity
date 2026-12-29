# Fit a smaller switched chain into selected rows

Let $n$ be the physical chain parameter, $`M=2^m`$ with $`m=\lceil\log_2(8n)\rceil`$. Write $N$ for a power of two with $`2^{24}\le N`$ and $`4096N\le n`$. A logical chain of parameter $N$ has $`M'=8N=2^{m'}`$ positions. Set

```math
h=m'+11,\qquad B=2^h=2048M',\qquad
W=\left\lfloor m/h\right\rfloor M/B. \qquad (10)
```

We give $W$ disjoint choices of a window within **each** physical link. Choose any one window independently in each of the first $`N+1`$ links. We will represent every physical raw variable by a constant, a logical raw variable or its complement, with the following properties.

1. Only raw wire sites in the chosen windows can use logical wires. All other sites, including all activities, use only constants or logical activities.
2. On any assignment of logical activities and any legal routing of the logical switches from their input words, all physical clauses hold except possibly at the first switch row after a chosen window. On fixing a complete failed pattern at that row one fixes a complete logical comparison mismatch, or the pattern is impossible on the represented assignments.

The claims apply before the physical two-bit lift. Every physical raw site still gets its own independent, uniformly chosen pair conditional on its value in the later argument.

## Windows in the fixed wiring

Use the direction convention of [the batch construction](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. In the first $m$ rows of a copy the successive directions are $`0,\ldots,m-1`$. At direction $j$ the abstract labels of the two inputs and of the two outputs form the same pair differing in bit $j$. This is just a relabelling of [the fixed ports](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.py#L37-L44) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Specifically, after $j$ splits, the consumed low bits occur in reverse order at the front of the physical index, with the remaining bits in ordinary order. The middle switch acts in place on the last bit. The remaining rows undo the splits.

Use only the second of the 512 physical copies in a link for the windows. Divide its first $m$ rows into consecutive sets of $h$ rows, dropping a short remainder. In each set fix every label bit outside its $h$ active directions. This selects $B$ positions and all their switches in the set. The resulting window consists of the raw **outputs** on these positions in the $h$ rows, including the last row. There are $W$ disjoint sets of sites. The inputs of its first row are exterior sites. There are whole unused copies strictly before and after any selected window, and a switch row immediately after it.

## A path through 1025 groups of positions

Index the $h$ active bits by ten low tag bits, then $m'$ data bits, then a single high tag bit. A lane means all $M'$ data positions at one fixed pair of tags. The data rows are a single sweep in increasing data direction. Use the binary reflected Gray path

```math
g_j=j\mathbin{\mathrm{xor}}\lfloor j/2\rfloor,\qquad
0\le j\le512,\qquad p_j=j\bmod2.
```

These ten-bit values are distinct by decoding successively from the highest bit. Consecutive values differ in one bit, since the trailing ones and the next zero that change in the increment cancel in pairs except for the highest changed bit.

For $`j=0,\ldots,511`$, traverse the data rows upward in lane $`(g_j,p_j)`$ and then downward in $`(g_j,1-p_j)`$. Join them at the top high-tag switch, separately for each data position. At the bottom join the returning lane to $`(g_{j+1},p_{j+1})`$ at the low-tag switch for the one differing bit. Go straight on all other low-tag rows. The last such join leads to the final lane $`(g_{512},0)`$, traversed upward without changing data. Every lane occurs only once. A top join uses a different pair each time. A lane has at most one bottom join, so these pairs are disjoint even though they occur at different heights in the ten low rows.

Each up-and-down pair implements one complete logical Beneš network. Use the upward data sweep for $`0,\ldots,m'-1`$. Skip the first direction on the way down by keeping the same data values, then use $`m'-2,\ldots,0`$. The logical input is on the bottom of the initial lane and the actual routed output is on the top of the last straight lane.

## Values on the physical wires

Use the logical value on upward segments and its complement on downward segments. This is a substitution of Boolean variables in a constraint graph. No physical routing instruction has to carry information backwards.

* A data switch on a descent has the complemented logical outputs on its lower side and the complemented logical inputs on its upper side. Equality of their sums follows by subtracting both logical sums from two. This includes coincident values and the skipped row.
* At a top join the two physical inputs have values $x$ and $`1-x`$. Put constants zero and one on the two outputs. At a bottom join the two physical outputs are $`1-x`$ and $x$. Put constants zero and one on its two inputs. The two appearances of $x$ here use the same logical coordinate.
* Carry these constants straight to the appropriate boundary through any unused tag rows. Carry the data or complemented data straight from the joins to the data rows. All nonjoining tag switches can preserve their two values separately, even when the other port belongs to a different join. Inactive lanes use zeros. At the last high-tag switch in the exit lane pass the logical output and the other lane's zero straight through.

Thus each side needs $`512M'`$ constant ones in addition to its one data word. At the lower face that data word is the logical input. At the upper face the actual data word is the logical routed output $`\widehat Y`$. Prescribe the intended upper face by putting the logical target $Y$ there instead. The two faces at the top differ only at the logical comparisons. All interior assignments use individual logical sites, their complements and constants. In particular a turn never needs a test on a whole word.

## Fit the exposed ends to the chain

In physical activity layers one through $N$ use $2N$ logical activities and set exactly $`n-N`$ of the other positions to one, the rest to zero. Fix every later layer to a word of $n$ ones among $2n$ positions. Make the first $N$ physical links implement the main logical links. Use physical main link $`N+1`$ for the logical terminal link.

| Physical link | Data word at the lower face | Intended data word at the upper face | Constant ones left on **each** side after reserving the data word, before joins |
|---|---|---|---|
| First | $`2N+1`$ ones | Doubled first activities | $`2(n-N)`$ |
| From 2 through $N$ | $N$ ones and previous logical activities | Doubled new activities | $`2(n-N)`$ |
| $`N+1`$ | Last logical activities | $N$ ones | $`2n-N`$ |

All words are padded with zeros. The table follows by matching individual variable occurrences, including both copies of each target. For the terminal simulation the physical input has $n$ permanent ones and $`n-N`$ other fixed ones. The physical target has $2n$ fixed ones. On each side there are at least $`512M'=4096N`$ available ones. The remaining ones after the joins fit in $`M-B`$ bypass positions since $`M\ge8n`$ and $`B=16384N\le4n`$. Put the same bypass pattern on both faces and go straight through the window rows there.

Match the input list to the lower face by a fixed permutation using a whole earlier copy. Match the intended upper face to the target list by a fixed permutation using a whole later copy. Existence follows from the [permutation routing argument](https://github.com/amcnamara/research-complexity/blob/225ec90248080657951072f4737a76a0d2d15358/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md#fixed-switches). The two permutations match **names and constants**, so neither depends on the word values. Use straight choices elsewhere. Every subsequent physical link has equal fixed endpoint counts and can be filled by an actual permutation.

Use the intended word for the suffix starting with the outputs of the very first switch row after the window. Its inputs are still the actual word from the window. If a fixed local pattern there violates the count, at least one actual input differs from the intended input recovered by inverting that switch's fixed setting on the two fixed outputs. Bypass and join constants cannot differ. At a differing exit position the fixed input and intended value thus fix $`\widehat Y_a\ne Y_a`$, including the case of a repeated target or a constant target. Select the first such position. No union of sources is needed. A count error of two forces two differences, either one sufficient. All later switches and every physical final comparison are correct by construction.

This verifies both properties. The position of a chosen window in one link imposes no restriction on the choice in the next, since the shared activities have already been identified and both external permutations can be chosen separately.
