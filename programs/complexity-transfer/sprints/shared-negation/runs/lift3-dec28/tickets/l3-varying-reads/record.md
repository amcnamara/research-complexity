# What signed observations must do on a residual splice

**Candidate for [compare](../../../../../../OBLIGATIONS.md).** A polynomial circuit with sufficiently short joint proofs must change its actual NOT word along a chain of coherent enlargements. With parallel varying NOTs this rules out **every unbounded saving** at bounded average reads and any one fixed size degree, including on a subsequence. There is a weaker quantitative result for dependent NOTs. The unrestricted comparison remains open.

Use the [ordered split experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), fixed before the circuit, with its original labels, first-core singleton charge, $v$ rows and $P=16v$ ports. Accept the full upward closure $U$ of coherent assignments and reject the full downward closure $V$ from common two-entry edge tables. For the residual restrict both to the actual disagreement $`Z=\{(F_-,F_+)=(0,1)\}`$ of the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Correctness has zero error. Count every physical binary AND and OR and unary NOT once in one nonuniform circuit, including complements, shared producers, flags and checks. Wires, constants, inputs, fan-out and depth are free. No randomized decision is used. Follow the [revised comparison](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#remaining-work-in-lift3-dec28).

## Quantitative result

Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Take size at most $`P^a`$ and a common fraction at least $`P^{-b}`$ of qualifying base inputs, with fixed $`a\ge1`$, $`b\ge0`$. Take $g+1$ increasing central weights with the same outer flags on both required signs. Use all remaining $q$ physical NOTs needed after the [permitted substitutions](chains.md#signals-and-proof-cost). These bits can vary within a weight and on the actual mixed masks.

On a qualifying base, at every allowed positive enlargement, require some proofs of the positive continuation and of the high inputs of those zero NOT outputs feeding other NOTs. Cut the recorded outputs to their actual values for these proofs. Sum the ordinary parity leaf occurrences across the proofs and bound them by $R$ times the number of designated ordinary positions. Count repetitions including through shared wires. No per-position constraint is needed. For parallel NOTs there is **no** such read restriction on the producers used only for their negative bits. The [test specification](chains.md#the-common-test-family) uses $`1\le R\le(\log_2 n)/256`$ and $`n=\Theta(P^{1/4})`$ ordinary positions per copy.

If the recorded word can make at most $H$ strict changes along a positive enlargement chain, then

```math
 g+1=O_{a,b}(R^2\,2^H).
```

For $u$ physical NOT outputs determined by weight and $q$ remaining recorded outputs, take the largest common configuration. Under the coverage condition there, the number $K$ of physical NOTs satisfies

```math
 K\ge\ell-2\log_2 R-(H-q)-O_{a,b}(1).
```

The two facts that make this useful are that $H=q$ suffices for parallel NOTs and that one can bound $H-q$ by the number of directed paths of positive length between the remaining NOTs, counting each sequence of gates once. The range bound $`H\le2^q-1`$ also applies to the actual maximum. See [prices and quantifiers](prices.md).

* At $`P^8`$ a parallel implementation reaching $`\ell-L/2+O(1)`$ must have averages of order at least $`\ell^{1/4}`$ on a suitable test. For $`\ell-L+O(1)`$ the scale is $`\sqrt{\ell}`$. For almost every base there is some enlargement where every proof exceeds the corresponding small constant times this scale.
* At constant joint average, arbitrary dependencies with $`q\le\lfloor\log_2 L\rfloor-1`$ force $`K\ge\ell-L/2+\log_2 L-O(1)`$. With $`q\le\lfloor\log_2 L\rfloor`$ they force $`K\ge\ell-L+\log_2 L-O(1)`$. The latter is a smaller unbounded gain within the restricted class.
* A [second test](stages.md) forces further changes on longer intervals. It even allows the continuation to use an additional independent rank of width $`\lfloor c\ell\rfloor`$ for fixed $`c\gt0`$. For a raw weight prefix of $u$ NOTs it gives $`u+H\ge\ell-O_{a,b,c}(R^2)`$ under common coverage with separate early-stage budgets. The constant-read conclusions survive. The varying NOT inputs must remain positive in earlier recorded outputs and raw ports after the common substitutions across rank boundaries. Rank suppliers still count in a full circuit.

## Where the extra observations enter

The [previous total-read test](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/record.md) used a positive calculation with common flags. The [first adverse test](observations.md) shows why equality of two donors' reports is insufficient. A filter for the installed matching trees detects the contradictory doubled splices while missing an exterior path negative inside $Z$. Two NOTs wrapped around it give an earlier rise before a later drop on the mixed mask. One visible bit supplied by the reviewed full separator even gives a correct escape on all required words at $`O(P^6)`$ gates, with its internal NOTs paid.

In the [new proof](chains.md#bases-with-no-further-change), if a base cannot force a further change, choose such a history of doubled leaves. Cut the joint proofs in a fresh copy. Record the **set of previously touched copies** and omit both the individual doubled leaves and the NOT word. Two donors with the same record can be enlarged to the same coherent mask by taking both past histories and doubling their differing leaves. If neither can force a change, this determines their common NOT word. The mixed negative lies below this enlargement. [Zero certificates and positivity](chains.md#why-the-mixed-mask-is-constrained) force the needed values on the mixed input itself. The common parity and intersection argument then bound the fraction of bases unable to progress.

Past histories can differ. Their union costs at most twice the previous size, giving the exponential dependence on $H$. Trying to hold a single adaptive history fixed instead loses the density guarantee. In [the staged version](stages.md#one-placement-and-one-chain), each earlier small copy becomes entirely doubled before the next test. A sharper squarefree intersection count keeps this cost proportional to $`\ell`$ at constant $R$. The last stage needs no such step. A common qualifying fraction across stages is essential to the stated proof.

## Boundaries and next test

Every full separator restricts to this residual at unchanged physical cost. A correct raw residual decision $G$ gives $`F_-\lor(F_+\land G)`$ on both full closures. The [reviewed merge](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) under its hypotheses takes at most $`\max(K,k_0)+3`$ NOTs, with $`k_0=\ell-L+O(1)`$ for the pair. Raw size $`o(P^8/L)`$ with $`K\le\lceil\ell\rceil`$ suffices for the literal cap, including the last two gates. The [full price](prices.md#full-implementation-and-comparison) accounts for the shared computation.

Small physical size does not ensure the short joint proofs used here. A bound for one arbitrary continuation alone drops the upstream certificates, and no argument forces arbitrary paid words to have low variation on the constructed chains. The [original lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) remain induced packing, fixed-alphabet Index lifting and rational Tseitin degree. With the [reviewed upper circuit](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md), the unrestricted interval remains $`\ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17`$. No upper saving or unrestricted lower improvement is claimed. Logic3 supplies no premise.

A next test is whether one can force more changes in a **single** rank interval at bounded joint reads. Seek a common enlargement absorbing adaptive prior histories at sublinear additional cost in their size, or exhibit a paid family of words for which almost all usable changes require essentially disjoint histories. Check coverage on the same product of bases and retain the exterior negative. This would distinguish a loss in the iteration from an unavoidable range cost.

## Comparison with earlier results

[Markov's inversion complexity](https://doi.org/10.1145/320941.320945) concerns decreases of the required function system when circuit size is unrestricted. See also [Blais, Canonne, Oliveira, Servedio and Tan, Theorem 1.1](https://arxiv.org/pdf/1410.8420v1#page=3) for a characterization using parity of monotone functions. Here the required output stays high on the chain. It is the internal record that must change under the cost and read assumptions.

[Amireddy, Jayasurya and Sarma v1, Theorems 1.1 and 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) compare adaptive and nonadaptive monotone queries and turn a circuit with $q$ NOTs into a monotone decision tree of height at most $q+1$. The order and range estimates here use the elementary chain constraints on such answers. The new test forces changes via the actual mixed masks under a shared gate and proof budget. [Kardeş v1, Theorems 1.1 and 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives a lower bound for a different explicit monotone family and a constant saving for each fixed constant in polynomial size. The latter does not supply a single degree uniform in a growing saving.

[Ray-Chaudhuri and Wilson, Theorem 3](https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-01203-15.pdf#page=6) is the uniform intersection comparison. One can adjoin one common point if strictly positive intersections are desired. Both required counts are proved directly. See the [preceding literature checks](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/record.md#prior-work-and-status) on read limits and eventowns. Earlier [shared-switch tests](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/checks.md) already distinguish a supplied circuit's term complexity from the cheapest implementation. Here that distinction applies to the extra observation proofs too.

Priority and independent review remain open. Searched the program, historical and paper indexes for adaptive monotone queries, alternating NOT records and mixed accepting proofs. Checked citation and reference records for the Markov DOI, the query paper under its DOI and arXiv identifier, the learning paper and the recent negation preprint. Read the cited public statements in the arXiv versions and the intersection paper. The historical index reported staleness. The S2AG CS snapshot of November 10, 2026 restricts citing years to 2020 onward. The arXiv snapshot 316 extended through December 25, with Crossref links through July 2026. The recent preprint had no resolved S2AG record. Earlier reference lists were partial. No equivalence with every later edition has been checked.

## Reproduction and verification boundaries

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads
python3 -B "$d/checks.py"
python3 -B "$d/../l3-total-reads/controls.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Changes.lean")
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Squarefree.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
node graph/github_math.cjs --check-links
```

[Changes.lean](Changes.lean) checks the mixed-mask implication given support, inclusion and proof hypotheses, the union cost and the change bound given the predecessor condition for rises. [Squarefree.lean](Squarefree.lean) checks the sharpened rank bound given even one-sided differences, extending the [prior Lean factorization](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/Intersection.lean). All six Lean 4.19.0 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Circuit semantics supplying these hypotheses, host placement, existence of matching lists, the proof and chain selections, asymptotics and implementations remain hand arguments.

[Python controls](checks.py) on Python 3.14.0 checked two copies of the leaf menus, including distinct earlier histories and sparse padding. The filter detected 24,576 odd splices, admitted 3,072 even completions and passed 27,648 exterior mismatches. Of 360 ordered triples of positive producers on one inclusion bit and earlier NOTs, 199 met the upstream zero conditions and all gave dominance. There were 53 failures of dominance without these conditions. The [earlier separate path control](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/controls.py) reproduced two odd table certificates and 2,682 local witnesses. These are finite controls on simplified inputs, independent of the large-order estimates.
