# Verification and discovery record

## Reproduction

Run from this checkout with Lean 4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, built at the package path below.

```sh
ticket=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-tree-attribution
python3 -B "$ticket/checks.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/Transfer.lean"
)
```

[Transfer.lean](Transfer.lean) passed. The two `#print axioms` declarations, `AnswerRanks.factors` and `AnswerRanks.charge`, each reported `propext`, `Classical.choice` and `Quot.sound`. They cover the ordinary-rank factorization and the charge inequality for arbitrary signed matrices over a field given pointwise sum one and agreement on support. They do not verify the graph, Fourier, probability, local gain, formula or circuit arguments. Those are hand deductions. The external lifting declarations were inspected as statements and used as conditional inputs where specified.

[checks.py](checks.py) directly enumerates rows and table words, evaluates the signs by vertex and edge bitsets and computes ranks by integer elimination. It compares the full and residual ranks with the basis counts in [the profile](profile.md), including three restricted leaf rectangles. The tests cover paths on four vertices at two and three addresses, a triangle with a tip, cycles on four and five vertices and the complete graph on four vertices. The script checks defect cancellation for every edge word at the selected charge and vertex in each case. The first pair below is the unmasked and masked one-edge example. The last list tests the normalization matrix for matching sizes one through six, including every diagonal finite difference. `None` means the tip test does not apply.

```text
one-edge rank 2
one-edge rank 3
rank profile (8, 5, 3)
rank profile (27, 11, 5)
rank profile (16, 6, 4)
rank profile (16, 7, None)
rank profile (32, 17, None)
rank profile (64, 10, None)
normalized ranks [2, 4, 8, 16, 32, 64]
```

These finite controls cannot certify the asymptotic bounds or the attribution verdict.

## Search scope and versions

I compared program records, the previous signed and DAG comparisons and their linked primary sources. The [source table and derivations](sources.md) identify the hypotheses tested. Search terms included binary Index, Tseitin, sum of ranks, algebraic tilings, monochromatic partition, critical block sensitivity, deterministic lifting, small gadgets, monotone span programs, spectral norm and negation-limited formulas. I used the shared semantic and literal indexes and the offline citation graph in addition to web and public repository checks.

The discovery snapshot includes S2AG CS v2 of 10 November 2026, with CS-to-CS citation filters, citing years from 2020 and abstracts from 2018, Crossref to arXiv through July, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. Some local vectors were stale and fell back to lexical search. I used both directions of the citation query, including these examples.

```sh
python3.13 -B graph/ontology.py scholar cite doi:10.1145/3055399.3055478 --direction both --all
python3.13 -B graph/ontology.py scholar cite doi:10.1145/3188745.3188914 --direction both --all
python3.13 -B graph/ontology.py scholar cite arxiv:2001.02144 --direction both --all
python3.13 -B graph/ontology.py scholar cite doi:10.1109/FOCS46700.2020.00011 --direction both --all
python3.13 -B graph/ontology.py scholar cite doi:10.4230/LIPIcs.ITCS.2019.38 --direction both --all
python3.13 -B graph/ontology.py scholar cite arxiv:1311.2355 --direction both --all
python3.13 -B graph/ontology.py scholar cite doi:10.1145/2591796.2591838 --direction both --all
python3.13 -B graph/ontology.py scholar cite arxiv:2503.24351 --direction both --all
python3.13 -B graph/ontology.py scholar cite doi:10.1016/j.tcs.2016.11.027 --direction both --all
```

The S2AG lists for the two Pitassi–Robere papers yielded 45 and 35 citing records respectively and no outgoing reference matches. I used the bibliographies and theorem locators from the papers themselves. The journal DOI for critical block sensitivity and the conference DOI for negation-limited formulas did not resolve locally. I found the former through its arXiv and STOC records, and the latter through its journal record and the direct conference PDF. Theorem numbers in [the cap comparison](budget.md) refer to the conference paper. I have not reconciled all preprint and journal editions. Some ECCC pages were unavailable through the search service. A [related public question](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11) concerns DAGs. Its existence does not establish the state of the partition question.

For reproducibility the following SHA-256 values identify the PDF bytes read. These are version identifiers only.

| Paper | Digest |
| --- | --- |
| [Pitassi–Robere 2017](https://www.cs.toronto.edu/~toni/Papers/rp-stoc17.pdf) | `91dba6693518c9824ccf2c0bd640005d9e2ee8c1fb8e439c4bd4908625a588df` |
| [Pitassi–Robere 2018](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf) | `3154bcf4893cc38a85e743ab9b4127f6e766d77f5d44211db5b55385c6dd6e6a` |
| [de Rezende et al. v1](https://arxiv.org/pdf/2001.02144v1) | `bfd72f41898335ddba73fd3d201d9bf4ce008b725b84c34f0629dba77d0e4a22` |
| [Göös et al. 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf) | `34e9a2f346b0916936d6267c578ae7abba5d0b10cc0166ef37c2948ff8ee3e2d` |
| [Recovery draft of 15 December](https://shmcg.github.io/papers/recovery-theorems.pdf) | `409a173b47ab4d4cbbcec36deb778cb11a2a0106bee12240c63b9e94f8b9cba9` |
| [Guo–Komargodski 2015](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.850/LIPIcs.APPROX-RANDOM.2015.850.pdf) | `b22db93a191f6c478a5096737464720a46c0c099a9d71a020a31a9f4e24b8d43` |

The [public lifting repository](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/README.md#four-bit-lifting) was at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` in the remote check. This revision and the linked CSLib statements are separate from the December draft. Coverage of recent code, drafts, other mathematical formulations and subsequent versions is incomplete. Priority remains open.
