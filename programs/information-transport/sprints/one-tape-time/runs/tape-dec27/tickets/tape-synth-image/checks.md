# What SCALE can use from the singleton test

[First control](image.md) · [Two outputs in total](two.md) · [Space and control](price.md) · [Proof register](../../../../../../OBLIGATIONS.md)

**Receiving decision proposed.** Keep the small-catalogue **lower** bounds. Reject a general rule adding stage times, even for a single fixed-length stream with one accepted value and a linear-time uniform generator for it. To charge a particular implementation at the sum of the stage times, exhibit the storage and access schedule, a finite-state test or another decision procedure. The candidate changes a simulation premise. It gives no lower bound on a particular threshold decision, oracle, reduction or class.

| Exact test | Positive images per length | What forces travel | Escape |
|---|---|---|---|
| [Uniform tags and a stack](image.md) | One, with exponentially many positive inputs | Exchanging whole local histories at the same length puts a long factor at the wrong position. A separate record charges the surviving storage. | Logarithmically many bits **in control** give linear time. Sublinear consecutive advice on the work tape alone does not. |
| [Selecting a bit](two.md) | One, with at most two outputs including all failures | An easy continuation precludes repeating a crossing list across advances. Other continuations of the same length force the prefix configuration to distinguish the data. | Guess the selected position, or supply one bit about the length. The restriction to one fixed length breaks the pumping argument. |
| [Regular comparison](price.md#same-cut-matrices-different-costs) | One, with the same producer as in the first control | The coordinate counts and even all cut matrices up to relabelling persist. | A fixed zero test makes the decision linear. |

Both lower bounds are $`\Omega(N\log N)`$ moves with a matching worst-case time upper bound. Each charges the entire run including final work. The first also covers a fast accepting path in a sound nondeterministic machine. The second admits linear-time unambiguous recognition for **both** answers, with at most one valid guessed position or default. This latter contrast addresses the [sprint's determinism test](../../../../SPRINT.md). It relies on the same deterministic prefix serving the untested continuations. No online answer deadline is assumed.

## What has been priced

In the [earlier composition proof](https://github.com/amcnamara/research-complexity/blob/303b13d4adc9a72b2ad2f6419adfa24d2a599885/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-compose/compose.md) the many possible messages carried independent edge bits. That argument did not test sparse positive images. The first new example instead constrains the **positions** of substrings in all positive inputs. The second constrains the **lengths** of accepted words in a regular subset. Both use many positive inputs. Neither asserts hardness with few positive inputs.

For maximum output length $M$ and $K$ distinct accepted messages at a fixed source length, their prefix tree, with marks at accepting nodes and a rejecting sink, needs at most $`2+KM`$ states. Test the mark at termination even when one word is a prefix of another. This uses only the image actually reached on positives because a fixed consumer cannot reject the same message elsewhere. A nonuniform finite control storing the tree therefore uses $`O(1+H+\log(M+1))`$ bits of state, with $`H=\log_2(1+K)`$. The transition table is given for free at this length. The log count of words does not pay for this table, the current prefix or the movement of a comparable record. The [control tradeoff](price.md) shows that even the logarithmic position term can be necessary at $K=1$. The [enlarged target](price.md#same-cut-matrices-different-costs) has exponentially many accepted words despite the single reachable positive value.

* In [SCALE's one-word test and (7)](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/travel.md#output-diversity-versus-displacement), the proof fixes one output and uses an enlarged finite control with an emission index. Its union over actual positive words needs no uniform implementation of the list. The [cut comparison](../tape-scale-stream/cut.md) on its specified source remains intact. That source supports the local donor law and small source YES catalogue used to charge the producer. Our controls have an exponentially large source YES set, and their producers are cheap.
* [Sequential erased calls](https://github.com/amcnamara/research-complexity/blob/69e938735126c4e58ee2eac0151020e14805ebc2/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-queries/scale.md#query-counts-and-length-regimes) grant a reply and count projected catalogues. [The subsequent sweep test](https://github.com/amcnamara/research-complexity/blob/27d683cd64dc816ce2ef80d255a8f4661ee46427/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-sweeps/audit.md) also grants a unit-cost oracle. Our target has zero variation in every positive projection at a fixed length. The movement comes from implementing the **decision** without a free reply. This cannot be added to a producer lower bound without proving the two charges on compatible runs and accounting for reuse.
* [WINDOW's positive experiment](https://github.com/amcnamara/research-complexity/blob/5b7b19e46e9be16c1ae653e65e457b0e142a6154/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-local/proof.md) can accept every word. Its [timed assembly](../tape-window-joint/closure.md) fixes the reference time and cursor at changes. The first new exchange preserves total length and cursor **residue**, substituting translated histories at different times and positions. It invokes soundness on that resulting word. The second proof needs soundness at other lengths and completeness on other continuations. Neither is a bound for positive timed assembly alone.
* [REUSE's order argument](https://github.com/amcnamara/research-complexity/blob/fd2ab7fcd61db3a51ea4a453aee5a5fde271455a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md) already records visits, current symbols and cut snapshots. Here the first record intentionally loses the cursor. The second record keeps it to form rectangles or recover a deterministic configuration. The [fixed flip test](price.md#same-cut-matrices-different-costs) also preserves all position partitions, even the order of individual bits.

The logarithmic excess supplies no fixed power improvement. To transport either argument further one would need the corresponding location or length restriction on an actual input family, enough distinguishable prefixes, and soundness for the constructed mixed words. A fixed power-of-two length promise alone does not supply the second condition on lengths. An arbitrary oracle or an independent advice head changes the resource.

## Prior methods and status

These are hand deductions using the indicated machine model. There is no external graph, rank or number-theoretic premise in either new lower bound.

* [Maass, Transactions of the AMS 292 (1985), Theorem 2.1 and proof of Lemma 2.2, pp. 680–683](https://igi-web.tugraz.at/PDF/25.pdf#page=6) proves a quadratic separation for polydromes, with the same extra one-way input. His reconstruction on pp. 682–683 records input advances at crossings. The hard source has two independently usable tapes. Here a fixed one-way message connects separate linear stages and has one positive value. The move from a deterministic prefix to a choice of continuations has a direct precedent in his `2.
* [Li, Longpré and Vitányi, CWI CS-R8612 (1986), Definition 2.2 and Jamming Lemma, pp. 3–4](https://ir.cwi.nl/pub/6277/6277D.pdf#page=5) charge reconstruction from interval contents and boundary sequences with input positions. Compare the [conference text, `2](https://groups.csail.mit.edu/tds/papers/Vitanyi/PoweroftheQueue.pdf#page=2). The [1992 journal paper](https://doi.org/10.1137/0221042) reorganizes the argument. The locator here is for the report.
* [Pighizzini, arXiv:0905.1271v1 (2009), p. 5](https://arxiv.org/pdf/0905.1271v1#page=5) gives the classical matching-crossing join with input on the working tape. With a separate input the stored post-step symbol, concatenation of consumed fragments and control of the resulting length are additional obligations. [Geffert and Popély, RAIRO 34 (2000), p. 359, item (2)](https://www.numdam.org/item/ITA_2000__34_5_357_0.pdf#page=4) survey the logarithmic one-way space threshold. The elementary strong-span argument is included in [the price comparison](price.md#a-sharp-boundary-for-a-small-consumer). The per-length lower bound on reachable messages uses the exchange.
* The [earlier two-tape comparison](../tape-synth-compose/transfer.md) distinguishes joint head control, counters and a one-way output. The same model distinction applies here. No priority claim follows from the general simulation bounds or from finding no identical sparse-image result in the searches.

The starting tree was `1c21db7d6d158f886e19ad40c4e1d5db250d6f41`. Search covered the program, historical, public and library indexes for crossing sequences, one-way tapes, pumping, palindromes and positive catalogues, with semantic search where available. Some historical and DOI vectors were stale. The academic snapshots included S2AG CS v2 (10 November 2026), arXiv 316 with changes through 25 December and partial Crossref coverage. I checked citation records for the queue editions, Pighizzini, Hennie and the 1965 crossing paper, and searched the primary texts and subsequent literature online. The Pighizzini text was added and retrieved locally. The Maass citation refresh encountered a JSTOR versus AMS identifier mismatch and then rate limiting on the canonical identifier. I checked the [author's scan](https://igi-web.tugraz.at/PDF/25.pdf) directly. Earlier citations and editions may be missed. Priority and independent review remain open.

## Verification

From the repository root with the pinned Lean 4.19.0 compiler run

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-image
for f in Exchange Visits Pump; do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true \
    --root="../$d" "../$d/$f.lean") || exit 1
done
for f in machines visits two price; do
  python3 -B "$d/$f.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

All three independent modules use `Std`. The fourteen `#print axioms` queries report either no axioms or only `propext` and `Quot.sound`.

| Module | What is checked | Remaining premise |
|---|---|---|
| [Exchange.lean](Exchange.lean) | `Exchange.total`, `Exchange.displacement`, `samePhase`, `noLongPair` and `lightBound` check total length, the strict displacement, residue propagation, the factor contradiction and the count from injective signatures. | The two ordered lists give an exchange, the exchanged fragment occurs in an accepted word and the tag property holds. |
| [Visits.lean](Visits.lean) | `swapFits` checks the initial and consecutive local snapshots for a tile permutation preserving ports and local order. `actualEntry`, `actualExit` and `replaceBits` check the current symbol at joins, including empty fragments. | The movement model realizes the local visits and supplies the agreed ports. The two abstractions are checked separately. |
| [Pump.lean](Pump.lean) | `hit`, `noProgression`, `silent` and `distinct` check the dyadic argument and its implication for a repeatable join. `recover` checks injectivity from one deterministic decoder for the probes. | The path splice retains the near history and increases length by the enclosed advances. The actual suffixes implement the probes. |

The machine descriptions, extraction of visits, application of the joins to machines, rectangle covering and description lengths, asymptotic bounds and batching remain hand arguments. No prior CHECK verdict covers these claims.

* [machines.py](machines.py) compares the online and delayed emissions, two independent parsers and both consumer variants. All 32,767 inputs through length 14 passed, as did 248 diagonal and 2,480 crossed pairs, 84 damaged targets and uniqueness at 102,474 aligned starts.
* [visits.py](visits.py) checks 248,864 ordered inequalities on interleavings and replays every local read on 864 exchanged walks. Of these, 855 exchange unequal lengths, 708 involve empty visits, 432 involve adjacent tiles and 842 change the word. In 3,082 cut splices, 2,209 gave a new word and 2,578 cut inside a visit.
* [two.py](two.py) checks all 65,535 words through length 15 against separate parsers and all valid guess positions. It tests 8,144 easy words with 77,728 equal-length probes, 720 repeated joins including 65 with zero increase, and 9,025 arithmetic progressions. Both walk tests use a small local transition relation to check the joins separately from language recognition.
* [price.py](price.py) tests 10,982 physical translations of the bounded interval, 8,191 full-domain flip comparisons and 242 selected paired words. These are exact finite tests. They do not enumerate arbitrary deciders or certify the asymptotics.

## Transfer status

The first SYNTH checkpoint here recorded the prior cost concern and the absence of a new prediction specifically for singleton images. Before publishing I recorded the ongoing SCALE test of repeated sweeps, actual positive projections and the distinction between a conditional allowance and physical access. The [earlier receiver note](../tape-scale-queries/verification.md#receiver-note-on-two-stage-addition) concerns the large-image example. The [hour-three audit](../../reports/2026-12-27-084544-hour-03.md) retained the sparse-image question.

The receiving ticket `tape-scale-sweeps` closed at `27d683cd64dc816ce2ef80d255a8f4661ee46427`. The SCALE investigation continued on `tape-scale-affine`. Its oracle and varying tests are separate from the present one-stream result. Receipt of these **new** arguments and the receiver's decision remain pending. Reassess if a proposed transfer supplies a paid way to keep both records local or forces the needed input restrictions on its own domain.

A separating follow-up would fix **two possible outputs total** at each length and supply a distinguishing output coordinate and its accepting bit in $O(\log N)$ consecutive ordinary work cells at home. Does exact comparison still cost superlinear movement for some linear producer? Charge all access to that coordinate, with no independent reader. The uniform-tag example has many negative messages. The selector example becomes linear with its one supplied bit. Neither settles this intermediate model.
