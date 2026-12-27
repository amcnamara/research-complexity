# A final decision can defer every read of the data log

ONLINE · [Proof obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proofs · Independent review and priority open

**Decision.** Reject the inference from a separate legal continuation for each online answer to a sum of probe costs on one completion. A single deterministic state can serve all those continuations by appending data and waiting. The obstruction persists with exponentially many distinguishable histories and requests of a common length. The positive result is a sufficient local recovery condition for charging the real scan. Exact truth-table membership has no such condition established here.

## The comparison

Use a fixed deterministic finite control, a separate pausable one-way input, and a single two-way head on a blank work tape with fixed alphabet. Count every transition, including preparation, input stalls, work after the end marker and the decision. The machine gets no reset, readable clock, advice or free lookup. The shared experiment reads a binary pattern of length $m$ oldest first, a separator and $n$ binary data symbols. Each answer is the XOR of data at lags that the pattern marks, using zero before the stream. The hard pattern marks the lags $`1,2,4,8,\ldots`$ below $m$. The lower bounds use independent fair data with $`2\le m\le n`$ powers of two. All answers are exact.

| Contract or premise | Consequence | Evidence |
|---|---|---|
| All answers due in order, with mean delay $`\bar d`$ in data positions | Expected total time $`\Omega(n(1+\log^+(m/(1+\bar d))))`$. Immediate answers cost $`\Omega(n\log m)`$ even for a known schedule. | [Deadline proof (1)](deadlines.md) |
| One final parity of all answers, $`m=n`$, same input | Linear time on every pattern. A backward sweep combines the logged data with weights generated in finite control. This works for every fixed-dimensional linear state update followed by a Boolean test. | [Decision and explicit collisions (3)](decision.md) |
| A late suffix asks for any one coordinate | With $`n=m^2`$ and query length $n$, all selections take $`O(n\log\log n)`$ including header validation. The online contract on the same words costs $`\Omega(n\log n)`$ on average. | [One-head construction (6)](selector.md) |
| Local determination after advancing off a symbol | If a positive fraction of input and index pairs determines the current answer within radius $`m^{1-\epsilon}-1`$ for fixed $`\epsilon\gt0`$, the data scan alone takes $`\Omega(n\log m)`$ in expectation. | [Adaptive radius proof (4)](radius.md) |

**First missing read.** The first nonconstant answer is $`y_1=x_0`$. The logger has no need to retain it in control or revisit it on the next arrival. In the parity example, the [length-sixteen collision](decision.md#where-the-attempted-decoder-fails) has identical data outside a left block, identical right replay and equal terminal decisions, yet different first right answers. In the selector example, every prefix has a fixed continuation that would disclose the current answer. If a smaller local view admits two answers, that particular continuation forces both runs to leave the view. The other suffixes never execute. A reduction would have to pay for all required probes, trials and restoration within one budget.

**What even perfect recovery could buy.** For [weighted interval tests](intervals.md), divide the sum of conditional output entropies by the maximum total weight on any ordered pair of donor and recipient slots. With only one final bit the sharp ceiling is $`n-1`$ even with gaps. With one bit per position and adjacent intervals it is $`n\log_2(n)/2`$ for dyadic $n$. More generally (8) gives a sharp leading coefficient for $q$ bits per position. Short gaps retain the order. Long gaps allow a quadratic raw sum even for cumulative parity in finite control. The bounds govern this entropy term with this multiplicity rule. They do not constrain the total time from above, the cost of proving a bit correct, or an argument that charges extra work per bit.

## Controls and next decision

* **Sparsity.** For the fixed public hard pattern of any length $`m\ge2`$, take only $x$ as input and decide whether all answers vanish. The unit coefficient at lag one forces $`x_0,\ldots,x_{n-2}`$ to vanish successively. The last bit is free. Exactly two words of each positive length pass. Hold one pending bit and OR it into a flag only when the next symbol appears. This gives linear time with finite control alone. An input pattern requiring validation would incur its own costs as in (6).
* **Shared state.** As in the [alternating control](../../../../../../BASELINE.md), the same contents can serve many cuts. Here the actual logged cells also support every late selection. A free trie with exponentially many states falls outside fixed finite control. In the [early circuit guess](../../../../../../LITERATURE.md), accepting paths may choose different guesses for different completions. The first deterministic step in (2) and (5) is replay of the pre-left configuration from earlier data alone. A common guess would need justification or its own charge.
* **Target.** Keep `online` open. No reduction identifies these labels with the [target decision](../../../../../../STATE.md) in its prescribed order. Even granting a bounded number of binary labels per truth-table position, the normalized short-gap argument with constant charge per bit reaches at most $`O(N\log N)`$ for length $N$. This fails to yield a positive fixed exponent gain. No threshold, circuit convention or class implication changes.
* **Suggested independent test.** Challenge (4) on a machine that stalls and makes copies. Check that the enlarged patch reconstructs every post-advance view and that each shared cell is paid at most once per consecutive pair of probes. For a stronger time result require a charged operation beyond the entropy total, or a proof exploiting extra restrictions on which probe pairs can occur. More distinguishable continuations alone do not pass the selector test.

## Sources and limits of attribution

The program comparison uses `programs/information-transport/` at [the starting revision](https://github.com/amcnamara/research-complexity/tree/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/information-transport), specifically `OBLIGATIONS.md`, `STATE.md`, `FRONTIER.md`, `LITERATURE.md` and `BASELINE.md`. The alternating example is a control only.

* The overlap method predates this test. [Paterson, Fischer and Meyer, MIT-LCS-TM-040, January 1974](https://hdl.handle.net/1721.1/148869) give a mean-time bound for online multiplication. [Reisch and Schnitger, FOCS 1982, §2, Fact 4 and Lemma 2.1(ii)](https://people.cs.uchicago.edu/~simon/TEACH/GRCOMPL/Three_applications_of_Kolmogorov-complexity.pdf#page=2) use one-dimensional tape overlap in a description of the computation. The endpoint code in (2) prices displacement relative to the current interval scale.
* For the hard pattern and decoder see [Clifford and Jalsenius, v4, Lemma 4 and the explicit vector](https://arxiv.org/pdf/1101.0768v4#page=6), the [Clifford, Jalsenius and Sach preprint, v1](https://arxiv.org/pdf/1412.6935v1) and their [2019 journal version, Problem 1.1, Theorem 1.2, §§1.2, 3 and 4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf). Word size matters. At binary alphabet and logarithmic cell width the quoted bound yields only a constant amortized lower bound. Here the geometry of the work head permits a separate tape argument with adaptive delays and local views.
* [Clifford, Jalsenius and Sach, ESA 2016, §§2–3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.31/LIPIcs.ESA.2016.31.pdf#page=5) use unequal intervals and gaps for a different output alphabet. The [short-gap comparison](intervals.md#short-gaps-and-an-external-comparison) concerns the order of their positive entropy term. [Pătraşcu and Demaine, §§5–7](https://erikdemaine.org/papers/DynamicConnectivity_SICOMP/paper.pdf#page=14) already address low output entropy with certificates and virtual queries. Those additional arguments lie outside (7)–(8).
* Search covered the shared index and academic graph for online convolution, information transfer and overlap, including semantic search. Citation checks in both directions used `arXiv:1412.6935`, `10.4086/toc.2019.v015a002`, `arXiv:1504.00834` and `10.4230/LIPIcs.ESA.2016.31`. The [academic snapshot](../../../../../../../../graph/knowledge/README.md) includes S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv links from July 2026 and arXiv 316 with updates through 25 December 2026. References and semantic coverage were incomplete. The local journal DOI lookup was unresolved and the OpenAlex refresh was rate-limited. Direct primary texts control the comparison. The tape tradeoffs, examples and weighted ceilings are derivations here. Priority remains open.

## Verification

Run from the checkout root.

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online
python3 -B "$D/checks.py"
node graph/github_math.cjs "$D"/*.md
(cd lean && "$HOME/.elan/bin/lean" -t 0 -DwarningAsError=true "../$D/Summary.lean")
(cd lean && "$HOME/.elan/bin/lean" -t 0 -DwarningAsError=true "../$D/Prefixes.lean")
```

[Finite replay](checks.py) passed 349,440 two-bit summary instances, 32,274 late selections, 59,049 walks with two input pauses and 1,430 emission schedules. It also checks header validation, the sparse control, row counts, local radii, triangular matrices, adaptive digit counts, extra neighborhoods and exact integer versions of the adjacent inequalities with causal examples. It models the ends of passes and sample walks. Verification of individual transitions remains open.

Lean 4.19.0 with trust level zero checked [the linear identity](Summary.lean) and [the adaptive prefix estimate](Prefixes.lean). Both report only `propext` and `Quot.sound`. The machines, coding argument, information inequalities, runtime and interval ceilings remain hand proofs awaiting independent review.
