# Scalar filtration evidence and comparison

**BAR, 30 December 2026.** The [regret filtration](scalar.md) is intrinsic to the scalar support. Its sharp count and [realization with unit prices](orders.md) are author claims. [Paired optimizer persistence](paired.md) is sensitive to the readout even for two lifts with fixed individual images. The [simplex example](simplex.md) realizes arbitrary finite sequences at sampled loss levels by changing the prices on a fixed matching readout. The scalar result uses no marked-cover theorem and the paired example uses no external lower bound. There is no independent review or priority verdict here.

## Nearest results

| Primary text and version inspected | What carries over | What still needs an argument |
|---|---|---|
| Mastin, Jaillet and Chin, [v2, 20 September 2014, Lemma 2, (24)](https://arxiv.org/pdf/1401.7043v2#page=7), [published identifier](https://doi.org/10.1007/978-3-662-48971-0_42) | Discrete cost scenarios and a randomized decision over feasible binary objects give minimax regret over their convex hull. Change the cost sign for maximization. | We vary the scenario subset, allow a real polytope and use only the support at common mixtures. The paper's decision distribution motivates fractional points. There is no randomness in the tested scalar implementation. |
| Gorban, [v3, 24 July 2012, Propositions 2.3–2.4](https://arxiv.org/pdf/1201.6315v3#page=13), [published identifier](https://doi.org/10.1137/120866919) | Removing a convex region from a polyhedron admits a connectivity test on the surviving vertex and edge graph. | This is the close degree-zero comparison. We need all homology degrees and the maps across thresholds. |
| Altmann, Buczyński, Kastner and Winz, [v1, 28 August 2018, Proposition II.2](https://arxiv.org/pdf/1808.09312v1#page=8), [published identifier](https://doi.org/10.4310/PAMQ.2020.v16.n4.a12) | Established input. Outside an open convex set a polytopal complex retracts onto its subcomplex of disjoint faces. This is the geometric reduction in (3). | We use the commuting inclusions and compute the rank lost at a tied level. The retraction alone does not realize specified grades by unit support prices. |
| Bauer, Kerber, Roll and Rolle, [v6, 2 June 2025, Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23), [published identifier](https://doi.org/10.1016/j.exmath.2023.04.005) | Established input. The two natural projections from the blowup for a finite closed convex cover are homotopy equivalences. | It identifies the cap nerve with the union through the filtration. The use of all faces and the scalar price construction are separate. |
| Chowdhury and Mémoli, [v3, 6 January 2018, Theorem 3](https://arxiv.org/pdf/1608.05432v3#page=4), [published identifier](https://doi.org/10.1007/s41468-018-0020-6) | Dowker duality respects a nested pair of relations. | A change of the two affine projections can change which pairs are related. We calculate those relations directly. |

The upper bound in (1) is a consequence of the two stated topological inputs and standard cellular homology. The unit price realization, the sampled sequence on a simplex, the matching split and the failure of subtracting two optimized losses are the specific tests here. None of the cited geometric statements is a gate-count or extension-size theorem.

The project comparisons start at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. The [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) separates marked words from lifted homology. The [cancellation closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) already gives the warning about deleting a common summand. The [earlier comparison](../../../../PRIOR-ART.md) asks whether the same scores require the same paired data. The result here concerns a prescribed optimizer relation on matching lifts. It confers no new status on those earlier geometric claims.

**Coverage.** Searched the project and cumulative indexes, local semantic and full-text collections, the academic graph and external sources. Terms included persistence under changing readouts, convex complements in polytopes, face filtrations, closed convex nerves, randomized minimax regret Dowker persistence, simplicial representability and filtered realizations. Searched titles against arXiv 316 with updates through 29 December 2026. Checked references and citing records via the preprint and published identifiers above in S2AG CS v2 (10 November 2026, both endpoints filtered, citing years from 2020) and July 2026 Crossref links. Sampled returned neighbors. The CS index did not resolve the toric and nerve works to corpus identifiers. All five PDFs entered the shared index and page retrieval was checked. The shared OpenAlex requests for the five published DOIs finished with incomplete status. The incoming lists for the toric, nerve, regret and thermodynamic works returned 26, 93, 23 and 14 entries respectively. The Dowker lookup returned HTTP 401. Outgoing references were unsupported by this refresh. These are discovery lists, with overlap possible. Coverage of revisions, recent papers, non-CS references and the published editions is partial. No absence or precedence claim follows.

## Reproduction

At the checkout root with Python 3.12 or newer, the pinned Lean 4.19.0 toolchain and sibling Mathlib build `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-filtration
python3 -B "$d/paired.py"
python3 -B "$d/filtration.py"
python3 -B "$d/simplex.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tilts.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Paired check](paired.py) enumerates the matching block winners and all attained binary labels. Counts and fractional limitations are in [the proof](paired.md).
* [Scalar check](filtration.py) uses exact rationals and ordinary boundary reduction over the field with two elements. For the sign prices in dimensions one, two and three it checks each of 3, 15 and 255 nonempty subsets by matching a grid witness against a uniform distribution on a sublist. The upper and lower bounds happen to meet in these small cases. It compares the full resulting barcodes with the cellular ones on 3, 9 and 27 faces, giving 2, 5 and 14 bars.
* Another 87 lists of coordinate prices include opposing directions, a repeated price and a zero price. The check compares the direct nerve and cubical barcodes and separately verifies the within-grade rank subtraction by degree. For each opposing pair the common loss is $1/2$. Compatible axis demands have loss zero. A partly covered cube face can be kept one unit away from all selected facets unless a free coordinate is priced both ways, when its maximum nearest-facet distance is $1/2$.
* Two orders on each of four cubes use 2, 12, 44 and 144 unit prices per order. The checks verify the sign-specific support formulas, center values, nonzero coordinates, normalization and the strict final gap. The top cell is given a later placeholder time when counting bars. Checks of 765 mixtures at five scales include zero, the crossover and a large common addition.
* The [simplex check](simplex.py) verifies the two coverage certificates on 3,046 nested pairs on four vertices. It does not enumerate intervals between the sample times.
* [Lean](Tilts.lean) checks the two inequalities identifying the extrema from the numerical hypotheses on each indexed face. `#print axioms ScalarFiltration.realize` returned `propext`, `Classical.choice` and `Quot.sound`. The [formal scope](orders.md#formal-scope) lists the unformalized steps. All scripts are limited to these controls.
