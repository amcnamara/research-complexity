# A search with linear changes and nearly linear travel in the row count

**UPDATE · candidate construction.** The answer to the joint question is yes. There is one fixed local table over a fixed finite alphabet and, for every $`d\ge1`$ and every array of $`2^d`$ rows of $d$ bits, one deterministic preparation before any query. On input $`i\,z`$ it tests $`z=A[i]`$ with one final bit. It rejects every mismatch and accepts each match with probability at least $`2/3`$. On **every** path, including paths of consecutive failed trials and paths with erroneous estimates, it uses

```math
O(d)\ \text{distinct changed cells},\qquad
2^d\,d^{O(1)}\ \text{local steps}.
```

The step bound includes stays and all travel. Changing a cell and restoring it counts once. The preparation may depend on the entire array. There is one unit-speed work head on a line, one separate pausable one-way input with permanent marker and fresh independent fair coins in local transitions. No clock, separate coin reader, coordinate access, reset or intermediate answer is used.

The [earlier construction](../tape-update-choice/choice.md) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c` repeats sweeps whose costs include all child bodies passed in either direction. Simply fixing more levels in that construction leaves a positive exponent overhead. Here the machine samples an arbitrary interior position, estimates its index by repeated reads of that **one marked location**, and occasionally certifies that the remaining physical interval is short. Two different arrangements of counters keep the repeated reads and the sweeps affordable.

## Layout and invariant

All logarithms below are binary. Set

```math
q=\lceil\log(d+1)\rceil+8,\quad
m=\lceil d/q\rceil,\quad D=mq,\quad H=2^D .
```

Thus $`q\ge9`$, $`m\le d\lt 2^{q-8}`$, $`D\lt d+q`$ and $`2^q\lt512(d+1)`$. Prepare slots indexed $`0,\ldots,H-1`$ in order, plus two sentinel slots indexed $`-1,H`$. Each has the same polynomial length in $d$. Indices here refer to the preparation. The machine recognizes delimiters, flags and stored data. It has no position register.

Read the address once into a master area at the left sentinel. Extend with zeros on the right to $D$ bits, obtaining target $t$. A real slot $x$ carries its literal $D$-bit index, the row for its first $d$ bits, and fields described below. The input now waits at $z$. Lengths and the fixed parameters are supplied in the preparation. Start with boundary flags at $`L=-1`$ and $`R=H`$.

There are $m$ rounds. In round $j$ for $`1\le j\le m`$, put

```math
h=jq,\qquad B=2^{D-h},\qquad b=\lfloor t/B\rfloor .
```

Blocks have $B$ real slots. The **goal** is that the left and right boundary indices at round end have block numbers $`b-1`$ and $`b+1`$. Only the following weaker **certificate** controls continued execution,

```math
\lfloor R/B\rfloor-\lfloor L/B\rfloor=2 .
\qquad (1)
```

Here $`\lfloor-1/B\rfloor=-1`$. The certificate implies $`B\le R-L-1\le 3B-2`$ even when it brackets the wrong block. It holds initially for block size $H$. Boundary changes only shrink the open interval. A failure of any required check causes rejection, draining the remaining input.

## A round

Freeze the round's initial left position as a base with its own flag. The active left flag can subsequently move right. Run $`256q`$ pivot trials, rejecting if another sweep would be required after $`2^{h+4q}`$ sweeps in this round in total.

1. Sweep through the slots strictly between the active flags in increasing order. In each slot test for all heads on $`D+1`$ marks. Stop at the first success and flag that pivot. If none succeeds, return to the base and repeat. The sweep limit applies even when the interval has become empty.
2. Estimate the first $h$ index bits of this pivot by the procedure below. If the estimated block number is smaller than $b$ put the left boundary at the pivot. If it is larger put the right boundary there. For equality keep both as they were. Remove the temporary flag. The old boundary loses its active flag when displaced. These operations preserve the order of the boundaries for **all** estimates.
3. When the trials are over, check (1) exactly or reject. Retain the two resulting boundaries for the next round.

At the end $`B=1`$, so (1) leaves exactly one real slot. Compare its literal address with the stored $t$ in full. Only if these agree, compare its row with the remaining $d$ input bits in order. Answer at the marker. This proves soundness, even if many estimates were wrong.

## Reading a pivot with a fixed set of local tests

Distribute the $D$ index bits in order cyclically over 16 fields. For one field with bits $`a_1,a_2,\ldots`$, store the finite binary fraction with successive pairs $`a_1 0,a_2 0,\ldots`$. Pad missing bits by zero through $`\lceil D/16\rceil`$ pairs. A read returns a Bernoulli bit of mean

```math
p=\sum_{s\ge1}2a_s4^{-s}.
```

Compare independent fair bits with the stored binary string in order until unequal, returning one exactly when the random string is smaller. Return zero on equality. This uses bounded local steps, leaves the field intact and needs only a fixed control. A new read uses fresh coins.

For $`K=\lceil h/16\rceil`$ take $`S=2^{4K+4q+8}`$ reads per field. Let $`\widehat p`$ be the empirical mean. When $`|\widehat p-p|\lt 4^{-K}/4`$, rounding $`4^K\widehat p`$ to the nearest **even** integer recovers the first $K$ base-four digits as an integer. Indeed their contribution is even after scaling, and the remaining contribution lies in $`[0,2/3]`$. The total discrepancy is less than one. Reject a malformed result, resolving ties by a fixed rule. Interleaving the decoded digits after dividing each by two gives at least the requested $h$ bits. Chebyshev's inequality bounds the conditional failure probability per field by

```math
\frac{4\,2^{4K}}{S}=2^{-4q-6}.
```

All fields together cost at most $`2^{-4q-2}`$ in failure probability per pivot. Counters, rounding by binary shifts and comparison require $`O(h+q)`$ scratch cells. The distance to that scratch will matter.

## An exact check at logarithmic edit cost

Write $`M=4\cdot2^q`$. At each slot $x$, including the sentinels, provide a small directory indexed by $q$ bits. Entry $j$ holds the $`q+2`$ bits of

```math
\lfloor x/2^{D-jq}\rfloor\bmod M
\qquad(1\le j\le m).
```

Fill unused entries arbitrarily. At round end obtain the two indicated residues and subtract left from right modulo $M$. Before the round, (1) held for block size $`2^q B`$. By monotonicity of the endpoints during the round,

```math
0\le \lfloor R/B\rfloor-\lfloor L/B\rfloor
\le \lceil(R-L)/B\rceil\le 3\cdot2^q \lt M .
```

Hence the computed residue is the exact difference. Require two. This is a deterministic bound on physical span after every successful check. A probabilistic estimate of that span would leave the running time on bad paths uncontrolled.

For clarity, a directory read must return the right entry or fail. Use just the [one-stage divider search](../tape-update-choice/choice.md#how-a-scan-selects-a-physical-divider) at the revision above, with its $q$ address slots filled by copying the stored round number, and leave the external input paused. Here is the needed argument.

* Lay out $`2^q`$ entries with literal numbers and intervening binary bisection dividers. A divider at depth $a$, starting at one, has $`6a`$ test marks. Sweep the current range until the first divider with all heads, repeating empty sweeps. In a genuine range the middle has individual probability $`p_0=2^{-6a}`$. All other probabilities sum to at most $`p_0\sum_{r\ge1}2^{-5r}=p_0/31`$. A successful sweep has probability at least $`p_0`$, so the first winner under repetition misses the middle with probability less than $`1/16`$.
* For $`s=q+3`$ allow $`2s`$ proposal attempts to complete $q$ splits. Mark one proposal at a time. Use $`2s`$ new draws in that range, marking no voters. Follow the next digit at the proposed split only on strictly more than $s$ matches. Until a first wrong split, a batch with fewer than $s$ bad draws passes exactly the middle. The probability of at least $s$ bad draws in $`2s`$ opportunities is at most $`\binom{2s}{s}16^{-s}\le4^{-s}`$ by conditioning along each selected subset. Apply this to each vote batch and to the sequence of proposals, stopping the test at a wrong split. Fewer than $s$ bad proposals suffice if batches are good.
* Reject on a missing divider when needed. Limit the directory read to $`2^{12s}`$ sweeps in total. In any nonempty range of dividers a draw needs at most $`2^{6q}`$ sweeps in expectation. Thus the probability of truncation is at most $`2s(2s+1)2^{6q-12s}\le4^{-s}`$. Overall failure probability is at most $`(2s+2)4^{-s}\le2^{-q-3}`$.
* Require a unique final entry and compare its entire literal number with $j$ by marking progress on the two copies. Only then copy out its data. Thus even a mistaken split cannot yield wrong data. Each attempt changes at most one new divider flag. The guards, counters, address and final progress marks use $`O(q)`$ additional cells. Reset the modified fields by a local pass restoring their prepared values, leaving unchanged symbols alone. Each pass has length $`2^q\,\mathrm{poly}(q)`$ and the entire read takes $`2^{13q}\,\mathrm{poly}(q)`$ steps, polynomial in $d$.

Only one level of directory occurs. Its headers are different from the outer slot headers. It requires no depth parameter in the finite control.

## Success probability

First run one round with exact pivot block comparisons and no sweep cap. Assume previous goals were achieved. The open interval then contains the entire current target block. This stays true throughout the ideal round. For $N$ interior slots the chance of success in one sweep is at least $`N/(4H)`$. Indeed a particular slot wins with probability at least $`(1-(N-1)/(2H))/(2H)\ge1/(4H)`$. By conditioning on success and using the upper bound $`N/(2H)`$ for some success, each interior slot has probability at least $`1/(2N)`$ of being the pivot. The first success over repeated sweeps has this same conditional law.

Write $u$ and $v$ for the numbers of interior slots before and after the target block. Let $`w=u+v`$ and keep potential $`W=w`$ when $`w\ge B`$, zero otherwise. This never increases. When it is positive, the longer side has at least $`w/2`$ slots. A pivot in its half closest to the target, rounding the half size up, leaves at most half of that side. This event has probability at least

```math
\frac{w}{8(B+w)}\ge\frac1{16}.
```

It makes the new potential at most $`3W/4`$. Thus conditional expected potential contracts by $`63/64`$. Initially $`w\le 3\cdot 2^q B`$. If $`w\lt B`$ both endpoints are in the required neighboring blocks, including a sentinel when appropriate. Markov's inequality gives probability of missing the goal at most

```math
3\cdot 2^q(63/64)^{256q}\le 3\cdot2^{-3q}.
```

The expected number of sweeps in this ideal round is at most $`256q\cdot4H/B=1024q\,2^h`$. Consequently the sweep cap costs at most $`1024q\,2^{-4q}`$ in probability. Couple the actual run until a first mistaken estimate, directory failure or timeout, using separate independent coins for the different operations. The bound for an estimate is conditional on any given pivot. Two directory reads suffice per round. The probability of any failure of the desired search is at most

```math
m\left(3\cdot2^{-3q}+1088q\,2^{-4q}+2^{-q-2}\right)\lt 1/3 .
```

For instance $`1088q\le2^{2q}`$ for $`q\ge9`$ and $`m\lt2^{q-8}`$. With no failure the final literal is the target. This establishes completeness for each query separately.

## Local implementation and hard time bound

Write $`L_r,R_r`$ for the certified endpoints after $r$ rounds, including the initial pair at zero. Every subsequent slot tested lies between those two positions. We have the following deterministic bound, even on paths that lost the target,

```math
R_r-L_r\le 3\cdot 2^{D-rq}.
\qquad (2)
```

Use separate fields with disjoint delimiters for the master, scratch, sweep counter, directory, literal, row, offer marks and the 16 fraction strings. A finite number of tracks allows a flag on the slot header for each active role. A position can serve several roles. Searches for a flag are ordinary scans starting on a known side of it. For example the master lies weakly left of the scratch, which is weakly left of the round base. The base is weakly left of both current endpoints and the pivot is strictly between the endpoints. Scans test the current header too when equality is possible. Only headers of the required type participate. Working inside a slot costs at most a polynomial in $d$ for any individual pass or ordinary arithmetic operation.

### Sweep counts at successive left endpoints

The sweep cap is exponential in $h$. Visiting the master for each increment would be too expensive. Each slot has space for $`m+4`$ groups of $q$ counter bits, initially disabled, with delimiters. Use the following counter across slots.

* At the start of round one activate five groups at $`L_0`$. At the start of each later round $j$ append a group at $`L_{j-1}`$. The newer groups are less significant. If the base has stayed put, use the next unused group in that slot. There is always room. The enabled bits are in physical order, most significant first, since the left endpoints never decrease. Tag the two ends of the enabled sequence and give its low end an overflow flag.
* Start each round with these bits zero, clearing the previous counter in a pass if needed. Before each sweep increment, moving left from the low end, skipping disabled cells until the next enabled bit, then return right to the low end. On a carry past the marked high end set the overflow flag upon returning. Permit that sweep and reject before a further sweep. This implements $`h+4q`$ bits exactly, with no random stopping rule.
* From the low end scan to the active left endpoint, then right until a success or the right boundary. On a miss scan left to the base and increment again. On a success return to the scratch for the pivot estimate. Finding and moving boundary flags and returning for another trial require only a constant number of extra passes plus the estimation described below. No full-layout pass is needed on a miss.

Put $`C=2^{h+4q}`$. All sweeps in round $j$, excluding the carry walks, take at most $`C\cdot 2^{D-(j-1)q}\,\mathrm{poly}(d)`$ steps, by (2) at the base. The counter group $r$ places above the low group, numbering from zero, can be visited by a carry on at most $`C/2^{rq}`$ increments. Its slot is at $`L_{\max(0,j-1-r)}`$, with the four extra groups at $`L_0`$. Its distance from the base, including a return and operations in the slot, is at most

```math
2^{D-(j-1)q+rq}\,\mathrm{poly}(d)
```

by (2). Charge a walk reaching that group the round trip to it, allowing overcounting shorter reaches. Multiplication cancels $`2^{rq}`$. Even summed over all groups this costs only $`2^{D+5q}\,\mathrm{poly}(d)`$. This argument applies when the counter overflows, when the active interval empties and when several consecutive groups occupy the same slot.

### Scratch for estimating many pivots

Group rounds as follows. Use $`g=0`$ for round one. For each $`g=1,2,4,\ldots`$ with $`g\lt m`$ group rounds $`g+1,\ldots,\min(2g,m)`$. Place the scratch at $`L_g`$ and keep it there throughout that group. Its used prefix has $`O((g+1)q)`$ cells, enough for $h$, the known round parameters, the needed prefix of $t$, the trial number, decoded pivot bits and all counters for the fraction reads. Only this prefix need change. Copy from the master by single-bit shuttles with progress marks when starting a group. The master holds $`O(D+q)`$ cells and may be revisited between rounds.

Every read travels between the scratch and the unique marked pivot, returning with a single bit. By (2) and the sample count, the cost of a field estimate is at most

```math
2^{D-gq+4\lceil h/16\rceil+4q+8}\,\mathrm{poly}(d)
\le 2^{D+O(q)}\,\mathrm{poly}(d) .
```

Indeed $`h\le 2gq`$ for $`g\ge1`$, and $`h=q`$ for the first group. The scratch stays in place through the exponentially many reads. The total number of **different** cells used for all group scratch areas is $`O(\sum_g(g+1)q)=O(D)`$.

### Other costs and fixed control

Copying the round number for a directory check, shuttling the two residues back, initializing a group, clearing the counter between rounds and comparing the final literal all cost at most polynomially many full traversals in total. A directory can copy in or out one bit at a time via a buffer at its slot. The read itself stays inside that slot. To compare the literal, shuttle between the master and the unique interior slot, marking progress on both strings. Reading the row and advancing on $z$ requires no growing control.

These instructions use only fixed local loops. For a sample limit given by a power of two, allocate one binary counter bit per unit of its exponent and count to overflow. Addition, shifts, carry propagation, bit extraction, and comparisons in a delimited scratch area use ordinary passes over strings with cursor flags, polynomially many local steps per operation. All lengths, including $q$ and the number of rounds, are encoded in the preparation or computed on those strings. Visiting a new slot for a toss requires only its type, a fixed operation and a direction in the state. Counting the 16 fields needs constant control. The two nested search procedures have fixed nesting depth and distinct headers. No level growing with $d$ is carried between slots in the state.

The pivot and boundary flags change at most a constant number of new sites per trial. The directory operations and buffers change $`O(q)`$ new sites per round, the distributed counter uses $`D+4q`$ bits and linear extra flags, and all scratch, master and final comparison changes total $`O(D+q)`$. Static offer marks, fraction strings and slots passed over in transit incur no changes. Thus the total number of distinct changed cells is $`O(D+q)=O(d)`$. There are polynomially many trials and rounds. Combining the time bounds and $`D\lt d+q`$, $`2^q=O(d)`$ proves the asserted hard limit. This conclusion does not follow merely from an expected search time.
