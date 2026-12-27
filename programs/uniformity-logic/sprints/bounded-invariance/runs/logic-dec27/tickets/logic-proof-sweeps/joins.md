# Reducing the writer question to one string operation

**Candidate equivalence.** The question can be put on the **same** nondeterministic cubic-space machine, with the **same** output decoder and the **same** path convention. The extra permission is concatenation of two growing strings during the computation. This gives a second sharp polynomial threshold for direct simulation and an exact reformulation of the open unrestricted implication.

## Model and result

Write $`L=L(m)`$ for the [original logarithm](direct.md#model). As in the [signed stream construction](writers.md#an-exact-normal-form-for-sweeping), use a polynomial-time nondeterministic path on parameter $m$ with $`O(L^3)`$ work cells per tape. A full custom proof gives the path choices. For definiteness take custom length $`(m+2)^D`$ with $D$ fixed sufficiently large for a padded choice list, increasing the exponent per description. Unused positions must be zero. Use ordinary binary transitions or a fixed number of choice bits per step. The path is checked on the actual parameter. Invalid types, path failure and any host failure give $`\tau`$. Keep the standard empty and common branches.

Use at most $cL$ initially empty **write-only** string registers. The path can append or prepend one bit to a register. In the extended model it can also use the following operation on distinct registers, with their old contents on the right.

```math
 X_i \leftarrow X_i X_j,\qquad X_j \leftarrow \varepsilon. \qquad (J)
```

There is no copying, reading or dropping of register contents. At halt concatenate all registers once in a chosen permutation, checked for validity. Give this raw word to a fixed deterministic forward decoder with stays, binary parameter and raw length, $`O(L^2)`$ work per tape and polynomial clock in $m+1$. Check its output with the original syntax, name retreat, index, clock and last-move rules at $m$. The identity decoder is allowed. The decoder can expand bits into clauses. It never changes the contents available to the path. Use fixed coefficients and explicit clocks throughout.

Let $`B_0`$ forbid (J) and $`B_{\ast}`$ allow it. Define $B(j,s)$ by allowing at most $j(m)$ operations (J) in which **both** old strings have length greater than $s(m)$. Any number of shorter joins within the clock is allowed. Violation discards the custom result. Assume $j,s$ nonnegative, polynomially bounded and computable from the parameter in polynomial time in $m+1$ and cubic space. Length counters suffice to check the rule.

| Register model | Equivalent ordinary model by exact polynomial-time proof maps |
|---|---|
| $`B_0`$ | $W$ |
| $B(j,s)$ for $`j=O(L)`$, $`s=O(L^2)`$ | $W$ |
| $`B_{\ast}`$ | $C$ |

Each equivalence is by effective transformations for fixed bounds, safe on **all** proofs. It therefore applies to $P$ by composition. For the middle row it suffices to have fixed witnesses for the two big-O bounds. The construction can reject on exceeding either proposed working budget. The two thresholds in that row are sharp for direct simulation into $W$ even separately and even with an unrestricted choice of polynomial-length target proofs. The lower bounds use the common forward decoder.

This formulation builds on [Baschenis, Gauwin, Muscholl and Puppis, Definition 2 and Proposition 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.114/LIPIcs.ICALP.2016.114.pdf#page=5). They relate concatenation-free registers to passes of functional finite-state transducers and note the bounded-concatenation extension. Here the number of registers grows, paths are proof objects, and the target may replace the whole input. We need safe verification of arbitrary path histories, the local crossing simulation and a converse against changed proofs.

## No joins and a bounded number of long joins

A signed stream is implemented by appending for a positive sign and prepending for a negative one. Conversely a register without joins is the reverse of its prepended bits in generation order followed by its appended bits in generation order. Thus two signed streams suffice. An end permutation may be guessed initially and checked at the end. The [verified history sweeps](writers.md#from-one-checked-path-to-sweeps) work with the forward decoder in place of direct printing. Count the raw length, feed the two markers and hold the decoded current bit through stays. If the decoder stops early it can ignore the rest of the already authenticated raw word. Dry validation and replay see the same order and parameter. This proves the first row.

For the middle row store every string of length at most $s$ explicitly until it becomes longer. The buffers together need $`O(L^3)`$ cells. A longer register is represented as an ordered list of nonempty pieces. Each piece supports growth at either end using the two signed streams above.

1. When a short string first becomes long by an insertion or short-short join, create one new piece from its actual bits. For a short-long join prepend the buffered bits in reverse order to the first piece. For a long-short join append to the last piece in forward order. If the new long register has a different name, transfer its list. Other insertions at a long register use its appropriate end piece.
2. Joining two long strings just concatenates their two lists and clears the second. No stream values are reread. The order of pieces already joined can never change.
3. Every piece creation increases the number of live long registers by one. Only a long-long join decreases that number, by one. Starting at zero there are at most $`cL+j`$ creations over the **entire path**, irrespective of the number of short joins. Store the list structure, lengths and controls in the cubic budget. Guess the final piece order and stream numbering, check against the final lists, and create final pieces also for any remaining nonempty short registers. This adds at most $cL$ pieces.

All work including writing out buffers and verifying the final order is polynomial. The number of signed streams is $`O(L)`$. Every successful path gives the required choices in polynomial time, and every accepted history reconstructs its actual contents. The reverse direction uses zero joins.

## Arbitrarily many joins give the full local walk

### From a local walk to registers

Use the same cubic-space checked path as in the [spatial simulation](writers.md#from-sweeps-to-one-checked-path), now enforcing the original $C$ crossing rule. Simulate the visits in increasing cell order and, at each cell, increasing time order. Produce each actual bit together with its one-based rank in the true output, obtained from the verified count in the post-step state. All ranks are distinct and cover an interval from one through the final count.

After **any** prefix of this generation order, at most $`2bL+2`$ disjoint intervals of ranks have been generated. To see this, mark the chronological steps whose visits have already been processed. Strictly earlier cells are marked, strictly later cells are unmarked, and at the current cell there is a prefix of its visits and possibly a prefix of the next visit. A change of mark between adjacent steps needs a crossing of an incident cut or a change within the current cell at its one time threshold. Thus there are at most $`2bL+1`$ changes. Deleting silent steps cannot increase their number. This argument includes cells revisited after long excursions and the two markers.

Maintain one register per maximal interval, with endpoints in ordinary counters. A new rank creates a singleton, extends a neighbor, or fills a one-rank gap, in which case extend the left interval and join the right one to it by (J). Require the rank to be new, and at the end require full coverage. Use the identity decoder. A successful source proof supplies all the choices, and checking one symbol for every visit to its cell prevents inconsistent repetitions.

### From registers to a local walk

The converse needs the physical $C$ head to deliver a possibly very scrambled list of bits. Here is an online certificate for where each bit eventually goes.

- Guess the total raw length $T$ within the clock. Give each nonempty register a closed interval of ranks in $`[1,T]`$, with all intervals disjoint. An insertion into an empty register guesses its singleton rank. An append or prepend to a nonempty one extends by one in that direction. Reject overlaps and out-of-range ranks. A join of nonempty registers must be exactly adjacent in the stated order. Deal with empty operands by transfer. The chosen final order must tile the full interval without gaps. Treat $T=0$ separately by requiring no insertions.
- Induction over operations identifies the contents of each register with its marked interval of bits in rank order. In reverse, every genuine path admits these ranks. A register is always a contiguous substring of the final word, since (J) consumes its operands without splitting or copying. A writer computes ranks by recording the identities of the inserted bits during the path and indexing the final concatenation.
- Mark one event in the checked history per inserted bit with the bit, rank and the direction of its successor, if any. At rank $i$ the bit of rank $i+1$ lies earlier in the physical history iff that rank is already in the union of the occupied intervals. Hence the direction is checked immediately. A rank is never removed from that union. At most $cL$ intervals, each with two polynomially bounded counters, suffice for this check. No extra comparison of all pairs is needed.

Use the [sliced history scans](writers.md#from-one-checked-path-to-sweeps) to validate this entire cubic computation on a single immutable padded proof, ending by positioning at the left marker. These scans cost $`O(L)`$ crossings at every physical cut, even on malformed proofs. A rejected path never enters replay. For a positive $T$ seek rank one from the left. Then seek each next rank by moving monotonically in its recorded direction through the history. Give each event a fixed physical position, for instance the last bit of its fixed-width annotation. One may also use identical copies of each annotation on both sides of its position, checked during validation, so that one can approach it from either side and leave in either direction. Use the actual rank and bit at each event. A forward decoder consumes this raw word with arbitrary stays. A zero-length word supplies only the markers. Check every original charge and fallback, using a dry replay and a second replay for emission.

For a physical cut, the ranks generated on its left form a union of at most $cL$ intervals. Each switch of side in the sequence $`1,\ldots,T`$ occurs at an interval boundary. Thus the seeks between successive events cross that cut at most $2cL$ times. The initial seek, positioning, returns and the extra replay cost only a constant factor and additive constant. Even if scanning a field requires a bounded local reversal, a record is encountered only when a neighboring cut is crossed or the record itself is the destination. Fixed-width fields can be read in either direction with counters. The head may stay put during decoding. No guessed jump or unaccounted final movement is available. The work during replay is squared logarithmic, with a polynomial clock covering repeated scans and the decoder. All nonfallback outputs are guaranteed products of real paths.

This proves the last row. Throughout, failed source proofs can go to the empty proof and fixed branches are copied. No path that merely purports to give a correct ordering can release a different formula.

## Sharpness of the two resources

Suppose first that $`j/L`$ is unbounded. At each sufficiently large $m$ with $`j\ge1`$, take $t$ the largest power of two at most $`\min(j,L^2)`$ and $n$ the largest power of two at most $`L^6`$. For the other case where $`s/L^2`$ is unbounded and $`s\ge1`$, use $t$ the largest power of two at most $`L^2`$ and $n$ the largest power of two at most $`L\min(s,L^5)`$. Small or excluded parameters can have no accepting paths. All computations of $j,s$ are on the path. Give the decoder $t,n$ in a canonical short header appended by the machine at the beginning of register zero.

Use $t$ independently chosen $n$-bit labels, each occurring once forward and once in reverse immediately afterwards. The decoder with simple counters expands these pairs into the [lower-bound template](direct.md#lower-bound-with-many-independent-intervals) with one repetition, including the $m$ final tautological clauses. This takes polynomial time at $m$ and logarithmic work. No further ordering choice is given to the decoder.

1. In the case of many joins, append the chosen bits to register zero as they are chosen. Also prepend each bit to a temporary register. After each label consume the temporary by (J) into register zero. There are just $`t\le j`$ joins of any size.
2. In the case of a large short operand, split each label into at most $L$ consecutive chunks of at most $s$ bits. Append as before to register zero and prepend each bit to the register of its own chunk. After a label consume those registers by (J) in reverse chunk order, obtaining exactly the reversed label. Every join has one short side. The chunk registers are reused at the next label.

A chosen bit can be held in finite control for two insertions. Both machines are globally sound. Every path making a bad choice of format or exceeding any bound is filtered. There are $`2^{tn}`$ distinct intended outputs. For any proposed polynomial proof bound in the **full typed length**, the length is polynomial in $m+1$. Enlarge it to $`S\ge m`$. Along a subsequence in either construction we have simultaneously

```math
 t/L\longrightarrow\infty,\qquad n/L^3\longrightarrow\infty.
```

In particular $`b_E L(S)\lt t`$ and $`c_E L(S)^3=o(n)`$ for each fixed sound $W$ target $E$. The [same splicing argument](direct.md#why-the-record-determines-the-selected-label) bounds the fraction of reachable labels by $`2^{-n+c_E L(S)^3}`$ there. No uniform procedure for short replacement proofs is assumed. This proves sharpness even if the other allowance is zero.

Both examples also admit a direct release check by decoding the supplied labels and checking the template. Thus the thresholds are **not** restrictions on the polynomial-time computation of a general final system.

## The exact missing implication

In this one checked path model the remaining question is whether $`P(B_0)`$ entails $`P(B_{\ast})`$. Equivalently, start with the middle row of the table at $j=L$ and $`s=L^2`$. Remove only the limit on joins of two longer strings. All other resources, syntax, branches, verification of histories and even the decoder rules stay the same. The transformations preserve exact polynomial-time writing, so a solution for this one change suffices in either direction. The unrestricted verifier may change. Polynomial-time writing for a join-free path **conditional on an arbitrary external test** would give a different premise. None of the simulations above presupposes that stronger privilege.
