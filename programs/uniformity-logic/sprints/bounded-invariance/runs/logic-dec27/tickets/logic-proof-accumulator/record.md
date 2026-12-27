# Can one accumulator replace arbitrary consuming joins?

**PROOF · candidate for the [proof obligation](../../../../../../OBLIGATIONS.md).** Both ordinary implications with an unrestricted target remain open. Direct flattening fails for both. With an unrestricted target, any **fixed positive** number of accumulators has the same writer requirement as one. Two interleaved donors alone pose no obstruction to the join-free writer premise. For growing register counts there are two separate shared-oracle counterexamples. Each grants actual writers on the smaller side and defeats even arbitrary polynomial-length replacement proofs on the larger side.

## Questions and conventions

Use the [parent](../logic-proof-sweeps/joins.md#model-and-result) at `1bc5836b037bba3356a2cc6cb6c19d77accf68bc`. Set $`L=\lceil\log_2(m+2)\rceil`$. One polynomial-time path at parameter $m$ has cubic-log work and $O(L)$ write-only binary registers with bit insertions at either end. Take a polynomially padded typed choice string and one final permutation. The fixed forward decoder has squared-log work and name retreat. Enforce all clocks, syntax, visited cells, markers and terminal moves. Discard the whole output on any failure. Keep the common empty and truth-table branches.

- $`B_0`$ permits no joins. $`A_h`$ permits joins only by appending an entire ordinary register to one of $h$ designated accumulators, emptying the donor. No accumulator may be a donor. Write $`A_{\rm fin}`$ for the union with $h$ constant per description. $`B_{\ast}`$ allows arbitrary consuming joins.
- $P(D)$ asks for one unrestricted total polynomial-time surjection onto TAUT admitting a deterministic polynomial-time writer per globally sound source in $D$. Charge writing time. Preserve the exact bit string on **every** supplied full proof. $E(D)$ only asks the same target quantifier with polynomial bounds per source on the **existence** of such proofs. No common degree or selector is supplied.

The inclusions and the release construction give

```math
 P(B_{\ast})\ \Longrightarrow\ P(A_{\rm fin})\ \Longleftrightarrow\ P(A_1)\ \Longrightarrow\ P(B_0).
```

The same line holds separately for $E$. The two missing reverse arrows are the question here.

## Ordinary results

| Target restriction | Finding |
|---|---|
| Target itself in the smaller register class | [Direct hierarchy](direct.md). For every fixed $h\ge0$, one globally sound source with $h+1$ accumulators defeats every fixed sound target with $h$, including arbitrary replacement proofs. With $O(r)$ source registers and $O(U)$ raw bits, $`1\le r\le L`$, $`m\le U\le(m+2)^a`$ under the stated effective budget convention, the worst-case full length is $`2^{\Theta((rU)^{1/4})}`$. The lower bound holds for a fraction tending to one of the displayed distinct outputs. The upper bound is writable in polynomial time in the expanded length even for arbitrary consumption into no joins. |
| Unrestricted target from the join-free premise | [Semantic transfer](transfer.md). Arbitrary consuming joins with a constant number of registers are covered. This includes two interleaved donors of unbounded polynomial length with fully varying boundary assignments. More generally one can test schedules that expose at most squared-logarithmically many distinct live names and need only $O(L)$ donor flushes, with cubic-log buffering. |
| Unrestricted target from the one-accumulator premise | The same [schedule test](transfer.md#a-test-on-a-legal-path) allows unlimited donor flushes within the clock. This covers logarithmically many donors to each of any fixed number of accumulators, and arbitrary nesting when only constantly many previously joined strings are active. |

The direct lower bound splices charged paths at cuts in **generation** time. Decoder and host interfaces have to agree too. Expansion in two orders within blocks and a late anchor in each copy force too many pieces outside the frozen accumulator intervals. The small two-donor version already separates two accumulators from one. An unrestricted verifier can simply check the entire equality template itself. In particular this direct example cannot answer either ordinary writer implication. The [earlier signed-unit mass example](../logic-proof/mass.md) at `a8762de23283556440c06c8e494b37c1d7a7a2e0` charged one prescribed representation. Here the direct lower quantifier covers every sound smaller machine, and still permits a bypass on changing the target.

In the positive construction, rank intervals certify actual cells of the supplied path. Endpoint states identify a unique chronological decoding. The auxiliary producer prints local constraints on assignment wires, sharing names at all exposed interfaces. Pending donor bits can travel unread into the forward decoder. Every legal auxiliary representation has an inner solution exactly when the original inner CNF does. Thus **all** proofs of the auxiliary producer are safe for a globally sound source. At release, recompute the filtered result and schedule and compare the exact auxiliary string against the target proof. Invalid frames, even a fallback passed off as a valid auxiliary proof, cannot release the claimed original. A mixed frame must pass this same test on its actual inputs. Writers compute schedules on supplied proofs in the stated cases. Mere existence of schedules plus the length premise gives only lengths.

## A sharp boundary for shared-oracle proofs

A superscript denotes a **single** oracle shared by all roles including formula meaning. Charge query bits, reply, reset and cumulative extents. Count individual argument occurrences and impose squared arity. The two [recursive constructions](diagonal.md) with the [length strengthening](length.md) give different oracles satisfying

```math
 \begin{aligned}
 P^X(B_0)&\ \land\ \neg E^X(A_1),\\[0pt]
 P^Z(A_{\rm fin})&\ \land\ \neg E^Z(B_{\ast}).
 \end{aligned}
```

Thus even permitting the release verifier to discard **every assignment** fails to restore the implications uniformly over oracles. The sources use real, arbitrarily long consuming operands, with no copies retained. The second source only needs a growing number of receiving accumulators. Both oracles can also admit a [recursive jump](jump.md) from arbitrary unclocked polynomial proof-system codes into the respective larger class. No jump, even noncomputable, can have its range in the corresponding smaller class.

[Joint budget test](threshold.md). Cap the source at $r$ registers, $U$ raw bits and $j$ joins whose two operands each exceed $S$ bits. Use the effective integer budgets there, including $`1\le r\le L`$. Define

```math
 M=\min\left\{r,\frac{Ur}{L^4},\max\left\{\frac{j}{L},\frac{Sr}{L^3}\right\}\right\}.
```

Bounded $M$ gives ordinary and shared-oracle transfer from the unrestricted join-free premise to this capped consuming class, separately for writing and existence. Unbounded $M$ permits the two oracle counterexamples even with those caps on the larger classes. In particular for $r=L$ one may simultaneously bound total raw length by $`fL^3`$, total joins by $fL$ and each donor by $`fL^2`$ for arbitrarily slow effective $f$ tending to infinity. The oracles may depend on the budgets.

### What defeats an arbitrary target

1. A source checks every edge within and between adjacent banks of keys. The output challenges a path of variable vertex labels keyed by these same values in a different order. A joint witness makes the source false. In a finite stage eliminate a smaller producer if some eligible proof is false on a table with **no** joint witness. Only finitely many descriptions are active there. Otherwise all eligible proofs are true on every such table. Padded oracle flags for individual proofs eventually give actual writers for each globally sound smaller producer.
2. [Mix twice](mixing.md). First fix the particular unmarked proof selected for each key vector. Mix refutations in formula order while preserving an upper bound on how many hidden vertices span a cut. The first-selection bound gives joint rarity even for the entire support of positive probes. Then mix in generation order including the path, decoder and refutation. At every cut fix interval endpoints and all triple answers on the fixed labels. This keeps the first bound valid and excludes contradictory negative answers. The surviving table has a real false output, hence a joint witness, giving a single set of positive probes whose orders satisfy both cut bounds. Interleaving and a two-order permutation force too many ordinary pieces after freezing the accumulators. The thin-bank version charges several pieces per block.
3. On the unmarked completion search for any short target proof of the source text. If missing, freeze that entire prefix. Otherwise choose one such proof before drawing hidden path labels. Only its **verification** needs to survive planting. The two-order estimate permits arbitrary proof choices as functions of the keys. Verify that every queried flag and raw answer stays unchanged. A target that now emits the same false string is permanently unsound on that word. For a sound target all successful stages at its index must have been length failures and the single associated source is globally sound.

This differs from the [retained-copy control](../logic-proof-sweeps/reuse.md) and the [growing crossing allowance](../logic-proof-onesided/relative.md) at `90abfb181bc76e009188dbe6e6b5b4f8da8e0b75`. They varied a machine permission beyond the original consuming or crossing bound. The present comparison keeps consumption and the original logarithmic crossing bound. Both positive and negative tests grant the same access in the relevant oracle. An argument that fails to transport ordinary formulas to arbitrary charged oracle atoms could still succeed.

## Finite inspection and the previous open arrow

Let $S(D)$ be one deterministic test of soundness of all custom outputs through a unary length, polynomial per description including unsound ones. With the [actual-time blank test](../logic-proof-cubic/translation.md#finite-tests) at `0680d819f24d71937e4f461a48c2f61a5ae88648` the ordinary comparisons are

```math
 S(B_0)\ \Longleftrightarrow\ S(A_1)\ \Longleftrightarrow\ S(B_{\ast})\ \Longleftrightarrow\ H_3 .
```

For the upper implication guess a typed path, check its register ranks and simulate decoder, parser and a falsifying assignment by the [second program](mixing.md#the-two-program-bounds) without the extra annotations. The simulation is uniform here, with no hardwired eligibility data needed. It uses cubic-log work and polynomial time.

Use the [increasing clock](../logic-proof-logcross/logcross.md#from-a-crossing-limit-to-inspection) at `8627d01fc3c12ba8393d468b09c9858f52a77487`. Increment to the guessed parameter on blank input with strictly increasing prefix time, then count to overflow on $L$ digits in a sufficiently large fixed base beside the simulation. Freeze its decision until the last tick. The accepting time $F(m)$ is strictly increasing, polynomial per description and at least $m$. All visited cells fit a fixed cubic-log allowance at that actual time. Test soundness by complementing the blank test at $F(m)$ for the largest parameter with $`(m+2)^D`$ within that bound. If none exists all custom outputs are fallback.

Conversely the join-free path can simulate a blank branch for exactly $m$ steps with the actual-time space bound, including origins, clipping and final moves. Print a fixed false formula on eligible first acceptance and fallback otherwise. The typed length is strictly increasing so complement inspection through $`(n+2)^D`$ for acceptance through $n$, including zero. The two constant outputs make this reduction trivial to translate for sound sources. The finite equivalences do not decide either missing arrow.

For the original classes, both new oracles give $`P^O(W)`$ for logarithmic sweeps and $`P^O(Q)`$ for the two forward heads at cubic-log gap, while $`E^O(C)`$ fails for logarithmic crossings. See the [charged history maps](diagonal.md#consequence-for-the-earlier-walk-comparison) and [length argument](length.md#one-competitor-for-all-lengths). This obstructs relativization of the inner comparison left by the [earlier cubic result](../logic-proof-cubic/relative.md). No ordinary separation follows.

## Prior comparisons

- [Baschenis, Gauwin, Muscholl and Puppis, Proposition 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.114/LIPIcs.ICALP.2016.114.pdf#page=6) compare concatenation-free registers with sweeping passes. [Guillon, Theorem 5.3](https://www.numdam.org/item/10.1051/ita/2016028.pdf#page=19) separates sweeping and general two-way relations even for unary inputs. [Bose et al., Theorem 1](https://arxiv.org/pdf/2101.08011#page=8) characterize one-way resynchronization for bounded visits. [Benalioua, Lhote and Reynier, Theorem 5](https://arxiv.org/pdf/2604.11567#page=10) match states and registers of their append-only model with asynchronous bimachine states. Here an entirely different supplied proof may realize each requested string. The register count grows and all successful mixed proofs must remain sound.
- [Göös, Pitassi and Watson, Section 3.3, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7) restore blockwise density. [Razgon, Theorem 4](https://arxiv.org/pdf/1510.02951#page=8) uses matching width for nondeterministic ordered programs of bounded repetition. [Xiao and Huang, Theorem 3](https://arxiv.org/pdf/2612.38952#page=4) study semantic read-once programs. Our use of [the earlier mixing proof](../logic-proof-logcross/mixing.md) allows polynomially many probes of either sign and switches order between two mixtures. The second one carries the support, timestamps and restricted answers from the first. The two-order expansion estimate here is proved by counting, with no priority claim for the graph property.
- [Chen and Flum, Theorems 3 and 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) use the full p-optimality quantifier. [Egidy, Glaßer and Herold, Corollary 26](https://arxiv.org/pdf/2304.14702#page=12) transfer p-optimality between classes of languages. [Egidy and Glaßer, Theorem 21](https://arxiv.org/pdf/2408.07408#page=15) and [Egidy, Theorem 13 and Corollary 38](https://arxiv.org/pdf/2602.02294#page=11) give oracle results for optimal or p-optimal systems on broad language classes. Here the oracle tautology language is fixed within a comparison. A truthful bit for one exact proof, with finite elimination on permitted completions, grants writers to a restricted class while an enlarged class defeats arbitrary length simulation. [Egidy, Corollary 33](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.88/LIPIcs.ICALP.2026.88.pdf) gives an oracle with no recursive jumps despite failure of optimality. The range restriction in [the jump corollary](jump.md) therefore requires the extra index argument.
- The control on proof mass has independent prior attribution in [Braulov, Filmus and Smal, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13). It does not constrain unrestricted release after a change of representation.

I searched the scoped and cumulative semantic index and followed the local proofs. Some earlier semantic results reported stale vectors. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) had S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 supplemented through 2026-12-25 and July 2026 Crossref links to arXiv. I searched streaming and sweeping transducers, joins, bounded repetition, oracle proof systems and jump operators, checked references and citations by preprint and publication identifiers and compared external primary texts. Both linked versions of the jump paper have 44 S2AG references and no citing record. The STOC optimal-systems paper has 29 references and two citing records. The ICALP 2016 and Guillon records have four and two citing entries and no references. The journal DOI for the lifting paper and the MFCS publication identifier for upward translation were unresolved locally despite preprint coverage. The December read-once preprint has no S2AG match. Editions and recent citations are incomplete. **Priority remains open.**

## Reproduction and review scope

Run the four scripts here with `python3 -B`. The controls use finite instances. They do not construct the entire oracle or check the asymptotic theorem.

| Control | Observed |
|---|---|
| [Direct](direct.py) | 340 selector cases, 84 balanced masks, 82,944 cut tests including 6,656 with both donors occupied, 1,572 anchor tests, 141,120 interval tests and 546 scales |
| [Transfer](transfer.py) | 1,560 relations, 4,346 shared slots, 838 double attachments, 3,224 donor cuts and 13,636 damaged ranks. Two valid release controls, eight failures of missing binding and four of unverified fallback |
| [Mixing](mixing.py) | 86 weighted walks and 515 conditional checks, 2,187 first-selection examples, 40 possible conflicting answers with the same supports, 112 broken timestamp cases and 60 tied ones, 13,824 bank charges, 1,440 order tests and six wrong-proof flag cases |
| [Threshold](threshold.py) | 486 cap checks, 31 examples for each alternating tight resource, 12,870 balanced freezes, 1,451,520 interval checks and 80,640 earlier-cut charges. Grouping by whole lanes can split every round. Interleaving at every site is used in the corrected proof. |

With the pinned Lean 4.19.0 run `lean -t0 -DwarningAsError=true -j1` on each file from the repository's `lean` directory. The following are the reported `#print axioms` dependencies. Write $P$ here for `propext`, $C$ for `Classical.choice` and $Q$ for `Quot.sound` only in this table.

| File | Checked statements | Dependencies |
|---|---|---|
| [Freeze](Freeze.lean) | `avoid` and the change and charge lemmas `threshold`, `localDemand`, `disjointCharge` | $P,C,Q$ for `avoid`, $P,Q$ for the rest |
| [Boundary](Boundary.lean) | `tied`, `exactOrder` for interval wires, `release` for a valid matched frame | $P,Q$ for the first two, $P,C,Q$ for `release` |
| [Twice](Twice.lean) | `consistent` for signed answers, `crosses` for timestamps, `countSplits`, `budget` for the second restriction cost | $P,Q$ for `consistent` and `budget`, $P,C,Q$ for the other two |
| [Selection](Selection.lean) | `product` and `joint` for lists of chronological filters, with conditioning on survival charged once | $P$ for `product`, $P,Q$ for `joint` |
| [Incidence](Incidence.lean) | `interval`, `demand` and `charge` for changes under two cuts, union and the sum over blocks | $P,Q$ |
| [Length](Length.lean) | `dichotomy` under the selected-run premise and `noBound` under the per-exponent failures | $P,C,Q$ for `dichotomy`, none for `noBound` |

The machine encodings, chronology and resource estimates, conditional probability hypotheses of the finite counting lemma, density-restoring partitions, connection of both mixtures to actual computations, finite oracle construction and the jump are hand proofs. No independent review is claimed.

**Decision.** The direct approach is ruled out. A proof valid under shared charged oracle access with oracle atoms is also ruled out if the candidate constructions survive review. The first independent checks should try to break the second mixing by reusing a vertex after its interval ended or changing an answer with all its labels fixed, then test the length stage on a proof chosen by an exhaustive oracle-dependent search. The first outstanding ordinary step is to identify a property of explicit Boolean constraints that fails for oracle atoms and use it to build a sound intermediate producer and authenticated release on every supplied path. No change to the standing of the full p-optimality or bounded-invariance question is claimed.
