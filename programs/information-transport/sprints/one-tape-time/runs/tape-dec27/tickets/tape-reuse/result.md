# One stored block versus unavoidable travel

**REUSE · candidate.** The alternating family and a change of just its second block have isomorphic membership matrices at every fixed-header data cut, with separate permutations allowed at each cut. Even the graph of residuals without bit labels agrees. One language takes linear time. At three blocks the other requires quadratic work-head motion on almost every legal word, including after an arbitrary allowed prefix of the specified form. This is a structural comparison on one blank work tape with a pausable one-way input and a single final bit.

| Evidence | What it establishes |
|---|---|
| [Alternation](alternation.md) · `3c54e4443c54b5f8cbe271c4323a2baa292e20eb` | All interior cuts have $`2^m`$ distinct nonempty residuals, with an identity of that order. The scan takes at most $`2n+2`$ steps on every input of actual length $`n`$. |
| [Motion](motion.md) · `597c14ed1efc2016ca3a85d33b982768adb7ea3b` | Equal records permit independent substitutions on small coordinate sets. Ordered input positions, shared symbols and snapshots suffice even when visits differ in duration. Large separated residuals force fresh motion through the answer. |
| [Matched languages](separation.md) | The second block uses a systematic code masked by a common prefix. This keeps every cut size fixed while excluding the substitutions. On the complement a guessed violation suffices in $`O(N\,\mathrm{polylog}(N+2))`$ time. |
| [Sparse ceiling](separation.md#a-sharp-test-of-the-sparse-ceiling) | For $`2^a`$ positives at length $`n`$, a strict single application of [equation (1)](motion.md) can charge less than $`a^2/\log_2(1+n/a)`$ moves on either answer. Some catalogues attain this order when $`n\ge16a`$ and $`\log_2(1+n/a)=o(a)`$. |

## Decision for the investigation

Keep the cut profile as a control. Erasing bit labels loses information even if the same unlabelled graph is used throughout. The charge here sums **disjoint sets of steps across spatial offsets on one run**. It uses one suffix through the final answer. A lower bound confined strictly before the last input symbol is defeated by copying and deferring.

The [delayed index control](../../reports/2026-12-27-054544-startup.md) at `cae9544404ea48895593123c4d1e021447d223a5` gives a useful converse failure. After fixing its stored word there are just $`m`$ positive suffixes at the indicated length. Thus [equation (2)](motion.md) gives at most a squared logarithmic threshold from one such application. Varying the stored word in the index argument can still force a linear excursion. A single global record is sufficient in the separated example and too restrictive in that comparison.

For the small-threshold target, counting a catalogue with $`a=O(S\log S)`$ yields at most $`O(S^2\log^2 S)`$ by this method, even after switching the answer value. The guessed-circuit objection also applies to the positive accepting-path argument. There is no improvement to an MCSP time bound or a class implication. Further work would need a step beyond this bound, such as charging distinct motion across compatible local records while allowing the last decision to be delayed. Merely summing the same late trip over prefix cuts fails.

## Reproduction and scope

Run the following from this directory with Python 3.12 or later, assertions enabled. The reported checks are finite.

| Command | Check |
|---|---|
| `python3 -B scan.py` | 131,071 short words, 290 cuts and 69,176 splices. |
| `python3 -B visits.py` | 47,936 records on all three-block words with $`m=8`$ across the tested widths, shifts and caps. In 368 classes at least two parts vary and the durations differ. Counts include 139,776 paused crossings and 125,184 crossings simultaneous with a mark. |
| `python3 -B pairs.py` | 985 paired cuts. Equality partitions of the live prefixes and suffixes agree. For $`b=1,2,3`$ the minimum nonzero weights are 3, 6 and 10. The 69,648 code membership checks cover every candidate through $`b=2`$ and all codewords at $`b=3`$. Layers above 16 seed bits use one fixed prefix. |
| `python3 -B ceiling.py` | All 262,938 choices of nonempty catalogue through length four and chunk size. Three exact record-size comparisons at $`a=2^{24}`$ use $`n/a`$ of 16, 512 and 65,536. |

[Visit.lean](Visit.lean) checks the substitution and uniqueness lemmas for a fixed visit record. [Build command and premises](motion.md#verification-and-attribution). The reduction from machine paths, the coding argument and time estimates are mathematical derivations. The [independent review](../tape-check/review.md) at `4c9d159eb15e4245afc8b72a2eb81cdc76071055` confirmed the historical alternating statement alone. The new comparison and sharpness estimate warrant a separate check if used.

## Source coverage

The [opening source](../../../../../../BASELINE.md) is prior local evidence. The [motion comparison](motion.md#verification-and-attribution) traces the shifted partitions, local windows, post-step symbols and snapshots to existing work and identifies what changes in the counting. The [matched construction](separation.md) uses Justesen's coding argument and compares Maass's earlier time-class result. A [communication cut](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/MCSP/CommunicationCut.html) certifies equality or wire costs under its stated partition. It does not charge tape moves.

Searches used the program and historical indexes, public semantic search, the S2AG CS snapshot of 10 November 2026, arXiv 316 with updates through 25 December and targeted external primary texts. Terms included alternating blocks, crossing sequences, one work tape, one-way input, codeword distance and rectangle splicing. The academic lookup found 12 citing records for [Maass's conference version](https://doi.org/10.1145/800057.808706) and 61 for [Justesen](https://doi.org/10.1109/TIT.1972.1054893). The [Maass journal identifier](https://doi.org/10.1090/S0002-9947-1985-0808746-4) did not resolve there. The journal scan was read separately. Historical vectors were stale and the [ordered-width deposit](https://doi.org/10.5281/zenodo.24054553) was unavailable through the attempted web lookup. No theorem from it is used. Search coverage is incomplete and priority remains open.
