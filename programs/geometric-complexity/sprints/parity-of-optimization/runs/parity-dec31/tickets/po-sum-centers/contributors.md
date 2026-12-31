# Can the same maxima witness every center?

For the [signed faces](../../reports/shared-face.md) at `324856b5f06d2e90139414ca5830974b421de6bf` the answer depends on whether the graph is fixed.

* In the supplied graph there need be **no common nonzero contributor**, even allowing inherited directions, simultaneous choices of references and different bases on each patch. The failure costs linear overhead on any graph passing the whole test.
* With polynomial redesign **the same $r$ physical labels suffice** for independent local rows at every generic center of every sign. Even the child chosen at ties can be fixed in advance at every gate. A fixed list of labels imposes no additional superpolynomial cost in this model.

Neither result decides how small a graph passing the test can be. The second conclusion concerns a simultaneous choice. It does not require success for all choices of references at the designated labels.

## Exact quantifiers

Use price coordinates and zero, binary maximum and addition, arbitrary signed prices and exact values. Count each physical gate once with unrestricted fan-out. Put $`N=1+d+\binom d2`$, $`b=\lfloor d^{1/3}\rfloor\ge4`$, $`t=\lfloor d/b\rfloor`$, $`r=1+t+\binom t2`$. Use the fixed partition and zero spares. On block $q$ the spins are $`\theta_q\sigma_i`$ with $`\sigma_1=1`$ and independent free $`\theta_q\in\{-1,1\}`$. The target pyramid has apex $`(1,0)`$ and ordinary points $`(0,p(x))`$ given by singles and distinct products. Let $`W_\sigma`$ be the span of the corresponding $`(1,-p(x))`$, of dimension $r$ by the signed face argument. Write $`C_\sigma`$ for the closed normal cone of this face.

At each generic relative interior price the sum of the exposed direction spaces of **all** physical maxima must contain $`W_\sigma`$. Generic means exposed differences belong to $`W_\sigma`$, so this is equality. A finite collection of proper hyperplanes in $`W_\sigma^\perp`$ can be avoided. The required inclusion extends to the closed cone. Indeed approximate the given price by generic interior prices. Along a subsequence all maximizing lists on the finitely many wires are constant, and at the limit they can only grow.

Use one reference per physical wire, inherited from its winner at a strict maximum and from a chosen child at each tie. Add at sums. The local row of a maximum is the first child's reference slope minus the second's at a tie, zero otherwise. These rows span the tested sum for any such convention. Subtract the reference at each wire from any winning slope. Deviations at sums add, and at a maximum a change of child adds or subtracts its row. Conversely both reference slopes in a tied comparison are exposed there. Reuse the same reference at all uses, including reconvergent paths.

A common contributor below must supply a **nonzero** direction at each specified price. If a list need only contain possible suppliers with permission for arbitrary entries to go silent, the list of all maxima always works. A downstream sum is not itself a maximum.

## Which trees can be forced?

Write $`y_{qi,qj}`$ for the price on an internal pair, and call the edge favorable if $`c_{ij}=\sigma_i\sigma_j y_{qi,qj}\gt0`$. In every block of every interior price the sum of $`c_{ij}`$ across every nonempty proper cut is strictly positive. Flip just the spins of that cut in the block. Every resulting word is outside the face. Average the strict score losses over the free block signs. The fields and cross terms linear in a free sign average out. Each cut pair contributes $`c_{ij}/2`$, since the internal spin product has coefficient $`y_{qi,qj}/4`$. Thus the favorable edges connect the block.

Conversely any prescribed labeled tree can be the **only** favorable spanning tree. Use the signed equality or inequality penalties of the signed face report with weight $`b^2`$ on that tree and weight $-1$ on each nontree edge. A wrong pattern loses on a nontrivial cut, with at least one tree edge and fewer than $`b^2`$ nontree edges. Penalize wrong spares by one and tie the apex with the prescribed words. The strict gaps and all nonzero edge signs persist on a relative patch. The other blocks can have their own trees. This forces the actual tree choices even if all witnesses are selected jointly. It says nothing yet about which physical gate supplies a row.

We also use the report's unit star and its reversed spoke in the first block. Reverse edge $`12`$, add correct edges $`23,24`$, leave the rest of the star correct. A cut separating $1$ from $2$ cuts both correct paths through $3$ and $4$, more than paying for the reversal. A nontrivial cut keeping them together cuts the connected correct graph. Thus the same words win. In either family the reading $`T=y_{11,12}`$ on the first two positions in block one takes both signs for each fixed $`\sigma`$.

