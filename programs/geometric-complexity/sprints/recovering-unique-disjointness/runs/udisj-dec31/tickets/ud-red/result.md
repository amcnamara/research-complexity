# What survives a change of lift

**RED · [slack](../../../../../../OBLIGATIONS.md) · candidate.** [Assignment](../../../../SPRINT.md) · [Program objective](../../../../../../CONTROL.md) · Entry revision `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

**Decision.** A cheap shared addition can spoil every coordinate test with visible singles in a particular presentation, including fresh optimization. The same group lower bound fails after a change of lift at the original cost. The explicit examples also admit one exact group outside the coordinate model. I found no cheap pair defeating every allowed extraction and no unrestricted lower bound beyond the benchmark.

## The same bodies, different group counts

Let $`D=n(n+1)/2`$. Use real polytope lifts, count inequalities only, and allow affine outputs, equations and unbounded fibers. Begin with any formulations of $`Q_0`$ and $`R_0=C_n+Q_0`$ at costs $`a_0,b_0`$. The addition $Z$ in [the coupled construction](tightening.md) is fixed before any prices, with one signed sorting network of $`g=O(n\log n)`$ comparisons per physical position. For the bodies $`Q=Q_0+Z`$ and $`R=R_0+Z`$ the exhibited costs are

```math
 a=a_0+2ng,\qquad b=b_0+4ng.
```

Each group keeps all columns. It chooses one translation, one preimage per distinct selected point shared by all its rows and a simultaneous tightening. The quantity bounded is the fresh support excess divided by the prescribed positive row scale. True supports and both specified levels on the first body are required.

| Positive lift and choices | Verified group statement |
| --- | --- |
| Coupled, $`k\ge3`$ free bits with all their singles readable. New coordinates, signs, pins, faces, projections, prices, preimages and duals allowed per group. | At unit loss, $`L\ge\binom{k}{\lfloor k/2\rfloor+1}`$. With only $r$ independent linear combinations of free singles readable the bound becomes $`L\ge 2^r/(k+1)^2`$. |
| One replacement, uniform over all coordinate cubes. Choose a cube and then partition its rows. The projection can hide the singles. | At zero loss, $`L=O(2^k/D^{4/5})`$ for $`k\ge\lceil24\log D\rceil`$. A separate replacement gives $`O(2^k/k^2)`$ at all sizes. |
| Product replacement, with any embedding available on the initial pair. | Every initial success transfers with the same groups and losses. An independent copy costs $`2ng`$ on the positive side. The saved $`2ng`$ pay for either replacement above. |

The first two rows concern the same budgets for all sufficiently large $n$. At $`k=\lceil40\log D\rceil`$ the change saves a factor of at least order $`D^{4/5}/\sqrt{\log D}`$ on fully observed coordinate cubes. The second row is an achievable count. Its guarantee is still far above the $`L\le D`$ example in [the conditional transfer](../ud-extract/transfer.md) at `3f81e3e52cf1cf61413d3e04a93af16e00b6c814`. No extraction guarantee at the needed scale follows. If the initial pair is only hypothesized cheap, the augmented pair fits the strict sprint premise when $`a_0+b_0+6ng+1\lt D^{3/2}`$. The entire overhead must be charged.

## Pricing a proposed replacement

[The exact matrix test](replacement.md#1-exact-test-including-cross-group-constraints) minimizes nonnegative rank for a single lift before the group operations. Its simultaneous columns include every vertex of the original positive body, a nonnegative offset for each group and all residual columns across every row. The row extensions and physical representatives may be chosen. This accounts for dual reoptimization, free face equations and changes of projection. Separate factorizations of the desired diagonal blocks alone do not supply these data.

A useful one-group consequence illustrates the cost. Fix a face and projection, projected points $`z_B`$ and upper bounds $`H_i`$ at prices $`w_i`$. Assume the points are feasible there. Let $`S_{iB}=H_i-w_i\cdot z_B`$ be nonnegative with nonnegative rank $m$. Write $c$ for the codimension of the affine hull of the points in projected space. With $`b_*`$ the minimum cost of a lift of the **original** body $R$ passing this test,

```math
 \max\{\mathrm{xc}(R),m-1\}\le b_*\le
 \mathrm{xc}(R)+m+c+\mathbf1_{\{c\gt0\}} .
