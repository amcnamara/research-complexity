# What changes when a later slot reads a private parent?

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** Some families require $\Theta(r\log r)$ common bits after the entire input has been read, even if every proposal can also consult a bounded number of old roles. This happens with $r=2n$ slots in just two layers, an explicit locality-two print of width $m=\Theta(r)$, and all choices of reciprocal partners permitted. Every prefix has one extra positive continuation digit. The full print has $N=\Theta(r\log r)$ bits. The attaining circuit uses $\Theta(N)$ physical gates and leaves one genuine survivor. Thus reading and using the full verifier is sufficient on this family.

## Decision and limits

The estimates below are for one post-scan message to both circuits, no further direct reads, and $h$ adaptive role probes per proposal. A role is tested on a whole old name. The same system must have at most $R=O(\log m)$ unmatched names other than the distinguished source and each must project to a genuine old answer. It can rematch globally across cells, signs as appropriate, and the [fixed bank](../bit-paired-agreement/bank.md). A gate shared anywhere counts once.

| Case | Decision |
| --- | --- |
| [Private addresses in two layers](cuts.md) | At bounded $h$, at least $n\log_2 n-O(n)$ bits, already on permutations. This lower bound even tolerates arbitrary projections and constant positive success on a uniform permutation. |
| [Repeating an address](degree.md) | With $h=n$, permutations need no address bits while maximum degree two costs $\tfrac12 n\log_2 n+O(n)$. Arbitrary repeats cost $n\log_2 n-n\log_2\log_2 n+O(n)$. Equations (1) and (6) give the general polynomial-budget tradeoff. |
| [Public parents or fixed high groups](controls.md) | A linear message suffices. With known parents rebuild the suffix. At constant high groups in the original rows switch the last nondefault. Correlation in the chosen states alone does not force the larger message. |
| [Intersecting rows at fixed depth](profiles.md) | Private parents and changing high groups still allow $O(r)$ bits and constantly many roles on the [masked print](print.md). This includes all five-symbol tables of the parent example. |
| [Worst case over row tables](threshold.md) | At fixed positive depth with a fixed odd minimum of $k$ allowed symbols, an odd alphabet smaller than $2k$ forces the linear upper bound. Above $2k$ there is a superlinear example. The threshold for at least three choices is seven symbols. |
| [An alternative complete name](names.md) | Recording the selected sign explicitly gives the superlinear example even with the original five symbols. The underlying projected words can be identical in the two models. This example depends on how the role query is presented. |

The disjoint rows in the first example make membership of a complete word one test of the preimage of a subset. Condition only on common answers to frequent tests, splitting the possible parent classes. All remaining queries crossing a class are unlikely to succeed. On an artificial table rejecting every such query, indistinguishable parents leave a large excess of positive names. A cheap proposal system would have to leave many names unmatched **on average on the real inputs** as well. This uses only reciprocity and individual transcript replay. In particular the proof never decodes the requested parent from a prescribed first partner. [Ranking small lists of possible child sets](production.md) attains the information estimate.

The independent-slot proof in [the parent](../bit-matching-redesign/balance.md) retained one unmatched name under a wrong summary. It proves a linear bound in the number of slots, with one bit per slot sufficient there. Here the message must preserve almost as much information as the address table even when the actual local rule and a common whole answer are given away. The stronger bound uses the full count of unmatched names on an artificial role table.

In contrast, a role query on a word with a known legal suffix tests a prefix. Extra bank pairs can carry an index for the first violation without having to locate it on a fresh unindexed input. Pairwise intersection in bounded depth permits several queries to simulate that prefix test even in the absence of a universal suffix. Both constructions match all names except one old positive, and every offered inverse is computed under the same message.

