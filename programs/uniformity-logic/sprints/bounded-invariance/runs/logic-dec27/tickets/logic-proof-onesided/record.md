# One true representation and all refutations

**PROOF · candidate decision for the [proof obligation](../../../../../../OBLIGATIONS.md).** The [split-table barrier](../logic-proof-cubic/split.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648` fails under the proposed asymmetry. In fact **any** filtered polynomial-time source with the specified narrow output has a polynomial-time selectable representation of this kind in a forward producer. The first unresolved step is to obtain proofs of those selected outputs from a target promised only for **globally sound** producers.

Use $`L(m)=\lceil\log_2(m+2)\rceil`$, $Q$ for the two forward heads with gap $`L(m)^3`$, $C$ for $`bL(m)`$ total crossings per proof cut, and $R$ for arbitrary rereads. Keep the [original costs and syntax](guards.md). $P$ requires one unrestricted system translating the exact strings of all sound competitors by polynomial-time writers, including on failed inputs. $S$ asks for one deterministic inspection of every candidate through a unary length bound, polynomial per fixed description. The ordinary comparison remains

```math
 S(Q)\ \Longleftrightarrow\ S(C)\ \Longleftrightarrow\ H_3,\qquad P(C)\ \Longrightarrow\ P(Q).
```

Here $`H_3`$ charges cubic-log work per tape at actual blank-machine acceptance. The reverse translation implication is open.

## Findings

| Test | Result |
|---|---|
| [Which negative pairs are excluded?](tables.md#the-quantifier-that-changes) | Only one selected pair of local paths must have disjoint assignment sets. Projecting other paths can cover those very same inputs. Even after freezing diagonal paths, off-diagonal nonmatches may enter the positive cover. |
| [Sharp replacement for the table](tables.md) | With $`2^d`$ entries and a polylogarithmic first record, at least $d+1$ assignment bits are needed. Abstract local families attain this with a logarithmic first record. The explicit writer uses $d+2$. The exact-rewrite lower bound had cubic order in $d$. |
| [All supplied words](history.md) | One forward reader can print a negated CNF whose refutations detect a bad computation history or a false final output. The unique true representation of a true output is polynomial-time writable. This works even for the filtered fallback. |
| [Release into an unrestricted system](history.md#what-an-unrestricted-verifier-can-and-cannot-supply) | Validate the link and compare the exact auxiliary string before release, under unary fuel. This works even on unsound descriptions. Translation restricted to canonical histories of sound $C$ sources is equivalent to $P(C)$ itself. An auxiliary producer can fail on other histories of the same source. |
| [A fixed comparison of access rules](guards.md) | On one forward producer, checking agreement of consecutive short rows recovers $Q$. Checking one immutable proof walk with a bounded crossing list recovers $C$. A matching of row copies at polynomial width already recovers $R$. All comparisons include actual writers and separate finite length maps. |
| [Limit on a general inference](relative.md) | One recursive common oracle grants $`H_3`$, $P(Q)$ and $P(C)$ but denies translation under the square matching and for every stated unbounded growing factor on the two budgets. This relies on the pinned path lemma. It leaves the original middle implication intact in that oracle. |

The [known mass comparison](../logic-proof/mass.md) at `a8762de23283556440c06c8e494b37c1d7a7a2e0` rules out even polynomial length for one particular target by charging the expansion into signed units. In this ticket the writer can construct a short **representation**. Constructing a proof of its auxiliary tautology under an arbitrary common target is an additional requirement. The release equivalence works separately for length and for polynomial-time writing. The oracle diagonal defeats writers only.

## Source comparisons and limits on priority

- [Sağlam and Tardos, Section 1.2](https://arxiv.org/pdf/1304.1217#page=3) give the exists-equal problem. [Huang, Pettie, Zhang and Zhang](https://arxiv.org/pdf/1908.11825#page=1) analyze randomized multiple equality testing and set intersection. The present costs are exact, with an outer checked record and separate local choices. [The rectangle-cover characterization, Theorem 12](https://cs-people.bu.edu/mbun/courses/591_F19/notes/lec2.pdf#page=3) applies here after one adds a separating subset of assignment messages to the record.
- The deterministic writer enumerates points of a [polynomial fingerprint](https://www.cs.dartmouth.edu/~ac/Teach/data-streams-lecnotes.pdf#page=87) and greedy parity masks on the entire supplied pair. No random choice is entrusted to the verifier. The printed address tests containment of the two resulting codes.
- [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051#page=5) verify adjacent computation rows with forward heads. [The partially ordered NFA universality construction, p. 5](https://iccl.inf.tu-dresden.de/w/images/0/0d/On_the_Complexity_of_Universality_for_Partially_Ordered_NFAs.pdf#page=5) recognizes invalid transitions. Our two copies of a row instead allow a guessed position to witness their disagreement while the producer prints the entire narrow formula.
- [Chen, Flum and Müller, pp. 5–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) discuss soundness in a common proof system. The additional release test here authenticates one representation on a supplied input. [Upward Translation, Theorem 27](https://drops.dagstuhl.de/storage/00lipics/lipics-vol272-mfcs2023/LIPIcs.MFCS.2023.44/LIPIcs.MFCS.2023.44.pdf#page=12) compares optimality across classes relative to an oracle. [The SPARSE framework, condition V2](https://arxiv.org/pdf/2602.02294v1#page=14) encodes soundness in an oracle. Our summaries encode blank cubic acceptance with charged queries. We adapt the [earlier oracle](../logic-proof-rereads/barrier.md) using the [stronger short path lemma](../logic-proof-logcross/mixing.md#statement) and a varying multiplier supplied on the proof.

The program search and semantic history search were checked alongside the pinned records. The latter reported stale local vectors. Offline scholar searches included exists-equal, multiple equality, nondeterministic communication, rectangle covers, computation histories and p-optimal systems. The snapshot includes S2AG CS dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 through 2026-12-25 and Crossref links to arXiv dated 2026-07. I checked links in both directions under preprint and publication identifiers where available. For example `1304.1217` and its FOCS DOI each found 11 S2AG citing records but no indexed references. Both identifiers for `1908.11825` gave 21 citing records. The MFCS oracle DOI missed locally, while `2304.14702` gave 29 references. The SPARSE preprint gave 32 references. I checked the statements online, using the conference version for the automata comparison. Incomplete coverage leaves priority open.

## Reproducibility

From this directory use `python3 -B` with each program.

- [tables.py](tables.py) checks 65,536 pairs of local families, 256 small table pairs, 7,168 adverse joins on matches, 8,128 incomparable pairs of codes, one larger reduced-width encoding and 103 full-scale size calculations.
- [walk.py](walk.py) reconstructs 192,752 symbol expansions of 984 walks and tries 78,981 candidate crossing lists with terminal cells. Exactly 20 pass the small exhaustive reconstruction test. It checks 10,000 lengths and 315 equality links.
- [history.py](history.py) tries 4,096 two-step encodings, including seven locally valid cases losing truth through inconsistent copies. The ten abstract release cases include a failure when link verification is omitted.

From the repository's `lean` directory run the pinned Lean 4.19.0 with `-t0 -DwarningAsError=true -j1` and the relative path of each file. Each imports `Std`. The following table lists the coverage and results of `#print axioms`.

| File | Lemmas | Axioms |
|---|---|---|
| [Joins.lean](Joins.lean) | Negative rectangle decomposition, converse using incomparable subsets, arbitrary relation by a guessed right word | None for `negativeCover`. The others use `propext`, `Classical.choice`, `Quot.sound`. |
| [Code.lean](Code.lean) | Zero-count incomparability and sum under repeated halving | `propext`, `Quot.sound`, also `Classical.choice` for `unaryCost` |
| [History.lean](History.lean) | Chained local rows, correctness of the disjunction, safe release given a checked link | `propext`, `Quot.sound`, also `Classical.choice` for `reflection` and `release` |
| [Scale.lean](Scale.lean) | Width margin, reservation and trial bounds, cofinal admission of each fixed multiplier | `propext`, `Quot.sound`, also `Classical.choice` for `trials` |

No independent review is claimed. The counting estimates, mask selection, machine constructions, guard simulations, translation implications and oracle proof remain hand arguments. The finite controls do not simulate an infinite oracle.

**Next decision.** Concentrate on the walk test at its exact logarithmic charge. An approach using the one-sided criterion must either construct one sound intermediate producer per sound source or explain how a writer obtains proofs under the restricted promise. A useful falsification test is to change the locally legal row copies of the constant-true example while keeping the final release check available. A method valid for arbitrary polynomial-width pairings and unchanged under the charged oracle convention would contradict the relative result.
