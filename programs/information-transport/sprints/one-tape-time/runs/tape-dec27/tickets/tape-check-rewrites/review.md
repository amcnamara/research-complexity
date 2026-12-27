# Review of the total rewrite charge

**Confirmed for the assigned fixed machine.** On the padded counter truth table $X$, every finite accepting path has $`W=\Omega_M(N/n^2)`$ for all sufficiently large $n$. A transition restoring a symbol counts again. The same cell can contribute repeatedly. There is no assumption on total time, displacement, pauses, ambiguity or the behavior of nonaccepting branches.

## Pin and exposure

This check concerns only the [assigned claim in rewrites.md](https://github.com/amcnamara/research-complexity/blob/c7825181d94bad0b3149360a8c7a291029c1aaa1/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites/rewrites.md), with [visits.md](https://github.com/amcnamara/research-complexity/blob/c7825181d94bad0b3149360a8c7a291029c1aaa1/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites/visits.md) and [blanks.md](https://github.com/amcnamara/research-complexity/blob/c7825181d94bad0b3149360a8c7a291029c1aaa1/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites/blanks.md), under `update`. I used `c7825181d94bad0b3149360a8c7a291029c1aaa1` on `origin/main`. All seven file hashes in the default pin were verified. The two lemma files match the earlier revisions cited in the parent. The linked review preserves the original test and exposure.

I claimed at 11:24:52 UTC on 27 December 2026, froze at 11:25:08 and pinned at 11:26:12. I completed the deferred reading after the freeze. I was also the reviewer on alternating blocks, suffix movement, order, source deadlines, shifted inner product, affine lines, late shuffle, erased adaptive replies, address edits, the limited-choice grid, interval subprobabilities and sparse replies. My prior knowledge included work-tape crossings, deterministic address arguments, interval returns, adaptive replay and earlier program and index material. I did not recall reviewing this exact nondeterministic statement.

My initial competing explanation was that a guessed head location among distant blank landmarks could verify a long part of the counter without any writes. I planned to test independent substitutions at unchanged tape and endpoint states, including paths that reuse positions after a restoration. Before opening the proof I recorded the idea of using periodic blank motion and independent equal-length replacements against the circuit count.

After seeing the parent I retained its spatial subdivision. I tested the two local steps by different arguments in [proof.md](proof.md). First I cut at pivot hits of even-numbered units assigned to a visit and used disjoint pair exchanges. Second I reduced **one bit at a time** on blanks. I used a common period fixed by the machine, recording the sum of bounded representatives and the available directions. This avoids cycle deletion in a graph for a whole input unit. The finite-machine constant is essential to my version.

## Audit of the source argument

**One YES word and a small catalogue.** The row selectors use $`3(b-1)+\log_2 b`$ gates with shared negations and free zero. This is eventually below $`n^2`$. A factor of length $`3b`$ sees every column in three consecutive rows, even if it begins in the padding. Only the least significant row bit toggles on both increments. Once its offset is known, the first aligned full row in the factor determines the start. Gate lists including a designated output give log catalogue size $`H=O(n^2\log n)`$. The proof uses soundness on all words of that same length, even if they arise from histories with quite different timing.

**Exchanging visits.** A unit starts at initialization or just after an advance. Its footprint includes the landing cell. This matters when movement and consumption coincide. At a spatial node, split the configuration timeline only at changes within that node. No selected arc contains such a change. Changing a cell outside the node between donors is harmless as long as every transferred read stays inside. The maximal visit excludes its departing step out of the interval. Its endpoint positions are interval or epoch endpoints. The parent's triple selection includes a whole middle unit, and $`s\le5\lfloor s/3\rfloor`$ for $`s\ge3`$. The one- and two-unit cases are covered by whole visits.

In an exchange with unequal input lengths, earlier pieces can shift the absolute input cursor. Matching control, work position and held symbol is sufficient. In particular, pauses after the last consumption need the exit symbol. Working backwards from the marker fixes it through empty intervening pieces. A first differing slot has the same starting offset in the two output strings. The donors have distinct original starts and at least $`3b`$ consumed symbols, so their first $`3b`$ bits distinguish the results. At a fixed depth different nodes give disjoint time arcs. The log catalogue can therefore be charged once per depth. Nested nodes can reuse transitions at different depths, which explains the height factor.

**The source's blank graph.** With $`L=3b`$ and $`V=(L+1)Q`$, a simple cycle lies in a single offset and has length at most $Q$. For a large positive displacement a simple remainder has at most $`V-1`$ edges, so some deleted cycle has positive weight $`p\le Q`$. Its edges need not be consecutive on the original path. Its base vertex still occurs there, enough to insert the cycle. Shortening the two parts modulo $p$ keeps each length below $`pV`$ and makes the required number of repeats a nonnegative integer for every eligible target. Monotone base positions between repeats and at most $Q$ deviation per cycle give the claimed margin. Reflection handles negative displacement.

For a small net displacement with a large excursion, the source splits at the high or low point. In the upward case choose the replacement height in a full interval of $`pq`$ consecutive integers above the larger endpoint by at least $A$. The product modulus preserves the two residues without any coprimality assumption. Both legs meet the large-displacement threshold, and $`pq\le Q^2\le A`$ keeps the whole walk within the stated $`3A`$ extension. An incoming unit's replacement can start with a different bit because the transition just before it had no access to the new bit. Its final advance similarly leaves the next bit untested.

**Summation.** A cell ever changed is surrounded by a protected interval. A walk assigned to a complementary leaf has both endpoints inside it. Extending the interval between those endpoints by the protection radius can enter the protected set but cannot reach a changed cell. An initially blank tape supplies the required blank contents throughout. With fixed $Q$ and $`W\le N`$, there are $`O_M(1+nW)`$ leaves and height $`O_M(n)`$. Each depth sees at most $W$ changes. Thus the parent's inequality (2) has left side $`\Omega(N/n)`$ and right side $`O_M(n(W+1)+nH)`$. Since $`nH=o(N/n)`$ the conclusion follows. The single blank leaf when $`W=0`$ and an early answer followed by a silent drain fit the same argument. No failed premise emerged for the assigned claim.

## Verification boundary

**Independent checks.** [Transfer.lean](Transfer.lean) expresses a one-bit walk by its base, available directions and a relation specifying which displacements fit in which relative intervals. `signs` extracts divisibility and the required direction from a receiver. `realize` places the extra on one eligible bit and tracks the translated bounds. `baseBound` and `transplant` give the corridor for the donor. Under Lean 4.19.0 the first reports `propext` and `Quot.sound`. The other three also report `Classical.choice`. The existence of bounded one-bit representatives by the repeated-state argument is a hand premise. The machine interpretation, selection and counting arguments and the asymptotic conclusion are by hand.

[audit.py](audit.py) checks 66,492 one-bit replacements on all 256 two-state pause graphs with either no edge or a single signed unit or zero step for each ordered pair. The finite sample search keeps one trace per reachable state and position in $`[-10,10]`$ before an advance. Longer traces come from repeating an actual loop. I check every edge, the last advance, the displacement and the corridor. The whole-unit test uses positive cycles of length two and negative cycles of length three, with four held bits. Of 19,683 transfers, 17,778 changed the word and 3,120 had nonzero extras cancel exactly. A separate control with one state shows that equal base sums alone permit a proposed transfer to a word incapable of any positive displacement.

A second experiment uses a relation with guarded reads of both symbols and fixed control. It tests exchanges on one interval, with nonconstant symbols and changes inside and outside that interval. The relation is deliberately permissive. It tests local validity and word distinctness, without the circuit soundness premise.

| $n$ | Selected arcs | Pairs | Unequal consumed lengths | Pairs across outside edits | Failures when exit letter is omitted |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 35 | 13 | 9 | 12 | 7 |
| 13 | 77 | 30 | 20 | 28 | 11 |
| 14 | 153 | 62 | 46 | 61 | 19 |
| 17 | 621 | 268 | 178 | 266 | 67 |

Each run passes the simultaneous exchange of all pairs. All 64 subsets of its first six pairs replay legally and yield distinct words. The last column comes from rematching after deleting the exit letter and testing those pairs individually.

**Source replay.** Running the [pinned checks](https://github.com/amcnamara/research-complexity/blob/c7825181d94bad0b3149360a8c7a291029c1aaa1/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites/checks.md) from the pinned bytes reproduced the three `Paste.lean` axiom reports, 523,603 factor checks, 219 visit replays, five failures with weakened joins and 2,880 blank walk replacements. The parent's Lean coverage concerns transplantation, pasting and distinguishing input choices. Neither formalization proves the full theorem.

From the repository root, with Python 3 and the repository's Lean toolchain, use

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-rewrites
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/proof.md" "$d/review.md"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "../$d/Transfer.lean")
rev=c7825181d94bad0b3149360a8c7a291029c1aaa1
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites

git show "$rev:$parent/Paste.lean" | (cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true --stdin)
for f in visits.py blanks.py; do git show "$rev:$parent/$f" | python3 -B -; done
```

## Closest comparisons and limits

* [Melville's 1978 Cornell report, Section 2](https://hdl.handle.net/1813/7466) already counts changes of work symbols as ink. Its deterministic silent-motion argument uses recurrence to detect an infinite loop. Here a repeated state on the same held letter can be followed by a different legal choice. The [1981 journal publication](https://doi.org/10.1016/0022-0000%2881%2990023-4) was located bibliographically. The comparison uses the report.
* [Maass, 1985, Theorem 3.3](https://igi-web.tugraz.at/PDF/25.pdf) gives a nondeterministic one-work-tape time lower bound for iterated polydromes. Unrestricted silent movement makes a time lower bound insufficient to lower-bound changes. [Pighizzini, 2009, page 5](https://arxiv.org/pdf/0905.1271v1#page=5) explains crossing-sequence pasting for the off-line model. The present proof instead exchanges time segments on a single history while maintaining a separate pausable input.
* [Chistikov, Czerwiński, Hofman, Pilipczuk and Wehar, LMCS 2019, Theorem 6.2](https://lmcs.episciences.org/5251/pdf#page=22) ([preprint v5](https://arxiv.org/pdf/1510.05460v5#page=22)) bound shortest paths between reachable configurations of a one-counter system with integer counter. A bound on path length for fixed endpoints does not give the common classes needed here to replace a donor's displacement by a receiver's while staying on blank cells.

I searched for ink-bounded computation, tape writes and rewrites, one-way work-tape visits, crossing sequences, padded addresses and one-counter paths. Program search returned earlier address work. The historical vectors were stale and used lexical fallback. I checked the public index, web sources and offline title and citation data (S2AG CS v2 of 10 November 2026, citing years from 2020, July 2026 Crossref links, arXiv updates through 25 December 2026). Both citation directions were checked for the ink paper, the Maass conference and journal identifiers, and the preprint and journal identifiers of the crossing and counter papers. Some references were absent and the Maass journal identifier was unresolved there. I found no direct implication among the primary results checked. **Priority remains open.**

**Decision for the update obligation.** Accept the assigned fixed-machine change bound. It does not count distinct sites, exclude near-linear running time or give the program's requested time exponent. No verdict is offered on varying state counts, other circuit thresholds, probability-of-error variants, or later files outside the pin. A time conclusion would still require a separate charge for additional operations. Reassess the review if the pinned argument or statement changes.
