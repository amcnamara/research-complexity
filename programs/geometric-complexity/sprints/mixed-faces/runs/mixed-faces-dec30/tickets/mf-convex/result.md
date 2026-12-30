# Convex completion of the mixed prices

**BRIDGE · [signed](../../../../../../OBLIGATIONS.md) · author candidate · 30 December 2026 UTC.** Starting revision `eca10d3c32ca3a7984d9534ba324827f343d90b1`. The [common experiment](../../../../SPRINT.md) retains singles, selector pairs, selector-bank products and the full mixed table. Use exact real inputs, free affine wiring of either sign, one charge per physical binary maximum, unrestricted fanout and depth. All labels and test neighborhoods must work in one deterministic graph. Put $`p=m`$ for comparisons and $`D=(p+2m)(p+2m+1)/2`$.

## Decision

The previous fast products cannot be completed cheaply by repairing just their scalar leaves. A convex majorant must agree on mixtures with a retained binary row and **arbitrary fractional other rows**. At the first conflicting pair of prices the old joint guard yields $`63/64`$ and forcing open its two-by-two count routine gives a mode worth $`131/128`$. Convex contact requires $`129/128`$. The two failures persist as the mixed perturbation decreases to zero.

| Result | Assumptions and count |
|---|---|
| [Convex contact and first obstruction](proof.md), `40389edde9e870b302bc6664d5e4ae6580e42c15` | The free sums in (2) force simultaneous shifts. Signed sums of blocks reading one scalar linear combination of the flags apiece cost at least $`pm^2`$ on a full table ball. The blocks may read the whole table and contain arbitrary signed computations. Flag coverage is required. |
| [Second obstruction](directions.md), `7c459037257682a9b92a822812cab960837a76d0` | Allow any continuous piecewise affine word preprocessing shared across queries. One table linear form per product block still costs at least $`pm^2`$ for those shifts, including cancellation among repeated directions. Equation (13) prices more general sharing by an explicit incidence count. |
| [General sufficient condition](completion.md), `ee09c991f64f04474b0bb5c754549540441347b0` | A graph of $N$ maxima answering (8) at unit table norm gives an all-price positively homogeneous convex majorant in the projection, exact near every prescribed test, for $`2N+O(D)`$ maxima. Both copies are charged. |
| [Better direct graph](shared.md), `745ae32f9b40c8e9ab45c983c036e42ef862f829` | One comparison per label and mixed entry feeds both banks. Total $`pm^2+O(D)`$, with no supplied graph. The column sums it exposes require at least $`p(m^2-1)`$ under the second obstruction on a constant norm slice. |

The direct graph uses a convex guard and produces the support of an outer polytope. It exceeds true support even at a single positive mixed price. The upper and lower orders match for the indicated product interface. **The existence of an unrestricted majorant below $`m^{5/2}/\sqrt{\log m}`$ in the little-oh sense remains open.** Neither obstruction forces an arbitrary signed scalar graph to use that interface or a small incidence count. There is no new unrestricted lower bound on evaluating $`h_P`$ or the unprojected support globally.

**Next test.** Keep the guarantee (8), allowing arbitrary outputs on each incomplete row. Try nonlinear recombination of *different* table payloads before recovering the row shifts. At full dimension, (13) requires a maximum incidence $`\omega(\sqrt{m\log m})`$ for any successful little-oh solution, in every valid accounting with zero exceptional space. Conversely an efficient solution of (8) would already meet the intermediate goal by (11). For a direct attack on a scalar graph, a different missing implication is extraction of all the shifts without copying the graph for each choice of probe. Above, only the fixed readout (2) supplies that extraction.

## Comparisons and sources

* [Earlier simultaneous products, §§2–4](../mf-bridge/proof.md), `6e6a8a286b77e31535b2cd2f9a3ada3968503b7d`, used integer flag counts whenever a joint guard was on. Their projected low-cost graph is a lower estimate. Their global change of price still pays for the full supplied graph. [Finite box, shared weighted prefixes, step 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-finite-box/cuts.md), `e5ed1e52779830593c1ee3ad8331f7b0903cd0c5`, also reads integer factors with signed maxima. Neither binary contract includes a continuous background of competing rows. Only the explicit two-by-two routine is used in the numerical counterexample. None of the bounds here requires a matrix multiplication exponent.
* [Reviewed one-block estimate](../mf-check-banks/review.md), `e88d46b42c17f94dfaf95b866ca3c144477e4e36`, and [RED's paired construction (1)](../mf-red/paired.md), `a43f110fe3779b652994747a04c86a705a589c6f`, concern ordinary inequalities for the same projected faces. The latter uses $`2pm^2+O(D)`$ inequalities. The counts here measure signed physical maxima. [Hertrich and Loho, v4 Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bounds virtual extension complexity by four times network complexity in its model. It supplies no transfer of the ordinary inequality count to this signed cost. See also the [parent comparison](../../../../../cost-of-cancellation/PRIOR-ART.md).
* [Buhmann and Pinkus, Proposition 1, p. 106](https://pinkus.net.technion.ac.il/files/2021/02/buhpinadvances.pdf#page=4) gives a polynomial ambiguity for a global identity among continuous one-variable ridge functions in pairwise nonparallel directions. [Dereich and Kassing, Lemma 3.1, especially (iii)](https://arxiv.org/pdf/2108.05643#page=5) combine effective kinks on coincident hyperplanes of shallow ReLU networks. Here the identities occur on different restricted cubes, with additional common table variables and possibly deep blocks. The hand proofs use local facet jumps, then either the tree of subspace intersections or consistency on shared directions. The topological input for nonlinear encodings is the classical [Borsuk–Ulam theorem, version (BU1a)](https://www.maths.ed.ac.uk/~v1ranick/papers/matousek1x.pdf#page=34). The affine-input case uses only a kernel vector.

**Priority open.** Program and combined semantic searches included clipping, partial matrix products, tensor rank, signed adjoints, ridge-function directions and Borsuk–Ulam bottlenecks. The academic search included ridge uniqueness, exact ReLU multiplication and continuous bottlenecks, with external primary-text checks above. Sampled references and citations under `doi:10.1006/aama.1998.0623`, `arxiv:2108.05643`, `doi:10.1016/j.neunet.2022.01.006`, `arxiv:2411.03006`, `doi:10.1137/25M180130X` and `doi:10.4064/fm-20-1-177-190`. The local S2AG CS v2 snapshot of 2026-11-10 filters both endpoints to CS, citing years from 2020 and abstracts from 2018. The arXiv 316 updates ran through 2026-12-29. Crossref-to-arXiv links were from July 2026 and OpenAlex updates partial. The older ridge, Borsuk and shallow-network journal identifiers had incomplete or missing local matches. The arXiv versions and linked scans were used for the mathematical comparisons. Searches do not settle priority.

## Reproduction and status

All four mathematical notes are author evidence. The Lean checks cover intermediate lemmas. The arguments about the full circuits, facet cancellations, topology and asymptotics are by hand. Finite tests include exact rational endpoint mixtures, hostile invalid outputs, coincident directions and exhaustive label optima for the stated grids. No independent review of these new results is claimed. The four notes specify their checks and the exact lemmas verified. Run the following from the repository root.

```sh
set -e
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-convex
for f in check majorant overlap shared; do python3 -B "$d/$f.py"; done
(cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
for f in Pricing Guards Incidence Shared; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

All thirteen declarations in the four Lean files were checked with Lean 4.19.0, trust zero and warnings fatal. Their printed dependencies are confined to `propext`, `Classical.choice` and `Quot.sound`.
