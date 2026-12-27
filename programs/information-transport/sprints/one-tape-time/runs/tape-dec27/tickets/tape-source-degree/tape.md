# One head suffices for all fixed binary degrees

Fix the [row family and address order](rows.md) and the [December machine convention](../tape-source-repeat/test.md#tape-and-control-costs) at `9cb6ebaf7bc2d657cb167f1d7cff7fbd2084be4b`. Let $`n=2^p\ge64`$, $`N=2^n`$, $`d=n-p`$ and $`1\le k\le n/32`$. Assume only $`\mathcal R(d,k)\subseteq Y`$, for example by [the gate estimate](rows.md#charging-the-original-catalogue). Write $`D(i,j)`$ for the Delannoy array with boundary values one and interior recurrence

```math
D(i+1,j+1)=D(i,j+1)+D(i+1,j)+D(i,j).
```

**Theorem.** For each such length and degree there is one deterministic local transition table, with at most $N$ states, whose accepting histories at the specified length are exactly those of $`\mathcal R(d,k)`$. All words have their sole answer within

```math
O\!\left(N D(k+1,k+1)\right)
=O\!\left(N(3+2\sqrt2)^k/\sqrt{k+1}\right)
\qquad (1)
```

bit steps, with an absolute implicit constant. In particular these are $`O_k(N)`$ histories with no false acceptance outside the catalogue. For $`k=2`$ we have $`D(3,3)=63`$ and the claim includes the original minimum threshold $`2^{21}n^3`$ at every admissible dyadic length. Smaller powers of two than 64 have an empty December window.

This is a structural upper bound on how much time can be forced by this completeness premise. A machine deciding the full catalogue would have to answer correctly on its remaining YES words as well.

## Local histories and the missing clock

Use the [local step relation and run](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L22-L57). At each step only the state, current input symbol (including a persistent end marker) and current work bit are visible. Write that cell and move the work head by at most one. The separate input can stay or advance. Both heads start at zero and the semi-infinite work tape is initially all zero. All transitions below are deterministic, including on failures. There is no supplied index, coefficient vector, matrix or clock. The length and degree may be built into the transition table.

Use one $n$-cell scratch row and one $n$-cell counter area at the left end. The low $d$ cells of the counter hold the current row number in increasing bit order. Give each [node](rows.md#where-these-values-occur-in-input-order) one further $n$-cell record, in order of increasing $`m=1+\max T`$, taking $`m=0`$ at the root. Within a tie fix any order. Count the root as record one. The last possible rank among nodes ending by $m$ is $`B(m,k)`$. No initialization is needed. On entry to a row each previously visited record contains the most recent vector at that node. Unvisited records have no semantic constraint.

For a row, the common local history has these properties.

1. Its input advances exactly $n$ times on one scan into the scratch row. The work head then crosses the counter from low to high with the input paused. On the old bits it records the set $U$ of the first at most $k$ ones, and one bit indicating any further one. On the same sweep a carry beginning at one increments the counter modulo $`2^d`$. The overflow bit designates the last row. The head returns to zero. These are ordinary bit carries, with no count of elapsed steps.
2. The row's incident nodes are precisely the initial subsets of $U$ in increasing size, including the empty set. At such a node the scratch vector is the new entry. It replaces the old record. If another node follows, the new scratch vector is the sum of the old and new entries at this node. The old entry then exists by (2) of [the incidence proof](rows.md#where-these-values-occur-in-input-order), since some higher set bit remains. The next node receives exactly the increment in (1) of that proof.
3. The last visit has a predecessor in its own list exactly when $`|U|=k`$ and the extra bit is set. In that case a discrepancy between its old and new vectors sets a persistent failure flag. This compares consecutive entries of every list at depth $k$, including the first and second. A first entry is always free. No shorter list is required to be constant. The root starts at row zero, which has no set bits.
4. At the end of the overflow row the marker and the flag determine the unique answer in a separate final transition. A premature marker while copying or extra data after the specified rows can lead to a rejecting halt. On the specified length a discrepancy leaves the prescribed motion unchanged. No intermediate state is accepting.

Induction in row order proves the record invariant and the claimed consistency condition. In particular two prefixes yielding the same local configuration have identical transitions for the same observed symbols. Information about the next row's first bit during a pause is unnecessary and ignored.

## Realizing each visit with bit steps

Split a vector into eight consecutive chunks of $`a=n/8`$ bits. Consider one visit to the record of rank $r$. A chunk can cross the distance from scratch to record in the state. On a rightward traversal from home the scratch chunk is copied into that state. Its bits are used in order at the target, replacing each old cell with the corresponding new bit. The freed bit of the chunk label now contains the sum of the two bits. A live comparison can set the failure flag at that very step. On the return traversal the sum chunk is deposited in the corresponding scratch cells in reverse traversal order, with each bit in its original position. A terminal visit may discard the sum. Subsequent scratch chunks are untouched until their own traversal.

Each traversal crosses only the prefix through the intended record. The head visits the intervening cells one step at a time, preserving all cells outside that chunk transfer. The head can turn with a stay step. Even with the returns, within-record scans, phase changes and all eight chunks, one visit costs at most $`C n(r+2)`$ local steps for an absolute constant $C$. The row copy, counter sweep, return and marker logic cost $`O(n)`$ per row. No two work cells are read in one step.

## Counting states, including addresses

Write $`B=B(d,k)`$. Retain the single set $U$ using one of $B$ labels and the current depth using at most $n$ choices. The rank of its indicated initial subset is a fixed function of those two fields. The work position from home can be kept exactly in $`n(B+2)`$ choices and updated by the actual moves. The transition table may use those fields to determine the next action, including the chunk bit to use or the label reached by inserting a low position. This is a dependence on the current state only. It does not supply a rank oracle or a second tape head.

For clarity, $`64`$ phases suffice for loading, counter scan, homing, starting a visit, outward sweep with scratch and target portions, return with deposition, ending a chunk or depth, and final inspection or halts. Crossings between portions use the position field. There are eight chunk choices, at most six bits for carry, overflow, excess, failure and spare flags, and one $a$-bit payload. The remaining decisions are functions of these fields. Including the halt states, the count is at most

```math
2^{12} n^3 B^2 2^a.
\qquad (2)
```

Indeed $`64\cdot8\cdot64\cdot3\le2^{12}n`$ for $`n\ge64`$, and halt phases can be reserved within the 64. Undefined off-history cases may reject.

The binomial estimate $`16^n B(n,k)\le17^n16^k`$ follows by summing with weights $`16^{-i}`$. By $`17^8\le2\cdot16^8`$ and $`4k\le a`$, it gives $`B\le2^{2a}`$. For dyadic $`n\ge128`$ we have $`12+3p\le3a`$ (check 128 and double), so (2) is at most $`2^{8a}=N`$. At $`n=64`$, $`k\le2`$ and $`B\le1+58+\binom{58}2=1712`$, so (2) is at most $`2^{60}`$. These states include every quantity that must travel with the work head.

## Adding motion on one run

Each node with parameter $m$ is visited $`2^{d-m}`$ times on **every** word by (2) of [the ordered incidence calculation](rows.md#where-these-values-occur-in-input-order). There are at most $`B(m,k)`$ such nodes and each has rank at most $`B(m,k)`$. Since $`B(m,k)\ge1`$, charging the full trip from home for each chunk separately gives a total at most a constant times

```math
n\sum_{m=0}^d 2^{d-m} B(m,k)^2 .
\qquad (3)
```

The root term already pays the other per-row costs and the final answer. This is a sum along each actual history, including one that fails an early comparison. The rare large ranks receive their own full travel charge.

For completeness put $`W_d(i,j)=\sum_{m=0}^d 2^{-m} B(m,i)B(m,j)`$ and set $`B(m,-1)=0`$. Then $`W_d(i,j)\le D(i+1,j+1)-1`$ for nonnegative $`i,j`$. At depth zero the sum is one. At a successor depth the first term is one and Pascal's identity gives the remaining part as half the sum of the four preceding $`W_d`$ values with indices chosen from $`\{i,i-1\}\times\{j,j-1\}`$. At a negative index $`W_d`$ is zero, matching the Delannoy boundary after subtracting one. Substitution of the four bounds gives $`D(i+1,j+1)-1`$ by the recurrence. This proves (1) from (3). The growth estimate uses [Banderier and Schwer, Why Delannoy numbers?, p. 2](https://arxiv.org/pdf/math/0411128#page=2).

## Scope of verification

[Travel.lean](Travel.lean) proves the finite sum bound and the consequence for any nonnegative charges meeting the per-level inequality. [Control.lean](Control.lean) checks the discounted binomial estimate and the product of label counts under the specified numerical premises. Use the [same environment](rows.md#verification) and compile Initials, Travel and Control in that order. The six added axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The local realization, number of phase fields and timing of the traversals are hand arguments. There is no external machine or transition table used as a subroutine.
