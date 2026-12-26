# Checks and provenance for implicit masks

[Main decision](result.md) · [Compilation](implicit.md) · [Lower bound](endpoints.md) · [Controls](controls.md) · [Sharp case](sharp.md) · [Guard](guard.md) · [Signed proof transfer](proofs.md)

## What was transferred?

* [TABLE history, (7)–(8)](https://github.com/amcnamara/research-complexity/blob/1d4fb8bd34925edac5514b802d5d2fcc02e56f0d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-history/merged.md) charges one explicit masked term per rectangle and gives the weight-start argument. Its raw substitution uses [Jukna and Lingas, STACS 2019, Section 2 and Lemma 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=5). Here the oracle-free circuit uses a single assignment to the surviving signs across all local tests. The guard argument can also remove the count on the interval. The [shared request construction](https://github.com/amcnamara/research-complexity/blob/80b2d1a3c5118b72ecb3f28e8094ff398ea0ec2d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/boundaries.md) supplies the unfiltered consistency tables. The added same-sign information in (14) pays for distinct repeated negatives.
* **Required comparison.** [neg-synth-isolation, comparison at 13a3d983](https://github.com/amcnamara/research-complexity/blob/13a3d983bf7e49f783ca181042e3f9eb86cbe4f7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/comparison.md#what-a-decomposition-buys) assigns each edge to one bag of a supplied labelled host. It combines degree or parity states at joins. Its hidden-path example shows that even a polynomial menu of narrow hosts can miss necessary edges, although each observed input has a narrow decomposition. Here a label is one **common sign choice**, registered at a unique owner. Both children can refer to it. We use Boolean boundary assignments, an additive chosen count, and an observed outside threshold, without searching for a decomposition from the graph. Our lower bound uses a fixed pool and varies the pairing of links, so even a union of many fixed splits on a common set must pay. This is a structural size comparison. There is no uniformity or bounded-nullity conclusion.
* [Amarilli, Capelli, Monet and Senellart, v2, Section 4, Theorem 4.2](https://arxiv.org/pdf/1811.02944v2#page=18) give single-exponential width dependence for compiling a supplied circuit decomposition to a structured deterministic DNNF. See [the journal version](https://doi.org/10.1007/s00224-019-09930-2) and [the earlier ICDT result](https://doi.org/10.4230/LIPIcs.ICDT.2018.6). Our construction only needs positive existential tests with outside wires. We prove the explicit bound including their cost and exact cardinality. We claim no new general tree-decomposition compiler.
* [Bova, Capelli, Mengel and Slivovsky, IJCAI 2016, Theorems 1 and 6](https://florent.capelli.me/publi/kc_meets_cc.pdf#page=4) give the rectangle and balanced cover facts for DNNF. See also [the project entry on balanced rectangles](https://github.com/amcnamara/research-complexity/blob/bea62671dc2f7dd7c5737c1563b2dd8221dcc080/graph/index.md) under `STD-RECT`. We use an arbitrary subset of variables, fix the splits before assigning the other inputs and group crossings by side count. [NATIVE's forest](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md) locates usable links. Neither that ticket's sparse matching premise nor the arbitrary-prefix proof of the earlier TABLE result is needed for (5).
* The external impossibility input for the wide counter is [Alon and Boppana, Combinatorica 1987, Theorem 3.16](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=16), [journal record](https://doi.org/10.1007/BF02579196). For fixed-width positive ports we use [Kardeş, preprint v1, 30 November 2026, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Its degree grows with width. The [LIMIT projection](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) and [NATIVE padding](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) are used for the growth implications.

## Compare the exact guard cutoff

[Theorem 1 of Erdős, Hajnal and Moon](https://users.renyi.hu/~p_erdos/1964-02.pdf#page=2) gives the smallest saturated graph. If one first extends a no graph to a maximal one, some of its added edges may lie in $N$. Deleting those edges again can destroy the cliques witnessing saturation. This approach does not establish sharpness of the resulting estimate. Equation (11) counts the edges immediately completing a clique **at the current graph**. The row argument draws on [Kalai's 1984 rigidity method](https://doi.org/10.1016/S0304-0208(08)72824-X), compared through [Dubin and Peled, preprint, Section 2](https://arxiv.org/pdf/2612.01128#page=5). We supply the linear algebra and rank induction needed here.

The [He–Ma–Ma–Ye preprint](https://arxiv.org/abs/2201.03983), [journal record](https://doi.org/10.1016/j.jctb.2022.11.003), and later [Wang–Yang–Zheng](https://arxiv.org/abs/2608.25831) and [Chen–He](https://arxiv.org/abs/2610.40696) concern a **minimum** number of clique-saturating edges or stability for that problem. The budget for safe extension requires an upper bound on that count. The argument here uses its maximum up to the least size of a maximal clique-free graph. The signed test (13) separates this question from merely finding some small maximal graph.

**Discovery limits.** I searched the shared programs and history indexes by treewidth, propagation, balanced rectangles, compilation and clique saturation and checked original Git evidence. Historical vectors were flagged stale. The offline academic index reports S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026 and arXiv changes through 25 December. The CS citation and abstract slices have coverage limits. I checked citation directions for the compilation preprints and corresponding proceedings or journal identifiers, the Bova et al. title record, the clique lower bound and the 2022 clique-saturation preprint and DOI. The older saturation and rigidity identifiers and several recent preprints lacked S2AG matches. I also searched public primary texts, using the named versions above. The older rigidity comparison uses the publication record and a later statement. I have not reconciled all editions or established priority. No independent review is reported.

## Reproduction and scope

Run from the checkout root with Lean 4.19.0 and the Python standard library.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit
for f in Bags Masks Crossing Average Guard Overlap
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
for f in circuits pairings saturation filters
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The following are the printed axiom dependencies, grouping declarations only when their sets coincide.

| File and declaration | Scope | Axioms |
|---|---|---|
| [Bags.lean](Bags.lean) · `glue`, `correct`, `rootCount` | Full induction for simultaneous assignments and payments under linked scopes and a permutation of owners | `propext`, `Classical.choice`, `Quot.sound` |
| [Masks.lean](Masks.lean) · `implicitUnion`, `forced` | Equality (1) and the forced block under the two count tests | `propext`, `Quot.sound` |
| [Masks.lean](Masks.lean) · `liftPorts` | Relaxation and restoration under the stated implications | `propext` |
| [Crossing.lean](Crossing.lean) · `crossing` | Agreement on crossing pairs for a valid mixed orientation | `propext` |
| [Crossing.lean](Crossing.lean) · `groupBound` | Count per group with cross-closure | `propext`, `Classical.choice`, `Quot.sound` |
| [Average.lean](Average.lean) · `average` | Finite decay bound assuming the conditional frequency at each exposure | `propext`, `Quot.sound` |
| [Guard.lean](Guard.lean) · `excess`, `completions`, `extendSound` | Edge excess given the two rank inequalities, and extension given an outside step | `propext`, `Classical.choice`, `Quot.sound` |
| [Guard.lean](Guard.lean) · `safe` | Remaining safe-edge budget | `propext`, `Quot.sound` |
| [Overlap.lean](Overlap.lean) · `intersection`, `unionCount` | Negative overlap visible in (14), distinct union cost | `propext`, `Quot.sound` |
| [Overlap.lean](Overlap.lean) · `proofWord` | Consistency and permission for a common word | None |

The DAG and graph constructions, gate counts, extraction of splits, frequency from uniform pairing, geometric rank hypotheses, fixed-width application, sharpness and asymptotics remain hand arguments.

* [circuits.py](circuits.py) packs truth tables into binary positive wires and checks decomposability on each AND and the gate cap. It compares 153,600 count bits and 25,600 outputs on 100 seeded bag trees to whole assignments, then separates three unsound rules. It checks 131,072 six-vertex input and interval combinations, including 20,545 forced-mask true rows, and 8,190 dual-rail counter words. For small sizes the outside ports use clipped clique DNFs, with no asymptotic claim for this implementation.
* [pairings.py](pairings.py) checks 55,174 pairing and split-size combinations, 20,092 equal-count crossings, 954 central graph instances, 1,801 budget checks and 724 block-lift inputs. The split-size tests use relabelling symmetry of the uniform pairing law.
* [saturation.py](saturation.py) enumerates 1,074,068 clique-free graphs below the saturation minimum for orders through six and the order-seven four-clique test. It checks 81 maxima, 65 extremizers and 196 further extremizers at native thresholds.
* [filters.py](filters.py) compares the two filters to direct proof expansion on 80,160 input, cutoff and rule choices across 501 small DAGs. Distinct counting gives 1,566 additional input and cutoff acceptances. These are finite controls.