All patches can be taken dense in coordinates, except where a coordinate is forced zero. For each ordinary singleton one may vary a signed internal pair penalty incident to it, for an internal pair vary that penalty, and for a cross pair cancel its free-spin product by a second cross pair between the same blocks, adjusting fields and the apex. Spare coordinates are unrestricted in the annihilator. For a nonconstant sign word an inequality penalty varies the apex. The constant sign word includes the all-zero word and forces apex price zero. Each remaining coordinate hyperplane is proper and can be avoided together with the exceptional hyperplanes for any finite graph.

## Disjoint physical witnesses in one graph

Let $G$ be **any** graph passing all the ranks, of size $s$. This is a failure test on supplied witnesses. No value of an output is prescribed. Choose $`K=100(d+1)^4`$. At the displayed centers, taking only unit stars in the other blocks if desired, $`K|T|\gt\max_i|w_i|`$ where $w$ includes the apex price. Indeed $`|T|\ge 2`$, there are at most $`d^2`$ pair penalties of magnitude at most $`b^2`$, and the total absolute contribution from one to any coordinate after dropping constants and tying the apex is at most twice its magnitude. The inequality persists on smaller patches.

Form the following auxiliary **signed expressions** by pairs of allowed wires. Start the running maximum at $`K|T|`$ and compare successively against $`w_i,-w_i`$ for all coordinates. Denote the result by $h$. For each of the two signs form

```math
 H_\pm=2h\pm4KT,\qquad X_i^\pm=\max(w_i+H_\pm,0)-\max(H_\pm,0).
```

A pair $`(a,b)`$ denotes $`a-b`$. Negation swaps slots, sums add slots, and the maximum of two pairs uses

```math
 (\max(a+e,c+b),\,b+e)\qquad\text{for }(a,b),(c,e).
```

This introduces one maximum and boundedly many sums. In particular take $`|T|=\max(T,-T)`$ in this representation. The physical comparison gap equals the difference of the represented quantities. Its reference slope difference is exactly the corresponding difference of the two slot differences. These identities persist at a shared wire by the one reference convention.

Use two disjoint copies of the graph's gates in this representation on $`X^+`$ and $`X^-`$, with zero represented by two zeros. At every nonzero price one shift is at least $`2h\gt0`$. The two input selections for that copy are strict and the represented input equals the original coordinate, with exactly its slope, even if $h$ itself ties. Inductively every old tied row is reproduced at its corresponding physical comparison. Thus all ranks survive, including if a price generic for the new graph was exceptional for the old graph, by the closed-cone observation.

Where $`K|T|\gt\max_i|w_i|`$, the initial sign comparison and the entire scan are strict. All auxiliary maxima there have singleton exposed faces, including those for a coordinate forced to zero. The opposite shift is $`-2K|T|`$. Both input selections in that copy are strictly on the zero side. At every represented wire the two slot values coincide and the two reference slopes coincide. At every represented maximum the local row is zero. The row argument within that copy and its ancestors shows that **even the complete exposed faces** are singletons. This checks the possible leak through ties of inherited slopes, strict winners and reconvergent sums.

Thus positive and negative readings give disjoint sets of nonzero physical contributors. Take either two trees distinguished by presence of edge $`12`$ or the two spoke controls. No choice of witnesses, simultaneous or otherwise, restores a common nonzero label. This works for every sign in the same transformed graph. Overhead including both copies is $`O(s+N+\log K)`$ total, linear in $s$ for the stated scale. To see the last assertion, all nonspare singles and pairs must occur as inputs to the graph since some required direction reads each of them. Each gate has two slots and $`tb=d-O(b)`$. For a single-output padding convention feed all tested maxima to twice their sum with no further maximum. This adds linear cost and is even on all integer prices.

## Fixed labels after redesign

Now take any graph passing the test. Give its $g$ maxima the first-child convention at ties. Form the table $R$ of $g$ local rows, with strict rows zero. There are at most $`3^g`$ possible tables because all reference slopes are determined by the ternary outcomes. This count is joint over all signs, prices and consumers. Restrict attention to tables of rank at least $r$. The coordinates are integral, so ranks computed over the rationals suffice.

