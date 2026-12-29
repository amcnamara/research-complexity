# Scope and replay for the occurrence bounds

The [three-read construction](proof.md) gives an exact promise-preserving map at fixed output arity. The [two-read bound](two.md) rules out retaining source paths by subdivision at that smaller budget. It is independent of output arity. The answers here concern the `local` obligation. Neither statement gives an unrestricted time lower bound. Both are candidates pending independent review.

## Replay

From the repository root, using the pinned toolchain in `lean/lean-toolchain` and Python without assertion suppression, run

```sh
t=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-occurrence
python3 -B "$t/check.py"
python3 -B "$t/paths.py"
(cd lean && ~/.elan/bin/lean "../$t/Local.lean" && ~/.elan/bin/lean "../$t/Two.lean")
node graph/github_math.cjs "$t/proof.md" "$t/two.md" "$t/verify.md"
```

### Formal coverage

Both files use `Std` and Lean 4.19.0.

* [Local.lean](Local.lean) verifies the directed two-bit guard by finite cases with no axioms. `cyclic` and `lastSlot` give constancy from the cyclic inequalities and necessity of every final-slot flag on an active row. `level_exact` proves trace and prefix exactness for refresh against a reverse copy, given the parent bounds, seed rules and reference evaluation. These three print only `propext` and `Quot.sound`. Wiring, generation cost, the slot case analysis and their assembly into the endpoint bijection remain on paper.
* [Two.lean](Two.lean), `TwoReads.short_path`, checks the entire $`3M`$ path inequality. Instantiate the complete list with each coordinate once. `Supported` requires agreement on a row's named inputs to determine its output. `Budget` counts each input once per row naming it, sufficient even if a printed row repeats a name. The hypotheses also give a simple mutual path of length $L$ with a final vertex lacking a reciprocal successor. A source component supplies such a path by finiteness and unique predecessors. The printout lists `propext`, `Classical.choice` and `Quot.sound`. This check does not encode the counter family.
* The formal path proof uses equalities of literals in place of affine spans. Include a dummy zero column. Group columns whose histories agree up to complement. Each change in groups splits at least one group, so at most $M$ changes occur. On a step without a split, the next word respects all signed coordinate equalities of the preceding words. On the resulting set of words each map reads at most one varying bit per row. Substitution therefore preserves the equalities for the forward image and proves the backward composition is the identity. The path could never reach its sink. This proof needs no cycle decomposition.

### Finite tests

[check.py](check.py) builds the physical lists and tables for seven fixed synthetic fixtures, translates the source and evaluates both compositions using bit-parallel tests. Small full truth tables implement the designated circuit leaves here, with $`m\le3`$. The asymptotic argument uses separate bounded-arity tables and balanced comparisons as in the proof. The checker counts the raw names including uses that cancel, checks arity and the exact width formula, and compares all listed edges with a separately specified subdivision. It checks the extra loop, the encoded original vertices including an isolate, both orientations of missing edges and the first $m$ bits. Two product-copy failures are checked separately.

| Case | Steps per edge | Vertex bits | Names in both maps | Truth bits | Canonical words | Faults |
|---|---:|---:|---:|---:|---:|---:|
| One bit | 37 | 24,079 | 49,304 | 99,482 | 39 | 367 |
| Blue | 53 | 53,923 | 113,784 | 229,222 | 373 | 527 |
| Red with detached path | 53 | 53,757 | 113,288 | 228,230 | 321 | 527 |
| Opposite crossings | 53 | 53,923 | 113,784 | 229,222 | 373 | 527 |
| Mixed | 53 | 53,757 | 113,288 | 228,230 | 321 | 527 |
| Mixed with crossing | 53 | 53,757 | 113,288 | 228,230 | 321 | 527 |
| Isolate | 43 | 32,055 | 66,014 | 133,206 | 89 | 427 |

All 1,837 canonical words had the specified incidences. All 3,429 distinct noncanonical faults within these tests had neither incidence. Faults include an activity disagreement, simultaneous activity, a leaked inactive root, modified indicators, proxies, partial wires, guards and markers at positions along the first subdivided edge. This is a sample of the enlarged cube. The reciprocal-pair argument is what excludes every corrupted word.

[paths.py](paths.py) writes down the predicted carry and return sequence for each $`1\le n\le 10`$, then tests distinctness, start, final failure and both proposals on every claimed edge of the blue slice. The observed lengths in order were $`3,11,27,59,123,251,507,1019,2043,4091`$.

## What was compared

The first prediction concerned subdivision, recovery of consistent intermediate words and a possible false edge at a copy disagreement. The slot method was then compared to the primary sources in the [construction](proof.md). The two-read test arose from the cost of the rotation. It asks a stronger question than preserving colours alone.

* For [Lee's versioned manuscript](https://zenodo.org/records/25293698/files/Main.pdf) the indexed PDF had SHA-256 `7ef122a2369b6d1431ba691cb4036242613efc44c0d346d71dc3b02ab6c77e67`. The [author's repository](https://github.com/kpcpark/low-depth-tfnp) identifies the same version DOI. The archived text, including its bibliography, and [Liao, Sotiraki and Zampetakis, section 3.2](https://arxiv.org/pdf/2612.13413v1#page=11) supplied the closest constructions. The comparison concerns explicit hypotheses and wiring. Any later editions remain unchecked.
* The concurrent [labelled circuit transfer](../bit-agreement/traces.md) at `b0788d5989d3f34732c4eefdc782c913de70b683` was inspected after the three-read derivation. It shares the use of level prefixes and preserves a general circuit label. It reuses tags and allows high input occurrence. It is a comparison only.
* [Richard, v3, 4 December 2014, Corollary 6](https://arxiv.org/pdf/1302.6346v3#page=23) concerns fixed points of subnetworks of a single Hamming nonexpansive Boolean network. Our paired syntactic hypothesis permits expansion by one proposal. We count changes of both proposals along mutual paths and use equality to restrict their rows on a face. There is no dependence on the fixed-point result.
* Searches used `Exact EOL`, `Exact-EOL`, input locality, fan-out and non-expansive Boolean networks in the program, local and academic indexes, with semantic search where available and targeted external checks. The older local index warned of staleness. Academic coverage included arXiv changes through 25 December 2026, S2AG CS of 10 November 2026 and Crossref-to-arXiv of July 2026. A broad full-abstract query exhausted temporary storage. Focused full-text, metadata and title queries succeeded. References and citations were probed for arXiv 2612.13413 and its DOI, both Zenodo identifiers 25293697 and 25293698, and arXiv 1302.6346 and its journal DOI. In particular the local citation tables lack usable records for the two December sources. The ITCS proceedings version and complete incoming citations are unresolved. No priority inference follows.

The first open implication for a stricter normal form is a two-read conversion allowed to discard path length. A separate quantitative question is whether three reads permit linear vertex length at binary arity while keeping the subdivision. Neither issue affects the constant-occurrence comparison.
