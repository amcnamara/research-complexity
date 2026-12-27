# Counting extra uses of intermediate results

[Kernel](kernel.md) · [Single wire cut](size.md) · [Terminal ambiguity](ambiguity.md)

Here is a stronger physical bound than (10). Keep the same two-rail monotone circuit with binary gates and arbitrary fan-out. No structural assumption on the law is needed beyond uniform projections through order $K$. Remove unused vertices. Write $g$ for the number of binary gates and count each wire to an input port of a gate once, even if another port has the same supplier. Put

```math
e=\sum_{v\ {\rm binary\ gate}}\max(0,\mathrm{fanout}(v)-1).
```

This counts only **extra uses of intermediate results**. All references to input rails and constants are free in $e$. Let $`\beta\gt0`$ be rejection probability on an independent uniform word with a uniformly chosen mask of size $h$. Put $`Q=\log_2(\beta/\Delta^2)`$ with $`\Delta`$ from the [kernel bound](kernel.md). If $`\Delta=0`$ positive rejection is impossible by unfolding. Otherwise

```math
Q\le O\left(1+\frac{e}{\log_2(e+2)}\right)+\log_2(2g+2).
\qquad (20)
```

In particular, if $K,h$ are positive constant fractions of $N$, and $`\beta`$ is bounded below by a constant or even $`2^{-o(N)}`$, then $`Q=\Omega(N)`$ using (3) and the indicated weights. Either $`g=2^{\Omega(N)}`$ or $`e=\Omega(N\log N)`$, in the sense that for each sufficiently large instance at least one of the two bounds holds with uniform constants. Thus **every** such circuit needs $`\Omega(N\log N)`$ physical gates since $`e\le2g`$. For subexponential size the lower bound applies directly to $e$. The desired exponentially small adaptive acceptance implies the rejection premise.

## Using an adaptive pebbling strategy without losing the direction of disagreement

