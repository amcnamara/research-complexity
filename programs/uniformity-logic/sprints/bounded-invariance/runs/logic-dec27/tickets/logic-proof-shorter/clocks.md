# A matched comparison at the old count

Where do the two complexity assertions from [the comparison](comparison.md#first-separate-existence-from-comparison) give **equivalences**? Keep the earlier exact-size problem with count $`k=\lceil\log_2(n+1)\rceil`$ on each side, and allow a deterministic clock
```math
 2^{O_\theta((k+1)^2)}
```
on input $`\theta,1^n`$. This is a larger clock on the **old** carriers. It charges the same order of time in the data length as polynomial work on unary carriers in the new blocks. As before there is one algorithm and no effective dependence on the fixed description is required.

Use the [window statement](../logic-proof-prescribed/price.md#statement) and [construction](../logic-proof-prescribed/history.md#building-a-witness-and-checking-all-sizes-claimed) at `eaa4402520b36eeb742822d662dc4bb589f2e7fb`. The two hardness directions below use that earlier result as a premise. The unconditional answer for the new count is independent of it.

## One fixed family of queries

Use the [padded universal language](../logic-proof-prescribed/classes.md#one-sentence-suffices) of the earlier result. For clarity, at data length $a$ the format is
```math
 a=2^e(2h+1),\qquad h\ge1.
```
The integer $e$ is a machine index allowing arbitrary ignored padding. Parse a self-delimiting description from its binary writing, reject invalid lengths or descriptions, require zeros after the first $h$ data bits and simulate that machine nondeterministically on the first $h$ bits for $`2^a`$ steps. Denote the resulting language by $J$. Decoding and universal simulation take a fixed polynomial in $`2^a+a`$, so $`J\in\mathrm{NE}`$. For any fixed $`L\in\mathrm{NE}`$ take a padded index large enough to cover its clock at every positive length. The accepted words at the corresponding $a$ are exactly the accepted $h$-bit words for $L$ with the prescribed zero suffix.

Take the one sentence $`\theta_J`$ of the window statement. Fix its constants $d,r$ and define
```math
 k_a=d+ra,\qquad N_a=3\cdot 2^{k_a-2}-1,\qquad
 n_a(x)=N_a+\mathrm{val}(x),\qquad |x|=a\ge1.
```
These sizes all have binary length $`k_a`$. At count $`k_a`$ the exact answer for $`\theta_J`$ at $`n_a(x)`$ is whether some word of $J$ at that length $a$ is lexicographically at most $x$.

| Allowed unary inputs, keeping the old count | Equivalent assertion at the displayed clock |
|---|---|
| Only $`1^{n_a(1^a)}`$ for $`a\ge1`$, one fixed sentence $`\theta_J`$ | $`X_2`$, length nonemptiness |
| All $`1^{n_a(x)}`$, the same fixed sentence | $`M_2`$, the first word or absence |
| All sizes and all sentences, one algorithm | $`M_2`$ |

In the restricted problems take the answer outside the indicated sizes to be no. Membership in the domain is recognizable by counting the unary input, recovering $a$ from the binary length if possible, and comparing the offset with the specified range.

**From graphs to words.** On $`1^h`$ use the fixed padded index of $L$. The last offset queries existence at that length. For comparison with a given $h$-bit word $y$, query the offset of $`y0^{a-h}`$. Appending zeros preserves lexicographic order. Binary search as in [the interval argument](comparison.md#first-separate-existence-from-comparison) yields the minimum, with the last offset detecting absence. The length-zero answer can be computed separately by finite simulation. The number of calls is at most $h+1$. Constructing and writing each graph query costs $`2^{O_L(h+1)}`$, as $`k_a=O_L(h+1)`$. The total charged deterministic time is $`2^{O_L((h+1)^2)}`$. Even the restricted second row thus implies $`M_2`$. An all-input algorithm also works in that row by first checking the domain.

**From words to the last offset.** Apply $`X_2`$ to $J$ at length $a$, or just use the language accepting every word of length $a$ exactly when a guessed edge table at size $`n_a(1^a)`$ works. This second language is in $`\mathrm{NE}`$ directly by tabulating all root tests on one graph, since $`k_a=O(a+1)`$ and the syntax is fixed. Its algorithm costs $`2^{O((k_a+1)^2)}`$. This direction does not need the window correctness result.

**From first words to all inputs.** Here is an explicit uniform upper bound using [the two-view tables](projections.md#what-to-retain-from-the-graph). At fixed count $k$, whenever $`n\gt D_\theta(k)=(2kg)^2`$, a witness has a point outside $C$. Copy it, retaining the edges to all other points and using a legal bit between the original and its copy, available by compatibility at the same word. The new point inherits the old diagonal and all witnesses on other words or other points. No false test is spoiled. Flags remain singletons. Hence the positive answers in that range extend upwards at fixed count.

Use $`z`$ given by one followed by the binary syntax, as in [the earlier encoding here](comparison.md#first-separate-existence-from-comparison). Make one language at length $`m=2^z(2k+1)`$. At a valid positive $k$ read the first $k$ bits as integer $v$. Accept exactly when
```math
 v\ge 2^{k-1},\qquad v\gt D_\theta(k),\qquad W_\theta(v,k).
```
Ignore the suffix. Reject malformed or zero lengths and invalid descriptions. This is a final interval at every length by the extension just proved. It belongs to $`\mathrm{NE}`$ by guessing a single graph and tabulating its root tests, with all costs bounded by a polynomial in $`m+2^k`$. Counters for $`D_\theta(k)`$ have polynomial length in $m$.

Use $`M_2`$ for this one language. When $`n\gt D_\theta(k)`$, compute the least word or absence at $m$ and compare with the binary expansion of $n$ followed by $m-k$ zeros. This costs $`2^{O_\theta((k+1)^2)}`$ since $`m=O_\theta(k+1)`$. For $`n\le D_\theta(k)`$ decide directly at size $n$. For fixed syntax this is a finite set of sizes since $`2^{k-1}`$ eventually exceeds $`D_\theta(k)`$. All constants are charged per sentence with no advice.

## The decision assertion on its own

There is also a precise ordinary time comparison without a graph premise. $`X_2`$ says exactly that every unary language in $`\mathrm{NE}`$ is decidable within $`2^{O((h+1)^2)}`$ on unary length $h$. In one direction use the unary language itself as a binary language rejecting words with zeros. In the other, on unary input guess an arbitrary word of that length and run its nondeterministic test. Equivalently on binary inputs of length $l$ one has
```math
 \mathrm{NTIME}(2^{O(2^l)})\subseteq
 \mathrm{DTIME}(2^{O(4^l)}).
```
Encode an $l$-bit input by the positive integer $h$ whose binary writing is one and those bits. Then $`2^l\le h\lt 2^{l+1}`$. The input can be recovered by counting and stripping the leading one. Apply this encoding in each direction, writing the full unary input when simulating a unary computation. The cost of conversion is polynomial in $h+1$, and zero length on the unary side is a separate finite case. This is the usual tally padding calculation with different clocks on the two sides.

The distinction between the first two rows survives as [an oracle obstruction for the **language** assertions](oracles.md). The table itself is an ordinary comparison. A relative language machine need not compile into an ordinary graph sentence. Finally, with the shorter count on actual graph sizes, [even the last offset loses the intended meaning](comparison.md#the-block-itself). The missing implication for that count starts already at length nonemptiness.

[The arithmetic checks](controls.py) apply the window equivalence as a hypothesis. For all subsets of the binary words at each length one through three and three possible positive index values, they verify the last offset, the queries with zero suffix and extraction of the minimum or absence in at most $h+1$ comparisons. This gives 828 tests of the reduction interface. The actual graph perturbations are separate in [offsets.py](offsets.py).
