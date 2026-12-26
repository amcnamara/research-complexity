# Turning bounded traffic into actual independent slots

Write $`G_s`$ for the torus of side $s$ with the eight unit moves from [the fixed construction](test.md). Use the physical side $`R=\lfloor\sqrt{h/C}\rfloor`$. This lemma permits an intermediate torus without changing the physical host.

**Lemma.** Fix any finite constant $`J\ge1`$. There is a constant $K$ such that the following suffices for a restriction to $t$ designated seeds at side $b$. Set $`s=\lfloor R/K\rfloor\ge1`$. Pair left and right vertices in each smaller graph by index, calling each pair a label. Place the labels at points of $`G_s`$ and supply a walk there for every valid edge, from the label of its left end to the label of its right end. Stays and repeated points are allowed. Require at most $J$ labels and interior visits combined at any one point, counting a private label for **every** interior visit, even on repeated paths. No bound on the number of steps in a walk is otherwise needed.

This sufficiency lemma extends the [verified placement argument](https://github.com/amcnamara/research-complexity/blob/d01d25898d7fe809037b934fecd1343c11f7f01c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-signed/review.md#testing-the-restriction) at a **constant** change of scale. We include the details because $J$ can exceed the number of indices of the fixed host.

## Placement through a final constant change of scale

Give each original or private label a singleton request. Each step between distinct labels is a segment request. Use one identity step for a stay between distinct labels. An edge from a label to itself may just be taken locally. There are at most seven requests per label, counting three original incoming and three outgoing edges. This uses the degree bound on both shores. Each private label has just its two steps and its singleton.

Use $`\rho=R/s\in[K,2K)`$. Independently for every label at $`u\in\{0,\ldots,s-1\}^2`$, choose a representative $`X_u=\lfloor\rho u\rfloor+a`$ where $a$ is uniform on $`\{0,\ldots,K-1\}^2`$. Subscripts here distinguish labels even if their locations agree. Cells belonging to different points are disjoint by the interval spacing. A segment $`v=Mu+c-sk`$ uses a linear shear or identity $M$ and a signed unit or zero $c$. After moving by $M$, correct by the integer displacement

```math
X_v-MX_u+Rk=\rho c+(X_v-\rho v)-M(X_u-\rho u),
\qquad (10)
```

of sup norm at most $`5K`$. Distinct labels in one cell still have independent representatives.

Use a fixed word of $`O(\log(K+2))`$ moves for each correction, by [short translations](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/routing.md#short-translations). In brief, with $A$ the product of the upper and lower positive shears, $`A^j+A^{-j}=\tau_j I`$ for $`\tau_0=2,\tau_1=3,\tau_{j+2}=3\tau_{j+1}-\tau_j`$. Greedy digits in $`1,3,7,18,\ldots`$ are at most two. Conjugate a translation by $A$ and add the next digit translation, then do the negative powers separately with $`A^{-1}`$. Each digit costs a bounded number of letters, including the unit translations realized by inverse shear followed by shifted shear. Thus each request visits at most $`P=O(\log(K+2))`$ positions.

For any physical point $z$ let $`p_e(z)`$ be the probability request $e$ visits it. For a fixed move type, displacement and step index the starting point is uniquely determined by $z$, since the prefix acts by a permutation. There are at most $J$ source labels in that cell with at most three outgoing steps each. For a specified request the required pair of representatives has probability $`K^{-4}`$ since (10) also fixes the endpoint. Count the joint event without conditioning on the displacement. Hence

```math
\sum_e p_e(z)\le J/K^2+9(10K+1)^2 P\cdot 3J/K^4
=:\mu=O(JP/K^2).
```

Forbid the event that two requests having disjoint label sets both visit a specified $z$. Their visit events are independent. For any one request $e$, summing over its possible partners and points gives total bad-event probability at most $`P\mu`$ since $`\sum_z p_e(z)\le P`$. One bad event involves at most four labels with at most seven incident requests each. The sum of probabilities over its closed dependency neighborhood, joining events sharing a label, is at most $`28P\mu\le 1/4`$ by taking $K$ large after $J$. The [asymmetric local lemma, Theorem 1.1](https://arxiv.org/pdf/0903.0544#page=1) applies with parameters twice the nonzero probabilities. The product of the complementary parameters in a neighborhood is at least one minus their sum, hence at least $`1/2`$.

Fix a successful choice. At any visited point, all visitors must share an endpoint label with any one chosen visitor, so at most 14 requests visit. Concatenate each edge's segments and erase cycles, retaining a single point for coincident endpoints. A remaining interior visit can be charged to a segment visiting that point, with distinct logical edges using distinct requests. The original labels there are charged to their singletons. Thus at most 14 old indices per point suffice regardless of $J$.

## All sizes and slot positions

At each original label and each interior visit give the two shores a private common old index at its representative, possible by $`B_*\gt20`$. For a logical edge follow the list from the original left index through the private indices to the original right index. Each step links the left of its previous index to the right of its next. Put the edge bit on the first link and one on the rest. Put a twin edge at one for each private interior index. For a single-point path take the direct pair with its bit by the stay move. Do not add automatic twins at logical endpoints. Pairs are unique by private interiors and simplicity of the logical graph.

At each interior index, both shores must use the twin together or both must use the forward links. This forces a whole logical edge selected or unused. Conversely a logical matching extends by taking entire selected paths, and twins on unused interiors. Unallocated old indices are pinned to twins. Apply [the port pinning](test.md#pins-on-exactly-the-prescribed-slots), with all other external positions zero. This realizes exactly all valid independent edge bits.

At least $`B_* R^2`$ physical slots are ignored because the first port of each old left vertex has at most one internal and one external edge. The number of smaller labels is $`tb\le Js^2`$. Enlarge the fixed $K$ so that $`5Js^2\le B_*R^2`$. This supplies distinct ignored slots for every other position, even with two extra ignored inputs per copy. Any remaining slots can be fixed consistently. This proves the lemma.
