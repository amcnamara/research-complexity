# One accepted message can still cost a logarithmic factor

**Candidate for [scale](../../../../../../OBLIGATIONS.md).** Two fixed deterministic stages can each advance one input bit per step and still require $`\Theta(N\log N)`$ worst-case time to decide their composition on one work tape. The producer emits one bit per step. The consumer uses $`O(\log(N+2))`$ work cells. For **every** input length $N$ the entire target language at that length consists of one word, and the producer attains it. Thus

```math
H=\log_2(1+|\{F(x):|x|=N,\ D(F(x))=1\}|)=1 .
```

The same decision and bounds hold if all output is deferred to the input end marker. There is even a version in which the first bit of the unique accepted word depends on the length parity revealed at the end.

The lower bound counts **work-head moves** through the final answer, on a fixed distribution of accepted inputs. For each sufficiently large $N$, all but a $`2^{-\Omega(N)}`$ fraction cost $`\Omega(N\log N)`$ moves. Even a sound nondeterministic machine has a fast accepting path on at most that fraction. Constants and the starting length may depend on the machine. The argument uses soundness only at the **same length** as the donors.

## Machines and tags

Use a separate binary input that can pause or advance and has a permanent end marker. Each machine starts with one blank work tape, a line or a ray with a detectable wall at its origin. A step sees the finite state and current symbols, can rewrite the old work cell and moves locally by at most one. The channel is append-only and invisible to the producer. The consumer sees only bits and the marker. No length, clock, advice, free reset or intermediate answer is available. Count all steps including initialization, pauses, output and final work. Both stages below use a ray. The fused machine may use either work convention and any encoding.

Each complete input token has four bits $`t_1t_2db`$. The first two give a tag. Use the four two-bit strings in increasing order for digit zero, digit one, delimiter and return. Let $`u(k)`$ be the binary digits of positive integer $k$ written low bit first without redundant high zeros. Write $`\ell(k)=|u(k)|`$. The infinite tag sequence concatenates, for $`k=1,2,\ldots`$,

```math
\#\ u(k)\ R^{\ell(k)+1}.
```

Here $`\#`$ and $R$ are respectively the delimiter and return tags. Form the infinite binary word by replacing **each tag** with its two bits followed by two zero bits. Let $`Y_N`$ be its first $N$ bits, including any partial token.

### The producer

Copy each tag. Emit zero on $d$ and an error bit on $b$. A zero direction pushes $b$ and a one direction pops and compares with $b$. Allow any number of pushes followed by any number of pops. Underflow, disagreement or a push after a pop is an error. Emit one at the first error and on every subsequent bit. An incomplete token performs no error test. No empty-stack condition is imposed at the marker.

Use blank as the empty bottom and keep the head at the current top. On a legal push move right on $d$ and write on $b$. On a pop inspect and compare on $b$ and move left on success. A failed direction test can be held for the next bit. Stay put during tag bits and move right during the permanent error mode. These actions take one step per bit, including malformed endings. The producer is length preserving. For any accepted input, every available tag bit agrees with the corresponding bit of $`Y_N`$, since the first error bit would be at a required zero.

### The consumer

Compare the input with the infinite binary word, accepting at the marker exactly if all bits so far matched. To generate a tag, take its four bit steps to check its two bits and two zeros. Initialize a home mark with the digit one in the next cell during the first delimiter. At a delimiter leave home rightwards with carry one. Scan the binary cells from low to high, generating the **old** digit tags while incrementing in place. At the first blank generate one return tag, write one if there is still a carry, and step left. Generate one further return tag per old digit on the way back. The next tag at home is a delimiter. This produces precisely the stated run of returns, including when the number grows by a digit. All actions fit within the four steps per tag. A mismatch only requires draining. At a partial token the answer uses just the checked bits. This is a uniform linear-time comparison with logarithmic space on every input.

### A hard set within the positives

Write $`\lfloor N/4\rfloor=2m+e`$ with $`e\in\{0,1\}`$. Use the prescribed tags throughout. Push $e$ zero bits and then an arbitrary $`x\in\{0,1\}^m`$. Pop with the reversed $x$. Set any spare direction bit of a partial token to one. Cut after the pushes. Each of these $`2^m`$ words is accepted and any prefix and suffix from **different** choices of $x$ give a rejection. Use the uniform law on $x$. In particular $`Y_N`$ really is attained, including at small lengths.

## Why interchanging two pieces of tape can be detected

Here is the property used in the proof. At length $N$, assume that equal substrings of length $L$ in any two accepted words, possibly the same word, starting at positions congruent modulo a fixed $p$, must start at the same position. Positions count bits from zero. No test for this property is required of the machine.

