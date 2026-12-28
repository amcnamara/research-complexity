# A short CLOCK table for a growing sample test

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [CLOCK grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) · candidate for review

**Lemma.** Let $e$ be a valid CLOCK table of $k$ bits, $`H=2^a`$ with $`a\ge0`$, and let $`q\ge2`$, $`1\le i\lt q`$ be integers. Put $`M=2q^2`$ and $`h=iM/q=2iq`$. One can list a valid table $`V(e,a,q,i)`$ with bit length

```math
 K\le C\big(k+\log_2(a+2)+\log_2(q+1)+1\big) \qquad (1)
```

in polynomial time in the expression in parentheses. The constant $C$ is absolute. For every $`R=r+1`$ with $`2r+M-1\le L=4R`$ its input population has the following interpretation.

Read $r$ bits $x$, then $`r+M-1`$ bits $y$, ignoring the other bits for the test. For $`0\le j\lt M`$ take the word with letters

```math
 w_j[t]=x[t]\mathbin{\oplus}y[j+t],\qquad 0\le t\lt r . \qquad (2)
```

The table has an accepting path exactly when at least $h$ **indices** have a word with a legal path in $e$ accepting through joint transition $H$, including time zero. All branches of the table take at most

```math
 C_0(M+1)(R+H)J^{c_0},\qquad
 J=k+a+\lceil\log_2(R+1)\rceil+\lceil\log_2(q+1)\rceil+10 \qquad (3)
```

ticks on these inputs for absolute constants $`C_0,c_0`$. This lemma bounds the cost of a path in the described table. It assumes no deterministic procedure to find paths.

## One finite interpreter

Imagine first that a work tape supplies the bits of $e$ and the binary numerals for $a,q,i$. All four strings use a self-delimiting frame $`P(v)=1^{|v|}0v`$, with zero written as one binary digit. The entire string has length $m$ bounded by the expression in parentheses in (1) times an absolute constant. In particular the stored exponent costs $`O(\log(a+2))`$ bits, and neither $r$ nor a separate parameter for each sample is stored.

Use a fixed finite number of tapes with fixed alphabets. One scan counts the actual input length $L$ in binary. Test divisibility by four and recover $`r=L/4-1`$, rejecting negative or insufficient lengths. Form $M,h$ and the binary number $H$ on short work tapes. These calculations use polynomial time in $J$ per scanned letter or short field. Copy $x,y$ separately. Tapes can have a marked version of each symbol at the origin. For a reset scan left up to the marked symbol and stay there. All of these are one-sided operations.

Visit the indices in order. Choose whether to include each, requiring exactly $h$ inclusions to accept. This uses binary counters, no list with randomly accessed entries. On inclusion, position a copy head by skipping $j$ letters of $y$, read the two strings in parallel for $r$ letters and write (2). Initialize and check one proposed accepting history of that word as follows. Only successful checks may proceed. Erase and reset before the next index. Equal words at different indices are allowed. An accepting branch certifies all its chosen indices. Conversely any $h$ successful indices can each use a legal history in succession.

## One shared row sequence

The unary header bounds the number of source tapes, rows and states and the alphabet size separately by $k$. Each listed row fixes the full tuple of reads, writes and moves. This permits the following check on a fixed number of physical tapes even as the number of source tapes grows.

1. Retain the current source state and a binary count of steps. Test for the accepting halt **first**, starting at step zero. If nonaccepting at count $H$, reject. Otherwise select one actual row with the current source state by a scan of the description. Copy the entire row to the end of a list, update the state and increment the count. A failed selection rejects. Stop this stage at the first accepting state. Do not accept the input yet.
2. For each source tape in turn replay that **same** row list from the beginning. Use one physical work tape holding $`R+H`$ consecutive cells encoded in equal blocks of $`k+O(1)`$ letters. An origin flag, delimiters and a padded symbol field suffice. The initial contents are the sample word followed by blanks on the first source tape and blanks throughout on the others. Start at block zero. For each row, read the triple for the current tape. Check the requisite symbol and the left boundary, replace the symbol and move to the indicated adjacent block or stay. Reject a mismatch or attempted left move at zero. A path of at most $H$ steps can reach at most block $H$ and the input occupies at most $r$ blocks. The allocated space suffices even on a last move to a new cell.
3. The history passes precisely if every tape passes. The state path is common. By induction on the row list, before each step all projected configurations equal the corresponding components of the joint configuration. The conjunction of the read and movement checks is exactly joint legality, and the prescribed local updates give its successor. Conversely every legal path passes all projections. This includes the empty list for an initial success. A row attaining acceptance at count $H$ is retained and checked. A later success cannot enter the list.

