# A necessary condition on the separating circuit itself

Use [the selectable paths](routing.md#masks-that-select-comparisons-after-any-cut). Now consider **any** Boolean circuit correct on the promised prints, with free fan-out and access to the entire description. This includes a circuit for the full locality-two problem restricted to these prints. No tensor, probes or choice of auxiliary outputs is required.

For every two disjoint sets $A,B$ of $k$ data positions, the [doubled graph of that circuit](routing.md#a-capacity-test-for-arbitrary-shared-wiring) has capacity **at least $k$** from $A$ to $B$. This holds for every redesign, with no depth bound. For general gates use the stated communication cost at turns. The condition only forces linear size on its own. The family has an ordinary linear-size separator.

To see this, choose the linkage in the printed instance for these two sets and set every selected path mask to one. After pinning the other parameters the required bit is equality of the two $k$-bit words in the induced pairing. This restriction is a full product of promised instances. There is no tree cut to respect in this argument. If one pads to larger vertex lengths, extra zero coordinates in both maps force zero padding on every mutual tail and head. Names and unused fields can all be held constant.

For $`k\ge1`$ a deterministic protocol with a public answer for equality needs at least $`k+1`$ bits. No accepting rectangle can contain two distinct diagonals. At least one further transcript is required to reject. There are at most $`2^b`$ paths in a binary protocol of cost $b$, so $`2^b\ge 2^k+1`$. [Scans.lean](Scans.lean) verifies this step as `decisionCost`, from rectangle closure and a correct public bit, with only `propext`, `Classical.choice` and `Quot.sound`. The [replay](routing.md#boundary-of-the-implication) covers both theorems in the file.

Apply the same gate simulation as for membership. After the exposures only one bit is needed to announce the output. The exposure charge must be at least $k$. The cut argument gives the assertion, including the trivial case $`k=0`$. The same replacement in the [scan proof](routing.md#an-explicit-price-for-fixed-read-orders) gives $`r/(8\cdot 2^{2a})\le6a^2w`$ when $`a\le r/64`$. Hence fixed-order separators themselves need $`\Omega(r\log_2(r/(w+2)))`$ reads when $`w=o(r)`$.

## From capacities to genuinely disjoint paths

The following conversion gives a quantitative circuit consequence using an external graph theorem. Its hypotheses concern gate communication. Neither the conversion nor the theorem is needed for the capacity test or the [direct fixed-depth wire obstruction](wires.md).

Let the circuit have $W$ wires, depth $`d\ge1`$, Boolean gates of arbitrary fan-in $q$ and deterministic split cost $`c_g\le a\sqrt q`$ for constant $`a\ge1`$. Constant gates can be treated as inputs. Use the same conditions for the variant where a Boolean bank produces values for free final affine combinations. In that case we work with its charged wires and depth.

Take two lists of $`n=\lfloor r/3\rfloor`$ data sites each, disjoint for an ordinary separator, or on opposite sides of the zero-history leaf's balanced cut for an observation bank. Define

```math
b=\begin{cases}0 & \text{ordinary separator},\\[0pt]\lceil 6t+\log_2 D+1\rceil & \text{observation bank}.\end{cases}
```

We obtain one acyclic graph with $n$ input and $n$ output terminals, $`O_a(W+r)`$ edges and depth at most $`2d+3`$. Any two $k$-element terminal sets on the respective sides have at least $`k-b`$ vertex-disjoint paths between them in some order. For the ordinary separator this is a superconcentrator. The construction below handles the fact that many flow paths can turn at a single unbounded gate.

### A graph for turns at one gate

For $`q\ge1`$ let $`s=\min(q,\lfloor a\sqrt q\rfloor)`$. There is a depth-five graph with $q$ inputs, $q$ outputs and $`O_a(q)`$ edges that routes any two sets of the same size at most $s$ by vertex-disjoint paths. Put

```math
u=\lceil 8(a+1)q^{3/4}\rceil,\qquad
v=\lceil 8(a+1)\sqrt q\rceil .
```

On the left use two bipartite layers from $q$ to $u$ to $v$, with respective left degrees 12 and $`12+\lceil\log_2 q\rceil`$. In each layer choose independently uniform neighbours with replacement. For $A$ sources, $B$ destinations and left degree $l$, the chance that some $j$ sources land within some $j$ destinations is at most

```math
\binom Aj\binom Bj(j/B)^{lj}
\le \left(e^2(A/B)(j/B)^{l-2}\right)^j .
```

For $`1\le j\le s`$ in the first layer use $`A/B\le q^{1/4}`$ and $`j/B\le q^{-1/4}/8`$. In the second use $`A/B\le2q^{1/4}`$ and $`j/B\le1/8`$. In both cases the expression inside the power is below $`1/4`$. Thus the union over $j$ has probability below one for each layer. Fix layers with Hall's condition through size $s$. Use a reversed copy on the right and a complete bipartite middle between the two sets of $v$ vertices. Matching through successive layers proves the routing property. The cost is $`O_a(q+u(1+\log q)+v^2)=O_a(q)`$. These are auxiliary graphs in a proof, with no substitution for actual gate computations.

### Remove the capacities

Use one forward and one reverse vertex for each original signal, keeping the circuit wires in the forward copy and their reversals in the other. For every gate $g$ attach a fresh turn graph whose input terminals are identified with the forward vertices of its incoming signals and whose output terminals are identified with their reverse vertices. Repeated arguments can name the same signal. Terminals for the full graph are the designated forward input bits and the designated reverse input bits. Unused parts can be trimmed.

Fix any two sets of $k$ terminals. Take integral unit paths in the capacitated graph. Every path turns exactly once, at a gate since the terminal lists are disjoint. Straight passages through a Boolean signal in a given copy use its internal capacity one. At a gate $g$, all turns therefore arrive from distinct forward predecessor signals and leave for distinct reverse predecessor signals. They specify equally many entering and exiting ports, at most $`c_g`$ and at most $q$. Reroute just these turns through the fresh graph, allowing a permutation of their suffixes. This preserves the terminal sets of the flow. It creates no shared vertices, since each side's signal vertices are used at most once and the interiors at different gates are disjoint. Straight paths through $g$ keep the original signal vertices and need no turn graph there.

Each path uses at most $`d-1`$ original wires on either side of a turn and at most five in the turn itself. The full graph has this depth bound as well, since a transition between copies is one-way. Summing the edge counts over gates gives the claimed size. This is a graph property of the original implementation. No restriction is placed on the order in which its values are reused.

## Consequence of a known graph bound

Let $`H=2d+3`$. For $`2b\le n`$ put $`R=\lfloor n/\max(1,2b)\rfloor`$. Subdivide edges to make a layered graph of depth $H$ with inputs first and outputs last. A topological longest-path layering suffices, moving designated sinks to the last layer and using private subdivisions. This costs at most $`O_a(H(W+r))`$ edges. For each integer $`n/R\le k\le n`$, independent uniform $k$-sets have inclusion probabilities $`k/n`$ and at least $`k/2`$ vertex-disjoint paths even in the worst case.

This meets [Drucker and Li, Definition 4.1 and Theorem 4.3](https://arxiv.org/pdf/2402.00378v1#page=17) with parameters $`(1/2,1,1/R)`$. Using their explicit dependence on depth gives

```math
H(W+r)=\Omega_a\bigl(2^{-H/2}\, n\,\lambda_H(R)\bigr).
```

Here [their Definition 2.1](https://arxiv.org/pdf/2402.00378v1#page=7) sets $`\lambda_1(x)=\lfloor\sqrt{x}\rfloor`$, $`\lambda_2(x)=\lceil\log_2 x\rceil`$ and $`\lambda_j`$ for $`j\ge3`$ to the number of iterations of $`\lambda_{j-2}`$ to reach at most one. For fixed depth and $`b=o(r)`$ this implies $`W=\Omega_{a,d}(r\lambda_H(R))`$ since $R$ diverges. At fixed depth one may use their Theorem 4.2, credited to Pudlák, in place of Theorem 4.3. The variable-depth inequality above relies on the cited external theorem. This is a hand reduction with no formal verification of the graph conversion or the imported bound.

Thus a correct single output can already force substantial connectivity, even when the input print contains many irrelevant constants and the output circuit can be entirely replaced. The graph bound gives a superlinear price relative to $r$ for the specified shallow gates. It permits polynomial size and, at general depth, is consistent with the linear circuit used to define the family.
