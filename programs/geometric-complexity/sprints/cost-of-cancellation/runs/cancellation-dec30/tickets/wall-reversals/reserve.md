# A large endpoint face leaves a separate budget for its own comparisons

**Additional structural test for the same charge.** Use the [model and notation](common.md) with binary logarithms. Fix $`0\lt\lambda\lt1`$ and $`q=\lfloor\lambda n\rfloor`$. This time we construct one specific family of $`2^q`$ endpoint words. The specified-word guarantee of the first construction is separate.

There is a nonzero price $`w_0`$ with exposed face $J$ containing an endpoint face $E$. For **every** locally exact graph with $`G=O(D\log D)`$, at prices exposing exactly $E$ arbitrarily close to $`w_0`$ we get a list of $M$ pairwise strictly conflicting records with

```math
 \log M\ge (D-D_q)\log n-O(D\log\log n),\qquad
 z_i\ge D_q\log q-O(D\log\log n),                               \qquad (4)
```

where $`z_i`$ is the number of tied physical gates at list entry $i$. Every record labels a disjoint subcube of binary resolutions of size $`2^{z_i}`$. Thus $`G\ge\log M+\min_i z_i`$. We retain the leading contribution of the interactions **between** the two data groups. A join on disjoint bits in [the first proof](common.md) would yield only $`D_{n-q-1}\log n`$ in place of the first leading term in (4). By the same averaging and transport, order $`D\log D`$ common reversals are available on all edges of $E$.

Here is a stronger conditional consequence. Suppose $`G=(1+o(1))D\log n`$, if attainable. There are **two fixed central records** for $E$ with $`(\lambda^2+o(1))G`$ ties each such that the following holds simultaneously for every request. A request specifies any vertex of $E$ and up to $`\lfloor(\log q)/2\rfloor`$ other vertices of $E$.

* The same two central prices can be perturbed arbitrarily little for each request. On all its requested walls we obtain one set of $`G-o(G)`$ strictly reversed IDs per request, with signs preserved through their triangle seams. All segments between paired samples expose exactly the requested edge or seam.
* At least $`(1-2\lambda^2)G-o(G)`$ of the reversals already hold at the two central prices and hence are common to **all requests**. This latter estimate is useful for $`\lambda\lt1/\sqrt2`$. In particular $`q=\lfloor n/2\rfloor`$ gives a common half of the physical budget up to lower order. The unconditional order bound above may select a different pair.