[Projection.lean](Projection.lean) checks agreement for a prescribed list, including the common control and length test. Choosing separate lists would fail even for two blank heads and one transition. Let one row require blank on the first tape and a bit on the second, and the other row require the reverse. Each tape alone admits one row while no joint row is possible.

## Charging the sweeps

Short tapes contain the fixed payload, counters, field positions, and a bounded number of copied rows or blocks. All have length polynomial in $J$. Scanning an explicit row or finding a triple by counting from its beginning therefore costs polynomial in $J$. So do selection and validation of a row, arithmetic on the counters and copying a block. The global state path stage appends at most $H$ rows with the list head at its end. Rewinding and replaying this list use at most $`O((H+1)J^{c_1})`$ ticks per source tape for an absolute $`c_1`$. The physical head for the current simulated tape stays at the current block during other work. Moving it by one block never requires traversing the whole tape. Initialization, erasure and final rewind cost $`O((R+H)J^{c_2})`$ ticks per tape by sequential passes. In particular no hidden operation rewinds the full list or tape after every row.

There are at most $k$ source tapes. Each index also uses at most $`L=4R`$ input positions per scan, with at most polynomial work in $J$ per position. Resets, including clearing the list between indices, have the same bounds. Absorbing the factor $k$ and the fixed loop costs gives (3). Even an unsuccessful branch is capped by the same loops. The construction uses ordinary simultaneous read, write and move rows on a constant number of interpreter tapes. Its nondeterminism is the choice of indices and rows. No history is taken as free input.

## Paying for the payload in unary syntax

Use the [earlier address construction](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) only for writing the data of the interpreter. The [prior review](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md#checking-the-shared-label) checks its address and row counts. The time claim (3) needs the new interpreter above.

Take the least $`b\ge1`$ with $`b2^b\ge2m+1`$. Pad the framed string of the entire payload to $`b2^b`$ bits and arrange it as $`2^b`$ chunks of $b$ bits. Add one initially blank tape per chunk. An ordinary $b$-bit address counter visits every chunk in sequence.

* For a fixed address, scan the counter bits with $b$ position states. Advance each dedicated head by one precisely on disagreements with that position of its own address. Every read and write on these tapes is blank. At the end, only the addressed tape has its head at zero.
* For each bit position in the chunk offer two rows, one for each proposed bit. Attempt a left move on just the tapes whose stored bit differs from the proposal. A wrong proposal attempts a left move at zero and is illegal. A correct proposal moves only heads at positive positions. Restore exactly the moved heads on the next tick and append that bit to the output tape. The affected subsets are literal entries of the row triples.
* Reverse the address scan to undo the advances and increment the counter. Overflow ends the loading phase. Rewind the output and parse its initial frame. Keep the original external word and head untouched throughout, using three cases for blank and the two letters.

The unrolled positions, paired proposals, restorations and counter use $`O(b)`$ states and rows, with $`O(1)`$ ordinary tapes and a fixed alphabet. Loading costs polynomial time in $`m+1`$, absorbed into (3). The fixed interpreter adds a constant number of states and rows. All interpreter rows now include $`2^b`$ stationary blank triples. During loading the dedicated tuples are also fully specified and only a constant number of combinations of ordinary scanned symbols occur per state. Arrange state zero as the loader start and the sole accepting halt last, entered only by the interpreter. Each literal row including both unary state fields costs $`O(b+2^b)`$ bits. The four unary header counts cost $`O(b+2^b)`$ together. The total is $`O(b^2+b2^b)=O(m+1)`$ because $`b\le2^b`$ and minimality gives $`b2^b\le4(2m+1)`$. All entries can be listed in polynomial time in $`m+1`$. This proves (1), including all auxiliary tapes and the final state number.
