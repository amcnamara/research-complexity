# What was tested and what remains open

SYNTH · decision · [Density theorem](density.md) · [Uniform consequences](uniform.md) · [Relative barrier](oracle.md) · [Sources](prior.md)

**Disposition.** Submit for independent review. Given the published CLOCK reduction and the stated paired loss bound, a positive lower density $`\alpha`$ of successful horizons is equivalent to $`\lfloor1/\alpha\rfloor`$ advice values for each NE language. It implies $`\mathrm{FewE}=\mathrm E`$. At or below half the remaining issue is a paid uniform decision procedure for unrestricted ambiguity. One sufficient test asks a single unary NE question for the required bit. No estimate with the required accuracy has been constructed, and no lower bound for a deterministic algorithm on the actual graph problem has been proved.

## Comparison record

* Before testing I recorded the forecast that a single good horizon would give all short labels, that positive lower density would yield a bounded list, and that bad continuations agreeing at smaller lengths could survive. I had seen the earlier cut experiment, the description of the prefix question and the plan to compare neighboring bins. The question already proposed checking simultaneous recovery and bounded advice.
* The requesting supervisor received this comparison against [DECIDE's published majority implication](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md). The supervisor recorded a prior on 27 December 2026 at 18:53:45 UTC predicting $`O(1/\alpha)`$ whole tables with all costs charged and ambiguity of the vote at or below half. The proposed tests were to subtract every skipped early horizon, recover every coordinate together, charge grouping and readout, and try a tie agreeing through the preceding length. A preliminary outgoing comparison had been queued before that report arrived. The supervisor stated that only the assignment and earlier result had been seen at the time of recording the prior. The full comparison followed that record. This is an asynchronous comparison, with no claim of a blind independent review.
* At 19:00:06 UTC the supervisor retained the equivalence conditional on the published decoding bounds and requested that certification be treated as an **upper bound**. A proper subset can pass, so use the union or a maximum-cardinality passing vector. The supervisor's one-query mask refinement appears in [the uniform argument](uniform.md). The relative hierarchy and uniform low-ambiguity consequence have no independent verdict. The earlier message-alphabet test is separate.

## Reproduction

From the repository root with the project's Lean toolchain and cached math packages available, run

```sh
bash programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-density/replay.sh
```

The script checks the imported DECIDE sources against `9b415c08615df37e88165c6129bac9bae40ccdfd`, runs their paired argument and address tests, and runs both local proofs and both finite tests. It ends with the repository math preflight. `density.md`, `Tables.lean` and `samples.py` were published at [the density checkpoint](https://github.com/amcnamara/research-complexity/blob/7bab8248a75eec6fa570acd0faa061a928bbfdcc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-density/density.md).

| Evidence | Actual checks | Boundary |
|---|---|---|
| [DECIDE interval lemma](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/Pairs.lean) and [address tests](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/addresses.py) | Replayed the paired voting and head lemmas, 9,696 joint probes, 261,888 numerals, 553 layouts and 3,318 offsets | Local probe and interval arithmetic. The machine construction and exact graph compiler still require proofs outside Lean. |
| [Tables.lean](Tables.lean) | `cover` and `capacity` for a set of good voters and arbitrary whole objects. `certify` and `identify` for the union and maximum-size tests | Assumes correct votes on the designated good set. No density limit, computation or running time formalized. |
| [samples.py](samples.py) | 97,620 multiplicity vectors, 6,600 window bounds, 4,425 sequences of correct indices, 30 continuations and 11,389 paired-loss identities | Exact finite integer and rational checks. The diagonal control and the asymptotic exponent comparison are hand arguments. |
| [Signed.lean](Signed.lean) | `strictDrop`, `settle` and `avoid` for bounded-width rows, with both signs of query | Covers the finite zero restriction and the later avoidance guarantee. Does not formalize the oracle machine enumeration, multiple levels, replay or diagonal. |
| [signed.py](signed.py) | 60,640 small signed-row cases including forbidden sets and 84 extensions of two-level examples with up to four advice values tested against one more alternative | Checks finite families, forced zeros, backwards choices, visible earlier columns, transcripts and an omitted answer. These are toy rows, with no simulation of arbitrary programs. |

The two new Lean files were checked with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings treated as errors. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`, with only `propext` and `Quot.sound` for `certify` and `identify`. No oracle separation or computational complexity class equality is machine-checked here.

## Decision still required

For the real sentence, either find a uniform exponential-time way to determine the answer through the false continuations or give another argument using further structure. Simulating all nondeterministic paths can exceed the allowed budget. The oracle comparison tests the power of a relativizing inference only. Independent review should try to break simultaneous decoding under CLOCK's actual unary syntax, then check whether the common columns can be kept consistent when paths ask negative raw questions. A failure of either dependency affects only the conclusions that use it.
