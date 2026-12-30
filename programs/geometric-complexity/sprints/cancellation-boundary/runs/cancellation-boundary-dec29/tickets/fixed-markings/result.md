# One fixed inventory can hide one long relation

**TORSION · Candidate.** On a fixed filled host, varying only the designated curves can give $`11^{N/2-1}`$ distinct relations on a list of $N$ simultaneously active labels, for even $`N\ge4`$. Every proper labeled sublist of this circuit admits a paired isometry. Those maps agree on the spans of the **named** labels they share. Yet agreement on the **actual intersection** of just two different deletion spans forces the choices to coincide. The whole-inventory countertest is stronger still. In these examples, retaining the entire unpointed collection in each comparison and revealing one designation at a time recovers them all.

The cost belongs to reporting the additional relation. One and the same pair of score descriptions can ignore all the choices, even after a common Minkowski addition or an affine coordinate change. This rules out inferring that reporting cost just from a requirement to represent all named scores and ties on the same manifold.

[Algebra and sharp bound](circuit.md) · [Fixed installation](realization.md) · [Whole-inventory rigidity](inventory.md) · [Face tests and prices](comparisons.md) · [Prior work and replay](prior.md)

## What the observer can identify

Fix the entire mesh, its five-sheet covers, all original probes, a separate order control at every label and all disjoint alternatives before any scores. Compare designations on the identical classes. Every label retains the same readings across choices, all signed values and every tied class. This strengthens [the earlier return](../lift-invariance/result.md) at `e1b104c1b15018cc140d137882fe678b277cfa63`, where the large family used many blocks and changed fillings.

For the main separation allow one common identification of the following observations.

1. Give the fixed host and raw catalog without pointers, all original actions and controls, the complete score table, and any identical pair of descriptions for the score. Give the ambient integral homology with its torsion pairing on each class, all pairwise linking numbers modulo one of the selected lifts and their common reductions modulo the circuit prime.
2. Give the paired spans of every proper position sublist of the circuit with all their labeled inclusion maps, and the ambient isometry type of each such list. A position includes every lift. Outside tests may always be included. Even the alternatives **within retained slots** may be compared under one permutation per slot across all views and classes. The maps agree on shared named spans, including those alternatives.
3. Separately give the entire **unpaired** diagram of individual cyclic subgroups, their sums, intersections and quotients under one group isomorphism, even for the full list. Both comparisons induce the same slot identifications, the same reductions and the same correspondence of sums and intersections built from retained subgroups.

These observations have the stated identifications simultaneously, with a single change of coordinates on the unpaired diagram and a compatible family on the paired spans. They do not include the physical pointers into the printed catalog, the actual common ambient coordinates of all designated generators or their identification as elements of the unpaired diagram. Numbering every curve in a fixed mesh does nothing by itself if the only pointer data are the abstract observations above. Reading the actual pointers settles the question immediately. Matching an entire paired catalog in each partial comparison, even allowing fresh permutations of the omitted slots, also has a different answer below.

## What changes the answer

On one transposition copy the columns reduce to a minimally dependent list of rank $`N-1`$ and have a primitive relation with all coefficients units modulo $`p^2`$. Normalize the final coefficient to one. At fixed reductions and full Gram matrix with reduced rank $r$, at most $`p^{N-r-1}`$ such relations are possible. With unit norms and at most $D$ nonzero entries per reduced Gram row, including the diagonal, the bound is $`p^{N-\lceil N/D\rceil-1}`$. The construction attains it for $`N=gD`$, $`N-g\ge2`$ and $p=11$. Even at $D=2$ this is **one circuit**. No relation lives on a proper sublist.

| Access | Consequence |
|---|---|
| Proper paired spans with the interfaces above | All $`11^{N/2-1}`$ relations at width two are possible. The generated order and all Gram entries stay fixed. |
| Actual overlap of two deletion spans | Each spans the same full module. For distinct settings the image of the difference on the intersection has order $p$ per copy. One transition column recovers the entire normalized relation. |
| A single paired map on all the individual cyclic subgroups | Unit norms allow only signs. The full relation distinguishes the settings even with freely reindexed lifts. |
| Whole inventory with every set of $r$ designations erased in turn | With $M$ alternatives in $N$ disjoint slots the number $L$ of remaining full orbits satisfies $`L\le(M/N)^r`$. For one erasure $`M\ge NL`$ is sharp in the abstract model. |
| All proper sublists of the literal whole triangular list | A known zero always exists. Deleting it and restoring zero determines the full type on each class. |

