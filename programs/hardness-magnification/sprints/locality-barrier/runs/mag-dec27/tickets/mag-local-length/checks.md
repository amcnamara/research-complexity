# Scope, adverse tests and replay

**Candidate for the local obligation.** The [depth exponent](result.md) holds for exact separation with a free decoder and carries to [one nonuniform table at the square threshold](encoding.md). The [gate estimates](gates.md) concern the encoder. Independent review of this extension and priority are open.

## Origin of the argument

* The [parent restriction](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md) uses yes-image halving and distinct pivot blocks. The [depth review](https://github.com/amcnamara/research-complexity/blob/f880f25c9b27aa4012ee7d09216fde0cdfa8846b/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-depth/review.md) concerns smaller depths. At [one extra query](https://github.com/amcnamara/research-complexity/blob/77ac2dd81ac4472ddf7dda11f68be1e9154bd5c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-extra/result.md) the earlier count via a short prefix has a stronger leading constant, but its cost grows exponentially with surplus depth.
* The supervisor proposed maximizing $`\delta(S)-|S|/3`$ on each leaf, planting a random pair and separating first hits from paths missing that pair. **FIBER independently identified the first-hit comparison in `mag-fiber-width`**, as recorded in this assignment. The present proof needs no result from that ticket. With the proposed penalty, remaining one- and two-word images are uniform since their rank losses are integers smaller than one, and $`|S|\le3d`$. Every hit pair must then be internal. In a tree, first-hit nodes are selected before the query answer that causes a hit. The incoming probabilities agree up to each such node.
* Here the penalty increases to one, and the forest estimate absorbs the surviving loss-one differences. This improves the capacity to $`\binom{d+1}{2}`$. Comparing the **complement** of the charged cells proves the mass identity for arbitrary affine partitions. A larger penalty is useful when many cells share a row space.

A false simplification is to charge only pairs internal to the selected $S$ at penalty one. For three three-bit words, test the first-bit difference of the first two. On a mismatch stop. On agreement query their other two differences and flag equality. The early exit has $S$ empty, while all other leaves have the first two slots in $S$. Ordinary mass on the latter leaves is $`1/2`$. When the pair is planted, the probability of detecting that pair as the sole collision is $`7/8`$. The hit on the early exit matters, even though its **planted** probability is zero.

## Formal and finite evidence

All seven declarations below checked on Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Their axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

* [Cells.lean](Cells.lean) proves `LengthBound.prune` for a nonnegative set function, using the largest maximizing set. `LengthBound.uniform` proves the fiber size for any offset of a surjective difference map on cell coordinates.
* [Mass.lean](Mass.lean) proves `LengthBound.move`, `one` and `length`. Take $`Z=Q^s`$, use ordinary input counts, multiply planted counts by $Q$, and take $R$ the similarly scaled count of clean singleton collisions for a fixed pair. The hypotheses include agreement of the masses off the charged cells, capacity on every cell and coverage across outputs.
* [Isolate.lean](Isolate.lean) proves `SparseTransfer.isolate` for any nonempty family of tables with $`|Y|\lt2^{h+1}`$ and `projection` for any injection of flags into the free positions.
* The embedding, rank and graph interpretations, completion estimate, extraction of events from partitions, circuit arguments, and asymptotics are hand proofs. In particular the full length theorem is not yet formalized.

[checks.py](checks.py) uses exact finite counts with two seeded collections of examples. The small widths test mechanisms outside the theorem range.

| Test | Outcome |
|---|---|
| Every row space of rank at most three on six bits | $2110$ spaces passed the pruning and capacity checks |
| Three five-bit words, label zero forbidden, rank penalty two | $91140$ singleton checks against images of distinct lists |
| Explicit early exit and $100$ seeded adaptive trees on three three-bit words | Among $4056$ nonempty cells, $10852$ cell-pair masses changed. The charged mass agreed in every case |
| Component messages on three three-bit words | All $21147$ partitions of the nine input bits passed. For each component, the test uses the truth table of distinctness as a function of its complement after fixing the component. Any exact local message must distinguish different such tables |
| Four groups of two, three labels and four heavy cutoffs | $26244$ comparisons agreed with the direct flags |
| Binary two-by-two products | $256$ checks of both the ring identities and Boolean restriction |
| Every nonempty accepted set of four-bit strings | $65535$ families and $237333$ possible changes to the free coordinates |
| Widths through $256$ with endpoint and dyadic depths | $23296$ cases including $20793$ checks of the adaptive prefix caps |

Run from the repository root with Python 3.14 and assertions enabled.

```sh
D=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length
python3 -B "$D/checks.py"
export LEAN_PATH="$(python3 -B -c 'from pathlib import Path; print(":".join(str(p.resolve()) for p in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
for file in Cells Mass Isolate; do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -t0 -DwarningAsError=true "$D/$file.lean"
done
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

## External comparisons

* [Rado, 1942](https://doi.org/10.1093/qmath/os-13.1.83), in the vector form of [Efremenko and Itsykson, CCC 2025, Theorem 17 and section 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11), supplies the representative criterion. Their amortized closure uses a maximal coverable block set. Here a rank penalty permits bounded loss on the surviving words, and uniform counting then gives a distinct completion.
* [Besselman et al., CCC 2025, Appendix A.1, Lemma 37](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.16/LIPIcs.CCC.2025.16.pdf#page=33) treats direct sums for parity certificates on disjoint copies. All pairs in this problem live on one overlapping input. [Murray and Williams, 2017, Definition 1.1 and Theorem 1.3](https://theoryofcomputing.org/articles/v013a004/v013a004.pdf#page=4) also encounter exponent $`1/2`$. Their source is parity and they charge uniform random-access time per requested output of a reduction to MCSP. A whole-list parity costs one query here. The [parent comparison](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/verification.md#attribution) covers label reads and threshold fibers.
* Halving for minimum teaching sets is standard, as discussed by [Compton, Pabbaraju and Zhivotovskiy, 2025, introduction](https://arxiv.org/pdf/2505.03223v1#page=2) and in the [proceedings record](https://proceedings.mlr.press/v291/compton25a.html). It chooses **some** yes table, which is the freedom the projection needs. The sparse gate implementation adapts [Yuster and Zwick, 2005, section 3, Figure 1](https://theory.stanford.edu/~virgi/cs367/papers/sparsemult.pdf#page=6) to fixed wiring with rectangular incidence data. It uses the explicit seven-product identity and sorting networks, without claiming a new matrix multiplication algorithm.

The 27 December UTC search covered the published program index, history, lexical and semantic paper matches, the offline academic graph, public searches and primary texts. Search terms included element distinctness, parity queries, affine partitions, rank loss, local reductions, first hits, teaching sets and sparse matrix multiplication. The local historical graph was stale. S2AG CS v2 was dated 10 November 2026, citing years from 2020 and abstracts from 2018, arXiv changes through 25 December and Crossref to arXiv through July 2026. Incoming and outgoing S2AG counts were $`2/56`$ for arXiv `2412.06552`, $`10/20`$ for the closure paper, $`61/0`$ for Murray and Williams, $`0/6`$ for arXiv `2505.03223` and $`98/0`$ for Yuster and Zwick. Up to two per direction were sampled. The direct sums proceedings DOI did not resolve in that snapshot. Coverage of editions and subsequent work is partial.

**Next test.** Can a family of adaptive flags beat the fixed-observation depth for length $`O(m)`$ on every input? The [prefix example](result.md#why-a-direct-extension-of-the-fixed-row-count-fails) defeats the stronger single-output estimate. A sharper lower bound may need a worst-case argument across the entire family.
