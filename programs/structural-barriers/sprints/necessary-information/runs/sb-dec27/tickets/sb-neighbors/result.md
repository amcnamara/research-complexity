# The graph of permitted requests determines whether sharing is free to leading order

**REUSE · candidate.** The proposed equivalence holds under the [stated deterministic contract](proof.md). For $`t=p=h`$, $b=1$, arbitrary supplier words and tables, equal rows and both orientations of every edge, the second request adds $o(h)$ bits to the one-row optimum **exactly when** deleting $o(h)$ edges leaves only $o(h)$-vertex components. The maximum degree is uniformly bounded. In particular the answer can change by a linear number of bits even for two connected cubic graphs on the same vertices.

The [proof](proof.md) optimizes over all partitions and common decoders. For the upper bound a short list on each exceptional row protects every edge of the original graph, including the removed ones. For the lower bound the same code is tested with injective assignments on each large subset of rows. We average over the visited indices by conditioning a random subset on its size. That size event costs at most a logarithmic term in the estimate of the symmetric mean. Retaining its quadratic loss forces a balanced membership cut with few crossing edges. This lets us recursively split large parts even if the first cut leaves an entire difficult graph on one side.

## Controls at the requested quantifiers

* **Repeated groups.** If every group has size at most $s=o(h)$ and requests stay within a group, use $z=0$ in the [cover](proof.md#sufficiency-including-the-removed-edges). The excess is at most $`s+O(\log h)`$ bits, even with every pair in each group legal.
* **A connected chain.** Join growing blocks of maximum size $s=o(h)$ by one edge at each successive boundary. If the number of blocks is $o(h)$, use the bridge endpoints as $Z$. The excess is $`O(s+z+z\ln(h/z)+\log h)`$, where $`z=|Z|`$. All bridge demands have a valid answer. For instance $k$ blocks of size $k$ give $`h=k^2`$ and excess $`O(k\ln k)`$.
* **Expanders.** Suppose every vertex set of size at most $h/2$ has at least $\lambda$ times its size in edges to its complement. The [balanced-cut lemma](proof.md#from-a-cell-to-components) applied to the full graph gives either $`L\gt h/512`$ or $`2\Delta L\ge\lambda h/4`$, where $`L=h\ln(2Q(G)/h)+7(1+\ln h)`$. Thus fixed positive expansion and bounded degree force linear excess. The same alternative with the second inequality replaced by $`2\Delta L\ge c h`$ holds if every cut with both sides of size at least $h/4$ has at least $c h$ crossing edges.

## A matched connected regular pair

Use two cycles of length $n$ and a perfect matching between them, $h=2n$. With the identity matching in cyclic order, mark one matched pair every $`\lceil\sqrt n\rceil`$ positions, starting at the first. The remaining runs have $`O(\sqrt h)`$ vertices, and the marked set has the same order. The cover gives $`Q\le h/2+O(\sqrt h\ln h)`$.

For the other matching, [Gildea and Štefankovič, NAACL 2007, Lemma 4.3](https://aclanthology.org/N07-1019.pdf#page=6) already give expansion at least $1/50$ with probability at least $0.98$ for this model. Here is a direct count for just the balanced cuts needed by the report bound. It also makes the family comparison independent of that theorem.

Choose a uniform matching and set $`r=\lfloor n/100\rfloor`$. A cut with at most $r$ crossing edges has at most $r$ changes around the two cycles. There are at most $`4\sum_{j\le r}\binom{2n}j`$ choices, using the two starting bits. Write $l$ and $k$ for the numbers on the chosen side in the first and second cycle respectively. A balanced cut requires $`n/2\le l+k\le 3n/2`$. At most $r$ matching edges can cross, so $`|l-k|\le r`$. Hence $`\min(l,n-l)\ge n/5`$.

The image of the first subset is a uniform $l$-set in the second cycle. It must differ in at most $r$ positions from the second subset. Its probability of doing so is at most $`\sum_{j\le r}\binom nj/\binom nl`$, with the denominator at least $`2^{n/5}`$ by choosing one element from each of $`\min(l,n-l)`$ disjoint pairs and complementing if necessary. The probability any offending cut exists is bounded by

```math
4\left(\sum_{j\le r}\binom{2n}j\right)
 \left(\sum_{j\le r}\binom nj\right)2^{-n/5}
\le 4(200e\cdot100e)^{n/100}2^{-n/5}
\le 4\cdot 2^{-n/50}.
```

Here $`\sum_{j\le aN}\binom Nj\le a^{-aN}(1+a)^N\le(e/a)^{aN}`$ for $`0\lt a\le1`$, and $`20000e^2\lt2^{18}`$. For every sufficiently large $n$ fix a successful matching. Every balanced cut now has more than $h/200$ edges across it, so $`L\ge h/1200`$ by the cubic degree bound. Consequently

```math
Q(G)\ge h/2+h/2400-\tfrac72(1+\ln h).
```

The graph is public before the supplier partition is chosen. Randomness was used to show that a graph exists. There are no random coins or average-case guarantees in the protocol.

## Finite test of the first failed inference

For even $h$ any single edge rules out $`Q=h/2`$ exactly. If that price were possible, all cells would be products of half-alphabets. Indeed, covering $`h^h`$ words with at most $`2^h`$ cells, each inside a box of size at most $`(h/2)^h`$, forces equality everywhere. Along the edge the two half-alphabets in each cell must coincide by the union bound. Fix the other coordinates and the first endpoint's value $i$. Each cell meeting this line contains its diagonal point with both values $i$. Disjointness permits just one such cell, unable to cover the full line.

At $h=4$ every three-colorable graph with at least one edge has $Q=3$. Color the rows properly and use the three different splits of four indices into two pairs, one split per color. Send one half-selection bit per coordinate. On an edge the two selected pairs intersect in exactly one index. Repeated rows use one pair. Every assignment to at most three indices extends to an even-parity four-bit table, so three report bits suffice by sending the first three bits of an extension. This common decoder also works on a path of four vertices. Using the same split in each of two separate groups can require four bits on the bridge when opposite halves are selected. Ignoring that edge gives an invalid upper bound.

## Relation to existing decompositions

The graph condition is [Csaba's well-separability, v1, 17 July 2007, Definition 1](https://arxiv.org/pdf/0707.2522v1#page=3) under bounded degree. Mark both endpoints of deleted edges to pass to vertex removal. For the reverse implication delete all edges incident to the exceptional vertices. This last conversion is where bounded degree matters. [Schramm, v1, 24 November 2007, p. 1](https://arxiv.org/pdf/0711.3808v1#page=1) defines hyperfiniteness with a component bound depending only on the allowed deletion fraction. The current condition permits a growing component bound. A chain of growing equal blocks from the hard cubic family above, with one extra bridge between consecutive blocks, separates the conditions. For any fixed component cap and sufficiently large blocks, group the surviving pieces inside each block until their union first reaches a quarter of that block. It is a balanced cut. Across all blocks this requires deleting more than $h/200$ internal edges, even though the bridge construction gives vanishing relative report overhead.

**Treewidth formulation.** Equivalently, on these sequences $`Q(G_h)=h/2+o(h)`$ if and only if $`\mathop{\mathrm{tw}}(G_h)=o(h)`$. For the forward implication use the cut bound in [proof.md](proof.md). Marking both endpoints costs at most $`\Delta R/32`$ vertices. One bag per remaining component, adding all marked vertices to every bag, is a tree decomposition after connecting the bags in any tree. If no vertices survive use one bag. Thus $`\mathop{\mathrm{tw}}(G)+1\le (1+\Delta/32)R`$.

For the converse use [Böttcher, Pruessmann, Taraz and Würfl, v1, 16 October 2009, Definition 2 and Theorem 4](https://arxiv.org/pdf/0910.3014v1#page=3). Every subgraph has a separator of size at most $`w=\mathop{\mathrm{tw}}(G)+1`$, with both children of size at most two thirds of the subgraph size. Recursively separate parts of size $`m\gt T=\sqrt{hw}`$. Charge each vertex of a split part $w/m$. Along its path charges increase geometrically by a factor at least $3/2$, so their sum is at most $`3w/T`$. At most $`3hw/T=o(h)`$ marked vertices suffice if $w=o(h)$. This uses the individual graph bound. Their Theorem 8 states a broader equivalence for hereditary bounded-degree classes. The supplied sequence need not be hereditary. The new comparison proposed here is with the cost of the exact late report.

**Set-system comparison.** [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15](https://arxiv.org/pdf/2208.14899v3#page=9) use inclusion frequencies and random product covers for a prescribed set system with positive exceptional probability. Here the alphabet and number of rows grow together, a box may correlate its lists according to the graph, and the code must work on every word and legal edge. The [all-pairs calculation](https://github.com/amcnamara/research-complexity/blob/3c6677b0129c11e276b6dc2465962d993dc068f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reuse/tradeoff.md) controls averages over arbitrary row pairs. Those averages can be dominated by illegal pairs on a sparse graph. The [proof](proof.md) replaces that step with the subset injection in (2) and the subsequent sum over legal edges.

## Verification and decision

Run `python3 -B check.py` in this directory. It enumerates 3,875 systems of nonempty lists on up to four rows over four indices up to row order, tests 6,560 square restrictions using integer powers of the permanent inequality, and compares direct injection counts with the conditional counts. It tests the numerical product and logarithm estimates at 7,934 list and budget combinations, including cases with zero matching probability where the logarithm is skipped. It exercises 51,840 legal list and table cases for the parity decoder, the matching count at five cycle lengths, and the identity construction at three sizes. These finite checks support the argument without certifying asymptotics.

[Loss.lean](Loss.lean) checks the logarithm bound, the one-sided factorial perturbation step, the summation yielding (1) and the averaging step selecting a balanced cut. For `projection_loss` take $`x_i=\beta(a_i-d)/d`$, $`y_i=\beta(f_i-d)/d`$, $`e=\beta\epsilon_m/d`$ and the row deficit sum from (1). It assumes the log budget after (2), the scaled inequalities and the incidence identity. For `select_cut` take $`C=\Delta L`$ and use $`m\ge R`$ to bound the squared deviations by $h/128$ in total. Its input includes the crossing sum bound. There is no formal verification of the sampling, matching count, graph recursion, or complete protocol. All four `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
file="$PWD/Loss.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

The 27 December comparison searched the published program index, historical sections and semantic paper index for fragmentation, hyperfiniteness, bounded-degree separators, sublinear bandwidth and injection counts. The academic graph included arXiv changes through 25 December and S2AG CS v2 from 10 November, with citations limited to CS endpoints and citing years from 2020. Checks included both preprint and journal identifiers for Csaba and Böttcher et al. Several seed records had no indexed references. Historical vectors were stale. The shared queue indexed the three graph preprints above and their primary definitions were checked. Priority remains open.

**Decision.** The criterion and the regular-graph comparison have candidate proofs. The first independent check should challenge (2) for a small fraction of rows and the passage to cuts when the witnessing cell changes between subsets. The result prices a shared report with free local computation. It does not price access to the addresses earlier, noisy retrieval, or a circuit for computing the partition. No change to the unrestricted endpoint.
