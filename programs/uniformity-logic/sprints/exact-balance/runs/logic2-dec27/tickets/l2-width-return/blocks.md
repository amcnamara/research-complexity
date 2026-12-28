# Testing a first difference with a block of arbitrary bits

WIDTH · [Pair experiment](return.md) · [Signed windows](windows.md) · [Scans](passes.md)

Here is a stronger upper bound on unlabelled streams, at the price of a recognizable buffer switch and aligned marks. No repeated bit or deterministic group label is required. The saving concerns a **consecutive** list of payloads. We can obtain the list with two full time measurements and short comparisons per bit, including when the physical scans between bits are long. This does not reduce the price of $z$ arbitrary indexed records.

## Statement

Assume the [ordered fixed-winner experiment](return.md#experiment) with $N$ bits, including the mark, pass, block and measured-time conditions. Assume the $P$-spaced slot and short code hypotheses of [the window argument](windows.md#claim), without its label assumption. Use a guard turn. At a turn by staying on the last data slot use the direct comparison there and apply the proof to the shorter list. The following extra scan details are used.

* As in [the synchronized switch test](https://github.com/amcnamara/research-complexity/blob/c9801d9898f3c77f36e8925a58d8f1aa343ff188/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-stream/scans.md#physical-conventions-used), recognize the logical switch by its first-column instruction and a bounded origin window. There is one per active step. Its time is fixed on the surviving schedules through the return, and the old and updated marks and symbols are still available in corresponding columns. Use the boundary immediately before cleanup in [these passes](passes.md#subsequent-scans). This reads the existing fields only.
* The compared list is one contiguous run of outward moves interrupted only by stays, and one of return moves, also allowing stays. In particular all movement switches of the stream between the specified endpoint switches on either pass belong to the corresponding list. Require the measured horizon plus the full strip length to fit before the time cut, as it does in the examples.

Set $`2\le p\le N`$, $`h_0=\lfloor p/2\rfloor`$, $`r_0=\lceil2\sqrt{N/h_0}\rceil`$, $`b_0=\lceil\log_2(4N)\rceil`$ and $`m=1+2(r_0-1)b_0`$. Keep $F$ for a bounded number of pass, selection, switch and time probes, $W$ for the verified buffer bound and $`l_0`$ for the short strip length in [the comparison cost](return.md#price-of-the-comparisons).

**Claim.** Every pair of outward and returning bits at the same index agrees in joint support at simultaneous level

```math
 O_e\left(F+P+(p+m+1)(1+l_0)\right). \qquad (1)
```

In particular, taking $`p=\lceil N^{1/3}(\log_2(4N))^{2/3}\rceil`$ capped at $N$ gives an additional cost of order $`N^{1/3}(1+\log N)^{2/3}\log(W+2)`$. For one bit use the held or single-pair test. As usual cap the level at the total number of names. The proof uses a fixed schedule verified in the laws, even at the first possibly erroneous read.

## Paying for a list

For outward index $i$ use the **departure** switch of its writing move. At the old stream mark the new mark flag is absent and the updated symbol there is $`A_i`$. For the return use the switch of **arrival** in that position. At the new mark the old flag is absent. That slot's updated symbol is $`B_i`$ by the first actual read, even if this read immediately changes the bit. A stay has the two marks at the same slot. These facts follow from the copy, mark and comparison checks on the laws. In particular the arrival switch need not be the switch of the later indexed reading.

For a prescribed interval of $v$ indices on a single pass, retain full time readings at its two endpoint switches in chronological order, reversing the list on return. Between them, inclusively, use the following predicate with short readings.

1. Test a first-column representative in the closed interval by row order and recognize a switch there.
2. Tie a stream mark to that representative, using the old or updated mark as specified above. Use the block endpoints in that row, with the short strips and order comparisons, to identify that mark. Exclude a stay by the other mark flag at that slot. Read the indicated symbol at the slot.

As in [the short switch observations](https://github.com/amcnamara/research-complexity/blob/c9801d9898f3c77f36e8925a58d8f1aa343ff188/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-stream/cut.md#what-is-retained-per-move), the symbol itself costs a bounded window. We pay also for block comparisons, so we can distinguish the stream from other tapes. A row in this interval can always be measured temporarily. In fact the endpoint at the right was measured through the horizon. An intervening representative has conditional strict prefix count at most that endpoint's time in any further observation, so [the time test](https://github.com/amcnamara/research-complexity/blob/6bf1f2e892ab94ec7f0e7930cf371094b929af79/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md#the-observable-and-its-range) cannot return later. Use the actual verified frames and mark readings at that time to justify the short test. The short strips use the forward direction in these initial rows. A disputed classification needs just one full time and full comparison test. Include the relevant strips in both terms before restricting.

The sum of masses of these tests over their first-column names and auxiliary choices is exactly $v$, even under every additional allowed conditioning. Insert the time reading separately in each term and partition by its value. The measurement of a given first-column representative uses normalized auxiliary choices. Each prescribed moving switch contributes one by conditional unit mass of its representative, boundaries and required mark. Other times contribute zero. For a fixed retained hit, further evaluations using that representative agree and have total mass one, by the same tests. This is a count of distinct first-column names with their normalized readings. It is unaffected by additional coincidences of auxiliary names.

Take $v$ distinct hits and sort them by time order. The result has unit mass. Indeed after $u$ choices the mass left is $`v-u`$, and restricting a simultaneous tuple to any permutation gives the same test with its entries permuted. Divide by $`v!`$ before sorting. Two distinct representatives cannot tie. After fixing the list, no further hit is possible. In a refinement, measure **one** of its entries again. If this gives moving switch number $j$ in the interval, the conditional count of hits strictly before it is $`j-1`$ and of hits after it is $`v-j`$, with numbering from one. The retained entries already exhaust these counts in total. Thus this is exactly member $j$ in the sorted list. This argument determines the time of an entry only with its interval endpoints and exhaustive ordered list.

Consequently the list's payloads agree with the respective indexed record tests. To dispute an entry, insert the switch measurement and the indexed record together and compare the field by [the one-step tests](passes.md#subsequent-scans), including propagation to the first read. The two full readings are temporary. Any two such lists on overlapping index intervals agree on the overlap in supported joint readings, by testing one alleged discrepancy with that same record. Their laws therefore restrict on the common payloads, by inserting both unit experiments under the same conditioning. This works also for an interval of length one. No full list of timed selections is kept.

## Moments for actual payload words

For a word $w$ of length $`1\le u\le p+1`$, write $`A[i,w]`$ for the event that the $u$ outward bits **ending** at index $i$ equal $w$, and use $`B[i,w]`$ for the return list written in outward order. An event with too few bits is empty. For all further allowed observations $E$ we have

```math
 \sum_{i=0}^{N-1} i^l
 \big(\Pr(A[i,w]\mid E)-\Pr(B[i,w]\mid E)\big)=0
 \qquad (0\le l\le m). \qquad (2)
```

These probabilities use only the short list experiments just proved. Here is the simultaneous calculation, since the signed sums in a horizontal row are not themselves probabilities.

Use the [window total](windows.md#boundary-and-interior-of-the-prefix) on the moving live prefix, matching $w$ on the payloads of its $u$ variables. Include $l$ arbitrary ordered starts strictly before the **last** of these variables, with replacement, as in [the power sums](return.md#a-moving-prefix). The starts need not be before the whole window. On an append, old tuples transfer exactly with their earlier choices by the one-factor rule and vertical transfer. On the new last start, the choices sum successively to $`i^l`$ under every retained term, since the number strictly before it is $i$ even under these enlarged conditionings. This is before summing over the signed terms of the new boundary. Use the same argument backwards on the return. No surviving old window uses a new last start as a counter.

It remains to evaluate the expected signed boundary sum on adding the slot of index $i$. Insert the unit experiment for the last $`\min(u,i+1)`$ bits from the corresponding pass. Under each retained list reading the relevant bits are fixed. To see this through the recurrences, apply the [boundary transfer](windows.md#boundary-and-interior-of-the-prefix) back through the last $u$ additions, or to the empty end if reached first. Keep the same one list throughout. At each required end comparison the transferred symbol is forced by the list, using its own temporary switch and record probe. A mismatching last letter makes the boundary zero. On a match remove that variable by the one-factor rule and continue with the shortened word. Thus the sum is one for a complete match and zero otherwise. Only the test of one disputed factor uses actual paths at a time. The list is used to justify the value of this single boundary increment. It can be removed by summation before evaluating other increments, which may use different lists.

At the common turn the total is therefore the sum of these weighted probabilities computed in either direction. This proves (2). Only constant numbers of overlapping lists are used below. The length identity needed for the counters holds under the largest conditioning with lists, counters and signed terms present. This avoids an assumption of joint positivity for a product of many signed gap expressions.

## Keeping the first mismatch

Suppose $a$ is the least index which can disagree in a joint timed reading over the common base. Keep both full disagreeing record terms and refine to a positive pair of lists on

```math
 [\max(0,a-p),\min(N-1,a+h_0)] .
```

Include the endpoints and the actual order and strip readings. Call this whole observation $E$. The lists agree before $a$ by the choice of $a$. More generally the two sides have identical conditional probabilities for any word ending before $a$, by inserting the two corresponding lists and testing one alleged earlier disagreement.

If $`a\lt p`$, use the outward prefix as $w$ of length $`a+1`$. From the total count for $w$ at $`l=0`$ subtract those for $0w$ and $1w$. Every occurrence except the initial one cancels by restriction of block readings. The results on the two sides must be equal by (2), but they are one and zero.

If $`a\ge p`$, take the shared $p$-bit suffix before $a$ and its two extensions by one letter. At least one extension $w$ has no period from one through $`h_0`$. Otherwise for the two periods $d,f$ the common prefix $x$ would satisfy

```math
 x_{p-d}=x_{p-d-f}=x_{p-f},
```

forcing the last letters to agree. This is [Robson's alternative, Lemmas 1 and 2](https://gwern.net/doc/cs/algorithm/1989-robson.pdf#page=1). Two occurrences of $w$ in a list cannot end at a positive separation at most $`h_0`$ by overlap. The same first-difference method appears in [Chase, Section 6.1](https://www.math.kent.edu/~zchase/swtr.pdf#page=8) and the [deterministic stack test](https://github.com/amcnamara/research-complexity/blob/7b9d5ce350fe4ab132e4fe3689cf0e35dae401a1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/endpoint.md#why-one-of-the-two-words-qualifies).

Sign the differences in (2) so that the coefficient at $a$ is one. In the next $`h_0`$ positions that side has no hit. The opposite side can have **one** hit, possibly just one step later. Every one of these events is decided by $E$ and the restriction calculation. Call the exceptional offset $`d_*`$ if it exists. Take $`G(t)=1-t/d_*`$ in that case and $`G(t)=1`$ otherwise. For instance the words starting with $`0^p1`$ and $`0^{p+1}1`$ show why simply asserting separation of the union would be wrong.

Use the quotient $`K_r(X)=(1-T_r(X))/(1-X)`$ from [the first comparison](return.md#testing-the-first-possible-error). In (2) take the linear combination giving the polynomial in $`t=i-a`$

```math
 G(t)\left(\frac{K_{r_0}(1-2t/N)^2}{r_0^4}\right)^{b_0}.
```

It has degree at most $m$ and value one at zero. For $`h_0\lt t\le N`$, the factor raised to $`b_0`$ is at most $`N^2/(r_0^4t^2)\le1/16`$, while $`|G(t)|\le N`$. The sum of the absolute contributions there is thus bounded by $`N^2\,16^{-b_0}\lt1`$. This contradicts (2), since all earlier coefficients vanish and every remaining nearby coefficient is killed. This proves the claimed exclusion. Only the first small interval was fixed. The tail uses arbitrary differences of conditional probabilities in $`[-1,1]`$.

## Simultaneous charge and examples

Count two persistent timed records and two intervals for $E$, then the two additional intervals used in a word comparison or one at a boundary. Each needs its two full time endpoints and at most $`2p+1`$ entries. Each entry uses a bounded number depending on $e$ of starts, marks, frame endpoints, short strips and bounded code fields. A classification or count needs one disputed extra hit, measurement and full comparison, and one further record for the field test. Temporary comparisons of two full measurements use the same reserves as in [the pass charge](passes.md#cost-nesting).

Two rows of signed terms use at most $`2(6(p+2)+m+1)`$ short starts including counters and marks, before a bounded number of extra tests. Only a constant number of actual paths of length $P$ are required, as in [the one-factor substitution](windows.md#one-gap). Include the two measured row references and a single additional pair and start for the length and transfer checks. Thus the extra terms fit (1), with the pass proof and count identities made through this enlarged external budget. No conditional event keeps a timed index while losing its measurement unless the **ordered list with its two measured endpoints** supplies the replacement proof above. The [three-record gluing](streams.md#how-many-records-are-charged) still uses three full timed readings.

For the unlabelled fixed table and $`N=2^r`$ in [the earlier estimate](streams.md#arbitrary-unlabelled-bits), the reduced width and the cost $F$ are unchanged. On the shortest displayed frames the sufficient level becomes $`O_e(N^{1/3}(1+\log N)^{5/3})`$. This still exceeds an arbitrary fixed multiple of $`\log n`$ asymptotically.

For a logarithmic example take $`p=\lceil(r+1)^{2/3}\rceil2^{\lceil r/3\rceil}`$ and use $`u=(r+1)p`$ padding zeros in the input. For large $r$ the degree $m$ is $`O(p)`$. Here $`b=\Theta((r+1)p)`$, $`\log(W+2)=O(r)`$ and $`\log n=\Theta(b)`$. Thus (1) is logarithmic for

```math
 N=\Theta\left(\frac{(\log n)^3}{(\log\log n)^5}\right)
```

independent **unlabelled** bits. To meet the phase test infinitely often use multiples of three for $r$. The ratio of successive values of $`\log j`$ on that subsequence tends to two and $`H^6=o(j)`$. The [record-denominator calculation](streams.md#phase-and-decision-costs) with threshold $`j^{9/4}`$ applies unchanged. The mode and size are still arithmetically easy. The larger-constant logarithmic question on the shortest unlabelled frames remains open.
