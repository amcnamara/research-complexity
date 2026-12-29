# Cost of recovering arbitrary small sets before a shared readout

This graph estimate concerns one circuit with $M$ data inputs, any control inputs and $s$ interface bits, where $`s=o(M)`$. A decoder after the interface may use the controls and the interface bits. Count just the physical binary gates up to the interface. Internal gates may use arbitrary binary truth tables with free signs and unrestricted sharing. No internal linearity, depth, geometric placement or separation of the two input maps is assumed.

**Recovery hypothesis.** For every set of at most $D$ data pins, some fixed control setting makes their values recoverable from the $s$ bits on the full data cube. The setting and decoder may depend on that set. It suffices even that, with other data fixed to suitable constants, these bits yield distinct interface words on all assignments to the selected pins. Assume $`D/(\log M)^2\to\infty`$.

Discard gates with no path to the interface. In the graph of gates structurally reachable from the data, let $u$ count input ports supplied from outside this graph, including raw control pins. The data pins themselves belong to the graph. Count a port at each physical gate, without charging separately for repeated consumers of that gate's output. Unary operations can be absorbed in wires. The following bound charges each retained reachable binary gate once, even if it feeds both the control logic and other computations. Write $g$ for that gate count. Then

```math
g\ge 3M-4s+u-o(M). \qquad (1)
```

Use the actual graph with common topology for all settings. A control-only producer used by many gates can account for many ports, all already included in binary input-slot accounting. Its own cost is outside $g$.

## Counting a set and the owners of its exits together

Make a terminal port for each reachable interface bit, even when it is just an input wire. Write $`s'\le s`$ for the number of ports retained. The remaining interface bits contain no data. Retain parallel wires in the counts. Each nonterminal vertex has at least one successor. For any set of at most $D$ pins, a set of vertices intersecting every path from them to the terminals has cardinality at least that of the chosen set. Otherwise, on fixing all other inputs as in the hypothesis, fewer bits determine a word required to distinguish all their assignments. This also permits cuts through the selected inputs or terminal ports. It is a statement about **one** set under **one** setting.

Define a split by outdegree at least two. Follow each input up to its first split or terminal, with no choice before that stop. Distinct inputs have distinct stops, by applying the cut property to a pair. Let $A$ be the first splits, $`a=|A|\ge M-s'`$. Each has a unique owner, the input whose first split it is. Let $b$ count all other splits. Let $`a_2`$ count members of $A$ with outdegree exactly two.

From each of the two wires of one of these $`a_2`$ vertices, follow the path to its **next** split or terminal. For a set $U$ of these vertices with $`3|U|\le D`$, put in $W$ the next splits in $A$ outside $U$, and put in $H$ the next stops outside $A$. Count distinct vertices. Now select the inputs owning $`U\cup W`$. There are at most $`3|U|`$ of them. Every path from these inputs meets $`W\cup H`$.

* An owner of a vertex in $W$ must first reach that vertex.
* A path starting from the owner of a vertex in $U$ first reaches that vertex. It may stay within $U$ for several next splits. Finiteness and acyclicity force an exit. Its first exit is in $W$ or $H$.

The cut property gives

```math
|U|+|W|\le |W|+|H|,\qquad |H|\ge |U|. \qquad (2)
```

Simply counting the next splits in $A$ as free exits would lose the bound. Selecting their owners pays for them in the same experiment.

## A local graph condition

Make a multigraph on the $`b+s'`$ other splits and terminals. For each of the $`a_2`$ vertices use its distinct next stops outside $A$ as the ends of one edge. If there is just one stop make a loop. There is always at least one by (2). Repeated edges are permitted. Every collection of up to $`\lfloor D/3\rfloor`$ edges touches at least that many vertices.

Here is a finite estimate. Put $`L=\lfloor(\log_2 M)^2\rfloor`$, so $`9L\le D`$ eventually. If $`b+s'\ge M`$ the needed $`a_2\le b+s'+o(M)`$ is immediate. Otherwise this graph has fewer than $M$ vertices. In each component of at most $L$ vertices, the edge count is at most the vertex count. Any extra edge would already give a witness using at most $`L+1`$ edges.

In larger components, two distinct cycles of length at most $L$ have distance greater than $L$. Otherwise their union and a connecting path form a connected graph with two independent cycles on at most $`3L`$ edges. It has more edges than vertices. This includes loops as cycles of length one and parallel pairs as cycles of length two. Balls of radius $`\lfloor L/2\rfloor`$ about one vertex per such cycle are disjoint and have at least $`\lfloor L/2\rfloor+1`$ vertices, since the component has more than $L$ vertices. Delete one edge per short cycle, at most $`2M/L`$ deletions. The resulting large-component graph is simple with girth greater than $L$.

For clarity, the [irregular Moore bound, Theorem 1](https://arxiv.org/pdf/1011.1058#page=1) gives an edge count at most the number of vertices plus $`o(M)`$ here. A direct version follows. If average degree exceeds two, prune degrees zero and one without decreasing the average. On the remaining graph with average degree $d$ start with a uniform directed edge and continue for $`p=\lfloor L/2\rfloor-1`$ further edges, choosing uniformly except for immediate reversal. Each directed edge stays uniform because a vertex of degree $j$ gives each outgoing edge $`j-1`$ equally weighted predecessors. From a fixed starting edge the possible walks have distinct endpoints by the girth bound. Their conditional entropy is at most $`\log_2 M`$. The chain rule and convexity of $`x\log_2(x-1)`$ for $`x\ge2`$ give

```math
\log_2 M\ \ge p\,\frac{\sum_v d_v\log_2(d_v-1)}{\sum_v d_v}\ \ge\ p\log_2(d-1).
```

Thus $`d\le1+M^{1/p}=2+o(1)`$. Restoring the deletions and the small components proves

```math
a_2\le b+s'+o(M). \qquad (3)
```

## Account for every physical gate

Let $e$ be the sum of outdegree minus one over nonterminals. Counting the same wires at both ends gives

```math
M+g+e=2g-u+s',\qquad
e\ge a+(a-a_2)+b .
```

Indeed every member of $A$ contributes at least one, and every member outside its two-wire subset contributes another. Every other split contributes at least one. Consequently

```math
g\ge M-s'+2a-a_2+b+u\ge 3M-4s'+u-o(M),
```

which proves (1). This deduction works with the same gates under all the requested settings. If the graph is redesigned, the count applies anew to that graph whenever it still satisfies recovery.

A circuit in which each data bit first meets a control-only signal in its own binary gate has $`u\ge M`$ if these gates are retained. If they are the sole data routes, singleton recovery guarantees retention. Thus the bound becomes $`(4-o(1))M`$, regardless of internal reuse. Conversely, (1) by itself gives no constant gain when $`u=o(M)`$. The [application and obstruction](products.md) explain why one cannot simply assume the recovery or the port hypothesis for an arbitrary separator.

## Finite checks

[Recovery.lean](Recovery.lean) proves the cardinality inference for (2) and the final arithmetic given the port, split and graph estimates. [cuts.py](cuts.py) checks the first stops and accounting on 2,000 sampled acyclic graphs. It found 71 early pair cuts. For the 1,929 with distinct stops it checked 13,557 sets of one to four two-wire vertices. Direct reachability after deleting $`W\cup H`$ verified the cut each time. In 414 tests $W$ was nonempty. In two, counting that cut only against the original owners would miss the deficiency certified by including the extra owners. These are graph checks with no assumption that the samples actually provide recovery. The all-size graph arguments and the entropy bound are hand proofs.
