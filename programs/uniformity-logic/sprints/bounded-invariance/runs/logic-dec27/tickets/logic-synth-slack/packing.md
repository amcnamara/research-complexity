# Packing independent views despite missing votes

Fix the machine and the plane tests in [Finite windows](windows.md), with their constant $K$. Use eight permutations on a set of $m$ points. The alphabet is a tuple of four plane letters. Pair the directions consecutively, giving each plane a right step and a time step. At each point require the following.

1. All pairs of positive generators commute there, as equations of endpoints.
2. The letter for plane $i$ stays unchanged on each positive step outside that pair.
3. In each plane perform its local tests at this point using its pair of permutations and their inverses.

These are fixed Boolean tests of letters and equalities reached by fixed walks. If an accepting history has side $w$, there is a solution on $`w^8`$ points. Take the product of four copies of its two-dimensional torus and read the respective letters by projection.

## Error allowed in this rule

Let $f$ be the number of points at which at least one test fails. Put

```math
 C=4K+1,\qquad A=32C^2,\qquad
 u=\min\{j\ge1:m\le j^8\},\qquad L=u+1 .
```

**Packing lemma.** If $`m\ge1`$ and $`A L^4 f\lt m`$, there is an accepting side at most $u$. The permutations need not commute globally.

For a point and a plane, form the array of that plane's letters by taking $x$ right steps followed by $y$ time steps for each $`0\le x,y\lt CL`$. Positions of this array may refer to the same point. Call a point clean if all four arrays avoid the $f$ failures, including at their origins. This costs at most $`4(CL)^2`$ visits. At a clean point the following statements hold.

* Each array satisfies every internal test in [Finite windows](windows.md). Time edges are exact by definition. To check a right edge at height $y$, slide the right step past the $y$ time steps by the commuting equations at the sites in that column. An internal predecessor is then the actual inverse by bijectivity.
* Taking one step outside a plane preserves its entire array. Slide that step from before the array walk to after it. Each swap uses commutation at the endpoint of a prefix of the array walk. The final step preserves that plane's letter.
* Taking one step of the plane shifts its array by the corresponding unit on the overlap. For the right step this follows from the walk order. For the time step slide it across the initial right steps using the same prefix argument.

For every vector $`v\in\{0,\ldots,L-1\}^8`$ follow its positive powers in a fixed order from a root $x$. Call the path clean if every vertex along it, including the root and endpoint, is clean. There are at most $`8(L-1)+1\le8L`$ vertices along it, so at most $`A L^3`$ visits to check. For fixed $v$ each visit is a fixed permutation of $x$. In particular each visit hits a failure for exactly $f$ roots. At most $`A L^3 f`$ roots can give an unclean path for this $v$. This estimate charges only two-dimensional arrays along a path. Requiring the whole eight-dimensional box to be clean would be too costly.

Suppose no accepting side is below $L$. For a clean path the initial $S$ by $S$ window of each plane at the endpoint equals the subarray in that plane at the root with offset given by the corresponding pair of entries of $v$. Indeed the three statements above compose along the path. In either coordinate only $`L-1`$ positions can be consumed from a side of length $`CL=S+L`$. By distinctness of offsets in the root's arrays, for a fixed root two clean paths with equal endpoint must have the same vector.

Count all pairs of a root and a vector. Clean pairs inject into root and endpoint. Each unclean pair can be recorded by its vector, an index of a failed visit and the failed point. The visit permutation recovers the root. Thus

```math
 mL^8 \le m^2+L^8 A L^3 f .
```

This is impossible. At least $`L^7`$ vectors lie outside the smaller cube of side $u$ by fixing just the first entry at $u$. Hence $`L^8\ge m+L^7`$. But the last term in the count is strictly below $`mL^7`$ by hypothesis. This proves the lemma with its integer rounding, without a final search for the first accepting time.

## Realizing eight directions with two port types

