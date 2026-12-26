# Verification and source notes for the decision restriction

**Candidate, pending independent review.** [The derivation](projection.md) uses the exact Boolean function in [Kardeş v1, pp. 4, 6–7, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). The family definition, including the ceil-half threshold, suffices. The lower bound in that preprint is no premise here. I checked the November 30, 2026 posting at SHA-256 `eade554aa7c10ba926361097741c8b3b1fdf5ebd82dfa86b34ffc3be5bf6bf70` against the [document ledger](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/metrics/2026-12-25-circuits/documents.tsv). The superseded and updated tournament estimates are pinned separately in the derivation. Those reviews apply only to their own statements.

## Prior comparisons

* [Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10 and Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5) define the literal and weakened-axiom comparison. I checked the conference version at SHA-256 `a401a225e14eb2fbb7440508c5cb6f8ed44e1d1273927220ee16d5a0522e3bc1`. Theorem 32 supplies the earlier nonnegative construction. Expanding paid multipliers and evaluating on Boolean inputs permits merging after contradictory products vanish. In the new problem a cube can concern the decision itself. Even the requirement to certify an output locally can be dropped in the lower bound.
* Compare the generalized monomials in [Chattopadhyay, Dahiya and Lovett, p. 4, Question 1.7](https://arxiv.org/pdf/2507.13963#page=4), [Restriction Trees for Sparsity and Applications](https://doi.org/10.1145/3798129.3800895) and the [signed subcube preprint on symmetric functions](https://arxiv.org/abs/2608.06256). Only the exact costs enter here. I use no approximation theorem. A nonzero error could invalidate both rank and signed pairing arguments.
* Triangles detecting common indices are familiar in streaming lower bounds. Compare the three-part INDEX construction in [Braverman, Ostrovsky and Vilenchik, appendix, p. 13](https://arxiv.org/pdf/1304.1458#page=13). The graph here uses two independent arrays and a fixed matching. The quantity transferred is the minimum cost of literal sums on a single output. The tensor and reverse expansion steps already appear for different purposes in `neg-dec25/neg-share-proof`. The claims to evaluate here concern the resulting whole-cube decisions, the K3 restriction and the conversion loss. No claim of priority for the graph gadget or tensor method.
* I searched the program index, historical and semantic index, local declarations, public sources and the academic graph for ordering mass, literal sums, generalized sparsity, subcube sparsity and reductions from disjointness. The graph uses S2AG CS of 2026-11-10 with citing years from 2020, Crossref to arXiv of 2026-07 and arXiv updates through 2026-12-25. The citation queries on `2507.13963` and `2205.03577` each returned one citing article in S2AG. Coverage of the ICALP DOI and the recent Kardeş preprint is incomplete. Some local vectors and the declaration index were stale. I inspected the actual imported Lean source. Priority remains open.

## Replay

Run from the primary checkout with its sibling math checkout. Load the exact [older tensor proof](https://github.com/amcnamara/research-complexity/blob/e37e47b1ae5987745a06a2876cdfffe3218eeeed/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/Tensor.lean) into a fresh temporary directory.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share"
t=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof
scratch=$(mktemp -d)
git show e37e47b1ae5987745a06a2876cdfffe3218eeeed:"$t/Tensor.lean" > "$scratch/Tensor.lean"
python3 -B "$ev/replay.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$scratch:$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -DwarningAsError=true -j 2 --root="$scratch" -o "$scratch/Tensor.olean" "$scratch/Tensor.lean"
  lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/Projection.lean"
)
```

[Projection.lean](Projection.lean) proves `clique_iff` for any sizes of the three parts and universal set in its typed graph. A clique is an assignment of one vertex per slot with every distinct pair adjacent. Looplessness makes the assignment injective, and the proof derives the required coverage of parts. The theorem `costs` derives the two inequalities for non-disjointness from a real representation by products of unary masks on either array, via `TaggedPrice.support` and `TaggedPrice.mass`. A cube after substitution has precisely this form or is zero. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both printed theorems and the four printed imports. The numbering of input edges, flattening of arrays, identification with the complement of disjointness, application to K3, gate inequalities and asymptotics remain hand arguments.

[replay.py](replay.py) enumerates all cliques at the threshold, all directed triples and every full star for the projected graphs on $`5\le w\le11`$ as parallel truth tables. The two largest tests each use 65,536 assignments with two possible matching indices. It checks the tensor inverse and pairing through six pairs. The deliberately reconvergent 13-gate example on five pairs costs 31 terms and mass 31 after the direct sweep. The dual sweep costs 243 terms and mass 243. Its actual zero-indicator optimum is 32 for both, illustrating why a particular syntactic expansion alone would be inconclusive.
