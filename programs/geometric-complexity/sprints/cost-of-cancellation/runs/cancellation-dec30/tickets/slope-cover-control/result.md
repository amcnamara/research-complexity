# Simultaneous slope escape costs only the counting scale on a matching image

WALL · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author candidate, independent review open

**Decision.** One full-dimensional rational image of a bipartite perfect matching polytope **forces** the [simultaneous slope condition](../scalar-records/simultaneous.md) of `7ce332f5fdd2130bc2e51df230e785a7337a5921` under arbitrary exact scalar redesign. Its global minimum is $`G=(1+o(1))D\log_2 D`$ physical binary maxima. The same support forces large signed ancestor counts on one execution. These tests together cannot imply super-$`D\log D`$ work for general support functions.

## Which choices may depend on which others?

Fix $`0\lt\lambda\le1`$. Allow at most $`\exp(D/\log_2 D)`$ arbitrary real linear subspaces of dimension at most $`(1-\lambda)D`$ in slope space. For $`D=n(n+1)/2`$ this includes the assigned list budget and the [paired-modes enlargement](../scalar-records/pairs.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff`. A slope is the linear coefficient of a comparison's slot difference on a realizable open earlier cell. Each counted label ties at the **same nonzero price**. It has a slope outside the entire list on both strict sides, on open cells incident to that price. Even the same slope can be used on the two sides for each label.

| Order of choices | Number of distinct labels | Additional guarantee |
|---|---|---|
| [Any exact graph, list, price](escape.md) | $`(\lambda-o(1))D\log_2 D`$ | One actual execution sees all the splits. The full derivative requires at least this many maxima after redesign. |
| [Minimum graph, designated labels, list, price](labels.md) | $`(\lambda-o(1))D\log_2 D`$ | All designated labels give genuine isolated scalar jumps on nearby walls. The price can be chosen using the list independently of the minimizer. |
| [Price, any exact graph, list](price.md) | $`(\lambda/2-o(1))D\log_2 D`$ | A common execution and the derivative bound still hold. The labels may depend on the list. |
| [Price, minimum graph, designated labels, list](price.md#minimum-graphs) | $`(\lambda-o(1))D\log_2 D`$ | The same designated labels work even with the price disclosed first. |

The last two prices may differ. No factor-of-two lower limit on the loss is claimed. In every polynomial-size graph at least the first row's count of labels individually need more than $`\exp(D/(2\log_2 D))`$ such spaces to cover either strict side. Otherwise unite one small one-sided cover for every label having one. The budget accommodates the union, so every escaping label lacks such a cover.

The [construction](construction.md) uses $`O(D\log\log D)`$ shared front comparisons to feed a product of cyclic polygons. Positive reverse intervals turn all $`2^G`$ masks into distinct vertices and describe winners including ties. A minimum graph therefore codes the same exposed faces by subcubes, which forces the labels to agree across neighboring choices of front intervals. The price-last argument picks all those intervals at once by reducing minors on a grid. The price-first argument moves to a point incident to many different interval choices.

## What sharing can absorb

**One execution.** In every exact graph of size $`O(D\log D)`$, [a further choice of list](ancestors.md) forces $`\Omega(D^2\log D)`$ ordered ancestor pairs after summing active signed path contributions to slot gaps. A basis of $`\Omega(D)`$ tight slopes on that cell has no nonzero combination expressible by fewer than $`\Omega(D)`$ raw rows. Its destinations have $`\Omega(D^2)`$ pairs even counting only paths avoiding that basis internally. This uses a fixed fractional dimension and the same support. It strengthens the adverse test for the [one-execution argument](../scalar-records/execution.md). Every source still costs just one physical maximum.

**Padding and scalar jumps.** In every optimum there is only one comparison tied at a generic scalar wall because exactly two vertices win there. Thus the simple case of [the concentration argument](../surviving-jumps/concentration.md) at `dad4c31cace66934cc2ac8824d8dfb26b0b2b414` applies. Here is why even linear overhead changes attribution. Choose a direction $v$ transverse to all nonconstant frozen comparison planes. Take $H$ at least one bounding absolute slot-gap slopes along $v$. For each price $x$ let $r$ be the second smallest absolute gap divided by $3H$. When $`r\gt0`$ all but at most one sign stay fixed on the segment of radius $2r$ along $v$, so at least one half is affine. For the convex output $f$ this gives

```math
f(x)=\max_{\epsilon\in\{-1,1\}}
\big(2f(x+\epsilon r v)-f(x+2\epsilon r v)\big).
```

Each affine half gives equality, convexity bounds the other extrapolation from above by $f(x)$, and at $r=0$ both equal it. At a generic wall with one tie the four samples are strict and each extrapolation locally cancels its common radius, giving the two affine continuations. Only the final maximum contributes a net scalar jump under [signed recombination](../surviving-jumps/result.md#charging-a-gate-after-opposite-signs-recombine). Absolute gaps are free from the hinges. Selecting the second smallest uses $`2G-3`$ maxima, so the original graph, selector, four copies and final maximum use $`7G-2`$. All forward lower bounds for arbitrary graphs still apply. This adverse graph computes the same entire function and goes beyond adding disconnected gates.

## Boundary and next test

The model allows signed real affine operations, biases, unrestricted sharing, depth and redesign, with exact output on all real scores. For uniformly bounded all-real additive error the statements concern the zero-bias ray limit, with at most the original cost. The matching description and rational data have polynomial size. The scalar graph uses $`O(D^2)`$ wires, logarithmic maximum depth and a separate $2G$-inequality lift. Only physical maxima are priced here. There is no finite-box, bit-time or arbitrary virtual-lift lower bound in this result.

The first missing implication is a congestion bound on the **same physical sources** or another incompatibility forced by the correlation support. This image has nonbinary coordinates and far more vertices than any binary polytope in its dimension. Its count uses full mask saturation, unavailable on $`C_n`$. A useful next falsification test is to impose the small vertex count and binary edge data together with the simultaneous lists on a tractable control. A proposed transfer from the ordered pairs would need to rule out reuse at the rate of the pair count divided by $`D\log D`$ even after redesign. No new lower bound on $`C_n`$ or class separation follows.

[Source comparisons, coverage, tests and Lean commands](checks.md) separate the primary results and exact computations from the human proof.
