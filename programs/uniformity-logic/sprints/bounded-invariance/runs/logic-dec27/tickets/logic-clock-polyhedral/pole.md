# A readable replacement with three terminals

CLOCK · [clock and symmetry](../../../../../../OBLIGATIONS.md) · candidate

Call a finite simple graph polyhedral here if it is planar, has at least four vertices and remains connected after deleting any set of at most two vertices. Throughout the physical graph is **also cubic**. A nonempty proper vertex set has at least three edges leaving it. For one or two vertices this follows from simplicity and degree. Otherwise deleting the at most two internal endpoints of a smaller cut would disconnect the graph.

Consequently every construction with a private region attached through just one or two edges fails, regardless of the region's internal design. This applies to the caps in the [planar clock](../logic-clock-planar/planarity.md) and to each individual two-exit detour in the [bipartite decoder](../logic-symmetry-bipartite/units.md). We use three exits per replacement, while retaining two variable names and one marked point.

## The 23 positions

Use [pole.py](pole.py), constants `TRACE`, `PORT` and `GOOD`, as the finite specification. Begin with a triangle numbered $0,1,2$ with one external incidence each, called $-1,-2,-3$. In each row of `TRACE` replace vertex $u$ by a triangle numbered $u,a,a+1$ with $a$ the next unused number. Attach its former neighbors one each in the listed order. The ten rows leave $23$ vertices. The three external incidences now have endpoints

```math
 (p_0,p_1,p_2)=(10,1,21).
```

Write $P$ for the graph with these incidences removed. The twelve positions

```math
 W=(0,4,5,6,8,11,12,13,14,16,17,20)
```

will furnish either twelve or eleven eligible starts.

**Substitution.** Two cubic polyhedral graphs can be joined by deleting one vertex in each and matching the three neighbors across the gap. The graph stays simple and cubic. A disk embedding can use any bijection of three terminals since cyclic orders on three objects agree up to reversal and rotation. For deletion of at most one further vertex on each side the two remnants stay connected and at least one matching edge survives. If two deletions occur on one side, each surviving component on that side contains a surviving neighbor of the removed join vertex. This follows by putting that vertex back and using connectivity of the original side after those two deletions. The entire opposite side links the components. This elementary argument already appears in [the repository's cube substitution](../../../../../../../../branches/cubic-sat-witnesses-in-long-planar-tubes.md#replacing-a-clause-while-retaining-three-connections).

The triangle operation is substitution with a tetrahedron. Restoring a common apex at the three external incidences in our construction therefore gives a cubic polyhedral graph. Substitution of $P$ for a vertex of a cubic polyhedral core works with **any** assignment of its three old edges to $`p_0,p_1,p_2`$.

## Reading from the singleton

A unary set has a two-variable formula. From $A$ form its open neighborhood by $`\exists y\,(A(y)\land E(y,x))`$. Use finite Boolean operations and local rebinding inside unary formulas. Check singleton by nonemptiness and $`\forall x\forall y\,((A(x)\land A(y))\to x=y)`$. Membership, equality of sets, and comparison of designated points use just these operations. Unroll every finite construction before receiving the size.

There are two ways to enter a copy.

* For a possible vote, start with $F$ and try its position $s$ among the twelve members of $W$.
* To follow a joining edge, the old terminal is already named and the unique neighbor outside the old copy is a new named point. Call the old terminal $z$ and try the new point at each $`s\in\{p_0,p_1,p_2\}`$. Test that the external neighbor there is $z$.

Here is an explicit finite certificate of readability. On the **template** start with singleton $s$ and one other block containing all other positions and a formal exterior token. At each round select every block avoiding the token and all terminals, also selecting the singleton $s$ if it is an entry terminal. Split each block by the list of selected blocks in which a neighbor occurs. The token's list is empty. Only presence of a neighbor is used. `refine` computes exactly these splits. Its last block always contains the implicit token. The round counts until every position is a singleton separate from the token are

| Seeds in displayed order | Rounds |
|---|---|
| $`p_0,p_1,p_2`$ | $11,12,8$ |
| $W$ | $10,11,8,9,13,12,10,13,8,11,12,11$ |

On the input graph form the corresponding sets from the starting mark by intersections with neighborhoods or their complements according to the precomputed lists. In entry mode remove $z$ from each queried neighborhood. For a genuine copy, induction gives exactly the template blocks with all other vertices in the token block. Indeed, a selected block has no exit except possibly the named entry edge, which has been suppressed. Thus these formulas work independently of the entire environment. The numerical tests for selecting blocks concern the fixed template alone.

Require the resulting 23 designations to be singletons, pairwise distinct, with exactly the template internal adjacency. Require no exterior neighbors at internal vertices and one at each terminal, all three distinct and outside the copy. Check the seed and any entry edge. `designate` executes these operations. The converse requires no induction on malformed inputs. Passing these explicit final tests directly gives an induced copy with three outgoing edges.

## Why readings cannot overlap ambiguously

The three degree-two positions in $P$ have distinct sequences of internal distance-layer sizes, as printed by the certificate. Every automorphism fixes all three. Starting at any one of them, all the template splits are invariant under such an automorphism and end at singletons. Thus $P$ is rigid.

Require a voting read to exhibit at least three pairwise disjoint full copies in its subsequent cycle check. Whenever any vote is possible the graph has more than $46$ vertices. This is enforced by finitely many inequalities of designated points, with no cardinality primitive.

Any two passing copies in such a graph are equal as vertex sets or disjoint. Otherwise the regions $a,b,c,d$ consisting of the two differences, the intersection and the exterior of their union are all nonempty by the sizes. Both cuts around $`a\cup c`$ and $`b\cup c`$ have size three. Write $`\delta(S)`$ for the number of edges leaving a set and $e(S,T)$ for the number crossing between disjoint sets. Adding the cuts gives

```math
 6=\delta(a)+\delta(b)+2e(c,d)
  =\delta(c)+\delta(d)+2e(a,b).
```

All four single-region boundaries are at least three and hence exactly three. But $`\delta(a)+\delta(c)=3+2e(a,c)`$ is odd. This contradiction is the odd minimum-cut argument. [Balance.lean](Balance.lean) checks the four-region arithmetic. Equal sets have equal readings by rigidity, including equal port identities. This is the point at which the stronger connectivity hypothesis also helps soundness.

In particular a walk out of a read copy reaches at most one next passing copy at the specified neighbor. Neither the start nor a collection of later choices can select different typings of the same positions. No embedding or external port names are available to the formula.
