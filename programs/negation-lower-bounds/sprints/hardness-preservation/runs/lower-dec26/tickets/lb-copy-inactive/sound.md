# One map that accepts every logical yes input

This argument uses the [same physical graph](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) and the [same designated sites](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names). Here each copy checks the supplied records locally. This second positive map must be safe on **every** logical matchable input.

## Claim

In each $`r\times r`$ logical torus multiply both coordinates by [the fixed unit](separation.md#boxes-with-no-short-translations) and divide each resulting coordinate into consecutive intervals of length $`a=\lceil J\rceil`$, allowing a shorter final interval. Take the Cartesian product boxes from these intervals. Call a system separated if **all vertices**, including interior vertices and vertices on different paths, occupy different boxes within each copy. Use simple paths of lengths between 1 and $`L=\lceil C_0 J\rceil`$. We do not require a global path count here.

There is one $`O_\delta(h)`$-gate positive map to the physical slots with the following properties.

1. It accepts on **every simultaneous logical yes input**, without any promises on its controls, sites, number of high flags in a row or discarded inputs.
2. In any subset of copies and for every separated system there, there are ordinary flags making both the logical and the physical answers the prescribed product of endpoint disjunctions on **all sites**. The same flags work in any combination with **arbitrary accepting assignments on every other copy**, including assignments requiring sites. The flags in each participating copy depend only on its own paths.
3. The assertion of physical correctness in item 2 persists on **every** ordinary word between a programmed word and any coordinatewise smaller realization of the same site function. More generally, correctness holds on any smaller realization and on positive words by item 1.

[The cut proof](separation.md) shows that using just this family of experiments preserves the obstruction (15), for all permitted sparse exclusions. Thus the ability to reject with all inactive sites high and the requirement to accept all yes inputs can coexist with the cut bound at linear size. The promise on which negative words are tested remains essential to this conclusion.

## Local conditions for rejection

In each copy work with the old labels before splitting. For every site $v$ use five distinct labels there, denoted by $`R_v,P_v,I_v,A_v,B_v`$. The designated site arc is $`A_v\to B_v`$. An accepted input always has a permutation of the old labels using only present external edges. Indeed each split path has one more port than links, hence uses exactly one external edge in a perfect matching, even if internal flags are missing. This also applies if a directed pair has several colors. Padding is separate.

For a label $x$ and a short list $Y$, let $`E(x,Y)`$ be the OR of **all** external slots from $x$ to labels outside $Y$. Use the following records and their signals, where $w$ is any unit neighbor of $v$.

| Record | Signal |
|---|---|
| Start at $v$ pointing to $w$ | $`E(R_v,\{A_v,P_w\})\lor E(A_v,\{A_v\})`$ |
| Continue at $v$ pointing to $w$ | $`E(P_v,\{P_v,P_w\})`$ |
| End at $v$ | $`E(P_v,\{P_v,A_v\})\lor E(A_v,\{A_v\})`$ |

Compute all possibilities, even at sites whose records are never used. Each label's external list is scanned a bounded number of times, so this costs $`O(b)`$ per copy.

Consider a sequence of records starting with a start, possibly several continuations and then an end. Require the next site to be **exactly** the indicated one each time. If all the signals are low, take the set $S$ of the starting $R$ label, the $P$ labels of the subsequent records, and the two $A$ labels at the first and last sites. All external edges from $S$ go into $S$ with the starting $R$ label removed. No permutation is possible. This argument works even if a walk repeats a site or uses a short cycle before ending. In particular the program needs no global check for repetition, correctness of the proposed records or disjointness.

## Checking records by positive gates

In each box select one of its records or a null record. A box with $u$ sites has at most $`17u+1`$ options. Use a binary address of length $`\lceil\log_2(17u+1)\rceil`$, with surplus addresses interpreted as null. Supply each binary choice by two positive signals for its two values.

To guarantee at least one high signal in the pair on **every** accepting input, reserve a fresh old label for each address bit. Split **all** its external slots into two groups and OR each group. Include in the two groups respectively a stay to two different fresh labels. Use separate triples outside the five labels per site. The count fits by [the fixed number of labels](flags.md#free-flags-in-a-realization). There are at most five bits per site on average in each box since $`17u+1\le 2^{5u}`$. Every matching must use one external slot of each reserved source. At a programmed assignment, isolate each triple, omit the source loop and use a two-cycle with the desired target, giving the other target a loop. Both target loops can be present. This supplies the exact desired pair, independently for all bits.

When exactly one signal per bit is high, ordinary Boolean predicates of the address can be implemented with positive gates by carrying both values of each intermediate bit. AND on the first signal corresponds to OR on the second and conversely. In particular all option indicators and their complements can be computed in $`O(u)`$ gates by the binary tree of prefixes. For an arbitrary accepting word with both signals high in some pairs, lower one of those two **at the circuit interface**. This auxiliary evaluation keeps the signals $E$ at their actual values. The circuit can only decrease. The permutation used in the previous argument is still the actual permutation, with no lowering in the logical graph.

For clarity the following is one implementation with linear cost.

* The possible next boxes, including the current one, form lists of constant length. A signed sum of two coordinate intervals plus an offset and reduction modulo $r$ intersects a bounded number of intervals of the partition, even at the short last interval. There are just eight moves. The same holds for predecessors by reversal.
* Use the option indicators to select the current signal and to compute the two flags for each of the predicates describing the role and the next box. For each possible successor box, check whether it has a continuation or end record at the indicated **site**. First OR the relevant option indicators at each site of the successor to form that site's eligibility bit, with its opposite bit. For each option at the source with this next box, AND its indicator with the eligibility bit of its specified successor and take the OR of the results. Compute the opposite in parallel. This is linear in all option counts, with no table of pairs of options.
* For a continuation or end record define $`T_0`$ as its signal for an end and one otherwise. At each successive layer leave an end at its signal. A continuation takes the OR of its signal with the previous value of the indicated successor if that test of exact succession passes. Otherwise give it one. Null and start records get one in these layers. After $`L-1`$ layers give each start the OR of its signal and the successor's value if the succession test passes, and one otherwise. Give every nonstart box one. Conditions and their opposites here are predicates only of addresses. For example with successor tests $`d_j`$ and values $`T_j'`$, the quantity added by OR to the signal is $`\bigwedge_j(\overline{d_j}\lor T_j')`$, where the bar denotes the opposite address signal. The data values themselves are never complemented.

There are $`\lceil r/a\rceil^2=O(n/J^2)`$ boxes and $`O(J)`$ layers. After the option calculations each layer takes constant work per box. AND all final values, within and across copies. Feed this bit to one edge of a fixed physical matching with all its other edges high and every other slot low. The cost is $`O(tb)=O_\delta(h)`$. A zero requires an actual sequence of low records ending within the length limit. By the deficient set above this cannot happen on any accepting input. The auxiliary lowering proves the same for all settings with both address signals high.

## Exact programmed answers and the first gap

Orient each separated path. Program its records and set all other boxes to null. Use the following ordinary pins in the logical copy, in addition to the address triples. They are a path version of [the regional construction](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups).

At the start use $R$ without a loop, and downstream use the $P$ labels with loops. Enable just the specified forward moves between them. At the two endpoints allow a turn from the forward label through $A,B$ using the site arc in the middle. The first turn returns directly to the start label. The last returns along the separate $I$ labels on the reversed path to the start label. All these return edges exist by symmetry of the moves. Give all labels except the loopless sources their own loops. Use one color per arc, no additional arcs except the free sites, all split interiors high and padding high.

Either high endpoint gives a cycle covering the starting label, extending by loops elsewhere on that component. All inactive site labels can take their loops regardless of their values. Conversely if both endpoints are low the specified sequence has every signal low. Indeed each endpoint's $`E(A_v,\{A_v\})`$ reads exactly its site and the other tests see only the allowed edges. Thus for every assignment of all sites the conjunction of the start answers is the desired product. The same deficiency proves logical rejection. This proves item 2, including arbitrary combinations with other accepting copies by item 1 applied locally. Item 3 follows because negative site assignments can only remain physically negative upon lowering ordinary flags, and every logical positive is preserved by item 1.

For an explicit failure of the full identity, keep one path, both endpoints low and the other copies accepting. Reprogram its **start box** to null using its isolated address triples, leaving the rest unchanged. The logical obstruction is intact, since the triples still have their separate covers. There is now no start. The physical matching is present even on this rejecting logical word. This gives another realization of the very same site function on which the guarantee fails.
