# Binary locality still permits the maximum single-bit depth

**Candidate for lift.** On the full [locality-two promise](../../../../../../CONTROL.md), the deterministic exact worst-case depth for the common first bit is $`\Theta(m\log m)`$, both for adaptive trees and for fixed lists. One test reads one output coordinate of one map on any supplied $m$-bit vertex, with free computation and no printed access. The lower bound holds even with public arities and truth tables, one path from zero, one other endpoint and all remaining vertices isolated. Every completion on mixed descriptions has to confront these examples.

The [binary maps](binary.md) and [adaptive proof](depth.md) give a direct witness. With $`n=2^{32(k+1)}`$ and $m=13n+12$, every tree using at most $`kn/8`$ probes has two legal inputs with opposite answers and identical histories on its chosen branch. For a fixed list on this family, even chains of length one or two require $`n\lceil\log_2(n-1)\rceil`$ probes. The [conversion to public tables](names.md) adds linear width and loses at most a factor of two in adaptive depth. Both families admit zero padding to all sufficiently large lengths. The full printed length is $`N=\Theta(m\log m)`$ so these bounds do not rule out polynomial time.

## What changed from three inputs

I worked on [bit-access](../bit-access/decision.md) at `17772ebda14ba30a4e0bccdc0f7b4d987c61187a` and [bit-semantic-depth](../bit-semantic-depth/decision.md) at `26c4206ee9e6e3f2ef9e775d62817c18f2145c06`. At 04:22 UTC on 29 December 2026, before making the new comparisons, I predicted that the same order of depth would survive if hidden inputs appeared only through binary XORs and the auxiliary gates were common to active and inactive rows. I proposed testing delayed helpers against arbitrary masks and stray endpoints.

