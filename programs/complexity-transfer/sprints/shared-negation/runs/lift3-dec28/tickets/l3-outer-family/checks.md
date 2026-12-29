# Checks and comparisons

The hand proofs concern [one simultaneous family](obstruction.md), [genuine coverage](names.md), [sharp thresholds](thresholds.md), [the charged repetitions](price.md) and [one full decision](transfer.md). The central obstruction and its matching clean-event bound are independent of the correctness of the two circuit candidates. The decision pricing uses their indications of what a successful trial computes and the physical operations it performs. This work supplies no review verdict.

## Reproduction

From the repository root with the checkout's Lean toolchain and Mathlib paths, run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family
git diff --exit-code 1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2 -- "$d/../../reports"/{MiddleMasks.lean,middle_masks.py,2026-12-29-044629-masks.md}
for file in family names ranks ../../reports/middle_masks; do python3 -B "$d/$file.py"; done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  for file in Family Names Ranks ../../reports/MiddleMasks; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal. The 16 local declarations and eight [pinned conversion lemmas](../../reports/MiddleMasks.lean) passed. The outputs of `#print axioms` use subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Family.lean](Family.lean) checks the dimension argument for stacked constraints, a common nonzero normal, loss through truncation and a smaller span, rank under linear postprocessing, final positions and the count and rank arithmetic of the embedded promise.
* [Names.lean](Names.lean) proves that the selected lifts still distinguish normals through the name map. It checks persistent absence of a witness, the terminal rank cutoff, the charge in (9), insufficient auxiliary rank and the floor estimate used in (18).
* [Ranks.lean](Ranks.lean) checks the two interpolation steps in (15), the width slack in (16) and a projected zero matching an exterior mark.
* The construction with good support and ranks, simultaneous probability estimates, lifted normal weight tail, determination of which slots a scan uses, global sharing, advice, and gate and asymptotic claims remain hand arguments. In particular no formal claim about an arbitrary erroneous table follows from the linear algebra.

## Finite controls

The Python checks use small explicit binary sets for incidence identities and large integer parameters for floors. They do not construct a large circuit or extrapolate a lower bound from finite data.

| Script | Observed cases |
|---|---|
| [family.py](family.py) | Among 24,025 ordered pairs of three-dimensional row spaces in dimension five there were 155, 6,510 and 17,360 with seven, three and one common nonzero normals. There were 4,805 single-space checks, 1,085 losses, 1,085 dependent-row tests and 34,720 continuations. |
| [family.py](family.py) | Two losses in 1,715 examples with 3,430 subsequent increments. The boundary example had nine failures across 15 masks and three trials, with six masks entirely clean. Among 1,344 lifts 448 were positive and 896 negative. There were 1,536 endpoint and rounding checks. |
| [names.py](names.py) | Over all 20,160 invertible binary four-dimensional changes of coordinates, 28,224 normal cases gave 75,264 missing names over two ranks. There were 20,160 tests of global deficiency. For 4,032 changes admitting the indicated early quotient, all 64,512 single auxiliary choices failed and the designated pair of auxiliaries restored coverage. The large-integer sweep met the corresponding budgets in 105 and 123 cases. |
| [ranks.py](ranks.py) | 8,500 midpoint and 144,500 second-stage inequalities. Across 7,168 cut checks, 3,225 needed auxiliary help. The quotient by the mark had coverage throughout, yet on 161 negatives its projected mark was present. There were 735 positives. The mixing and list margin checks passed in 16,260 cases. |
| [middle_masks.py](../../reports/middle_masks.py) | 626,388 configurations, 2,838,301 possibly live guesses, 31,215 blocked cases beyond the simple nullity limit, 74,963 maps and 152 short-support estimates. The file and companion Lean source matched the report pin. |

## Prior work and scope of comparison

The rank obstruction has a direct internal antecedent. The [earlier matrix](../l3-covered-bases/matrix.md) at `fb0fae733ce53be686e7822620146b7c4942fc58` and [its terminal test](../l3-covered-bases/terminal.md) at `8afacc50c32848d7028d1e4e207f1528a80c3e32` provide a common hyperplane and a legal ambient completion. The [version pressure argument](../l3-shared-amplification/pressure.md) at `29430da2b56417c05437786e7d5366bf33cabd8d` already stacks constraints on predetermined versions and permits pooling. In particular the single-normal idea and the distinction between a failed certificate and a failed output have precedents. [The earlier tie argument](../l3-priced-ties/result.md) at `3360f8fd0728743eb8c1719fd08db7f99eb595ee` prices a different substitution on retained raw coordinates.

Here the constrained maps are the shorter outer row prefixes. A common restriction carries an arbitrary smaller interval problem and can enforce several lost dimensions simultaneously. The proof counts the restrictions and quantifies missed names, reaches all versions at smaller budgets, and also treats unlimited adaptive mixing by the inverse bandwidth. The upper calculation identifies the matching genuine-coverage scale and its failure to imply the mark test. The logarithmic improvement in the sufficient joint trial count is obtained from the published tail itself.

For external context [Forbes and Guruswami, Definition 2.4](https://arxiv.org/pdf/1411.7455#page=5) and [Proposition 6.1](https://arxiv.org/pdf/1411.7455#page=13) relate preserving ranks on all input spaces to the intersection of those spaces with kernels. The shorter requirement here is surjectivity. In the dual description one must realize the bad annihilators by masks of one fixed legal matrix even though the family is chosen afterwards. Requiring many such simultaneous realizations and keeping both signs and a full embedded problem are extra steps. [Alon, Bishnoi, Das and Neri, Theorem 2.11](https://arxiv.org/pdf/2305.15297#page=5) records the earlier linear-size existence bound for strong blocking sets including the binary case. The elementary pair-count argument here is sufficient. There is no novelty claim for the existence of those sets. Both arXiv records used for the locators are version one. The corresponding [conference](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800) and [journal](https://doi.org/10.1090/tran/9205) identifiers were also checked in discovery. No dependence on an unverified equality of edition numbering.

Search commands included

```sh
python3 -B graph/ontology.py search "hyperplane surviving every scan" --source programs --limit 4
python3 -B graph/ontology.py search "outer trial onto terminal projection rank loss" --source programs --limit 5
.research-cache/venv/bin/python -B graph/ontology.py search "simultaneous arbitrary projections rank condensers subspace designs onto prefix masks" --semantic --limit 5
python3 -B graph/ontology.py scholar find "lossless rank condensers" --limit 2 --titles
python3 -B graph/ontology.py scholar find "strong blocking sets" --limit 2 --titles
for id in arxiv:1411.7455 doi:10.4230/lipics.approx-random.2015.800 arxiv:2305.15297 doi:10.1090/tran/9205; do python3 -B graph/ontology.py scholar cite "$id" --direction both --limit 2; done
```

The program and cumulative lexical and vector results were used as leads, followed by the pinned proofs. The local literature index reported S2AG CS v2 dated 2026-11-10, CS-to-CS with citing years from 2020 and abstracts from 2018, Crossref to arXiv 2026-07, arXiv metadata through 2026-12-25 and selected updates. The arXiv keys resolved 15 and 28 citing records and zero and 44 references respectively in the S2AG slice. The queries sampled at most two per direction and source. The publication DOI keys did not resolve corresponding S2AG IDs. Crossref data were partial. Searches and primary texts online supplement this incomplete graph. Priority remains open.
