# Steering three counts by a permutation

**Candidate for reuse.** The result below concerns a fixed list of marker bits. An installation can choose **any** large subset to switch from one to zero, leave all others fixed arbitrarily and assign widely differing sizes to the switches. A permutation can control a chosen index throughout the main part of the execution. The physical application needs just one marker change at each fresh minimum.

## Fixed measurements

Fix $0\lt\epsilon\le1/6$, $\ell=\log_2 P$ and at most $P$ markers. Before seeing the subset, divide the markers in any fixed order into groups of size at most $R=\lceil P^{2/3}\rceil$, filling all but the last. There are $D=O(P^{1/3})$ groups. For each group take its count of ones modulo eight. Sum the low bits of all residues to get $F_1$, the middle bits to get $F_2$ and the high bits to get $F_3$. Deleting a one in a group changes each sum by at most one. Many deletions **confined to one group** still change each sum by at most one in total, even at intermediate steps.

Let $I$ be a list of $b=O(\ell)$ candidate indices. Choose an integer $W\ge2$ and $S=\lceil P^{\epsilon/2}\rceil$ with $bW=o(S)$. On the integer line place centres at the multiples of $32W$, cycling through the list in order with period $32bW$. Say that an index is active at a triple if at least two coordinates are within $4W$ of a centre bearing this index. At most one can be active. We also allow measurement error of at most $W$ in **each** coordinate, even changing the error for each observation.

## After seeing the installation

Suppose at least $P^{2/3+\epsilon}$ markers initially one must switch once each. Mark at most $O(P^{2/3})$ of these moves as large. Their locations are arbitrary. The two endpoint triples are now fixed. At each endpoint record the index, if any, seen within $8W$ by two or more coordinates. There is at most one per endpoint by spacing and the intersection of two pairs among three coordinates. These recorded indices are independent of the target.

For any target $i\in I$, there is a permutation with three consecutive parts, with the boundary states shared.

* The first and last parts each contain at most $42S$ moves and use only moves outside the large set. Only the target and the respective recorded index can be active there, for **any** permitted measurement error. Some states may have no active index.
* Throughout the middle part every permitted measurement has the target active.

The claim is simultaneous over input choices that realize the same switch events. The order is fixed without knowing any other changes induced by those choices.

## Reserve and routes

Choose $S$ reserve groups, each with at least $\lfloor P^{1/3+\epsilon/2}\rfloor$ available moves outside the large set. Otherwise counting these moves gives at most

```math
       SR+D P^{1/3+\epsilon/2}=O(P^{2/3+\epsilon/2}),
```

too few. Call these moves in the reserve groups the controls. The remaining moves, including large ones in those groups, will be made group by group. At a time when all nonreserve residues are held fixed let $h$ denote their three sums. The box $h+[0,S]^3$ is available for adjusting the full sums.

Indeed one can set any residue of a reserve group by at most seven control moves there. To vary one sum monotonically, flip its bit in the necessary number of groups, keeping the other two bits unchanged at completion of each individual update. The other two sums deviate by at most one during an update, and the changed sum stays between its old and new values. This takes at most seven moves per group per axis. To realize a **prescribed** final bit pattern with a given sum, set the bit in every group separately. This last operation need not be monotone in that axis. It is used only while both other axes are protected. All these operations work also in reverse, restoring ones.

From the initial point, move the axes one at a time to silence. An axis initially farther than $8W$ from every centre stays put. Otherwise take a straight path within the box from its value to distance $9W$ from its nearest centre, choosing the side with room. This is possible since $S$ exceeds $40W$. No other centre is encountered. An unchanged or silenced axis beyond $8W$ stays inactive even with temporary unit deviations and the measurement error. Consequently the only possible initial activation is the recorded one.

With all axes silent, set them successively to centres for $i$ in the box. In changing one axis the other two stay silent or at target centres up to unit errors. Any activation now must be $i$. This entry from the initial point takes at most six axis adjustments. Independently prepare the reverse route from the prescribed final residues, using reverse control moves. In both routes choose the **same** target centre for a given axis and a given nonreserve sum, for example the least eligible centre. The reverse route specifies the residue configuration needed to exit at the end.

## Transport between the two routes

Start with all three sums at target centres. For each group perform its remaining noncontrol moves consecutively. This includes all moves of each group outside the reserve. At any point all three sums deviate by at most one from their centres. Recenter one axis at a time to the chosen centres in the new box. Two axes remain within two of their centres even during a control update. As $W+2\le4W$, every measurement retains activation of $i$. Repeat for all groups. The number of adjustments depends on $D$, even if some groups have very many moves.

The nonreserve sums are now final. Set the three reserve bit patterns to those required at exit, one axis at a time as above. Any remaining control count in each reserve group after budgeting for exit is a multiple of eight by agreement of residues. It is nonnegative since the entire plan including entry and exit has used at most

```math
                    7(6+3D+3+6)=O(P^{1/3})
```

controls per reserve group. This is strictly smaller than the guaranteed supply. One can plan symbolically modulo eight before assigning actual control moves. Execute the leftover full turns group by group, keeping the other groups fixed, still with unit deviations. Follow the reverse route backwards. This spends every move exactly once and proves the claim.

## Checks

[Steer.lean](Steer.lean) checks the seven-move setting, uniqueness by pair intersection and error margins. [steer.py](steer.py) simulates 188,236 individual moves in 24 deterministic test runs, including initially and finally active triples, recentering, intermediate carries, full turns and prescribed terminal configurations. It tests the route on residues. The asymptotic supply of available switches and the passage to physical tasks are separate arguments.
