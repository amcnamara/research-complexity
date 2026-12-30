# Independent check of the image face counts

## Decisions

**(i) Confirmed.** For every real lift polytope with exactly $s$ relative facets and every affine image of positive dimension $k$, [the exact bound (1)](proof.md#part-i) holds, including its factor $`2H_k/(k+1)`$. The two counts refer to the same output face and to complementary ranks. The dimensions of the two bounded lifts sum to $`s+k-1`$. No simplicity, genericity of the image or uniqueness of a maximizing point is needed.

**(ii) Confirmed.** For every nonempty real polyhedron with $a$ inequality rows, equations free, and bounded affine image of dimension at most $`D\ge1`$, [the logarithmic bound (5)](proof.md#part-ii) holds with **$`C=2`$**. The proof charges one extra inequality. It allows lineality, redundant rows, arbitrary real coefficients, unbounded fibers, a point and zero rows.

The checked source is [negative-winners, ties.md (16) and the following dimension estimate](../negative-winners/ties.md) at `6879ef46cbdd8272a5f5318c6a24e85335d4124b`, the revision cited in [the supervisor's trace report](../../reports/2026-12-30-102327-trace-payments.md) at `c38645d3e7a95d4a134fa5a82727ecb4b049e023`. All twelve ticket files and [the result record](../../results/negative-winners.json) match the thirteen pinned SHA-256 digests. The result record covers additional claims. Neither decision covers a wall application, a factorization transfer, a circuit realization, sharpness or priority.

## Independence and tests

The adverse test and exposure were frozen at 10:41:27 UTC on 30 December 2026. This was a reused reviewer. Previous checks and program reading included prefix and face counts, projections, affine lifts and cancellation summaries. There was prior familiarity with polarity, Gale transforms and the upper bound theorem. Earlier exposure to related estimates cannot be ruled out. The public freeze gives the detailed disclosure.

Before opening the pinned proof I recorded a test via a generic point of an output face and a vertex of its fiber, a multiplier section for the polar, complementary ranks, Cauchy–Schwarz, Vandermonde and evaluation at two. The [full derivation](proof.md) implements this test. The polynomial interpolation proof of the vertex bound, the explicit constant, computer checks and literature comparison came after reading the parent. No priority claim is made for these arguments.

The strongest false intermediate statement I tested was that a lift face of the same dimension must map onto the whole image face. A four-simplex mapping to a square pyramid refutes this. A full-dimensional piece inside the image face suffices for an injection. The counterexample does not affect either verdict.

## Dependencies by decision

1. For (i), [polarity.md (3)–(4)](../negative-winners/polarity.md#constructing-the-second-lift) gives the bounded polar extension and its dimension for the actual extension on the primal side. [The counting step](../negative-winners/polarity.md#counting-the-two-images) supplies projection monotonicity and the simple comparator incidences used at every proper rank in (16). The independent proof uses elementary finite-dimensional separation, polarity, exposure of polytope faces, linear algebra and face incidence. It proves projection monotonicity directly and derives the comparator bound by transporting faces under a perturbation and interpolating polynomials in the objective multipliers. Both arguments use the elementary binomial convolution and a weighted square-sum inequality.
2. For (ii), the additional inputs are (i), polyhedral elimination and finite generation of a bounded polyhedron by its vertices, the slack cap in [count-prior, lifts.md](../count-prior/lifts.md#derivation) at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774`, and the binomial estimates underlying [polarity.md (2)](../negative-winners/polarity.md#finite-statement). The proof here factors the output through the slack variables, uses the original lower binomial indices and handles the passage from proper faces to all nonempty faces explicitly. The vertex-only inequality for a wall is unnecessary.

## External comparisons

[Dewez, Gillis and Glineur, Lemma 3.1 and proof, pp. 7–8](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) give the projection inequality. Their proof uses containment and a point in the relative interior. The stronger wording in the [argument for Property 6.2, p. 15](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=15) about mapping onto a face would fail in the pyramid example. I used only Lemma 3.1. Their [Lemmas 3.13–3.14](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=10) compare bounds for a polytope and its polar. For the present estimate the two dimensions must also be coupled.

The parent invokes [McMullen's theorem, p. 180](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/13483049ECEDF0F2D760C50BAE8D6F21/S0025579300002850a.pdf/the-maximum-numbers-of-faces-of-a-convex-polytope.pdf#page=2), applied by duality, and [Burton v2, Theorem 2.3, (2.1)](https://arxiv.org/pdf/1004.2605v2#page=9) for the explicit vertex maximum when the dimension is at least two. For a segment one counts the two endpoints directly. The unrestricted comparison in [Goucha, Gouveia and Silva v2, Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6) and the one-sided estimate of count-prior use the golden-ratio rate. Coupling improves the leading binary coefficient from $`\log_2((1+\sqrt5)/2)`$ to $`\tfrac14\log_2(27/4)`$ when $`a/D\to\infty`$.

[Fiorini, Kaibel, Pashkovich and Theis v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2) even allow a free equation in place of the cap inequality. After lineality removal, in the unbounded case a nonzero recession direction raises the total slack and preserves output. Move each chosen witness along it to the same high slack level. This observation is optional for (ii).

Following [shadow-prior](../shadow-prior/images.md) at `0d26b9038136206fd0a7f5fbd41d2ffe22635a6a`, I checked the [earlier regular-polygon report in the archived ZIP](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/submitted/prior_round/NR01_rank_balance_partial.zip), member `NR01_rank_balance_partial/report/nr01_rank_balance.pdf`, Theorem 4.2, (15) and Corollary 6.1. The PDF SHA-256 is `3cf0080296245720f82025178eda8586f8af82e469ef113a2707e7444768224b`. The coupled dimensions and the exponential base already occur there for regular polygon slack matrices. [Petkov, Hexagon v1, Lemma 2.1](https://hexagonmath.org/pdf/2612.02365v1#page=4) gives a bounded section of dimension one below a factor rank under orthant, normalization and nonzero support hypotheses. The check of (i) retains the given lift and constructs the polar section directly. No factorization theorem or polygon exclusion is needed.

I searched the program and cumulative indexes, semantic and public sources, and the offline academic graph for projection face counts, lift dimensions, polarity, cyclic bounds and rank balance. I checked references and citations under the available paper identifiers, including the [projection article](https://doi.org/10.1016/j.dam.2020.09.028), Burton, Goucha et al. and Fiorini et al. under both arXiv and journal identifiers. The local graph includes S2AG CS v2 of 10 November 2026 with CS endpoints, citing years from 2020 and abstracts from 2018, arXiv release 316 with metadata through 29 December, July 2026 Crossref links and partial updates. One broad full-text query exceeded the local spill limit. I used title and identifier lookups and primary texts. The McMullen DOI did not resolve in the local citation graph, updates were incomplete, and the archive and Hexagon source require direct inspection. Priority for the full statements remains open.

## Verification coverage

All four independent files passed Lean 4.19.0 with `--trust=0` and warnings as errors. The printed axioms for every named result below are exactly `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked conclusions | Inputs still supplied by the argument |
|---|---|---|
| [Interpolation.lean](Interpolation.lean) | `eval_bound`, `vertices` give independence, the count of products and the two objective signs | Coordinates in an affine solution space, slack identity, support and separating objective |
| [Faces.lean](Faces.lean) | `paired_faces`, `harmonic_factor_le_one` give the exact weighted sum, convolution and factor bound | Balanced dimensions and the two rankwise incidence estimates |
| [Slack.lean](Slack.lean) | `cap`, `in_box` prove output factorization, preservation under a cap and coordinate bounds | Feasible origin, coordinatewise bounded output and feasible witnesses generating its hull |
| [Scale.lean](Scale.lean) | `balanced_tilt`, `allowance`, `fourth`, `scale`, `small` check the floors, powers, logarithm and small cases | Proper-face bound after dropping the factor, actual row and dimension bounds, elementary case split on face counts |

The geometric arguments for the polar section, injection, perturbation and incidences remain written proofs. The Lean files check separate implications. I also replayed the parent's `Balance.lean` and its `check.py` function `budget_checks` from the pin. The four parent axiom reports used the same three axioms. Its 166,650 triples and 4,472 strict improvements compare vertex bounds.

[The independent exact tests](check.py) include the segment and all four coordinate image dimensions of the simplex example, a cube, a cross-polytope and a cyclic polytope in dimension four. They enumerate the necessary ranks on both sides, including polar-section faces of dimension below $k$ by supports of size at most $`d-k+1+(k-1)=d`$. Indeed the restricted equality rank is at most $`d-k+1`$, and on the union of the supports of the face there is a strictly positive point by averaging. The tests check transported faces and triangular evaluations after simple perturbations, plus a slack example with an equation, a ray, a free line and a redundant row.

For all 166,650 triples $`1\le k\le d\lt s\le100`$ the rational sum of the rankwise minima satisfies (1), with 51 equalities in this numerical relaxation. The code also checks (6) and the fourth power version of (5) at $`a=s-1`$, $`D=k`$, using the segment count for $`k=1`$. Some relaxed triples have no realizing lift. The computations are finite tests only.

Replay from the checkout root with the sibling mathlib build on the Lean path.

```sh
set -eu
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-image-faces
python3 -B "$d/check.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Interpolation Faces Slack Scale
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
```

For the `faces` obligation, the supported use is an upper bound for all faces of one bounded affine image. A downstream argument still has to exhibit that image at the charged cost and justify any injection into its faces. A useful subsequent test is whether the two rankwise maxima can be approached together for one low-dimensional projection. These verdicts need reassessment if the source statement, row accounting or exact image hypothesis changes.
