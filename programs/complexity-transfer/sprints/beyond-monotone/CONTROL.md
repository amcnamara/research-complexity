# What if the negations see only part of the input?

**Opening deduction for [the sprint](SPRINT.md).** Hand proof, independent review and priority open. The only hardness premise used is the [two-address host statement](../shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) at the **reduced** expansion parameter. Keep its external assumptions. A finite [replay](control.py) checks the restrictions on a toy graph.

## The promise matters

Let $G$ be a simple graph on $v$ vertices, degree at most $\Delta$, with at least $`\alpha |U|`$ edges leaving every set $U$ of size at most $v/2$, for fixed $0\lt\alpha\le\Delta$. Fix public vertex charges of odd sum modulo two. For each edge Alice chooses a bit and Bob supplies two bits. The value of an edge is the selected bit. For each vertex $w$ and tuple $t$ of addresses on its incident edges make one port. Alice's port is one iff the tuple matches her choices. Bob's port is one iff his entries at that tuple sum to the vertex charge modulo two.

Accept the upward closure of Alice's words and reject the downward closure of Bob's words under coordinatewise order. Odd total charge ensures disjointness. Other words are free. A positive-to-negative disagreement on the raw pair gives a vertex whose equation fails. Compare the [raw images and total extension](../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md). Every increasing separator for the raw pair separates these closures. An ordinary separator for the raw images need not.

## Candidate

Count binary AND, OR and unary NOT gates once, with arbitrary depth and reuse, free inputs, constants and wires. Suppose that all NOT outputs as functions on the full cube are determined by ports at a common set $X$ of at most $\alpha v/(16\Delta)$ vertices. The inputs to those gates may be shared. Then the circuit needs $`2^{\Omega_{\alpha,\Delta}(v/\log v)}`$ gates. There is no restriction on the number of NOT gates under this support hypothesis.

## Keep a large connected graph

Delete $X$. While a nonempty set of at most half the remaining vertices has fewer than $\alpha/2$ times its size in remaining boundary edges, remove it. Write $R$ for the cumulative removals **after** $X$. In the original graph the boundary of $R$ has size at most $`\Delta |X|+(\alpha/2)|R|`$, by summing the removal boundaries and counting edges to $X$ once. Whenever $`|R|\le v/2`$ this gives $`|R|\le v/8`$. A first step past $v/2$ would end with $`|R|\le 9v/16`$ because each removal takes at most half the remainder. Its boundary is then at least $7\alpha v/16$ by expansion of its complement and at most $11\alpha v/32$, impossible. The surviving induced graph $H$ has at least $13v/16$ vertices, expansion at least $\alpha/2$ and is connected for sufficiently large $v$.

## Fix the same ports on both sides

In each component outside $H$ pick a spanning tree and one edge into $H$. Set all other edges outside the induced graph to zero. Solve the tree equations from the leaves inward, using the edge into $H$ for the root. Realize each fixed edge by address zero and a constant two-entry table. Absorb the fixed contributions into the charges on $H$. Their new sum is odd by summing the equations outside $H$.

At every removed vertex Bob now has the all-one port vector, regardless of tuple. Alice has the fixed indicator of the all-zero tuple. Lower Bob's vector there to Alice's indicator. This is a legal negative by downward closure. These modifications agree on every removed port, so all NOT outputs become constants on the two resulting images. Replace them by those constants. Any directed disagreement is now at a surviving vertex and certifies a defect of its adjusted equation. The fixed exterior addresses cause no ambiguity.

For a remaining monotone circuit with $g$ binary gates take one rectangle per reachable gate or input, using left words giving one and right words giving zero. At an OR the left side supplies a one child, at an AND the right side supplies a zero child. Children cover each rectangle. Discard empty rectangles and bypass single-child steps. Every reached input returns a defect. At most $2g+1$ nodes are needed by the operand count, including the output-only case. Apply the host premise on $H$.

## What remains

A single internal NOT can depend on every vertex. Counting its output wires or counting its uses gives no support bound. The argument also works when all NOTs are fixed on the two selected images without a global support bound. The next test is whether a cheap first negated signal can be made constant while leaving a large hard residual problem, or whether both of its values can be handled by a small number of hard restrictions. Any counterexample to this strategy must distinguish a failed restriction from a small separator.