**Simultaneous mixing.** There is one $`r\times g`$ integer matrix $A$, entries in $`[0,3^g]`$, such that $`AR`$ has rank $r$ for every such table. Suppose $k$ coefficient rows have been chosen with independent images at each table, $`k\lt r`$. For each table fix a pivot row outside the span of its $k$ images. If every next coefficient vector were bad, label it by a table where its image belongs to the old span. For that label all its coefficients except the pivot determine the pivot uniquely, by subtraction. With $`L=3^g+1`$ this would cover at most $`3^g L^{g-1}\lt L^g`$ vectors. Continue for $r$ steps. This is a nonuniform counting statement, with no charge assumed for finding a matrix and full gate cost for using it.

**Physical realization.** For each original maximum use its two actual children again in reversed order in a fresh twin. Keep the original children throughout, even if another twin is available upstream. The two maximum values are identical everywhere. With first-child references their slope difference is the original row at a tie and zero in the strict case. For each row of $A$ compare the weighted sum of original maxima to the same weighted sum of their twins. Use ordinary doubling and sums for integer multiples. These $r$ comparisons always tie and their local rows are exactly $`AR`$. Every reference is fixed by one global convention. The cost is $`O(s+r g(g+1))`$, including a final doubled sum if wanted. No gate is charged anew for changing its row with the price. This does not say that the two equal-valued arms differ as functions, or that perturbing the price can separate them.

The two tests can be applied in succession. Tree variation forces no lower bound by counting the different lists. The price dependence can all reside in shared predecessors of a fixed list. Conversely one cannot assume this normalization for free in the original graph.

## Controls, comparison and coverage

* The [sprint controls](../../../../SPRINT.md) allow every residue among hidden terms of $`\sum_i\max(0,w_i,2w_i)`$, while the extreme slopes are even. The tests incorporate all maximum wires, never prune by the output residue and permit doubling the whole measurement.
* In $`\max(w_1,\sum_{i\gt1}\max(0,w_i))`$ one physical label has exponentially many rows by fixing the later signs and tying the first price. Mixing deliberately retains this freedom.
* For two disjoint matching swaps the four incidence vectors form a parallelogram of affine rank two. They are coexposed by rewarding edges of the two disjoint squares, with all other edges losing. The masking and mixing arguments work for such a rank test too when supplied with the corresponding centers. They imply no size exclusion for matching. Only the tree calculation here uses the particular repeated sign constraints.

The [star direction comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-110827-star-directions.md) section 4 joins backward loads for a signed representation and counts variable directions. The [signed blocks comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) changes the partition to avoid prescribed spaces. Both comparisons use snapshot `324856b5f06d2e90139414ca5830974b421de6bf`. Neither supplies a charge for variable rows at fixed labels in this fixed partition. The [anchor test](../../reports/anchor.md) at `2de14f5184095ff3a06eb16240f82d47e2ebc864` concerns stronger wall requirements. Its good and bad patches alone do not give the disjointness assertion for graphs satisfying all the ranks.

The pair arithmetic is standard, compare Zhang, Naitzat and Lim, [Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6). Avoiding finitely many proper subspaces on a grid is elementary and also follows from [Alon, Theorem 1.2](https://web.math.princeton.edu/~nalon/PDFS/null2.pdf) applied to a product of linear forms. The applications here concern physical tie conventions, inherited exposed directions and simultaneous witnesses. Priority and independent review are open. Searches covered the published program index and semantic paper index for signed directions, tropical rational functions and piecewise linear comparisons, plus the academic graph's arXiv metadata through 2026-12-29, S2AG CS of 2026-11-10 and Crossref links of 2026-07. Reference and citation checks used `arXiv:1805.07091` and its preprint DOI. The PMLR edition has a separate proceedings locator. The graph did not resolve DOI `10.1017/S0963548398003411` for the older grid theorem. Coverage of early citations, other editions and non-CS material is incomplete.

[Lean on masks](Mask.lean) verifies the paired value, slope, live and inactive identities, strict scan and cut-sum implication. [Lean on mixing](Fold.lean) verifies the finite avoidance, simultaneous independence and twin identity. The proofs use at most `propext`, `Classical.choice` and `Quot.sound`. The geometric reductions, graph induction, application and cost bounds are written proofs. [Exact replay](replay.py) tests a two-block fixture with $`b=4`$, $`t=2`$, one spare and all eight normalized signs. It checks 144 dense integral centers including 16 labeled trees per sign, the spoke controls, a reconvergent repeated sum, complete nonflat flags, one fixed matrix on this sample and the three controls. This fixture separates the small test parameters from the asymptotic partition.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/replay.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in Mask Fold; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$f.lean" || exit 1; done)
node graph/github_math.cjs "$D/contributors.md"
```
