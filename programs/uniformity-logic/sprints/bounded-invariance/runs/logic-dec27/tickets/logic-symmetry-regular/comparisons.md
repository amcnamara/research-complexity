# Two comparisons for regular graphs

## An instance on twelve vertices

It may seem that once all degrees are equal, a two-variable evaluator cannot see the ports. There is a precise limitation for **unmarked** graphs. Given two cubic graphs of the same size, every two-variable sentence with counting over adjacency and equality has the same truth value on both. Induct on formulas with assignments classified by equality, adjacency or distinct nonadjacency. On fixing one vertex there are always $`1,3,n-4`$ choices in those respective classes for the other vertex. Thus counting quantification preserves the induction, including the case of no vertex retained.

With the singleton, put $`N_F(x)=\exists y\,(F(y)\land E(x,y))`$ and use

```math
 \exists x\,\exists y\,(E(x,y)\land N_F(x)\land N_F(y)).
```

Each occurrence may shadow the other variable. This tests whether the first point belongs to a triangle.

* A hexagonal prism is connected and cubic with no triangles.
* Start with a triangular prism and a disjoint complete bipartite graph $`K_{3,3}`$. Remove one of the three matching edges joining the triangles and one edge of the bipartite graph. Reconnect the four endpoints by two edges between the parts formerly disconnected. Each part remains internally connected, and the result is simple and cubic. No new triangle crosses between the parts, since the two added edges have no common end. Exactly the six prism vertices lie on triangles.

The first graph has zero true starts. The second has exactly half, on the same number of vertices. This rules out a direct replacement of the external count on a supplied graph by an unmarked two-variable counting sentence, even on connected cubic inputs. The [inspection comparison](result.md) additionally quantifies over possible graphs and sizes. The example alone gives no lower bound on an inspector.

## Degree exactly two

There is a uniform algorithm for ordinary first-order sentences, with no variable limit, on the same graph and first-point signature when every degree is two. Specialize the [word representation](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/paths.md#words-with-one-position-per-vertex) to a disjoint union of cycles.

Use one word position per vertex. Mark the first vertex of each cycle block and a proposed sign at each position. Require a nonempty sequence of blocks each of length at least three. Consecutive positions in a single block and its two ends give adjacency, in either order. Block membership and endpoints are first-order tests in position order and the marks. Every finite simple graph with all degrees two is represented up to relabelling by following its cycles. The count does not depend on that relabelling.

For every position $z$, require its sign to equal the value of the translated sentence with $`F(x)`$ interpreted as $`x=z`$ for fresh $z$. All quantifiers still range over the entire word. Compile to an automaton by using singleton tracks for variables, finite tests for atomic cases, Boolean operations and projection of quantified tracks. At each length through the bound keep all reachable pairs of a state and a number of positive signs. A transition increments the number precisely on a positive letter. Accept at some positive length with a final state and twice the number equal to the length. This takes $`O_\theta((H+1)^2)`$ transition examinations through bound $H$, with polynomial bit and storage costs, including the fixed effective compilation as a description-dependent cost. For connected inputs restrict to one block.

[Finite checks](inspection.py) test the twelve-point example, the cubic guard, rank matching and the forward size map.
