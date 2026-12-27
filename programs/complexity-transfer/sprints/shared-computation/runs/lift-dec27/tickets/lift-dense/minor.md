# Binary rank in every bipartite minor of a random graph

**Candidate bound.** Give any finite collection of vertices prescribed nonnegative degrees adding to $`2N`$, with $`N\ge2`$. Pair the $`2N`$ distinguishable incidences, called stubs, uniformly into $N$ edges to obtain $H$. Loops and parallel edges are permitted. Let

```math
R(H)=\max_J\{\nu(J)-\mathrm{rank}_2 A_J\},
```

where $J$ ranges over all bipartite multigraph minors of $H$. Delete any vertices and edges and contract disjoint connected sets. Keep as many or as few of the resulting parallel edges as desired. Here $`\nu`$ counts a maximum matching using actual edges, and $A$ is the biadjacency matrix **counting multiplicities modulo two**. Even a pair of parallel edges has deficit one. Include the empty graph. Then

```math
\Pr[R(H)\ge t]\le 2^{8N-\lfloor\log_2 N\rfloor t}. \qquad (1)
```

In particular, except with probability at most $`2^{-8N}`$, **every** bipartite minor simultaneously has deficit below $`16N/\lfloor\log_2 N\rfloor`$. The minor may be chosen after seeing the whole graph. No input degree bound is needed.

For a simple cubic host, let $`b(H)`$ be the maximum deficit on a bipartite subgraph allowing one subdivision of any subset of edges as in the [dense equivalence](proof.md). We also show deterministically that

```math
b(H)\le R(H)+\mathrm{pack}(H)\le 2R(H), \qquad (2)
```

where $`\mathrm{pack}`$ is the maximum number of vertex-disjoint cycles. This links (1) to a physical bound on reductions onto **prescribed** random hosts. We need the minor estimate because a single short cycle can make the actual girth small and because a bound for one fixed matrix does not estimate the maximum over subgraphs.

## A count for a randomly paired matrix with a known matching

Take $s$ rows, $s$ columns, a fixed matching on the diagonal, and any extra row and column stubs of equal total $a$ on either side. Pair the extra stubs by a uniform bijection. The resulting binary matrix $D$ includes the original diagonal contribution even if other edges occur at the same positions. For every integer $`k\ge1`$,

```math
\mathbb E\,2^{k\dim\ker D}
\le {a+2^k-1\choose a}. \qquad (3)
```

Use $`k`$ ordered kernel words, viewed together as one $k$-bit label on each column. Replicate a label on the extra stubs of its column and let $y$ be the resulting arrangement on the row stubs. In a valid configuration the label on column $i$ must equal the sum of the labels arriving on extra stubs of row $i$, since the matched edge supplies the remaining summand. Thus $y$ alone determines all column labels. This includes columns with no extra stubs and rows of extra degree zero.

Record the histogram of all the stub labels and the permutation that places the sorted right stubs into their left locations, breaking ties by a fixed order of right stubs. These data first give $y$ and hence the column labels. The labels then determine the sort on the right including the tie order, so we recover the entire pairing. Thus valid pairs of assignments and permutations inject into histograms times permutations. There are at most the stated number of histograms by stars and bars. Dividing by $`a!`$ proves (3).

This counting step needs only a deterministic recovery rule for each column from the arrangement, fixed before the pairing. It does not use independence of different kernel coordinates. [Histogram.lean](Histogram.lean) proves the injection and the sum bound for arbitrary such rules and ordered finite color sets.

## Encoding an arbitrary minor before the residual pairing

Consider a minor witnessing a deficit of at least $t$. Restrict to the rows and columns covered by a maximum matching. The matching remains and rank cannot increase. We can therefore work with a square minor with a specified perfect matching. Keep a spanning tree of each branch set and delete all further internal edges.

Color each of the $`2N`$ stubs using the following seven options.

* Unused.
* Internal to a row tree or internal to a column tree.
* Row or column endpoint of a matching edge.
* Row or column endpoint of any remaining retained edge.

Fix a pattern **before** sampling the pairing. It succeeds only if unused stubs pair together, internal stubs pair within their type, matching stubs pair across the indicated sides and remaining stubs pair across the indicated sides. Conditional on compatibility the pairings in these classes are independent and uniform. Expose everything except the pairing on remaining retained edges. We can check the branch sets and matching now, rejecting invalid patterns. At a vertex the used stubs prescribe a common side. A vertex with only unused stubs can be discarded. Each connected component of the internal forest, including singleton used vertices, must have exactly one matching stub. The exposed matching identifies the columns with the rows.

The remaining pairing now has exactly the law in (3). In particular we do not further condition on which entries cancel or on simplicity or girth. With $`k=\lfloor\log_2 N\rfloor`$ and $`a\le N`$, the binomial in (3) is at most $`2^{2N}`$. Markov's inequality bounds the probability of a deficit of at least $t$ for this pattern by $`2^{2N-kt}`$. The union over at most $`7^{2N}`$ patterns proves (1). The minor may be disconnected. Each individual branch set is connected.