Use the two-person game of [Dymond and Tompa, section 2 and Lemma 1, printed pages 2–3](https://cs.uwaterloo.ca/research/tr/1983/CS-83-08.pdf#page=4). Orient edges from suppliers to users. A challenger starts at the output. In each move the pebbler marks a set of vertices permanently. The challenger may stay or switch to one of the **newly** marked vertices. The pebbler wins when all immediate predecessors of the challenge are marked at the beginning of a pebbler turn. Cost counts total placements. Their graph lemma gives a strategy of cost $`O(m/\log(m+2))`$ on any bounded-indegree DAG of $`m\ge1`$ vertices, against any challenger. We use the graph lemma alone. A general Boolean depth simulation that could introduce negations would not by itself justify the monotone conclusion.

A public strategy of cost $b$ yields a protocol using at most $2b$ bits for any binary monotone circuit on that graph, even when its source vertices are values of further subcircuits. Maintain the **first** directional discrepancy among the output and all vertices marked so far, in a public topological order starting at the sources. The output starts true for Alice and false for Bob. At each move both parties send their truth bits on the new marks. The new earliest discrepancy is either the old one or on a new mark, exactly a legal challenge. At the end it must be a source. Indeed a discrepancy at any other monotone gate would force an earlier one at a supplier and all its suppliers would already be marked. The protocol identifies the source publicly. In particular this simulation also works on a public DAG of arbitrary monotone local maps, with indegree entering the graph bound.

On the whole circuit there are at most $2g$ used sources if $`g\ge1`$. This already gives $`Q=O(1+g/\log(g+2))`$ by (2). The adaptive choices of challenges use exchange of the values of public vertices alone. There is no factor for communicating vertex names.

## Compressing all the private formulas

Call a binary gate shared if its fan-out is at least two. Designate the shared gates and output as roots. For each such root display its formula down to original sources and references to other shared gates, stopping at every such reference. A nonshared internal vertex is displayed at most once in the family, since it has a unique user. The total number $r$ of reference occurrences is the sum of shared fan-outs, at most $2e$. There are at most $e+1$ roots. Formulas with no references can immediately be used as single source vertices in the public game. Each has at most $g+1$ leaves.

For a displayed formula with $`j\ge1`$ reference occurrences retain the paths from its root to those occurrences. There are $j-1$ binary branching vertices. Compress every maximal chain of unary steps in this retained tree, including the possible chain above its first branch. Its original side subtrees are private formulas with no references. With the value $z$ at its lower end, the chain computes a monotone function $f(z)$ for each setting of the original rails. Use

```math
f(z)= f(0)\lor(z\land f(1)).
```

The two formulas $`f(0), f(1)`$ depend only on original sources, each with at most $g+1$ leaves. Treat each as a single new public source. The identity is pointwise by $`f(0)\le f(1)`$, even if a rail occurs in many side subtrees. There are at most $2j-1$ chain locations, counting the possible initial one, so the public graph uses $O(j)$ vertices here. Keep all references to a shared output attached to one copy. The resulting public graph is acyclic with binary fan-in and $O(1+e)$ vertices including the new sources.

Apply the protocol to this graph. It reaches a private formula with a discrepancy. Use the ordinary monotone formula descent in just that formula. Each of the at most $`2^{2b}`$ first-stage transcripts can be refined into at most $g+1$ rectangles, all with a valid rail. This yields (20) with room to spare. There is no payment for unfolding large private formulas on every visit. On a zero-gate circuit the single-source conclusion holds directly.

## Further consequences

**Distinct sites of reuse.** If there are only $a$ shared gates, mark them and the output. Split by the earliest discrepancy among those marked vertices as in the [single-cut calculation](size.md#cutting-wires). There are fewer than $`2^{a+1}`$ prefix classes. The formula from that root down to the next marked vertices has at most $g+1$ leaves and an earlier marked vertex cannot be a discrepancy. Hence

```math
Q\le a+1+\log_2(g+1).
```

For subexponential size at least $`\Omega(N)`$ distinct internal gates must be shared, in addition to the total excess fan-out in (20).

**Long wires or many gates.** Assign any integer levels strictly increasing along internal wires. Ignore wires from inputs. Write $`\ell_v`$ for the largest level difference to a user of binary gate $v$, taking zero at the output. For every positive integer $b$,

```math
Q\le b+1+\sum_v\min(1,\ell_v/b).
\qquad (21)
```

Indeed cut internal wires crossing a boundary between blocks of $b$ consecutive levels with a common random offset. Each supplier is marked for removal with probability $`\min(1,\ell_v/b)`$, since the longest of its intervals includes the others. Some offset costs at most the expected number of suppliers. A residual path has at most $b$ gates plus one original source. Apply the distinct-supplier bound of the single-cut calculation. Taking $`b=\lfloor Q/2\rfloor`$ for large $Q$ gives $`\sum_v\min(b,\ell_v)=\Omega(Q^2)`$. Thus if every internal wire spans at most $u$ levels, $`gu=\Omega(N^2)`$ under the linear assumptions. In particular circuits with adjacent internal layers require quadratic size, allowing arbitrary input injection.

**Modules.** The adaptive game composes along a path of a public acyclic graph of modules. Use one output per module and count as local sources all its incoming values. If module $j$ has $`m_j`$ vertices including those sources and bounded fan-in, follow just the incoming value found by its protocol. Then

```math
Q\le O\left(\max_{\text{module paths }P}
\sum_{j\in P}\frac{m_j}{\log_2(m_j+2)}\right).
```

Earlier modules can be used by arbitrarily many later modules. This follows by concatenating protocols, since all steps preserve the discrepancy and all choices of the next module are public from the transcript. One may also stop at modules with low-rank nonnegative assignments and pay the log of their maximum rank sum using (16) in the [ambiguity argument](ambiguity.md).

**Original comparison.** For the [bounded-arity mask conversion](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md), keep separate private formula copies at sinks, and keep wires or constants at internal nodes as needed. If the purported easy graph has polynomial size and the comparison problem takes exponential size, the converted circuit satisfies the linear hypotheses. Hence the graph has $`\Omega(N\log N)`$ physical vertices. Its extra uses are also $`\Omega(N\log N)`$. To see the latter assertion count extra child references in the original direction from parent to children. Each private sink formula is used only through its root. Each internal node uses each original child occurrence at most once, so before simplifying wires and constants the number of extra uses of computed vertices is at most the graph's extra child references. Suppressing a one-input wire with $k$ users increases the supplier's fan-out by $k-1$ and removes that wire's excess, so it cannot increase the total. Removing unused branches does not increase it either.

These costs leave open polynomial circuits with sufficiently many shared intermediate computations. None of the graph simulations treats a common history as a rectangle.
