# What was verified

## Prior constructions and the extra requirement

[The parent raw construction](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits) already specifies the effects of arbitrary partial inputs, the joint law and the value of a successful validation. It runs a separate pair of linear left inverses for each pair of sets of $k$ cells. For fixed $k$ the old alphabet can grow exponentially, while for growing $k$ the explicit list has at least $`n^{2k}`$ entries. This is a cost of that implementation. It gives no lower bound against sharing.

The coding ingredients of [the new construction](recovery.md) are established methods.

* [Sipser and Spielman, Expander codes](https://doi.org/10.1109/18.556667) use local constraints on expanding graphs. For erasures, [Di, Proietti, Telatar, Richardson and Urbanke, Lemma 1.1](https://cnls.lanl.gov/~chertkov/Papers/02DPTRU.pdf#page=2) ([journal record](https://doi.org/10.1109/TIT.2002.1003839)) characterize the residual erasures of iterative decoding by a stopping set. The fact used here is that if every small nonempty missing set meets a check once, the unknown set must shrink. I checked the indexed statement of Lemma 1.1. The direct PDF fetch was unavailable. The argument and count needed here are included in (3)–(5).
* Our lists in (4) form a disperser. [Li and Mao, v2, Definition 2.2 and Lemma 2.3](https://arxiv.org/pdf/2410.15506v2#page=12) give the neighborhood requirement and a probabilistic construction. Their [equation (4), p. 13](https://arxiv.org/pdf/2410.15506v2#page=13) records the same concatenation by tuples of neighboring symbols and credits [Guruswami and Indyk, FOCS 2001](https://doi.org/10.1109/SFCS.2001.959942). See also the [SODA 2025 record](https://doi.org/10.1137/1.9781611978322.190). I used the arXiv version for the statements.
* [Li and Mao, Theorem 4.5 and the procedure on p. 15](https://arxiv.org/pdf/2410.15506v2#page=15) address ordinary decoding with errors and erasures. In their procedure conflicting reports can lead to discarding observations. That operation has no immediate positive implementation on raw presence bits. Our circuit keeps **both** reports. It needs simultaneous truthfulness on every partial codeword and availability of at least one sign per bit on every sufficiently occupied input. Availability permits arbitrary contradictions. A positive acceptance test can then use any one choice as a lower bound on its actual output. This is the technical difference in the comparison.

The [clipped circuit](lift.md#positive-validation) places all ports of a type in a single message **before** making these tuples. A decoder for an individual port need not be duplicated across choices of cells. The old proof of rejection and independence uses the exact messages at the two ends. It does not require that an arbitrary set of reports specify a unique consistent message.

The [transfer](transfer.md) uses the previously published finite extraction and pattern constructions, with the [complete matching theorem, v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) ([STOC record](https://doi.org/10.1145/3798129.3800824)). Only the power example (15) additionally uses the old [reviewed sparse host input](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#where-the-exponent-comes-from). The construction (1)–(11) needs neither matching premise.

**Search limits.** I searched the program, paper and history indexes for positive erasure recovery, stopping sets, shared gates and disperser codes. Papers and programs had semantic results. Local historical vectors were stale. The academic index used S2AG CS v2 from November 10, 2026, July Crossref links, arXiv metadata through December 25 and selected later updates. I checked available references and citing records under the coding DOIs, the Li–Mao preprint and published identifiers, and both matching identifiers. The index missed the Sipser–Spielman journal DOI and the SODA record. For some other older articles only citing items were available. Live and indexed primary text supplied the comparisons above. This is a retrospective comparison to the coding literature. Priority of the combined result, coverage of other editions and independent review remain open.

## Reproduction

From the repository root use its Lean 4.19.0 toolchain and Python with assertions enabled.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Recovery.lean")
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal coverage

[Recovery.lean](Recovery.lean) models the two sign wires by a relation between positions and Booleans. A row at one position lists the other positions of a check. The update is the union of retained signs and all possible parity signs. Under the small-set condition and the initial count bound, `progress` proves a strict decrease in the number of unfilled positions if that number is positive. `complete_run` proves totality without any consistency hypothesis. `truthful_run` proves preservation of truthful signs and `exact_run` concludes exactness under the additional word and check hypotheses. The truthfulness theorem uses no axioms. The other three report `propext`, `Classical.choice` and `Quot.sound`. The classical count is used only in the proof.

The counting arguments for existence, implementation by shared prefix and suffix circuits, gate accounting, clip wrapper, probability laws and consequence (13) are written proofs. The [parent Lean file](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/Ballot.lean) separately treats the abstract high crossing, clip identities and conditional translation. Neither Lean file formalizes the complete reduction.

### Finite exercises of the gates

[checks.py](checks.py) uses small cyclic parity codes and fixed lists that satisfy the needed properties with different constants. No random graph theorem is inferred from these examples.

* On six positions the script compares one update to its direct formula on all 4,096 assignments of the four sign states. All 3,402 assignments with at most two erasures become total. All 512 partial observations of the eight codewords stay truthful.
* With two ports and two old input bits use a 16-position code. All sets of one or two erasures meet a check once. The 32 cells report cyclic windows of seven bits. Enumerating triples of missing positions shows that at most 14 cells can omit any fixed triple, so any 16 cells suffice.
* There are 30,720 clip evaluations on the path, including projections, arbitrary port values against different data, partial, multiple and inconsistent inputs. Of 4,321 enabled checks, 2,017 had contradictory signs and 560 high inputs required a successful pair check after the other tests failed. The partial raw cases sample the cube with a fixed pseudorandom seed.
* For AND at split one use the two maximal rejections. All 2,048 choices of three payloads and two independent port offsets give 4,096 rejecting joins. The frequencies for all 1,024 pairs at the endpoints factor as required even though they have a common neighbor.