Use [the receiver's two-variable decoder](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) with horizontal and vertical port maps $H,V$. A **bundle** consists of eight checked cells, indexed by tags zero through seven, each carrying the same four plane letters and its own tag. The $H$ joins cycle once through the tags in order, with the last returning to the same tag-zero root. The $V$ join from tag $i$ goes to tag $i$ of another bundle or the same one and implements generator $i$. No commutation of $H,V$ is required. Only the eight interpreted generators have commutation tests.

Here are explicit instructions for the finite rule compiled at a tail. They include structural requirements on visited cells even when those cells need never be tested from their own tails.

* From the current cell require its entire bundle. Walk eight $H$ steps, check every tag, the common tuple, and return to the starting root. Use the tag-zero root as the bundle name. At **every** cell encountered require the receiver's second check, called checked in [the control](seam.md). The bundle test itself places no conditions on the other bundles of its $V$ joins.
* For a generator step from a bundle, go to the designated tag, follow $V$ or its inverse, require that same tag, and require the whole destination bundle. Compare bundles by their tag-zero roots. Check both directions for every generator at the starting bundle. Perform these tests also along each walk needed for its three rule clauses, requiring the whole bundle at each prefix. Evaluate the rule at the starting bundle. There is no requirement that a destination pass its own rule.
* Every walk, tag case and comparison expands a fixed finite number of times. They are tests on letters and root equality. The receiver obtains each named point as a singleton unary formula from the one actual first-point predicate, checking uniqueness and adjacency using the two reusable variable names. This adds no variables, colors, counting operators or inputs. All structural walks and their prefixes are included even for a failing alternative of a Boolean test by listing the required checks separately.

In a realization use one $H$ cycle per product point, with $V$ acting by the corresponding permutation on each tag. The port graph has arm length $k$ at least the final alphabet size plus ten. Each cell has $`c=3+8(k+1)`$ vertices off its tail and $c$ on it. Set $`B=8c`$. There are $2B$ vertices per bundle, with $B$ true starts, and maximum degree three. All vertices count.

### Recovering nearly correct permutations

On an arbitrary candidate graph the checked cells are identical or disjoint. Two verified bundles meeting anywhere share a whole cell, so their forced $H$ cycles and data agree. Count as active the $m$ distinct verified bundles containing any true start. They include **all** true starts, are disjoint, and satisfy the rule as evaluated through the checked walks from those starts. The threshold requires at least one true start, so $`m\ge1`$. Let $e$ count the distinct inactive verified bundles reached by a single signed generator step from an active one. Every one of them consumes a whole additional $2B$ vertices. A partly voting bundle counts as active and causes no extra error.

For a fixed generator, the outgoing walks on active bundles are injective by the reciprocal $V$ joins at identical tags. The incoming walks give the inverse on active-to-active links. Restrict these links to the active set and complete that partial injection arbitrarily to a permutation there, matching the equally many missing sources and targets. For either sign there are at most $e$ points at which the corresponding step could change, by injectivity into the counted inactive bundles.

Let $P$ be a positive upper bound on the sum of lengths of all abstract generator words read in the three rule clauses, counting all branches, before port expansion. It is computed from the finite rule independently of $k$. Each word step can cause a discrepancy at at most $e$ origins. Indeed take the first departure from the original walk and pull back the changed step's sources by the completed prefix permutation. Hence in the completed structure

```math
 f\le Pe .
```

This also charges discrepancies in endpoint equalities and tests involving inverse steps. Nothing was assumed about unused vertices or the fraction of true tail starts within an active bundle.

## Choosing the fixed length

Increase $k$ once, before receiving any size bound, until

```math
 B\ge 8,\qquad B\gt 4\cdot 3^8 (AP)^2 .
```

At size $n$ let $b$ be the number of true starts and $`s=\lfloor\sqrt n\rfloor`$. Near balance and disjointness give

```math
 2B(m+e)\le n\le 2b+2s\le 2Bm+2s .
```

Thus $`Be\le s`$. Also $`n\ge16`$, so $`4s\le n`$ and $`n\le4Bm`$. Squaring gives $`Be^2\le4m`$. The choice of $u$ implies $`L\le3m^{1/8}`$, since $`u-1\lt m^{1/8}`$ and $`m\ge1`$. It follows that

```math
 B(A L^4 f)^2
 \le (AP)^2 L^8 B e^2
 \le 4\cdot 3^8 (AP)^2 m^2
 \lt Bm^2 .
```

The packing lemma applies. In particular, if $`n\le 2Bw^8`$ for a positive integer $w$, then $`m\le w^8`$ and the extracted accepting side is at most $`u\le w`$. Conversely any accepting side at most $w$ supplies a fully balanced graph within that same bound. There is no claim of exact coverage of a near-balanced input.

## Formal scope

[Packing.lean](Packing.lean) proves the count by an injection and combines the reserve, integer rounding, error and volume inequalities into existence of two distinct clean shifts with equal endpoint. Use one test index per path position, plane and array slot, padding the path to $8L$ positions by repeating its endpoint. The same file checks the dimension inequality in one step of the tile descent. The constructions of these finite types and permutations, the geometric interpretation of the collision and the logical compiler are separate mathematical arguments.
