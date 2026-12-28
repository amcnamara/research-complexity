# Charging a read to competing continuations

Use the [two-stack comparison](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md) at [measured times](phase.md). This gives a finite, input-dependent condition on the physical scans. Its cost is sensitive to what is actually reread. In particular a simulation with no indexed choices can still have work tapes.

## A test on the source

Follow a genuine computation from blank, with guess $j$. Include the setup, writing the answer and every possible failed prefix. Stop the test upon storing the answer. The hold and final relay will be treated separately. The two sides of each tape, omitting the head, are words in the order **away** from the head, ending at the physical boundaries. Use the scheduled length $s$ and include blank cells. A move towards a side pops its word and pushes the written letter on the opposite word. A stay changes neither word.

Choose an integer $`p\ge1`$ and an integer $`m\ge1`$. One may use separate, fixed projections of each tape letter provided their tuple distinguishes every letter. The identity always works. For each projected word $w$ that is about to be popped and has length at least $`p+1`$, write $w$ starting at index zero. Let $u$ be its first $p$ letters. Count, **with overlaps**, occurrences of $`u\sigma`$ throughout $w$ for each possible next letter $`\sigma`$. Let $`N_*`$ be the second largest of these counts, using zero for a missing second entry.

**Test.** The following check must pass for the indicated words only. Break ties for a most frequent continuation arbitrarily. For *each other* continuation, let $N$ be its count. Require $`N\le m`$ or the following condition of the [earlier reading lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#the-sums) for that $N$.
```math
 \delta=\frac{m}{8N},\quad D=\left\lceil\frac{\log(2s^2)}{\delta}\right\rceil,\qquad
 \delta m\gt\log(6D)+(D-1)\log(D/\delta).
```
For an integer-only sufficient test in the second case use $`D'=\lceil(8N/m)\lceil\log_2(2s^2)\rceil\rceil`$ and require
```math
 m^2\gt 8N\left(\lceil\log_2(6D')\rceil+(D'-1)\lceil\log_2(8ND'/m)\rceil\right).
```
All ceilings of binary logarithms here can be computed by integer comparisons. The bound increases with $N$, so it suffices to check $`N_*`$ in this version. In particular one may just use $`m\ge \max N_*`$ with $`m\ge1`$. Neither the total count of the most frequent continuation nor counts at times when these words are not popped enter this bound.

We show that this test suffices at simultaneous cost
```math
 O_d\big((m+1)(p+L+1)\big)
```
beyond the retained indexed choices, with $L$ the strip length. The number of projected words or polynomial identities in this argument does not multiply this **level**.

## Invariant on the laws

Fix the base observations in the [one-step proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#experiments-at-a-time), replacing its time reference by the phase measurement and the retained base specified in [the application](result.md). A row experiment inserts one measured representative with conditional mass one, even when testing a tuple. On a step use the two adjacent representatives. In particular two different word tests can be checked with the same row and the same physical tag. Keep the following invariant for every deterministic prefix reached with this base.

* The control, the head letters and the first $p$ letters of each stack, truncated to its length, are correct in support. A short initial segment is tested by following uncut neighbours from the head. Stack lengths are correct in conditional expectation.
* For each projection and each word $v$ of length $`p+1`$, put a marker at each start of $v$ entirely on this stack. On a stack of length $`w_0`$ the candidate starts are the positions $`i\ge0`$ with $`i+p\lt w_0`$. A test in the laws starts from the pivot, compares to the head and follows at most $p$ more neighbours in the outward direction, rejecting a wrap. It uses no label for an unknown position. Each start is one marker. There is one count for **every** such word, including words that never occur in the comparison stack.
* Under all additional conditionings require that the marker mass for each $v$ equal its actual count $N$. Also require, for $`0\le l\le m`$, the following two moments to agree with the actual ones, indexing the markers in order from zero.
```math
 M_l(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{l},\qquad
 f_i=1\ \text{or the number of all cells strictly nearer than marker }i .
```
As in the [conditional reading lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md), sum over a pivot and $l$ ordered distinct farther markers and divide by $`l!`$. For position include one more cell nearer the head on that stack. Overlap of the tested words is allowed. Distinctness is imposed only on marker starts. These sums do not assume a law on whole words.

Use the larger conditioning allowance for counts, the smaller for moments as detailed below. The deterministic comparison is fixed for all these extra conditionings. At initialization both stacks consist entirely of blanks on the appropriate sides. Lengths follow from the endpoints and row mass. For clarity, on an all-blank side of length $`w_0`$ the eligible starts are exactly the side less its last $`\min(p,w_0)`$ cells, which can be read from the end. Thus the marker mass in the blank case is $`\max(0,w_0-p)`$, and the other counts are zero. When present the eligible starts form an initial interval. The constant moment is the count of sets of $`l+1`$ distinct markers with the nearest as pivot, hence $`\binom{N}{l+1}`$. The position moment is $`\binom{N}{l+2}`$ since the extra nearer cell is also a marker and the pivot is now second. These counts follow by sequential selection using the conditional marker mass and sorting each tested tuple. In particular initialization needs no observation of the whole blank tape.

## One pop and one push

If a full prefix of $p$ cells is observed, presence of another cell agrees with the comparison length. Retain the prefix and the proposed endpoint or its next neighbour. In the first case no other stack cell can occur by immediacy and the endpoint test. In the second the conditional length is at least $`p+1`$. This also proves the shorter truncation checks.

Consider a pop with one more cell present. For a fixed competing word $`v=u\sigma`$ as in the test, apply the reading lemma with letters just marker and background. Its nonconstant letter feature is the same as its constant marker feature. The conclusion is that the **first physical cell is a marker start exactly when it is so in the comparison**. Here are the details ensuring that its proof applies to the longer tests.

1. A disputed start can be retained with the actual window, head, first and last positions and comparison strips. With that reference fixed and $N$ positive, successively take up to $`\min(m,N)`$ nearest possible new starts by extremizing the compared integer key over supported extensions. Retain their windows and strips. Any later distinct marker must be farther by restriction and distinctness of keys. With $`N=0`$ the count already rules out an observed start.
2. At a retained pivot there are precisely its index plus one nonfarther markers. Summing the ordered farther choices uses conditional marker mass after each previous choice. Even after fixing the possible extra nearer cell this gives the exact binomial factor. No name is excluded merely for belonging to a previously observed window. For a pivot outside the retained prefix all its farther choices exclude that prefix, so the previous upper bound on the tail applies. If the first start is disputed, the first position feature differs by at least one, using the actual neighbour.
3. With all $N$ retained, $`M_{N-1}`$ reads the first position. Otherwise these are precisely the hypotheses of [the short-prefix estimate and coefficient argument](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#expose-only-a-short-prefix), with the same $s$ and $N$. This proves agreement also under the second numerical test.

Apply this separately to every nondefault continuation. The exposed prefix is $u$, so the tests force the next letter, including when all nondefault tests say no. A wrong letter on a supported larger tuple would persist on the small disputed observation by restriction. Thus the new exposed prefix is correct after the pop. Shorter sides, pushes and stays use only the old exposed letters, the write and the endpoint check. The old head and its actual neighbour give the next head letter directly.

It remains to propagate **all** the counts and moments, even for frequent words. In passing from a shorter word to the longer one by prepending a letter, every old candidate window survives unchanged. The only new possible start is at the new first position. Its indicator $e$ for the word in question is known from the prepended letter, the shorter prefix and the length check. In a pop, the preceding argument has already forced that shorter prefix. On a step, transport the pivots with their windows and the additional cells by the vertical bijection. Commutation identifies all overlapping windows, and only the old head receives a write. Compare the two stack intervals by preservation of order and the head move. This gives the following identities, writing $N$ for the shorter count and $P$ for the position feature.
```math
 \begin{aligned}
 N^{\rm long}&=N+e,\\[0pt]
 M_l^{\rm long}(1)&=M_l^{\rm short}(1)+e\binom{N}{l},\\[0pt]
 M_l^{\rm long}(P)&=M_l^{\rm short}(P)+M_l^{\rm short}(1).
 \end{aligned}
```
Indeed the added pivot has position zero and all shorter starts are farther. Its multiplier follows by successively summing the choices after establishing the count. Each old pivot acquires exactly one additional nearer cell, regardless of $e$. Changes of length are immediate. For a pop recover the constant moment first. This argument is valid in the two-row sums with any fixed additional observation of the allowed size, by the [same reindexing as for single cells](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#transfer-of-the-tape-assertion). No conditioning used to prove one support implication has to persist in the next step.

## Simultaneous allowance

Let $b$ bound retained indexed decisions, allowing one extra for a disputed cut. Put
```math
 a=10^9(d+2)^2\big(b+2+(m+2)(p+L+2)\big).
```
Use counts and lengths under conditionings through **total** size $`3a`$, moments through $a$, and level $`10a`$ before the weightings, truncated at $n$. The base includes the setup and bottom readings, one horizon and one disputed cut reading besides the decision names. Reserve $`10^8(d+2)^2(L+1)`$ for those readings and the setup operations. A disputed prefix adds at most $`(m+10)(2L+2p+10)`$ retained names before invoking a moment. An individual moment at a conditioning through $a$ needs at most twice this many more including the windows and one-step images before invoking a count. At total size $`3a`$ the remaining space covers the [phase and comparison reserves](phase.md#the-observable-and-its-range), endpoint paths and even $`2000(4m+60)(L+1)`$ for the compared pivots, heads and extra cells, plus $`10(m+10)(p+1)`$ for window paths. The interior of a window uses local neighbours. It does not require a strip per letter. This leaves the same two external limits after a step as before it.

## Periodic parts of a tape

A simple certificate applies when the stack is partitioned into pieces, all pieces are exactly periodic with periods at most $`p/2`$ and their number is bounded. Two continuations of the same prefix inside such pieces must agree by the periodicity argument below. A window crossing a boundary may have a novel continuation. To count these, fix a boundary and a word $u$. If starts of $u$ whose continuation crosses or follows this boundary within the window are $`i_1\lt\cdots\lt i_r`$, their spread is at most $p$. Each gap to the next such start is a period of $u$. A gap of $p$ counts as the trivial period. Except for at most two starts, their continuation is the same as that of a shortest period of $u$.

Indeed, if the shortest period is $g$, any gap $`z\le p-g`$ gives the same continuation since entries $`u_{p-g}`$ and $`u_{p-z}`$ agree. For this use $`u_{p-g-z}`$ and the two periods. If $`g\le p/2`$ there is at most one larger gap, and otherwise there are at most two starts. The last start can be exceptional in either case. This also proves the assertion for an internal continuation of a template of period $`z\le p/2`$, since then $`g\le z`$. Consequently at most two exceptions per boundary suffice. The same count works for one arbitrary short initial or terminal region of length $`O(p)`$ by grouping its starts into intervals of spread at most $p$.

More generally partition *all* candidate starts in nonperiodic portions into such intervals and include every boundary. A tiled portion with period at most $`p/2`$ costs nothing in its interior regardless of length. The bound on the second count is twice the number of exceptional intervals needed. Long constant tallies, timers and repeated identically padded blank slots can therefore be tested by their ends. An answer already in the hold does not even require a continuation test.