```

Indeed LP duality factors the achieved slacks. A single constant factor pays any unused cap, and can be omitted when the caps must be attained. For the upper bound, take $`S=UV`$ with $m$ terms. Project affinely onto the hull of the $`z_B`$ by a retraction $E$. Append variables $y$ and equations $`Uy=(H_i-w_i\cdot E(z))_i`$ where $z$ is the projected output defined even before restricting to the face. Choose an affine basis among the points and interpolate the corresponding columns of $V$ at the retracted point. This gives a solution for every $z$. Impose $m$ loose lower bounds on $y$, valid for the interpolant over the compact body and for all selected columns. When $`c\gt0`$, write the affine hull as $`h(z)=0`$ in $c$ coordinates. Append loose upper bounds on the coordinates of $h$ and on minus their sum. At the selected preimages use $`y=V_B`$. Tightening now forces $`h=0`$ and $`y\ge0`$, giving all the caps. This gives an additive cost comparison. Invoking it at the original budget would require room for the new inequalities. Assuming small $m$ on the hard table is exactly the missing resource.

## Why the explicit additions fail as full counterexamples

* [Signed permutations on pairs](pairs.md) cost $`\Theta(D\log D)`$ on the negative side. Their raw translation loss requires exactly $`\binom{k}{\lfloor k/2\rfloor}`$ groups for unit tolerance and $`k\ge4`$ when the prices can be chosen. One outer lift per fixed coordinate system at $`O(D\log D)`$ inequalities matches all legal quadratic supports there, even with unequal excess penalties. It supplies common columns for all translated points on that system. Its support guarantee is restricted. The true sum costs exponentially more.
* [GEOMETRY's count exposure](../ud-geometry/motion.md#store-a-count-instead) at `af6431a02646610fb66bba03ae6e403016e486a1` improves the paired-bit escape in the first note. Use $`k'=n-\lceil\log(n+1)\rceil`$ primary bits. Enforcing a binary count and perturbing by a multiple of that equality gives nonzero physical prices with pairwise distinct absolute values. This also freezes each signed star here. Every comparison is strict on the exact permutation of its inputs, so reverse substitution in [equations (5)–(7)](tightening.md#a-lift-with-a-positive-load-at-each-comparison) fixes every load at optimum for a mass-one star. Thus for $`Q_0=0`$ or the pair permutahedron, with or without the stars, the common exposed projection is a translate of $`C_{k'}`$. All positive lifts allow zero loss in one group. By [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) the true positive cost lies between $`(3/2)^{k'}`$ and $`2^n+O(D\log D)`$. This argument says nothing about freezing an arbitrary additional $`Q_0`$.
* For $`Q=0`$ the original supports already work. An axis box has the common corner high on singles and low on pairs. The moving-cube pin and independent-product controls are in [the first note](pairs.md#comparisons). [ENTROPY](../ud-entropy/translations.md) at `6509b181e9fb2664b01106f22253f7f836929c8d` gives a different linear-cost addition with one joint table for a family of split literal prices. The guarantee here permits arbitrary legal pair penalties on each fixed coordinate system. Neither outer construction bounds the full positive cost from above at that order.

**Scope.** An obstruction to unrestricted extraction must also withstand new lifted inequalities within budget, projections with no single readouts and embeddings such as the count face. An unrestricted gain would require controlling the joint witness or already pricing its absence for every cheap pair. The [reviewed signed comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at entry only transports an actual lower bound on the unrestricted pair cost. There is no new signed complexity or class separation conclusion here.

## Evidence and priority

| Published work | What was checked |
| --- | --- |
| [Pairs](pairs.md) · `5896fd2ba19fe985688fe20abaedb658b0a14176` | [Arithmetic replay](pairs.py) and [five Lean lemmas](Pairs.lean) on loss, comparator gains and splitting. |
| [Tightening](tightening.md) · `6815dddb37278f9dce33f2a06eb1cffd5ea2aed7` | [Signed orders and residual loads](tightening.py) and [five Lean lemmas](Tightening.lean) on local mass and order bounds. |
| [Replacement](replacement.md) · `69bcb707a334f28d7a288f711c8d4bc3390245ff` | [All five-label triples and pin tests](replacement.py) and [four Lean lemmas](Replacement.lean) on the factor identities and tightened bounds. |
| [Colors](colors.md) · `8e17c37ad50dfae5c68e044457eeea8a79366da5` | [Two complete small expansions and budget samples](colors.py) and [five Lean lemmas](Colors.lean) on decoding, correction and constants. |

The notes give reproduction commands. All nineteen local declarations used Lean 4.19 with trust zero, warnings fatal and only `propext`, `Classical.choice` and `Quot.sound` reported. The global lift arguments, affine interpolation, geometry, counting and composition remain hand proofs. This is author verification.

[DUAL](../ud-dual/result.md) at `c3dfcd59650631db6302cc35f2b9999437589010` already proves the obstruction with full singles and a stronger quantitative survival statement. Count that once. I used its earlier segment split. Partial linear readouts, the exact simultaneous replacement criterion and the uniform construction above address additional choices. [The additive section argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md) at `7b0e4181d64aec78125aee2b67a7b63e2d7b6580` permits changing the bodies. Here the replacement keeps both bodies fixed and measures the actual new supports. The earlier [price cone](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/cone.md) at `ade1226d32073b124bc6cf65177c365f964d4fea` supplies the general outer lift step. Source comparisons, versions and theorem locators are in the corresponding notes. The [Braun–Pokutta rank input](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) is used only through the cited conditional transfer.

**Search scope.** Semantic and lexical searches covered the program and history, public records and available papers for signed permutation lifts, sorting, simultaneous tightening, translated slack factorizations, nonnegative rank, unique disjointness, asymmetric covers and coloring. Offline sources included S2AG CS v2 of 10 November 2026, arXiv snapshot 316 with metadata through 29 December, Crossref to arXiv of July 2026 and selected dated updates through 30 December. The CS citation slice limits citing years to 2020 onward and abstract coverage begins in 2018. I checked both graph directions under available arXiv and publication identifiers and compared primary texts. To make the gaps visible, example incoming and outgoing S2AG counts were 35 and 0 for Goemans, 8 and 0 for the Kaibel–Pashkovich preprint or conference record, 17 and 0 for Braun et al., 13 and 0 for Kaibel–Weltge, 8 and 0 for Braun–Pokutta, 12 and 45 for the Hertrich–Loho preprint and 2 and 0 for Cooper–Ellis–Kahng. The coloring conference and journal records had 21 and 268 incoming and no outgoing edges in that slice. Later chapter and journal identities were incompletely linked, in particular for Kaibel–Pashkovich and Hertrich–Loho. These searches and selected citation checks are partial. Priority and independent review remain open.
