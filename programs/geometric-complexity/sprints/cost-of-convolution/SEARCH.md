# Literature search record for The Cost of Convolution

31 December 2026 · [Program](../../README.md) · [Comparison](LITERATURE.md)

This is pre-launch source work. It supplies leads and exclusions. It neither starts researchers nor independently verifies a paper. The repository comparison used `af2679771984d771acd60663567fbdd36cc5f49e`. Later returns in other runs retain their own scopes.

## What the index missed

The broad local arXiv archive contains **2604.23872v3**, *Convolution invertibility for constructible sheaves and functions*. Its local update date is 24 November. The [arXiv history](https://arxiv.org/abs/2604.23872) dates the v3 submission to 21 November. The [v3 PDF](https://arxiv.org/pdf/2604.23872v3) is dated 24 November. Some discovery results still call it *The convolution algebra of constructible sheaves*. Search the identifier as well as both titles. The local focused paper, reading, full-text, artifact and DOI collections returned no corresponding hit before this brief. The author was missing from the focused searches as well.

The distinction matters. An unsuccessful search of the active research records can conceal a paper already present in the broad archive. No priority inference follows from either search. No index was rebuilt or bulk collection modified for this comparison.

## Offline search

The [scholar views](../../../../graph/knowledge/README.md) reported 3,294,281 base arXiv rows, a 45,796-row update through 29 December that replaces changed records, 21,834,116 S2AG CS paper rows, 124,528,189 citation rows and 5,999,691 Crossref-to-arXiv rows. The S2AG CS snapshot is dated 10 November 2026 and limits citing years to 2020 onward. The Crossref snapshot is from July 2026. These are incomplete and overlapping sources.

Run each expression with DuckDB `regexp_matches(lower(title), ?)` over the attached views. Raw titles retain embedded line breaks. The counts below include irrelevant hits and duplicates. Patterns overlap.

| Test | arXiv rows | S2AG CS rows |
|---|---:|---:|
| A · convolution, complexity and virtual bodies | 20 | 10 |
| B · geometric Langlands, Satake and toric correspondences | 179 | 3 |
| C · microlocal, Radon, persistence and Euler | 31 | 18 |
| D · direct cross-domain terms | 1 | 1 |

```text
convolution.*(sheav|constructible)|constructible.*convolution|complexity.*(constructible|sheav)|quantitative sheaf|virtual polytop|virtual polyhedr|polyhedral models for k|categorification of morelli|virtual extension complexity|virtual extended formulation|two linear programs
geometric langlands|geometric satake|mirkovi.{1,8}vilonen|coherent.constructible|spherical hecke
(sheaf|constructible).*(radon|microlocal|tropical|persistence)|(radon|microlocal|tropical|persistence).*(sheaf|constructible)|euler (calculus|integration)|polytope algebra
(langlands|satake|sheav|constructible).*(circuit complexity|extension complexity|linear programming|p vs np|virtual polytop)|(circuit complexity|extension complexity|linear programming|p vs np|virtual polytop).*(langlands|satake|sheav|constructible)
```

The only D match in either collection was about design of carbon trusses. The titles alone would have missed the classical solution to the function-level factorization question. Following Monin and Smirnov's Theorem 3.1 back to Pukhlikov and Khovanskii located the original corollary on the next page. The type A weak-separation result came from B. Always inspect adjacent references.

## Forward citation audit

The following 21 identifiers were looked up separately from the title filters.

```text
2604.23872 2606.07142 1309.5905 2101.00635 1007.0053 math/0401222
2405.03599 2409.09856 2311.16979 1010.0777 2605.25023 1805.09782
1610.07737 2610.15909 2612.21167 2411.03006 2012.09652 2012.08504
2204.09020 1307.3543 2608.06180
```

All 21 matched arXiv. Eight mapped to S2AG corpus IDs. Seven of these yielded 45 incoming edges from 45 distinct corpus IDs. Eleven of 21 had Crossref links covering 41 distinct DOIs. Neither citation source had a usable seed link for Benchoufi. This does not measure that paper's actual citations. Filtering incoming titles for adjacent vocabulary surfaced, among others, [Lebovici's hybrid transforms](https://arxiv.org/abs/2111.07829) and [Maxout Polytopes](https://arxiv.org/abs/2509.21286). Check the latter's sign constraints before applying it to a signed network.

To reproduce, copy the two plain-text blocks into `patterns` and `ids` as lists of lines and whitespace-separated IDs. From the repository root use `PYTHONPATH=graph .research-cache/venv/bin/python -B` with the existing snapshots. The temporary tables are in memory.

```python
import duckdb
from knowledge import scholar, store

db = duckdb.connect(":memory:", config={"threads": 2, "temp_directory": "", "memory_limit": "1GB"})
scholar.attach(db, ["arxiv", "papers", "citations", "crossref"])
for table in ("arxiv", "papers"):
    counts = ", ".join("sum(regexp_matches(lower(title), ?)::int)" for _ in patterns)
    print(table, db.execute(f"select {counts} from {table}", patterns).fetchone())
db.execute("create temp table seed as select unnest(?) as arxiv", [ids])
print(db.sql("select count(*) from arxiv join seed using(arxiv)").fetchall())
db.execute("create temp table mapped as select cid from papers join seed using(arxiv)")
print(db.sql("select count(*) from mapped").fetchall())
print(db.sql("""select count(*), count(distinct citing), count(distinct cited)
                from citations where cited in (select cid from mapped)""").fetchall())
print(db.sql("""select count(distinct arxiv), count(distinct doi)
                from crossref join seed using(arxiv)""").fetchall())
for origin in ("papers", "reading", "fulltext", "artifacts", "doi"):
    with store.open_readonly(store.snapshot(origin)) as con:
        for key in ("2604.23872", "Benchoufi", "convolution invertibility"):
            print(origin, key, con.execute("select count(*) from terms where terms match ?",
                                           ['"' + key + '"']).fetchone()[0])
        print(con.execute("select count(*) from nodes where id glob '*2604.23872*'").fetchone()[0])
```

## Live sources and exclusions

| Search family | Follow-through |
|---|---|
| Convolution invertibility, polytope units, virtual polyhedra, Euler integration, incidence transforms | Checked Benchoufi v3, the English translation of Pukhlikov–Khovanskii, the K-theory survey theorem and Schapira's inversion hypotheses. The PL function classification predates the new preprint. |
| Geometric Langlands, geometric Satake, affine Grassmannians, MV cycles, Minkowski sums, tensor products and weak separation | Compared the domains of the functors and the direction of inclusion in the MV tensor result. Tested direct type A images against the correlation edge directions. |
| Toric coherent–constructible correspondence, normal fans, sheaf complexity, microlocal and Radon transforms | Checked the hypotheses on the fan, base field, dimension dependence and finite-direction reconstruction. Read selected statements rather than treating the availability of a functor as a resource bound. |
| Virtual extension complexity, signed circuits, categorical images, moment-polytopes and occurrence obstructions | Compared the ordinary hard example, the odd-component control, image complexity and the uniformity of optimization transfers. |
| Claimed direct links between Langlands and P versus NP | No examined source supplied a reduction preserving both the arbitrary real two-lift model and its size. Numerical phase-transition claims without a discrete input model and reduction were excluded. |

Coverage is selective. The local snapshots underrepresent pure mathematics and the newest papers. Search result dates can be crawling dates. Resolve the primary paper, version, theorem and representation before crediting a bound. A fresh run should check revisions and errata for its decisive inputs and record any remaining source gap separately from its verdict.
