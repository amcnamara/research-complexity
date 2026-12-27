# What a repeated substring costs in a one-tape replay

**Structural comparison for [scale](../../../../../../OBLIGATIONS.md).** A fixed dictionary can be reused across all the visits of a computation. Selecting it from a collection can be charged once per packet of visits. Each copy then costs one short description plus one more for each visit boundary strictly inside the copy where a new writing interval begins. This gives a joint bound for fast paths with few copies in both threshold regimes. A pointer to a different submitted word has a separate consistency requirement.

## Exact observations

Use [the query model and packet estimate](../tape-scale-queries/queries.md) and [the certificate rule](../tape-scale-queries/polarity.md#another-price-for-unrestricted-negative-calls) at `69e938735126c4e58ee2eac0151020e14805ebc2`. Logs are binary. At $`N=2^n`$ a deterministic machine decides membership in $`A`$ on every raw word, including those outside the law below. A step sees one input symbol and the symbol under the only work head. The input can pause or advance and has a permanent end marker. The initially blank two-way work tape has a fixed finite alphabet, with writes at the old cell and moves of at most one. Control is fixed and finite. There is a single invisible append-only buffer. A step may append one bit, submit and erase for the true stateless membership bit in $`B`$, or do neither. No readback, length, time or reset signal is available. There is one verdict, and one common submitted length $`M\le N`$. Both polarities of the reply are permitted.

Let $`T`$ be total elapsed steps, $`R`$ the number of submitted calls and $`D`$ the unit work displacements from just before inspecting the last $`L=N/4`$ bits through halt. Thus $`D\le T`$ and $`R(M+1)\le T`$. Costs after the marker count. Use a silent drain with no work motion if necessary after deciding. All words have the same initial $`3L`$ bits under the YES law. Determinism gives the same state, old tape, head and actual pending query prefix at this cut, even after arbitrary earlier work.

A word is exposed if **each** subset of at most $`h`$ of its positions agrees there with some member of $`B`$. The member can vary with the subset. Fix before the draw a nonempty collection of dictionaries. Put $`I=\lceil\log(\text{number of dictionaries})\rceil`$. Each dictionary has at most $`N^C`$ strings of length at most $`N^C`$, for a fixed $`C`$. Choose one dictionary on the realized path and parse each exposed word into nonempty contiguous substrings of entries or single literal bits. Reversal and bitwise complement are optional and independent on each substring. Reuse is unlimited. Let $`F`$ be the least total number of pieces over these choices, counting occurrences on all exposed submissions including any before the cut. Fix ties for purposes of recording. The dictionary and the parse need not be computed by the machine. With no available dictionary the existential event is empty.

## Finite cost bound

Assume the last quarter has consecutive rows of width $`b\le2n`$ dividing $`L`$. Every fixed set of at most $`J`$ rows is jointly uniform under the original law. Put

```math
K=\lfloor Jb/4\rfloor,\qquad g=\lceil\log|\Gamma|\rceil,\qquad
W=\lfloor K/(16g)\rfloor,\qquad d=\lfloor K/16\rfloor ,
```

where $`\Gamma`$ is the work alphabet of size at least two. Take $`1\le W\le K\le L`$. The [earlier partition](../tape-scale-queries/queries.md#group-visits-as-in-the-single-output-proof) gives numbers $`V`$ of visits and $`P`$ of packets satisfying

```math
V\le1+D/W+L/K,\qquad P\le1+L/K . \qquad (1)
```

For a constant $`c_0`$ depending only on the fixed conventions, machine and $`C`$, put

```math
Z=c_0 n(V+F)+PI+R h(1+\lceil\log(M+1)\rceil).
```

Then

```math
\Pr\left[D\le N^2,\quad
\log |A|+Z+2gWL/K+Pd\lt L\right]\le 2^{-d}. \qquad (2)
```

This uses the cost of the **same** run throughout. Multiplying the index price by the number of visits or multiplying every piece price by that number would lose the result.

### Visits and pending writes

Tile the work tape by slabs of width $`W`$, choosing a shift with at most $`D/W`$ crossings by averaging. Assign steps by the old work cell and cut a slab's local sequence just after each $`K`$ input consumptions in it. A visit is a maximal consecutive portion of one resulting sequence. Group whole sequences in first-visit order, closing a packet as soon as it consumes at least $`K`$ bits and retaining a remainder. This proves (1), with at most $`2K`$ consumptions per packet. Two copies of slab contents at each cut cost together at most $`2gWL/K`$ bits over the path.

Keep the [entry, exit and buffer fields](../tape-scale-queries/queries.md#what-crosses-a-visit-boundary) including current input symbols on pauses, states, cursor, relative work positions, visit ordinal, slab, cut and snapshot flags. A submitted query pending at the common cut has name zero. A later submission crossing a visit boundary has the name of its first writing visit. Each visit can bring in one pending word and send out at most one new pending word. Pending names, counts and the reply upon submission of an incoming word are recorded. Non-submitted trailing contents can carry a discard flag. The buffer never reports them. Internal submissions remain wholly within a donor visit. These fixed fields cost $`O(n)`$ per visit, padded to at least $`2b`$. Positions are relative to the cut head and $`D\le N^2`$. Even arbitrarily many internal submissions do not require counting absolute submission ordinals.

The fields determine the writing intervals for the named words. An unchanged name gets the interval between the two counts. An ending incoming word gets the remaining positions through $`M`$. A new outgoing one gets its initial segment. Ignore empty intervals. Each visit writes into at most two named words. The already written prefix at the cut is one additional fixed interval if nonempty. This includes a fully written query waiting only for submission.

### Copy and certificate fields

Give each packet the same $`I`$-bit dictionary index. Give each nonempty writing interval a mode flag and a count field of $`O(n)`$ bits.

* For an exposed named word with $`p`$ pieces and $`v`$ nonempty contributing visits, refine its parse by its writing intervals and the fixed prefix, if any. Two partitions into $`p`$ and $`r`$ intervals have at most $`p+r-1`$ nonempty intersections. Each intersection starts at a left endpoint, and both partitions start at zero. Here $`r\le v+1`$, hence at most $`p+v`$ parts. This counts even the intersections on the fixed prefix. Those bits agree without recording any new data. A copy crossing the cut resumes at its **actual** offset.
* Inside each post-cut interval list the parts in order. Each takes $`O_C(n)`$ bits for entry, first source position, length, direction and complement, or the literal. If the original copy starts at $`u`$ and the new part begins $`t`$ bits into it, its first source position is $`u+t`$ forward or $`u-t`$ backward. The complement flag stays unchanged. The sum of the numbers of parts over exposed named queries is at most $`F+2V`$. [Intervals.lean](Intervals.lean) checks the refinement count, the restriction identity and this summation.
* An unexposed word has a set of at most $`h`$ marked bits inconsistent with every positive. Record each post-cut mark only in the interval writing it, with its actual position and value. Each costs at most $`1+\lceil\log(M+1)\rceil`$ bits. Pre-cut marks are already fixed. No certificate is charged on an exposed negative. Its copied bits are preserved exactly.

These records are prefix-free using the earlier fixed fields, list lengths and termination flags. The intervals and counts determine how many variable entries to read. Total length is at most $`Z+2gWL/K`$. The packet decoding uses its own record with the fixed collection and common initial configuration. A second packet need not contain the rest of the same copy instruction.

### Why the count still works

Fix a reference in the event of (2). In each packet choose a donor from the same event with the identical local record. On an exposed crossing query every post-cut interval has the same decoded bits. On an unexposed one every marked bit survives. Thus the assembled query has the reference answer, including when its submission is delayed. There is no requirement on which dictionary, exposure status or parse the assembled computation might choose. In particular, when an unexposed word changes, its preserved certificate still forces the true answer.

As in [the packet replay](../tape-scale-queries/queries.md#replay-and-count), execute the visits in reference order. On entry each piece has the correct initial slab or matching snapshot. It sees its donor's consumed bits and any held symbol, by agreement at boundaries through the eventual consumption or marker. The buffer is invisible until submission. At submission the true reply agrees with the recorded bit. Queries internal to a visit have their donor's entire history. Induction gives an actual acceptance, with no deadline required for this new run.

For each packet record let $`U`$ be its fixed consumed positions, $`\ell`$ its length, and $`X`$ the distinct tuples there from its realizing donors in the event. All independent choices of tuples give distinct accepted inputs. The product of their counts is at most $`|A|`$. By (2)'s strict inequality some record on the reference must have $`|X|2^{\ell+d}\lt2^{|U|}`$. Indeed multiplying the reversed inequalities would give $`2^L\le |A|2^{Z+2gWL/K+Pd}`$.

For any such record with $`v`$ visits, $`2bv\le\ell\lt|U|`$. Its intervals meet at most $`|U|/b+2v\le 2|U|/b\le4K/b\le J`$ rows. Therefore its occurrence in the event has mass below $`2^{-\ell-d}`$, using uniformity on these fixed positions **before conditioning** on a fast path, dictionary or parse. Summing over the prefix-free records proves (2). The numerical argument is [the packet counting lemma](../tape-scale-stream/Packets.lean) at `f8d6801feb03ac658231f08659784d708477d615` with the new record lengths.
