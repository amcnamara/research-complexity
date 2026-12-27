# A single interval of two-vertex tests contains binary span

Fix the [same host, charge, closures and sizes](counter.md). This comparison uses an extra graph premise stated below. It concerns what **one monotone output** must do across many overlapping products. It preserves interval width exactly and uses only wire substitutions.

Write $`H(n,d)`$ for the maximum, over binary matrices with $n$ separately enabled columns, one target and any interval of at most $d$ consecutive input weights, of the minimum monotone circuit size deciding whether the enabled columns span the target on that interval. Let $I$ be a host interval of $d$ consecutive integer weights entirely in $`[3v,6v]`$.

Define $`J(G,I)`$ as the minimum monotone size for the following simultaneous task. Use the [two-vertex product](joint.md#what-a-common-answer-for-all-two-vertex-products-would-imply). Each host bit is a constant or **one wire** among its four source ports. Require both closures to map to the corresponding closures. Require all six raw words of any one map to have **equal weight** in $I$. Different maps may use different weights. One test, without a map identifier, must accept every raw row image and reject every raw column image across **all** these maps. This is a subtask of one terminal comparison whenever the NOT word is constant on all promised inputs in $I$.

For sufficiently large $v$ and an absolute constant $`c\gt0`$ at the fixed expansion parameters,

```math
 n^2\le c v/\log v
 \quad\Longrightarrow\quad
 H(n,d)\le J(G,I)\le H(P,d).\qquad (20)
```

For a particular matrix, the left comparison needs only the corresponding bound on $n$ plus its number of nonzero entries. The right comparison works on all intervals and without expansion. Each **separate** product needs only two positive terms, at most $`2P`$ gates.

The easy direction is the [one-column-per-port representation](../l2-escape/bounds.md). Use one coordinate for the target and one per edge and address. For each enabled tuple use its charge at the first coordinate and one at each incident edge's indicated address. A coherent row sums to the unit target. For a covering Bob table the functional having one at the target coordinate and those table entries elsewhere annihilates every enabled column. Thus the span test separates both closures at the given weight. This proves the right inequality.

## Route once with spare paths

For the other direction fix a nonconstant matrix question. Express it by coefficient bits $`z_i`$, one per column, one parity equation per nonvacuous row and the unary permissions $`z_i\le x_i`$. Reduce to independent equations first if necessary. More precisely, a target outside the span of all columns gives a constant and otherwise a basis of original rows suffices with their original right sides. There are at most $n$ rows left, and this choice does not increase sparsity.

Use [the occurrence construction](../l2-escape/projection.md#from-variable-occurrences-to-a-simple-subcubic-graph) as in [the histogram comparison](../../reports/2026-12-27-171842-profiles.md#one-physical-switch-per-input-followed-by-copies). Split variable occurrences by equality trees and parity equations by binary sum trees, with the right side at one node. Leave a permission at its own degree-one endpoint. A variable with no matrix occurrences has a free end. Joined incidences give a simple subcubic graph of size linear in the occurrence count including permissions. Equality enforces a single value per variable and summing a parity tree enforces exactly the original equation, with extensions by leaf elimination.

**Subdivide every edge twice**, imposing equality at the new vertices. Add two disjoint extra components, a single edge and a path of length three. All this still costs linear size. Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3), with expansion reduced to at most one half. At fixed expansion and degree there is a constant $`\gamma\gt0`$ for which every guest of **vertices plus edges** at most $`\gamma v/\log v`$ is a minor. This is the additional external premise. Choose $c$ small enough. In each branch set join the at most three attachment points within a tree at their median, with zero-length arms allowed. This gives a subdivision. Each original matrix edge now has at least two relay vertices. No extra edge induced in the host need be used.

Use the local relation at each center, equality along routed paths and zero for all spare incidences initially. In the first extra component select one physical edge, prescribing the all-zero tuple at both ends. In the other pick four consecutive path vertices $`a,u,v',b`$, writing $`e=uv'`$. At $a,b$ allow precisely the bit toward the interior to be free. At $`u,v'`$ allow just the bit on $e$ to be free. All other positions of these tuples are zero. Give all still unused vertices the zero tuple. These extra tables always allow a joint all-zero assignment. Call the resulting host word $`Y(x)`$.

It contains a coherent assignment when the span answer is yes. For a no answer, a sum of equations of the routed inconsistent system is $`0=1`$ by linear algebra. At each vertex take the local sum as its parity constraint. Edge coefficients agree at both ends because the total left side vanishes. The right sides sum to one. Use the [offset argument](gap.md#the-product) to get a covering Bob column at the unchanged charge. Use only equations on the routed incidences, so **all spare edge coefficients are zero**. No condition on the other vertices is needed.

## Place an arbitrary interval

The permissions are the only varying bits and each adds exactly one tuple when enabled. The initial weight is $`B+|x|`$. Apart from $`O(v/\log v)`$ centers and reserved vertices, all vertices are relays with two initial tuples or unused with one. In particular $`B\le2v+O(v/\log v)`$. Each such relay can be padded to any size through eight by adding tuples still equal on its two routed bits. Each unused vertex can also be padded to any size through eight. This preserves the row witness and the chosen negative cover. Do not pad the six reserved vertices or any original center. The maximum available baseline is at least $`8v-O(v/\log v)`$, and all intermediate integers are attainable since positions are added individually. For any source interval of length at most $d$ starting at $r$, choose baseline $`\min I-r`$. Indeed $`r\le n=o(v)`$. Now its weights map into $I$ by a wire substitution.

It remains to prove membership in the **joint** task. The following additional maps may depend on the fixed word being tested. They are witnesses of membership only. They are never computed by the circuit.

## Six equal weights

For a **yes** word use the selected all-zero edge of the first extra component. Outside the two endpoints keep $Y$ constant. At its ends use the two singleton choices obtained by setting the edge to zero or one, corresponding to the four source wires. The zero row gives $Y$ exactly. Both row images are positive. Hole columns are covered by single holes and opposite singleton columns by the one-edge slope with inconsistent addresses. Each of the six images uses two bits at the endpoints.

For a **no** word use the other reserved path. Write the four source wires as $`U_0,U_1,V_0,V_1`$ and let $`U_1,V_0`$ be the target negative. We will realize $Y$ exactly on this column.

* At $u$ put its table in $Y$ on $`U_1`$. On $`U_0`$ put two other tuples with $`e=0`$, $`au=1`$, one spare coordinate free and the other zero. These pairs are disjoint. At $`v'`$ put its original table on $`V_0`$, and two tuples on $`V_1`$ with $`e=1`$, $`v'b=1`$ and the same spare convention. This uses only wires. Keep the two outer tables fixed. On the zero row use address one on $`au`$, zero on $e$ and zero on $`v'b`$. On the one row use zero, one and one respectively. All other nonmatrix edges can use zero.
* On the matrix paths choose two assignments as follows. At every singleton table prescribe its tuple in both assignments. These prescriptions agree. Any routed incidence with a singleton is next to a relay. All spares are zero in these choices. On every path edge with neither end a singleton, use zero in the first assignment and one in the second. Each nonsingleton matrix vertex sees a change, since every original center there has a relay neighbor and every relay has another relay neighbor. This is why two subdivisions were made. The assignments need not satisfy the original matrix relations.
* At each such nonsingleton table keep it constant if both chosen tuples belong. Otherwise apply [the exterior exchange](joint.md#negative-test). The two chosen tuples are distinct and there are at least two positions inside and two outside since the size is at most eight. Select two inside positions for $`U_1,V_0`$ and two outside for $`U_0,V_1`$. Give the first tuple $`V_0`$ if inside and $`U_0`$ otherwise, the second $`U_1`$ if inside and $`V_1`$ otherwise. Fill out the selections distinctly. Retain all other bits as constants. Unused vertices can stay constant since both assignments there are zero.

The target column gives the original $Y$. Both row images contain their respective assignments. The other opposite singleton column has inconsistent bits along $e$ and is covered by that one-edge slope. Each hole column has a completely empty endpoint and hence a cover. The private bit pairs at $`u,v'`$ give four ones combined in **each** of the six words, including on a hole. At every exchanged table each word uses two of the four positions. Thus every weight is exactly $`|Y|`$. In both constructions monotonicity of the wire substitution carries both closures to the corresponding host closures.

It follows that the test for $J$ on the projected input computes the requested span predicate on its whole interval. The only circuit substitution is the original fixed $`x\mapsto Y(x)`$ with its padding. This proves (20) with no added gates.

## Consequence at the assigned scale

At the counter setting $`k=\lceil\log(L/(18\log P))\rceil`$, some bin lies wholly inside $`[3v,6v]`$ for all large orders. Its length is $`\Theta(\log P)`$ since every bin in the common range has one of the two rounded lengths. Fixing the NOT outputs on this bin gives **one** monotone answer to all of its equal-weight products if the circuit is correct. Equation (20) therefore requires at least $`H(n,d)`$ binary gates for that answer, even though the price of each individual product is linear. This is a reduction, with no superpolynomial lower bound on $`H(n,d)`$ asserted here.

At some unspecified fixed polynomial degree, a polynomial bound for even **one** such prescribed interior interval per sufficiently large host, with widths tending to infinity, is equivalent under the minor premise to polynomial monotone cost for all binary span windows of some growing width. In the forward direction take, for each $n$, a host of order $`v=n^3`$ so the left side applies. In the reverse direction use the right side with $`P=16v`$ and shorten the supplied width if necessary to fit the interior. This is an exponent-changing comparison. At a fixed cap such as $`P^8`$ keep (20) with its distinct orders.

The connection to arbitrary circuits is incomplete. Nothing here forces a general NOT word to be uniform on an interval, or an arbitrary inexpensive test for a single product to extend to the other products. In particular (20) cannot be substituted for an unrestricted lower bound on $`K_8`$.
