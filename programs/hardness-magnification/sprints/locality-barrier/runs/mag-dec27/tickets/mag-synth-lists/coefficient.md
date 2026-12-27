# The leading list cost with nonlinear internal gates

**SYNTH · strengthening of [the packing bound](lower.md).** Use the same paid square slice and the same notation. In particular $W$ counts raw pins including repeats, $`q=O(N/B)`$ counts prefix gates, $`m_2`$ counts untapped positions with at most two direct prefix readers, and $`b_0`$ is the base-two log of the positive list at $`f(0)`$. Only the **carried map** $f$ needs to be affine. Every physical reader may be an arbitrary Boolean function of raw inputs and earlier answers.

For any fixed $`\delta\gt0`$,

```math
 W\le(4-\delta)N
 \quad\Longrightarrow\quad
 b\ge b_0\ge(8-o(1))n\log^2 n .
 \qquad (1)
```

A finer statement, with $`D=m_2 B/N`$, is

```math
 \frac{D}{n\log n}\longrightarrow\infty
 \quad\Longrightarrow\quad
 b_0\ge (2-o(1))n\log n\log D .
 \qquad (2)
```

Indeed [the separate suffix charge and degree count](lower.md#charging-the-suffix-and-counting-low-reader-degrees) give $`m_2=\Omega(N)`$ under (1)'s pin hypothesis. Then $`\log D=(4+o(1))\log n`$. The proof of (2) does not use the suffix.

The idea is to find a large graph where all short even edge sets give differences in the affine kernel. This is automatic for endpoint parity readings. It takes an argument for nonlinear readers that also receive earlier answers. We use different auxiliary input changes to analyze different gates, and a common base input to deduce a collision of the actual network.

## The graph

Take $`t=(2-o(1))n\log n`$ as in [the paid ball (2)](lower.md#a-paid-ball-of-near-maximal-radius). Every word with weight at most $t$ is positive. Write $`f(x)=Mx+c`$ over the binary field. We may assume $`b_0\le 10n\log^2 n`$, since otherwise (2) already holds by $`D\le B`$.

Choose a maximal disjoint family of nonempty supports of size at most three whose indicators belong to $`\ker M`$. There are at most $`2^{O(\log n)}`$ members. Indeed if the number $p$ is at least $`r=\lfloor t/3\rfloor`$, then $`b_0\ge r\log(p/r)`$ by [the disjoint sum argument (5)](lower.md#from-separate-excesses-to-one-list). Delete all their positions. Among the remaining positions there is no such kernel vector. In particular single flips change the label, and distinct single flips at the same input give distinct labels.

Keep only untapped positions with exactly two distinct direct readers. This costs at most $`q+1`$ additional positions among the low degrees. Otherwise there are two positions with the same sole reader, or two with no reader. They give a collision on a two-bit cube by the transcript argument in [the packing proof](lower.md#from-separate-excesses-to-one-list). Three positions with the same two readers would give the analogous contradiction on three bits.

Regard each surviving position as an edge between its readers. Retain one of each parallel pair, and orient from earlier to later in a topological order of the gates. Color the vertices with two colors and retain only edges going from the first color to the second. Some coloring retains at least a quarter by averaging. The result is a **simple** bipartite graph with $`\Omega(m_2)`$ edges on at most $q$ vertices, since $`m_2/q=\Omega(D)`$ when $`q\gt0`$ and the polynomially many discarded positions are negligible. The case $`q=0`$ would already contradict the bound on $`b_0`$. Call the two parts sources and sinks. These names refer only to the two raw readers. Between them or around them, the DAG can have arbitrary additional gates and paths.

## Two kinds of changes

Write $E$ for the edge set so obtained. Use a uniform base $x$ on the cube with all other positions zero. Denote flipping edge $e$ by $`x+e`$. The **history** at a gate means the ordered answers of all strictly earlier gates. For a gate at a fixed base, a local change means evaluating it on the modified raw inputs with its history held at the base values. If the same position supplies several pins there, they are all changed together.

### First reader

For $`e=uv`$ from source $u$ to sink $v$, let $`A_e(x)`$ be the event that flipping $e$ leaves the answer of $u$ unchanged. Its history is unaffected because $u$ is the first reader. Write $`\alpha_e=\Pr[A_e(x)]`$. Then

```math
 \sum_{e\in E}\alpha_e\le q .
 \qquad (3)
```

For fixed $x$ and $v$, at most one incoming edge has this event. Otherwise take two such single flips separately. Each leaves every answer before $v$ unchanged. Each must toggle $v$, since otherwise all answers and taps would be unchanged despite a nonzero column of $M$. Thus both give the same new answer there and then the same answers everywhere, contradicting distinct columns. This proves (3) by averaging.

### Second reader

At each nonempty source $u$, sort the incident edges by their sinks' occurrence in the gate order. There are no ties. Keep the first $`\lfloor\deg(u)/2\rfloor`$ as candidate edges. From the remaining edges choose one reserve $`g=g(u)`$ minimizing $`\alpha_g`$. Let $C$ be the candidate set. The number of candidates is at least $`(|E|-q)/2`$, and

```math
 \sum_{e=uv\in C}\alpha_{g(u)}\le\sum_{g\in E\setminus C}\alpha_g .
 \qquad (4)
```

For a candidate $`e=uv`$, consider changing $x$ to $`x+e+g(u)`$. Call this a success at $v$ if the entire history at $v$ is unchanged and the answer at $v$ toggles. Write $`\beta_e`$ for failure probability. We claim

```math
 \sum_{e\in C}\beta_e\le 2q.
 \qquad (5)
```

The joint change at the first reader $u$ cancels unless $`A_e(x)`$ or $`A_g(x+e)`$ holds. Both correct toggles at $u$ would cancel. The second event has probability $`\alpha_g`$ since translation preserves the cube. When cancellation holds, no answer before $v$ changes, since the second reader of $g$ occurs strictly after $v$.

For each $`x,u`$, at most one candidate can both cancel at $u$ and leave its own $v$ unchanged. Indeed two such candidates give two inputs $`x+e+g`$ and $`x+e'+g`$ with exactly the original transcript up to, but excluding, the second reader of $g$. At this reader both changes supply exactly the same raw inputs and earlier answers. After it there is no remaining direct reader of any changed coordinate. All answers and taps would coincide. The two inputs differ by $`e+e'`$ and their labels are distinct. Thus the summed probability of this last type of failure is at most $q$. Summing all types gives (5) by (3) and (4).

This is why the reserve is selected on the later side. A separate test of a sink with its incoming answers artificially frozen would not by itself justify repeating such tests on several bits.

### Simultaneous even supports

Discard candidates with $`\alpha_e+\beta_e>1/(2t)`$. At most $`6tq=o(m_2)`$ are discarded by (3), (5) and the assumption on $D$. Call the remaining graph $G$.

Fix **any** even edge set $S$ in $G$ of size at most $t$, meaning each vertex is incident to an even number of its edges. We prove

```math
 M{\bf 1}_S=0 .
 \qquad (6)
```

At each vertex separately, start at the same random $x$ and process its incident edges from $S$ in a fixed order.

* At a source, flip each edge singly. Each step keeps that source's history fixed and toggles its answer except on an event of probability $`\alpha_e`$.
* At a sink, for each incoming edge $e$ of $S$ flip $e$ together with its reserve. Each step keeps this sink's history fixed and toggles its answer except on an event of probability $`\beta_e`$. The reserve is never a raw input of this sink.

Every intermediate base, before conditioning on any success, is a fixed translation of the same uniform $x$. The sum of all the failure probabilities over these tests is at most $`\sum_{e\in S}(\alpha_e+\beta_e)\le1/2`$. Thus some single base works for all vertices' tests. At each tested vertex the final local raw inputs are precisely those induced there by flipping $S$ alone, and its history has stayed fixed. Its answer returned to the initial bit by evenness. Other gates directly read no changed position.

Now evaluate the **actual** input $`x+{\bf 1}_S`$, with no reserves flipped. In order, each gate has its old history by induction and hence its old answer by the local tests. The taps are unchanged. We have proved a collision of $f$. Since $f$ is affine on the full cube, (6) follows. The successful base may depend on $S$ and need not be positive. No common base for all supports is required.

## Many even supports with small weight

The graph $G$ has $`\Omega(m_2)`$ edges on $`O(N/B)`$ vertices. Delete low-degree vertices until the minimum degree is at least $`cD`$ for a fixed sufficiently small $`c>0`$. A nonempty core survives by the edge budget for deletions.

From any root let $`U_i`$ be the ball of radius $i$ in the core. Some $`i\le n`$ satisfies $`|U_{i+1}|\le2|U_i|`$, since there are at most $N$ vertices. The edges inside $`U_{i+1}`$ number at least $`cD|U_i|/2\ge cD|U_{i+1}|/4`$. Reserve a breadth-first tree of this ball, deleting only its edges. The remaining graph still has a subgraph of minimum degree at least $`cD/8`$ by another round of vertex pruning for large $D$.

Fix a starting vertex in this subgraph and take simple paths of length $`a=t-2(n+1)`$. There are at least $`(cD/8-t)^a`$ choices since the graph is simple. Close each path by the unique path in the reserved tree between its endpoints. The tree path has length at most $`2(n+1)`$. Even if vertices are shared, the edge sets are disjoint, so the union is even and has at most $t$ edges. The union determines the original path by removing all tree edges and using the fixed start. These are distinct elements of the positive list at $`f(0)`$ by (6) and the paid ball. Hence

```math
 b_0\ge (t-2n-2)\log(cD/8-t)
       \ge (2-o(1))n\log n\log D.
```

This proves (2) and therefore (1). For example the coefficient in (1) becomes $`2(4-a)-o(1)`$ if instead $`m_2=\Omega(N/n^a)`$ for fixed $`0\le a\lt3`$. For smaller densities [the disjoint packing estimate](lower.md#evaluating-the-tradeoff) still applies.

**Limits.** This proof uses affinity on all inputs. Its common-base test would give just a collision somewhere without translation of that collision to zero. The proof does not require a linear implementation, free projections, a list output, a particular arity for internal compression beyond the count constraint, or a bound on query nesting.
