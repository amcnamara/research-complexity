# Which bank errors force large proof tables?

**Refuted for one pair per edge.** There are degree-three graphs with $m$ vertices and $`\mathrm{cw}(C)\ge m/80`$ on $`C=L`$. On the full cube the bank has an exact one-NOT redesign with at most $`216m+40`$ binary gates and one rectangle per physical high matrix. Its low cofactor misses a true point on **every** consistent orientation. On every edge the high cofactor falsely accepts a prescribed conflicting pair alone with the same singleton bank marker. Thus the proposed right hand side is only $`O(\log m)`$.

The key freedom is to satisfy the occupied, consistent inputs by choosing a fixed **number** of ports without always choosing one at each vertex. If two ports occur at one vertex, the conflict term of the target can already make the output true. That freedom changes both the lower bound and the upper construction.

## Three comparisons for reuse

1. [Counterexample, (1)–(5)](counterexample.md). Two paths choose ports in matching pairs of vertices. The vertical report decides which path supplies which vertex. At a single actual gate, splicing two passing proofs can lose a whole layer. Each splice passes, with a conflict at a single vertex in every matched pair. A shared path recurrence and a different guard preserve the supplied low cofactor everywhere. The high cofactor is exact on every unselected isolated conflict.
2. [Carving width on port names, (6)–(10)](names.md). Make $J$ on the individual raw ports, with an edge for each required false positive. For **any** seed and any exact redesign with the stated errors,

```math
\mathrm{cw}(J)=O_\Delta\left(1+|T|+\log_2\frac{1+B_*w_*}{\alpha}\right).
```

   For the fixed seed $`h=x_0\lor yx_1`$ and singleton $`T=\{y\}`$ this identifies exactly when a pattern is affordable. With $`k=\mathrm{cw}(J)`$, shared counting gives $`O_\Delta(m^2)`$ binary gates and at most $`2^k`$ rectangles per matrix. Filtering conflicts in the count recurrence gives $`O_\Delta(m^2 4^k)`$ gates and width one. Both have $`\alpha=1`$. With polynomial size and inverse polynomial $`\alpha`$, polynomial covers are possible exactly for $`k=O(\log m)`$. On the very same total function one can change only the prescribed words, still one pair per edge, and force exponential covers for polynomial size and $`\alpha\ge2^{-o(m)}`$.
3. [Density, (11)–(15)](density.md). If at least $`2/3`$ of the **opposite-endpoint disagreements on each edge** of $C$ have the error, the requested bound on $`\mathrm{cw}(C)`$ holds for every seed. No tests at a single vertex or occupancy promise on splices are needed. A sign invariant forces linkage along paths and a partition of the tree for $J$ gives balanced cuts for $C$. For every smaller fixed fraction, subdivided graphs and the filtered count recurrence give counterexamples with width one. The fixed degree cap may grow with the requested fraction.

All prices count a shared binary gate once, including the guard. The single unary NOT is additional. The only probability measure in the hypothesis is uniform independent edge reports. There is no computational error in the redesigned output. The errors are those of freezing the NOT at one of its two values.

## What changes

The [assigned edge-report comparison](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/reports.md) proves (21) for a switch where a true splice must occupy every vertex. Its bank argument (20), (23) uses more conflict tests, including disagreements at a single vertex, and ends with a possible swap of suppliers. The family here realizes that swap simultaneously at many vertices. The new density bound recovers the order of the proposed cut bound without the extra tests. It does not give the sharp exponent in (20) or alter the full-bank extraction in (23)–(25).

The [disjoint-pair review](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) covers the historical equivalence with at most one miss and arbitrary redesigned guards. The [one-pair review](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) separately treats the later equivalence for one pair with one outgoing wire each. Neither review establishes either universal polynomial bound or reviews the present result. The counterexample uses an easy seed with no missed prime. It admits a linear positive implementation by substituting the positive formula for $h$ in the target. Thus there is no separation for removing one NOT. The [reuse obligation](../../../../../../OBLIGATIONS.md) stays open.

**A consequence for extraction.** Suppose $`\mathrm{cw}(L)=\Omega(m)`$, $`|T|=o(m)`$ and $`\log_2((1+B_*w_*)/\alpha)=o(m)`$. On $`\Omega(m)`$ edges, **more than a third** of the opposite-endpoint disagreements must each give a positive circuit for the entire $T$-face of $h$ by restriction. Indeed the edges of error density at least $`2/3`$ have carving width $`o(m)`$. Restoring a deleted edge raises width by at most one. Each of the other edges has the claimed fraction of pairs with no high error anywhere on the face. The high cofactor always dominates the target, so it is exact on those restrictions.

