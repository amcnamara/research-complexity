# Search record for E versus NE and exact balance

27 December 2026 · [Review](LITERATURE.md) · [Sprint](SPRINT.md) · [Counterexamples](CONTROL.md)

## Retrieve the evidence

Run from the repository root. Use the internal queries only after any independent review freeze. The local [search helper](search.py) uses the repository's ontology builder and search engine in a separate directory under `.research-cache` so internal claims cannot enter public-only results. Rebuild after editing. Once the notes are on origin/main, the ordinary programs build indexes the sprint and its Markdown automatically.

```sh
B=programs/uniformity-logic/sprints/exact-balance
python3 -B "$B/search.py" --build
python3 -B "$B/search.py" 'moving singleton'
python3 -B "$B/search.py" 'parameterized halting'
python3 -B graph/ontology.py search 'global and local Presburger quantification' --source fulltext --limit 2
python3 -B graph/ontology.py search 'prescribed size' --source programs --limit 4
```

[Full-text receipts](pages.tsv) identify 24 versioned arXiv documents and 756 PDF pages available through the shared local fulltext index. Each line gives the public ID, URL, page count and PDF SHA-256. Use `graph/ontology.py cache-pdf` on the IDs to populate a new local installation and compare versions. Repeated requests reuse cached documents. The extracted pages are search aids. Check mathematical notation against the PDF. No embeddings or changes to the public website are implied.

## Discovery coverage

The search combined web queries and primary papers with the following reproducible metadata passes. No publication-year floor was imposed on title searches. Each number counts rows in its own collection. Updates, overlapping databases and different editions preclude adding them to obtain a paper count.

| Collection | Rows scanned | Matched rows |
|---|---:|---:|
| Cornell arXiv title and abstract | 3,294,281 | 372 |
| Incremental arXiv records through 25 December 2026 | 39,779 | 12 |
| Semantic Scholar computer science titles | 21,834,116 | 490 |
| Available abstracts in that subset | 5,780,932 | 318 |

* [Queries](queries.txt) give a label and a regular expression after the first pipe. Join the expressions with alternation and use case-insensitive DuckDB RE2 matching on the original fields. For arXiv concatenate title, newline and abstract, treating a null concatenation as empty. Join matching Semantic Scholar abstracts to title records by corpus ID.
* For [50 seed records](seeds.tsv) collect both directions of the local citation graph. There were 748 distinct directed pairs and 775 seed incidences. Both endpoints must be present and the citing work must fall within the subset's coverage from 2020 onward. A missing edge carries little evidentiary weight.
* Query the [Crossref works API](https://api.crossref.org/works) using `query.title` for each of the [48 title searches](titles.txt), 45 results per search. The 2,160 returned records represented 1,878 distinct lowercased DOIs. Live rankings can change. These searches include older books, proceedings and journal versions absent from the preprint coverage.
* [Discovery catalogue](sources.tsv) retains the seeds and title matches to the [secondary filter](filter.txt) using case-insensitive Python regular expressions after collapsing whitespace. Deduplicate by preferred locator, choosing arXiv, then DOI, then corpus ID. The resulting 259 locators include versions and possible false positives. The source field uses a one-based Crossref query number or F for works citing a seed and B for works cited by a seed, followed by its corpus ID. This file is a screening queue. Only the linked assessments in the review state an applicability judgment.

Bulk sources are [Cornell arXiv metadata release 316](https://www.kaggle.com/datasets/Cornell-University/arxiv/versions/316), [arXiv OAI-PMH](https://info.arxiv.org/help/oa/index.html) and Kinney et al., [Semantic Scholar Academic Graph](https://arxiv.org/abs/2301.10140), via [zhongshsh’s CS v2 snapshot of 10 November 2026](https://huggingface.co/datasets/zhongshsh/s2ag-2026-11-10-cs-v2/tree/57683bfa8264e21d6f31f921295603c1a6e94347), [ODC-BY 1.0](https://opendatacommons.org/licenses/by/1-0/).

## What remains uncertain

The review prioritizes theorem comparisons for the assigned decision problem. It cannot certify priority. It may miss older proceedings, other languages, missing abstracts, notation split across markup, late December changes and papers describing an equivalent problem without these keywords. Some expressions are deliberately broad. Before investing in a candidate, PRIOR should chase its closest theorem in both directions, reconcile versions and compare the graph vocabulary, mark quantifiers, number encoding, access, output and clock. Record direct reuse, strict mismatch or an unresolved premise. Search hits are never independent verification.