A naive split of the earlier gated XOR fails the [all-helpers probe](binary.md#controls). The new construction uses the same output rule on all rows and lets the predecessor read a two-step delayed version of the same parent and spare. The additional clock outputs expose only XORs of shifted positions. The active row must now use two matching time labels that straddle the preceding label. Placing both in the next window as in the old proof could allow premature activation. The [information estimate](depth.md#a-set-of-times-that-survives-a-cut) pays for this extra constraint. It selects the previous label to leave enough later labels with many earlier matches, even after a batch of new observations.

For the same row parameter $n$ the earlier width was $6n+4$. The present $13n+12$ includes all binary helpers, the clock and parity. The allowable number of batches was reduced from $`(\log_2 n)/2`$ on the earlier scales to $`(\log_2 n)/32-1`$ on the new ones. These are explicit witness costs. There is no generic simulation of an arbitrary ternary probe tree by decomposing its gates. A separate [linear-width trace construction](../bit-agreement/two.md) at `20455b8deee95d020e8090c304735c0fcf5ca77c` compares endpoints after a circuit reduction. A semantic transfer would also have to answer every query about the new trace, including inconsistent ones, out of the old observations.

## Comparison with private wiring

Consider [the communication construction](../bit-private-wiring/wiring.md) and [its boundary argument](../bit-private-wiring/prefix.md) at `2ae9842a531e56af553fc5d07ea7a5e00553e07f`. Use $s$ for its word length and $p$ for the number of stages. There $`s=\Theta(m)`$, $`p=\Theta(\log m)`$. Alice holds the successor, Bob the predecessor. All table and arity information is public. The comparison below uses the actual column encoding of that family.

| Family | Adaptive semantic bit depth | Fixed-list semantic bit depth | Interactive bits for a common leaf |
|---|---:|---:|---:|
| Private equality stages | $`\Theta(m\log\log m)`$ | $2sp$ | $`\Theta(m\log\log m)`$ |
| Present chain with public tables | $`\Theta(m\log m)`$ | $`\Theta(m\log m)`$ | $1$ |

The first row's interactive estimate and hence its adaptive lower bound use the cited candidate communication lemma. The main theorem does not require that lemma.

**Which simulation works.** A semantic tree yields an interactive protocol of at most the same cost. At each node both players reconstruct the address from the public tree and transcript. Its map owner evaluates locally and sends one bit. The address itself consists of a map bit, $m$ vertex bits and $`\lceil\log_2 m\rceil`$ coordinate bits in a direct representation. It needs no transmission in this simulation. A private requester would have to account for conveying the choice, and a general protocol message can use an entire half of the printed records. There is no reverse constant-factor simulation, as witnessed by the second row.

**Adaptive upper bound on the earlier family.** Write $`E_j=[X_j=Y_j]`$, with $`E_0=1`$ and $`E_{p+1}=0`$. In the [two tests](../bit-private-wiring/wiring.md#two-tests-one-reusable-payload), set the supplied payload to zero and the public control for each subset $H$ to $`[2j-1\in H]`$ for the successor, or $`[2j+1\in H]`$ for the predecessor. A single output in the literal-one $w$ position now gives the selected bit of $`X_j`$ or $`Y_j`$. Thus $2s$ probes determine $`E_j`$. Halving an interval with opposite end values needs at most $`\lceil\log_2(p+1)\rceil`$ such comparisons. Each resulting adjacent change has the correct parity on the entire promised family, even with multiple changes. The public vertices may be large to construct. Their construction time is free here.

**Exact fixed-list depth on the earlier family.** Querying all stages as above costs $2sp$. Each nonpublic output depends on just one column, the $p$ bits on one side at one word position. Fewer than $2sp$ tests leave some column with fewer than $p$ tests. On that side pick two distinct strings of column bits with identical replies to all those tests. Let $j$ be their first difference. Fix the opposite column equal to the first string, and set every other column pair equal up to and including stage $j$. At another word position, possible since $s\ge2$, force a mismatch on every subsequent stage. The equality vectors are prefixes ending at $j$ and $j-1$. They have opposite answers on the same full list. This proof allows any Boolean observation of one column. The adaptive midpoint choice invalidates the fixed-list choice of $j$.

The two witnesses therefore charge different resources even at the same locality. On the present family both map owners can read all activity indicators from their own wire names. With the public-leaf convention a single bit suffices. The [printed bit cost is exactly linear in the row count](names.md#printed-and-whole-observations-on-the-same-family) even as the semantic cost reaches the information ceiling.

## Prior results and limits

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give completeness of exact search at some fixed locality. [Lee, 16 December 2026, v1.0.0, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) states a locality-two reduction of quadratic width in the circuit parameter. I checked the Lee statement in the local full text on page 10. Neither search statement is a premise about semantic query depth.
* [Bshouty and Costa, v1, 21 June 2017, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6) give the universal-set bound as folklore. Compare [ALT](https://doi.org/10.1007/978-3-319-46379-7_8) and [TCS](https://doi.org/10.1016/j.tcs.2017.12.032). The upper bound here is derived by a union bound. A necessity result for identifying all rows would leave open the single colour decision.
* The earlier communication comparison adapts the density argument in [Grigni and Sipser, journal version, Sections 4–6, Lemmas 5.3, 6.1 and 6.2](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=8), also [JCSS 1995](https://doi.org/10.1006/jcss.1995.1033) and [conference version](https://doi.org/10.1109/SCT.1991.160272). [Loff and Mukhopadhyay, STACS 2019, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) report the Switch location bound. Its statement alone does not imply a lower bound on parity of a unique boundary.

**Priority open.** On 29 December 2026 I checked program and paper vectors, source revisions, history, offline titles and citation directions, web results and the primary texts above. Search terms included binary End-of-Line, private wiring, hidden rows, adaptive decision trees, pointer chasing, exact learning of juntas and Switch. The local history index warned of staleness. S2AG CS dated 10 November 2026, July Crossref links, arXiv release 316 with changes through 25 December and selected later updates have incomplete coverage. The junta preprint and ALT lookup returned nine citations each. The Grigni–Sipser journal and STACS DOIs returned six and nineteen respectively. None had retained outgoing references in that slice. The conference DOI had no retained edges. The TCS and both Lee DOI lookups had no matches, and the December arXiv preprint postdates the citation slice. Edition numbering beyond the linked locators is unresolved. These searches establish no priority.

## Verification

All checks below are by the author. There is no independent CHECK credit.

* [Score](Score.lean), [Cut](Cut.lean) and [Adversary](Adversary.lean) establish `BinaryDepth.depth` for all scales, including the numerical estimates and legality of every extension.
* [Rows](Rows.lean) and [Edges](Edges.lean) prove `rowsIff`, `edge`, `sourceOK`, `uniqueEnd` and `lastParity` on arbitrary states. [Local](Local.lean) proves preservation of finite zero extensions and that every output depends on at most two in-range inputs.
* [Transcript](Transcript.lean) proves `BinaryDepth.transcript`. Even with early leaves and arbitrary queries, both promised graphs induce the same list of addresses and replies and the same leaf value, with opposite required bits. [Padding](Padding.lean) proves the [augmented query conversion](names.md#verification-of-the-conversion). The physical layout, padded graph identification, printed serialization, fixed-list refinements, asymptotic comparisons, upper bounds and transfer analysis are hand proofs.
* [replay.py](replay.py) loads [the old data adversary](../bit-semantic-depth/Adaptive.lean) and [parity lemmas](../bit-semantic-depth/Graph.lean) at `26c4206ee9e6e3f2ef9e775d62817c18f2145c06` and the [binary clock](../bit-private-wiring/Clock.lean) at `2ae9842a531e56af553fc5d07ea7a5e00553e07f` directly from Git. Lean 4.19.0 passed with trust zero and warnings as errors. All axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.
* [check.py](check.py) and [public.py](public.py) provide the [base graph controls](binary.md#controls) and [padding controls](names.md#verification-of-the-conversion). The finite tests supply no asymptotic premise.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-binary-depth
python3 -B "$d/replay.py"
python3 -B "$d/check.py"
python3 -B "$d/public.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

**Decision.** The matching proof warrants early handback. The first missing implication for the explicit-input route would be a reason every unrestricted polynomial-time separator induces a tree of depth $`o(m\log m)`$ on this family, or a different resource bound excluding such separators. Printed inspection alone cannot supply it. A separate test is whether locality one already permits the same adaptive depth. The two-hidden-input XOR mechanism fails there, since one mask of index bits reads the corresponding name bit of a projection. No conclusion about that case is used here.
