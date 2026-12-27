# Verification and handback

**Candidate for clock.** The [equivalence](graphbands.md) uses the reviewed ordinary exact image. The [fixed-sentence consequence](slice.md) gives two nonadaptive queries. [Previous work](prior.md) distinguishes the language, clock and graph premises. The proposed next decision is an independent test of the ordinary reductions, particularly the unused indices and the exclusion of all sizes between sections. A failure of the exact-image premise would reopen the inspection-to-output direction. No graph separation or independent novelty verdict is claimed.

## Replay

Run from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
set -eu
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-graphbands
(
  cd lean
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$d/Timer.lean"
)
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
```

The repository Markdown regression suite is `node --test graph/test_markdown_math.cjs`. All four Markdown files use the same conventions.

## Formal coverage

[Timer.lean](Timer.lean) imports `Std.Tactic`. All six printed declarations passed with trust zero and warnings as errors.

* `separation` checks the strict integer endpoint inequality, including the bit length via the floor of the base-two logarithm plus one. The degree parameter in the file is one less than $D$. No upper bound on the compiler constant or timer degree is used.
* `sandwich` and `scan` use exact equality of the successful size set with the image of the accepted source indices. An explicit hypothesis rules out successes in the unused tail of the current section. Under those hypotheses the set of offsets giving yes has the same last member as the successful offsets whenever either last member exists. Those three printed declarations use `propext` and `Quot.sound`.
* `extrema` proves that a hit in a cell forces an extreme point into the interval given the diameter and length bounds. `lengths` proves the cut and length bounds from $`a\le N\lt 2a`$ and a positive denominator. `two_calls` proves the exact disjunction of two bounded distance tests on integers. The first and last of this group also use `Classical.choice`. The middle one uses only `propext` and `Quot.sound`.

The source encoding across lengths, syntax, shared graph evaluation, use of the reviewed graph construction, transducer implementation, uniformity and cost arguments are hand proofs. The Lean file does not formalize complexity classes or the construction of graph sentences.

## Finite checks

[checks.py](checks.py) uses exact integers, fixed samples and exhaustive small sets.

| Check | Observed |
|---|---|
| Guard before the next section | 752 boundary cases including first and last offsets. Adjacent packing reproduced the false positive in the proof. |
| Recover all indices | 533,384 sections, 2,340,944 direct scan replies and 1,553,298 prefix calls. Every result matched the least accepted word or absence. |
| Extremal fields and both cut queries against direct membership | 197,040 comparisons including 23,184 bit-length crossings and 99,024 zero radii. There were 80 truncated partitions. |
| Padded threshold starts | 524 composed queries used the exact start formula and a hostile following section. |
| Marked vertex isolated | Enumeration of all labelled simple graphs through five vertices with a degree check gave size four alone. At $N=3$ and $d=1$ the right endpoint is exactly four. |

The section tests use both timer settings $`(c,D)=(1,1),(275,7)`$ and enumerate all acceptance patterns at $`(n,d)=(1,1),(2,1),(2,2)`$. They include successes at neighboring lengths. Larger settings include sparse, dense and seeded patterns. The interval tests enumerate all subsets of $[a,4a)$ through $h=3$ and sample through $h=11$. They use two abstract sentence codes with different spectra and store fields sparsely. The padded threshold test uses the end of a whole prefix to avoid enumerating exponentially many offsets. These tests operate on size sets except for the stated small graph enumeration. They check neither the general graph compiler nor actual time bounds.
