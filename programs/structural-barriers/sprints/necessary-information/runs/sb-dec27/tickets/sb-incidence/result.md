# Sparse overlapping labels characterize cheap exact batch reports

**REUSE · candidate equivalence.** For arbitrary public families of batches on $h$ rows containing all singletons, the optimal report length is $`Q=h/2+o(h)`$ exactly when the following deterministic assignment exists. Set aside a fixed $o(h)$ rows. Give every remaining row $`t\ge1`$ distinct labels from a common finite universe. Each label must occur on $o(h)$ rows, and the remaining rows of any permitted batch must use at most $`t+r`$ labels in total, uniformly with $`r\ge0`$ and $`r/t=o(1)`$. The label count may grow.

In the [exact model](proof.md), the supplier privately sends $h$ bits about an arbitrary word $`x\in[h]^h`$ before the request is known. The observer has that message, the request and one arbitrary binary table. The reader knows the requested rows and their entries in $x$, and chooses a row after the report. One public decoder must return the table bit at its entry. All original requests remain legal. Local work and the fixed public code are free.

## Why paths work

The [earlier batch result](https://github.com/amcnamara/research-complexity/blob/3220c18a65d2f4ee33a5ea690d46bc106a4537a6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batches/result.md) gives cheap reports even when every partition into small blocks splits almost every large batch. Its label construction supplied sufficiency. The new implication recovers one deterministic system of labels from **any** protocol at the target scale.

The [necessity proof](proof.md#necessity-from-a-tree-of-overlapping-row-sets) verifies the supervisor's proposed recursion. It uses [sb-partitions, estimate (1)](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#what-the-same-protocol-implies-on-each-large-subset). A node chooses a cell for its live rows. Its children keep rows allowing a given index, discarding overly frequent indices. Different index paths can have identical live sets. Each path counts separately.

* An original batch reaches at most $Q$ children per prefix because its entire projection union in that cell fits in $Q$ indices. This holds even when the surviving fragment is absent from the request family.
* With $`L=h\ln(2Q/h)+7(1+\ln h)`$, $`\epsilon=(L/h)^{1/4}`$ and $`k=\lceil\log_{4/3}(1/\epsilon)\rceil`$, each step loses at most a $`514\epsilon^2`$ fraction of the possible row incidences. Small sets use $Q$ identical copies to keep all paths at the same depth.
* Put $`\tau=\sqrt{514k\epsilon^2}`$. All but at most $`\tau h`$ rows can retain exactly $`t=\lceil(1-\tau)Q^k\rceil`$ paths. Each label is on at most $`\epsilon h`$ rows, and every batch uses at most $`Q^k\le t/(1-\tau)`$ labels. Both $`\epsilon`$ and $`\tau`$ vanish.

For [sufficiency](proof.md#sufficiency-with-a-single-public-decoder) the supplier spends $`B=\lceil\log_2\binom hz\rceil=o(h)`$ of its bits naming a padded set of indices for the $z$ exceptional rows. The remaining $`h-B`$ bits select a covering product of lists for ordinary rows. Independent marks on labels and a coverage calculation by conditional redraw give a simultaneous union cap of $`h/2+o(h)`$ on those lists. Add at most $z$ indices even when an entire batch is exceptional. One public list of binary tables works across **all** cells and requests at $`O(\log h)`$ extra report bits.

## Replay and limits

Run `python3 -B check.py` here. The [exact replay](check.py) separates three tests.

* **Recursion.** Synthetic local projections on $24$ rows with $Q=12$ use three different witnesses. At depths zero through three the incidence sums are $`24,253,2904,34848`$. The $`4488`$ nonempty paths at depth three give only five different live sets. Four unlisted fragments occur. Using the actual maximum local loss $`35/288`$ in (4) removes just the hub and leaves $685$ labels per row. Trimming adjacent rows from opposite ends gives maximum batch union $1370$ under the cap $1728$ and maximum frequency six. A separate tie test keeps a row at the exact deficit threshold. The projections test the recurrence. They carry no claim of a protocol with that cost at this size.
* **Scale.** At $`h=2^{90}`$ with $Q=h/2$ as input, a rational upper bound $`L\le2^{10}`$ in the prescription gives depth $49$, deletion fraction below $1/5000$ and relative excess below $1/4999$. This tests the arithmetic of the bound.
* **Code.** A separate $15$-row control has ordinary groups of sizes $5,4,4$ and two exceptional rows. Allow singletons, the exceptional pair and each group with that pair. Seven bits name one of $105$ padded pairs. Eight bits name one of $250$ product boxes. Lists omit triples chosen so every possible support in each group fits some list. All $`8823`$ group and support cases and all $225$ ordered exceptional words pass. Products give coverage of every word. All $`498750`$ supplier name and request combinations leave an unused index. Completing to even parity at any missing index gives one $14$-bit decoder. The replay checks all $`491520`$ table and missing-index pairs. This is a finite upper bound.

The [pinned redraw replay](https://github.com/amcnamara/research-complexity/blob/3220c18a65d2f4ee33a5ea690d46bc106a4537a6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batches/check.py) also passed again, including all $64$ subsets of six rows requiring one column and all $`46656`$ words up to the recorded column relabelings.

## Formal coverage

[Incidence.lean](Incidence.lean) verifies the finite path argument. In `pruned`, take $m$ to be the number of live rows, $`q=Q`$ and $`\delta=514L/(h\epsilon^2)`$. Counting incidences and using $`\epsilon\lt\beta\le1`$ in (2) gives its two inputs, raw deficit at most $hL$ and squared frequency deviation sum times $`\epsilon^2`$ at most $4L$. The lemma bounds the resulting loss. The lemma `from_union` checks the local branching rule for an arbitrary request and live set. For padding both local bounds follow immediately by counting the copies.

Given a child map satisfying these local bounds and the size decrease, `extract` proves the simultaneous label conclusion with the ceiling and a single deleted set. It takes $`T=\epsilon h`$ and $`k\delta\le\tau^2`$. It uses a fixed child map for each live set, possible by fixing a witnessing cell once for each set. The path type still distinguishes all copies. The injection estimate, instantiation of the child map from a protocol, asymptotic parameters and reverse coding argument remain hand proofs here.

All nine `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Incidence.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Prior comparisons and decision

* [Radhakrishnan, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727) proves the permanent bound by entropy. The pinned subset estimate uses this established bound on the columns visited by an injection. Passing from witnesses for separate row subsets to one system of full paths is the additional inference.
* [Louis and Makarychev, Theory of Computing 12 (17), 2016, Definition 2.1, p. 8](https://theoryofcomputing.org/articles/v012a017/v012a017.pdf#page=8) control a random set's hyperedge cut probability in terms of vector distances. Here choose a uniform label among $n$ labels and take its incident rows. For **each fixed** surviving row of a batch, the probability of meeting the surviving batch while omitting that row is at most $r/n$, compared with marginal $t/n$. This follows by subtracting the row's label set from the batch union. The omitted row can vary with the draw, so an estimate on the probability of splitting the whole batch would need more.
* [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15](https://arxiv.org/pdf/2208.14899v3#page=9) bound product cover rates for given set systems with positive allowed exceptional probability. Here the alphabet grows with the word length, all words need covering and the lists must jointly respect each request.
* [Moura, Raaphorst and Stevens, v2, 31 March 2019, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1901.05386v2#page=2) address covering arrays for prescribed hypergraphs. On at most $`2^h`$ distinct unions of size at most $D$ their bound gives the same $`D+O(\log h)`$ binary report scale. The [public list](proof.md#sufficiency-with-a-single-public-decoder) is a direct probabilistic bound. Choosing one supplier map that keeps all those unions small is the separate problem.

The 27 December 2026 comparison used the published program index, historical search, semantic paper search, local full texts and academic graph. Searches included projection unions, overlapping labels, fractional partitions, hypergraph small set expansion and covering arrays. The snapshot included arXiv changes through 25 December and S2AG CS v2 from 10 November with CS endpoints and citing years from 2020. Reference and citation searches used both journal and preprint identifiers for the three papers with arXiv versions above and the journal identifier for the entropy proof. Some lists were empty and historical vectors were stale. The statements compared are from the linked editions. Priority is unresolved.

**Decision.** Retain the equivalence for independent review. Check the inherited injection estimate on small relative subsets, then the use of the original batch in each cell and the supplier budget for repeated exceptional letters. A separate quantitative question would compare the best finite label parameters with the excess report length. The present result classifies vanishing relative excess only. It gives no efficient construction, result for noisy reports or transfer to unrestricted computation.
