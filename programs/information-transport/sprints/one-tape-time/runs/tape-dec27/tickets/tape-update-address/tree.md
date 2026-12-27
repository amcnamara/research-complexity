# A write-once implementation with adjustable exponent

How large can the exponent in [the lower bound](address.md) be? For every fixed integer $`k\ge1`$ there is a single deterministic table with $`O(k)`$ states over a **common constant alphabet**. For every $`d\ge1`$ and every array it has a free preparation such that on every query it is exact and changes at most

```math
d+5\sum_{j=1}^k(2^{a_j}-1)
\ \le\ d+5k(2^{\lceil d/k\rceil}-1)
\qquad (1)
```

distinct cells. Here the address is split, most significant bits first, into $k$ consecutive pieces of lengths $`a_j`$ summing to $d$ and differing by at most one. Zero-length pieces are allowed. Each changed cell is set only once. All can be fresh blanks.

Thus no universal positive exponent works across machines. More quantitatively, for all sufficiently large fixed state budgets $Q$ the best possible exponential rate is of order $`1/Q`$, allowing a sufficiently large constant alphabet. The lower bound gives rate at least $`1/(2(6Q+2))`$ for each fixed table on the positive law of typical arrays. For the upper bound choose $k$ a sufficiently small fixed multiple of $Q$, rounded down, so that the table fits. The upper rate is at most $`1/k`$ even on the worst query and array. Here $d$ grows after fixing the table. This comparison does not exchange the limits in $Q$ and $d$.

## Layout

Prepare an ordered tree of depth $k$ in preorder on the tape. At level $`j-1`$ each node has $`B=2^{a_j}`$ children in numeric order of that digit. The leaf for address $i$ contains the literal row $`A[i]`$. Children occupy consecutive disjoint subtree intervals. A header marks each node's level and has a writable flag, initially unmarked. Its body starts with a fixed anchor. At an internal node the body before the children has

* $`a_j`$ unmarked input slots,
* a queue initially containing just a delimiter, with room for $`2B-2`$ additional records,
* fixed separators.

A queue record has a place for a token or delimiter and a separate flag for whether it has been removed. Put an end sign after every leaf row. The preparation starts with the head on the root anchor. Every query gets this same configuration.

## Using one digit

At a node mark the next unmarked input slot and take one bit $b$. Dequeue all tokens through the next delimiter. Each time a token is removed, append two tokens. On removing the delimiter append $b$ tokens and then a delimiter. Repeat until all slots are marked. Finding the first unmarked slot or unspent record, marking it, finding the first empty record and returning to the anchor all require only scans. A token is removed by setting its flag. Its data remain intact.

After $r$ bits the unspent word consists of $`v_r`$ tokens and a delimiter, where $`v_r`$ is the value of the prefix of length $r$ of this digit. Each round replaces $v$ by $`2v+b`$. The total number of new records in the node is

```math
q=\sum_{r=1}^{a_j}(v_r+1)\ \le\ \sum_{r=1}^{a_j}2^r=2B-2 .
```

Let $`v=v_{a_j}`$, interpreting the empty digit as zero. Consume one unspent token and mark the first unmarked **direct** child as skipped. Return to this parent. Repeat until reaching the final delimiter, which remains unspent. Then enter the first unmarked direct child. Exactly $v$ have been skipped, and $`0\le v\lt B`$. All of this uses a paused input. After the last digit, compare the remaining $d$ bits with the chosen leaf and give the single equality bit at the permanent marker.

The changes per visited internal node are $`a_j`$ slots, $q$ new records, $q$ removal flags and $v$ child flags. This is $`a_j+2q+v\le a_j+5(B-1)`$, proving (1). No changes are made in the leaf. In particular, the cost accounts for **all** temporary position information, including queue scanning and avoiding previously skipped children.

## Finding the correct header with finite control

The header has a left bracket, $`k+1`$ slots numbered zero through $k$, a right bracket, then the flag. Only the slot for the node's level is marked. A forward search from the body for direct children tests headers at level $j$. A backward search from a just-skipped child tests level $`j-1`$. In preorder the first header at that shallower level to the left is exactly the current parent. The forward search passes over deeper descendants. Since at least one child remains, it never has to find an ancestor boundary to its right.

For a test at level $h$, count down from $h$ starting at the first slot. Inspect slot $h$ and walk back to the left bracket counting up, recovering $h$. Carry only a match bit and a fixed direction and purpose. On a miss continue in the original direction from beyond that bracket. On a match scan to the right bracket and inspect the flag. Thus there is just one level counter with $`k+1`$ possible values in the state. Queue and leaf phases require only a fixed number of extra possibilities per level. There is no stack or indexing instruction.

Typed cells in the implementation can equivalently use a constant-size block with an immutable type and initially blank writable cells. Mark the appropriate one of a fixed number of alternatives when a value is assigned. Each logical change still touches just one fresh cell, and a constant number of phases per state suffices. The tape layout uses $`O_k(d\,2^d)`$ space. Indeed each queue has size at most a constant times the number of children, and each level has at most $`2^d`$ nodes. At a visited node there are $`O(B)`$ scans of length at most a constant times its subtree size, including the header tests. This gives a loose movement bound of $`O_k(2^{\lceil d/k\rceil}d\,2^d)`$. Travel is free in (1).

## Replay

Run `python3 -B tree.py` in this directory. [The table generator](tree.py) closes the finite set of control states under every local combination of work symbol and input letter **before** preparing the tape. The execution loop sees only a table entry, takes at most one unit step on each tape and checks for repeated changed positions externally. The input advances only to the right. Typed symbols implement the flags directly. The block recoding to literal blanks is a hand construction.

For each tested number of levels the replay checks 6,672 queries. It exhausts arrays and queries for $`d=1,2`$. For $`3\le d\le8`$ it uses a seeded array and an array in reverse order, checking every query up to $`d=4`$ and a positive and a random comparison at every address thereafter. All 40,032 answers agree, no position changes twice, and every measured edit count equals the summed digit formula. The full replay performs over a billion unit moves, mostly in the single-level case.

| Levels | States including answers | Largest observed edit count | Total unit moves in that test |
|---:|---:|---:|---:|
| 1 | 63 | 1,283 | 879,082,336 |
| 2 | 104 | 158 | 47,587,808 |
| 3 | 145 | 93 | 27,279,344 |
| 4 | 186 | 68 | 16,167,376 |
| 6 | 268 | 58 | 20,794,560 |
| 8 | 350 | 48 | 15,200,944 |
