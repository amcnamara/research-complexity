# Search record · 29 December 2026

[Sources and exclusions](LITERATURE.md) · [Opening state](STATE.md)

[Second pass](SECOND-LOOK.md#search-and-local-coverage) adds five search filters, another citation pass, six published metadata records and 47 full texts. The counts below describe the original pass.

## What was searched

* Read the PPAD closeout, linked review scopes and attribution records. Counted outcomes and obligations from the 252 result JSON files. Searched the program and archived ledgers, then the older `branches/` tree at `dae1677c07fd776ecf108039e296b6b70f97f5e2`. The wider search located [the odd-component comparison](../../branches/charged-cut-proofs.md). Searching just current programs would have missed it.
* Read the local scholar views in memory with `knowledge.scholar.attach`, using the arXiv archive with its local overlay, S2AG CS v2 of 10 Nov 2026 and Crossref-to-arXiv links from July 2026. The first title pass produced 136 arXiv rows and 89 S2AG rows. A second pass after the virtual formulation lead produced 17 and 16 respectively. These are raw matches including irrelevant hits and duplicate editions.
* For each batch below, map arXiv identifiers directly to S2AG paper IDs and filter the citations table by cited ID. The first batch matched 11 of 13 seeds and returned 85 edges from 69 distinct citing IDs. The second matched 8 of 10 and returned 99 edges from 69 distinct citing IDs. The two lists can overlap. Crossref yielded at least one incoming DOI for two and five seeds respectively. These searches do not see all citations, especially outside CS or before the citing-year cutoff of 2020.
* Checked publisher pages, author copies, arXiv abstracts and selected PDF statements and bibliographies, plus the separate Hexagon records. Followed V3's concurrent-work section to V4 and Barez. Checked the main theorem statements in V2–V4, the rectangle proof in C1, F1's spherical and degree qualifications and the relevant PPAD lemmas. Other rows include abstract-level comparisons. The search compared statements without independently auditing external proofs. Full-text acquisition followed separately.

## Reproducible local filters

Run each pattern separately against `lower(title)` with DuckDB `regexp_matches` in the local `arxiv` and `papers` views. The [scholar module](../../graph/knowledge/scholar.py) also exposes individual lookups. Counts refer to the local snapshot on the review date.

```text
(bounded|bounding|homologous) (chain|cycle)|homology localization|cycle localization|systolic (volume|inequalit)|minimum (homology|persistent)|minimal persistent|simplicial flat norm|mimicking networks|homology-preserving|homotopy height|quantitative (homotopy|nullhomotopy)|filling (volume|functions|area)|complexity of (computing )?(interleaving|extendability|co[b]?ordism|persistent homology|simplicial collapse|unknot|discrete morse|topological degree)|sparsification of simplicial|sparsifying simplicial|robust satisfiability|topological lower bounds|optimal morse|simplicial (collapsibility|embeddability)|sparsifying cuts|discrete morse matching|topological sparsification|minimum (weight |area )?fillings|minimum area surface

virtual extension complexity|virtual extended formulations?|virtual polytopes|minkowski summands?|decomposition polyhedra|extension complexity of (the )?correlation|topological aspects of boolean|two linear programs|tropical permanent|lower bounds (on|for) (the )?(size|depth) of (integral )?relu|homological hitting|homological (s-)?cuts|terminal cut function|bounded.treewidth complex|finding surfaces in simplicial complexes|optimal bounded chain|topology of boolean functions|neural networks and .virtual. extended
```

Forward citation seeds, one line per batch, in the same order as the counts above.

```text
2108.04563 2003.02801 2107.10339 2205.14424 1207.6246 1609.09304 2602.23154 2603.05406 1907.04889 1012.3030 1105.5104 2502.07558 2612.22821
2612.21167 2610.15909 2411.03006 2410.04907 2302.12553 1307.3543 1806.00541 2205.14424 2502.09324 2310.11367
```

## External searches and follow-up

| Vocabulary combined in live searches | What changed the design | Next unresolved comparison |
|---|---|---|
| Virtual extension complexity, two LPs, computational equivalence, ReLU matching, optimization, concurrent work | V3 and V4 supersede an entire proposed conversion project. V4 explicitly discusses the NP consequence. | Track errata and subsequent versions on both hosts. Check statements for arbitrary rational slopes separately. |
| Correlation polytope, Boolean quadric, Minkowski summand, slack, unique disjointness, common optimizer, zonotope, normal fan | C1 supplies the rectangle cost. V2 rules out an inference from ordinary cost. | This pass did not locate the exact pinned-variable control as a named theorem. Check projection, face and blocking-polyhedron terminology before claiming any novelty. |
| Piecewise linear decomposition, braid fan, discriminantal arrangements, max plus minus, monotone matching, topological Boolean invariants | C4–C8 isolate which earlier results fix a representation or identify independent input blocks. | Search for versions allowing shared inputs and unrestricted refinements. |
| Minimum bounded or bounding chain, homology localization, least area, flat norm, degree, integer flow and hitting sets | F1–F5 remove multiple proposed hardness and bounded-width questions. | Look for simultaneous boundary values under replacement and for any price paid when assembling interfaces. |
| Persistent representatives, optimal volumes, homological cut, interleaving, Morse matching, bordism, quantitative extension, realization | T1–T6 separate geometric cost from equivalence, and decision from optimization. | Check whether filtered operations preserve a common response for all marks. |
| Terminal mimicking, protrusion replacement, cut sparsification, CSP sparsifiers, Ising emulations, tensor contraction, renormalization | B1–B5 give both positive and negative controls, including the December total-degree improvement. | Compare with valued constraint expressibility, graph representability, effective boundary Hamiltonians and tropical elimination. |
| Sperner, endpoint sign, index, equilibrium uniqueness, parsimonious reductions, Brouwer degree | P1–P3 displace the broad correspondence and exclude a withdrawal. | Use only a strictly specified placement or multiplicity theorem. |

**Identity check.** Hexagon 2612.00451 and arXiv 2612.00451 refer to different works. Use [the Hexagon PDF](https://hexagonmath.org/pdf/2612.00451v1), with the host in the citation. A search engine hit with a numeric identifier alone is insufficient.

## Before extending any line

Write a short comparison in the ticket evidence. Include the closest old theorem and most recent challenger with links and dates, the direction of implication, the smallest changed quantifier or resource, a separating example or attempted specialization, and remaining gaps in the search. Search one neighboring field under its own vocabulary and check references and incoming citations. Use the [local search instructions](../../harness/README.md) where available. A newly found direct implication ends the novelty claim immediately. Import the result and redirect the same investigation to the first uncovered step. Absence from the index leaves priority open.

## Local index receipt

After the initial review, the [GLₙ comparison](GLN.md) added searches on equivariant covers, Gassmann equivalence, Brauer relations, consistency of sections, holonomy, contextuality and graph covers. This included adjacent work on synchronization and statistical mechanics. All additions are leads, including the results outside the immediate proof.

The local index has page text for the following 70 arXiv editions. Three already had page records. The other 67 were added in this pass. Each row fits one request batch after removing the version suffix and prefixing each identifier with `arxiv:`. The cache command selects the locally indexed version. Check it against this list before treating it as the same edition.

```text
2612.21167v1 2610.15909v1 2411.03006v4 1307.3543v6 2410.04907v2
2108.04563v2 2003.02801v2 2602.23154v1 2603.05406v2 2612.22821v1
2205.14424v2 2107.10339v3 1207.6246v1 1609.09304v1 2310.11367v2
2311.16389v3 2510.17737v1 2407.13428v3 2106.14116v1 1907.04889v2
1806.00541v2 2604.02480v1 2502.09324v2 2610.38281v2 2601.06947v2
2406.03183v1 1105.5104v3 2510.00159v1 1012.3030v3 1001.0338v3
1706.06086v3 2611.07880v1 1811.09165v2 1712.05103v1 2109.04529v3
1402.0858v1 1302.2370v1 2502.07558v2 1709.06188v4 1406.3065v2
1311.2369v4 1406.5955v3 1204.1084v2 2011.14490v1 2203.07566v1
2507.16105v2 1505.02993v1 2602.08502v2 2504.16206v1 2605.02896v2
1610.04888v2 2606.18540v2 2403.07200v2 1510.03387v3 quant-ph/0511069v7
quant-ph/0505185v1 2612.13114v1 2609.23879v3 1610.09051v3 1701.00656v1
1102.0264v7 1012.0065v2 2601.00025v1 1111.3620v2 2604.19682v2
2506.16250v3 1807.04203v1 1607.01124v1 1103.2047v6 math/0610205v2
```

The [reading list](../../graph/knowledge/reading.json) adds `hexagon:2612.00451v1`, `hexagon:2611.01434v1` and `doi:10.4230/lipics.itcs.2023.13`. Eleven DOI metadata records were added separately. The two page indexes were checked against their manifests for all 73 texts, with 2,116 nonempty page records in the 70 new texts. This measures searchable extraction. Fonts and mathematical notation can be misread. Use the source PDF to check formulas.

The [Lean library pin](../../graph/knowledge/libraries.json) covers 129,497 Lean files and 1,552,840 extracted declaration records at `9924a353b78b2920c20fdf585ae0e302d6206451`. These include definitions, declarations in the challenge and results in the proposed solution. The [archive digest](../../graph/knowledge/checksums.json) pins the downloaded bytes. The library reader neither runs the code nor checks theorems.

```sh
python3 -B graph/ontology.py search "cusp_forms_are_covers" --source gln --limit 3
python3 -B graph/ontology.py search "virtual extension complexity" --source fulltext --limit 3
python3 -B graph/ontology.py search "LP-difference" --source reading --limit 2
python3 -B graph/ontology.py show hexagon:2612.00451v1
```
