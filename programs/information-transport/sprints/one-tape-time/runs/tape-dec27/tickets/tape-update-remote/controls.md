# Why the constants and the travel hypothesis matter

Use the [address model and lower bounds](remote.md) at `c7be5ac27b8fdf15b9d1036902391a9e5dc59975`. There are $`m=2^d`$ rows of width $d$. An edit here means a distinct changed cell outside the free center, including a restoration. The two examples below are local machines with deterministic initial tapes, fresh fair coins and just one answer.

1. Even under the move cap, a single positive coefficient for the linear bound cannot serve **all** finite tables.
2. With unlimited moves, even a **single fixed table** can use a coefficient tending to zero as the radius exponent approaches one. In particular a center of radius $`\lfloor m/d^5\rfloor`$ allows only $`O(\log d)`$ exterior edits to suffice. This is consistent with the [supervisor's one-edit lower bound](../../reports/2026-12-27-103044-scratch.md) at `7de3d5f2065acb5a4237dc783a288c0a4375c63e`.

## Selecting a record with wide digits

Fix an integer $`b\ge1`$, let $`q=2^b`$ and consider an $a$-bit address for $`2^a`$ consecutive prepared records, where $`1\le a\le d`$. Pad the address on the left with zeros to $`u=\lceil a/b\rceil`$ digits in base $q$, supplying dummy records as necessary. Put the scratch area in the center and the records to its right. Store the query address in scratch by a single pass. The input may wait indefinitely. The scratch below uses $`O_b(d)`$ sites. The considered centers are always large enough for it eventually.

Use a complete ordered tree of fanout $q$ with the records as leaves. At each node place a divider between every consecutive pair of child ranges. The divider before zero-based child $j$ has type $j$, for $`1\le j\lt q`$. It also carries a flag and a run of $`(b+5)h`$ test marks at depth $h$, starting with depth one. Place two outside guards. As in the [binary scan](../tape-update-choice/choice.md#how-a-scan-selects-a-physical-divider) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c`, boundary flags delimit the active records. The digit and type fit in finite control since $b$ is fixed.

To draw a divider of one requested type, sweep the active interval from left to right. Test only dividers of that type, one fair toss per test mark until failure or all heads. Take the first success. If the type is absent reject. Otherwise repeat empty sweeps. In a genuine active range the divider of that type at its root succeeds individually with probability $`p=2^{-(b+5)h}`$. The total of the individual probabilities for all other dividers of that type in the range is at most

```math
p\sum_{r\ge1} q^r 2^{-(b+5)r}=p/31 .
```

Thus a draw misses the intended divider with probability at most $`1/31`$, using the lower bound $p$ on success somewhere in a sweep.

For a digit $x$, the desired left boundary has type $x$ if $`x\gt0`$, and otherwise remains unchanged. The right boundary has type $`x+1`$ if $`x+1\lt q`$, and otherwise remains unchanged. Let $`s=u+8`$. Allow $`2s`$ attempts **in total** to process the $u$ digits.

* In an attempt draw and mark one proposal of each needed type, at most two. Keep the old boundaries active. For each proposal make $`2s`$ further draws of its own type, counting matches to the flag without marking voters. A flag does not affect the test. Require strictly more than $s$ matches for each proposal.
* On failure clear the proposal flags and retry the digit. On success require ordered boundaries containing at least one record. Promote the proposals and deactivate the displaced boundaries. Only then advance the scratch cursor. All flag searches are ordinary passes to unique marked headers. Reject if the digit list is unfinished after the last attempt.
* Finally require one remaining record and check its entire literal padded address. Put one progress flag on each group of $b$ bits in that one record. Shuttle a digit at a time to compare against scratch. The next unread group is obtained by scanning from the left boundary. Mark this record for subsequent use. Thus success selects the correct record on every path.

Until a first mistaken split, the conditional probability of a bad proposal pair is at most $`2/31\lt1/8`$. The probability of at least $s$ bad pairs among $`2s`$ attempts is at most $`\binom{2s}{s}8^{-s}\le2^{-s}`$, by multiplying conditional bounds at specified attempts and padding early stops. For each of at most $`4s`$ vote batches the chance of at least $s$ misses of its correct divider is at most $`4^{-s}`$. A batch with fewer misses passes precisely a correct proposal. If none of these failures occurs, there are enough correct proposals for every digit.

Use a hard cap of $`2^{(b+12)s}`$ sweeps counted by a binary counter in the center. Even on malformed intervals requiring an absent type takes one sweep to detect. Any other draw has mean cost at most $`2^{(b+5)u}`$ sweeps before truncation. The probability of truncation is at most

```math
4s(2s+1)2^{(b+5)u-(b+12)s}\le2^{-s}.
```

Combining bounds gives failure probability at most $`3\cdot 2^{-s}`$. Each pass, including a return to scratch, can cross the whole layout. No level number is counted in control. Total steps are bounded by the layout length times $`2^{O_b(u)}\mathrm{poly}_b(d)`$ for the selection, with all stay costs included. At most $`4s`$ distinct proposal sites, two guards, $u$ progress flags and one selected-record flag change outside scratch. In particular

```math
E\le 5\lceil a/b\rceil+35 .
\qquad (1)
```

The type and digit can be represented by fixed-width strings with delimited ends. A common finite alphabet suffices even as the state allowance varies with $b$. An address of length zero just selects a sole record.

## Dependence on the finite table under the move cap

Take $`a=d`$. Store the literal row in each record. After selection compare it with $z$ in order, giving one answer at the marker. Drain and reject on selection failure. For fixed $b$ the size is $`O_b(d2^d)`$ and steps on every path are $`2^{O_b(d)}`$, eventually below $`2^{d^2}`$. Every fixed positive radius exponent supplies the needed central scratch. For any proposed universal $`\beta\gt0`$, taking $`b\gt 5/\beta`$ makes (1) smaller than $`\beta d`$ eventually. Each array and each query still meets the one-sided error requirement. Thus in the question the machine must be fixed before choosing a lower-bound coefficient. As usual, finitely many small lengths can use disjoint finite control with the entire array chosen by the initial state and no work movement.

## Recovering a block through repeated silent returns

Now keep $`b=1`$ fixed. Use a center of length $`H=2R+1`$, with $`H/d`$ tending to infinity and $`H\le 3dm`$. Group consecutive rows by the first $a$ address bits, so each group has $`2^{d-a}`$ rows and contains $`P=d2^{d-a}`$ data bits. Take the smallest $`0\le a\le d`$ with $`P\le H/C`$ for a sufficiently large absolute constant $C$. The preparation supplies delimited lengths, keeping the scratch and counters in the center. Use one record per group, selected as above. Store all $d$ address bits centrally so the remaining bits are available after selection.

Each group record contains a static field of length $`2P`$. For its data bits $`x_1,\ldots,x_P`$ place the binary pairs $`x_j\,0`$ in order. On a visit to the selected record, compare a fresh uniform binary string of length $`2P`$ with this field from left to right by one local fair toss per position. Return to the center with a single bit indicating strictly smaller. Unused tosses after a first difference can be skipped. The probability of one is exactly

```math
p=4^{-P}J,\qquad J=\sum_{j=1}^{P}2x_j4^{P-j}.
```

The marked record can be found again by scanning right from the center. No exterior cell changes on these visits. The frozen input stays paused and a fresh comparison gives an independent trial. These are silent returns from the point of view of new input and exterior edits. The old exterior flag identifying the selected record persists.

Take $`S=2^{4P+8}`$ such visits, count the ones and compute their mean $`\widehat p`$ in the center. By the variance bound for Bernoulli trials,

```math
\Pr\left[|\widehat p-p|\ge4^{-P}/2\right]\le 4^{2P}/S=1/256 .
```

Round $`4^P\widehat p`$ to the nearest integer with a fixed tie rule and read the digits of $J$ in base four. Reject a malformed result. A correct result recovers the group and permits direct comparison of the chosen row with $z$. The trial counter, sum, shifts, group and addressing scratch use $`O(P+d)`$ central cells. Ordinary delimited scans suffice for arithmetic. Choose $C$ large enough so these and the selection scratch fit. No growing control or additional reader is needed. The error including selection is less than $`1/3`$ on each query. The computation always halts, though the trial count alone can exceed the move cap by a large factor. This uses finite fields of bits on tape and fair coins only. It is the [probability read of the travel construction](../tape-update-travel/travel.md#reading-a-pivot-with-a-fixed-set-of-local-tests) at `3554343dcaa67e2edbbb7667798e539e2523b73a` applied to actual row data.

By minimality of $a$, the number of exterior edits on every path is

```math
O(1+\max\{0,\log_2(dm/H)\}).
```

Thus at $`R=\lfloor2^{\gamma d}\rfloor`$ a single fixed machine uses $`O((1-\gamma)d+\log d)`$ such edits with an absolute implicit constant. In fact (1) gives limiting upper coefficient at most $`5(1-\gamma)`$. The coefficient in the unbounded-travel theorem cannot be positive uniformly over $`\gamma\lt1`$ for this machine. At $`R=\lfloor m/d^5\rfloor`$ the required exterior edits are only logarithmic in $d$ on this construction. In contrast, the [capped radius bound](radius.md) forces linear exterior changes there. This separates reaching a far region from exploiting a very large number of silent returns to extract its contents.

## Other controls

A sound nondeterministic branch can guess a record from a prepared list of all literal pairs and check the whole query, without changing any site. This also fits the move cap for large $d$. Existence of a correct accepting path supplies no lower bound on its mass under fair choices. A free array-dependent trie in control violates the fixed-table requirement. Choose the initial preparation uniformly among always accepting, always rejecting and an exact literal scan. This meets the per-query error threshold. On every positive it puts at least $`1/3`$ on acceptance without exterior changes and at most $`1/3`$ on acceptance with any changes. The exact branch can carry the address forward across all records using writable buffers and polynomially many moves in $m$. Thus the $`1/3`$ leading term of the forced accepting mass is best possible. None of the arguments requires an answer before the last bit.
