# Packing a table index into literal CLOCK rows

DECIDE · [Finite experiment](positions.md) · [Movement checks](Motion.lean) · candidate for review

For the simultaneous experiment the index of a table can cost a positive multiple of $`\log_2 N`$. A linear bound with an unspecified constant conceals the available range. Here is an explicit sufficient rate in the [unary CLOCK syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). The construction refines the [addressed blank-head loader](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax).

Let $`\nu`$ be the unique positive solution of

```math
 2^{-3\nu}+2^{-4\nu}+2^{-5\nu}=1 . \qquad (8)
```

**Literal cost lemma.** For any fixed interpreter on a fixed number of ordinary tapes with a fixed alphabet, supply an arbitrary payload of $P$ bits to it by a literal table of bit length

```math
 K\le P/\nu+O\!\left(\sqrt P\log_2(P+2)\right),\qquad
 \nu\simeq0.405685,\qquad 1/\nu\simeq2.464965 . \qquad (9)
```

The bound is asymptotic. Listing and the initial load cost polynomial time in $`P+1`$. A successful load leaves the original input intact and supplies exactly the payload. There exists such a legal load on every input. Failed guesses never reach the interpreter. The inequality is a sufficient bit cost for this device. No optimality among all descriptions is asserted.

## Equal cost, length and area

One joint row must contain a read, write and move triple for every tape. On an always blank tape, moving left, staying and moving right use respectively 3, 4 and 5 bits. Indeed, blank is symbol zero, the move indices are $`0,1,2`$, and a number $i$ costs $`i+1`$ bits. Represent those three actions by displacements $`-1,0,1`$. For a word $a$ of $r$ such actions, define

```math
 S_a(t)=\sum_{i=1}^t a_i,\qquad
 H(a)=4r+S_a(r),\qquad
 A(a)=\sum_{t=1}^r S_a(t) . \qquad (10)
```

A word of cost $h$ has length at most $`h/3`$. The count $`T_h`$ of such words satisfies $`T_0=1`$, zero for negative indices, and $`T_h=T_{h-3}+T_{h-4}+T_{h-5}`$ for positive $h$. The unequal-duration recurrence is classical, as in [Shannon, section 1, page 3](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=3). Here an induction suffices. The five initial counts for $`3\le h\le7`$ are positive. Bounding the ratios to $`2^{\nu h}`$ above and below on these five indices extends to all later indices by (8). Thus $`T_h=\Theta(2^{\nu h})`$.

Group words of cost $h$ by the pair $`(r,A)`$. There are $`O(h^3)`$ possibilities since $`|A|\le r(r+1)/2`$. Choose the largest class with deterministic tie-breaking. With $J$ the floor of the binary logarithm of its cardinality, this gives $`J=\nu h+O(\log(h+2))`$. Encode $J$ bits by the corresponding zero-based rank among the first $`2^J`$ words of this class, ordered lexicographically. Cost and length fix the total displacement even when it is nonzero.

Take $`h=\lceil\sqrt P\rceil`$ for sufficiently large $P$, and $`T=\lceil P/J\rceil`$. Use a fixed larger minimum $h$ if necessary to ensure $`J\ge1`$ on small inputs, handling the empty payload by a fixed table. Pad the payload with zeros at the end to $`TJ`$ bits. For each successive group of $J$ bits, assign one always blank storage tape. Its chunk is the corresponding word of $r$ actions.

All counts and ranks here are computable with short integer data. Count prefixes by position, accumulated cost, displacement and accumulated area. Appending $v$ adds $`4+v`$ to cost, changes displacement by $v$, and adds the new displacement to area. Each field has polynomially many possible values in $h$, and each count has $`O(h+1)`$ bits. For the fixed target class use the same transitions backwards to count completions. Scanning the possible next actions in order and subtracting whole completion counts implements unranking. Ranking reverses this computation. Even sequential scans of the entire finite array at each access are polynomial in $P$. No table of exponentially many words enters the description.

## One row per action position

There are $r$ joint data rows. In row $i$ the storage triples read and write blank, with moves given by the actions at position $i$ of **all** chunks. These rows share one source state and one target state. To select just the desired row, add a pair of blank flag tapes for each bit of a fixed-length binary row index. Both heads in each pair are initially at zero. Prepare the requested index by advancing just its side of each pair one step. Row $i$ attempts a left move on the side indicated by its own index in each pair, staying on the other side. Any differing bit causes an illegal left move at zero. The correct row returns all flags to zero. Preparing the flags uses one pass over the binary counter, with unrolled bit positions and a constant number of rows per bit.

There is only one joint data row for each index, including the ordinary tape fields. Park the ordinary tape heads on known symbols before dispatch. For example use fixed origin marks, returning to them by scans and storing any needed cursor marks on the work tracks. Save the external first symbol in a separate cell at entry and leave a known symbol under the stationary external head. Restore it on exit. This also works for blank input. All storage and flag tapes are blank everywhere. The preceding and following routines can therefore use fixed transitions on ordinary tapes with specified tuples for the auxiliary heads. The counter, proposed word and work arrays can be rescanned between data rows. No cursor position needs its own state. There is no factor from independently varying scanned symbols on the blank tapes.

