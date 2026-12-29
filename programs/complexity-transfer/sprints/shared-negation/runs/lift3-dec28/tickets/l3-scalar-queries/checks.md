# Scope of verification

**WINDOW · circuit · author checks.** The [scalar schedule](ahead.md), [sparse exchange](network.md) and [two transfers](receiver.md) are hand proofs. The results below isolate active implications, not a verdict on the full construction.

## Replay

Run from the repository root with Python 3, the repository's Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries
for f in "$d"/*.py; do python3 -B "$f"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for f in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

The 14 local results each print their axioms.

* [Strip.lean](Strip.lean) proves `takeStep`, `throughEpoch`, `fill` and `groups` on the rank interval, its extension and two aligned reads. All use `propext`, `Classical.choice` and `Quot.sound`. For an arbitrary projected subrecord, `safeAt` derives the single value from a known member and injectivity. `liveAt` gives the required flag on a complete projection. Both use no axioms.
* [Stable.lean](Stable.lean) proves `closedSet` for any monotone operator preserving a size cap, and `destinations` by summing the incoming loads. Both use `propext`, `Classical.choice` and `Quot.sound`. The size calculation `upperSize`, decoder budget `remaining` and contraction contradiction `shrink` use `propext` and `Quot.sound`. The last result assumes the two incidence inequalities on a tentative defect set.
* [Channel.lean](Channel.lean) proves `intersect`, `reattach` and `along` with `propext`, `Classical.choice` and `Quot.sound`. They verify majority intersection, the two flag guarantees after attachment, and propagation along any path of reliable majorities with changing mathematical meanings at each copy. They assume the corresponding single-channel guarantee on good edges and local completeness when required.

The formal files do not construct the projections, prove the single-edge arithmetic, formalize expander or sampler existence, or implement the entire circuit and gate count. See also the [earlier verification boundary](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/checks.md) for the underlying row operations.

## Finite controls

[prepare.py](prepare.py) adapts [the earlier prefix fixture](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/trace.py). It uses an eight-coordinate tape for a two-dimensional image, six versions, a code of length six and distance four, and intervals of two ordinary updates. All masks of weights two and three on six columns are tested with each version returning contradictory flags in turn. The six maps permute two successive tape bits and the auxiliary bit. Each map is injective on the mathematical records in the fixture. The sender returns only its symbol at the requested key. At every false guess one additional source is suppressed and another loses records on a label-dependent pattern, as if a full-row coordinate had been missing. The circuit operations use no reference span. The driver uses the span to choose the adverse deletion sites and to check the answers.

For each of direct and affine projected sums, 210 mask and fault combinations gave 162 hits and 48 misses with all intact receivers correct. There were 15,800 table checks, 114,352 group requests after caching, 1,930 preparations with nonzero phase, 1,310 high and 2,240 low rank guesses retained, 480 blocked admissions and 28,990 incomplete strips suppressed. Substituting the receiving map's key at a different sender would assert an opposite symbol 23,296 times even on true states. These are local flag discrepancies. No conclusion about every possible downstream decoder follows from a discrepancy.

[channels.py](channels.py) changes a rank-three system around a cycle of four projections and a rank-two guess around six, on an actual rank-three space. Each stage uses one common row and six independent symbol flags. It sweeps the failed channel through all positions with all four possible flag pairs, with partial fibers at the low guess and changes of the local surviving subtable. All 240 changes passed, checking 111,120 reliable channel entries, of which 39,360 were missing on false guesses. In the silent fault case requiring **all** channels to be complete before routing suppressed 948 genuine rows at true rank. The test uses exact boundary labels and direct addition. It isolates the guard and reattachment rules.

[butterfly.py](butterfly.py) checks every path through dimensions one to eight. Vertex loads are $p$ and edge loads $`p/2`$. A 16-address fixture uses three copies per internal vertex, two initial losses and one damaged edge. The closure sizes are 2, 4 and 6 before stabilization. In 64 trials testing the two values, four fault types, two flag conditions and four silence patterns, every surviving route obeyed its guarantee. A repetition decoder tests one bit in this example. The small assignment illustrates feedback, without assuming the asymptotic sampler inequalities for its constants.

[decode.py](decode.py) uses the 15 nonzero forms on four bits with the 35 parity triples $`(a,b,a+b)`$ and checks every message and every three bad positions. For each, exact data off the faults and all faulty flags absent or all present give 14,560 extreme tests. The lower extreme verifies completeness when the other positions are exact. By monotonicity the upper extreme also bounds any further silence on the reliable positions. Removing ten triples while keeping the encoder unchanged leaves five checks per variable. On the zero word with three contradictory inputs, 178 of the 455 choices still have false flags after six rounds. Among the others, 25, 228 and 24 clear in one, two and three rounds respectively. This diagnoses why the proof needs expansion of the chosen checks in addition to distance of the code.

None of the small constants is used to extrapolate the asymptotic error bound or price. The experiments do not certify the large central matrix hypotheses or implement the whole raw receiver.
