# Thresholds leave the one-response limit unchanged

**RESIDUAL · candidate for the residual obligation.** The $`D+o(D)`$ ceiling survives at the crossing lengths. In fact the leading count is sharp at every large length. For the [tree-dependent prefix and exact OR face](prefix.md), whole-word tree placements and arbitrary thresholds on subsets of raw source bits at the graph edges, every polynomial positive correction with one wrapped reply satisfies

```math
rm\le (D/2+2\lceil\sqrt D\rceil+10)m+Q/4+o(Q).
```

A single legal placement by wires and constants attains $`r=D/2+Q/(4m)-o(D)`$. Along the first lengths with $`Q/m\ge 2^j`$, $`D=2^{j-1}`$ and $`Q=(2+o(1))Dm`$. Thus allowing these thresholds cannot guarantee a fixed fractional gain over $D$ for all large lengths.

## What decides the count

1. [The direct thinning step fails](compare.md#why-thinning-can-fail). Thresholds for successive small weights can see every sparse one-bit step even when most steps of a full chain are invisible. This does not recover any extra words.
2. [The comparison](compare.md) uses a different background for each of the decoder's two cofactors. It forces the graph to pass on a single sparse word and fail after losing one position while gaining many others. [Simultaneous gains](compensation.md) allow each affected edge to replace the lost input by one ranked at least as high, even with arbitrary overlap and no support cap.
3. [Counting physical edges](capacity.md) bounds the words the graph can handle after the tree charge. Edges accepting a sparse set outside their first few positions already pass on the dense negative. A set-pair count bounds the remaining useful edges by $`(1/4+o(1))Q`$. The proof covers nonnegative weighted thresholds and more generally increasing tests with a fixed order of interchangeable or more desirable inputs per edge.
4. [The attaining construction](attain.md) makes each unordered pair of vertex groups available to a single selector and display. Consistency is essential. With one chosen pair the clique checks exactly one word. This realizes $`(1/4-o(1))Q`$ free edge bits. Spare false seed words above the score threshold keep both NOT proposals legal throughout the full cube.

## Cost, scope and next decision

One physical tuple and two shared proposals feed every consumer, including the second NOT input. The positive encoder and decoder may share arbitrary polynomial circuitry. A wrapper costs eight binary gates and zero NOTs. The attaining placement needs one execution, no additional binary gates and at most $`q-2`$ NOTs from a circuit having the specified prefix and $`q\ge2`$ NOTs. These counts include any later negations. See [the budget and pin counts](prefix.md#one-response-and-the-precise-budget).

The obstruction is to this method of recovering the OR. It gives no new unrestricted K3 lower budget. The residual has no fresh graph input for iteration. The next test would keep the same two NOTs, tree rules and one reply, but let a physical edge use an OR of two conjunctions of unbounded support. A single total order may then fail even on four positions. Whether the two possible sets of replacements can still be charged to one physical edge is open. Mixing inside tree words or exposing internal continuation wires also requires separate arguments.

[Sources and replay](checks.md) distinguish the hand proofs, finite controls and Lean coverage. This extends [the earlier pooling inequality (9)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/pooling.md). Priority and independent review remain open.
