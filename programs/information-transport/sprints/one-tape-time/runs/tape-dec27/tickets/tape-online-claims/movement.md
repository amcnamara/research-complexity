# Many repeated physical reads on one accepting computation

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate theorem · Hand proof

A single terminal decision suffices for a near-quadratic movement bound when the input contains all the claimed answers. The charge below survives reading each claim with its data bit, storing the pairs in any code, and postponing every comparison until after the input ends.

## Word and machine

There are $n$ symbols from the four-letter alphabet of pairs $`(x_i,a_i)`$, indexed from zero. The end marker stays put. Accept exactly when

```math
a_i=\bigoplus_{j\ge0:\,2^j\le i}x_{i-2^j}\qquad(0\le i\lt n).
```

The empty sum is zero. The empty word passes vacuously. For serial binary encoding use two bits per symbol in the displayed order and reject a dangling bit. If extra symbols are allowed, reject them. Deciding this total language needs no promise on the supplied labels.

Use a fixed finite control with a separate one-way input head allowed to stay, one initially blank doubly infinite work tape over a fixed finite alphabet, and one final decision at halt. Each transition reads the two current symbols, writes only at the old work position, and moves each head by at most one. There is no absolute position test, readable clock or reset. The machine receives no length field. Charge every step of preprocessing, scan, pauses, turns and postprocessing. In fact count just unit **moves** of the work head through the verdict. An early decision can be held in the control while draining the input with no further work moves. A binary-input machine could be simulated on pair symbols by remembering the phase in control. Each bit step keeps its work move and only leaving the second bit advances the pair. Malformed serial inputs give no exemption on the even lengths used in the lower bound.

Let $`p=\lfloor\log_2 n\rfloor`$, $`m=2^p`$, $`k=m/2`$ for $`n\ge2`$. Use a single law, uniform $x$ of length $n$ with all claims correct. Call its word $`W(x)`$. For every exact deterministic machine, **except on a fraction** $`2^{-\Omega(n/\sqrt p)}`$ of those words, there are $`\Omega(n)`$ different work-tape boundaries, **each** crossed at least $`\Omega(n/(\sqrt p\log_2(p+2)))`$ times. In particular the moves and hence the total steps are at least

```math
\Omega\!\left(\frac{n^2}{\sqrt{\log_2 n}\,\log_2\log_2 n}\right).
\qquad (5)
```

All asymptotic assertions are for sufficiently large lengths. Constants may depend on the machine. The many-boundary result holds even for **every accepting path** outside that exceptional set if the machine is nondeterministic, sound and complete. Soundness means no accepting path on any invalid word. A choice of a path for each exceptional word suffices in the proof. This extension limits applications to the circuit problem.

After the first crossing of a boundary, each later crossing lands on a previously probed cell, since the preceding crossing departed from that cell. Except for a possible last transition, the next transition probes that cell. Distinct crossing occurrences charge different next transitions. Thus (5) counts repeated physical probes as well. We do not assert that each probe changes the state as a function of the scanned symbol.

## What a crossing record preserves

Fix either a boundary with two sides, or a finite strip with two exterior half-lines. Align the boundary, or the left end of the strip, with zero by translation. In the strip case record its width. Record the initial region. At each crossing record the oriented edge among the region boundaries, the state after moving, the new number of input symbols consumed, and the symbol then under the input head, including the end marker. This last symbol is a **pair** even if the machine crossed while paused. The departed region gets any input advance on the crossing step. No duration or absolute time is sent.

For a complete run, record through the halt. For a prefix, stop just after the advance to index $k$ and before inspecting that index. Record crossings on this last step too. The chronological records fix which positions are advanced over in each region. A visit entered at count $a$ and exited at count $b$ consumes exactly the indices from $a$ through $`b-1`$. Any inspected symbol with index $b$ at its end is covered by the crossing record. At final halt the unconsumed symbol is the end marker, and the prefix stop has no step on index $k$. Zero-advance visits cause no exception.

