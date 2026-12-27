# Combining short accepting runs without a large clique

**PROOF · candidate lemma for the reread question.** A proof that can be scanned repeatedly can exhibit one vertex per part and check all pairs. A short nondeterministic computation with little memory faces a consistency problem when it has only the graph oracle. Here is a quantitative form that allows adaptive queries, repeated tests and both signs of answers. It will be used to keep finitely many bounded acceptance answers fixed while changing the available proofs.

## Statement

Take positive integers $s,k$ and nonnegative integers $d,w$. Set

```math
 K=2^{2s},\qquad T=2^d,\qquad B=2+d(w+2s).
```

There are $k$ parts, each with $K$ possible vertex labels. A vertex includes its part. A graph query names one undirected edge between two different parts. All other data and replies are fixed. For $`x\in[K]^k`$, let $`G_x`$ have just the edges of the clique on $`(i,x_i)`$ for $`1\le i\le k`$. Other vertices are isolated.

Use a layered nondeterministic program of $T$ transitions, at most $`2^w`$ states in each layer, with a common source and accepting sink. A transition either needs no graph reply or is enabled by a specified answer to one specified edge probe. Both positive and negative tests are allowed. Each full accepting path must work against one graph. In particular, an accepting path is allowed to make choices depending on earlier answers. The program itself may depend on all fixed data.

**Lemma.** Suppose

```math
 s\ge 3d+4,\qquad k\gt 2+dB.
 \qquad (1)
```

If the program rejects every graph with no $k$-clique, then it accepts **less than** a $`1/K`$ fraction of the graphs $`G_x`$ under independent uniform labels. The same statement holds for computations padded to these layers, provided all information passed across a time cut is in the state at that cut.

The short length bound matters here. A program spending time polynomial in the whole graph size need not meet (1).

## Partitioning paths at a cut

Argue by contradiction. Let $S$ be the set of accepted label vectors with $`|S|\ge K^{k-1}`$. Fix **one** accepting path for each of them. All sampling below is an existence argument about these finitely many paths. The actual machines have no random advice.

Work recursively on a dyadic time interval and a nonempty subset $`U\subseteq S`$ whose paths agree on both endpoint states of the interval. Some coordinates are fixed to common values throughout $U$. Initially use all of $S$ and no fixed coordinates. For a nonsingleton interval partition $U$ by the state halfway through, into at most $`2^w`$ groups.

Within each group perform the following extraction repeatedly while at least $`|U|/(2^w K)`$ vectors remain.

1. Start with this whole remainder and the inherited fixed coordinates.
2. Whenever some unfixed coordinate has a value of conditional frequency greater than $`2^{-s}`$, keep just the vectors having this value there and fix that coordinate. Frequencies use the current uniform distribution after all restrictions so far.
3. Once no such value exists, remove the extracted block from the group and save its fixed coordinates. The next extraction starts afresh from the remaining vectors, inheriting only the parent's fixed coordinates.

Together all leftover tails have mass at most $`1/K`$ in $U$. In a saved block, every unfixed coordinate has every individual value of probability at most $`2^{-s}`$. If an extraction fixed $g$ new coordinates then its block has size at least

```math
 |U|\,2^{-w-2s-sg}.
```

This is a one-coordinate version of the [density-restoring partition of Göös, Pitassi and Watson, Section 3.3 and Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=6). No independence among coordinates of one block is needed.

After $`\ell\le d`$ extractions down a branch let $f$ count all coordinates fixed on it. There are at most $`K^{k-f}`$ vectors left and at least $`K^{k-1}2^{-\ell(w+2s)-sf}`$. Taking binary logarithms gives

```math
 sf\le 2s+\ell(w+2s),\qquad f\le B.
 \qquad (2)
```

The loose last bound suffices. In particular the cost of restoring density does not double at each recursive level.

## Sampling a path that may switch witnesses

On an interval with family $U$ use this experiment.

- At a single step take the step of a uniformly sampled vector in $U$.
- At a longer interval choose a block or leftover tail with probability proportional to its cardinality. For a tail flag failure and use a uniform original segment there. For a block run the two half-interval experiments **independently given the same block**, with that block as their common family. Concatenate the resulting segments.

Each sampled segment has the prescribed two endpoint states. The concatenation matches at the cut by the partition. Even before proving consistency of the answers, this is a sequence of genuine state transitions with specified answer requirements. For each individual time the distribution of its transition including its query and required reply equals the marginal of a uniform original path in $U$. Induct on interval size and use the cardinality weights. This marginal assertion includes the failure outcomes. Conditioning the children on success before using it would require a separate argument.

Consider an internal node conditional on its chosen block. Let $F$ be the vertices given by the fixed coordinates and their fixed labels. By (2), $`|F|\le B`$. Flag a collision if a vertex **outside** $F$ is used in a positive graph probe of one child and in any graph probe of the other child. For two fixed times on opposite sides, reveal one transition first. For either endpoint outside $F$ of its query, the independent opposite transition uses that particular vertex in a positive answer with probability at most $`2^{-s}`$. Indeed its marginal comes from an original path in the block. A positive answer touching $`(i,v)`$ requires $`x_i=v`$. For a fixed coordinate with a different label the probability is zero. For an unfixed coordinate use the frequency bound. Charge two endpoints and both choices of the positive side. The conditional collision probability is at most $`4T^2 2^{-s}`$ by a union bound.

There are fewer than $T$ internal nodes. The probability of any failure or collision is at most

```math
 T\big(K^{-1}+4T^2 2^{-s}\big)\lt1
```

by (1). The same bound holds if the recursion stops at some tails, by bounding each potential node conditional on its ancestors. Choose a sample with neither event.

## Reading all answers from one graph

For a node let its positive graph consist of just the edges queried positively in its sampled segment.

**Consistency.** At a leaf there is at most one probe. At an internal node opposing answers between children to one edge would force both endpoints into $F$ since there was no collision. But every original graph in the block contains that edge between the two fixed vertices. A negative answer to it is absent from the support of every child marginal. Induction excludes all contradictory replies, including repeated and adaptive probes. Thus the graph consisting of exactly the root's positive edges realizes the entire sampled path. No change to a fixed reply is necessary.

**Size of cliques.** Each leaf has clique number at most two. At a merge, outside $F$ no vertex is incident with positive edges of both children. Remove $F$ from any clique of the union. All the remaining edges of that clique must lie in one child. Indeed, if one remaining vertex is incident to a left positive edge, every edge from it to another remaining vertex must be left, which also forces all edges among those vertices to be left. Otherwise there are only right edges. The singleton and empty cases pose no constraint. Hence a merge increases the larger of the two clique bounds by at most $B$.

The root graph has clique number at most $`2+dB\lt k`$ and is accepted, contradicting rejection on every such graph. This proves the lemma. The input may contain arbitrarily many negative replies. Simply replacing all negative tests by free transitions would not justify this conclusion.

## Formal scope

[Splice.lean](Splice.lean) stores both directions of each edge in a transcript. `consistent_merge` excludes contradictory answers given the collision and fixed-edge hypotheses. `small_merge` proves the clique bound at a merge by removing the fixed vertices. `density_budget` checks the arithmetic in (2) from the logarithmic counting inequality. The partition, marginal induction, probability estimates and application to machine states are hand arguments.

Run from the repository root with the pinned Lean 4.19.0.

```sh
cd lean
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/Splice.lean
```

Lean reports no axioms for `consistent_merge`, `propext` and `Quot.sound` for `density_budget` and additionally `Classical.choice` for `small_merge`. Priority and independent review are open.
