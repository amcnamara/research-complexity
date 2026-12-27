# One isolate gives an exact square clock at degree three

CLOCK · [clock, symmetry and endpoint](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes.** For every finite nondeterministic blank machine $M$, effectively produce one sentence $`\theta_M`$ of ordinary first-order logic with equality, two reusable names, simple undirected adjacency and a first-vertex singleton. Also produce a positive integer $`c_M`$. Under maximum degree at most three the positive sizes admitting a graph with exactly half the first vertices satisfying the sentence are precisely

```math
 \{F_M(t): t\text{ is a legal accepting time of }M\},
 \qquad F_M(t)=2c_M(t+1)^2 .
```

Each start is evaluated on the same labelled graph. Every balanced witness contains one isolated vertex and one connected nonisolated component. The map starts at $`2c_M`$, is strictly increasing on all nonnegative integers and costs $`O_M((t+1)^2)`$ on unary input including output. Write the description and map program once before the query. Their entire effective setup cost may depend on $M$. Time zero is a legal initial stop. One simultaneous transition costs one time unit. The [machine rule](squares.md#transition-counts-including-zero) gives the precise tape and stop conventions.

## What makes the image exact

[The previous construction](../logic-symmetry-degree/result.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06` allows a sum of square sizes. A doubled square already invalidates the single-image assertion there. To repair it, shorten the voting tail of every computation corner by one vertex and grant one vote to a unique isolate. If $A$ is the number of checked corners, $r$ the number of uncovered nonisolated vertices and $d$ the number of missing eligible votes, exact half requires

```math
 A+r+2d=1 .
```

Hence every eligible position votes. The guard ensures a nonempty cell system. The local permutation, sign and multiplier rules then force a corner in every orbit. This forces $A=1$ and $r=0$. One corner determines the whole square, so even squares joined across cuts cannot give another size. The [counting proof](corner.md) also gives a version with **two** isolates and image $`F_M(t)+2`$. It keeps the old tails but suppresses one vote at each corner. One lost vote changes twice the count by two. A first isolate can recognize exactly one further isolate with the two available names.

## Consequences for inspection

* At a **prescribed unary size**, existence of one deterministic algorithm polynomial per fixed sentence is equivalent to $`\mathrm E=\mathrm{NE}`$. In fact a single fixed sentence suffices for the hard direction. Its binary spectrum is complete for $`\mathrm{NE}`$ by polynomial-time reductions with linear output length. The [proof](inspection.md#prescribed-sizes) charges timer setup, binary conversion and unary writing.
* **Through a unary bound**, existence of such an algorithm is equivalent to full bounded order inspection and hence to a p-optimal proof system for tautologies. This [comparison](inspection.md#through-a-bound) uses only the first successful size. Neither criterion is decided here. No computable degree is assumed for the inspector.
* The [disjoint-union obstruction](boundary.md) is sharp in the following sense. Among the four classes of isolate counts zero, one, two and at least three, an arbitrary fixed union permits exact compilation of every machine precisely when it includes one or two. For the remaining nonempty unions, uniform prescribed-size inspection has the inclusive criterion. The proof combines an additive residue test with [a bound on how many corners a failed cell can spoil](failures.md). This is an additional restriction on candidate graphs, separate from the original unrestricted test.

[Reproduction and formal coverage](checks.md) · [Pinned inputs and literature limits](sources.md)

The four Lean files verify selected finite implications. Graph parsing, machine implementation and the complexity reductions remain hand arguments. Independent confirmation and priority are open. For review, first test the changed tail lengths on malformed joins and the inference of a corner before presuming full coverage. For the additional classification separately test the last-row and last-column comparisons when the cell beyond a cut fails.
