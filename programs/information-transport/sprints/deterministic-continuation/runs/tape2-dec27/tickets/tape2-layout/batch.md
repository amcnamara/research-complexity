# Reading a batch of affine lookups on one tape

**LAYOUT · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** The [two-level source](https://github.com/amcnamara/research-complexity/blob/1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) reads one of $q$ bits at each position of a chunk. For fixed low address fields the index is binary linear in the chunk number. Here is a uniform way to make the whole chunk scan cost $O(q)$ per input bit, amortized, without a second head or a lookup table in the control. This note prices prediction for a specified seed. Identifying a seed and making a sound decision require further steps.

## Local rearrangement

Let $q=2^j$. A record has $q$ bits $V$, an affine map $`w\mapsto Aw+b`$ on $`\mathbb F_2^j`$ in binary and scratch tracks. Produce the list

```math
(V[Aw+b])_{0\le w\lt q}
```

in increasing binary order, in $O(q^2)$ local steps on $O(q)$ cells, preserving $V$. There is **no rank promise**.

Number index bits from depth zero, most significant first. Factor the map into adjacent swaps, adjacent XORs in either direction, negations and assignments of zero on indices. A gate at depth $i$ touches bit $i$ alone or bits $i,i+1$. We need at most $10(i+1)$ gates there.

1. Reduce $A$ by row and column operations. With an identity of size $p$ isolated at the upper left, take a nonzero entry of the trailing submatrix. Bring it to $`(p,p)`$ by adjacent row and column swaps. Stop if the trailing submatrix is zero.
2. Sweep the pivot row down. At each neighbor add the pivot into that neighbor if its entry in column $p$ is one, then swap rows. Undo the swaps in reverse order, leaving the additions in effect. This restores the pivot to its position and clears every lower entry of its column. The transposed procedure with columns clears the rest of row $p$ and preserves the cleared column. Earlier coordinates are untouched.
3. A pivot uses each adjacent boundary at most four times on each axis, once on the way to the pivot location, at most twice on the downward sweep and once on the return. Only $`p\le i`$ can touch boundary $i$. The remaining diagonal map sets trailing bits to zero. Negating selected output bits adds $b$. These last operations cost at most two more per depth.

For clarity, write the reduction as $`L_s\cdots L_1 A R_1\cdots R_u=D`$ with elementary involutions. A column addition uses the right multiplier, hence the transposed XOR direction on indices. Starting with a copy of $V$, process the translation, then $`L_1,\ldots,L_s,D,R_u,\ldots,R_1`$. Each operation $G$ replaces the current list $F$ by $`w\mapsto F(Gw)`$. The resulting list is exactly the one displayed above.

For a gate at depth $i$, independently in each of $2^i$ contiguous blocks of length $`r=q/2^i`$, copy halves or quarters in the designated order to a spare track. Resetting a bit copies one half twice. Use delimiters and cursors on source and destination. A bit costs $O(r)$ steps to shuttle within the block, for $O(r^2)$ per block. Mark block and subblock ends in a sweep using a moving binary counter of $O(j)$ bits. Shifting the counter one cell on scratch tracks and updating it take $O((j+1)^2)$ steps even by individual bit copies. A gate type fits in control. Keep the operation list at one end and return there between gates.

The schedule construction on the matrix costs $`\mathrm{poly}(j)`$ steps and space by direct elimination. The extra marking, returns and instruction reads cost $`q\,\mathrm{poly}(j)`$ steps in total. These are $O(q^2)$ in time and fit $O(q)$ cells with fixed constants. The potentially larger shuttling cost is bounded by a constant times

```math
\sum_{i=0}^{j-1}10(i+1)2^i(q/2^i)^2\le40q^2.
```

[Batch.lean](Batch.lean) checks this geometric charge via the recurrence with two children per block. A depth bound alone on an index circuit would not give this weighted estimate.

## Streaming a fixed prediction

Use $t$ consecutive slots per chunk, one record per slot. Let the length parameter be $m$ with $t,q$ polynomial in $m$, and assume $`j\lceil\log_2(m+2)\rceil=O(q)`$. At each slot $s$ there is a binary affine function $`c_s(u)`$ of the high address $u$ with $j$ output bits, constructible in polynomial time in $m$ including the coefficient list. The high address has at most $m$ bits. The prediction is $`V_s[c_s(u)]`$. The construction compares a contiguous interval of $H$ input bits to these predictions and stops at the first disagreement or at the interval end. If $H'$ bits were reached, the cost is

```math
O(H'q)+\mathrm{poly}(m)
```

with $`\mathrm{poly}(m)`$ workspace. A premature marker also terminates the comparison. Assume the interval endpoints are given in binary and the current records and local parameters are available within polynomial distance. All placement below is charged.

* A batch comprises $q$ aligned chunks. Write $u$ as higher bits followed by a $j$-bit word $w$. For a batch the map in $w$ is $`A_s w+b_s`$. Build the local list at every slot, taking $O(tq^2)$ steps. On each chunk sweep forward, compare to the marked list entry at each slot, move each mark one entry along, and return without reading input. The last mark signals completion. The $q$ sweeps and returns cost $O(tq^2)$, for $tq$ bits. A discrepancy can freeze the sweep. A mark on the slot and its current entry suffices to recover the exact address at polynomial cost.
* To avoid doing arithmetic on the full high word at every batch, group $2^D$ consecutive aligned batches, $`D=C\lceil\log_2(m+2)\rceil`$. Inside a group only $D$ more bits vary. Each record stores a copy of the $D$-bit batch counter, the fixed offset due to higher bits, and $D$ columns of $j$ bits. The storage assumption makes this $O(q)$ cells. Each slot can recompute its offset by adding the selected columns and increment its own counter in $O(q^2)$ steps. For instance scan the columns in order, carry the counter bit for a column to its header, then shuttle each selected bit to its marked target bit, at most $O(q)$ transfers across $O(q)$ cells. Counters start together and advance once per whole batch. Overflow in the last slot ends the group. A whole group needs no outside visits except at its endpoints.
* Set up the next group by arithmetic on its high bits and a fresh set of local descriptions. This work per group is polynomial in $m,D,t,q$ and does not enumerate its batches. Choose the fixed $C$ larger than the resulting polynomial degree in $m$ after substitution of $D$. The degree is independent of $C$ since $C$ enters only in the number of counter bits. The group length pays for preparation. An interrupted group and the two partial groups at the interval ends cost at most another polynomial, even using direct calculation for every bit in partial groups. The same applies when fewer than $D+j$ high bits exist.

This argument counts all transitions including pauses. The polynomial additive term permits a polynomial number of changes of prediction. Replacing the offset computation by a fresh full evaluation per slot per chunk would not justify the same estimate.

## Checks and related work

[batch.py](batch.py) compares distinct labels in the generated order to direct matrix evaluation, with the depth multiplicity and square charge asserted. It tested all 66,066 linear parts in dimensions one through four with one seeded translation each, including 45,731 singular cases, plus 224 larger samples through dimension eleven. The largest observed square charge divided by $q^2$ was $23.802734375$. This counts the indicated block sizes, not machine transitions. Lean 4.19.0 checked `TapeLayout.bound` and `TapeLayout.total` with `propext` and `Quot.sound`. The factorization, the single-head construction and its amortization are hand arguments.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout
python3 -B "$d/batch.py"
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Batch.lean")
node graph/github_math.cjs "$d/batch.md"
```

[Kutin, Moulton and Smithline, v1, Theorem 7.1 and Section 8](https://arxiv.org/pdf/quant-ph/0701194v1#page=13) give depth at most $5j$ for invertible binary maps with adjacent additions and describe Beals's two-sided triangular reduction. See the [2007 publication](https://cjtcs.cs.uchicago.edu/articles/2007/1/contents.html). I use elementary two-sided elimination here and make no priority claim for that method. The application needs both repeated entries and a cost for transforming a list of length $q$ on a tape. The bound charges the largest-scale operations individually. No result on quantum or reversible circuit complexity is inferred.
