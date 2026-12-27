# Literature and program decisions · 27 December 2026 UTC

[Program map](README.md) · [Uniformity reading guide](uniformity-logic/LITERATURE.md) · [Transport reading guide](information-transport/LITERATURE.md)

## Where the search changed the work

| Prior work | Decision for the first investigation |
|---|---|
| [Chen and Flum’s proof equivalence](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) and [bounded halting characterization](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) | Require one algorithm with polynomial time for each fixed description. A test that hardwires each first counterexample evades the question. |
| [Two-head automata, Example 9](https://arxiv.org/pdf/0906.3051#page=5) and [synchronization](https://doi.org/10.1016/j.tcs.2012.04.006) | Test the head distance and exact length in the [path reduction](uniformity-logic/TWO-HEADS.md). The history comparison itself is classical. |
| [Sparse oracles](https://arxiv.org/abs/2602.02294) and [stronger choiceless evaluators](https://arxiv.org/abs/2612.21673) | Test whether a proposed lower bound uses a special grammar, a symmetry requirement or access to the machine's code. Do not infer failure for every checker. |
| [CHMY’s full simulation](https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/#page=23), [adaptive splicing](https://doi.org/10.5281/zenodo.25208675) and [simultaneous splicing](https://doi.org/10.5281/zenodo.25138444) | Compare exponent gains as the threshold shrinks. Both December approaches already report lower bounds below the square-root threshold under specified acceptance conventions. |
| [The four failed extensions](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md) | Require a deterministic step the guessed-circuit verifier can evade. Also test the [linear sweep](information-transport/BASELINE.md), delayed output and lack of reset requirements. |

### A shared question about finding counterexamples

A claim that a computation must fail does not specify how to find a failure. [Student–teacher constructive separations](https://eccc.weizmann.ac.il/report/2025/045/revision/1/download/) relate a restricted form of finding counterexamples against one-tape machines to circuit lower bounds. The palindrome application has its own machine, time and interaction hypotheses. [Constructive separations from gate elimination](https://arxiv.org/abs/2604.23958) give positive precedents for extracting counterexamples to undersized circuits. Compare with [the general constructivity barriers](https://doi.org/10.46298/theoretics.24.3).

If both programs eventually run, compare **one fixed alleged checker or machine**. Record whether the argument produces a counterexample or only proves existence, the allowed queries, the cost of certifying the counterexample, the length on which it works and the dependence on the description. For a negative control allow the attacked machine to delay its answer or use different counterexamples for different challenges. A transferred result needs a concrete implication and a receiving team's separate assessment. No synchronized launch or private communication is required.

## Coverage

These files are discovery indexes and short reading guides. The TSVs contain 527 program-specific records with 523 distinct URLs across the two lists. Preprints, journal versions, code, individual deposits and concept records can refer to the same work. Several records can describe one paper. Inclusion carries no verification verdict.

| Collection or operation | [Uniformity](uniformity-logic/sources.tsv) | [Transport](information-transport/sources.tsv) |
|---|---:|---:|
| Local probes | 24 | 24 |
| Distinct local IDs in papers, DOI, reading and full text respectively | 265, 1, 3, 37 | 108, 1, 0, 8 |
| OpenAlex title searches and returned rows | 20 / 291 | 20 / 191 |
| Citation seeds | 21 | 16 |
| OpenAlex backward records resolved / requested | 356 / 363 | 359 / 369 |
| OpenAlex forward records | 413 | Rate-limited |
| Supplemental Semantic Scholar forward rows, before deduplication | — | 385 |
| Successful DataCite searches / attempted and rows retrieved | 18 / 20, 308 rows | 17 / 18, 128 rows |
| Selected records after filtering and merging locators | 237 | 290 |

**Method.** The local paper, DOI, reading and full-text databases were inspected read-only. Only paper and DOI metadata supply L tags. The other two collections support discovery. The [OpenAlex works service](https://docs.openalex.org/) supplied title searches capped at 50 records per term and one-step reference and citation searches across the seed sets. The [DataCite API](https://support.datacite.org/docs/api) supplied recent title phrase searches, capped at 100 per term. The transport MCSP query reused the earlier December 27 search response after a timeout. General web searches also followed alternate names, authors and exact theorem phrases into proceedings, ECCC revisions, arXiv, author pages, GitHub, CSLib, rStation and Zenodo. Only selected papers, theorem passages and source records were examined closely.

**Coverage gaps.** Transport forward lookup on OpenAlex returned HTTP 429. Supplemental [Semantic Scholar](https://www.semanticscholar.org/product/api) citations covered ten seed records with a maximum of 100 per seed. The first hit that maximum. Two further records returned 404 and a later request was unavailable. The remaining requests were deferred. The [earlier magnification search](2026-12-27-search.md) supplied a second set of 163 candidate forward records, tagged mag, for overlap with the circuit literature. This does not replace complete transport citation coverage. Two uniformity phrases and one transport phrase timed out at DataCite. An empty title search does not imply an absence of relevant work.

**Using the indexes.** Each tab-separated line lists its discovery codes, an OpenAlex ID when available, year when available, title and locator. Search the title or a substring of the DOI. L, OA, D and S refer to the numbered lists below. The tags seed, citing and reference indicate seed membership, incoming citations and outgoing references. Direct selections are marked direct. Terms were filtered by title relevance and merged by locator, treating matching arXiv DOI and abstract identifiers as aliases. Other versions and proceedings records can remain separate. Match theorem numbers to the selected version before assigning priority. The files do not alter the shared caches.

```sh
rg -i 'halting|invariance|synchroniz' programs/uniformity-logic/sources.tsv
rg -i 'splicing|reversal|multi.?tape|cell.probe' programs/information-transport/sources.tsv
```

## Query ledger

### Uniformity, Logic and Computational Self-Reference

Each local query lists matches by collection in the order papers, DOI, reading, full text. A record can match several probes. Counts refer to retrieval before title filtering.

```text
L1 "p optimal" AND "proof system"    [10, 0, 0, 0]
L2 "optimal proof systems"    [15, 0, 0, 0]
L3 "optimal algorithms" AND ("tautologies" OR "logics")    [71, 0, 1, 8]
L4 "p halt" AND (parameterized OR halting)    [1, 0, 0, 0]
L5 "parameterized halting"    [3, 0, 0, 0]
L6 "finite consistency" AND (arithmetic OR proof)    [3, 0, 0, 0]
L7 "disjoint NP pairs"    [3, 0, 0, 2]
L8 "order invariance" AND (logic OR formula)    [26, 0, 0, 2]
L9 "order invariant" AND ("first order" OR "two variable")    [23, 0, 0, 0]
L10 "capturing" AND "ptime" AND "logic"    [20, 0, 0, 0]
L11 "choiceless polynomial time"    [15, 0, 0, 0]
L12 "two linear orders" AND satisfiability    [6, 0, 0, 0]
L13 "spectra" AND "three variables" AND "logic"    [3, 0, 0, 0]
L14 "finite satisfiability" AND ("successor" OR "two variables" OR "bounded degree")    [28, 0, 0, 0]
L15 "witnessed symmetric choice"    [3, 0, 0, 0]
L16 "feasible incompleteness"    [0, 0, 0, 0]
L17 "proof systems" AND ("speedup" OR "speed up" OR "jump operator" OR "optimality")    [93, 1, 4, 45]
L18 "pseudofinite" AND "proof complexity"    [1, 0, 0, 0]
L19 "proof complexity" AND "bounded arithmetic" AND (reflection OR "consistency statements")    [0, 0, 0, 2]
L20 "graph canonization" AND logic    [1, 0, 0, 0]
L21 "pebble games" AND symmetry    [1, 0, 0, 0]
L22 "listing" AND "p optimal"    [1, 0, 0, 0]
L23 "p bounded logic"    [0, 0, 0, 0]
L24 "finite model theory" AND "invariance"    [8, 0, 0, 0]
```

OpenAlex title search. Counts give records retrieved and the total reported by the service.

```text
OA1 p-optimal proof systems    [9 / 9]
OA2 Optimal proof systems and logics    [4 / 4]
OA3 From Almost Optimal Algorithms to Logics    [1 / 1]
OA4 parameterized halting problem    [4 / 4]
OA5 Almost optimal algorithms    [50 / 68]
OA6 Hard instances of algorithms and proof systems    [2 / 2]
OA7 Incompleteness in the finite domain    [6 / 6]
OA8 Order-Invariance of two-variable    [6 / 6]
OA9 Order-Invariant First-Order    [50 / 177]
OA10 Logic capturing PTIME    [3 / 3]
OA11 Choiceless polynomial time    [26 / 26]
OA12 Two variables and two linear orders    [3 / 3]
OA13 Witnessed symmetric choice    [5 / 5]
OA14 existence of optimal propositional proof systems    [0 / 0]
OA15 disjoint NP-pairs    [32 / 32]
OA16 Recursive jump operator    [4 / 4]
OA17 first-order spectra with    [50 / 216]
OA18 Finite satisfiability two-variable    [6 / 6]
OA19 symmetric circuits logic    [29 / 29]
OA20 finite consistency statements    [1 / 1]
```

DataCite title phrases for 2025–26. A dash indicates no usable response.

```text
D1 p-optimal proof    [0]
D2 p-optimal    [0]
D3 optimal proof system    [0]
D4 proof speedup    [—]
D5 parameterized halting    [0]
D6 finite consistency    [19]
D7 feasible incompleteness    [—]
D8 order-invariance    [15]
D9 order-invariant    [52]
D10 choiceless polynomial    [14]
D11 PTIME    [10]
D12 graph canonization    [2]
D13 isomorphism-invariant    [2]
D14 two variables and two    [1]
D15 descriptive complexity    [24]
D16 finite satisfiability    [7]
D17 bounded arithmetic    [40]
D18 symmetric circuits    [26]
D19 proof complexity    [94]
D20 disjoint NP pairs    [2]
```

Citation seeds. See the TSV for the locator associated with each OpenAlex identifier.

```text
W2117313088 Choiceless polynomial time
W2339983161 INCOMPLETENESS IN THE FINITE DOMAIN
W2138556324 The Quest for a Logic Capturing PTIME
W7166808917 Recursive Jump Operators and Optimal Proof Systems
W2335953814 Order-Invariance of Two-Variable Logic is Decidable
W2282320536 On Symmetric Circuits and Fixed-Point Logics
W2100006909 Locality of order-invariant first-order formulas
W2081065305 Disjoint NP-Pairs
W4391777538 Choiceless Polynomial Time with Witnessed Symmetric Choice
W1712906147 On p-Optimal Proof Systems and Logics for PTIME
W2103947741 A Logic for PTIME and a Parameterized Halting Problem
W2796201126 Symmetric Circuits for Rank Logic
W2041313273 Hard Instances of Algorithms and Proof Systems
W2059824826 From Almost Optimal Algorithms to Logics for Complexity Classes via Listings and a Halting Problem
W155900513 A Parameterized Halting Problem
W7252387281 A Lean-Verified Proof That CPT+WSC+Rank Is a Proper Subset of PTIME
W2926972612 Some lower bounds in parameterized AC0
W4408991661 About the Expressive Power and Complexity of Order-Invariance with Two Variables
W4402997868 A PARAMETERIZED HALTING PROBLEM, $ \Delta _0$ TRUTH AND THE MRDP THEOREM
W7127424862 The SPARSE-Relativization Framework and Applications to Optimal Proof Systems
W7222513459 Two Variables and Two-Dimensional Structures
```

### Information Transport and Machine Lower Bounds

Each local query lists matches by collection in the order papers, DOI, reading, full text. A record can match several probes. Counts refer to retrieval before title filtering.

```text
L1 "one tape" AND ("time" OR "Turing" OR "MCSP")    [23, 1, 0, 0]
L2 "work tape" AND ("time" OR "lower bound")    [7, 0, 0, 1]
L3 "MCSP" AND ("branching" OR "Turing" OR "time" OR "compression")    [15, 0, 0, 6]
L4 "crossing sequence" AND (time OR Turing)    [4, 0, 0, 0]
L5 "crossing sequences" AND (time OR Turing)    [4, 0, 0, 0]
L6 "input head" AND "lower bound"    [2, 0, 0, 0]
L7 "splicing" AND "Turing machines"    [1, 0, 0, 0]
L8 "oblivious" AND "information transfer"    [0, 0, 0, 0]
L9 "online convolution"    [5, 0, 0, 0]
L10 "online" AND "cell probe" AND "lower bound"    [9, 0, 0, 0]
L11 "external memory" AND ("permuting" OR "lower bounds") AND "sorting"    [7, 0, 0, 0]
L12 "random access" AND "multitape"    [0, 0, 0, 0]
L13 "read only" AND "time space tradeoff"    [3, 0, 0, 0]
L14 "tape reversal" AND "lower bounds"    [0, 0, 0, 0]
L15 "simulation" AND "tape" AND "Turing machines"    [30, 0, 0, 6]
L16 "branching programs" AND "MCSP"    [2, 0, 0, 0]
L17 "nonuniform" AND "one way communication" AND "streaming"    [0, 0, 0, 0]
L18 "Turing machines" AND "hardness magnification"    [0, 0, 0, 2]
L19 "online" AND ("edit distance" OR "hamming distance") AND "cell probe"    [4, 0, 0, 0]
L20 "multi pass" AND "communication" AND "streaming" AND "lower bound"    [10, 0, 0, 0]
L21 "asymmetric communication" AND "dynamic" AND "lower bound"    [0, 0, 0, 0]
L22 "one way" AND "multipass" AND "streams"    [0, 0, 0, 0]
L23 "head reversals" AND "streams"    [0, 0, 0, 0]
L24 "one tape" AND "randomized"    [2, 0, 0, 0]
```

OpenAlex title search. Counts give records retrieved and the total reported by the service.

```text
OA1 One-tape Turing Machine and branching program lower bounds    [1 / 1]
OA2 One-Tape Turing Machines    [50 / 50]
OA3 Tape complexity of Turing machines    [14 / 14]
OA4 One-tape linear-time Turing machines    [7 / 7]
OA5 Lower bounds for MCSP    [18 / 18]
OA6 resource bounded compression imply    [1 / 1]
OA7 multitape Turing machine simulation    [6 / 6]
OA8 one tape simulation    [14 / 14]
OA9 crossing sequences Turing    [1 / 1]
OA10 online convolution    [50 / 533]
OA11 cell probe lower bounds for dynamic    [6 / 6]
OA12 memory transfer time lower bounds    [0 / 0]
OA13 reversal complexity external memory    [0 / 0]
OA14 Lower Bounds for External Memory Computations    [1 / 1]
OA15 Lower bounds for streaming algorithms via    [0 / 0]
OA16 reversal bounded Turing machines    [12 / 12]
OA17 time space tradeoff branching programs    [5 / 5]
OA18 constructive separations and their consequences    [2 / 2]
OA19 oblivious RAM lower bounds    [3 / 3]
OA20 Turing machine lower bounds Kolmogorov complexity    [0 / 0]
```

DataCite title phrases for 2025–26. A dash indicates no usable response.

```text
D1 MCSP    [64]
D2 one tape    [—]
D3 one-tape    [16]
D4 one-work-tape    [3]
D5 tape Turing machine    [2]
D6 crossing sequence    [0]
D7 Turing machine lower bound    [0]
D8 minimum circuit size    [6]
D9 ordered width    [4]
D10 hardness magnification    [11]
D11 cell probe    [21]
D12 online convolution    [1]
D13 tape simulation    [0]
D14 streaming lower bound    [0]
D15 branching program lower bound    [0]
D16 information transfer lower bound    [0]
D17 reversal bounded    [0]
D18 external memory lower bound    [0]
```

Citation seeds. S codes identify the additional Semantic Scholar lookup by the seed's DOI or preprint ID. Values give records returned, a failed request or a deferred lookup.

```text
S1 [100] W2004471951 Two-Tape Simulation of Multitape Turing Machines
S2 [75] W2087008115 Computational Complexity of One-Tape Turing Machine Computations
S3 [39] W2951756435 Weak lower bounds on resource-bounded compression imply strong separations of complexity classes
S4 [22] W4390098253 Tight Cell-Probe Lower Bounds for Dynamic Succinct Dictionaries
S5 [70] W2168431435 Theory of one-tape linear-time Turing machines
S6 [36] W1994332025 Tape-reversal bounded turing machine computations
S7 [404] W2001736707 Time–Space Tradeoffs for Branching Programs
S8 [14] W2535822444 Crossing sequences and off-line turing machine computations
S9 [18] W4214816678 Constructive Separations and Their Consequences
S10 [9] W3046371957 One-Tape Turing Machine and Branching Program Lower Bounds for MCSP
S11 [2] W1561284891 Matching upper and lower bounds for simulations of several tapes on one multidimensional tape
S12 [unavailable] W7214761614 Accepting-Path Counting at the One-Tape $n\log n$ Threshold
S13 [deferred] W2964250714 Lower bounds for external memory integer sorting via network coding
S14 [deferred] W2149268219 Tight lower bounds for query processing on streaming and external memory data
S15 [deferred] W4391843021 Constructive Separations and Their Consequences
S16 [deferred] W4302358851 Tight Cell-Probe Bounds for Online Hamming Distance Computation
```

## Version checks

- The older p-Halt paper phrases the question as the absence of a short accepting run. [The later paper](https://arxiv.org/abs/2211.06121) uses existence. Keep the exact-time variant distinct. [The feasible disjunction preprint](https://arxiv.org/abs/2604.04830v3) carries hypotheses in version 3.
- Use the [STACS paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23) for its numbered public theorem, the [full revision](https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/#page=23) for the polynomial-before-threshold argument and the [journal record](https://doi.org/10.1007/s00224-022-10113-9) to compare later versions.
- The [earlier adaptive tag](https://github.com/khanukov/mcsp-adaptive-splicing/tree/v1.0.0) and [revised tag](https://github.com/khanukov/mcsp-adaptive-splicing/tree/v1.0.1) are preserved separately. The simultaneous-window [snapshot](https://github.com/cubicexpression/one-tape-mcsp-lean/tree/d180ebbdd7ab4cb47267519ec069c0de32581879) separates an elementary bound from a stronger result requiring an external rank premise. No external build or proof replay was performed.
- The guides distinguish bibliographic discovery, claims in recent preprints, and the proposed local deductions. Any priority claim still needs version-specific checking, especially where forward citation coverage is incomplete.
