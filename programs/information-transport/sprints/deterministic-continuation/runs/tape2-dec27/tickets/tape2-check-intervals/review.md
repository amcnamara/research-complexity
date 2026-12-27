# Repeated crossings and changes on common intervals

**CHECK verdict for [PREFIX, equation (1)](https://github.com/amcnamara/research-complexity/blob/2314ea47bf190742ada296cf53fb3d2025854276/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix/result.md) · confirmed.** I checked only the assigned spatial claim for a prefix with at most $`AN`$ work moves. This leaves the uncapped inequality and subsequent PREFIX results outside the review.

| Model | Which post-cut executions pay on the same intervals? |
|---|---|
| Ordinary exact deterministic decider | Both final bits. Each execution separately pays on every selected interval. |
| Exact support membership revealed only at the marker | The flipped final bit. A positive signal on the original draw can end the computation immediately. |

The main risk is that different last bits could make different parts of the tape cheap. Separate aggregate bounds would allow that. My independent proof uses **one width**. If too many tiles have an internal edge with few crossings, group those failures by their final bit. Exchange a whole stretch of tiles in the prefix, then replay only the middle between two such edges. The stretch may be long. Only the two end tiles contribute raw tape data.

## Claim and source checks

Let $`N=2^n`$, $`\ell=\lceil\log_2 n\rceil`$ and $`256n\ell\le S\le n^2`$ integral. Use the assigned law on tables in increasing binary address order. YES means at most $S$ binary AND, binary OR and unary NOT gates with free primary inputs, unrestricted fan-out and free output choice. Either free or unit-cost constants work. All logs below are binary.

Fix an exact deterministic decider $M$ on the full domain and $`A\gt0`$. Its finite control and alphabet are fixed. Each step reads the current work and input symbols, may replace the old work symbol, moves the work head on the integer line by at most one and advances the separate input by zero or one. The marker is permanent. No clock, position test, reset or extra storage is available. The starting configuration may be arbitrary and common at $`(n,S)`$. Count one verdict through halt. Drain early decisions without edits or work moves. The cut follows the penultimate advance, before inspecting the last bit.

Write $V$ for the prefix work span including the initial and landing sites. For each interval $`I\subseteq V`$ let $`d(I)`$ count unequal internal neighbors in the cut tape after cyclic subtraction of the initial tape. For an allowed final bit $b$ let $`E_b(I)`$ count distinct sites in $I$ changed at least once after the cut, including sites later restored. Let $`C_b(e)`$ count all later traversals of edge $e$ in either direction.

There are constants $`c,\delta\gt0`$ depending only on $M$ and $A$ such that uniformly for sufficiently large $n$ and all indicated $S$, except on original seed mass at most $`2^{-\delta S}`$, the following holds. If the prefix uses at most $`AN`$ work moves, there are at least $`cN/S`$ disjoint intervals of lengths in $`[cS,S/c]`$ satisfying

```math
d(I)\ge cS,\qquad E_b(I)\ge cS,\qquad C_b(e)\ge cS
\quad\text{for every allowed } b \text{ and every internal } e.
```

The changed sites need not coincide across choices. The intervals may depend on the execution up to the cut and both continuations.

**Source.** I reused the [source check from the earlier review](https://github.com/amcnamara/research-complexity/blob/4106af785d0dec21e3cda9488c9107a9d1aa4cc7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check/review.md) and checked the [original calculation](https://github.com/amcnamara/research-complexity/blob/1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) again. Put

```math
\begin{aligned}
k&=\left\lfloor (S/(256n))^{1/3}\right\rfloor,
& f&=\lceil\log(nk/\ell)\rceil, & j&=\lceil\log(k\ell)\rceil,\\[0pt]
a&=2^f,\quad q=2^j, & t&=aq,
& K&=\lfloor k/8\rfloor,\quad h=Kt/2 .
\end{aligned}
```

Each high address $u$ indexes $t$ consecutive positions. Evaluate its padded $f$-bit coefficients at $x$ in the field of order $a$, then the padded $j$-bit coefficients of that value at $y$ in the field of order $q$, in the fixed polynomial bases. Use the resulting $`c_u(x,y)`$ to select $`U_{x,y,c_u(x,y)}`$ from the independent fair seed bits. This law precedes $M$.

Uniformly $`k\to\infty`$, $`\ell/2\le f\le 2\ell`$, $`1\le j\le2\ell`$ eventually and $`nk^2\le t\lt4nk^2`$. Since $`K\ge k/16`$ eventually and $`S\lt256n(k+1)^3`$, we have $`S/65536\le h\le S`$. For unequal high words the root bound gives agreement on at most $`n/(fa)\le2/k`$ of outer points. At each other point it gives agreement on at most $`f/(jq)\le2/k`$ of inner points. Thus **any** $`1\le m\le K`$ chunks expose at least $`mt-\binom m2 4t/k\ge mt/2`$ distinct seed coordinates.

At width $v$, bit products and at most $`2v^2+v`$ four-gate XORs suffice for multiplication, reduction and addition, costing at most $`14v^2`$ gates. The two Horner evaluations cost at most $`14(nf+fj)`$. With $`w=\lceil\ell/2\rceil`$ and $`s=\lceil q/w\rceil\le4k+1`$, decode positions and field values by conjunction trees, precompute all subset ORs within each group of $w$ values, and select and mask by position. Including two constants this adds at most $`2(t+q)+f+2j+2+s2^w+t(s+2)`$. The total is at most $`28n\ell+20nk^3+o(S)\lt S/2`$ eventually. The all-ones address test and XOR cost at most $`n+3`$ more. Both completions are YES.

The same prefix has one deterministic configuration. At the last low address the map from $u$ to the selected value is binary linear from $`n-f-j\gt j`$ bits to $j$ bits. Adding a fixed nonzero kernel vector gives an earlier position repeating the original last bit $`\beta`$ on every draw. Require the same $`\beta`$ on all donors. Appending $`1-\beta`$ to any mixed prefix therefore forces the true marker answer zero. Without feedback either last bit is usable. After choosing $b$, fold the pending last bit or permanent marker with its fixed reply into the finite control. No time or input index is needed after the cut.

## One grid of prefix visits

Let $`g\ge1`$ bits encode a work symbol. Use

```math
W=\lfloor h/(64g)\rfloor,\quad D=1+\lceil128gA\rceil,\quad
L=\lfloor K/(16D)\rfloor,\quad r=h/(64D).
```

Tile the line at width $W$ relative to the starting head. Choose a shift minimizing the number $C$ of prefix crossings. Each move counts for just one shift, so $`C+1\le DN/h`$ eventually. Assign each bit to the old work site of its advancing step. Of $`B=N/t`$ chunks, drop the incomplete last one and any whose advances lie in different tiles. These lose at most $`1+C\le B/8`$ chunks eventually, by disjoint crossing witnesses and $`K\to\infty`$.

Use the following portions of the prefix. A tile with $`m\ge K`$ intact chunks is busy. Cut its local sequence just after each successive batch of $K$ intact chunks, taking all visits through the final advance of that batch. Keep each full portion. A tile with $`L\le m\lt K`$ supplies one portion consisting of **all** its visits. Smaller counts lose at most $`L(C+1)\le B/8`$ further chunks. Each contributing tile supplies at least $`m/(2K)`$ portions. Their number satisfies

```math
G\ge 3B/(8K)=3N/(16h)\ge N/(8h).
```

Split visits on crossings and local cuts, once for coincident events. There are at most $`C+G+1\le(8D+1)G`$ visits. Retain portions with at most $`J=4(8D+1)`$ visits. At least three quarters remain. Among the whole tiles discard those containing a span extreme or the cut head, at most three. Busy portions may include those tiles because their two full snapshots will be matched. At least $`N/(32h)`$ portions remain for large $n$.

Choose a small constant $`\tau\gt0`$ below. Give each retained portion exactly one label by the first applicable rule, breaking ties by the smaller allowed bit.

1. Busy portion.
2. Whole tile with $`d(I)\lt\tau h`$.
3. Whole tile with $`E_b(I)\lt\tau h`$ for some allowed $b$, labelled by that bit.
4. Whole tile containing an internal edge with $`C_b(e)\lt\tau h`$ for some allowed $b$, labelled by that bit. Choose its leftmost such edge for this bit.
5. Good tile.

There are at most seven labels, counting the two choices in rules 3 and 4. Some label occurs at least $`N/(224h)`$ times. We show that all the failure labels have fewer occurrences outside one small exceptional set. For each label separately we will obtain a product of accepted words for **one** continuation. Rules 1 and 2 can always use the flip.

## How to exchange one failure class

A prefix record specifies the label, $`\beta`$, shift, spatial endpoints relative to the common start and an ordered list of visits. At both ends of each visit record the control, head, input cursor, held letter and division flags. For rule 4 the spatial region will be a union of consecutive tiles. Given a constant number of visits, all fields together cost $`O_{M,A}(n)=o(h)`$ bits because prefix travel is at most $`AN`$. The payloads below are additional.

Matching a record fixes the consumed coordinates, including any extra bits from split chunks. Replace visits in reference order with the corresponding visits of one donor per record. Copy the bits on the half-open cursor interval of each such visit. An additional letter inspected during a pause is the exit letter. Agreement propagates across empty visits from the eventual advancing visit or the terminal bit. The final advance does not inspect that bit, so it may be flipped after this prefix replay.

The first visit to a region starts on the common tape or a matched snapshot. A crossing writes only the departing cell. Between consecutive visits owned by that portion nothing else writes there. The ordered visits therefore give the donor's contents on the replaced region and reference public endpoints. For disjoint regions this works simultaneously. Portions of the same busy tile have matched contents at their joins. This is the local argument checked in [Replay.lean](https://github.com/amcnamara/research-complexity/blob/4106af785d0dec21e3cda9488c9107a9d1aa4cc7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check/Replay.lean). The reference rule selecting the regions need not run on the mixture.

**1. Busy.** Record both tile snapshots at a cost of at most $`2gW\le h/32`$ bits per portion. This includes any unscanned cells, even at a landing. The cut tape is restored. At least $h$ distinct seed coordinates occur in each portion.

**2. Few unequal neighbors.** Record the first difference symbol, locations of the changes and the successive new symbols. This restores the entire cut string because the initial tape and location are common. Each whole tile in rules 2 and 3 includes at least $`L\ge K/(32D)`$ intact chunks eventually and hence exposes at least $`Lt/2\ge 2r`$ coordinates.

**3. Few edited sites on choice $b$.** Record the set of sites edited at least once on this continuation and their symbols at the cut. Between them and at both ends are unchanged gaps. For each nonempty gap send its table of behavior from either end at every augmented control state. Run until first departure, halt, real edit or divergence. Record the side and augmented state of a departure and distinguish the other outcomes, including the verdict at a halt. This has constant size. The recorded set specifies lengths and any empty gaps.

Run the reference exterior and the recorded editable cells. Each unchanged gap initially comes from its own tile donor. Each actual reference call starts at an endpoint since the cut head is outside. It returns without editing or halts, so the table permits the same behavior in the donor gap. Repeated calls see the same gap. The cells that can change are consequently updated in the reference order, even if they are restored later. Gaps may be entered after a crossing consumes the last input letter, which is why the phase belongs in the state. If a crossing lands in a halting state one can implement the verdict as a stationary action there. Arbitrary earlier preparation and arbitrary travel outside $V$ do not affect this replay.

**4. A low edge on choice $b$.** Sort the tiles of this one label in spatial order. Take successive batches of $`P=32D`$ tiles, ignoring a final short batch. For each batch take its hull from the beginning of its first tile through the end of its last. Include **everything** between these endpoints, even tiles with other labels. The hulls of different batches are disjoint. Their widths need no fixed bound other than the prefix span. Each exposes at least $`PL\ge K`$ intact chunks, hence at least $h$ coordinates.

A prefix visit to the hull either starts at initialization or enters through one of the two end tiles. Distinct entrances give distinct visits to those tiles. Thus there are at most $`1+2J`$ visits, regardless of how many times the head crosses between interior tiles. Record the whole hull as one prefix region with known initial contents. Drop the at most two hulls containing the cut or final head for this continuation. Do this also when forming the pool of donor records.

Use the chosen edge of the first tile and the chosen edge of the last tile. These enclose a middle segment. Record their locations and the exact cut contents in both outer parts, costing at most $`2gW`$ payload bits for symbols. The ordered post-cut visits **to the middle** start and end outside it in the sense that each visit enters from outside and departs again before the verdict. Record entry side and augmented state just after entrance, then departure side and augmented state just after leaving. Fewer than $`2\tau h`$ traversals of its two bounding edges suffice to account for the list. There is no timestamp.

At the cut the two outer parts match and the middle contains the donor's actual tape. Replay the exterior from the reference and each middle from its own donor in local visit order. An incoming crossing changes only the exterior and an outgoing crossing only the middle. There are no other accesses to a middle between its visits. Equal lists therefore synchronize all joins even when the intervening exterior activity on a donor run was different. All replayed visits are finite, the exterior has its reference halting behavior, and the resulting word is accepted. This works independently for disjoint hulls on the chosen bit, with no requirement to match unselected crossing histories on the other bit.

## Counting the exceptional seeds

Fix the width and all machine constants. With $`0\lt\tau\lt1/2`$, any set of fewer than $`\tau h`$ positions in at most $h$ sites can be indexed among at most $`2^{hH_2(\tau)}`$ sets, where $`H_2`$ is binary entropy. This follows by assigning independent inclusion probability $`\tau`$, under which every such set has probability at least $`2^{-hH_2(\tau)}`$. There is a constant $F$ covering symbol costs, one gap table per edited site plus one, and visit fields for two traversals per low edge unit. Choose $`\tau`$ so that

```math
H_2(\tau)+F\tau\le 1/(256D).
```

The total number of possible records in rules 2 and 3 together is at most $`2^{r/2}`$ for large $n$, including the headers and one extra table. For rules 1 and 4 together it is at most $`2^{h/8}`$, including both raw outer parts or snapshots, the crossing list and headers. These counts include the locations, choice and all adaptive selections recorded. Selection itself need not be reconstructed.

For a fixed record $R$ let $`U_R`$ be the set of distinct consumed patterns over its occurrences on the source prefixes within the move cap, using the above selection rules. The probability of seeing it is bounded by the probability of the union of the corresponding pattern events on the original independent bits. Each pattern has probability zero if inconsistent, and otherwise at most $`2^{-2r}`$ in rules 2 and 3 or $`2^{-h}`$ in rules 1 and 4. We never condition the source on its trajectory. Thus the probability that any occurring record has $`|U_R|\lt2^r`$ is at most

```math
2^{r/2+r-2r}+2^{h/8+r-h}
\le 2^{-h/(256D)}\le 2^{-\delta S},\qquad
\delta=\frac{1}{2^{24}D}.
```

On a remaining capped prefix suppose a failure label occurs at least $`N/(224h)`$ times. Even after batching and discarding exceptional hulls there are at least $`N/(448Ph)`$ records eventually. Fix that one label. The independent choices of one pattern per record give distinct words by disjointness of consumed positions. Each word accepts on the stated continuation and with the true reply if present. Full-domain soundness gives, for the entire catalogue $Y$ of YES tables,

```math
O(S\log(n+S))\ \ge\ \log|Y|
\ \ge\ \sum_i \log |U_{R_i}|
\ \ge\ \frac{Nr}{448Ph}
\ =\ \frac{N}{448P\cdot64D}.
```

The upper bound lists gates and predecessors in topological order and names the output. It is $`o(N)`$, a contradiction. Consequently the good label occurs at least $`N/(224h)`$ times. These tiles have width $`h/(128g)\le W\le S`$ eventually and all three costs at least $`\tau h`$ on the required choices. One can take

```math
c=\min\left\{\frac1{224},\ \frac1{2^{23}g},\ \frac{\tau}{65536}\right\}.
```

This proves the statement with a common exceptional set for the indicated choices. The exception can depend on the machine and cap. In each allowed execution the disjoint internal edges alone account for $`\Omega_{M,A}(NS)`$ later moves. A step crosses at most one edge. Neither different continuations nor concurrent edits and moves are added.

## Audit of the pinned argument

I claimed `tape2-check-intervals` and froze the test at 15:16:33 UTC on 27 December 2026. I had already reviewed the earlier retention claim, including the program, historical source, last-bit, observed-boundary and grouping notes, and knew the visit exchange and marker trick. This was a fresh adverse test with that exposure, in the same session. I first tried alternating cheap sites and isolated low edges on opposite continuations. I developed the single-grid batching argument before opening the parent proof. The [supervisor report](https://github.com/amcnamara/research-complexity/blob/13c467ae854fce3ba934f3202fb9ae623bd551aa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-startup.md) identified the parent and disclosed the use of multiple widths.

The [immutable review record](../../results/tape2-check-intervals.json) pins `result.md` at `2314ea47bf190742ada296cf53fb3d2025854276`, SHA-256 `274c659d27ac92a9a626f20cc44d1eb28329cc1d12a83b2bad44294a574e1bfc`. I read it with `git show`. The single-width proof above independently tests the following parts of the pin.

* **Gaps.** My record pays for the edited locations. The parent saves that cost by ordering the marked sites and distinguishing empty gaps. This works because the head always enters from outside such a tile, the marked symbols correspond in order, and neither a clock nor a coordinate observation can distinguish shifted internal sites. A start inside a gap could break this step.
* **Crossings.** The parent can choose different bits for different tiles. It must test each product separately. An unchanged tile during the other product costs no accepting-path assumption about a mixture with the wrong signal. My construction uses only one failure label in any product.
* **Common intervals.** I checked the parent's geometric step as well. For one bit, delete edges below its fixed threshold across all widths. An expensive tile containing any deleted edge has an outer stretch of length at least $`\lambda w/4`$ at a component endpoint, by applying its price to the two extreme deleted edges, or directly for a singleton edge. Here $w$ is that tile's width and $`\lambda w`$ its price threshold. Each endpoint receives at most one charge per width. A component of length $s$ can receive at one endpoint only widths up to $`4s/\lambda`$, whose dyadic sum is at most $`8s/\lambda`$. Both endpoints and both choices together give at most $`32|V|/\lambda`$. This is the needed simultaneous step. The argument above avoids this sum by pairing failures of a common choice across tiles.

The [historical observed-boundary result](https://github.com/amcnamara/research-complexity/blob/6059718befd2cb4208b39ceb20b4faf378d04cac/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-113044-boundaries.md) has a factor-multiplicity hypothesis. I use neither that theorem nor an earlier movement or retention bound as a premise. The [earlier grouping proof](https://github.com/amcnamara/research-complexity/blob/6fca8b3ca759e71b0876dac3f0b02825c6762d67/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/groups.md) and my earlier source review provide the visit and field constructions. The [separate calculation for short tags](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) has an aggregate guarantee on a different input family.

## Verification and limits

[Visits.lean](Visits.lean) checks the post-cut trace argument in Lean 4.19.0 with Std. `project` decomposes a finite execution into the exterior and the ordered local calls. `assemble` combines arbitrary compatible private histories with that exterior. This is the form used for a middle whose donor need only supply its own local history. `exchange` gives the corollary for donors that have complete traces over the same index set. `gaps` permits replacement of read-only regions under containment of allowed responses. The axiom reports give none for projection and only `propext` for the other three. Encoding machine steps as these calls, the geometry, gate bounds and probability estimates remain hand proofs.

[audit.py](audit.py) uses finite controls independent of the parent implementation.

* On 65,536 tape and last-bit pairs, 8,410 gap records determine the observed call sequences. Against a representative, 6,816 cases move the marked positions and 43,640 change durations. The words `0100` and `1000` agree from either endpoint but differ from the second cell. A preliminary test also compared the control at the first detected loop, which can differ on `01BxR` and `0B1xR` with pending zero. A loop has no return state. The test now records divergence and still compares every returning port.
* Swapping two disjoint mutable regions gives 29,170 successful exchanges, including 16,906 changed durations. The machine toggles departing cells and restores them later. Removing just the pending-bit versus marker distinction admits a rejecting mixture from two accepting donors.
* The geometry tests form 26,190 batches with a common bit over nine-tile labelings at toy batch size three and check the hull entrance inequality on 17,496 local walks. These are controls for the exchange mechanism, outside the asymptotic gate range.

```sh
here="$PWD/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals"
python3 -B "$here/audit.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Visits.lean")
```

**Related methods.** [Pighizzini, 2009, p. 5](https://arxiv.org/pdf/0905.1271#page=5) describes cutting and pasting at matching crossing sequences on an off-line tape. [Carton and Dartois, CSL 2015, p. 164](https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.160/LIPIcs.CSL.2015.160.pdf#page=5) and [their extended version, p. 5](https://arxiv.org/pdf/2103.15651#page=5) give the four directional behaviors of a read-only word. The present replay accounts for finite input phase, edited sites and two exterior boundaries. The product argument has close precedents in [Thistlethwaite, simultaneous splicing lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L84-L173) and [Khanukov, v1.0.2, local records and tail bound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L185). Those preprints address running time. I did not use their time conclusions or rebuild their external formalizations.

I checked program and public indexes, including semantic matches for crossing sequences, two-way automata and read-only behavior, and the available reference and citing records for both editions of the two published comparisons. The offline sources include S2AG CS v2 of 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv changes through 25 December 2026. The older [1965 proceedings DOI](https://doi.org/10.1109/FOCS.1965.5) had no citation edges in that snapshot. Coverage of later work and preprint deposits is incomplete. **Priority remains open.**

**Decision for [update](../../../../../../OBLIGATIONS.md).** A complete copy followed only by a bounded number of later sweeps cannot suffice on typical draws under the cap. Both completions are YES. With the marker a machine can copy, accept immediately on a positive reply and use an exact fallback otherwise. The flipped continuation is essential. The result leaves open a machine spending more than linear motion before the cut, and gives no charge on a rejecting alternative or unconditional improvement of the time exponent.