There are no range or bit guarantees. The local claim uses the original graph, and the [same transfer by scaling](common.md#moving-the-same-records-across-walls) applies under uniform bounded error on all real inputs. All “winners” for an approximation refer to the exact target.

## Making the last block serve two purposes

Use $h$ ordered blocks $`I_j`$ of data bits of sizes $`b_j`$, followed by $q$ tail bits. Write $`u_j`$ for the block counts, $`u_*`$ for the tail count. Provide a mode bit $y$, one mode bit $`z_j`$ per ordinary block, one binary counter $`c_j`$ of $`\lceil\log(b_j+1)\rceil`$ bits per block and two counters $`e,f`$ of $`\lceil\log(q+1)\rceil`$ bits each. All are original bits of $`C_n`$. The negative of the following quadratic, with constant dropped, defines $`w_0`$. The last sum is over any remaining padding bits.

```math
\begin{aligned}
 H={}&(y+\textstyle\sum_j z_j-1)^2\\[0pt]
 &+\sum_j\left[(u_j-z_j-c_j)^2+z_j(c_j+\textstyle\sum_{k\lt j}u_k)+yu_j\right]\\[0pt]
 &+(u_*-e-f)^2+(1-y)e+yf+\sum_a v_a .
\end{aligned}
```

All terms are nonnegative on binary words. The zero face $J$ is proper since the zero word fails. At $`y=1`$ all ordinary data, block modes and block counters vanish. The arbitrary tail has $`e=u_*`$ and $`f=0`$. This defines $E$ within $J$ by maximizing $y$. At $`z_j=1`$ there is exactly one selected label $`i\in I_j`$, no earlier labels, arbitrary later data and arbitrary tail. The other mode bits vanish, the block counters are forced by $`c_k=u_k-z_k`$, and $`e=0`$, $`f=u_*`$. Padding vanishes throughout. Every described word occurs with its unique encoding. On $E$ projection to the tail singles and pairs gives $`C_q`$ with a bijection on vertices. We do not assume an affine inverse on that projection.

For a block $j$, let $`J_j`$ denote **all** later data including the tail and $`m_j=|J_j|`$. As in [the overlapping prefix argument](../scalar-records/blocks.md), choose independent orders $`\prec_i`$ of $`J_j`$ for the selectors $`i\in I_j`$. Give pairs within each block and within the tail weight one. Going backwards through the ordinary blocks, put

```math
 B_j=1+\sum_{\{k,l\}\subseteq J_j}w_{kl},\qquad
 w_{il}=B_j-\sum_{k\prec_i l} w_{kl}\quad(i\in I_j,\ l\in J_j).
```

Every weight is positive since the subtracted pairs are among those in $`B_j-1`$. Use the following price on $J$, summing over unordered data pairs including the tail.

```math
 A=\sum_{\{k,l\}}w_{kl}x_kx_l-\sum_j B_j z_j\sum_{l\in J_j}x_l
      -\frac{e(e-1)}{2}.
```

The last term cancels exactly the tail interactions throughout $E$ and vanishes in every competing mode. This is why the tail count is split. For selector $i$ in mode $j$, grouping later pairs by their last endpoint gives $`\sum_{l\in J_j}\sum_{k\prec_i l} w_{kl}(x_k-1)x_l`$. It is nonpositive with equality precisely at the prefixes. Reading the tied vertices in every mode recovers all orders. We have obtained at least $`\prod_j (m_j!)^{b_j}`$ distinct faces of $J$ containing all of $E$.

Take $`h=\lfloor\sqrt n\rfloor`$, equal block sizes $`b=\lfloor(n-q)/h\rfloor-\lceil\log(n+1)\rceil-4`$. For large $n$ this is positive and pays for the counters and modes, leaving $`hb+q=n-O(\sqrt n\log n)`$. The number of ordered interactions used is

```math
 \sum_j b m_j=\frac{(hb+q)^2-q^2-hb^2}{2}
              =D-D_q-O(n^{3/2}\log n).
```

The uniform estimate $`\log(m!)\ge m\log n-O(n)`$ for $`m\le n`$ follows by integrating the logarithm and bounding $`(m/n)\log(n/m)`$. Thus the log face count is at least $`(D-D_q)\log n-O(D)`$.

## Central records and the reserve

Take the derivative at $`w_0`$ and work on the whole subspace of directions constant on $E$. Subtract that common linear value. The closed zero cone is where the other vertices of $J$ score at most zero, and the strict region is dense by mixing with the price $y$. The preceding faces give different winning sets on the closed cone. The proof of [the cover inequality (1)](common.md#counting-signs-over-one-flat-face) applies verbatim to these linear gaps, with dimension at most $D$. It uses no join assumption beyond exactly these properties. Transport likewise uses just finitely many strict gaps to the competitors and convexity of each winning region. Include any strict signs at $`w_0`$ as fixed entries to obtain full length $G$ records. This proves the first bound of (4).

At **each** representative, differentiate in directions supported on the tail singles and pairs. This graph computes $`h_{C_q}`$ with at most $`z_i`$ original comparisons. For a given request apply the [prescribed join](common.md#an-exposed-join-through-the-specified-words) inside this graph with $`\lceil\sqrt q\rceil`$ anchor groups. Indeed there are at most $`2^{\lfloor(\log q)/2\rfloor}`$ column types. The base then has $`q-O(\sqrt q)`$ bits. By the same count there is a list of at least $`2^b`$ pairwise conflicting records on these $`z_i`$ slots where, now using $b$ for a bit bound,

```math
 b=D_q\log q-O(D\log\log n).
```

Take the same integer lower bound uniformly over all requests and representatives using the common dimension and size bounds. The inner records are taken before moving to the edges, so each transports its strict signs to **all** edges of that request. They cost no additional copies of a tied comparison. In particular $`z_i\ge b`$ as required. Directions lift because the tail projection distinguishes endpoint words. For sufficiently small common positive steps the first derivative signs survive and strict second derivative signs at the tied nodes become actual signs. Only finitely many representatives and compact routes are used at each $n$.

## Combining the two levels without counting a maximum twice

Suppose now that the near-equality hypothesis holds. Set $`a=\log M`$. Then $`0\le G-a-b=o(G)`$. The $M$ resolution subcubes are disjoint, so $`\sum_i 2^{z_i}\le2^G`$. Retain records with $`z_i\le G-a+2`$, losing at most a quarter. Each retained list of ties has $`z_i=b+o(G)`$ positions.

We use the [simultaneous distance estimate](../../reports/2026-12-30-060827-wall-cost.md#a-finite-simultaneous-estimate) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc`. In a binary cube of dimension $`l\le G`$, a set of size at least $`2^{l-\delta}`$ has expected Hamming distance from a uniform word at most $`\sqrt{l\delta\ln 2/2}`$. Indeed distance is one-Lipschitz per bit, so the lower tail about its mean is at most $`\exp(-2t^2/l)`$ by bounded differences, and the zero event has probability at least $`2^{-\delta}`$. For $T$ such sets the upper tail and a union bound add at most $`\sqrt{l\ln(4T)/2}`$ simultaneously outside a set of probability at most one quarter. Thus if $`\delta=o(G)`$ and $`\log T=o(G)`$, these errors are uniformly $`o(G)`$.

Fix one retained central record. For each request take $`2^b`$ of its inner records. By disjointness in $`z_i`$ dimensions, at least half have at most $`z_i-b+2=o(G)`$ ties. Complete these arbitrarily to distinct binary words. There are at most $`T=2^{O(q\log q)}`$ requests. The distance estimate on the $`z_i`$ positions shows that at least three quarters of the fillings of the central record work for **every** request, in the following sense. For each request some inner record agrees with that filling except at $`o(G)`$ positions, charging every inner tie as an error. The same exceptional set suffices across all its edges and seams because every strict sign persists.

Collect those good fillings over the retained central records, restoring all strict signs. They give a set in $G$ dimensions of size at least $`(3/4)^2 M2^b=2^{G-o(G)}`$. Apply the distance estimate again, now to this set and its bitwise complement. There are two good fillings that are opposite except at $`o(G)`$ places. Use their two central records. Outside the union of their tied sets and the $`o(G)`$ disagreements with complementation, the two records are already strictly opposite. This proves the common lower bound. For any request use its two good inner approximations to these fillings. The full end records oppose at $`G-o(G)`$ places, with the original central strict oppositions preserved. Each paired segment stays on its requested wall or seam since every gap is linear in price. The central prices work unchanged across requests even though the inner perturbations can vary.

This strengthens separate sign selection by requiring the same **two central records** before any wall is requested. The term $`D_q\log q`$ is work reserved inside the endpoint face, and the complementary term comes from the competing modes. Their sum still has order $`D\log D`$. Neither near-equality nor a superlinear improvement over that scale follows.

## Verification

[The exhaustive test](tail.py), run with `python3 -B tail.py`, checks 253,952 words including all counter assignments across five small layouts, and 3,396 tied faces with all order choices. [Budget.lean](Budget.lean) checks the interaction identity, the finite exceptional-set bound and the arithmetic of discarding heavy subcubes. Use the [Lean command](common.md#scope-and-checks) with `Budget.lean`. The three declarations use subsets of `propext`, `Classical.choice` and `Quot.sound`. This does not formalize the counting, graph semantics or concentration proof. Those are human arguments with the linked inputs.
