# What asymmetric exceptions cost in one positive lift

**Candidate for [faces](../../../../../../OBLIGATIONS.md), 30 December 2026.** For the binary correlation image, an exceptional rank smaller than the dimension by any fixed fraction still forces cubic size after arbitrary addition. For spanning trees, constant rank still forces cubic size. A vanishing **fraction of the inequality count** is insufficient on trees, even for an invariant output with a lift within a factor $2+o(1)$ of its minimum.

## Which systems are covered?

Choose a new pair freely, then test its positive member $X=P+H$ by [identity (1)](descent.md#the-coefficient-hypothesis). Use the same exact nonnegative numerical decomposition at every price, with one column per vertex, including ties. There is no randomness. In a real lift, equations are free, fibers may be unbounded and each original positive inequality costs one. Of $`b=|J|+e`$ slots, require permutation-equivariant row coefficients on $J$ under the full group of $n$ moved labels. Allow any columns and any $e$ other slots. The total exceptional contribution $F$ has ordinary rank $`r\le e`$. Nonnegativity of the total remainder suffices for the rank lower bounds. No negative budget is needed.

This places a condition on the chosen row decompositions. Even an invariant output can have different lifts and different coefficient systems. No conclusion about a replacement pair uses the coefficients of a deleted term.

## Findings

| Tested summand | Additional premise | Consequence |
|---|---|---|
| [Binary singles and pairs](circle.md) in dimension $D=n(n+1)/2$ | Any $H$, $`r\le(1-\epsilon)D`$ for fixed $`\epsilon\gt0`$ | $`b=\Omega_\epsilon(n^3)`$. More generally $`b=\Omega((D-r)^2/n)`$ for $`(D-r)/n^{3/2}\to\infty`$. |
| [Rooted complete-graph trees](descent.md) with $n$ moved labels | Any $H$ | $`b\ge\lfloor s/8\rfloor\binom n2`$ when $`s=\lfloor n/(r_\triangle+1)\rfloor\ge16`$. The triangular length $`r_\triangle`$ is at most $r$. Thus $`r=o(n/\log n)`$ beats $`n^2\log n`$. |
| [Trees with compatible prices](cliques.md) or [bounded losses](robust.md) | A common optimizer on the specified stages, or bounded loss on the specified stages and swaps | Linear rank still forces cubic size. With tests at all scales, $`r=o(n^2/\log n)`$ beats counting. The exact version also applies to the edge permutahedron. |
| [Invariant tree completion](addition.md) | Choose the edge permutahedron plus identical polygons with $`g=\lceil(\log_2 n)^2\rceil`$ folds per nonroot edge | $`b=\Theta(n^2\log^2 n)`$, $`e=O(n^2\log n)`$, $`r=\binom{n+1}2`$. The fraction $e/b$ tends to zero. The output has at least $`2^{g\binom n2}`$ vertices, so the good cost cannot simply be discarded while keeping this output. |

**Why the binary bound survives an arbitrary addition.** Put one selected bit in each group on a circle. Small changes of the price per cyclic distance leave every such word optimal. Inside one open set of parameters the added polytope can also keep the same vertex. Four-word differences give independent changes on all pairs of groups. Annihilate the entire exceptional column space once and impose zero incident sums in the remaining pair arrays. Conditional even averages now read each changing distance through the same list of coefficient means. These distances have independent prices, forcing [inequality (13)](circle.md#statement). The proof needs neither a symmetric action on columns nor a simultaneous optimizer on the relabeled prices.

**Why the tree estimate differs.** A single distance may already connect every group. The same price variation need not leave any tree changes on the other distances. Instead [successive restrictions](descent.md#1-find-a-restriction-with-no-exceptional-contribution) spend one actual triangular pivot per spoiled projection. On one surviving projection the right sides can be averaged without paying new slots. The [compatible clique test](cliques.md) uses simultaneous variations that the arbitrary projection argument lacks. The [loss version](robust.md) includes conflicting segments of bounded length, where a common optimizer need not exist.

**First gaps.** Cubic tree cost for $r=o(n)$ and completely unrestricted additions is open here. For binary images the argument transfers under the [price, action and variation hypotheses](circle.md#rates-transfer-and-adverse-tests). It gives no exclusion once the asymmetric contribution has full display rank. There is no conversion from an arbitrary redesigned lift to one with small exceptional rank. This leaves the unrestricted positive and signed scalar objectives open. The counterexample prices a particular **positive** output. Deleting its additions changes the output and requires a new comparison, given in [the deletion calculation](addition.md#repricing-after-deletion).

**Next decision.** Prioritize independent review of (13), especially the ordered pair stabilizers, the single use of rank across all prices and the conditional average. A separate test would ask whether, for every small binary system, some choice of groups gives a rank deficit on the four-word differences alone. A high global rank does not settle that question. A useful adverse case would retain near-full rank on every such restriction in the same small system.

## Dependencies and literature

* The main internal comparison is [the cyclic tree proof](../tree-complement-prior/matchings.md) and [the two-clique test](../tree-complement-prior/symmetry.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0`. The former supplies the tree step after eliminating the remainder. The two-clique test used different orders across stages. Equation (7) charges many simultaneous contrasts. [The earlier binary candidate](../../reports/2026-12-30-073827-cyclic-correlation.md) at `e3c9943744eddfaa5173a2f32b5439d9a664d48d` is a dependency of the optional (5). Equation (13) has its own proof.
* [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) supplies the group index input. [Pokutta, v2, Theorem 1.1](https://arxiv.org/pdf/2606.17017v2#page=2) gives $`\binom N3`$ for the ordinary tree polytope under full symmetry on $`N\ge13`$ vertices. Its formal lower-bound label assumes Theorem 2.3. [Pashkovich, v3, Theorem 7](https://arxiv.org/pdf/0912.3446v3#page=9) concerns all permutations of the items of the permutahedron. The group permuting graph labels need not realize all edge permutations.
* [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives $`(3/2)^n`$ without symmetry for the ordinary correlation target. The [sprint comparison](../../../../PRIOR-ART.md#numerical-slack) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` records Pelleriti and Pokutta's ordinary tree bounds in arXiv v2 and the stronger 18 December Hexagon edition. These are comparisons only. Both ordinary slack arguments need control of entries that a summand can change.
* The [adverse example](addition.md) uses the unit-scale matroid identity of Hertrich and Loho, Goemans's sorting formulation and [the polygon folds](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1`, compared there with Bogomolov et al. Its additional point is the combination of independent polygon winners in the original display with a low fraction of unrestricted slots. The [trace estimate](robust.md#two-arrays-per-column) uses the classical Johnson–Loewy–London inequality, also stated by [Hwang and Kim, v2, section 2](https://arxiv.org/pdf/1610.00545v2#page=3).

### Search coverage and priority

Searched program and history records and the shared academic graph for symmetry and partial equivariance, slack factorization, correlation and tree extension complexity, matroid summands, polygon lifts and trace inequalities. Compared direct statements above and in the linked proofs with the actual resource assumptions. The local snapshot includes arXiv 316 through 29 December 2026, Crossref to arXiv from July 2026 and S2AG CS v2 from 10 November 2026, with CS citing papers from 2020 and abstracts from 2018, plus partial updates.

The citation and reference screens use the preprint and journal identifiers where available. Counts are discovery coverage and may overlap. Kaibel and Weltge (1307.3543 and DOI 10.1007/s00454-014-9655-9) return 13 S2AG and 68 OpenAlex incoming, no S2AG outgoing and one Crossref reference. For the group index source (0911.3712, DOI 10.1137/110839813) the journal search adds two S2AG incoming and 25 OpenAlex incoming, with no S2AG references. Hertrich and Loho (2411.03006, DOI 10.1137/25M180130X) have 12 incoming and 45 outgoing in S2AG, plus updates. For the polygon source (1401.8138, DOI 10.1007/s00454-015-9682-1) S2AG has two incoming and no outgoing. The sorting paper (DOI 10.1007/s10107-014-0757-1) has 35 incoming and no outgoing in S2AG.

The 2606.17017 and 2612.14834 preprint searches and the 1610.00545 search with journal DOI 10.1016/j.laa.2018.05.002 lack resolved core S2AG neighborhoods. At comparison time shared text requests for those three and 0912.3446 and 1206.6318 were pending, as were citation updates including the sorting and trace sources. The Hexagon comparison uses the sprint's edition record. No claim of priority or independent verification follows from these searches.

## Reproduction and coverage

From the checkout root, with the pinned sibling mathlib build available, run

```sh
set -e
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/broken-symmetry
python3 -B "$d/../tree-complement-prior/matchings.py"
for test in packets loss addition circle
do
  python3 -B "$d/$test.py"
done
node graph/github_math.cjs "$d"/*.md
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Exceptions Trace Circle
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
done
```

| Evidence | What was checked |
|---|---|
| [Parent replay](../tree-complement-prior/matchings.py) | 410 class tests and 2,245 strict tree rank tests |
| [Packets](packets.py) | 1,076 tree and word pairs, Gram ranks 2, 12, 4 and 48, and 114,688 position and coefficient profiles |
| [Loss](loss.py) | 6,872 stage or swap tests with the conflicting segment and 4,608 factor assignments |
| [Completion](addition.py) | 720 orders, 396 complement vertices, 729 prices including 453 tree ties, 109,830 fold slack identities and 4,096 exposed sums |
| [Circle](circle.py) | 39,040 word and price cases, 13,824 ordered transports, five exact contrast and centered ranks and 2,700 conditional averages using the 360 even permutations on six labels |

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passes with warnings as errors. The reported axioms for every lemma are `propext`, `Classical.choice` and `Quot.sound`. [Exceptions.lean](Exceptions.lean) verifies the triangular independence, tightness and isolated rank steps. [Trace.lean](Trace.lean) verifies the trace estimate for a nonnegative sum of rank-one arrays. [Circle.lean](Circle.lean) checks the edge averaging scalar, recovery of the means and the final independence charge. The face constructions, passage to small supports, changes of representation and asymptotic deductions remain mathematical arguments. The finite tests are author checks. Independent review is open.