**Splicing rule.** Given equal records, take all visits to each region from a single chosen donor for that region. Take each input pair from the donor that consumes it. Every visit sees exactly its original input symbols, including symbols shared by paused visits. The initial tape is blank. At reentry the region still contains precisely what its own donor last left. The new work position on entry is forced by the oriented edge, and state and input index agree. Induction reproduces each donor's transitions, including any nondeterministic choices. For the initial visit use its donor's initial head position in the aligned coordinates. Translate the whole assembled computation so that this head starts at the true origin. Blank initial contents and translation invariance justify this change of coordinates. No physical repositioning is performed by the machine. In a prefix splice, keep these aligned coordinates for attaching the remainder.

For at most $c$ crossings the number of records, with width fixed if applicable, is at most

```math
H(c)=3(c+1)(20q)^c\binom{n+c}{c},
\qquad (6)
```

where $q$ is the number of states after normalization. There are at most three starting regions, four oriented edges, $q$ states and five possible held symbols. Each sequence of $j$ counts is weakly increasing in $`\{0,\ldots,n\}`$, hence has at most $`\binom{n+j}{j}`$ possibilities. These bounds also apply when a machine makes arbitrarily many stays between moves. In particular no clock information is being supplied to the verifier.

The splicing and cursor count adapt [the REUSE visit record](../tape-reuse/motion.md) at [the starting revision](https://github.com/amcnamara/research-complexity/blob/89cf4a9d5ab1c3c29b7ecc04c8f1064c02bcc886/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/motion.md). We use two different records according to how advances are distributed. Only the second pays for a snapshot. This distinction matters because a snapshot of linear size could swamp the rank guarantee.

## A balanced boundary

Call a boundary balanced if at least $`n/64`$ of the **first** $k$ advances occur on each side. The location of an advance is the old work-head cell during that transition. It need not be the cell where the input pair was first seen.

Suppose a path has a balanced boundary with at most $c$ crossings through halt. Choose one such path and boundary for each word in this event. Group by complete record. Each group has one fixed set $S$ of indices consumed on the left. Any two members can be mixed on $S$ by the splicing rule. Soundness makes the resulting word valid. By [the fixed-cut calculation (1)](cuts.md), the group has at most $`2^{n-r(S)}`$ words.

In the first $m$ positions both colors occupy at least a $`1/64`$ fraction, as $`m\le n`$. Apply [the dyadic rank inequality (2)](cuts.md) on those $m$ positions. Since $`m\gt n/2`$ and $`u(1-u)\ge1/128`$ there,

```math
r(S)\ge n/(256\sqrt p).
```

Thus the probability of **any** such cheap balanced boundary on **any** accepting path is at most

```math
H(c)\,2^{-n/(256\sqrt p)} .
\qquad (7)
```

There is no union over arbitrary assignments of pairs to sides. The record identifies the assignment. The data have only $n$ free bits. Nothing in (7) treats claims as fresh randomness, or asks for uncertainty in a block conditional on the other supplied labels.

## If advances concentrate in a short strip

Set $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$ for the work alphabet $`\Gamma`$ and $`w=\lfloor n/(256g)\rfloor`$. Suppose some strip of at most $`2w`$ cells has at most $`2c`$ boundary crossings through the advance to index $k$ and fewer than $`n/32`$ of those first $k$ advances outside. Choose one witness path and strip per word. Save the following.

1. The strip width and the combined prefix record (6) for its two boundaries.
2. All exterior pairs advanced over before the prefix stop, in input order. This costs at most $`n/16`$ bits. The record already indicates their indices.
3. The strip contents at the prefix stop, of cost at most $`2wg`$ bits. If the head is inside, include its offset and state.

**These data fix the first** $k$ **data bits.** Take two witnesses with identical saved data. Up to the prefix stop use the interior from the first and both exteriors from the second. This consumes exactly the first witness's prefix, because the exterior pairs agree. It leaves the second witness's entire configuration in aligned coordinates. The exterior histories are its own, the strip snapshot agrees, and the stopping region is determined by the record. If the head is outside, its exact position and state there are the second witness's. If inside, they were saved. Attach the second suffix and continuation through acceptance. The next input symbol has not been inspected, so agreement with the first witness beyond the prefix is unnecessary.

The mixed input must be valid. Its data after the cut and its claims on $`[k,2k)`$ are those of the second witness. The first $k$ data bits are therefore uniquely determined by the unit upper triangular cross matrix from $`[0,k)`$ to $`[k,2k)`$ in [the matrix step](cuts.md#rank-at-every-dyadic-scale). They agree in the two witnesses. This proof does not require decoding a guessed prefix path deterministically.

Each group has at most $`2^{n-k}`$ words. The probability of such a strip is bounded by

```math
(2w)(1+2wq)H(2c)\,2^{\,n/16+2wg-k}.
\qquad (8)
```

The exponent outside the record cost is negative linear since $`k\gt n/4`$ and $`2wg\le n/128`$.

## Charge distinct boundaries on the same path

Choose

```math
c=\left\lfloor\frac{2^{-12} n}{\sqrt p\log_2(p+2)}\right\rfloor .
```

By $`\binom{n+c}{c}\le(e(1+n/c))^c`$,

```math
\log_2 H(c)\le O(\log n)+c\log_2(20qe(1+n/c))
\le (2^{-13}+o(1))\, n/\sqrt p.
```

Indeed $`\log_2(n/c)=(1/2+o(1))\log_2 p`$. Also $`\log_2 H(2c)=o(n)`$. Thus (7) and (8) together cost only $`2^{-\Omega(n/\sqrt p)}`$ in probability.

On any remaining word, take **one** accepting path and let $z$ be a median work cell of the first $k$ advances, with multiplicities. Consider the $w$ boundaries immediately to its left and the $w$ immediately to its right. If both lists had a boundary crossed at most $c$ times through halt, neither selected boundary could be balanced by (7). On each, the side containing $z$ has at least $`k/2`$ advances, so the opposite side has fewer than $`n/64`$. The two boundaries enclose a strip of at most $`2w`$ cells with fewer than $`n/32`$ advances outside and at most $`2c`$ crossings also through the prefix stop. This is excluded by (8). Therefore **all** $w$ boundaries in at least one list are crossed more than $c$ times. Every move crosses only one boundary. This proves (5), with no restart, separate query or required output before halt.

## The same motion bound after arbitrary preparation

Fix any valid prefix and consider $n$ more pairs, ending there. A deterministic run at the cut has one configuration for all continuations. Allow even an arbitrary fixed initial work tape, head and state independent of the remaining data, including arbitrary preparation using the length. The remaining correct claims have the form $`Ax+b`$ for fixed $b$ from the prefix. It cancels in (1) and in the prefix uniqueness argument. The bound on **moves after this cut** in (5) still holds on all but the stated fraction of the $`2^n`$ correct continuations.

Here retain just candidate paths of fewer than $`n^2`$ moves. In (7) record the signed boundary position relative to the initial head, and in (8) the strip origin too. In the median argument all selected coordinates are within $`n^2+w+1`$ of that head. Restrict both exception events to this range. The extra polynomial factors preserve the estimates and the splices now start at identical physical positions without translation. Paths with more moves already pay (5). This version uses no bound on total stationary time. The common configuration premise would require separate justification after a nondeterministic guess made on the fixed prefix.

These are bounds for a control language with supplied labels. They yield no circuit-size decision bound. In particular the accepting-path proof from blank would also have to confront an early circuit guess in any attempted import. The labels and the equal-record substitution test would need to arise from that decision itself.

## Finite checks

Run `python3 -B splice.py` in this directory. [The replay](splice.py) tests 40,962 single errors and as many coordinated changes on every positive length through eleven. It checks that the suffix fixes the first $k$ data bits. Separately a small deterministic test machine moves both ways, rewrites cells, pauses and postprocesses. On five-pair words the replay mixes 9,623 full paths at one boundary and 20,480 prefixes in strips, then compares each assembled trace to a direct run on its mixed input. It includes different aligned starting positions and unequal visit durations. The test machine computes a bit of its own. It tests the local splicing rule without assuming that the machine knows the labels. The asymptotic theorem remains a hand proof.
