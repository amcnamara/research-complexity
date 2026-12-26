# ROOT handback · ordinary sources and a shared NOT budget

**Decision for `family`.** The two recursive blocks admit a growing saving under the fixed K3 source premise. To obtain a growing saving on the entire family it is necessary and sufficient to obtain one on native HALF-CLIQUE. This is a conditional derivation pending independent review. The family obligation remains open.

## Primary bounds

Use the fixed seed and $`\varepsilon=1`$ in Kardeş (6), exact nonuniform binary AND/OR and unary NOT, all gates charged, free wires and constants, one output. Suppose $`C(F_n)\le n^A`$ eventually for fixed $A$. The [ordinary restrictions](restrictions.md) at [8fb51528d](https://github.com/amcnamara/research-complexity/commit/8fb51528d0eb5aab1b30aa6685c7c63bd931db78) give the following results.

* Each immediate child and the graph inherit the ambient bound separately. Every $v$-vertex graph is covered at $`n=8v^2`$, costing $`(8v^2)^A`$ on $`N=\binom v2`$ native edge bits, rounded up at half the vertex count.
* A tree of local length $B$ with the original prime $m$ is also a restriction at length $`O(B^2m)`$ through a different graph root. This gives one bound $`O_A(B^{3A})`$ down to a single seed. Ignoring additional coordinates preserves minimum size. Simply shrinking the original recursive parameters would not justify the local exponent.

The [exact transfer, (2)](transfer.md#one-inversion-budget-for-the-full-root) uses $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`j=\lfloor\log_2(Q/m)\rfloor`$, $`b=m(2^j-1)`$ and $`D=\lfloor\log_2 n/\log_2 m\rfloor`$. Given a native $`H_w`$ circuit of size $S$ with $q$ NOTs and $`2^q=O(n)`$, K3 has an exact circuit with

```math
\left\lceil\log_2\left(2^q+\left\lceil\frac{2b}{D}\right\rceil-1\right)\right\rceil
\ \text{NOTs at most, and size}\quad
O\bigl(n^3+2^q(S+1)\bigr).
```

The tree charge uses the local source at smaller lengths. With only a single ambient source at $n$, add $`O(n^{A+2})`$ gates. Both trees use the same weight index. The native circuit contributes one more index from its NOT inputs. Selecting by their sum gives the stated count. Thus $`2^q=o(Q)`$ at one polynomial degree on every sufficiently large native length suffices. Restriction at $`8v^2`$ gives necessity. A new graph saving may use arbitrary redesign. The implication proved here from the ordinary source alone still gives only fixed savings on the full family. No improved lower bound or class conclusion is claimed.

**Supporting interval result.** The [middle-interval argument](middle.md) tracks all constants in the root and translates intervals using edges to independent vertices. Under the ordinary hypothesis, a growing common middle interval for either fixed target would already imply the general positive interval assertion. The arbitrary-circuit transfer works without requiring that agreement by weight. Whether an arbitrary diverging saving supplies those intervals remains open.

## Attribution and checks

* [Gülce Kardeş, arXiv v1, 30 November 2026](https://arxiv.org/abs/2612.00464v1), external preprint. Equations (1) and (6), Lemmas 3.1, 4.1 and 5.1 and Theorem 5.2 supply the target, the opposite-sibling restriction, a compatibility construction for a different seed, the layer estimate and the fixed-saving comparison. The [seed reference, Section 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) gives the polynomial-image description. We use Kardeş's explicit inequality $`2|S|\ge k`$ and need no cited monotone lower bound.
* [Kevin Fathi, Zenodo v1, 23 December 2026](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), external preprint, Lemma 7 and Proposition 11. Transcript cuts and summing ranks are prior. The ROOT calculation prices a single positive weight interval simultaneously for both recursive answers and combines it directly with the actual native transcript. The [pinned PDF ledger](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/documents.tsv) matches the SHA-256 of both main PDFs checked here.
* At [the starting revision](https://github.com/amcnamara/research-complexity/tree/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets), see [SYNTH on ORs of copies](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md) for the local-layer price under a larger ambient size. The [margin comparison](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md) and [central translation](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/central-bands.md) use ignored extensions. Those comparisons do not assume the graph root already has a saving.
* **Single-use precedent, identified by SYNTH.** [Fathi v1, Theorem 109(i), pp. 97–98](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=97) already maps increasing languages in NP by a positive projection using each input once, giving permission weight $`r_l+|x|`$. The destination is a completion predicate on permissions for a fixed family of components and gates. The projection here uses original labelled HALF-CLIQUE edges. The distinction is the target and its adjustable weight offsets. No priority claim for the single-use principle.
* **Within this sprint.** SYNTH also predicted the one-edge projection. [LIMIT at 8ae934dd6](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) gives the same anchor argument for native HC and K3, and handles scattered middle layers by positive thresholds. Credit LIMIT for that stronger layer result. Our supporting consecutive-layer calculation was derived before seeing it and uses a separate enlargement of a native graph. ROOT's primary steps are the explicit seed witness size, the conversion at every subtree length, joint intervals for the two trees and the exact combined budget (2). No independent review claim.
* **Coverage.** The scoped lexical and semantic index, December 25 arXiv metadata, November 10 S2AG snapshot and [local citing records](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/citations.tsv) have incomplete coverage. The local history index warned of staleness, so the cited files were checked directly. The ECCC mirror was unavailable. No reliance on a later edition.

**Replay from the repository root.**

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions
python3 -B "$p/check.py"
(cd lean && "$HOME/.elan/bin/lean" --version && "$HOME/.elan/bin/lean" "../$p/Bands.lean")
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

[Finite checks](check.py) cover six integer length choices, 21,828 sibling-path assignments, 190,839 translated graph starts, 92,039 enabled sets, 99,949 frozen comparisons including arbitrary tails, 4,743 rank pairs and 8,385 selector paths. The path checks treat the seed outputs abstractly. The graph tests count the fixed and adjustable edges.

[Lean 4.19.0](Bands.lean) proves the pointwise interval and rank identities, pair coverage and uniqueness, the translation arithmetic and both native margin inequalities. The axiom reports use `propext` and `Quot.sound`, with `Classical.choice` additionally for `pairCuts` and `translate`. The representation by a compatibility graph, circuit constructions, asymptotics and full conditional implication are hand arguments.

**Next test.** For a native circuit or rank proposed at $`Q=\binom w2`$, require one polynomial bound on its exact common choices and $o(Q)$ levels over every large $w$. The charge above can absorb that count. A proof confined to separate layers or fixed savings leaves the gap.
