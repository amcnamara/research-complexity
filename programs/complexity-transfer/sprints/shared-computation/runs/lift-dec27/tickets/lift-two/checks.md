# Verification of the two-label bounds

The [opposite-ball proof](balls.md) was delivered at `2e990e650e2f2fb677915cdd66919a459d1652e3`. The [additional comparisons](shapes.md) cover asymmetric sets, polynomial approximation, parity, and the effect of including all words in the input domain. These are candidate results for independent review.

## Formal coverage

[Shift.lean](Shift.lean) separates the pair argument from its local hypotheses. For an involution, an eligibility predicate and an ordered score, `MaskWalk.compression` proves that changing each eligible member with missing partner preserves size and the required lower bound on all ordered scores. Its hypotheses require simultaneous changes to preserve the score, and loss from changing only one member to imply eligibility of the other. For the first operation the involution toggles a bit and eligibility means the bit is zero. For the second it swaps two states and eligibility means they are in increasing order. `MaskWalk.raiseLocal` and `MaskWalk.swapLocal` verify the corresponding local equalities and loss implications. The unchanged coordinates contribute the same sum to both sides.

[Walk.lean](Walk.lean) gives an alternative derivation of (5). Fix the first member's unmasked ones $T$. For a second member with ones $B$, write $`P=T\cap B`$ and $`D=[m]\setminus(T\cup B)`$. A leftward swap from $`j\in P`$ to $`i\in D`$ deletes one positive and one negative step. `MaskWalk.prefixHit` shows that closure under these deletions and at least $a$ positives throughout force a prefix sum at least $a$. It takes a failing member with fewest positives and considers its $a$-th positive. There must be an earlier negative. Deleting this pair maintains failure on every prefix and contradicts minimality. `MaskWalk.stablePrefix` derives the closure from stability of the projected one sets, as supplied by the hand proof. `MaskWalk.cost` verifies the rational two-branch inequality giving $`16/7`$ before truncating the prefix fraction away from zero.

Both files compiled with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and warnings treated as errors. The four printed declarations `compression`, `stablePrefix`, `prefixHit` and `cost` use only `propext`, `Classical.choice` and `Quot.sound`. `swapLocal` uses only `propext`, and `raiseLocal` reports no axioms.

These checks leave the assembly of the local score sums, termination of the compressions, the rectangle reduction, probability estimates, graph constructions, asymptotics, and the arguments in [shapes.md](shapes.md) to the hand proofs. Only the sphere result invokes the external forbidden-intersections estimate.

## Exact finite tests

[walk.py](walk.py) uses rational arithmetic and independent finite enumerations.

* For residual lengths one through four it enumerates every nonempty row support, each number of masked positions and each positive feasible agreement threshold. For each row it includes **every** mask compatible with all rows of the support under (3). This tests the largest candidate family for that support, hence also all its subfamilies. All 656,928 comparisons with the walk bound pass. Through length three the script explicitly replays each compression, checking all ordered constraints and sizes after every operation and the prefix condition after stability.
* For lengths one through five, all four-count choices, both certified bits, and every threshold from one through the length, the script enumerates all orders and centers at a representative input. It tests the minimum count over every row in the corresponding prefix ball at the radius needed to contain the representative. All 1,008 exact coverage probabilities agree with the walk recurrence. The local tests include thresholds outside the asymptotic regime.
* A grid of increments $`1/280`$ for the two normalized constant counts, including the endpoints, gives largest sum $`16/7`$ at $`(0,6/7)`$ with second prefix fraction $`1/3`$. The grid tests the truncation at $`1/128`$ too.

[masks.py](masks.py) checks (12) on lengths two through seven, including highly nonuniform column sections and examples avoiding the middle layer. It compares direct probabilities to the full Fourier expansion at every word, tests the degree of the truncated expansion and checks the squared error using the exact avoidance ratio $`\binom{n-r+t-1}{t}/\binom nt`$. All 648 tests passed, including 347 with nonzero truncation error. The samples are reproducible from the seed in the file.

```sh
d="$PWD"/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-two
python3 -B "$d/walk.py"
python3 -B "$d/masks.py"
(cd ../math && lake env lean -j 1 -DwarningAsError=true "$d/Shift.lean")
(cd ../math && lake env lean -j 1 -DwarningAsError=true "$d/Walk.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Source and priority limits

The supervisor supplied the opposite-ball control and center protocol. The proof uses the classical shifting method and a joint finite walk for masks and row bits. [The shifting paper](https://doi.org/10.1016/j.jcta.2014.08.006) and [the Gap Hamming disambiguation preprint](https://arxiv.org/abs/2611.32837) are compared in the main proof. For the sphere input, the [published article](https://doi.org/10.1017/fms.2025.10067) and [preprint v4](https://arxiv.org/pdf/2303.16015v4#page=2) give the bound used. For the selector comparison we checked [the journal-version preprint, Definition 4.1](https://arxiv.org/pdf/0906.4291#page=16), without relying on equivalence to a separate edition.

Shared-index searches used the two-address, certificate, threshold-degree and forbidden-intersection descriptions. The local scholarly graph included S2AG CS v2 dated 2026-11-10, arXiv 316 through 2026-12-25 and Crossref links through 2026-07. Citation and reference queries found 13 S2AG citations for the shifting DOI and distinct records with 14 and 11 for the pattern-matrix preprint and [journal DOI](https://doi.org/10.1137/080733644), respectively. The two forbidden-sparse-intersection identifiers and the disambiguation preprint had no resolved S2AG corpus ID. No reference lists were returned for these queries. These are partial indexes. Neither literature priority nor independent verification is claimed.
