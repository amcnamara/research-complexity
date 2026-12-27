# What survives a restoring sweep before the last bit?

**Independent CHECK of the historical statement linked to `tape2-prefix`.** Both parts are confirmed. The deterministic result concerns the [update obligation](../../../../../../OBLIGATIONS.md) at one input cut. A complete copy is consistent with it. This review gives no verdict on later work by PREFIX or on the stronger interval inequality in the historical report.

| Question | Verdict |
|---|---|
| How often can an exact deterministic decider make at most $`AN`$ work moves and leave fewer than $`cN`$ cells changed? | At most $`2^{-\delta S}`$ on a single source fixed before the machine, for each fixed machine and $`A\gt0`$ and all sufficiently large lengths. This holds with or without the specified marker signal. |
| With the signal, can a sound and complete nondeterministic recognizer avoid both costs? | Yes. Every support word has one accepting branch with zero moves and zero edits, including through halt. Other branches can be expensive. |

The cut follows the advance over the penultimate bit, before any inspection of the last bit. A change here means a **surviving difference from the initial tape**. Restored cells cost nothing in that count. The proof below uses one tile at a time, two different prices for its contents, and a direct count of short records. It needs neither compression of adjacent differences nor a group spanning several tiles.

## Source and both YES completions

All logs are binary. Let $`N=2^n`$, $`\ell=\lceil\log n\rceil`$, and let the integer threshold satisfy $`256n\ell\le S\le n^2`$. The word is the truth table in increasing binary order. Use binary AND and OR, unary NOT, free inputs, fan-out and output choice. The calculation includes two constant gates, so either convention works. I used the [pinned source calculation](https://github.com/amcnamara/research-complexity/blob/1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) and checked it as follows.

```math
\begin{aligned}
k&=\left\lfloor(S/(256n))^{1/3}\right\rfloor,
& f&=\lceil\log(nk/\ell)\rceil, & j&=\lceil\log(k\ell)\rceil,\\[0pt]
a&=2^f, & q&=2^j, & t&=aq,\\[0pt]
K&=\lfloor k/8\rfloor, & h&=Kt/2 .
\end{aligned}
```

In this range $`k\to\infty`$ uniformly, $`\ell/2\le f\le2\ell`$, $`1\le j\le2\ell`$ eventually, and $`nk^2\le t\lt4nk^2`$. Thus $`h=\Theta(S)`$. In particular $`K\ge k/16`$ eventually and $`S\lt256n(k+1)^3\le2048nk^3`$, giving $`h\ge S/65536`$. All arguments below concern sufficiently large lengths. One can use a primary input's table at any remaining length.

Write the address as $`(u,x,y)`$ with low fields of widths $`f,j`$. Each high word $u$ indexes a consecutive chunk of $t$ addresses. Regard $u$ as the coefficient list of a polynomial over the field of size $a$, evaluate at $x$, and reinterpret that value's bits as coefficients over the field of size $q$. Evaluate at $y$ to obtain $`c_u(x,y)`$. Both stages use fixed polynomial bases with zero padding on the high end. Use independent fair bits indexed by triples. The table entry at this address is $`U_{x,y,c_u(x,y)}`$. All choices of bases and seed law precede the machine.

**Gate check.** At width $b$, schoolbook products need $`b^2`$ ANDs. Accumulating equal degrees and reducing high degrees by a fixed binary linear map each need at most $`b^2`$ XORs. An XOR needs four allowed gates. Including addition of the next coefficient, $`14b^2`$ gates suffice per Horner step. The two step counts are at most $`n/f`$ and $`f/j`$. Decode the low position and final symbol by trees of literal conjunctions. Partition the symbol indicators into $`s=\lceil q/w\rceil`$ groups of width at most $`w=\lceil\ell/2\rceil`$. Build all subset ORs in each group by adjoining one indicator to a smaller subset. At each position combine the prescribed outputs, mask by its indicator and OR across positions. A bound including shared constants is

```math
14(nf+fj)+2(t+q)+f+2j+2+s2^w+t(s+2).
```

Here $`s\le4k+1`$, so $`ts\le20nk^3`$, $`s2^w=O(k\sqrt n)`$, and $`t+q+\ell^2=o(S)`$. The leading terms use at most $`(28+20)S/256`$, hence the whole bound is below $`S/2`$ eventually. Testing the all-ones address and XORing costs at most $`n+3`$ more. Each source word $z$ and its last-bit flip $`z^*`$ are YES.

**Repetition and coverage.** At the last low address the map from $u$ to the final field value is binary linear from $`n-f-j`$ bits to $j$ bits. The domain dimension exceeds $j$. Add a fixed nonzero kernel vector to the all-ones high word. This gives an earlier position $p$ repeating the last bit on every source word. Thus $`z^*`$ lies outside the support.

For two distinct high words the first evaluations agree on at most the fraction $`n/(fa)\le2/k`$ of outer points by the polynomial root bound. At every other outer point the second polynomials differ, giving agreement on at most $`f/(jq)\le2/k`$ of the inner points. Each chunk has $t$ distinct coordinates. For **every** collection of $`1\le d\le K`$ different chunks the number of distinct coordinates is at least

```math
dt-\binom d2\,4t/k\ \ge\ dt/2 .
```

This variable-size estimate allows each tile to stand alone. It does not make the chunks independent.

## Why a deterministic prefix must handle a zero reply

Fix an exact deterministic decider $M$ on all words, with one verdict, finite control and alphabet, one work head on the integer line and a separate pausable forward input with permanent marker. Each step reads the two scanned symbols, may write the old work cell, moves the work head at most one and advances the input by zero or one. The only optional signal gives exact support membership at the marker. There is no clock, coordinate signal, reset or extra memory. The initial state, head and tape may depend arbitrarily on $`(n,S)`$ and are common to all words at those parameters. Drain after an early verdict without further work moves or edits.

The entire work configuration and motion count at the cut coincide on $z$ and $`z^*`$. A deterministic decider must accept from there on the flipped last bit and a zero support reply at the marker. It may spend arbitrary time afterward. When exchanging prefix pieces, keep donors with the same original last bit $`\beta`$. They preserve the earlier copy at $p$. Appending $`1-\beta`$ therefore gives every mixture the **actual** reply zero. One can first replay with the original last bit and then flip it, because the terminal advance has not read it.

There is a second way to check this inference. Force a zero reply in the continuation only. On any NO word this is the true signal since the support consists of YES words. Any accidentally produced support word is already YES. Thus acceptance under forced zero suffices for the catalogue count even without proving that every mixture stays outside the support. With no signal the same continuation works directly.

## Extract many inexpensive records from a single run

Let $`g\ge1`$ be a fixed bit width for a work symbol and fix $`A\gt0`$. Consider only prefixes with $`T\le AN`$ unit work moves and set

```math
W=\left\lfloor\frac{h}{64g}\right\rfloor,\qquad
D=1+\lceil128gA\rceil,\qquad
L=\left\lfloor\frac{K}{16D}\right\rfloor,\qquad B=N/t .
```

Use tiles of $W$ cells relative to the common starting head. Each unit move crosses a tile boundary for exactly one of the $W$ shifts. Choose a minimizing shift on this run, breaking ties by the least shift. Write $C$ for its crossing count. Then $`C+1\le DN/h`$ since $`W\ge h/(128g)`$ eventually. There are at most $`C+1`$ scanned tiles.

Assign each input bit to the old head's tile on its advancing step. Discard the last, incomplete chunk. At most $C$ more chunks have advances in multiple tiles. Each such chunk contains a crossing between its first and last advancing sites, with disjoint witness intervals. An excursion that returns before the next advance need not split a chunk.

For a tile with $d$ intact chunks in input order use the following rule.

* **Busy, $`d\ge K`$.** Cut its local sequence of steps just after each batch of $K$ intact chunks, on the last advance of the batch. Keep the $`\lfloor d/K\rfloor`$ complete portions. Include every visit in each portion, with full tile snapshots at the two ends. The unused tail stays with the reference.
* **Intermediate, $`L\le d\lt K`$.** Keep all visits to the tile as one portion. The initial contents are fixed by the common preparation and location. The final contents at the cut are the contents just after its last visit.
* **Fewer than $L$ chunks.** Keep the reference steps unchanged.

The last class loses at most $`L(C+1)\le B/8`$ chunks. Partial and split chunks cost at most $`C+1\le B/8`$ eventually, since $`K\to\infty`$. Each contributing tile supplies at least $`d/(2K)`$ portions. Their number $G$ satisfies

```math
G\ge\frac{3B}{8K}=\frac{3N}{16h}\ge\frac{N}{8h}.
```

A visit ends at a crossing, a local cut or the end of the prefix. A crossing writes only its departing cell. A coincident cut ends that visit once. There are at most $`C+1+G\le(8D+1)G`$ visits in total. At most a quarter of the portions have more than $`4(8D+1)`$ visits.

Choose $`0\lt\epsilon\lt1/2`$ so that $`H_2(\epsilon)+g\epsilon\le1/(256D)`$, where $`H_2`$ is binary entropy. Set $`c=\epsilon/32`$. If fewer than $`cN`$ cells differ at the cut, fewer than $`N/(32h)\le G/4`$ intermediate tiles have more than $`\epsilon h`$ differences by disjointness. Retain portions meeting the visit cap and, on intermediate tiles, this difference cap. At least $`G/2`$ portions remain. No restriction was put on temporary changes, even on those tiles.

**Record count.** Give the type, shift, tile location, $`\beta`$ and ordered visits. Include both public endpoints of each visit (state, relative work position, input cursor and held letter) and division flags. Only the work position is relative to the starting head. Locations cost $`O_{M,A}(n)`$ bits even with unbounded pauses, as the whole displacement is at most $`AN`$. Including counts, all this metadata costs $`O_{M,A}(n)=o(h)`$ bits per retained portion.

A busy portion adds at most $`2gW\le h/32`$ bits. An intermediate tile uses the set of changed sites and their final letters, measured from the common initial tape. Pad its positions to $h$ possible sites. The number of payloads is at most

```math
\sum_{i\le\epsilon h}\binom hi 2^{gi}
\le 2^{h(H_2(\epsilon)+g\epsilon)} .
```

Indeed each set in the sum has probability at least $`2^{-hH_2(\epsilon)}`$ under independent inclusion with probability $`\epsilon`$. There are therefore at most $`2^{h/16}`$ distinct busy records and $`2^{h/(128D)}`$ distinct intermediate records for large $n$. Both bounds already include the adaptive choice of location. Using full tiles is safe even at both extremes of the visited span. A cell reached only by a final landing has never been scanned and retains its common initial value.

## Exchange, probability and contradiction

For each record $R$ let $`P_R`$ be the distinct patterns on its consumed positions over its retained occurrences on source runs satisfying the two small-cost conditions. The cursor intervals determine the positions, including extra advances from discarded chunks. Do not condition the seed law on seeing $R$.

**Exchange test.** On one reference prefix replace a retained portion by visits from any witness of the same record. Follow the reference order, aligning visits by ordinal within the portion. Copy the donor's bits on those half-open cursor intervals. For a visit from cursor $a$ to $b$ the only additional letter it could inspect is at $b$. Recorded held letters agree at joins. Across a chain of zero-advance visits the same letter propagates back from its eventual consumption or the final bit. Thus every selected or unchanged visit sees its required input, even with unequal elapsed times.

The tile agrees at entry by the first snapshot or common preparation. Between successive visits of this portion no other transition writes the tile. Each donor visit uses the donor's current tile. Each intervening gap uses the reference exterior. The final snapshot or recorded exit contents restore the entire reference configuration at the end of the portion. This permits independent replacements. More explicitly, a replacement on another tile can only change the gaps between these visits, leaving them outside this tile with the same public endpoints. On the same tile different portions are ordered and their endpoint contents agree. Previous replacements preserve all remaining joins. This proves the simultaneous exchange without making any new run reproduce the rule for selecting portions.

The mixed prefix reaches the reference cut. Attach the flipped continuation above. Distinct pattern lists give distinct words by disjointness of advancing steps. Hence full-domain soundness gives

```math
\prod_{\text{retained portions }i}|P_{R_i}|\le |Y|,
\qquad \log |Y|=O(S\log(n+S))=o(N),
```

where $Y$ is the entire YES set. List each gate type and its predecessors in topological order and specify the output wire for the catalogue bound.

**Tail test.** Put $`r=h/(64D)`$. For a fixed busy record, a single pattern on the specified positions has unconditional probability at most $`2^{-h}`$ since it includes $K$ intact chunks. An intermediate record includes at least $`L\ge K/(32D)`$ intact chunks eventually, fixing at least $`Lt/2\ge2r`$ distinct fair coordinates. Inconsistent patterns have probability zero. For each record the event of its occurrence is contained in the union of these pattern events over $`P_R`$. Thus under the original seed law, the probability that *any* retained record has $`|P_R|\lt2^r`$ is at most

```math
2^{h/16+r-h}+2^{h/(128D)+r-2r}
\le 2^{-h/(256D)}\le 2^{-\delta S},
\qquad \delta=\frac{1}{2^{24}D}.
```

This union bound counts records, with no multiplier for the number of occurrences. Outside that event, a prefix satisfying both small-cost conditions would give at least $`rG/2\ge N/(1024D)`$ bits in the log of the product. This contradicts the catalogue bound for large $n$. Equivalently, the proposed exchanges would force at least one NO mixture alongside the flipped YES with the same last bit, physical configuration and zero reply. The exceptional seeds may depend on the machine and cap. The source does not.

## Guessed path and limit of the conclusion

Choose a branch before reading. One branch drains motionlessly without writing and accepts exactly on a positive marker signal. On the other, use a finite YES list in the allowed common preparation, guess a row by scanning to its delimiter with input paused, then compare the whole input and check the end. A final sentinel rejects failure to select a row. This uses fixed control and alphabet, and all branches halt. The list may be enormous. Only the stationary branch has the claimed zero cost.

On a support word the stationary branch accepts. On a YES outside the support the list branch can accept. On a NO neither can accept. The stationary branch can reject the flipped YES, so the deterministic common-continuation inference fails. No analogous zero-cost branch is asserted without the signal.

A deterministic machine can copy every input bit to a fresh cell, using an extra occupied flag if needed, and postpone all comparisons until after the marker. This meets the retention alternative. The first missing implication is a cost **beyond a linear copy** on one actual execution with one final answer, allowing arbitrary later computation. This check changes the evidence for retention only. It gives no superlinear time lower bound from retention alone and no class conclusion.

## Review record and verification limits

I froze the restoring-sweep challenge at 14:50:22 UTC on 27 December 2026 before reading the sprint, program files, evidence or search results. I had seen only the assignment, general instructions, goal and scoped workflow. The [review record](../../results/tape2-check.json) includes the full disclosure and test. I pinned the [last-bit report](https://github.com/amcnamara/research-complexity/blob/98b2044922641fc50fe29aaeb3e59590d0fe6f0b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-114544-last-bit.md) at 14:50:43 UTC. Its SHA-256 is `fa6a9a61bfef95279e681e936dcd5570ba1d4702c799b835bc72a8e843926c0c`.

**Dependencies checked.** I read the source calculation at `1ae9ef5f`, the [boundary calculation](https://github.com/amcnamara/research-complexity/blob/6059718befd2cb4208b39ceb20b4faf378d04cac/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-113044-boundaries.md) at `6059718b` and the [group proof](https://github.com/amcnamara/research-complexity/blob/6fca8b3ca759e71b0876dac3f0b02825c6762d67/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/groups.md) at `6fca8b3c`. I reused the source, its repeated coordinate and the idea of exchanging visits. The source circuit, coverage, counts and endpoint conditions are derived above. No earlier movement or observed-variation theorem is assumed.

The boundary calculation tracks changes of adjacent differences **observed in read-only stretches**, starting at zero and requiring a base symbol to recover a string. That theorem assumes few repetitions of each long factor and counts edits inside the selected intervals. Neither ingredient is required here. In the pinned prefix argument, subtracting the common initial tape leaves at most two unequal edges per surviving difference. Clipping the span requires a first symbol for each encoded nonempty tile string, even if no internal edge differs. Each string uses disjoint internal edges at that cut. My check instead pads out both ends to the full tile and counts changed positions directly. The [separate-cut oracle example](https://github.com/amcnamara/research-complexity/blob/8cb3794fab57808ca7ea30071d132f81d6318ddf/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-cuts/cuts.md) uses a submitted word containing guesses. Such a reply need not implement the specified support predicate on all inputs.

**Formal check.** [Replay.lean](Replay.lean) uses Std on Lean 4.19.0. `Run.transport` handles a visit on either side, including the held letter at the right cursor. `Run.untouched` covers unscanned cells. `Aligned.replay` combines visits with arbitrary durations and gaps, assuming the public endpoints, input matches and the two tile equalities. `zeroReply` checks the alternative zero-signal inference assuming a shared cut function and correctness for actual replies. The axiom reports give `propext` and `Quot.sound` for transport and replay, only `propext` for untouched cells and none for the reply lemma. Constructing the alignment from records, selecting portions, the field and gate calculations, the probability bound and the two machine constructions remain hand arguments.

**Finite controls.** [audit.py](audit.py) tests the following independently of the historical scripts.

* It checks 302 rounded gate budgets, 170 with $`k\ge16`$. A separate toy projection over fields of orders eight and four has maximum pair overlap eight, minimum triple union 73 and 15 earlier copies of the last coordinate.
* On a toy language the support consists of two copies of a six-bit word, a zero guard and a copy of the first bit. YES permits either last bit. A forward pass previews each letter on the preceding cell, pauses an extra step on ones and writes a copy. A return sweep restores a nonuniform tape while holding the guard. The last advance lands on a fresh cell. For 16,384 exchanges the reconstructed steps agree exactly with rerunning the mixed word through the cut. Durations change in 13,800 trials. The flipped completion gives a NO with signal zero in 15,360 trials. This prefix procedure cannot be extended to an exact deterministic decider for that language.
* Omitting the held letter allows an invalid preview across a boundary. Without restoration, omitting the exit tape admits a legal path with a different endpoint. On all 16,384 toy words the branch predicates give 64 stationary acceptances, 64 further fallback acceptances and 16,256 rejections. These examples test the mechanism outside the asymptotic circuit regime.

Replay from the repository root with assertions enabled.

```sh
here="$PWD/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check"
python3 -B "$here/audit.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Replay.lean")
```

**Attribution.** [Thistlethwaite, 2026 preprint, simultaneous product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L84-L173) uses timed windows to count accepted words against one catalogue. [Khanukov, v1.0.2, 14 December 2026, local records and the tail bound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L185) prices adaptive records on the original seed law. Thistlethwaite's main time bound uses fixed positive threshold exponents and Khanukov's starts at $`2^{21}n^3`$. Neither cited statement supplies this cut with a support signal. I checked their primary arguments for comparison, without rebuilding either external formalization. [Cheraghchi et al., STACS 2021](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23) concerns time in a separate-input model. The gap to a time charge remains.

I searched the program, local and public indexes for retention, work tapes, MCSP and adaptive splicing, including semantic search. The local history vectors were stale. The offline search covered S2AG CS v2 of 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv changes through 25 December 2026. I checked citation and reference coverage for the STACS and [journal](https://doi.org/10.1007/s00224-022-10113-9) DOIs and Zenodo records [25138444](https://doi.org/10.5281/zenodo.25138444) and [25208675](https://doi.org/10.5281/zenodo.25208675). Only the journal DOI resolved locally. I consulted the versioned TeX sources directly because the deposits were inaccessible in the web check. Later citations and editions may be missing. **Priority remains open.**
