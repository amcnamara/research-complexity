# A cheap common report need not keep the requested rows together

**REUSE · candidate counterexample.** The proposed condition is sufficient for every batch family and necessary for bounded batch size. With unbounded batch size, necessity fails even if the family has at most $`h+h^2`$ members. The [proof](proof.md) gives families for all sufficiently large $h$ satisfying both

* the optimal report has $`Q=h/2+o(h)`$ bits, and
* after any fixed deletion of $o(h)$ rows, every partition into blocks of uniformly sublinear size splits a $`1-o(1)`$ fraction of the nonsingleton requests.

Thus for **every** distribution on such partitions some permitted batch splits with probability $`1-o(1)`$. The supplier sends $h$ private bits before the set is known. The report length is charged in the worst case with one common decoder. All words, tables, full batches and singletons are legal as specified in the [contract](proof.md#contract-and-union-price). The reader knows all addressed entries and chooses which table bit to recover after the report. Random choices give existence of a fixed deterministic code. Local work is free.

## The gap between a pair and a batch

Take rows indexed by the $k$-subsets of $`[n]`$ with $`n\ge k^2`$ and $`k\to\infty`$. A large batch contains all rows inside an $`(k+r)`$-set, where $`r=\lceil k^{2/3}\rceil`$. Add singleton requests and enough extra rows with singleton requests to reach $h$. The [binomial ratio](proof.md#a-family-with-cheap-reports) ensures only $o(h)$ extra rows.

**Pairs are easy even as a partition problem.** Order the $n$ ground points uniformly and group core rows by their first point. Each block has size at most $`\binom{n-1}{k-1}=o(h)`$. For two rows $R,T$ in the same batch the chance of separation is

```math
\frac{|R\mathbin{\triangle}T|}{|R\cup T|}\le\frac{2r}{k+r}=o(1).
```

Indeed the first point of their union is uniform there and they stay together precisely when it lies in their intersection. Give extra rows singleton blocks. This particular rule splits **every** large batch because the rows have empty common intersection. The [downward closure argument](proof.md#every-small-block-partition-splits-almost-all-large-batches) rules out all replacements, even with deletions. It uses positive correlation to show that two groups of uncut batches of positive density would have to share many core rows.

**Bounded sizes.** Join two rows in a graph when some permitted batch contains both. For any supplier partition the largest graph union is at most the largest batch union. Thus the graph optimum is at most $`Q+\lceil\log_2(1+h\ln3)\rceil`$ by the common decoder construction, even though the graph reader sees fewer entries. At near-minimal cost, [sb-partitions](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md) gives a fixed exceptional set and a partition law with maximum surviving pair separation probability $`\eta=o(1)`$. For a nonempty remainder of size at most $s$ compare each other row to one anchor. The batch split probability is at most $`(s-1)\eta`$, which suffices for bounded $s$. This corollary uses the parent candidate. The counterexample and unrestricted sufficiency have direct proofs here.

## What the code needs

Each row can have **several labels**. A label must occur on few rows. What matters in the [upper bound](proof.md#a-sufficient-condition-allowing-overlap) is how many distinct labels a whole request uses relative to one row. In the example each core row uses $k$ points and each large batch uses only $k+r$ points. The resulting report costs at most $`h/2+O(hk^{-1/3})`$ bits.

Mark labels independently for each table index. A row includes that index if it sees a mark. The proof tests an arbitrary word by redrawing an unhit row's marks conditional on a hit. Every such update preserves all earlier hits. Its probability cost is bounded even when the word repeats an index in many rows with overlapping label sets. Counting incidences bounds the increase in a batch's list union. The original partition condition is the special case of one label per row. One shared list of $2z$ indices covers the $z$ exceptional rows in the box construction, with its coverage cost counted in the choice of bias. The exceptional rows still take part in the original requests.

## Exact replay

Run `python3 -B check.py` here. The [script](check.py) uses integer counts and rational probabilities. Its small layer sizes test the individual arguments.

* **Six-row example.** Use the six pairs of four ground points as rows, with all four triangles and the six singletons as requests. Mark each point with probability $1/3$, giving hit probability $5/9$ per row. The test checks all $64$ possible sets of rows requiring a column, including overlapping hits. It checks the bound on the entire output law and verifies that the modified law can differ from direct conditioning. Across all $`46{,}656`$ words there are $203$ patterns up to relabeling columns. Inclusion-exclusion over triangles verifies the comparison in (1) for simultaneous coverage and union cap five, with strictly positive mass for every pattern.
* **Deterministic control.** Six boxes each omit a different index everywhere. Another $24$ assign the first four indices bijectively to single marked points and mark every point for the other two indices. Every triangle misses at least one index in each box. All words are covered, with $28$ boxes actually used by first-cover selection. An even-parity completion of six bits gives a common five-bit report. The replay tests all $`19{,}200`$ box, request and table combinations, including the two redundant boxes. This is an upper bound on this finite optimum.
* **Split obstruction.** The script checks the grouping argument for all $877$ marked partitions of the six rows. It checks the uniform layer comparisons and product inequality for $`59{,}373`$ ordered pairs of disjoint families at $`(n,k,m)=(4,2,3),(5,2,3),(5,3,4)`$ using exact binomial tails. It tests the first-point rule on three examples. As a separate scale check, (3) forces a split fraction above $`95\%`$ for $`k=10^{12}`$ with $`b/H,z/H\le10^{-4}`$, where $H$ counts core rows. This is an arithmetic check of the bound.

## Formal scope

[Batches.lean](Batches.lean) verifies a redraw on a product space given a factorization into local and unaffected coordinates. In `full_step`, the equivalence exposing these coordinates may vary from row to row. For (1), `sweep_event` verifies the comparison for any list of transitions satisfying the one-step bound. The lemma `incidence` checks the double count in (2). The biased-product Harris inequality is proved recursively for decreasing functions in `harris`. Use a list of distinct ground points and the two indicators of downward closures, starting from the empty set. The lemma `uncut` checks (3) from the two layer estimates and positive correlation. It uses $z$ for the **fraction** of core rows charged, which can be bounded by $z/H$ in the notation of the proof.

The complete sampling model, concentration, extraction of the fixed code, grouping and layer estimates are hand arguments. All eight `#print axioms` checks report only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Batches.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Prior comparisons and decision

* [Romero, Wrochna and Živný, v4, 17 September 2023, Definitions 4.1 and 4.2 and Lemmas 4.3 and 4.4](https://arxiv.org/pdf/1911.03204v4#page=19) give thin distributions, their weight dual and graph fragility results. For a fixed deleted set and block cap, use the batches as the ground set and each partition's split batches as one available subset. Thinness is exactly the proposed probability bound. Uniform weight on the large batches already witnesses its failure by (3). Their class condition uses a cap uniform across graph sizes for fixed tolerance. This test permits a growing sublinear cap and keeps all original demands in the communication problem.
* [Louis and Makarychev, v1, 17 April 2014, Definition 2.1](https://arxiv.org/pdf/1404.4575v1#page=6) distinguish simultaneous hyperedge cutting from pairwise cutting for a random set with vector constraints. Their [Theorem D.1 and Lemma D.2](https://arxiv.org/pdf/1404.4575v1#page=18) use one spanning hyperedge for a relaxation gap and a distortion bound. A spanning request here costs the whole table on a permutation word. Our example has sublinear batches and a low exact report cost even though small blocks split almost all large batches.
* The positive-correlation step is classical. See [Duminil-Copin, 7 October 2018, Proposition 2.3](https://www.ihes.fr/~duminil/publi/2017percolation.pdf#page=6) for the product inequality, applied to decreasing events by reversing bits. [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15](https://arxiv.org/pdf/2208.14899v3#page=9) study product covers for prescribed set systems at positive allowed exceptional probability. The code here must cover every word while respecting every batch union, with both alphabet and number of rows growing.

The 27 December 2026 comparison used the published program index, historical search, semantic paper index, local full texts and academic graph. Terms included hypergraph expansion, fractional edge fragility, shadows, Johnson graphs, product covers, functional compression and Harris–Kleitman. The shared queue indexed the Louis and Makarychev preprint. Identifier checks included preprint and journal records for the three research papers on distributions, separators and covers. The academic snapshot included arXiv changes through 25 December and S2AG CS v2 from 10 November with CS endpoints and citing years from 2020. Some reference lists were empty, the Harris record did not resolve in the local citation graph and historical vectors were stale. Comparisons use the linked editions. Priority and independent review remain open.

**Decision.** Retain partition sufficiency and the bounded-size equivalence. Retire the unrestricted necessity claim. Review the domination of repeated redraws and the transfer between uniform layers first. A separate question is whether a condition allowing several labels per row also gives necessity. No conclusion about the time to construct the code, noisy retrieval or unrestricted computation follows.
