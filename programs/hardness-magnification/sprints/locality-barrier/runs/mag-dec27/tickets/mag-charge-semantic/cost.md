# A joint gate bound with a cap on each block

**Candidate for cost.** Under the [semantic exterior parity and fixed-completion hypotheses](parity.md), the union of the observed signals' ancestors in a single binary DAG costs

```math
S\ge 3N-4(d+u)-O(N/\sqrt n)
\qquad (4)
```

when $`d=o(N)`$. Here $`N=2^n`$, the exact inner cutoff is $`n^2`$ paid De Morgan gates, $d$ is the listed width, and $u$ counts the polynomially many uncovered rows. Thus $`S\ge(3-o(1))N`$ without a physical stop, even for a joint vector that fails to determine the decision. No unrestricted decision lower bound of this size follows.

## A general capped face inequality

Let $C$ have $N$ inputs partitioned into $L$ blocks of $B$ bits, $D$ outputs and $S$ binary gates with unrestricted sharing and depth. Let $`n\ge1`$, and let $`t,\ell,K`$ be integers with $`\ell\ge2`$, $`K\ge1`$ and $`R=9\ell\le t\le B`$. If

```math
3N-S-4D-1\ \ge\ \frac{nN}{\ell-1}+\frac{3BR(K-1)}{t-R+1},
\qquad (5)
```

there is a set $I$ of at most $`RK`$ inputs, at most $t$ per block, so that for **every** fixing of the others, $C$ has at most $`2^{|I|-K}`$ possible values. In fact there is a set of at most $`|I|-K`$ vertices meeting every path from $I$ to an output. It depends only on the circuit topology and the partition.

This adapts [Yifan Zhang, *Sparse Injection and the 2N-to-3N Phase Transition in Boolean Circuit Complexity*, v1, Sections 3–4, especially Theorem 4.6, p. 12](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12). That theorem fixes the **total** number of free coordinates. At total size $t$ its loss is far too small to pay $L$ bits, and at a larger size the coordinates might concentrate in one block. We reapply the one-loss construction to eligible sources and combine actual cuts in the original DAG. The following derivation includes the graph facts used.

### One batch on a specified set of eligible inputs

Attach a separate sink to each output, including repeated wires. Prune gates with no path to a sink, keeping $S$ as an upper bound. Leave every other wire in place, including wires from ineligible inputs. Let $A$ count a specified set of eligible inputs. Suppose

```math
3A-S-4D-1\ge \frac{nN}{\ell-1}.
\qquad (6)
```

We find at most $R$ of them with a vertex cut smaller by at least one. A cut may include sources and sinks. All arguments concern directed paths in the original pruned DAG with sinks.

Keep every branching input or gate (outdegree at least two, counting multiplicity) and every sink. Follow each exit of a branching vertex through vertices of outdegree one to its next kept successor. Merged paths may give repeated successors. Each useful eligible input has a unique first kept vertex, called its owner, possibly the input itself. Every path from that input to a sink goes through the owner. If an eligible input is unused, take it with the empty cut. If two eligible inputs have the same owner, take the two with that one vertex as cut.

Otherwise the $A$ owners are distinct. Let $a$ of them be sinks and $`b=A-a`$ be branching vertices. Let $r$ count **all other** branching inputs and gates, including those owning only ineligible inputs. Let $E$ be the sum of outdegrees above two at branching vertices. Counting outgoing wires of every useful raw input and gate against the available gate and sink pins gives

```math
b+r+E\le S+D-A.
```

Indeed each eligible input and each remaining gate spends at least one exit. A branching ineligible input has enough exits for its branching surcharge even though its first exit was omitted. Constants can be ignored as sources. With $`S'`$ remaining gates the total is bounded above by $`2S'+D`$ and below by $`A+S'+b+r+E`$. This is where binary fan-in is used.

Call an owner among the $b$ light if it has exactly two exits. Build an undirected multigraph on the $r$ other branching vertices, the $D$ sinks and one dummy $`\star`$. A light owner labels one edge joining its two kept successors, replacing any successor among the $b$ by $`\star`$. Keep all loops and parallel edges. For the numbers $e,v$ of edges and vertices,

```math
e\le A\le N,\qquad
e-v\ge b-E-r-D-1\ge 2b+A-S-2D-1\ge 3A-S-4D-1.
\qquad (7)
```

Only the $E$ excess exits can make owners heavy. A vertex that lost its eligible input when a block was filled is now an **explicit endpoint** among the $r$ or a sink. Deleting that vertex with all incident edges could cost an unbounded number of incoming paths after contraction. Inequality (7) charges at most three units per excluded input against the original lower estimate, regardless of this indegree.

### A small set with more edges than endpoints

Assume $`e\le N`$ and $`e-v\ge nN/(\ell-1)`$. Iteratively remove vertices of degree at most one. The excess cannot decrease. The remaining graph has $`e'\le N`$ edges, $`v'\lt e'`$ vertices and minimum degree at least two, with each loop counting twice.

