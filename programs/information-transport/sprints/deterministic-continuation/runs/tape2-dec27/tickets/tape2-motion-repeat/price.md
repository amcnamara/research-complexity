# Sharp prices for two kinds of movement on a repeated block

**MOTION · [update](../../../../../../OBLIGATIONS.md) · candidate.** In the low placement of the repeated [SOURCE family](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md), the sharp old-edge price on the matching continuation is quadratic in the length of **one** payload. With polynomial work span, the sharp price on departures from cells nonblank at the cut is smaller by a factor of the address length. Without a location restriction even zero such departures can suffice. The upper bounds optimize these resources separately and spend considerable time.

## The two cuts and the prices

Use [the exact law and cuts](repeat.md#the-family-and-cuts) in increasing binary order. For $`N=2^n`$, $`256n\lceil\log_2 n\rceil\le S\le 2^{n/8}`$ eventually, $`L=2^{\lfloor n/2\rfloor}`$, independently uniform selector set $A$ and payload $`u\in\{0,1\}^m`$ with $`m\sim S\log_2 S`$, complete the prefix with the matching $`f_{A,u}`$ of length $L$. Cut I precedes that last block. Cut II precedes just its last half. Use the exact sprint machine from blank, with one pausable forward input, one local work head, no advice, length or feedback, and one verdict on the full domain. The head can be anywhere at either cut and no pre-cut cap is imposed. Take one configuration per deterministic row. Count actual moves through halt on each continuation.

Let $V$ be the interval reached by the work head up to the cut and $F$ the sites nonblank then. Fix a machine after the law. For all sufficiently large $n$ except for $`2^{-\Omega(m)}`$ of rows, at **both cuts** the following lower bounds hold on the match. The upper bounds below use separate uniform deciders for each resource and each cut, on every matching row at computable schedules specified below.

| Paid after the cut | Lower | Achievable |
|---|---|---|
| Crossings of edges internal to $V$ | $`\Omega(m^2)`$ | $`O(m^2)`$ |
| Unit departures from $F$, if the span up to the cut or the later span is polynomial in $N$ | $`\Omega(m^2/n)`$ | $`O(m^2/n)`$ |
| Unit departures from $F$, with neither restriction | zero is possible | zero |

Each positive lower bound holds with at most $m$ moves per edge or site, even for any individual sound accepting path. Under determinism the same ordinal lists can be forced on exponentially many **machine-dependent altered NO** words from the given prefix, with separate lists for the two tests. Only the match requires a span restriction in the second test. All constants may depend on the machine and the fixed polynomial degree. These are [the intact-core bounds](https://github.com/amcnamara/research-complexity/blob/d6e7bacb91e56f137913d06173095017a4c9a86f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/anchor.md), with the two observations below.

### More copies in the very same placement

In [SOURCE's padding](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#many-exact-cores-with-a-prescribed-ending) use the stated low $j$ bits, then $y$, then the fresh conjuncts successively above those. No point change, order, threshold or minimum-size test needs to change. A point test on $`j+1`$ variables takes at most $`j+1`$ gates. AND the positive variables, OR the variables required zero, negate that OR and combine by AND. With both groups present this uses $j$ binary gates and one NOT. Omit an empty group. Combining with the current table by OR or by AND with the test's complement costs at most two more gates. Thus at the first step crossing above $`c=S-h-k`$ from minimum $e$,

```math
c+1\le e+j+3,\qquad c-e\le j+2 .
```

The whole reduced core fits the low $`a=2j+3`$ bits. This sharpens the safe $`3j+3`$ in repeat.md for precisely the same choice of positions. In particular $`j=\log_2 m+O(1)`$, $`k=\lfloor n/32\rfloor`$ and $`d=\lfloor n/2\rfloor-1-2k`$ give

```math
\log_2(R/m)
=k+d-a-\log_2 m
=15n/32-3\log_2 m+O(1)
\ge 3n/32-O(\log n).
```

Hence $`R\ge m`$ throughout the entire range. With unspecified placement keep the original $`a=d`$ bound $`\Omega(m\min(m,2^k))`$. Neither count assigns independent entropy to the copies.

### Only the address range is needed

In [the interval description](alternatives.md#an-interval-with-few-stored-changes) the cap is used solely to send positions in $`O(n)`$ bits relative to the head. If the pre-cut span has polynomial length, all finite endpoints and stored marks lie that close, regardless of elapsed time. If only the subsequent span has polynomial length, intersect the donated region with that span through the stop as there. This proves the second row under the stated weaker hypothesis.

More generally, let $`n\le b=o(m)`$ and either span have size at most $`2^{O(b)}`$. Take $`s=\lfloor\delta m/b\rfloor`$, $`r=\lfloor\eta m\rfloor`$ in that proof. The record now costs $`O_M(b(1+s)+r)`$ bits with constants also depending on the span exponent. Taking small constants gives the same exceptional mass and $`\Omega(m^2/b)`$ departures. The single complementary progress count is essential to this estimate. In particular it does not cost $n$ bits per crossing.

## Uniform upper controls

For concreteness take $`S=n^2`$ or $`S=\lfloor N^\mu\rfloor`$ for any fixed rational $`0\lt\mu\le1/8`$, and fixed lexical choices in the indicated low placement. The same laws work for all the comparisons. Use [the uniform implementation](controls.md#the-uniform-implementation). Save the raw input and verify canonical prefix membership from scratch for each candidate dimension while holding the last prefix letter. Recover $`A,u`$ by enumeration. If a test fails, keep the raw stream for exact fallback and continue trying later dimensions. Absence of a marker at a prospective end requires recovery of the actual input and continuation, never a verdict for the wrong dimension.

This setup can reuse polynomial space even while taking $`2^{O(S\log(n+S))}\mathrm{poly}(N)`$ steps. There is only one current candidate circuit, one current core and polynomially many other bits needed at a time. Earlier phases sum within this bound. In particular pre-cut motion has been priced. All counters, scans, visits to delimiters and data transfers use a single work head. Different tracks mean a fixed product alphabet.

### Dense storage and old edges

Finish preparation at a new rightmost work position. Immediately on its left store a self-delimiting record of $`n,A,u`$ using $`O(m)`$ cells. All further space to the right is blank. Transfer the record there bit by bit by marking the current source and destination. This costs $`O(m^2)`$ steps including all old edges. From that point copy the incoming data, reconstruct the verified prefix and decide the entire table exhaustively on the fresh side alone. Stronger still, this works on **every** completion of the verified prefix at the candidate length. On extra letters resume the uniform procedure. The work through the real cut of a larger dimension includes all such recovery. The total time allowance above suffices and both spans can be polynomial.

### Storing several bits per marked gap

Instead store the same record in consecutive chunks of at most $n$ bits. For a chunk of $t$ bits, take the integer $x$ with these bits in least significant first order and an additional leading one of weight $`2^t`$. Between a pair of delimiters leave $x$ blank cells. Mark the last chunk. Put the first chunk nearest the right frontier and all old scratch to the left of the last chunk. There are $`O(m/n)`$ delimiters. The gaps have length at most $`2N`$, so the whole layout has polynomial span. Binary counting, followed by a cleanup sweep, prepares the layout in polynomial extra time. Scratch not needed for longer lengths may be erased. The raw backup can remain beyond the last delimiter.

After the cut, use a track in each gap to mark survivors. On its first sweep every blank in the gap counts as live. In each pass keep every second live cell. A parity bit and a count saturating at two in finite control detect the next binary digit and whether the old count was one. If it was one, discard that leading one and proceed to the next gap. Otherwise carry the parity to the output record on the fresh side and return. Two moving flags identify the active gap and the output end. A sweep traverses each delimiter at most constantly many times, even when the surviving cells grow far apart. No cell of the gap belonged to $F$. Reading and marking them after the cut never adds them to $F$.

There are $`O(m)`$ passes and $`O(m/n)`$ old marks encountered per pass, counting a constant number of boundary flags. Thus total departures from $F$ are $`O(m^2/n)`$. At most $`O(m((m/n)N+m))`$ steps suffice for the extraction. Then use exactly the same fresh-side decision as before. For the more general range take chunks of length $b$ for computable $`n\le b=o(m)`$ available within the same time allowance, with the usual increasing schedules. The gap lengths become at most $`2^{b+1}`$ and the price on $F$ becomes $`O(m^2/b)`$.

## Zero departures with an extremely long gap

The location restriction matters for **departure counts**. A machine can even finish on the first originally nonblank cell it encounters. Here is a uniform version with no supplied length. Use separate machines for I and II.

For a candidate dimension $i$ above a fixed finite starting point, let $`r_i`$ denote the remaining length at that cut. Thus $`r_i=2^{\lfloor i/2\rfloor}`$ at I and half that at II. Keep the candidate parity in finite control. Among dimensions of that parity the lengths strictly double. Give each such $i$ a successive interval of **positive** distances containing $`2^{m_i+k_i}`$ integers, one per canonical row in binary order. Start the first interval at one, ordering the intervals by dimension within that parity. Here $`m_i,k_i`$ are the parameters for dimension $i$. Both endpoints and the assigned rank are computable in the stated setup allowance. Up to dimension $n$ the distances are at most $`2^{O(m)}`$ for these schedules.

On a verified prefix of candidate dimension $n$, place a distinguished sentinel at distance $D$ to the left of the cut head, using the assigned rank in the interval for $n$. Leave the head cell and the entire open gap blank at the cut. The raw stream, including the held prefix bit, is to the left of the sentinel. Build the gap by extending to the right of all scratch and cleaning it, with the last frontier mark erased on advancing off the held bit. This costs at most a polynomial in $`N+D`$ beyond enumeration, with no common length initialization.

Record the remaining stream to the right. Try prospective lengths $`r_i`$ in order for the retained parity. Pause when that many bits have been consumed, exposing the next letter or marker. A **probe** extends the inspected initial part of the gap, one new cell leftward at a time. Counters, temporary space and return paths use the already inspected side only. Maintain a mark at the inspected frontier, with the origin marked after the cut. Before each new left step set a finite flag for whether it is the target step. On seeing the sentinel one knows if it is at the target, without taking another move. Repeated sweeps to the counter and back cost at most polynomial time in the greatest distance reached and the stream length. No earlier traversal of the uninspected cell is required.

* On a further bit at length $`r_i`$, probe through the end of interval $i$. If no sentinel occurs, continue to the next length. If it occurs, the real table is longer than this candidate. Recover the saved stream and advance to the next candidate dimension. This expensive case belongs to the earlier budget of that larger dimension.
* On a marker at length $`r_i`$, one must have $`i=n`$ on valid inputs in this phase. A smaller dimension's table would already have ended before this prefix, and a longer word would have triggered recovery at $`r_n`$. All probes so far stopped strictly before the sentinel. On the fresh side enumerate whether the actual remaining word is a canonical identity column at I or a canonical matching half of **some** row at II. Such a row is unique if it exists. At II reject nonmembers by uniqueness of the accepting half. At I use exact raw fallback for nonmembers.
* For a member, probe to the assigned distance of its row. Accept exactly if the sentinel occurs at that distance. Reject if it appears earlier or is still absent. The probes can halt by a stationary verdict even on the sentinel. Correctness follows from the identity matrix at I and uniqueness at II.

A malformed length can use unrestricted fallback. The phases never require knowing $n$ from a free clock. At every true dimension with verified preparation, this gives **zero** post-cut departures from $F$ on all identity columns at I and on all completions at II. All previous traversals were on cells blank at the cut, including the counter work on the fresh side. The exponential extent is fully paid in the setup and the probe budget, bounded here by $`2^{O(S\log(n+S))}\mathrm{poly}(N)`$ steps. It escapes neither the old-edge nor the total motion lower bound.

## Time and reuse

The matching old-edge lower bound is sharp as a **location** constraint with arbitrary paid work elsewhere. It forces movement beyond retention even after a compressed layout or a full copy. It cannot by itself exceed one scan in total time, since $`m^2=o(L)`$. The [single-sweep control](controls.md#one-deferred-scan-from-the-final-half) and [stream bound](stream.md) give sharp $`\Theta(L)`$ post-cut time on the match with arbitrary earlier work. These upper bounds need different layouts. They do not show that linear-cost preparation supplies the suffix verifier.