**No general separator lower bound follows.** A known old answer is itself easy here. For example the bit can be parity of independent colour rows and costs $\Theta(r)$ gates by literal dependence and the binary parity chain. Even a designated answer with that colour takes linear size. Lifting such an answer through the earlier baseline needs access to the underlying proposals. A bounded number of role checks cannot supply that access here. Conversely the [costed construction](production.md#physical-prices) allows the whole table at polynomial price. The comparison permits any lawful mixed replies. The [common-word label observation](production.md#which-observations-are-being-priced) specifies which additional calls can be granted for free. Arbitrary unpriced changes of the source or direct inspections inside a helper would require another argument.

## Exposure and related work

I authored [the previous message result](../bit-matching-redesign/evidence.md) at `bb0b6b0f54540deccb537fb2a86407de253a87dc` and [the earlier bank comparison](../bit-paired-agreement/bank.md) at `ec4bed5d04b931fa4f0b88ee57220096652af982`. The assignment disclosed the two-slot control, its last-switch explanation and the numbers 256 and 144. Their reproduction here is an informed check. Before source comparison I predicted a superlinear obstruction from incompatible prefix classes even though transmitting a positive answer is cheap. My competing prediction was that auxiliary bank names would allow local checks of successive prefixes. The two predictions apply under different row hypotheses. The starting tree for internal comparisons was `a52ebe6787c79d458c7eae40dbec684d1272c82b`.

* [The first-coordinate product](../bit-pair-advice/calibration.md#a-product-for-all-the-predicates-at-once) provides signed cancellation in independent coordinates. In the new prefix-dependent setting changing the first **excluded** digit preserves failure there. Changing the first **allowed nondefault** digit can invalidate the suffix. These are different uses of an involution.
* [The ordered projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6` and [the masked specialization](../bit-matching-redesign/prints.md#preserving-the-answer-names-at-locality-two) supply linear width and control of trace fields. The specialization here uses precomputed lists of functions on every possible parent, with a private lookup only inside a gate that vanishes at legal words and middle vertices.
* [Lee, v1.0.0, Lemma 3.4 and Theorem 4.1(1b), pp. 10–12](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives shifted re-evaluation, locality-two compilation and projection for exact search with a quadratic width bound. I checked the indexed page text. The information at a complete name needs the additional implementation check above.
* [Munro, Raman, Raman and Rao, v1, abstract](https://arxiv.org/pdf/1108.1983v1#page=1), [publication](https://doi.org/10.1016/j.tcs.2012.03.005), study representations supporting permutation and function powers, including inverse images. Their representation must answer the indicated operations. Here a successful matching need never explicitly return any inverse image. Subset ranks implement one upper bound.
* [Göös and coauthors, v3, Lemma 5, pp. 23–24](https://arxiv.org/pdf/2205.02168v3#page=23), [conference](https://doi.org/10.1109/FOCS54457.2022.00111) and [journal](https://doi.org/10.1145/3663758), use signed inner and outer matching in a formulation from a unary Nullstellensatz proof. [Li, ITCS 2024, abstract and introduction](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.75/LIPIcs.ITCS.2024.75.pdf#page=1) treats black-box reductions between total search problems with differing solution abundance. The experiment here prices one common message before arbitrary local rematching. It gives an explicit attaining rule even when only a single answer is permitted.
* [Dorsch and coauthors, v1, abstract](https://arxiv.org/pdf/1705.08362v1#page=1), [conference](https://doi.org/10.4230/LIPIcs.CONCUR.2017.32), address refinement for bisimilarity. The splitting used here conditions an input class on frequent replies while charging the entropy cost of each split. It needs no efficiency theorem about computing partitions.

I searched published program records and cumulative history, including semantic searches on one-message matching, signed products, cuts and private addresses. Some local and DOI vectors were stale. The academic graph and external searches covered permutations, subset queries, representation of functions, refinement, and End-of-Line query bounds. The graph included S2AG CS v2 of 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv 316 with updates through 2026-12-25, Crossref to arXiv through 2026-07 and selected dated OpenAlex updates. I sampled citations and references under the preprint and published identifiers above where available, including both Zenodo identifiers `25293697` and `25293698`. Earlier references and recent citation links are incomplete, with no resolved S2 identifier for Lee. The page text was available locally. There is no external theorem premise for the counting bounds. Priority remains open.

## Checks

From the checkout root using Python 3.14, Node 25, pinned Lean 4.19.0 and the local Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlap-summary"
for f in words restriction controls profiles boundary
do
  python3 -B "$T/$f.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Replay Intersection Bank
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean"
  done
)
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

* [Signed words](words.py) checks all 32 tables through three parents, 3,186,176 raw words, 30,008 prefixes, 80,064 proposals at four probe budgets and 1,920 role calls. [Restrictions](restriction.py) checks 210 finite classes including every nonempty subfamily of permutations on three points, with a largest observed artificial surplus of 127.
* [Controls](controls.py) checks 4,096 rebuilt two-slot tables, the reported first and last switch comparison and 214,208 bank and old names across 384 cases. [Profiles](profiles.py) agrees with direct prefix tests on 641,376 cases across 96 forests using 605,025 full membership questions. It exhausts prefixes on 32 selected six-slot forests and samples interleaved ten-slot cases with a fixed seed. [Boundaries](boundary.py) checks 21 size thresholds and 57,720 proposed annotated names with 7,098 valid answers and 68 surviving names over 68 input tables.
* [Replay.lean](Replay.lean) proves the iterated restriction inequality, union bound and the resulting surplus cap given rare changes and per-name replay. [Intersection.lean](Intersection.lean) proves intersection from size, coavailability of opposite test bits and simultaneous transmission through arbitrary repeated parents. [Bank.lean](Bank.lean) proves the survivor and the reciprocal matching of all other used names, assuming the prefix predicates, monotonicity and the specified sign-reversing involutions. Unused bank pairs are handled directly.
* The reported axioms are `propext`, `Classical.choice` and `Quot.sound` for `rare_union`, `surplus`, `meet`, `survivor` and `covered`. The lemmas `retained` and `simultaneous` use `propext` and `Quot.sound`. The lemma `coavailable` uses no axioms. These are author checks. The full compiler and slot layout, the correspondence from arbitrary circuits to transcripts, the partition product formula, the context construction and asymptotics remain handwritten. The finite programs check the combinatorial constructions and omit the full compiled trace array.

**Next decision.** Determine whether the masked five-symbol upper bound survives unbounded dependency depth with $O(r)$ bits and a constant query budget. The first missing step is to construct the simultaneous testing contexts without sending growing ancestor lists or making a growing number of full-word queries. The selected-sign comparison shows that a different encoding can change that question.
