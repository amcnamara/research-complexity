# Research graph

Use `lean` to find a current project declaration, `search` to discover connections and `compare` to inspect what a proposed transfer would require. The [obligation register](../../OBLIGATIONS.md) owns the status of the main claims. Only a review of the argument can change that status.

## First use

Run these commands at the repository root with Python 3.11 or later, Git history, SQLite with FTS5 and JSON support, and a Unix filesystem. The first build needs the tracked research tree and catalogue. The local board is optional.

```sh
python3 -B graph/ontology.py build local doi
python3 -B graph/ontology.py check --source local
python3 -B graph/ontology.py routes NP=RP
python3 -B graph/ontology.py brief result:SCORE "matched address" --role supervisor
python3 -B graph/ontology.py compare result:SCORE result:WINDOW
python3 -B graph/ontology.py show claim:EXTRACT --rel verified_by
```

Each line in `routes` is a separate candidate implication. Every premise on that line is required. For example, `routes P=NP` keeps the two routes relying on the external assumption `PBQP` separate from unconditional routes. The three entries for `NP=RP` are working proposals. The score in `result:SCORE` remains open. The reduction in `result:SHIFT` assumes a signal. The restricted construction in `result:WINDOW` needs a supplied layout. Inspect the source before applying any of them.

Researchers can narrow candidates before reading the underlying argument.

```sh
python3 -B graph/ontology.py brief BIAS "signed correlation" --role researcher
python3 -B graph/ontology.py search --model classical --uniformity uniform --access public --function produces
python3 -B graph/ontology.py search --status open --kind claim
python3 -B graph/ontology.py search --access supplied-layout --mentions --family 947
python3 -B graph/ontology.py lean "independent random signs"
python3 -B graph/ontology.py search "independent random signs" --kind lean --current
python3 -B graph/ontology.py show lean:lean/ExtractChecked.lean:82 --full
python3 -B graph/ontology.py show result:SHIFT --depth 2 --limit 30 --json
```

For blind review, use `search --source public` alone before freezing the independent statement. A `brief` opens its local anchor even when public sources are requested. Never send unpublished search text to an external service. The local queries above run offline. Public downloads below use explicit source identifiers, bibliographic topics or citation identifiers.

## What the records mean

* [Scopes](scopes.json) cover the 18 registered obligations. [Result cards](results.json) add 11 selected constructions, missing operations and challenges. Read the ordered `quantifiers` together with `model`, `resources`, `access`, `uniformity`, `distribution` and `output`. The `role` field distinguishes a procedure that produces a guarantee, an implication that consumes one and an obstruction. Query that field with `--function`. `--role` adjusts ranking for the operator.
* Scope filters require matching fields by default. `uniform` does not match `nonuniform` and `witness` does not match `no-witness`. The optional `--mentions` also searches automatically identified words in document excerpts. A negated or rejected premise can appear among those mentions. Unknown fields remain unknown. `compare` shows exact text differences without deciding implication.
* [Evidence links](links.jsonl) carry direction, relation, grade, source and an explanation. `verified_by` requires the reviewed declaration name and Git blob. Each of the four links states the exact proof boundary. `compares` can connect a failed attempt or a source with stronger assumptions. An import, citation, review assignment or shared family by itself establishes no proof. `show` accepts `--direction in`, `--direction out` or both, and repeatable `--rel`.
* The graph retains the [catalogue](../../CONTENTS.md), the [research tree](../research-tree.jsonl), their legacy cases and the intermediate Git revisions. It links to original blobs even after renames and deletions. Use `--kind revision`, `--kind commit`, `--kind report`, `--kind event` or `--kind reference` to include records suppressed from ordinary results. The compressed Hall control is indexed by path and provenance. Reproduction still uses its original bytes.
* The graph records all catalogue entries and their evidence. Only curated records have a reviewed or explicitly transcribed interpretation. Other material stays searchable as sources, sections, code, declarations or inferred mentions. The board and its checkpoints remain in the local cache. Board rows on another host can differ.
* Use `--json` for source IDs, ranks, normalised metadata and retrieval modes. The default search uses local FTS terms, exact phrases, catalogue labels and relation boosts around `--near`. Public lexical searches begin with all retained terms. Sparse literature searches also try the alternate queries described below. `--strict` requests this locally. `--semantic` adds reciprocal-rank fusion where compatible vectors exist. Frozen and current versions can represent the same work. Use `--current` to drop retired Git paths from local results.
* Lean statements are extracted textually. A `let` binder can truncate a preview. `show ID --full` adds up to 40 lines of original source at the pinned declaration. It reads public modules directly from the archives. File-level warnings can also occur in comments. Check applications, imports, toolchain and axioms in the receiving environment. The importer never runs code from public archives.