## From subdivided subgraphs to minors

Take a witness to $`b(H)`$. Apply [matrix to network](networks.md#conserved-products) to get at least $`b(H)`$ independent marks on a conserving assignment of binary simple tensors $`p_e\otimes q_e`$. Remove zero products. At any introduced subdivision vertex the two remaining tensors must agree or both must have been removed. Suppress such vertices, retaining a mark if one half was marked. The two halves cannot both have been marked. We now have an assignment on a subgraph of $H$.

Color each incident vertex either $P$ if its first factors coincide or $Q$ if its second factors coincide, breaking ties arbitrarily. These options suffice by the subcubic conservation rule. Contract every connected monochromatic component. On a $P$ component there is a common first factor and on a $Q$ component a common second factor. Keep all cross edges with multiplicities. Conservation survives at the contracted vertices since internal edges are counted twice.

For a mark on an internal edge of a component containing a cycle, discard that mark. There is at most one such mark per component by the common factor, and these components are vertex-disjoint. A mark on an internal edge of a tree component can move to a cross edge. For instance in a $P$ tree delete the marked edge, and sum conservation on one side. The old second factor equals the sum of the second factors on cross edges incident to this side. Since the old factor was outside the span of all the other marked second factors, one of the summands is outside too. Move the mark there. Its first factor stays unchanged. The same argument exchanges the roles on $Q$ trees. Move the marks one at a time, preserving both independence properties.

The resulting cross edges form a bipartite multigraph minor. The common factors belong coordinatewise to its two kernels. The marked edges form a matching and deleting their rows and columns preserves rank by independence of the corresponding kernel readouts, as in [network to matrix](networks.md#conserved-products). In the remaining matrix a nonsingular minor gives a matching of size at least its rank. Restore the marked actual edges to this matching. A marked pair is allowed to have even multiplicity, as the matching uses actual edges. Thus the deficit of this minor is at least $`b(H)-\mathrm{pack}(H)`$.

Finally each of a collection of disjoint cycles can be contracted to two vertices with two parallel edges. Together these give a minor with zero binary rank and matching size equal to the collection size. This proves (2).

## Scale and a nonlinear consequence

For every simple cubic $H$, both $`R(H)`$ and $`b(H)`$ are at least $`\Omega(N/\log N)`$. Greedily remove the vertices of a shortest cycle until at least $`N/24`$ vertices have been removed. Before reaching that threshold at least $`7N/8`$ edges remain on at most $`2N/3`$ vertices, so the binary cycle dimension is at least $`5N/24`$. The [cycle estimate](reuse.md#cycle-dimension-at-the-scale-of-a-support) forces the shortest cycle length to be $`O(\log N)`$. This supplies $`\Omega(N/\log N)`$ disjoint cycles. For $`b(H)`$ just subdivide one edge on each odd cycle to make all even, each with deficit one. Thus (1) has the correct order for random simple cubic graphs whenever passing to the simple model costs at most an exponential factor in $N$ in probability, changing the constant in the threshold if needed.

There is a related consequence for the [guessing game](graphs.md#a-directed-formulation). Consider an arbitrary simple minor, orient its edges and give every vertex a deterministic bit rule with at most a fixed $D$ inputs from incoming edges. Except with probability $`2^{-\Omega(N)}`$, simultaneously for all these choices, the number of assignments satisfying all the local rules is at most $`2^{O_D(N/\log N)}`$. Isolated vertices contribute only one assignment. To see this, fix stub types unused, internal, incoming and outgoing on the retained arcs, deleting inputs the rules ignore. Reveal the internal trees, choose a canonical order for each incoming list by its stubs, and specify all the rules. With at most $`2N`$ nonisolated vertices there are at most $`4^{2N}2^{2N\cdot2^D}`$ descriptions to consider. Each choice leaves a uniform pairing on the arcs. On ordered lists of $k$ assignments use each rule coordinatewise to recover the vertex labels from arrivals. The proof of (3) bounds the expected $k$-th power of the number of assignments by $`2^{2N}`$. Apply Markov and the same union bound. We may include nonsimple outcomes in the expectation. No linearity or restriction to one particular choice of the minor is needed.

## Comparison and verification

[Huang, Theorem 1.1 and Section 2](https://arxiv.org/pdf/1806.01382#page=3) counts kernel vectors by types in a regular directed configuration model. That first-moment asymptotic concerns the original matrix at a fixed prime under a coprimality condition. Here we expose a matching, allow arbitrary residual degrees and pay for $`\lfloor\log_2 N\rfloor`$ simultaneous words by the histogram count. This gives a coarser rank bound but one uniform over all minors, including contractions and deletions chosen after exposure. No claim of priority.

In Lean take the permutation from left positions to right positions, index the extra stubs on each side by the same finite ordinal, and use as colors an ordered enumeration of all $k$-bit words. `count` proves the injection bound and `total` sums over the permutations. Both report only `propext`, `Classical.choice` and `Quot.sound`. Interpreting assignments as kernel words, the probability argument, network contraction and graph estimates remain hand proofs.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Histogram.lean"
```
