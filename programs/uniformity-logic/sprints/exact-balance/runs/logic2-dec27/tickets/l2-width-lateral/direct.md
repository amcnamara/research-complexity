# Unguarded lateral bit with ordinary votes through rank two

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Theorem.** On unrestricted finite simple subcubic graphs, every Boolean combination of ordinary two-name singleton votes through rank **two** and the unguarded $`\phi_7`$ has an effectively ultimately periodic exact-half spectrum. Every accepted order has a computably bounded-component witness. One may also include arbitrary ordinary rank-four votes guarded by the mark having a leaf neighbour. The lateral bit remains unguarded everywhere.

Here is a more general finite test for rank-four combinations. With at least 23 live vertices work at each of the four isolate caps and orient by the positive live edge of [the sign proof](balance.md). Accept a cap for this test if either of the following holds.

1. There is a supplied finite negative live graph at this cap, or the extra isolate generator at cap three is negative.
2. Every live negative mark has a leaf neighbour.

The second condition can be checked by enumerating induced rooted balls of radius four in bounded graphs with the frozen scoring convention. Every actual root has such a truncation, and any candidate live example can be padded by edges to the threshold. At each cap passing the test, all balanced inputs have same-order bounded-component replacements. In the second case with no negative extra-isolate generator even a simultaneous replacement preserving the original degrees, **all** rank-four votes and the lateral bit at every vertex exists for these balanced inputs.

## Why every combination in the theorem passes

If a live root has no leaf neighbour then, at the live threshold and frozen cap, it has the same ordinary rank-two outputs as a point on a long cycle. Indeed after one refinement the root has both a neighbour and a non-neighbour in the unmarked population. Every neighbour touches the singleton and another unmarked point, missing some unmarked point. Every other live point misses the singleton, touches an unmarked point and misses another unmarked point. This last population exists by the degree bound. The remaining type, when present, is the isolate. Their support suffices after the outer quantifier of a rank-two sentence. This includes a root which is itself a leaf when its neighbour has degree at least two.

On the seven-cycle all marks have the lateral bit and on the eight-cycle none do. All guarded extras are false in both examples, just as at the root in question. Thus a negative live root with no leaf neighbour supplies an entire negative cycle of order seven or eight at the cap. Otherwise condition 2 holds. Having a leaf neighbour is itself a rank-two test at the singleton, by asking for an adjacent point with no unmarked neighbour.

## The one-sided branch

Use the [two-sign calculation](balance.md#both-signs-among-bounded-components) if condition 1 holds. In the other case cap three has positive isolate score. For a balanced input the live total $w$ is at most two. Every negative live root has a leaf neighbour and cannot itself be a leaf, since an adjacent pair of leaves is a component of the positive edge type. All leaves are positive. Pair each negative with one neighbouring leaf. The pairs are disjoint by leaf degree. There are exactly $w$ remaining live vertices, all positive. In particular $w$ is nonnegative, so cap three is impossible in this branch.

Set aside these at most two exceptional live vertices. In the remaining live graph each negative centre has its own pendant leaf and at most two neighbours among centres. The centres form paths, singletons or cycles. Only path endpoints or singleton centres can be attached to the exceptional vertices. An internal path centre and a cycle centre have used all three incidences.

Split each cycle of centres with at least ten vertices into cycles of lengths ten to nineteen, taking tens until the remainder is in that range. For each path of at least thirty centres keep the first and last ten, joining these two pieces to form a shorter path. Turn its removed interval into cycles of lengths ten to nineteen by the same rule. Keep all leaves with their individual centres. The graph stays simple and all degrees persist. Every changed endpoint in an old path is at least nine steps from its ends, with the same bound after shortening for the new join. A radius-four ball containing such an endpoint cannot reach either original end of that path, since its diameter is at most eight. Removed vertices now on cycles also had that separation from the ends. Throughout these interiors the radius-four ball is that of a line with one leaf per centre, rooted at the centre or its leaf, in either graph. Ten centres on a cycle suffice for the induced radius-four test. All balls which avoid the changes persist directly. This verifies the degree-labelled local data simultaneously, even if the ends had a shortcut through exceptional vertices.

At most six short paths can attach to exceptional vertices in total. Hence the maximum component order is at most $`2+6\cdot2\cdot29=350`$, including the detached cycles, smaller paths and isolates. All ordinary rank-four votes and the bit therefore persist by [the local record](proof.md#which-occurrences-suffice). Use the original graph below the live threshold. In the two-sign case use the effective bound from the arithmetic construction instead. Enumerating bounded components and imposing the exact score, size and cap conditions now gives the theorem.

This argument depends on the uniform ordinary rank-two type away from leaf neighbours, or separately on the finite cap test. General rank-four combinations can give different scores there.