## Public sources and vectors

The full local cache currently uses about 15 GiB. Build selected collections independently to reduce storage and download time. The large databases, downloaded archives, vectors and local ticket data stay out of Git.

```sh
python3 -B graph/ontology.py fetch mathlib419 cslib
python3 -B graph/ontology.py build mathlib419 cslib
python3 -B graph/ontology.py search IsProbabilityMeasure --type "μ univ" --source mathlib419
python3 -B graph/ontology.py fetch libraries papers updates reading
python3 -B graph/ontology.py build papers libraries
python3 -B graph/ontology.py search "isolation lemma" --source public
python3 -B graph/ontology.py search "unique SAT" --source reading
python3 -B graph/ontology.py show arxiv:2008.00601
python3 -B graph/ontology.py check --complete --json
```

`fetch reading` also builds page search and requires `pdftotext`. All downloads use `curl` over HTTPS. `build all` rebuilds from the local source files. `check --complete` requires all public collections and the project board. On a clone without the board, `check` verifies installed collections. A rebuild uses a new temporary database per collection and swaps it in after consistency checks. Readers can continue using the preceding snapshot.

[Library pins](libraries.json) identify 14 revisions of 13 GitHub repositories including [Mathlib](https://github.com/leanprover-community/mathlib4), [CSLib](https://github.com/leanprover/cslib), [Formal Papers](https://github.com/google-deepmind/formal-papers) and [OpenAI math](https://github.com/openai/math). [Checksums](checksums.json) pin archive bytes. Both the local Lean 4.19 Mathlib revision and a newer revision are available. `--source libraries` searches them together. Identical declarations can appear in multiple releases or vendored files.

[arXiv metadata](https://www.kaggle.com/datasets/Cornell-University/arxiv) version 316 covers the bulk snapshot through December 11, 2026. We kept 15 subject categories, cross-field keyword matches and cited identifiers. [Versioned additions](updates.txt) include the December 12–18 category queries and missing citations. [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), [DataCite](https://support.datacite.org/docs/api) and publisher records supply [DOI leads](doi.jsonl) and [supplements](bibliography.jsonl). [Corrections](corrections.json) retain the three original DOI strings and link to the corresponding works. [Page search](reading.json) covers 26 selected primary texts, with possible PDF extraction errors. Other papers are searchable by metadata and, for arXiv, abstract. Read the cited version and look for later corrections before relying on a theorem. These collections overlap and leave gaps.

Optional semantic search uses a pinned [MiniLM](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) model. The installed vectors cover local candidates and DOI records. They use the first 64 tokens and are reused only when the model and text agree. A snapshot mismatch disables its vectors.

```sh
uv venv --python 3.12 .research-cache/venv
uv pip install --python .research-cache/venv/bin/python numpy==2.2.6 onnxruntime==1.22.1 tokenizers==0.21.4
python3 -B graph/ontology.py fetch model
python3 -B graph/ontology.py embed local doi
python3 -B graph/ontology.py lean "independent random signs" --semantic
python3 -B graph/ontology.py search "algorithm with advice" --semantic --source local --source doi
```

## Updating the graph

1. Keep [claims](../../OBLIGATIONS.md) and [scopes](scopes.json) aligned, including the order of quantifiers. Update the result cards or evidence links for a consequential change. Cite the exact revision, statement, first unmet premise and verification boundary. Keep negative controls, withdrawals and checks with their own status.
2. Stage the updated catalogue and research tree using the supervisor procedure. Run `build local` and `check --source local`. A newly added obligation without scope or a changed reviewed Lean blob blocks the new snapshot. Refresh installed vectors with `embed local`. Record the digest and ordered results for searches used in decisions. The local freshness check uses staged research inputs. Inspect unstaged work separately.
3. To collect another bounded set of arXiv leads, use `discover arxiv --start YYYYMMDD --end YYYYMMDD` and `build papers`. For additional project citations run `discover citations` after both the local and paper indexes exist, then `build papers` again. `discover doi` refreshes the tracked bibliographic metadata using the configured topics and DOI identifiers. Review that diff before publication and run `build doi`. Refresh the version list and archive checksums deliberately when changing pins. These commands never schedule work.
4. Run `python3 -B -m unittest discover -s graph -p 'test*.py'` and `python3 -B graph/ontology.py check --complete` on the full installation. [Coverage](coverage.json) gives the initial per-collection digests and counts. It verifies indexing, link targets and file consistency. It gives no independent verdict on mathematical correctness or novelty.

## Retrieval evidence

The [frozen questions](../../metrics/lean-search-benchmark/README.md) supplied 40 verbatim ticket questions and six Lean controls with unchanged sources. Four further questions need other sources and are excluded. The dedicated Lean and graph searches used the same 12,925 current declarations under `lean/` as eligible results. No target family or answer path was supplied with the query. The graph also uses document frequencies from the larger archive. The [ordered outputs](retrieval.json) are reproducible with `.research-cache/venv/bin/python -B graph/evaluate_ontology.py`.

| Method | Handback file in first five, out of 40 | Direct control in first five, out of 4 | Near miss surfaced, out of 2 |
| --- | ---: | ---: | ---: |
| Existing declaration search | 9 | 3 | 1 |
| MiniLM alone | 10 | 2 | 1 |
| Taxonomy | 26 | 3 | 1 |
| Taxonomy with MiniLM | 26 | 3 | 1 |
| Graph lexical | 24 | 3 | 1 |
| Graph with MiniLM | 24 | 3 | 1 |

A known file can contain only a supporting inequality. Surfacing a near miss can aid review, but accepting it would be an error. These rankings establish no gain in mathematical applicability from the graph. Prefer `lean` for current declaration lookup. Use graph comparisons to inspect premises and dependencies. The next evaluation should independently judge whether the proposed use of a theorem is valid on a new proof obligation, with a separate label for the first missing hypothesis.

## Semantic search over the arXiv snapshot

Use the optional vector environment above. The papers collection has its own
[MIT-licensed potion-base-8M model](https://huggingface.co/minishlab/potion-base-8M/tree/bf8b056651a2c21b8d2565580b8569da283cab23).
Only the pinned tokenizer and tensor data are downloaded. No queries or research notes
are sent to a model service.

~~~sh
uv pip install --python .research-cache/venv/bin/python safetensors==0.6.2
python3 -B graph/ontology.py fetch paper-model
python3 -B graph/ontology.py embed papers
python3 -B graph/ontology.py search "low degree refutation" --source papers --semantic
.research-cache/venv/bin/python -B graph/evaluate_literature.py --semantic
~~~

The encoder averages static token vectors over the title and full abstract, then
normalizes. Word order and mathematical qualifiers can be lost. Query and paper
vectors use the same encoder. MiniLM remains separate for local and DOI records.
The read-only memory map uses about 636 MiB for 646,690 papers. A changed snapshot
gets a new file. Re-run the embedding command after a rebuild. Missing paper
vectors leave search lexical. The printed modes show which indexes contributed.
Use the benchmark with --strict for the baseline. The cases were chosen with
knowledge of the answers and test retrieval of specific works, not proof validity.


## Iterative literature retrieval

Use a complete question with explicit clauses, for example
~~~sh
python3 -B graph/ontology.py search "Find a perfect matching using limited negations" --source public
python3 -B graph/ontology.py search "boundary expansion" --source papers --expand --json
~~~

For papers, DOI records and reading pages, fewer than 12 direct results (or the
requested limit if higher) triggers up to ten additional queries per collection.
The planner separates clauses around words like “using” and “under”, tries a small
reviewable vocabulary of adjacent techniques, and removes selected qualifiers.
It cannot infer arbitrary mathematical prerequisites. Use --expand to run it
even for plentiful results. Use --strict to suppress expansion and vector search.
Neither local evidence nor library searches use these automatic variants.

The JSON attempts field lists executed searches. Each extra hit records its
best alternate query and position. Repeated variants do not accumulate votes.
Review any dropped assumptions in the primary statement. An adjacent topic
can be useful even where the theorem does not apply directly.

## Reading ranked matches

Default literature searches collapse multiple pages and matching arXiv/DOI
records before applying the result limit. Grouping uses explicit identifiers,
never title similarity. The best hit represents the work. Other retrieved records
remain in the JSON related_hits array. Use --ungrouped for individual results.

Textual warnings call out contrasts in uniformity, error, distribution, construction,
prescribed directions, characteristic and randomness. They use only the title and
returned snippet. Conflicting wording can also occur in a discussion of prior work.
A single opposing signal reduces the score, while a mixed description gets a
warning without that penalty. Missing evidence stays unknown. Withdrawal notices
also lower scores and remain visible on groups. None of these heuristics certifies
a transfer. Use --strict for the original ungrouped lexical baseline.

## On-demand paper pages

Search is offline. To investigate a promising work, explicitly select one to
five arXiv records, or ask for the highest ranked papers from a local query.

~~~sh
python3 -B graph/ontology.py cache-pdf arxiv:1810.08668 arxiv:2609.05122
python3 -B graph/ontology.py cache-pdf --query "parallel sum positive operators" --limit 1
python3 -B graph/ontology.py search "Alexander Kulikov" --source fulltext --ungrouped
python3 -B graph/ontology.py show arxiv:2609.05122 --rel references
python3 -B graph/ontology.py check --source fulltext
~~~

Only the selected public IDs and versions go to arXiv. The query option
uses the same local paper ranking, with a default of two works. The CLI pins
the version in the current metadata snapshot, limits each new download to
64 MiB and uses pdftotext. Existing pages are reused. Repeating a request
after a version change replaces that work in the optional fulltext collection.
Cached results retain the versioned URL, file digest and physical page number.
The original reading list is separate. Both are included in public searches.

A page match includes a passage near matching terms. Check the linked PDF
for precise formulas. Printed arXiv and DOI identifiers create inferred
references, including possible incidental mentions. Follow their page links
in the JSON evidence field. No cited work is downloaded automatically.

## Replaying the literature probes

The 646,690-paper snapshot produced the following known-item counts in the
first ten results on December 19, 2026. Each column uses the same questions
from graph/evaluate_literature.py. Run the script in the vector environment
with --strict, with no options and with --semantic, respectively. Add --json
to inspect individual ranks, returned identifiers and timings.

| Query set | Strict lexical | Adaptive lexical | Adaptive with vectors |
| --- | ---: | ---: | ---: |
| Overall topics | 2/11 | 2/11 | 2/11 |
| Named techniques | 10/11 | 10/11 | 10/11 |
| Added qualifiers | 2/8 | 7/8 | 7/8 |

The cases share targets across rows and use terms chosen after reading the
papers. The vocabulary also reflects those investigations. These are regression
probes, with no estimate of precision on unseen questions. In the qualified set
the first five included seven targets with adaptive lexical search and six
with vectors enabled. Keep semantic retrieval optional. The weak topic scores
make it important to search the actual intermediate operations.