Orient each edge both ways, with two inverse darts even for a loop. Start with a uniformly random dart and at each step choose uniformly among the continuations other than its inverse. Every dart stays uniform since a dart leaving a vertex of degree $j$ can be reached from exactly $`j-1`$ darts with conditional probability $`1/(j-1)`$ each. With $`j_x`$ the degrees, the base-two entropy of a walk of length $`\ell`$ is

```math
\log_2(2e')+(\ell-1)\sum_x\frac{j_x\log_2(j_x-1)}{2e'}
\ \ge\ \log_2(2e')+(\ell-1)\frac{e'-v'}{e'}
\ \ge\ \log_2(2e')+n.
```

The first inequality uses $`j\log_2(j-1)\ge j-2`$ for integral $`j\ge2`$. Thus there are at least $`2e'N\gt 2(v')^2`$ distinct walks. Three distinct ones share an ordered pair of endpoints.

Their edge union is connected and has more edges than vertices. Otherwise it is a tree or has only one cycle, allowing a loop or a parallel pair as the cycle. A walk without immediate reversal in a tree is the unique simple path. In the one-cycle case, a walk using the cycle must follow the unique entrance and exit tree paths and one of two orientations along the cycle. The length fixes the number of cycle steps. If a walk avoiding the cycle edges is possible, its endpoints are in one attached tree and its length is strictly shorter than any walk via the cycle. Hence at most two such walks of the same length can coexist, including for equal endpoints. This is the three-walk argument in [Zhang, Lemma 4.3, pp. 8–9](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=9), following [Hsieh, McKenzie, Mohanty and Paredes, Appendix A, proof of Theorem 7.4](https://arxiv.org/pdf/2302.01212#page=37). The union has at most $`3\ell`$ edges.

### Lifting the edge set to a cut

Let $U$ be the light owners labelling those edges. Among their actual kept successors, let $P$ be all explicit endpoints (other branching vertices and sinks), and $W$ the branching owners **outside** $U$ represented by the dummy. The other successors are in $U$. Thus

```math
|P|\le |V(U)|\lt |U|,\qquad |W|\le 2|U|.
```

Select the eligible input of each owner in $`U\cup W`$. There are $`p=|U|+|W|\le9\ell`$ distinct such inputs. Every path from one of them reaches its owner. Starting in $W$ already hits the cut, and a path in $U$ must eventually leave $U$ for $P$ or $W$, since the DAG is finite and acyclic and no member of $U$ is a sink. Consequently $`P\cup W`$ is a cut of size at most $`p-1`$. This pays for distinct actual successors even if a single dummy stood for many. Edges merely redirected to that dummy remain real paths in this argument.

### Enforcing the cap and adding losses

After $j$ batches retain the union of their inputs $`I_j`$ and the union of their cuts $`J_j`$. Make used positions ineligible. Also make a whole block ineligible if it already contains at least $`t-R+1`$ used positions. The next batch can then fit entirely within any one eligible block if needed. With $`F_j`$ the ineligible set,

```math
|F_j|\le \frac B{t-R+1}|I_j|\le\frac{BRj}{t-R+1}.
\qquad (8)
```

Indeed a block with $i$ positions used excludes either $i$ or $B$, and in both cases excludes at most $`Bi/(t-R+1)`$. At every $`0\le j\lt K`$, (5) and (8) imply (6) with $`A=N-|F_j|`$. Recompute the owner classification on the same graph. The new inputs are disjoint from earlier ones, so induction gives

```math
|I_j|\le Rj,\qquad |J_j|+j\le |I_j|.
```

The second inequality only uses subadditivity for the cut union. The cuts can overlap, and a previously selected input can later be an explicit endpoint. Every cut still meets the required paths because no pins were substituted and no wires were simplified. Merely bounding the output images on separately fixed faces would not justify this addition.

Finally take $`I=I_K`$. Fix the outside of $I$ arbitrarily. Two assignments with identical values on $`J_K`$ have identical outputs, since a differing sink would trace back through differing predecessors to a differing source by a path avoiding the cut. At most $`2^{|J_K|}`$ outputs are possible. This proves (5)'s conclusion.

## Applying the inequality

Use the augmented physical vector from [the parity calculation, (2)–(3)](parity.md#from-one-block-to-one-face) with $`D=d+u`$. Choose

```math
K=L+1,\qquad t=\lfloor n^2/32\rfloor,\qquad
\ell=1+\lceil\sqrt{nt}\rceil,\qquad R=9\ell.
```

Eventually $`R=o(t)`$ and $`t\le B`$. If (5) held, fixing all outside bits to zero would give at most $`2^{|I|-L-1}`$ output vectors, contradicting the $`2^{|I|-L}`$ lower bound. Hence, using $`BL=N`$,

```math
S\gt 3N-4D-1-N\left(\frac n{\ell-1}+\frac{3R}{t-R+1}\right).
\qquad (9)
```

The parenthesis is $`O(\sqrt{n/t})`$, proving (4). More generally, any physical map with image at least $`2^{|I|-L}`$ on every such zero-based face satisfies (9) when the displayed batch size fits. No blockwise gate partition, decoding circuit or addition across layers is used.
