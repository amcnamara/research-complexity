# A criterion charging only the positive side

The [price cone](../paired-slack/cone.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` uses an extra negative lift in its converse. Here is a different equivalence up to $O(D)$ additive inequalities. It allows the addition to be arbitrarily expensive. In particular, a lower bound for a specific cone lifting the graph of the negative support need not lower-bound the quantity below.

## An arbitrary common winner

Let $C$ be any polytope in $D$ dimensions, with a fixed point $p_0$ optimal at all tested prices $w\in W$. Use the exact target supports. Write $F_T(w)$ for the full optimal face of a polytope $T$ and $N_T(F)$ for all prices at which **every** point of $F$ wins. Consider a single polytope $T$ satisfying

```math
 N_T(F_T(w))\subseteq N_C(p_0)\qquad(w\in W).                       \qquad (17)
```

Let $b$ minimize $`\mathrm{xc}(T)`$ under (17) and let $r$ minimize all-column nonnegative width over nonempty additions $Q$. Then

```math
 r\le b\le r+2D.                                                      \qquad (18)
```

**From factors.** For a width $r$ witness take the outer lift with nonnegative variables $y$ and equations

```math
 w\cdot x+f(w)^\top y=h_C(w)+h_Q(w)\qquad(w\in W).
```

A finite basis of the affine equations suffices. Column factors give feasible preimages of every vertex sum, hence containment of $C+Q$. Bound the projection by a box containing that sum. The resulting $T$ has exact tested supports, so $p_0+z$ lies in $F_T(w)$ for any optimizer $z$ of $Q$ there. At every price in its normal cone, comparison with all of $C+z$ gives (17).

**From normals.** For each of the finitely many faces $F$ that occur, take $x_F$ in its relative interior. Every inequality of a finite description of $T$ active at $x_F$ is valid on $x_F+C-p_0$ by (17), including equations in both signs. Each inactive inequality has positive slack at $x_F$. A single sufficiently large $M\gt0$ therefore gives

```math
 Mx_F+C-p_0\subseteq MT
 \quad\text{for all such }F,\qquad
 Q=\mathop{\mathrm{conv}}\{Mx_F-p_0:F\text{ occurs}\}.
```

Now $C+Q\subseteq MT$, with equality of tested supports witnessed by $`Mx_{F_T(w)}`$. Optimal LP multipliers on one lift of $MT$ and fixed preimages of all sum points give the factors. This argument uses translated containment, related to the [Pontryagin difference observation](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts). No equality of polytopes is asserted, and this proof gives no cheap lift of $Q$.

## Exact wall test on the continuous box

For [the dense rectangular family](variation.md) take $p,q\ge2$, $V$ the payload labels, a positive closed box with nonempty interior in the $pq$ weights, and $P$ strictly above its maximum total. Use every fractional assignment at every selector. Fix $p_0$ with one selector and empty payload. Work first in the linear price space $U$ defined by the pattern (1) with variable scale $\lambda$ on the penalty and with

```math
 b_i(V)=\sum_{a,j}X_{aj}\qquad(1\le i\le t).
```

In $U$ take the domain $B$ given by $\lambda\ge0$ and the scaled box bounds. For nonempty proper $S\subset V$ use the linear functional

```math
 L_{i,S}=b_i(S)-X(E(S))
```

where $E(S)$ consists of edges internal to $S$. By the weighted greedy proof in [the cut test](thresholds.md), the cone $K$ of tested prices consists of $B$ with all $`L_{i,S}\ge0`$. These inequalities enforce zero totals at scale zero. They also describe $B\cap N_C(p_0)$ for the correlation polytope, since each is a comparison with the corresponding one-selector word and all other selector counts are harmless there when the inequalities hold.

Use just $S$ for which **both** shores induce connected subgraphs, singletons allowed. Indeed if $S$ is disconnected its functional is the sum over its components. If its complement is disconnected, use the sum for the complements of those components, by total balance and absence of edges between components. In a complete bipartite graph a disconnected proper shore lies in one part, and the indicated replacements have both shores connected for $p,q\ge2$.

For each retained $(i,S)$ consider the relatively open wall with $`L_{i,S}=0`$, all other retained inequalities strict, $\lambda\gt0$ and weights interior. It is nonempty. At selector $i$ give every crossing edge to the end outside $S$ and split every internal edge on either shore strictly. Any other tight subset would have to be constant on each connected shore and cannot be just the opposite shore. Split strictly everywhere at other selectors. Strictness persists under small perturbations **within** the hyperplane. Each full closed wall is the closure of this piece by convexity.

**Equivalence.** Minimize lift size over polytopes in $U$ whose support is nondifferentiable at every price of each such open wall. This minimum differs from $r$ by at most $O(D)$.

* Necessity uses the orthogonal projection of $T$ from (17) onto $U$. At a wall point $w$ the price lies in the relative interior of the normal cone of its projected optimal face. Every price in this cone also exposes the original face, hence is nonnegative on the corresponding comparison by (17). Since $`L_{i,S}(w)=0`$, the cone lies in $`L_{i,S}=0`$. In particular the projected face has positive dimension.
* Conversely, suppose a polytope in $U$ has the required nondifferentiability. At generic points of an open wall its exposed face contains a segment parallel to the vector representing $`L_{i,S}`$. Indeed exclude all equality hyperplanes of pairs of distinct vertices that do not contain the wall. These finitely many sections cannot cover an open subset of the wall. At each remaining point at least two distinct vertices tie, necessarily in the required direction. By taking limits and extracting a fixed pair, such a segment occurs at **every** point of the closed wall.
* Embed the polytope in the full price coordinates and add one segment $[0,a]$ for each domain inequality $a\cdot w\ge0$ and equality $a\cdot w=0$ defining $B$ and $U$. The sum costs only $O(D)$ more inequalities. A normal cone at a tested price is now contained in $B$ and $U$, since every exposed summand face must stay optimal. If it contained a price violating a cut, take the segment in price space from the tested price to that price. Up to, but excluding, the far endpoint it stays in the relative interior of the same normal cone. At the first exit from $K$, possibly already at the start, a retained functional about to become negative is zero. The exposed segment just proved forces that functional to vanish on the entire normal cone, a contradiction. This proves (17).

These arguments use the relative-interior property also for lower-dimensional polytopes. For example, at a fixed price, ties of optimal vertices are equalities and every comparison against a nonoptimal vertex is strict. This gives the relative-interior assertion directly. An open box of tests gives the same lower restriction. The closed-box construction covers it as well.

## A failed completion by projected permutahedra

The projected polytope must therefore have at least

```math
 t(2^p-2)(2^q-2)                                                       \qquad (19)
```

distinct edge lines, already using cuts whose two shores both meet both parts. At generic wall points the tied vertices are collinear, giving an edge. For distinct selectors the lines differ by their total coordinates. At one selector the subset indicators modulo constants are proportional only for the same or complementary sets. Complementary forms sum to the weight of the nonempty crossing graph, nonzero as a functional in $U$, so these too give different lines.

Thus no sum of a polynomial number of projected permutahedra on polynomially many items suffices. Even projected matroid base polytopes of these sizes fail. A matroid base edge exchanges one item by symmetric basis exchange. To see this for bases $A,B$ take $x\in A\setminus B$. The fundamental circuit in $B$ with $x$ added contains an element $y$ outside the closure of $A$ with $x$ removed, other than $x$ itself. Otherwise that closure would contain $x$. So $y\in B\setminus A$ and exchanging $x,y$ in both directions gives two bases. If the endpoints differed by more than one exchange, the two other bases would have the same midpoint, contradicting exposure of exactly the edge. Projection preserves the list of possible lines up to applying the map and removing zeros, since the preimage of an exposed edge contains a moving edge by connectedness of the face graph. A sum uses the union of the lists, by exposed-face addition. The same exclusion applies to polynomially many segments. This contrasts with [the spanning-tree completion](../subtour-neighborhoods/complement.md) at `8a7a6032af3a6525bcbbbe82d976a85bda0f529a`. Compare also [the local wall incidence argument](../merged-fan/incidence.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a`, which counts under assumptions on an actual sum and its lift.

The visible lines are a restriction on a representation class. Even the [uniform control](uniform.md) supports exponentially many cut lines in the corresponding smaller price space with a short lift. Counting the lines cannot by itself force the desired rate. The missing step for a positive-only gain is to lower-bound the lift size of **any** polytope simultaneously bending on all the specified wall pieces. Cutting the pieces into arbitrarily many patches is allowed.