For the construction take $p=4$, $`b=\lceil\log_2(N+2)\rceil`$ and $`L=4(4b+8)`$. Each such substring contains at least $`4b+7`$ whole tokens. A block of tags for one integer that begins in the first $N$ bits has at most $`2b+2`$ tags, since its index is at most $N+1$. Hence the whole tokens contain a delimiter, the entire ensuing digit string and its first return. The digits identify the integer uniquely. The phase fixes which bits are tags. Equal substrings at that phase must therefore place the same delimiter at the same relative offset, forcing the starts to agree. This uses only the common tags. The data bits can vary arbitrarily.

### The exchange

Take any accepting path. Normalize early acceptance by advancing to the marker with stationary work head. Partition the work tape into equal intervals of $w$ cells called tiles, clipping at a wall if needed. Assign a step to the tile of its **old** work cell. A visit consists of consecutive steps in that tile, ending with the crossing step if there is one. Set aside the initial tile, any clipped tile and the terminal tile including the tile of the last step. A terminal arrival with no steps left can be set aside too. This costs at most four tiles.

For every other visited tile record in local chronological order, for each visit,

* the entry and exit sides,
* the entry state and state just after the exit step,
* the current input symbol at these two events, possibly the marker,
* the input cursor modulo $p$ at these two events.

One visit has at most $`A=36q^2p^2`$ records for $q$ normalized control states, since there are two sides and three input symbols at each end. The record omits the number of bits consumed, the absolute input position, the duration and the tile index.

If two tiles have the same list, exchange their entire histories. In the original global list of visits give the $j$-th visit to either tile the translated steps of the $j$-th visit to the other. Keep all other visits. Form the new input by concatenating the fragments **advanced over** in this order. This permutes whole fragments so its length is $N$.

Each assigned visit starts from its donor's local tape contents, by induction on that tile's visits. Both start blank, the interval lengths agree and the boundary sides match. The crossing step writes only in the departure tile. The recorded states join across all boundaries. So do the current input symbols. In detail, the exit symbol of a visit may already have been inspected during a pause. Every intervening zero-consumption visit preserves that symbol until the next nonempty fragment starts with it, or the permanent marker ends the run. This also covers an advance on a crossing step. The residues propagate from zero because each replacement has the same advance count modulo $p$ as its recipient. Thus the new input admits an accepting path with the same work-tile itinerary. No head is required to jump at runtime.

### A visit must move strictly earlier

Suppose the $j$-th visits in both tiles each consume at least $L$ bits. Call the earlier visit $a$ and the later one $b'$, using their global indices. Let $`\sigma`$ send each visit to its donor under the exchange and let $`s_i`$ be its original consumption. All visits before $a$ map to distinct indices before $b'$, **omitting** $a$. Indeed the two tiles have only smaller local ranks before $a$, and other visits are fixed. The new start of the fragment from $b'$ is therefore

```math
\sum_{i\lt a}s_{\sigma(i)}
\ \le\ \sum_{i\lt b'}s_i-s_a
\ \lt\ \sum_{i\lt b'}s_i . \qquad (1)
```

It has the same residue as its old start. Its initial $L$ bits have thus occurred at two different aligned positions in accepted words, a contradiction. No assumption of equal fragment lengths entered the exchange.

Call a tile light if it has at most $h$ visits. For any one list of length $j$ at most $j$ ordinary tiles with that list can have a visit consuming at least $L$ bits. Assign each such tile any one long local rank and use (1). Consequently there are at most $`\sum_{j=1}^h jA^j\le 2hA^h`$ such light tiles. This step is about **one accepting path**. It does not combine incompatible hard inputs.

## A rectangle bound at any one cut

Fix the length, the cut after $k$ input advances and a movement budget $`D_0\le N^2`$. Here $`1\le k\lt N`$ and $`1\le w,h\le N`$. Set

```math
V=1+\lfloor D_0/w\rfloor,\qquad
B=4+\lfloor V/h\rfloor+2hA^h .
```

For each path under budget some shift of the tiles gives at most $V$ visits, since each movement crosses for exactly one of the $w$ shifts. Mark the set-aside tiles, the tiles with more than $h$ visits, and any remaining tile with a visit consuming at least $L$ bits. The preceding argument gives at most $B$ marked tiles. Even if there are many returns to an unmarked tile, **each** of its visits consumes fewer than $L$ bits.

All inputs having such a path are covered by at most $`2^R`$ rectangles of accepted words at this cut, where for some machine constant $C$ and $`g=\lceil\log_2\max(2,|\Gamma|)\rceil`$ bits per work symbol,

```math
R\le C(V+1)\log_2(N+2)+(V+1)L+gwB. \qquad (2)
```

