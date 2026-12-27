# The price of using a menu

A host projection, a communication protocol choosing a menu entry and an implementation with shared gates have different costs. Use the [menu rule](menu.md#menu-rule) and require exact answers throughout. The request index is known on the separate side. The joint side sees its entire tuple. The separate host input is independent of the selected slot.

## What is free

On a **single monotone projection** of the full partial OR, each tuple of negative words gives one projected word below a host column. Any covering column works at once against every separate positive row chosen inside the appropriate projected positive word. For AND, choose a single contained host row for the projected tuple of positives. It works against all the separate covering columns. At a defect the directed disagreement persists between the projected words, so an input wire there supplies the required block label, with at most $16$ labels per host vertex. This is the [one-witness comparison](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/witness.md#why-the-hypotheses-include-projections).

Thus even a huge number of possible private certificates of the **same projected word** gives the one-witness obstruction. Choosing one such certificate by public order costs no bits and no physical gate. In contrast a menu may serve blocks via different words. Neither the existence of a successful slot nor the free local choice of the raw witnesses gives a single projected word satisfying the whole promise.

## Selecting an entry

For a given menu, call a slot successful if it works against **every** separate input of the requested block. The joint player can tabulate a canonical successful slot for each index by arbitrary local computation. Count worst-case deterministic bits. Bounds below are for selecting slots of the supplied maps, with no preprocessing communication.

| Required output | Sufficient disclosure |
|---|---|
| The request is public, and only the joint player needs the slot | None |
| The separate side knows the group under a fixed partition with fixed slots | Send the group number in $`\lceil\log_2 b\rceil`$ bits |
| Only the joint side needs an adaptive slot | Send the request in $`\lceil\log_2 r\rceil`$ bits |
| Both sides need a common adaptive slot | Also return the slot in $`\lceil\log_2 b\rceil`$ bits |
| The joint side must send one message allowing the separate side to answer every possible request | Send the whole assignment in $`\lceil r\log_2 b\rceil`$ bits |

When $b=1$ all costs can be zero. If the group is fixed and a single entry serves the whole group, its actual slot number can depend on the tuple without changing the cost to the joint side. For two slots with general adaptive service, a single bit need not suffice if the request is private. This distinction is the familiar [Index communication example, section 4, p. 6](https://theory.stanford.edu/~tim/w15/l/l2.pdf#page=6). The following construction realizes its exact deterministic costs within the witness rules.

## A menu realizing arbitrary lookups

Take $r$ blocks small enough for a **single** simultaneous [tuple layout](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md), with room for $r$ additional disjoint guest edges in the same minor. For instance take $b=2$ and one edge per block at the given $r$, or any fixed $`b\ge2`$ and fixed connected blocks with at least $`\lceil\log_2 b\rceil`$ edges each. For growing $b$ it suffices to have that edge count and the combined minor budget. The subdivision and mask use the same connected host and its prescribed charge. At each first site list its unique source name. Give all additional vertices empty lists. Initially use the original joint witness for all slots, with zero factors on the extra paths for the additional edges, and the original separate image in each block. Use for each path the same unshifted factor at all its edges, with any public mask retained in the column offsets.

Fix any assignment $`\rho(y)\in[b]^r`$ as a function of the joint input $y$. On the path for $j$ change the **separate** factor for request $i$ to $`\mathbf 1_{j=i}`$. In slot $a$ the **joint** factor on that path is $`\mathbf 1_{\rho_j(y)\ne a}`$. Here factors are selector and slope in either order. Changes in their product contribute exactly the boundary of these paths to the defect vector.

* Slot $`\rho_i(y)`$ gives zero products on every additional path and preserves every original answer against every separate input.
* Every other slot makes both endpoints of path $i$ defective. Neither endpoint has a permitted answer, so the slot fails even if some other defect decodes correctly.

This construction works in both directions, including when private promised words first select raw witnesses. There can be $`b^r`$ distinct assignments. On the row side choose distinct addresses. On the column side choose distinct slope vectors. Different slopes give different raw words since at an endpoint of a changed edge the allowed-tuple indicator depends on that address in exactly one of the columns. Use the raw words themselves as the respective choices on those inputs. Even if another witness is possible on a given promised word, the path rule can depend on the word. All input tuples needed for the lower bound are present.

For a surjective assignment the slot is therefore the lookup $`(i,\rho)\mapsto\rho_i`$. A single message for all requests must distinguish all $`b^r`$ vectors. For interactive selection, fix a slot $a$. Its $r$ by $`b^r`$ indicator matrix has rank $r$ over the reals, since one can choose columns with that slot at just one requested coordinate. A deterministic leaf is a rectangle. If only the joint player must learn the answer, on that rectangle its output may depend on $`\rho`$ but the indicator contribution still has rank at most one. Thus at least $r$ leaves are needed. With a common output, the $r$ leaves needed for each slot are disjoint across slots, giving at least $rb$ leaves. As $`r=2^k`$, the last three costs in the table are exact in this example. The lower bounds concern the **supplied indexing task**. The original layout without the extra paths is itself an easier comparison of these small blocks.

## Counting shared nodes and physical gates

At zero NOTs, suppose the host has a full rectangle DAG of size $S$ for finding a defective vertex. It may merge histories and use overlapping or enlarged children. For a public request the joint player privately selects the slot. Pull back each rectangle once under the two private input maps. At a host terminal the list can be checked in at most $`\lambda(D+1)`$ bits, Alice supplying the incident addresses and Bob a validity bit for each active candidate. This yields a fixed differing source port. Therefore the partial OR or AND **forward difference game** admits at most

```math
(r-1)+rS\,2^{\lambda(D+1)+1}
\qquad (14)
```

nodes by first communicating the request in a binary tree with $r$ leaves. Each rectangle can be extended to ignore the original separate input pieces other than the chosen block. For words with several possible requests fix one locally. The raw differences persist on the closures. In a fixed grouping replace $r$ by the number of groups at the branch and copy steps. At a terminal one more bit per candidate lets the separate party flag the active block within the list. Thus $`2^{\lambda(D+2)+1}`$ suffices for the terminal multiplier, with no need to broadcast the index inside the group. This also accounts for vertices listing different blocks. Within a pullback every physical node is counted once. These are sufficient copying costs, with no lower bound on an optimized DAG. The usual [binary cover conversion](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/residual.md#the-measure-extracted-by-the-restriction) uses at most one binary gate per internal node and a single port per resolved leaf.

A circuit with arbitrary unary NOT gates need not supply this forward DAG. Count size $s$ in physical binary AND and OR gates plus all unary NOT gates, including input negations and all producer gates, once each. Depth, fan-out, constants and wires are free. A true projection substitutes constants and input wires without adding a gate. With $k$ NOTs the [partial OR argument](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#the-reverse-region-and-the-restriction) or [partial AND argument](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) needs $`2^k`$ independent blocks on that same substitution for its general one-block conclusion.

For the [fixed groups](layers.md), if the circuit has $h$ actual NOTs, substituting into $b$ copies and combining the outputs by the relevant connective gives size at most $bs+b-1$ with $bh$ NOTs before any further optimization. This implements the full product promise, including arbitrary irrelevant blocks. It does not keep the original negation budget. Using only a largest group instead preserves the circuit size and gives the extraction guarantee when $`2^h\le\lceil r/b\rceil`$ for equalized groups. For example with two equal groups this test supports $k-1$ NOTs. A family of adaptive slot functions need not give even these separate substitutions. Their private lookup is free in the protocol model, and treating them as free circuit inputs would change the model. No upper bound on general host circuits follows from the menu obstruction.
