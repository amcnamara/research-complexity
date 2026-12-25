# Has the Austrin–Risse question already been answered?

See the [second review of version 3](2026-12-20-cubic-matching-v3-audit.md) for the revised theorem and verification results.

**Priority assessment · 20 December 2026 · Supplement to the [proof audit](2026-12-20-cubic-matching-audit.md)**

**Finding.** I found no earlier public proof of the requested exponential size lower bound, even allowing graphs of arbitrary degree, connectivity and matching deficiency. I did find earlier work on the same underlying matching obstruction and an additional preprint missed in the first review. The evidence supports saying that [Theorem 1.1](https://github.com/amcnamara/research-complexity/blob/3f0bcdb63fb5f990c46e25439d2d070c4bd0481d/preprints/CubicMatching.pdf) answers the question. I would keep historical priority qualified.

**Recommended wording**

> We answer the even-order existence question of Austrin and Risse (§6.3) affirmatively. To the author's knowledge, this is the first exponential lower bound on polynomial-calculus refutation size over the binary field for their perfect matching equations. The examples can be chosen connected, simple and cubic, with exactly two vertices exposed by a maximum matching.

The first sentence makes a mathematical claim independently of priority. Omitting the second sentence is the most conservative option. Avoid claiming the first characteristic-two degree lower bound for matching or the first algebraic lower bound for a bijection principle.

## Test for an earlier answer

[Austrin and Risse, pp. 10–13, 37–38](https://theoretics.episciences.org/9848/pdf#page=38) ask an existential question. An earlier example on **any** even-order graph family could settle it. The family need not be typical or regular. The paper's size is the number of monomial occurrences after collecting each line. The question uses the binary field, Boolean edge variables, formal complements, and a local indicator for exactly one selected incident edge. The proof rules permit reuse, linear combinations and single-variable multiplication. In other terminology the model with literal variables is PCR.

I tested both direct statements and consequences obtainable by existing translations. A lower bound under stronger proof rules can count if it applies to the right input. A result under weaker rules requires a separate argument. For fixed degree, alternative local encodings such as incident conflicts plus totality can be compared at bounded cost. For dense graphs this step needs a size analysis. At a high-degree vertex, expanding every complement can itself cause exponential growth. I therefore did not count syntactically long expanded input polynomials as evidence of hardness in the literal presentation.

The question does not fix an exponent or an input parameter precisely. The search also considered weaker stretched-exponential results. Theorem 1.1 gives $`\exp(\Omega(N))`$ with $N$ vertices and only $`3N/2`$ edges, so it avoids that ambiguity.

The local history records the [cubic construction](https://github.com/amcnamara/research-complexity/commit/f002ff0b887cb3dda5452e7bf4b6840176a41f5e) and [even-order construction](https://github.com/amcnamara/research-complexity/commit/415e3dea6461bd2bea58a31f9b0016acefa6e8d1) on December 14 and the [first PDF](https://github.com/amcnamara/research-complexity/commit/8d4e990b94c2356675669b9e20d71c4d7c5eb6c4) on December 19. Git dates alone do not establish when independent readers could access the work. I screened through December 20, including potentially concurrent papers.

## The closest candidates

### 1. An actual exponential binary PCR theorem with “perfect matching” in its name

[Garlík, Gryaznov, Ren and Tzameret, *The Weak Rank Principle*, Theorem 2.2, Definition 5.8 and Theorem 5.10](https://arxiv.org/pdf/2608.08760) prove an exponential lower bound for the perfect matching encoding of a rank principle over the binary field. This is the most misleading title-level match. The underlying assertion is a matrix factorization of an identity matrix through a smaller dimension. Each entry gets a matching on a set selected by products of unknown matrix bits. The clauses include shared matrix variables and conditionally activated matching constraints. In the question, a graph is fixed and its edge variables alone must cover every vertex exactly once. Hardness of this combined system does not transfer to one of its constituent matchings. The authors themselves distinguish these two sources of hardness immediately after Theorem 2.2.

### 2. Dense bipartite graphs in characteristic two

The onto functional pigeonhole principle is perfect matching on a bipartite graph. Earlier work genuinely addresses this case. Follow [Razborov, Question 7](https://people.cs.uchicago.edu/~razborov/files/php_survey.pdf), [his problem list](https://people.cs.uchicago.edu/~razborov/teaching/index.html), and [Mikša and Nordström, §6](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=40). The divisibility of the imbalance by the characteristic matters.

* [Beame and Riis, Theorem 8.1](https://homes.cs.washington.edu/~beame/papers/riis.pdf#page=15) give a static Nullstellensatz lower bound. Ordinary PC can reuse a lower-degree line obtained by cancellation and multiply it again. That distinction matters.
* [Riis, November 5, 2026, Lemma 14.1](https://arxiv.org/pdf/2611.07280v1#page=62) treats ordinary PC for dense rectangles with row and column sums, collisions and Booleanity. For $`r=2^a`$, $`m=2r`$ and $`a\ge1`$, it excludes degree at most $`r/2`$. [Definition 2.6 and the paragraph following its size estimate](https://arxiv.org/pdf/2611.07280v1) explicitly charge zero coefficients and disclaim a sparse-size conclusion. The introduction also qualifies a 1997 argument with Sitharam. I do not rely on that older proof.
* **Additional citation for revision.** [Björn Lindheim, November 9, 2026, Corollary 5.2, p. 33](https://zenodo.org/records/24085724/files/paper.pdf#page=33) claims exact PC degree $`q=p^{v_p(k)}`$ for the sum-and-collision presentation on $`K_{n+k,n}`$ when $`n\ge2q-1`$. The author distinguishes the written general argument from machine-checked special cases. Taking $`p=2`$, $`k=2^a`$ and $`n=2k`$ gives exact degree $k$ on an even-order graph for $`a\ge1`$. This is a meaningful antecedent for degree. I found no sparse-size theorem for the required encoding in this paper. I checked applicability of the claim without independently certifying the preprint's deeper inputs.

**Quantitative test.** In that last example there are $`5k`$ vertices and $`6k^2`$ edge variables. The [standard size–degree bound, Theorem 2.3](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=8) puts $`(k-2)^2/(6k^2)`$ in the exponent up to constants. That stays bounded. A stronger transfer requires further mathematics. The project's [separate rectangle analysis](../branches/which-even-matching-bounds-follow-from-the-rectangle-obstruction.md) uses additional random restrictions, obtaining different bounds with and without formal complements. That additional work is outside both prior statements. A degree estimate alone cannot be credited with those size consequences.

### 3. A sparse source with exponential size already proved

[Mikša and Nordström, Theorems 5.4 and 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) establish hardness for onto-PHP and functional PHP separately. Neither imposes both requirements. Adding the missing axioms can make a refutation dramatically easier. For example, [Galesi, Kołodziejczyk and Thapen, Theorem 7.9](https://www.theoryofcomputing.org/articles/v021a006/v021a006.pdf#page=23) exhibit bounded-degree graphs with one extra pigeon where bijective PHP has polynomial size and constant degree over every field despite a space lower bound.

The missing step is to enforce exact coverage without turning every source hole into a mandatory occupied hole. Sharing a vacancy edge between two copies does this. The earlier [doubling construction for weighted matching](https://arxiv.org/pdf/1112.0790v1#page=1) joins corresponding vertices on both sides. Applied literally, that graph always has the all-vertical perfect matching. The selective vertical edges, common affine labels and derivations of their local images matter. I found no earlier source that makes this transfer, or an equivalent one, for the proof system in question.

[Pang, Theorem 7.2(d)](https://arxiv.org/pdf/2610.00837v2) lists PHP, functional PHP and onto-PHP separately for resolution over polynomials. [Vavylonis, §2](https://zenodo.org/records/24462972) obtains binary PCR hardness for substituted graph PHP with pigeon coverage and hole conflicts. The target there is a matching covering the pigeons only.

### 4. Other routes and apparent resolutions

| Candidate | What rules it out |
|---|---|
| [Austrin–Risse, Theorem 1.1](https://theoretics.episciences.org/9848/pdf#page=4) and [Biswas–Nenadov, Theorem 1.1](https://arxiv.org/pdf/2506.07700v2#page=3) | Odd order and PC hardness away from characteristic two. The latter resolves the neighboring spectral-expander issue. |
| [Chan, d'Orsi and Xu, introduction](https://arxiv.org/pdf/2604.27336) | Explicitly answers a question attributed to §6.3 about random constraint problems and Sum of Squares. Different conjecture. |
| [Razborov](https://people.cs.uchicago.edu/~razborov/files/matching.pdf) and [de Rezende et al.](https://arxiv.org/abs/1912.00534) | Perfect matching lower bounds for resolution. A hard resolution instance can have a short PC proof. |
| [Itsykson and Riazanov, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.3/LIPIcs.CCC.2021.3.pdf#page=5) | The graph $`K_{n+2,n}`$ has even order. The exponential lower bound is for tree-like resolution over parities. Their next paragraph explains an easy algebraic encoding. |
| [Atserias and Ochremiak](https://arxiv.org/abs/1711.07320) and [Conneryd's 2026 thesis, §2.5.1 and conclusions](https://lup.lub.lu.se/search/files/259610608/thesis-no-papers.pdf) | General constraint-language hardness leaves the incidence restriction unresolved. Each edge variable must occur at exactly two distinct vertices, with no parallel edges for the simple-graph claim. |
| [Shekhovtsov, Sokolov and Zakharov](https://arxiv.org/abs/2612.05091) | Recent work on even unbalanced bipartite expanders addresses resolution proofs for cycles. |
| [Izgarshev, December 18](https://doi.org/10.5281/zenodo.25365735) | The abstract concerns syntactic bounded-depth parity Frege and tight pigeonhole principles. Neither the full matching input nor the desired PC lower bound is supplied. |

The conclusion is unchanged if the unreviewed related claims above are granted. It does not depend on finding errors in competing work.

## Search record and limits

* **Forward citations.** [OpenAlex search for both editions](https://api.openalex.org/works?filter=cites:W4311916238%7CW4206742617&per_page=100&select=id,title,doi) returned seven distinct work IDs. The arXiv DOI mapped to the journal ID. The earlier [ECCC record](https://eccc.weizmann.ac.il/report/2021/021/) had a separate OpenAlex ID, W3149612998, with no citing records returned. [Semantic Scholar](https://www.semanticscholar.org/paper/97b6f1b45bdae8c6b5bcb59503dbc5d8e8ed009f) added one distinct title, [MaxSAT Resolution with Inclusion Redundancy](https://doi.org/10.4230/LIPIcs.SAT.2024.7). The eight together also include the four follow-ups above by Biswas, Chan, Galesi and Shekhovtsov and three papers on [graph coloring](https://arxiv.org/abs/2503.17022), [PC separations](https://www.theoryofcomputing.org/articles/v021a004/v021a004.pdf) and [local treewidth](https://arxiv.org/abs/2204.07827). I also screened citing records for [Mikša–Nordström](https://api.openalex.org/works?filter=cites:W2950949012&per_page=100), Biswas–Nenadov and Riis. Citation databases have different coverage. The journal record reported six citations while its individual OpenAlex query returned five.
* **Index searches.** The [saved OpenAlex results](2026-12-20-cubic-matching-search.tsv) retain all 154 distinct IDs from 337 hits on 17 queries, including irrelevant hits, version duplicates and one entry missing its title. These are screening counts, not counts of proof audits. I also checked 84 title-search results for polynomial calculus since 2024, the first 100 Crossref title results for polynomial calculus and perfect matching, nine DataCite searches yielding 64 distinct DOI records and eight Zenodo searches yielding 26 distinct records. Counts overlap. The Zenodo search and direct PDFs were particularly useful for the November preprints.
* **arXiv.** I screened the project's cached December 12 metadata snapshot across categories, searching title and abstract for polynomial calculus or a combination of proof terms with matching, pigeonhole, bijection, counting and exact-one terminology. This gave 264 candidates, including 44 containing the polynomial-calculus phrase. I supplemented the snapshot with 1,671 unique recent category-feed entries through December 18 and a live December 12–20 cs.CC query returning 82 records. I also ran full-text literature searches and checked relevant sections of candidate papers. The recent feed is limited to visible releases.
* **Other discovery.** I searched the web, the ECCC [PC](https://eccc.weizmann.ac.il/keyword/13512/) and [proof complexity](https://eccc.weizmann.ac.il/keyword/13511/) indexes, and publication lists for [Austrin](https://per.austrin.se/), [Risse](https://kilianrisse.github.io/) and [Riis](https://webspace.eecs.qmul.ac.uk/s.riis/publications.html). Additional terms included PCR, monomial size, surplus, graph doubling, random restrictions, matching principles, subset cardinality, modular counting and exact cover. Searches included theses, talks, public proof repositories and discussion sites.
* **Limits.** I screened by metadata and checked the strongest candidates in full text or relevant sections. I did not read every returned paper line by line. DBLP's bulk venue pages were unavailable to automated retrieval. Some alternate Semantic Scholar identifiers were rate-limited or unavailable. ECCC coverage relied on indexed pages and available copies. I cannot exclude a buried corollary, nonindexed manuscript, private communication or very recent posting. No authors were contacted. This is a literature assessment only. The manuscript and the project's class obligations are unchanged.

### Reproducing the main index search

Use the OpenAlex works endpoint with `search`, each phrase quoted, phrases joined by `AND`, and `per_page=200`. The numbers correspond to the TSV. Counts may change as the index updates.

| Query | Phrases, all required | Hits |
|---:|---|---:|
| 1 | polynomial calculus · perfect matching | 85 |
| 2 | polynomial calculus · bijective pigeonhole | 5 |
| 3 | polynomial calculus · matching principle | 10 |
| 4 | polynomial calculus · onto-FPHP | 8 |
| 5 | perfect matching · Austrin · Risse · proof complexity | 12 |
| 6 | polynomial calculus · subset cardinality | 5 |
| 7 | polynomial calculus · functional pigeonhole | 53 |
| 8 | perfect matching · polynomial calculus · characteristic two | 2 |
| 9 | perfect matching · polynomial calculus · characteristic 2 | 6 |
| 10 | onto functional pigeonhole | 14 |
| 11 | perfect matching principle · refutation | 11 |
| 12 | perfect matching · PCR · pigeonhole principle | 13 |
| 13 | bijection · Riis · polynomial calculus | 18 |
| 14 | perfect matching · Nullstellensatz · refutations | 43 |
| 15 | Austrin and Risse · matching · lower bound | 13 |
| 16 | functional pigeonhole · matching · polynomial calculus | 38 |
| 17 | matching principle · characteristic 2 · lower bound | 1 |
