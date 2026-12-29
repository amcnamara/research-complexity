# A linear-time path with many necessary phase references

**Control for [the per-row lower bound](cost.md).** There are exponentially many choices of the matching on which a common program achieves the target length and phases and yet **each** occupied row on the displayed witnesses requires a constant fraction of all the wiring phases. Counting these uses with multiplicity can therefore badly overstate path length.

## Inputs and ordinary test

Take the [one-permutation test](matching.md) with $`k=2qr`$ rows arranged in adjacent pairs. Use $`r\ge4`$ packets of $`q=\lceil\log_2 r\rceil`$ pairs, with $3$ not dividing $r$. This gives $`r=\Theta(k/\log k)`$. Each pair of either data word has exactly one occupied member. A permutation preserves each pair as a set and may swap its members independently. For a position within a packet write $`x,y`$ for the two selected member numbers (zero or one) and $v$ for the swap bit. The occupied source hits a clear target precisely when

```math
 v=1\oplus x\oplus y .
```

Thus if $`A_j`$ is the packet of swap bits computed from data and $`V_j`$ the actual packet, acceptance is equality of all $r$ packets. A direct check by corresponding packets works.

## A different implementation with the same order of cost

Use one data phase to check that each pair on both sides has one occupied member. Use one wiring phase to verify each pair is mapped to itself and that the two members have distinct images. This takes $`O(k\log k)`$ tests including all name bits. Merge at a **single common state** after each successful format check. On arbitrary inputs to the matching problem, add the ordinary scan as another branch to answer correctly outside this subfamily. The scan accepts only for disjointness.

On the formatted branch, for each $j$ modulo $r$, read enough data to form the packet

```math
 D_j=A_j\oplus A_{j-1}\oplus A_{j-2}.
```

Enter a wiring phase with just this packet and the step number. Test

```math
 V_j\oplus V_{j-1}\oplus V_{j-2}=D_j.
 \qquad (1)
```

A swap bit is the low bit of the image of the even-numbered member of its pair in zero-based indexing. On success all paths exit through one common vertex for that step, retaining no other input information. The wiring-only predicate between these endpoints tests exactly (1). All data tests can be implemented by reading the three packets from scratch, and all wiring tests by sequential bit comparison. No predicate assumes honest intermediate information beyond the checked format.

For a single bit position, write $L$ for the map $`V\mapsto (V_j\oplus V_{j-1}\oplus V_{j-2})_j`$. Adding two successive zero equations gives $`V_j=V_{j-3}`$. As $3$ is coprime to $r$ this would force a constant word, necessarily zero by any equation. Thus $L$ is invertible over the binary field and the tests are exact. Unroll the step counter with at most a constant number of packets, name indices and offsets in the vertex. The program has polynomially many physical states and arcs, $`2r+O(1)`$ phases on this branch and $`O(k\log k)`$ length.

## Why no small sublist suffices

Let $`e_0`$ be a unit vector and $`z=L^{-1}e_0`$. Apart from equation zero the recurrence is homogeneous. If $`z_0=a,z_1=b`$ the entries from index zero follow the period $`(a,b,a\oplus b)`$ through index $`r-1`$. The first two cannot both vanish. In each complete triple there are two ones, so $z$ has weight at least $`2\lfloor r/3\rfloor`$. All columns of the inverse are cyclic shifts of $z$. Each row therefore has the same lower bound on weight.

Fix a positive input and the path taking this branch. For any occupied source in packet $i$, choose any equation $j$ for which $`(L^{-1})_{ij}=1`$. Omit its wiring phase. Change just the corresponding bit position in the swap packets by the vector $`L^{-1}e_j`$. This gives another permutation still passing the format check and every retained equation. The image of that occupied source now hits the occupied target. This is a legal opposite input. Consequently **every** sublist certifying that source must retain each such equation. There are at least $`2\lfloor r/3\rfloor`$ of them. Conversely the format phase and the indicated inverse row suffice. Each equation thus contributes to a linear number of occupied-row deductions while being checked just once on the path.

The example concerns the sublist cost on these witnesses. Shorter logical descriptions using the known pair structure are possible, and the direct packet implementation has different witnesses. The family has only $`2^{k/2}`$ permitted permutations in this branch, a vanishing fraction of all $`k!`$ permutations. It does not contradict the description bound for a typical permutation. It shows why a per-row necessity by itself cannot charge the program once per use.
