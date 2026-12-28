# Separating the eight-cycle corrections

COUNT · [notation and growth](growth.md) · [routes](routes.py) · [coefficients](scores.py) · candidate

The input is unary order. Keep all labelled simple graphs of maximum degree three. For each root $r$ and witness $x$ take one shortest path $`(r,a,u,y,x)`$ for each neighbour $y$ of $x$, ending via $y$. Call these paths arms. As in the [LOCAL test](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md#one-witness-including-overlaps), one **whole** witness suffices. Put $`W_0\subseteq W_*\subseteq W`$ as follows.

* $`W_0`$ uses witnesses admitting arms with a common first step. This includes all leaf wins.
* $`W_*`$ includes these wins. Also accept a witness admitting arms connected by the following relation. Join two arms with different first steps if their depth-two points coincide, or if the cycle they form has at most five cubic vertices. In the latter test with distinct depth-two points there is a simple eight-cycle, since different arms have distinct penultimate points and different depths cannot meet.
* $W$ uses the original vote, with no requirement on the arms.

Write $`c,b_*,b`$ for these three sizes. These are intrinsic, independent of any auxiliary orders. Each root contributes one bit to each count.

**Costed claim.** We can compute the joint distribution of $`c,b_*`$ and the number of leaf wins $`b_1`$ in polynomial bit time, together with every fixed number of additional binomial moments of $`b-b_*`$, also per connected component as specified below. This claim uses the earlier five-step count with the initial contractions from the rank-four count. No assumption on treewidth or supplied graph enters it.

**Location of the gap.** Each root in $`W\setminus W_*`$ lies on an eight-cycle with at least six cubic vertices. Indeed a successful choice has at least two first steps. All pairs across different first steps would connect the arms if all those pairs passed. Thus some pair with different first steps and different depth-two points fails the cubic threshold. All three rules have the same leading logarithm of the middle by (1).

## How to evaluate the first two rules

Use arbitrary port numbers at both ends of each edge. A short test means equality of the endpoints of two walks from the same vertex whose lengths sum to at most five. Follow the first and the specified port inverse of the second, testing validity and return. Reversal gives partial injections. These tests are available at any visited vertex within a fixed walk depth.

List all paths from $r$ of length three ending at distance three, then every one-step extension. Testing the distance uses only short tests against paths of length at most two. Try lists of $`d\in\{1,2,3\}`$ extensions, each ending at a vertex of degree $d$, with distinct last arrival port numbers. If they end together, their penultimate vertices are distinct and exhaust the neighbours of the endpoint. The endpoint is then at distance four. It is reached in four steps and has a neighbour, so equality with the root or a shorter route would give a neighbour too close. This certifies the original predicate.

Use **one quotient** for the following tests. Make three low-degree passes, then the square pass of the [initial counting construction](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/records.md#shortening-with-controlled-numbers-of-choices). Each pass contracts connected sets and simplifies loops and parallel edges, leaving a simple subcubic graph. For the low pass each nonisolated low vertex with a cubic neighbour attaches to one such neighbour. Match the remaining low vertices maximally and contract the matched pairs. Every fibre has at most three exits before simplification. The square pass shortens every simple square by contracting rungs or entire bounded components of square edges. The [square-union proof](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#one-contraction-hitting-every-square) applies to any simple subcubic graph.

Project walks by deleting the internal steps at each stage. Equality of the two projected endpoints together with equality of their terminal slots at every stage is equivalent to the original equality. Every positive test below uses this slot check.

**Common first step.** A single arm works immediately. Otherwise start at $a$ and compare the length-three suffixes. Accept if some common word of length at most two in the quotient reaches all their projected endpoints, using short tests against that one word. A pair sharing a further step can also be compared directly at its common depth-two vertex by the two suffixes of length two.

For completeness suppose all the endpoints are indeed equal. For two arms left to check there is a simple hexagon through the degree-two endpoint, hence it loses a step on the first low pass. At least one projected suffix now costs at most two. For three arms two of them use the same $u$ since $a$ has at most two neighbours besides $r$. Suppose the common projected endpoint stays at distance three from the image of $a$ even after all the passes. Then every arm suffix stays shortest with no lost step throughout. The three penultimate points stay distinct through the low passes. A fibre taking two of them together would require at least four edges out before simplification, two edges per arm, since neither incident arm edge may be internal. Thus just before the square pass the two paths from the shared $u$ to $x$ form a square. It loses a step, a contradiction. This is why the three-path query here never requires a separate link count.

**Different first steps.** If the two depth-two vertices are equal, check their equality and then compare the two suffixes directly. Otherwise count the cubic occurrences along the first path and the interior of the second, using just degrees. If the count is at most five, try the projected endpoint test when the two projected lengths sum to at most five. Only these verified edges are allowed for connectivity. Checking the relation on the small list requires no choices of a spanning tree.

To see completeness take a true pair with distinct depth-two vertices passing the cubic bound. There are eight different vertices on the cycle. While its length exceeds five its image under a low pass stays a simple cycle or becomes a walk of length at most five. In detail, a low vertex on a simple cycle has only its two cycle neighbours. It can only join along a cycle edge. Each fibre meeting the cycle therefore meets it on a contiguous arc, possibly a singleton. Distinct fibres in cyclic order give a simple cycle when at least three remain. A fibre of low vertices alone remains low. Every cubic image on a surviving cycle must use a cubic cycle vertex. Thus there continue to be at most five cubic cycle vertices. Whenever the length exceeds five some low vertex occurs and a cycle edge contracts. If that vertex does not attach or match, both neighbours are low and maximality requires one to attach or match on the cycle. After three passes the two projected lengths sum to at most five. The square pass only reduces lengths further.

A connected set of verified equalities therefore gives a common endpoint. Conversely on actual complete arms the verified graph contains all the edges specified by the intrinsic rule. The argument never assumes shortest paths in an unverified tuple. Evaluate both predicates by disjunction over all the candidates, independently at each mark.

## Counting the presentations

Use the [finite local interface and fibre divisor](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/transfer.md#fibre-accounting), backed by the [five-step proof](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md). The earlier [independent review](https://github.com/amcnamara/research-complexity/blob/965b5ab808a950a2e41e46c9bb0dd0bb9569f0d1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-contacts/review.md#the-five-step-input) checks this interface for rank four. The argument above is an additional use of that interface.

For precision, reverse each pass by storing the ordered slots, internal edges and bundles of edges between fibres with port data in fixed order. Check reciprocal descriptions, simplicity, use of every port and the defining contraction. Each original step has a known terminal slot and projects to at most one step. All the checks, including short tests before a pass, thus read only bounded walk trees and short tests on the final graph. For a passage from $n$ to $m$ vertices include the factor

```math
 \frac{n!}{m!\prod_{v=1}^m s_v!\prod_{v=1}^m d_v!},
```

where $`s_v`$ is fibre size and $`d_v`$ is quotient degree. This assigns original labels to slots and removes the quotient labels, slot orders and quotient port orders. Divide for the initial port orders as well. Use independent arbitrary edge orientations with factor one half per edge at any stage needing them. All these are local or population factors.

The matching rule is important. On a connected graph with one auxiliary anchor, attach to the cubic neighbour of least departure port. Process oriented remaining candidate edges in order of their port pair and endpoint anchor bits, skipping previously used vertices. Within one type there is at most one incoming and one outgoing edge per vertex. Require an eligible edge chosen precisely when it has no chosen predecessor there. The resulting directed paths have a unique solution and the matching is maximal. A directed circuit within the type would exhaust all incidences of its low vertices and be the whole graph, impossible with one anchor in a constant type. Transfer the anchor to its image at each pass. The square rule from the cited construction is deterministic except for a lone square, where each of four choices of a marked vertex has weight one quarter. Every anchored component has total choice weight one. Use the same local rules without an anchor even if the weight is wrong.

For arbitrary finite decoration counters compute polynomials $`A'_n,B'_n`$ with zero and one anchor. With $`A'_0=1`$ and $`C_s`$ the true connected polynomial, factor by the component of the anchor as in [the triangular extraction](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md#removing-the-unanchored-presentations),

```math
 B'_n=\sum_{s=1}^n \binom ns s C_s A'_{n-s}.
```

This determines $`C_n`$ successively. There are no global tests of the counters before this step. Any local scoring convention must be defined even with repeated or missing colours. The signed five-step calculation uses its own inner inversion and power-sum correction unchanged. Its bit bound includes the rational coefficient extraction. The quotient passes add only finitely many counters in fixed dimension. Fibre sizes are at most four per low pass and at most 68 at the square pass. The outside factorials have a fixed power of $n!$ times a constant to the power $n$ as a common multiple of denominators. After cancellation of names, a fixed denominator to the power $n$ suffices for the auxiliary component weights. With at most $`n^{O(n)}`$ choices of graphs and decorations, triangular extraction and all later convolutions have polynomial bit cost.

## An exact residual sum

For fixed $k$ colour $k$ distinct vertices with different names over a neutral background. In the connected polynomial extract exactly one of each name, testing at those vertices success in $W$ and failure in $`W_*`$. This extra test needs no endpoint comparisons. At a proposed endpoint, distance to a particular name is visible by walking up to four steps to that colour. Test distance four and distance three at each neighbour. Existence of such an endpoint is visible from the named root on a bounded walk tree. The test is exact after the one-of-each extraction. Divide by $k!$. This yields

```math
 M_{s,k}(z)=\sum_{G\ {\rm connected\ on}\ [s]}
                 z^{b_*(G)}\binom{b(G)-b_*(G)}k .
 \qquad (8)
```

Other fixed counters such as $c$ and $`b_1`$ may be read jointly. Using neutral colours alone yields the unrestricted distributions of the shorter rules by component assembly. The full calculation would use

```math
 D_s(z)=\sum_{k=0}^s(z-1)^k M_{s,k}(z),\qquad
 P_n(z)=\sum_{s=1}^n\binom{n-1}{s-1} D_s(z)P_{n-s}(z),\qquad P_0=1 .
 \qquad (9)
```

The component containing label one is unique. Truncating the first sum at any fixed $K$ per component still gives a polynomial bit-time calculation, allowing unboundedly many selected corrections overall. The first unpriced operation in (8)–(9) is increasing $k$ **in one connected component** with a controlled alphabet and bit cost. The fixed-colour proof alone gives no such bound.

There is also a genuine full-distribution fragment. Flag a root if a pair of routes with eligible length-three prefixes, different first steps and distinct depth-two points has at least six cubic occurrences as counted above. No equality test at their far ends is imposed. This local flag contains all missed roots and can be counted in (8). Retain only connected rows with at most $K$ flagged vertices. For these use all $k$ through $K$ and assemble as in (9). This counts exactly the entire subclass defined by this component condition. One simpler subclass uses no flag counter. Require each cubic vertex to have at most one cubic neighbour. No eight-cycle then has six cubic points, since those points cannot occur in runs of three. Thus $`b=b_*`$ throughout that class, which includes graphs obtained by subdividing every edge of an arbitrary simple cubic graph once. Each initial degree condition is locally checkable. These algorithms allow unbounded width.

## Finite checks

[Direct evaluation](scores.py) grows labelled classes by inserting the largest label with every allowed neighbour set and merging by the [pinned canonical form](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/direct.py). Each insertion transports under isomorphism and deleting the largest label is unique. [The projection replay](routes.py) uses one concrete legal sequence of three low passes and the square step on each representative. It compares all qualifying tuples of arms with direct identities, including the check that every missing witness uses a simple eight-cycle with at least six cubic vertices. The direct and projected common-first tests agree, and the two calculations of the stronger test agree. This exercises the route reductions and uses direct short tests. It does not implement the general weighted count.

| Order | All graphs | Leaf middle | Common first | Stronger rule | True middle |
|---:|---:|---:|---:|---:|---:|
| 6 | 12,068 | 360 | 360 | 360 | 360 |
| 8 | 5,651,384 | 347,760 | 504,000 | 504,000 | 504,000 |
| 10 | 5,284,391,984 | 448,519,680 | 604,558,080 | 637,217,280 | 639,938,880 |

Already at six vertices the rule giving each selected root one unit per witnessing endpoint would double the middle to 720. At order ten it even gives a negative value after the shift. The correct coefficients in increasing order of exponent at ten are

```math
 (556778744,207446400,1153247760,997970400,1021167000,639938880,
 495104400,161935200,37875600,9072000,3855600).
```

At eight vertices 10,080 labelled graphs have different stronger and true counts, yet the middles agree. At ten the stronger rule misses wins in 205,027,200 graphs. Restoring the missing marks gains 9,072,000 and loses 6,350,400 balanced graphs. For the common-first comparison the gains and losses are 74,390,400 and 39,009,600. The stronger rule gains no wins over common first on the targeted three-midpoint, cubic order-30 and torus order-300 examples, where the true totals are 3, 30 and 200. The first two have respectively two and eight witnesses at site zero. Run `python3 -B scores.py` and `python3 -B routes.py` here. The increments in these scripts use a single total number of selected corrections over the whole graph for the check of the shift.
