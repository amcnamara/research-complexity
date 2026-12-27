# A second request can be cheap even with linear treewidth

**REUSE · candidate counterexample.** The unrestricted equivalence fails. For every $`h\ge2`$ let $`n=\lceil\log_2 h\rceil`$. Join distinct integers from zero through $h-1$ when their binary expansions differ in at most $`\lceil8\sqrt n\rceil`$ places. The [proof](proof.md) gives

```math
\mathop{\mathrm{tw}}(G_h)\ge h/6-1,\qquad
h/2\le Q(G_h)\le h/2+O(h\log n/\sqrt n).
```

The supplier sends $h$ private bits before the addresses. The observer's fixed report must serve either late choice from one arbitrary binary table. All words, equal addresses and both orders of every edge are covered by one deterministic code with free local work. The reader knows the addressed entries of the word but receives no supplier message. The lower bound applies to every partition. The construction is existential and makes no claim about the time or storage to implement the code.

The [bounded-degree theorem](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/result.md#relation-to-existing-decompositions) survives in one direction without a degree bound. Sublinear treewidth gives sublinear excess report length. The converse needs some restriction on the graphs. Already for a star, one removed vertex can replace almost all edges in breaking up the graph. The powered cube rules out repairing the converse by simply changing edge deletion to vertex deletion.

## Why the proof works

A sufficient graph condition follows from [equation (1)](proof.md#a-distribution-on-row-partitions-suffices). Set aside $z=o(h)$ exceptional rows, then find a distribution on partitions of the other rows into blocks of size at most $b=o(h)$ that separates each remaining edge with probability at most $`\eta=o(1)`$. Use a fresh draw **per table index**, charging even edges that some draws separate. The excess is at most

```math
O\left(b+h\eta+z+z\ln(h/z)+\sqrt{h\ln h}\right)
```

with the logarithmic term involving $z$ taken as zero when $z=0$. The cube uses $z=0$. Projections onto a few random coordinates keep each fixed edge together with high probability. A balanced vertex separator of size below $h/6$ would produce two large sets far apart in Hamming distance, violating the variance bound in the proof.

A repeated letter makes ordinary conditioning on coverage favor partitions that group its occurrences. Independent auxiliary successes for duplicate occurrences remove exactly this bias. The remaining conditioning forces at most one mark per visited block for each index. When summing the marginal costs, the image of a block under the actual word contains at most $b$ letters. This yields equation (2) uniformly in the word, including permutations. A concentration bound and two finite union bounds then let us fix good boxes for every word and a common reader decoder.

## Finite checks

Run `python3 -B check.py` in this directory. The [replay](check.py) uses integer counts and rational probabilities.

* On the two-dimensional cube, use one uniformly chosen coordinate per index and mark each of its two blocks with probability $2/3$. When the same letter is required at neighboring vertices, coverage of that letter changes the posterior probability of grouping them from $1/2$ to $3/5$. For each of the $256$ words, across $`4{,}096`$ labeled box draws, the auxiliary event restores the joint partition law. The resulting distribution on lists agrees exactly with forcing the required marks after drawing the partitions.
* With a union cap of three, the minimum conditional probability of a good box for the square is $1/648$. Adding a diagonal makes this cap impossible **for these box lists on permutation words**. Every nonempty column meets each diagonal. This is a test of the construction alone.
* The square itself admits a deterministic code from this support. Four boxes omit one letter everywhere, covering words missing a letter. Around the square there are six cyclic orders of the four letters. For each order, label the four edges by it and by its rotation through two positions, one box each. A vertex receives the letters on its incident edges. Reading either the preceding or the following incident edge consistently covers all four rotations using these two boxes. Thus sixteen boxes suffice. Every adjacent union has at most three entries, so an even-parity completion gives eight possible reports. Both choices pass on all $`49{,}152`$ legal inputs.
* At $h=1001$ and $h=1024$ the replay checks (2) for $30$ cases with cap strictly below $h$, using all $210$ projections onto four coordinates, equal or distance-one pairs and bias $1/2$. It also checks both distance variance bounds on all $`65{,}808`$ nonempty sets in dimensions one through four and the star deletion counts for sizes two through ten. Small test parameters exercise individual steps. The asymptotic choice of bias and radius is justified in the proof.

## Formal coverage

[Blocks.lean](Blocks.lean) checks the constant weight factor for duplicate occurrences, the bound for one partition by the cardinality of the image of a block and the averaging step in (2). In `pair_charge`, $I$ indexes the table, $R$ the ordinary rows, $`\Omega`$ the finite partition draws and $`B(\omega)`$ the block of the first addressed row. The supplied hypotheses include the marginal distribution, block cap, split bound and conditional inclusion probabilities for the unforced case. The probabilistic interpretation, concentration, code construction and treewidth calculation remain hand deductions.

All three `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Blocks.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Published comparisons and decision

* [Böttcher, Pruessmann, Taraz and Würfl, v1, 16 October 2009, Definition 2 and Theorem 4](https://arxiv.org/pdf/0910.3014v1#page=3) give the separator bound for **all** graphs, credited to Robertson and Seymour. A graph with linear separation number has linear treewidth. The argument here retains that implication, with an elementary proof included. The failure occurs when trying to deduce small vertex separators from the price of a report.
* [Romero, Wrochna and Živný, v4, 17 September 2023, Definitions 4.1 and 4.2 and Lemmas 4.3 and 4.4](https://arxiv.org/pdf/1911.03204v4#page=19) give the language of thin distributions on edge or vertex deletions, a weighted dual and an equivalence for classes under parameter hypotheses. With largest component size as parameter, crossing edges of our random partition give an edge deletion distribution. Conversely one can take the components left by a deletion. The class definition requires a uniform component cap for each fixed tolerance. Here the cap can grow sublinearly. In fact the full cubes in the example contain cliques on all $n$ weight-one vertices. With any fixed cap $K$ at most a fraction $`(K-1)/(n-1)`$ of clique pairs can share a block, by counting partners per vertex. Thus some clique edge has separation probability at least $`1-(K-1)/(n-1)`$. The uniform cap premise fails already without considering the communication cost.
* [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15](https://arxiv.org/pdf/2208.14899v3#page=9) relate inclusion probabilities to product covers for a given set system, allowing exceptional probability. Here the alphabet grows with the number of rows. Each box must respect all legal pair unions and the selected family must cover every word. The auxiliary event addresses this combination of quantifiers.

On 27 December 2026 the comparison used the published program index, historical search, semantic paper search and the offline academic graph. Search terms included hypercube powers, separator bounds, fractional edge fragility, hyperfiniteness, graph entropy and covering arrays on graphs. The shared queue added the Romero et al. preprint. Preprint and journal identifier checks covered the three comparisons above. The academic snapshot included arXiv changes through 25 December and S2AG CS v2 from 10 November, with CS endpoints and citing years from 2020. Historical vectors were stale. Several seed records had empty reference lists. The comparisons use the stated preprint editions. Priority and independent verification remain open.

**Decision.** Retire the unrestricted treewidth converse. An independent review should challenge the conditioning in (2) and the uniform bound over all ordered edges. A distinct question is whether small exceptional sets plus distributions with vanishing maximum edge separation and sublinear block size are necessary for sublinear excess. The bounded-degree cut proof averages over edges, whereas such a converse would need to control each edge. There is no conclusion about unrestricted computation.
