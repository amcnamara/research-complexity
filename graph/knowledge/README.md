# Research graph

Use `lean` to find a current project declaration, `search` to discover connections and `compare` to inspect what a proposed transfer would require. Each [program](../../programs/README.md) tracks its own claims, as in the [representation register](../../programs/representation-complexity/OBLIGATIONS.md). The [original register](../../archive/ledgers/OBLIGATIONS.md) preserves the earlier class questions. Only a review of the argument can change that status.

## Research history

Start with the assigned program’s short state, strategy, frontier and proof register. For CHECK defer those files and internal search until the [review freeze](../../harness/README.md#independent-review).

The local index retains the archived [state](../../archive/ledgers/STATE.md), [strategy](../../archive/ledgers/STRATEGY.md) and [frontier](../../archive/ledgers/FRONTIER.md) as reports. It also indexes individual passages with source line numbers. These remain in ordinary search. Restrict to `--status legacy` to trace an old decision across those three files, or use `--source programs` for scoped research. An old plan, stopping rule or conjecture has no current authority. Check the linked evidence and later corrections.

```sh
python3 -B graph/ontology.py search "common tree" --source programs --kind obligation
python3 -B graph/ontology.py search "hidden partition" --source local --kind section --status legacy --limit 5
rg -n -i 'hidden partition' archive/ledgers/
```

Use `--semantic` for related terminology when vectors are available. Vectors summarize the beginning of each section. Literal search covers the original text, including short entries without separate sections. Keep one tracked copy of the history. Generated math previews and local caches are derivatives. After changes to the historical inputs, refresh with `python3 -B graph/ontology.py build local` and `python3 -B graph/ontology.py embed local` where configured.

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

For blind review, use `search --source public` alone before freezing the independent statement. `brief`, `trace` and `search --for` consult local evidence even when public sources are requested. Never send unpublished search text to an external service. The local queries above run offline. Public downloads below use explicit source identifiers, bibliographic topics or citation identifiers.

## Searching from an obligation

~~~sh
python3 -B graph/ontology.py trace NP=RP --limit 2
python3 -B graph/ontology.py trace P=NP --json
python3 -B graph/ontology.py trace result:SHIFT --limit 1
python3 -B graph/ontology.py search "matched address" --for result:SCORE
python3 -B graph/ontology.py brief EXTRACT "verified search" --kind lean
python3 -B graph/ontology.py search "non-uniform colouring" --source papers
~~~

`trace` follows `alternative_for` backwards from a goal. Each route keeps its own list of required claims. An incoming `needs_input` records a use of the input. For example, applying `EXTRACT` requires `BIAS` even after the extraction theorem has been reviewed. The JSON lists open operations and external premises separately. Comparison, evidence and review edges never discharge a dependency. `NP!=RP` has no registered route. An empty list conveys no mathematical conclusion.

With explicit search terms, `search --for` reranks retrieved matches using the receiver's linked comparisons and reviews. Without a query it also retrieves linked records. It preserves source, kind and scope filters. `brief` and `trace` separate linked counterexamples and missing hypotheses from the shortlist. The JSON includes the receiving statement ID, its ordered scope comparisons, evidence, score adjustment and recorded limitations. A reviewed implication can rank highly for the implication itself. Its required input stays open. A warning about nonuniform advice, a supplied layout, a different population or a different constant points to a check in the source. Missing information stays unknown. Label agreement alone cannot establish implication.

Word search uses a [curated spelling list](spelling.py). For example, `colour` matches `color`, `colouring` matches `coloring`, and `nonuniform` matches `non-uniform`, including the nonbreaking hyphen. The query expands to whole tokens and contiguous phrases. The existing FTS5 English stemmer still applies. Spelling expansion adds no edit distance, substring search or trigram index. `--strict` keeps the original token search and disables automated expansion. Lean `--type` fragments, source IDs and locators stay literal. Lean hits group by module, with nearby matching declarations listed below the leading declaration. Use `--ungrouped` to rank each declaration separately.

## Recording a transfer

~~~sh
python3 -B graph/ontology.py review-queue --limit 5
python3 -B graph/ontology.py search "colour" --kind candidate
python3 -B graph/ontology.py review-form lean:lean/ExtractChecked.lean:82 BIAS
python3 -B graph/ontology.py review-check
~~~

The [frozen queue](review-pairs.jsonl) contains 268 possible comparisons for 227 distinct original revisions. The importer selected one public file per side of linked, completed assignments with distinct closing owners. It prefers a revision mentioned in the reviewing question. Assignments can cover several results. Confirm the exact pair and independence before judging. `show candidate:ID --full` gives line references to inferred mentions on both sides, including possible counterexamples. Mentions can be negated. A higher reference count affects triage only. The queue can be regenerated for inspection on a host with the board and the local index.

~~~sh
PYTHONPATH=graph python3 -B -c 'from knowledge.annotations import propose, encode
for pair in propose(): print(encode(pair))'
~~~

The six initial [review records](reviews.jsonl) transcribe published project verdicts from the [review ledger](../../metrics/proof-reviews.md). Their basis is `recorded-proof-review`. Author and reviewer labels refer to the original claim and its review. The linked proof can itself be the reviewer's reconstruction. These transcriptions add no independent votes on a new application or on priority.

For a proposed use, pass the exact source and receiving obligation IDs to `review-form`. For a historical pairing, pass both `rev:` IDs to document that comparison. A specific new application to an open claim needs its own record. Have a separate reviewer check the source against the receiving statement, including the strongest counterexample. Preserve any overlap or reliance on the author's work in the pinned review.

1. Fill the emitted JSON line with distinct author and reviewer identifiers, `basis` set to `transfer` and a full Git revision, file and line range such as `REV:metrics/proof-reviews.md#L17-L23` for independent evidence. Keep the generated digests.
2. Record quantifier order, model, resources, access, uniformity, output, exact contribution and boundary. Use `direct`, `conditional`, `mismatch` or `counterexample`. State an unmet premise or failure case explicitly.
3. Run `review-check FILE.jsonl`, then check the combined file before accepting an update. Adjudicate conflicting judgments and retain their provenance. The checker validates shape, pins, distinct labels and uniqueness. The supervisor checks independence and mathematical correctness.
4. Rebuild the local index after staging the evidence. Changed endpoints require renewal or retirement of stale records. The graph binds Lean proofs to module contents, claims to the registered statement and scope, and external results to their indexed record. A required public index must be installed to import an external review.

## Blind applicability comparison

The first command below prepares the six published Lean controls for practice. Use `--cases questions.jsonl` with new questions for an actual comparison. Each line gives a `query` and `receiver`. Optional `targets` lists source IDs selected independently before retrieval, including useful results both rankings might miss. For example, a development question is `{"query":"matched public address","receiver":"result:SCORE"}`. Keep development questions out of a fresh evaluation.

~~~sh
python3 -B graph/ontology.py blind-issue > .research-cache/practice-key.json
python3 -B graph/ontology.py blind-packet .research-cache/practice-key.json > .research-cache/practice.json
python3 -B graph/ontology.py blind-issue --cases questions.jsonl --limit 5 > .research-cache/key.json
python3 -B graph/ontology.py blind-packet .research-cache/key.json > .research-cache/packet.json
python3 -B graph/ontology.py blind-score .research-cache/key.json first.json second.json
~~~

The issuer holds the private key with source fingerprints, snapshot IDs and rankings. Each reviewer receives only the shuffled packet. The pool deduplicates the two top lists per question. The baseline uses graph search without a receiver. The alternate ranking uses the receiving statement and separates scope warnings. The same `--source` and `--semantic` settings apply to both. This comparison measures ranked proposals. It does not test the original taxonomy against the ontology.

Check the packet for identifying material before distribution. Mathematical text can reveal authorship and statement extraction can truncate a binder. Reviewers set `reviewer` and `independent`, fill each token's verdict and reason, and return the JSON. Use `direct` for usable as stated, `conditional` for a remaining premise, `near_miss` for a failed transfer, `irrelevant` for unrelated work and `abstain` for recognition or insufficient context. Record the first failing assumption. The scorer accepts one or more reviews, excludes disagreements and abstentions, and reports direct precision, missed usable candidates, recall within the judged pool, errors among explicit direct endorsements and the number of errors if every judged suggestion were accepted. Review votes never update the graph automatically.

## What the records mean

* [Scopes](scopes.json) cover the 18 registered obligations. [Result cards](results.json) add 11 selected constructions, missing operations and challenges. Read the ordered `quantifiers` together with `model`, `resources`, `access`, `uniformity`, `distribution` and `output`. The `role` field distinguishes a procedure that produces a guarantee, an implication that consumes one and an obstruction. Query that field with `--function`. `--role` adjusts ranking for the operator.
* Scope filters require matching fields by default. `uniform` does not match `nonuniform` and `witness` does not match `no-witness`. The optional `--mentions` also searches automatically identified words in document excerpts. A negated or rejected premise can appear among those mentions. Unknown fields remain unknown. `compare` shows exact text differences without deciding implication.
* [Evidence links](links.jsonl) carry direction, relation, grade, source and an explanation. `verified_by` requires the reviewed declaration name and Git blob. Each of the four links states the exact proof boundary. `compares` can connect a failed attempt or a source with stronger assumptions. An import, citation, review assignment or shared family by itself establishes no proof. `show` accepts `--direction in`, `--direction out` or both, and repeatable `--rel`.
* The graph retains the [catalogue](../../catalogue/CONTENTS.md), the [research tree](../research-tree.jsonl), their legacy cases and the intermediate Git revisions. It links to original blobs even after renames and deletions. Use `--kind revision`, `--kind commit`, `--kind report`, `--kind event` or `--kind reference` to include records suppressed from ordinary results. The compressed Hall control is indexed by path and provenance. Reproduction still uses its original bytes.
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

[Library pins](libraries.json) identify 15 revisions of 14 GitHub repositories including [Mathlib](https://github.com/leanprover-community/mathlib4), [CSLib](https://github.com/leanprover/cslib), [Formal Papers](https://github.com/google-deepmind/formal-papers) and [OpenAI math](https://github.com/openai/math). [Checksums](checksums.json) pin archive bytes. Both the local Lean 4.19 Mathlib revision and a newer revision are available. `--source libraries` searches them together. Identical declarations can appear in multiple releases or vendored files.

[constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) is available as `--source gln`. Try `python3 -B graph/ontology.py search "cusp_forms_are_covers" --source gln`. The challenge statements and proposed proofs appear separately. The index reads declarations as text without running Lean. Use the linked commit and line to distinguish assumptions, definitions and proofs. The [external verification record](https://math.mit.edu/~drew/gln/) describes a separate check of the formal challenge.

[arXiv metadata](https://www.kaggle.com/datasets/Cornell-University/arxiv) version 316 covers the bulk snapshot through December 11, 2026. We kept 15 subject categories, cross-field keyword matches and cited identifiers. [Versioned additions](updates.txt) include the December 12–18 category queries and missing citations. [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), [DataCite](https://support.datacite.org/docs/api) and publisher records supply [DOI leads](doi.jsonl) and [supplements](bibliography.jsonl). [Corrections](corrections.json) retain the three original DOI strings and link to the corresponding works. [Page search](reading.json) covers 29 selected primary texts, with possible PDF extraction errors. Other papers are searchable by metadata and, for arXiv, abstract. Read the cited version and look for later corrections before relying on a theorem. These collections overlap and leave gaps.

Use versioned `hexagon:` identifiers for the Hexagon papers in the reading list. Numeric IDs overlap with arXiv. For example, `python3 -B graph/ontology.py show hexagon:2612.00451v1` gives the Black et al. record and page links. The paper metadata lives with its versioned reading entry. New Hexagon entries use the title, author list and issue date from the publisher alongside the versioned ID.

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

1. Keep [claims](../../archive/ledgers/OBLIGATIONS.md) and [scopes](scopes.json) aligned, including the order of quantifiers. Update the result cards or evidence links for a consequential change. Cite the exact revision, statement, first unmet premise and verification boundary. Keep negative controls, withdrawals and checks with their own status.
2. Stage the updated catalogue and research tree using the supervisor procedure. Run `build local` and `check --source local`. A newly added obligation without scope or a changed reviewed Lean blob blocks the new snapshot. Refresh installed vectors with `embed local`. Record the digest and ordered results for searches used in decisions. The local freshness check uses staged research inputs. Inspect unstaged work separately.
3. To collect another bounded set of arXiv leads, use `discover arxiv --start YYYYMMDD --end YYYYMMDD` and `build papers`. For additional project citations run `discover citations` after both the local and paper indexes exist, then `build papers` again. `discover doi` refreshes the tracked bibliographic metadata using the configured topics and DOI identifiers. Review that diff before publication and run `build doi`. Refresh the version list and archive checksums deliberately when changing pins. These commands never schedule work.
4. Run `python3 -B -m unittest discover -s graph -p 'test*.py'` and `python3 -B graph/ontology.py check --complete` on the full installation. [Coverage](coverage.json) gives the initial per-collection digests and counts. It verifies indexing, link targets and file consistency. It gives no independent verdict on mathematical correctness or novelty.

## Retrieval evidence

The original [frozen questions](../../metrics/lean-search-benchmark/README.md) supplied 40 verbatim ticket questions and six Lean controls with unchanged sources. Four further questions need other sources and are excluded. The dedicated Lean and graph searches used the same 12,925 current declarations under `lean/` as eligible results. No target family or answer path was supplied with the query. The graph also uses document frequencies from the larger archive. The [original ordered outputs](retrieval.json) predate the spelling and grouping changes. Replay the current comparison with `.research-cache/venv/bin/python -B graph/evaluate_ontology.py`.

| Method | Handback file in first five, out of 40 | Direct control in first five, out of 4 | Near miss surfaced, out of 2 |
| --- | ---: | ---: | ---: |
| Existing declaration search | 9 | 3 | 1 |
| MiniLM alone | 10 | 2 | 1 |
| Taxonomy | 26 | 3 | 1 |
| Taxonomy with MiniLM | 26 | 3 | 1 |
| Graph lexical | 24 | 3 | 1 |
| Graph with MiniLM | 24 | 3 | 1 |

In the subsequent spelling and grouping replay, taxonomy with MiniLM returned 29 of 40 handback files in five distinct modules, up from 26. Counting only the first declaration in each module reduced direct control hits from three to two out of four. Counting the four secondary links shown per module restores three of four direct hits and surfaces one of the two near misses. The historical table above predates grouping.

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

## Public code, working drafts and dataset descriptions

The optional [artifact collection](artifacts.jsonl) covers public GitHub source, tests, research notes and data documentation. It stores a commit and a SHA-256 digest for each selected file. Only the explicit fetch command contacts GitHub. The offline builder checks those bytes, treats files as text and indexes 60-line passages. It never imports code from the cache. Numerical datasets are represented by their documentation. Use the upstream citation, license and original data source for each application.

```sh
python3 -B graph/ontology.py fetch artifacts
python3 -B graph/ontology.py build artifacts
python3 -B graph/ontology.py check --source artifacts
python3 -B graph/ontology.py search "compatible squares" --source artifacts
```

With the local vector model installed, run `.research-cache/venv/bin/python -B graph/ontology.py embed artifacts` after a rebuild and add `--semantic` to search. Use `--source public` to include papers and other public collections. The first passage of each file carries curated `related` edges when a publication is known. Code or review text can suggest a comparison. A search match or an edge certifies neither correctness nor priority.

When extending the collection, check the upstream revision and authorship, pin only useful text files and verify their digests against the selected revision. Review what the code actually checks and keep author implementations distinct from third-party reproductions. Rebuild explicitly after changing pins. The default build remains offline and independent of these optional files.

## Academic graph

Use this offline search for attribution alongside the focused semantic index. No researcher or scheduler is started. The default `search --source public` uses the SQLite collections. The distinct `scholar` commands also search compressed tables that cover far more titles. No search sends a query to a provider.

```sh
python3.13 -B graph/ontology.py scholar status
python3.13 -B graph/ontology.py scholar find "compatible squares"
python3.13 -B graph/ontology.py scholar find "sum squares circuits" --author Loconte --titles
python3.13 -B graph/ontology.py scholar show arxiv:2408.11778
python3.13 -B graph/ontology.py scholar cite arxiv:2408.11778 --all
python3.13 -B graph/ontology.py scholar cite doi:10.1609/aaai.v39i18.34100 --direction citations --all
python3.13 -B graph/ontology.py search "shared decomposition tree" --source papers --semantic
```

* **Find.** The default checks available local page text, repository artifacts, DOI and focused paper records using stemmed full-text search. It also scans the bulk titles, available abstracts and titles in the saved citation updates. Bulk terms are case-insensitive substrings, all required, with exact phrases preferred. A match can span a title and its abstract. Repeat with synonyms, alternate punctuation, older names and the authors. Use `--titles` for a quicker title scan. The author filter is a substring match on the bulk author fields and excludes sources without that field. Each group reports its total before truncation. Use `--all` for a narrow query, since wide result sets may be very large.
* **Identify.** Inspect versions, corrections, comments and venue identities. Use `arxiv:`, `doi:`, `s2:` (paper hash) or `cid:` (integer corpus ID). The lookup follows identifiers attached to records. It keeps different editions visible. Shared identifiers can still be erroneous. Search for the publication DOI separately when the preprint's record omits it.
* **Trace.** Read references and later citations. Counts in the source paper metadata describe a broader graph. The local counts describe matches within each source and can overlap. A missing endpoint or a zero on one provider leaves the question open. The Crossref output gives the citing DOI, cited arXiv ID and match provenance. Check mined matches in the bibliography.
* **Read.** Use `cache-pdf` with up to five explicit arXiv IDs to acquire selected primary texts. IDs outside the focused paper snapshot are resolved against the all-field archive. Inspect the version, theorem, assumptions, appendices and subsequent work. Follow current external citations before relying on an absence. Document any gaps.

### Coverage and attribution

| Source | Scope of this cache | Important omissions |
|---|---|---|
| [Semantic Scholar Academic Graph](https://arxiv.org/abs/2301.10140), Kinney et al., via [zhongshsh's CS v2 snapshot of 10 November 2026](https://huggingface.co/datasets/zhongshsh/s2ag-2026-11-10-cs-v2/tree/57683bfa8264e21d6f31f921295603c1a6e94347), [ODC-BY 1.0](https://opendatacommons.org/licenses/by/1-0/) | 21,834,116 paper records, 5,780,932 abstracts and 248,263,912 source rows representing 124,528,189 distinct directed links. Repeated pairs are grouped after checking their labels agree. Each link keeps both endpoints, influence and intent labels and its original multiplicity in `copies`. | The public derivative filters by subject and content. Abstracts start in 2018. Citations require both endpoints in the subset and a citing paper from 2020 onwards. No general historical, mathematical or retraction coverage is implied. |
| [Cornell arXiv metadata, release 316](https://www.kaggle.com/datasets/Cornell-University/arxiv/versions/316) with [arXiv OAI-PMH](https://info.arxiv.org/help/oa/index.html) | 3,294,281 base records across all fields. The local dated supplement replaces changed records by ID and adds new ones. | No general coverage of work outside arXiv. Changes can lag publication. |
| [CoMeta, Crossref arXiv Citations](https://huggingface.co/datasets/cometadata/crossref-arxiv-citations/tree/417e40a7e2d4e0ea1517769a0c27ca97a65d794f), CC0 | 5,999,691 citing DOI to arXiv pairs from July 2026 Crossref and DataCite data. | Limited to references matched to preprints. |
| [OpenAlex](https://developers.openalex.org/) and [Semantic Scholar Graph API](https://api.semanticscholar.org/api-docs/graph) | Optional per-paper updates. Each result records provider, direction, seed and retrieval time. | Live coverage differs between providers. Queries can be throttled. |

One example from 23 December 2026 illustrates the need for overlapping sources. The Semantic Scholar response for [arXiv 2612.18359](https://arxiv.org/abs/2612.18359) had zero incoming citations. OpenAlex returned [a Zenodo record](https://openalex.org/W7252996631). Reference 7 in the [versioned PDF](https://zenodo.org/api/records/25428124/files/Seori_Ngahyeul.pdf/content) indeed cites the preprint. The local full-text copy is indexed under DOI 10.5281/zenodo.25428124. Its claims about approximating distances between models on different trees have not been independently checked. This is evidence about citation coverage alone.

### Installation and refresh

The existing research virtual environment uses DuckDB 2.0.1 for the compact tables. With the environment installed, run from the project root. Only explicit fetch, sync, update, refresh and PDF caching operations use the network.

```sh
uv pip install --python .research-cache/venv/bin/python --only-binary=:all: duckdb==2.0.1
python3.13 -B graph/ontology.py scholar sync
python3.13 -B graph/ontology.py scholar check
python3.13 -B graph/ontology.py scholar update-arxiv
python3.13 -B graph/ontology.py scholar refresh arxiv:2408.11778 --provider openalex
python3.13 -B graph/ontology.py scholar refresh arxiv:2408.11778 --direction both
```

The initial transfer is about 26.4 GB plus the pinned arXiv archive if absent. Only compressed projections and source receipts remain under the ignored `.research-cache/scholar` directory. The importer verifies the revision, partition catalogue and SHA-256 hashes, limits concurrent downloads, checks row counts, and publishes completed collections via manifests. It pauses below 20 GiB of free space. Repeating sync resumes from verified partitions. Check validates the stored digests and physical counts. The small queries run without a second copy of the bulk abstracts in a vector index. Source PDFs, excerpt text, training data and model embeddings are excluded from the bulk transfer.

The arXiv update overlaps the last harvested day to catch late changes. It publishes only after the last page. Use `--until YYYY-MM-DD` to bound a catch-up. Each citation refresh replaces only that provider's entry for the requested public ID and direction after a complete response. OpenAlex handles incoming citations for arXiv and DOI seeds. Semantic Scholar supports either direction and optionally reads `S2_API_KEY` from the environment. Never commit a key. Failed responses preserve the previous result and report an error. These operations are manual. No background polling runs.

Sync reproduces a pinned release. The [official S2AG bulk diffs](https://api.semanticscholar.org/api-docs/datasets/) assume a corresponding full snapshot. Applying them directly to the field-filtered derivative would silently change its coverage. A new bulk release needs a separately verified catalogue, schema, row counts and cache generation. Review those pins in [scholar_cache.py](scholar_cache.py) before switching.