**Next decision.** Retire the one-pair-per-edge test for this bank. The correct pairs may depend on $T$. A distinct question is whether positive restrictions obtained from the same high circuit on many small faces can be combined efficiently to cover the seed. Exactness at even one unselected conflict on the *entire* bank would already supply a positive implementation of $h$. The upper constructions use the small positive data operation in (2), so give no general way around that cost.

## Comparisons with published work

* **Graph input.** [Jakes-Schauer, Anekstein and Wocjan, Definition 12](https://arxiv.org/pdf/1908.11034#page=8) describe the carving tree convention. We count crossing edges and root by subdividing one tree edge. [Enright, Meeks, Pettersson and Sylvester, Lemma 4.2](https://arxiv.org/pdf/2108.04786#page=12) ([journal](https://doi.org/10.37236/11602)) already give expansion for the uniform union of paths. We use the [earlier internal balanced-cut calculation](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md). The use here is to split each vertex across two layers while permitting the loss of one layer in a passing splice.
* **Covers.** For decomposable negation normal form, compare [Bova and coauthors, Lemma 3 and Corollary 2](https://arxiv.org/pdf/1411.1995v3#page=9) on expander graph formulas and their [IJCAI 2016 Theorem 6](https://ijcai.org/proceedings/2016/147) on balanced rectangles. [Amarilli and coauthors, Theorem 8.3 and Lemma 8.4](https://arxiv.org/pdf/1811.02944#page=39) give a treewidth lower bound for complete decomposable circuits on bounded arity and degree monotone CNFs and a completion bound. Those rectangles split **assignments** on disjoint variable parts. Here the rectangles are on **proofs and contexts**. Raw names can occur repeatedly, even on both sides of the same cut. Bound (6) uses the mass of orientations avoiding names and the absence of conflicts between the two unions of names in a passing rectangle.
* **Density.** [Nagy, Theorem 3.9](https://doi.org/10.37236/533), as stated by [Badakhshian, Falgas-Ravry and Sharifzadeh, Theorem 2.3](https://arxiv.org/pdf/2305.05713#page=8) ([journal](https://doi.org/10.37236/12463)), gives a threshold $`1-\lambda^{-2}`$ for tree transversals with largest adjacency eigenvalue $\lambda$, tending to $`3/4`$ on paths. There the denominator uses all cross pairs and the objective selects one vertex per part. Our denominator includes only opposed reports, and we require connection between the two end parts by a walk that may revisit parts. The proof of the $`2/3`$ threshold uses independence of the two incident bits at internal vertices.
* **Negation budgets.** The [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) permits a nonmonotone resulting function. [Kardeş, version 1, Theorems 5.2 and 6.3](https://arxiv.org/pdf/2612.00464v1#page=10) address fixed savings from a logarithmic budget and a separate conditional statement under $`\mathrm{NP}\subseteq\mathrm{P/poly}`$. Neither supplies an implication for these two frozen cofactors.

**Priority open.** The comparison used the program index, earlier research and semantic retrieval with stale local vectors, plus searches on carving width, path expansion, decomposable circuits, multipartite density and transversal trees. The local snapshots covered arXiv metadata through 2026-12-25, Crossref mappings from 2026-07 and partial S2AG computer science data from 2026-11-10 with citing years from 2020 and abstracts from 2018. Reference and citation lookups under preprint and published identifiers where available were incomplete. The local graph found only three incoming citations for the path expansion paper and one for the transversal trees paper. We checked the accessible primary statements online. For Nagy we used the abstract and later theorem restatement. We did not resolve the complete text of the related [journal paper](https://doi.org/10.1007/s00224-019-09930-2) and [correction](https://doi.org/10.1007/s00224-020-09971-y). No external priority claim or independent replication is assumed.

## Reproduction and verification limits

Run the checks from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
ticket=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bank-errors
python3 -B "$ticket/check.py"
python3 -B "$ticket/counts.py"
python3 -B "$ticket/density.py"
(
  cd lean || exit 1
  for file in Route Names Density
  do
    lean --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
```

The circuit test covered all 8,388,608 words and 198 physical matrices for each of two prescriptions on four vertices. The count audit compared 1,820 subsets for each of three selections. The density audit exhausted the local sign statistics through degree six and checked the sharpness construction through ten extra leaf bits. The individual notes give the measurements.

All 16 reported Lean declarations passed. In [Route.lean](Route.lean), `vertical`, `horizontal`, `lost` and `seed` print no axioms. The five others print `propext`. In [Names.lean](Names.lean) only `same_column` prints an axiom, `propext`. In [Density.lean](Density.lean), `start` and `step` print `propext`, `Classical.choice` and `Quot.sound`. The endpoint `finish` uses `propext` and `Quot.sound`. The formal claims are local. The global proof inductions, carving estimates, probability bounds and conversion to gate and matrix costs are hand arguments.
