# Recombining paths one transition at a time

**PROOF · candidate lemma.** The [earlier recursion](../logic-proof-rereads/splice.md) needs many parts to pay for its depth. Here the allowed number of state bits grows proportionally to the number of parts times the label length, even with repeated probes of either sign. The point is to repartition the **original** successful paths at every cut. A random walk through these partitions preserves the uniform distribution at every step.

## Statement

Let $s,k$ be positive integers and $d,w$ nonnegative integers. Put $`K=2^{2s}`$ and $`T=2^d`$. There are $k$ parts of $K$ vertices each. A vertex includes its part. For $`x\in[K]^k`$, let $`G_x`$ have exactly the edges among the vertices $`(r,x_r)`$, one from each part. Call these the vertices selected by $x$.

Take a layered nondeterministic program with $T$ transitions along each full path, at most $`2^w`$ states per layer, common source and accepting sink. Each transition is unconditional or requires a specified answer to one query of an undirected edge between different parts. Labels may repeat. A path must be realizable by one graph. All other information, including any answers independent of the graph, can be hardwired. The model allows arbitrary nonuniform transition relations and adaptive probes.

**Lemma.** If

```math
 s\ge 2d+4,\qquad sk\gt w+6s,
```

and the program rejects every graph without a clique of size $k$, then the fraction of $x$ on which it accepts $`G_x`$ is **strictly less** than $`1/K`$.

In particular let $`s=a^2`$, $k=a$ and $`d=O(a)`$. Every $`w=O(a^2)`$ satisfies the hypotheses for large enough $a$. The prior sufficient condition $`k\gt 2+d(2+d(w+2s))`$ would fail already for $d=a$. This improvement lets a proof expose its labels in just $`O(a)`$ scans.

## Partition anew at each cut

Suppose $`|S|\ge K^{k-1}`$ vectors are accepted. Choose one successful path per vector in $S$. At each of the $T+1$ cuts separately, group $S$ by the chosen path's state at that cut. In each group perform the following operation repeatedly while the remainder has size at least $`|S|/(2^w K)`$.

1. Start with the whole current remainder and no fixed coordinates. While any unfixed coordinate has a value with frequency greater than $`2^{-s}`$, restrict to that value and fix that coordinate. Compute each frequency in the current restriction.
2. Save this final block, with its set $F$ of fixed vertices. Remove exactly the block from the remainder. Start the next extraction afresh.

Turn leftover vectors into exceptional singleton blocks fixing all coordinates. Their combined mass at this cut under the uniform law on $S$ is at most $`1/K`$. In **every** block, under its uniform law, any vertex outside $F$ has selection probability at most $`2^{-s}`$. This includes wrong values in fixed coordinates. In an ordinary block of size $N$ with $`f=|F|`$,

```math
 2^{2s(k-1)-w-2s-sf}\le \frac{|S|}{2^w K}\,2^{-sf}\le N\le K^{k-f},\qquad sf\le w+4s.
```

The saving comes from paying the state and exceptional-mass costs once in this inequality. The partition is a one-coordinate version of the [density restoration in Göös, Pitassi and Watson, Section 3.3, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=6). No independence within a vector is used.

## A path with compatible answers

Index steps by $`0,\ldots,T-1`$ and denote the block of $x$ at cut $i$ by $`B_i(x)`$. Choose $`X^0`$ uniformly in $S$. To get $`X^i`$ for $`1\le i\lt T`$, draw uniformly from $`B_i(X^{i-1})`$, using fresh randomness. Take the original step $i$ of $`X^i`$. The two original paths on either side of cut $i$ share their state there. Thus these transitions chain from source to sink, pending consistency of probe answers. Denote the visited block's fixed vertices by $`F_i`$, also using the original start and end blocks at the exterior cuts.

Each step vector is uniform on $S$. Indeed at cut $i$ a block of size $N$ is reached with probability $`N/|S|`$ and each of its members then has probability $`1/N`$ conditionally. More strongly, the internal transition kernel is symmetric, equal to $`1/N`$ within the same block and zero across different blocks. The probability of any supported vector sequence is

```math
 \frac1{|S|}\prod_{i=1}^{T-1}\frac1{|B_i(X^i)|}.
```

It is unchanged when generating the sequence from the right using the partitions in reverse order. Thus, given all vectors on **either** side of an internal cut, the immediately adjacent vector on the other side is uniform in the known common block. We never condition this law on success at other cuts.

Discard trajectories using any exceptional block. Also discard the following bad events, bounding all probabilities under the original law. For **ordered** steps $`i\ne j`$ let $c=i+1$ if $j\gt i$ and $c=i$ otherwise. An endpoint $v$ of a probe at $j$, **of either sign**, is selected by $`X^i`$ but lies outside $`F_c`$. Condition on the entire side of cut $c$ containing step $j$. The endpoints and the block are then known. By the adjacent uniform law the probability is at most $`2^{-s}`$ per endpoint. Unconditional steps contribute no endpoints. The total discarded probability is at most

```math
 (T+1)/K + 2T(T-1)2^{-s}\lt 1.
```

Indeed the second term is at most $`1/8`$ and the first at most $`2^{d+1-2s}`$. Fix a surviving trajectory. If $`X^i`$ selects $v$ and step $j$ mentions it, then **every** cut between $i$ and $j$ fixes $v$ and $`X^j`$ selects it. For distinct steps the first cut must fix it by event avoidance. The adjacent vector therefore selects it too. Repeat toward $j$ with the same distant mention, even if the intervening steps never probe $v$.

Form a graph from exactly the positively queried edges. A negative query of any such edge would select both endpoints in its own vector by propagation from a positive occurrence. Its original answer in that planted graph would be positive, impossible. Thus the graph realizes the stitched path. This argument needs propagation in both directions, since the negative answer may come first.

## Bounding the resulting clique

Consider any clique with at least two vertices in this graph. Every vertex occurs positively. Choose a vertex whose first positive occurrence $j$ is latest among them. Any other clique vertex occurred by $j$ and occurs together with this one at some step at or after $j$. If it is absent from the positive endpoints of step $j$, it occurs strictly before and strictly after $j$. Propagation forces it into $`F_j`$. Thus the whole clique is contained in those at most two endpoints and $`F_j`$. Its size multiplied by $s$ is at most $`w+6s\lt sk`$. This contradicts rejection of all graphs without a clique of size $k$ and proves the lemma.

[Mixing.lean](Mixing.lean) proves the deterministic propagation, the exclusion of a conflicting answer and the clique size bound under the local avoidance hypotheses and a fixed-set size bound. Use the two endpoints as the positive list on a hit, the empty list otherwise, and extend by empty events outside the path. The list of a clique of size at least two has the required first occurrences. Pinned Lean reports `propext`, `Classical.choice` and `Quot.sound` for `signs` and `cliqueSize`. Extraction, sampling, inequalities and the reduction to this abstraction are hand proofs. Randomness serves only to establish existence over finite sets.
