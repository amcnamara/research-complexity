# Evidence, prior comparisons and verification limits

The [claims](result.md) are candidate deductions. The direct reduction, fixed-host bound and native implications have hand proofs. The lower bound in (18) uses additional named inputs. None of these deductions has an independent review here.

## What earlier results supply

* The [pinned degree-three reduction](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60) uses an odd path with one exit. Compare [Aoshima et al., Section 4 and Lemma 9](https://arxiv.org/pdf/2608.18617#page=7) and [the vertex replacement on p. 23](https://arxiv.org/pdf/2612.13418#page=23) for forcing problems. The split is a known device. Here two extra end ports and the protected links make all paths attach to a common graph on every selection, even for isolated old vertices.
* [Abboud and Wallheimer, ITCS 2023, Theorem 10 and pp. 14–15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.1/LIPIcs.ITCS.2023.1.pdf#page=14) preserve maximum matching up to a known offset by giving expansion vertices pendant partners. For bipartite perfect matching see [ESA 2024, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol308-esa2024/LIPIcs.ESA.2024.4/LIPIcs.ESA.2024.4.pdf#page=6) and [full version, Proposition 18](https://arxiv.org/pdf/2403.08394#page=21). These partners have degree one. Our two saturated cycles keep both shores above that degree and place all Hall obstructions of deficiency-one inputs in a central interval. We require a fixed host and pinning for all choices of the input flags.
* [The older cubic host](https://github.com/amcnamara/research-complexity/blob/5d7d0a0fa31878cc3c21bd23e9c484099730ce13/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md) gives ambient expansion, exact matching counts and an even-component guarantee with uniform wiring. At the middle weights used there, a spanning selected graph cannot even be connected. The present selected graphs are connected and have even total order throughout. We use higher weights, incur the multiplicity of (3) or four, and allow nonuniform wiring.
* [Pippenger's abstract](https://doi.org/10.1137/0206022) gives the vertex-disjoint linkage with at most $`40n`$ arcs used in (17). Compare the [selector routing use](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/panels.md). In (17) the two networks connect arbitrary unmatched endpoints through a prescribed number of bridges. [The universal construction](universal.md) instead proves its routing property directly. [Nassimi and Sahni, pp. 148–149](https://www.cise.ufl.edu/~sahni/papers/benesSetup.pdf#page=1) describe the Beneš permutation network. Compare [Alon et al., definition on p. 1](https://web.math.princeton.edu/~nalon/PDFS/ackrrsnewproc1.pdf#page=1) for universality by subgraph containment. Our measure in (21) is the number of input positions in one increasing predicate under coordinate substitutions. Line-graph reconstruction works here because (22) ensures that every disjoint pair can co-occur.
* [Monotone Circuit Complexity of Matching, v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) addresses the full function. [Rao, Theorem 1](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf#page=1) separates two conditions on **maximum matching size**. Neither of these statements by itself supplies a lower bound with two prescribed **numbers of selected flags**. For (18) we use the stronger pinned sparse premise from [the host audit](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#one-graph-per-side-length). We did not rebuild the external library. [The independent review of the real premise](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md) concerns the original graph. Extending that premise to the two-weight test is a separate deduction in [scale.md](scale.md).
* [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) and the [fixed floors test](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/profiles.md) control narrower or more structured bands. Their hypotheses and costs leave the fixed logarithmic gap in [native.md](native.md) undecided.

**Priority stays open.** The local comparison on 2026-12-26 used the program and paper indices with semantic and keyword searches on matching, minimum degree, weight gaps, nullity, positive projections, expansion, universal graphs and routing. Some vector indices were stale and used lexical search, including a later program query. I compared primary statements on the web and checked the local scholarly index in both directions with limited samples of references and citing records.

Coverage was S2AG CS v2 dated 2026-11-10 with CS-to-CS links, citing years from 2020 and abstracts from 2018, arXiv metadata through 2026-12-25, Crossref to arXiv through July 2026 and selected additions. The following are counts returned by the discovery index, before sample limits. They do not measure verification.

| Seed | Indexed S2AG citations and references |
|---|---|
| arXiv 2211.12833 and 2403.08394 | 6 and 54, then 2 and 45. The ITCS and ESA DOIs did not resolve there. |
| arXiv 2507.16105 and DOI 10.1145/3798129.3800824 | Same paper record with 7 and 37. The theorem comparison uses the preprint version above. |
| Rao on spread matchings, corpus record 290848930 | 0 and 18. A shorter title search found the record. |
| arXiv 2608.18617 | 1 and 10. No S2AG resolution for 2612.13418 or 2612.00464. |
| Pippenger, Nassimi and Sahni, sparse universal graphs DOI 10.1002/rsa.20143 | 8, 12 and 2 citing records respectively, no indexed outgoing references. |

The dated graph and web checks leave gaps for historical references, recent revisions, alternate publication identifiers and unindexed variants. The comparison concerns the stated theorems. It cannot establish that every earlier construction lacks an adaptation.

## Reproduce at the repository root

```sh
D=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core
python3 -B "$D/graphs.py"
python3 -B "$D/transfer.py"
python3 -B "$D/routing.py"
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$D/Core.lean"
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$D/Coupling.lean"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

Python 3.14.0 with assertions enabled, no third-party packages. The checks are finite consistency tests.

* [graphs.py](graphs.py) exercises both cycle constructions on seven boards through side four, including isolated vertices. It checks every assignment up to nine flags and eight assignments of the sixteen-flag board. The two constructions give 516 source cases of deficiency zero and 492, 282, 70 and 4 of deficiencies one through four. It checks 10,560 single-vertex deletions from the fixed subgraphs, 4,092 pairs of matching and equal-size vertex cover certificates, 1,476 alternating closures and 12,936 projected sets. It uses offsets zero, one and the original flag count, retaining the repeat at one flag. The test exhausts the label cuts of its chosen small permutation systems. The general cut argument is by hand.
* [transfer.py](transfer.py) checks all input boards through side three and all allowed counts of added pairs, including the redundant last count. There are 2,100 dense and 2,100 network comparisons, 171,108 translated start and span checks and 16,674 adverse group counts through width twelve. Its two tiny networks use complete layers. It also checks 1,640 cut truth values with both off-band outputs and 97,445 rotations of pairs of five-atom laws through flag count four and gain five. The mean inequality is tight 335 times. The number of missed shifts matches the maximum positive tail difference in atom counts. Each cut lower bounds the number that must miss in any pairing.
* [routing.py](routing.py) recovers 2, 24 and 40,320 permutations at widths two, four and eight by switch settings. On a fixed intermediate host at side parameter two it verifies 243 matching and cover certificates over every subhost, input and bridge count. It counts all simple cycle extensions through side nine, with 29,866 of 43,387 simple choices passing the interval condition at nine. Through side seven it also checks all row sets and 86,148 pairs of edges against co-occurrence in perfect matchings of the qualifying graphs.

## Lean scope

Lean 4.19.0, commit `6caaee842e94`, checked both files at trust zero with warnings as errors.

* [Core.lean](Core.lean) proves `allPaths` for the simultaneous port equations given the incidence lists, saturated outside contacts and a common edge selection. The path proof covers a vertex with no old edges. It also proves `counts`, the arithmetic in `cut`, the local `adverse` choice, and `sandwich` and `recover` for arbitrary monotone answers satisfying the extreme-weight implications. These last lemmas assume the indicated match and deficiency behavior at those weights.
* [Coupling.lean](Coupling.lean) proves `quantile` and `rotate` on equally numerous sorted atoms, given the shifted tail inequalities. This covers rational finite weight laws by replication. The direct quantile proof for real masses is in [native.md](native.md).
* The printed dependencies for `allPaths`, `cut`, `adverse` and `sandwich` were `propext` and `Quot.sound`. The other four printed theorems additionally use `Classical.choice`. The physical graph realizations, matching and Hall proofs, permutation and profile existence, counting asymptotics, external inputs, circuit constructions and native consequences remain mathematical arguments outside these Lean checks.
