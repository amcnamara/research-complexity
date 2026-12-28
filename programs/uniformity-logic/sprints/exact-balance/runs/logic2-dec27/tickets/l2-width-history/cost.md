# What can be computed from one size

WIDTH · [Record relations](projection.md#the-inner-relations) · [Named comparison](names.md)

Fix the complete sentence compiled for the specified scans, including $c,d$. Given only $`1^n`$, count it, reject zero and test by integer arithmetic whether $`n=2cs^2`$ with $`s=2j+4+(j+2)^d`$ for a positive $j$. Integer square root and binary search suffice, since the side is strictly increasing. Read the binary expansion $1y$ of $j$ and validate the [frame](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). All this after counting takes polynomial time in the numeral length. Unscheduled sizes and bad frames have no balanced witness. On a valid frame write $b$ for its word length, $H$ for its inner horizon, $D$ for the number of records and $p$ for its tape count. Then $`H\le j`$, $`D,p\le b`$ and $`b=O(\log(n+2))`$.

## Known movements

Given the $H$ movement vectors, generate positions from the origin. Use an array per tape of most recent visits through position $H$. Each visit adds its edge from the previous entry if any, then replaces it. This takes $`O((p+1)H)`$ word operations and space, including the time path, with $`O(\log(H+b+2))`$ bits per index. A boundary, motion, symbol or state relation is read from the table and initial word. The record choice gives **all** these fields together. Duplicate test edges can be retained or their tests conjoined.

For supplied bags include their entire encoded length $L$ in the cost. Check in polynomial time that the index tree is a tree, bags have the stated sizes, each vertex occurs on a nonempty connected set and every edge is covered. Put each unary or binary test in one covering bag. At a bag with at most $`w+1`$ vertices there are at most $`(D+1)^{w+1}`$ assignments including idle. From a child keep the set of supported assignments on its separator with the parent. Test each parent assignment against the local tests and all these sets. This gives exact extendibility by the same gluing argument, starting from the leaves. Arrays indexed by separator assignments suffice. It takes at most

```math
 (D+2)^{w+1}\,(H+b+L+2)^{O(1)}
```

elementary table operations. No numerical solution of probability equations is needed. The full lists can also represent consistent bag probabilities, with an integral solution available whenever one exists. Compare the [bounded treewidth constraint formulation, Theorem 1.1 and Section 2.3](https://kam.mff.cuni.cz/~kolman/papers/CSP-published_EJC.pdf#page=5). The displayed count uses maximum **bag size** in the exponent and charges the decomposition separately. With an unverified schedule this computes existence along the prescribed path of positions. A negative answer alone does not justify excluding alternative schedules.

## No supplied movements or bags

There is an exact way to charge even the all-prefix promise. At the beginning of step $t$, all positions through the current visits are known. Form the graph on the first $t$ steps. Force every variable to be active. Use all prefix tests, without prescribing the move at $t$ and with no requirement to accept yet. Compute the set of **possible final records**. For example root the decomposition at a bag containing $t$ and project the surviving entries there.

Inductively every legal prefix through step $`t-1`$ uses the prescribed positions. Earlier accepting prefixes cannot continue, since there are no records leaving the accepting state. The read and state relations therefore describe exactly the legal prefixes of length $t$. A rejected selection by the universal interpreter is never an inner step. Every possible final record at this stage really occurs, including those that halt and those that lead to a dead end.

* If two different movement vectors occur, there is a first fork. The common schedule promise fails. This conclusion makes no assertion about acceptance.
* A single vector forces the next positions for all such prefixes. Record whether any final record accepts and continue, even if some prefix accepted, when testing the promise.
* An empty set means there are no more legal steps at or beyond $t$. Complete the unused schedule by stays. The remaining graph just attaches a path, since every tape repeats its current access.

Include initial acceptance separately. If there is no fork through $H$, the accumulated acceptance answer is exact. This also tests the substantive part of a proposed schedule by comparison with each forced movement. On unreachable suffixes one may choose the stationary continuation.

For the cost let $`W_*`$ denote the largest treewidth of a tested prefix, including a first fork when present. With a promised full graph of width $w$ it is at most $w$, by intersecting bags with the prefix. Missing bags can be computed by [Korhonen, v3, Theorem 1.1](https://arxiv.org/pdf/2104.07463v3#page=3). For parameter $q$, in $`2^{O(q)}t`$ time on the simple graph it gives width at most $`2q+1`$ or certifies treewidth greater than $q$. Try $`q=1,2,\ldots`$ through the first success on each prefix, or stop on a certificate beyond a chosen budget. This is sufficient also at width zero. Output length is charged within that time in the algorithm's model. The certificate option can report an exceeded budget, and a successful approximation need not certify optimal width.

Even rebuilding everything at each of the at most $H$ stages, the total deterministic bound after counting and parsing is

```math
 2^{O((W_*+1)\log_2(D+2))}\,(H+b+2)^{O(1)} . \qquad (3)
```

This absorbs polynomial overhead for explicit graph conversion, bag checks, bit operations and sequential tape simulation. In particular the size-only problem is polynomial in unary size on any common-schedule family with $`(w+1)\log_2(D+2)=O(\log(n+2))`$. For a fixed table this includes logarithmic width. On arbitrary inputs the procedure may reach large prefixes or detect a fork. There is no unrestricted decision bound here.

The parameter in (3) measures inner visits. A list of **all** physical laws at level $k$ has up to $`n^{O(k)}`$ entries even for fixed physical letters. Named balls at fixed radius have polynomially many possible answers per centre, and the preorder on $k$ of them costs at most $`k^{O(k)}`$ possibilities. Explicitly indexing all these laws can be superpolynomial already for logarithmic $k$, just from the number of sets. The support test on the inner bags avoids this list and makes no claim to construct a given inventory. All equivalences with balance here use one shared graph at the given size.

## A long nested stream

Here is one fixed inner table described by its finite passes. Take input one mode bit followed by $m$ ones, $`m\ge1`$. Allocate an $m$-bit little-endian counter between delimiters on a second tape, initially zero, and park the input head at the end. Start a stack at position one on a third tape. Write $`N=2^m`$ independently chosen bits, one in each successive position. Read them back in reverse order and accumulate their parity.

For each item, stay on that stack position for one full counter increment, always sweeping all bits and returning to the initial delimiter even if the carry ends early. Overflow on writing changes phase without advancing the stack. Otherwise go right. Overflow on reading ends the test without leaving position one. Otherwise go left. The finite control remembers the phase, carry, mode and parity. With the positive mode accept on even parity. In all other final cases enter a nonaccepting dead state with the same stationary movement. Parse and initialize deterministically in $`O(m+1)`$ moves. This specifies a finite table with one-sided unit moves. No choice alters the movement schedule on any legal prefix.

Use $`a=m+\lceil\log_2(m+1)\rceil+c_1`$ with a fixed constant covering both full sweeps per item and setup. Thus $`H=\Theta(N(m+1))`$, $`\log n=\Theta(m)`$. There are $N$ independent choices giving $`2^N`$ different bit strings, and $`2^{N-1}`$ accepting choices in the positive mode. Even in the negative mode the entire stream precedes failure.

Group together the write and read blocks for the same position $i$ into $`B_i`$, with their counter passes. Include initialization in $`B_1`$ and each stack shift in the source block. Each group has size $`O(m+1)`$. Time edges stay within groups or go between consecutive groups. A stack visit edge stays within its group, including the edge across the long gap. Every counter position used in the loop is swept in every block, including the delimiters, and the parked input is accessed at every step. Thus all their visit edges stay within the same or adjacent groups as well. Bags $`B_i\cup B_{i+1}`$ in increasing $i$ give width $`O(m+1)`$. The unused stationary suffix extends as a path from the first group, since the final move is stationary. These bags can be printed from $m$ and the finite loops in polynomial time in $H$. The bound in (3) applies.

In contrast, each **whole balanced graph** of the one-isolate square compiler at the positive sizes has treewidth between $`2s-2`$ and $`2s`$ for $`s\ge3`$, by the [separate geometric calculation](https://github.com/amcnamara/research-complexity/blob/34b4e349b1fab01a12cef41b51733c407165734f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width/rows.md). Both modes can be decided by arithmetic parsing and the mode bit. Even this much witness width says nothing about the cost of recognizing the sizes.
