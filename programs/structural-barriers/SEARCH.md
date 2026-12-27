# Search record · 27 December 2026 UTC

[Theorem comparisons and decisions](LITERATURE.md) · [Query pairs and hit counts](queries.tsv) · [Citation seeds](seeds.tsv) · [Screened discovery catalogue](sources.tsv) · [Title filters](screen.txt)

**Coverage.** This is a targeted review of how costs transfer from locally valid descriptions to a single implementation and then to equivalent implementations. The emphasis is on primary statements, counterexamples and results that could dispose of a proposed investigation. It is a bounded search. Neither an empty query nor absence from this catalogue establishes priority.

## How to reproduce the discovery pass

1. Use the 52 English query pairs in `queries.tsv`. For [Crossref works](https://api.crossref.org/works) supply `query.title`, `rows=40` and `select=DOI,title,issued,container-title`. Combine pages by DOI. This pass returned 2,077 hits and 1,777 distinct DOI strings. Live rankings change. No date restriction was applied.
2. In the repository's [local search collections](../../graph/knowledge/README.md) run each matching FTS5 query against the five shards below. Keep up to 40 results per query per shard. Counts include repeated hits. Only the paper and DOI collections feed the external catalogue directly. Full text and project records supply terminology and internal overlap checks.
3. Look up the 45 matched seed **records** by identifier in the local citation snapshot. Follow one step in both directions. The seed file retains distinct versions and includes exploratory controls. The 560 incoming edges touch 499 distinct citing records and the 738 outgoing edges reach 660 distinct cited records. Twenty-one edges are counted in both directions, leaving 1,277 distinct ordered pairs. This pass does not cover every paper in the synthesis.
4. For the catalogue, collapse title whitespace, require a URL and at least 12 title characters, then apply the saved case-insensitive positive and negative title expressions. Prefer arXiv identifiers on citation records where available. Remove arXiv version suffixes, map arXiv DOI aliases to abstract links and merge on lowercased URL. Keep all discovery labels. Publication and preprint URLs may still refer to the same work.
5. Supplement search results with publisher pages, primary PDFs, theorem searches, direct references from the closest papers and searches under alternate names. The [review](LITERATURE.md) records the comparisons used to change the sprint. It includes direct leads outside the catalogue, particularly covering arrays, access order, asymmetric interaction and noisy observations.

```sql
SELECT nodes.id, nodes.title, nodes.locator
FROM terms JOIN nodes ON terms.rowid = nodes.n
WHERE terms MATCH ? ORDER BY rank LIMIT 40
```

| Collection | Hits | Distinct record IDs |
|---|---:|---:|
| papers | 389 | 368 |
| doi | 2 | 2 |
| fulltext | 120 | 115 |
| programs | 246 | 232 |
| local | 167 | 124 |

**Reading the catalogue.** The 901 entries are machine-screened discovery leads. They include false positives. Only selected primary documents and passages were examined for the synthesis. The labels `C` and `L` refer to Crossref and local query numbers. The labels `F` and `B` refer to citing and cited records of the numbered seed. The respective URL counts are 607, 130, 104 and 150, with overlaps. A blank year means the retained metadata did not supply one. The year is a discovery aid, never a priority date.

**Attribution.** Citation and seed metadata derive from Kinney et al., [Semantic Scholar Academic Graph](https://arxiv.org/abs/2301.10140), via [zhongshsh's CS v2 snapshot dated 10 November 2026](https://huggingface.co/datasets/zhongshsh/s2ag-2026-11-10-cs-v2/tree/57683bfa8264e21d6f31f921295603c1a6e94347), [ODC-BY 1.0](https://opendatacommons.org/licenses/by/1-0/). Both citation endpoints must lie in the subject subset and the citing paper must be from 2020 onward. This leaves substantial historical gaps. Direct searches and backward references are particularly important for classical results.

## Limits and next priority checks

The automated pass is capped and biased toward English titles. Filters discard some neighboring subjects and miss terminology in abstracts or proofs. The search cannot reliably detect equivalent unpublished arguments, corrections or every new version. Live OpenAlex requests were throttled, DBLP presented a challenge and a live Semantic Scholar citation request failed. The local citation pass succeeded. Supplemental Crossref reference lookups were partial. No completeness is inferred from those services.

Before investing in a specific claim, run its parameterization through these checks and preserve a link to the exact comparison.

| Research question | Alternate search vocabulary | Decisive comparison |
|---|---|---|
| Opening upper bound | compatible covers, cascade coding, prefix substitution, zero-error function computation, approximate membership | Does one short message select enough legal representatives for every later input? Is the cover on the same relation? |
| Opening converse and error | chained index, continual learning, asymmetric random access, lopsided communication | Who sees the requested coordinate, which messages persist, and is success pointwise or averaged? |
| Joint decoder | variable strength covering arrays, graph homomorphisms, incomplete machines, zero-error relay | Is the family of interactions given or chosen by optimizing one partition? |
| Reuse and timing | amortized communication, information transfer, round elimination, probe tradeoffs | Are demands correlated, must outputs be online and are both directions charged? |
| Transfer | monotone versus general computation, functional lower bounds, locality, feasible interpolation, symmetric circuits | Is the source witness recoverable from every correct implementation with the needed cost and uniformity? |

For a positive match, cite the theorem, check its proof assumptions and record whether it subsumes, contradicts or only motivates the claim. A difference in terminology earns no new ticket. If the comparison is unresolved, mark priority open and name the missing source or reduction.