A rectangle consists of all pairs from a set of prefixes and a set of suffixes. To obtain the cover use a **second**, more detailed record.

1. Split a visit if necessary exactly after the $k$-th advance. Record the shift, the ordered visits, the cut, the mark bits and both endpoints of each visit including control, work location, input cursor and current symbol. The work head stays within $`N^2`$ of home. There are at most $V+1$ visits after the split. No durations are needed. Fixed-width fields and a visit count fit in the first term.
2. Save the bits advanced over before the cut in unmarked visits, in order. Their positions and counts are already specified. They fit in the second term.
3. Save the work contents of each marked tile at the cut once, in coordinate order, padding at a wall. This fits in the third term.

Take any two paths with the same record. Use the first path on marked tiles up to the cut and the second path everywhere else. Before the cut, all advances on unmarked tiles agree with the first input by step 2. The same boundary-symbol argument as for the exchange deals with pauses, now with fixed cursors. In particular the first symbol after the cut is compatible. Each tile follows one history up to the cut, including returns. At the cut the state, positions and entire tape agree with the second path by step 3. The result accepts the first prefix with the second suffix. This proves the rectangle claim even with nondeterminism. A mixed path need not be fast.

### Applying the bound

Take $`w=\lceil\sqrt N\rceil`$, $`h=\lfloor\log_A(N)/4\rfloor`$ and $`D_0=\lfloor\eta N\log_2 N\rfloor`$ for fixed small $`\eta\gt0`$. Eventually $h\ge1$. Then $`V=O(\sqrt N\log N)`$ and $`A^h\le N^{1/4}`$. In (2) the visit fields, short fragments and light or exceptional snapshots together cost $o(N)$ bits. The remaining snapshots cost at most

```math
gwV/h\le g(w+D_0)/h
  \le (4g\log_2 A+o(1))\eta N+o(N).
```

Choose $`\eta`$ so that $`4g\log_2(A)\eta\lt1/32`$. Eventually $R\le N/16$. At the cut after the pushes each all-YES rectangle contains at most one of the $`2^m`$ specified words. The fraction having **any** accepting path within budget is bounded by $`2^{R-m}\le 2^{1-N/16}`$. The law is chosen before the machine. This is a lower bound for deciding the composition, even if its implementation never produces a message.

More generally (2) applies to any such position restriction. An identity submatrix of order $`2^{\Omega(N)}`$ at a cut still gives the same order of movement when $`L=O(N^\alpha)`$ for fixed $`0\le\alpha\lt1`$. Use width $`\lceil N^{(1+\alpha)/2}\rceil`$ and $`h=\lfloor(1-\alpha)\log_A(N)/4\rfloor`$. Then both $`(V+1)(L+\log(N+2))`$ and $`whA^h`$ are $o(N)$ and the heavy term is again an arbitrarily small linear fraction.

## Upper bound and late output

Maintain the producer tape in place. On another track keep the consumer's visited interval with its head and endpoints marked, starting at the producer's current location. On an emitted bit, run the consumer there and return to the producer mark. At each producer displacement translate the consumer interval by one cell, copying from the far end in the direction of travel back toward the trailing end, then clear the vacated cell. The producer may pause its raw input. There are $O(N+1)$ steps of each stage and the consumer interval has $`O(\log(N+2))`$ cells. Thus the exact decision costs $`O((N+1)\log(N+2))`$ including all return walks. This gives the matching worst-case time, with one final bit.

To hold **all** output until the marker, save the producer's output bits at their old work cells on three separate tracks. The initial push phase moves monotonically right, the pop phase monotonically left and the permanent error phase right. Assign the change of direction before the first pop, and assign a failing comparison to its current phase. No phase spends more than a fixed number of bit steps at one cell. Each cell of a track can thus store its bounded list in chronological order. From the final position find home, then sweep the visited interval once per phase in the corresponding direction, emitting each saved list and skipping empty lists. Mark visited cells during the original run so the right endpoint can be found in a sweep. A final movement to a fresh cell requires no saved list there. Rewinds, boundary detection and output all cost $O(N+1)$. This gives the same function with no channel use during input.

For a version whose accepted output is unknown even at its **first** bit until the length is settled, complement every saved bit on emission exactly when $N$ is odd. A parity bit in control suffices. The consumer knows the first bit of the unmodified infinite word. For a nonempty input it infers the putative complement bit from the first bit, decodes while doing the same test, and compares the inferred bit with the actual length parity at the marker. Accept the empty word. The unique accepted word is now $`Y_N`$ or its complement according to parity. Prefixes of the infinite push-only input with the prescribed tags and zero data are all accepted. Stopping at two consecutive positive lengths along that input requires opposite first output bits. The composed decision is unchanged.