For the whole inventory with offsets in the isotropic directions multiplied by $p$, let $`H_i`$ consist of translations preserving the alternatives in slot $i$. If the visible sets $S$ cover the slots, the exact residual number of relations is the cardinality of

```math
\bigcap_S\ \sum_{i\notin S}H_i.
```

Thus if at most $b$ slots affect any one coordinate of the offsets, views pointing to those slots together suffice. The installed circuit has independent offset directions, so $b=1$ in the difference basis. Achieving the abstract single-erasure bound by repeating shared directions everywhere pays for nonlocal incidence too.

## Exact reporting cost

Let $d$ slots vary independently with $p$ alternatives each. At a supplied fully active class require one fixed decoder to answer **all** candidate weighted zero-relation tests on the circuit component, with one message chosen before the queries. Existence of a nonzero lift per slot giving the relation suffices. Only the actual normalized relation succeeds, even forgetting signs and sheet names. Give the first three observation interfaces for free and no other setting-dependent information. Then the minimum fixed-length message is

```math
\left\lceil d\log_2 p\right\rceil\ \text{bits}.
```

All $`p^d`$ settings have the same free data, so the messages must distinguish them. Encoding the index in base $p$ and converting to binary suffices in polynomial bit time. With randomness independent of the setting, including shared coins, success at least $`1-\epsilon`$ for the whole answer on every setting requires $`2^\ell\ge(1-\epsilon)p^d`$ for an $`\ell`$-bit message. Fix the coins, count successes under a uniform setting and average. This is no claim about a single preannounced test.

The implementation uses $`N+(p-1)d`$ test curves in those slots. More generally disjoint pools of sizes $`m_i`$ can specify at most $`\sum_i\log_2 m_i\le\sum_i(m_i-1)`$ bits of choice. Given the designation, the normalized coefficients or one transition column take $`O(N)`$ ring operations and fixed-size entries, or $`O(N\log N)`$ indexed bits. One deletion isometry has linear cost in factored form. Explicit dense matrices for all $N$ deletions in the linear-size circuit component would use $`O(N^3)`$ entries. There is no need to list the exponentially many queries. Any other setting-dependent auxiliary output counts toward the message.

Another exact repair is $d$ external scalar pairings in a common frame. Pair variable column $`b_j`$ with a fixed dual to $`t_j`$ supported on its own triple, for instance the inverse of its first coordinate on the first axis. Normalize the fixed linking unit and remove any known unit used to isolate the component. This reads $`w_j^{-1}`$. In this scalar model each query pairs a prescribed linear combination of the marked columns with a fixed ambient vector on that component. Even adaptively, the reduction of the answer at each node is fixed, so each answer has at most $p$ possibilities. Fewer than $d$ such readings cannot distinguish all settings.

## Scope on the common host

* With literal maximum order $`1+120b_i`$, on $`b^2`$ independent matching prefixes a single circuit has $`11^{b^2/2-1}`$ possibilities throughout $`(b!)^2`$ tied permutations for even $b$. On the $`3m`$ port XORs there are $`11^{3m/2-1}`$ through a $`2^m`$ tie. Freezing **every** two-port pointer leaves $`11^m`$ choices. These occur on elementary faces with respectively $`4b^2`$ and $`16m`$ nonnegativity inequalities.
* With those literal orders an additional local selector construction also hides one relation on the entire **active** list at a chosen matching or mixed assignment. Every other assignment can have its entire list matched. To include even the positions with known zero bits we give two fixed affine recodings. Complementing selected readings works at the target. Adding a separate constant component multiplies maximum orders by $961$ and gives $`31^{N/2-1}`$ settings at every class for the even full lists. The original control readings remain available in both variants.
* The fixed installation uses $`\Theta(n^2)`$ tetrahedra, bounded combinatorial lengths and $`O(n^2\log n)`$ printed bits under the earlier geometric template arguments. The hyperbolic conclusion relies on the candidate zero-linking replacement. Cover uniqueness is unnecessary. The algebra is independent of those geometric premises.

**Decision for GLUE, WILD, CROSS and RED.** Retire a fixed-base inference from the count or reconstruction cost of these relations to necessary cost of the score pair. Reopen only with a priced reason an arbitrary pair must supply a common marked identification or some information that survives minimizing over designations. First stress such a reason on the two elementary faces with a common segment, including its tied direction. The unrestricted cancellation question remains open.
