# Separate cut covers on real paths

**Handback for [scale](../../../../../../OBLIGATIONS.md) · candidate · [proof](cuts.md).** The movement implication fails for the specified source. A machine can have an accepting path of the required little-oh cost on **every** seed with one completed query. That suffices for the unrestricted number of calls as well. The work tape is the reason the two copies agree. The oracle itself never has to check this agreement on arbitrary words.

## Dependencies and adverse tests

* The [supervisor's source](../../reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58` is used without changing the table order, threshold or seed distribution. I only use that each output is one fixed seed coordinate and that every seed gives a YES table. In particular no assumption about uniform projections, distinct addresses in an arbitrary block or lower bounds on exposure is needed for the fast path.
* To check this last circuit premise, retain the parent convention of binary AND and OR and unary NOT, free inputs, unrestricted fan-out, free output selection and constants free or counted. For field widths $`f=\log a,j=\log q`$, at most $`n/f`$ and $`f/j`$ Horner stages at $`14f^2`$ and $`14j^2`$ gates cost at most $`28n\ell+56\ell^2`$. Decode the position and symbol, then store the seed by wiring selections of subset ORs within batches of $`\lceil\ell/2\rceil`$ symbol indicators. There are at most $`6k`$ batches. The decoders and subset preparation use $`O(t+q+\ell+k\sqrt n)`$ gates. The selections, masking and final OR use at most $`6kt+2t\le24nk^3+2t`$. The sum is at most $`(52/256+o(1))S`$ since $`t\lt4nk^2`$, $`256nk^3\le S`$ and $`k\to\infty`$ uniformly. This argument applies to **every** guessed vector. The upper path needs no circuit evaluation on the machine.
* The [parent](../tape-scale-width/width.md) at `c7825181d94bad0b3149360a8c7a291029c1aaa1` obtains the movement bound by carrying a single ordered witness through arbitrary interruptions. Its [cut example](../tape-scale-width/cuts.md) only excludes a general conversion of prefix covers to those witnesses. Its [one-polarity example](../tape-scale-width/polarity.md) has an expensive cover for the other reply. The present construction realizes a diagonal relation on **actual paths**, with cheap covers for both colors on the entire query domain. Neither earlier argument by itself gives that statement.
* The [ONLINE matching test](../tape-online-guess/certificate.md#a-length-dependent-matching) at `9f814dc3f063a1f6458d956d43d600802e3c95fe` uses one submission to check privately guessed copies. Its complete matching gives an identity submatrix across the two halves. Here the expensive identity appears when the two exterior fields are together on one side of a partition and the middle is on the other. No prefix cut has to pay for this partition.
* The query's value on unrealizable strings matters. For example, on three two-bit fields $`X=10,Y=00,Z=01`$ in tested order, each exterior misses the middle. The first differences occur at different positions, so the group passes. Requiring literal equality of both exteriors would instead make an ordinary prefix cut expensive. The local machine guarantees the same readback in both directions, even with wrong guesses.
* The fast branch can reject a YES table. The common fallback handles full-domain completeness, including YES words outside the support. There is no claim of short **worst-case** time over nondeterministic paths, a deterministic short path simulation, or a counterexample for every smaller cap. The proof takes $`C=2`$ and also works for every fixed $`C\gt1`$.

## External comparison and priority

[Göös, Kiefer and Yuan, ICALP 2022, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol229-icalp2022/LIPIcs.ICALP.2022.126/LIPIcs.ICALP.2022.126.pdf#page=5) give the standard accepting-state cover at a split. A single ordered computation can supply two such states on the same path. [Hromkovič, Petersen and Schnitger, TCS 2009](https://doi.org/10.1016/j.tcs.2009.03.020) already report limitations of communication techniques for minimal automata. That comparison is at abstract level. [Draisma, Kushilevitz and Weinreb, v1 §4.1](https://arxiv.org/pdf/0909.5684v1#page=11) separate induced partitions from multiparty nondeterministic communication via Latin-square inequality. Fixing one argument makes the complementary relation a permutation matrix. Here cheap complementary covers at each ordinary cut are essential.

[Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) study arbitrary oracles with $`N^{o(1)}`$ query lengths in a bounded-error time lower bound for threshold $`2^{\mu n}`$ with $`1/2\lt\mu\lt1`$. The path here makes a query at least as long as the input. This construction has a different machine guarantee and threshold range. It has no consequence for the [deterministic no-oracle implication](../../../../../../STATE.md).

I searched the project, historical and Lean indexes for interleaved equality, cut rank and rectangle covers, and the academic graph for nondeterministic communication, automata, partition arguments, Boolean rank and ordered decision diagrams. I checked available references and citing records under the ICALP paper and arXiv `2109.09155`, the partition paper and `0909.5684`, the TCS automata article, and the MCSP journal and conference identifiers. The conference identifier had no local citation match. The academic snapshot is partial, with S2AG CS v2 of 2026-11-10, Crossref links of July 2026 and arXiv metadata through 2026-12-25. The historical local index reported stale data. The comparisons rely on the versions linked here. Priority remains open.

## Verification

Use the pinned Lean 4.19.0 toolchain. From the repository root with a standard elan installation run

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-cuts
python3 -B "$D/replay.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "../$D/First.lean")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

[First.lean](First.lean) checks the following in namespace `CutTest`, with only `Std` imported. Each printed theorem uses `propext`, `Classical.choice` and `Quot.sound`.

| Theorem | Verified step |
|---|---|
| `diagonal` | The passing relation on identical exteriors equals agreement at every tested position. |
| `cover` | A passing group admits exactly the stated alternative of a clean local test or a label requiring one bit from the other exterior. Conversely any valid such label implies a pass. |
| `splitCover` | The other exterior may be split with arbitrary fixed ownership. The label factors into one predicate on each side. |
| `allGroups` | Common readback gives the simultaneous projected-table condition for any group sizes and coordinate maps, including repeats. |

[replay.py](replay.py) ran the following finite checks.

* For two toy five-position layouts with two stored bits, different repeated indices, a full block and a short tail, test all $`2^{15}`$ strings at all 16 cuts. Two header values encode the layouts and two are invalid. For each observed label take **all** combinations of its observed prefixes and suffixes. The 524,288 word-and-cut cases produced 1,188 rectangles. All 526,112 pairs counted with multiplicity preserved the required reply.
* Trace both seed directions and the used ruler cells for all 256 choices of layout, toy data and seed. Exactly eight passed, precisely the projected pairs. Each trace used 20 unit moves in the toy layout.
* Test 15 integer parameter rows at both threshold endpoints and around a change in the floored cube root. These check the seed budget, group and cover estimates and initial distinct-coordinate count without materializing the exponentially long word.

The universal header union, failed-group cover, split middle group, full machine realization, uniform estimates and circuit premise are written arguments. The finite checks and Lean results are partial verification. Independent review remains due.

**Next decision.** Retain the width hypothesis or require a bound on the cost of certifying a whole middle against the two ends together. A necessary test for any such replacement is the identity restriction in [the final section](cuts.md#why-the-physical-substitution-fails). Whether a bounded price for every single interval suffices for many interleaved visits remains open.