## Verifying a chunk by legality

Visit each of the $T$ tape addresses in order. Encode addresses by binary strings of one common width. For one address do the following.

1. Start the storage heads at zero. Scan the address bits, advancing each storage head by one exactly on disagreements with its own address bit. Repeat that scan $`2r`$ times. Only the addressed head stays at zero. Every other head starts the test at some offset $`s\ge2r`$. These rows are unrolled by **address bit**, with the repetition counter on an ordinary work tape.
2. Guess a string of $J$ bits and unrank it into the class to obtain the proposed word $g$. For each action position $i$, advance all storage heads once, dispatch row $i$ as above, and take $`1+g_i`$ common left moves on the storage tapes. This last number is zero, one or two. On a tape containing word $a$ with starting offset $s$, the position after $t$ actions is

```math
 s+S_a(t)-S_g(t). \qquad (11)
```

The first advance makes the data move legal. The common left moves are legal exactly when their final position is nonnegative, given a legal start. Thus for the addressed tape legality through the chunk implies $`S_a(t)\ge S_g(t)`$ at every prefix. The sums of these prefix values agree by the common area. Every prefix is therefore equal, so $`a=g`$. Conversely the honest guess leaves the selected head at zero after each action. Every other head stays legal because the prefix difference is at least $`-2t`$. At the end **all** heads are back at their starting offsets by equal cost and length.

3. Undo the address scans by left moves on exactly the advanced heads. Each returns to zero. Record the verified $J$ bits and continue. After the last address keep the first $P$ bits, restore the input and enter the interpreter. All loops have fixed or computed finite bounds even on failed branches.

The area condition matters. The words with moves $`(1,-1)`$ and $`(-1,1)`$ have equal cost and total displacement. Storing the first and guessing the second would pass every prefix inequality without equality of area.

## Description charge

The data rows contribute exactly $`Th`$ bits on storage triples, summed by tape. There are $`O(\log(P+2))`$ other rows and states, including a chain writing the binary size parameters, the unrolled address and selector passes, and fixed arithmetic, loops and interpreter control. Only $`O(\log(P+2))`$ flags are needed beyond the $T$ storage tapes and fixed ordinary tapes. States are numbered within this logarithmic bound because the $r$ data rows use the same two states. Each such row therefore has only $`O(\log(P+2))`$ further bits for source, target and other triples. Each other row costs $`O(T+\log(P+2))`$ bits. These statements include all prescribed stationary moves. The four unary header counts together cost $`O(T+r+\log(P+2))`$. Use state zero for the start, one final accepting halt and no rows from that halt.

Since $`T,r=O(\sqrt P)`$ and $`Th=P/\nu+O(\sqrt P\log(P+2))`$, the total gives (9). No unrolled state per data row or address is used. The control for this proof can be enormous but fixed. Its overhead is uniform in the stored payload.

## Counting and ranking source descriptions

A separate estimate saves some source bits and gives a necessary width check. Write $`U(z)=z/(1-z)`$, $`B(z)=z+z^2+z^3`$. Let $z$ be the unique solution in $`(1/2,1)`$ of

```math
 U(z)^4 B(z)=1,\qquad \alpha=-\log_2 z\simeq0.979998 . \qquad (12)
```

The left side is strictly increasing from a value below one to infinity. Relax validity by retaining the four unary header counts, at least one tape, the exact row and tape counts in parsing, and the three allowed move fields. Ignore bounds on state and symbol names. If $`a_k`$ is the number of these descriptions of exactly $k$ bits, then

```math
 \sum_{k\ge0} a_k z^k\le U(z)^4,\qquad
 \sum_{j=0}^k a_j=o(2^{\alpha k}). \qquad (13)
```

Indeed a unary field has generating series $U$, a move has series $B$, and a row with $`t\ge1`$ tapes has weight sum $`U^2(U^2 B)^t\le U^4 B=1`$ at this $z$. Here $`U\gt1`$. For each header the required sequence of rows thus has weight sum at most one. Sum the weights of headers. For the second assertion, multiply the partial count by $`z^k`$. Any fixed initial segment tends to zero and the remaining terms are bounded by the tail of the convergent weighted sum.

At length $k$ encode a valid source by its rank in this relaxed list, using $`\lceil\log_2 a_k\rceil\le\alpha k+O(1)`$ bits. Send $k$ separately. Enumeration by rank takes polynomial time in $`k+1`$. Loop over header values bounded by $k$, then count completions of the prescribed sequence of fields by remaining bit length. Each ordinary field can have every positive length fitting the remaining budget, each move length one through three, with exactly one string at each allowed length. The number of prescribed fields is polynomial in $k$ even before discarding impossible headers. These integer counts suffice to rank and unrank in header order and then field order. The true source is validated on its original bits. The relaxed list is used only for lossless storage. The algorithms do not evaluate either real constant numerically.
