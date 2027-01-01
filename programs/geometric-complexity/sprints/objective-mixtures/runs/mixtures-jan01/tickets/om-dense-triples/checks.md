# Triple tests and proof coverage

Author evidence for [removing the core](reduction.md) at `7eed83d8b141aa6a1b2e6be5794ddeb2d6d6c5ba`, [comparison walls](walls.md) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71` and [arbitrary spaces](spaces.md) at `453ad2b8d287b9a6cea62667c75ff877b255fb41`. Independent review is pending.

## Replay

From the repository root, with the pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples
python3 -B "$d/check.py"
node graph/github_math.cjs "$d"/*.md
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Triples.lean")
```

### Exact arithmetic

[check.py](check.py) uses integer masses and rational arithmetic. The first check compares the even and odd choices from three pairs before any attempted treatment of the individual masks.

* Both laws had identical full readings. The mode and hit identities agreed on 1,792 word settings with zero, one or two core bits. Perturbing both laws by identical single triples on seven further labels passed 70 comparisons, including zero cross weights and moving pair weights as small as $`1/(4\cdot10^{100}+1)`$. All preimages of any one projected point have its reading. In particular a change of parity alone cannot resolve a tie there.
* 283 laws passed the checks of all pair readings of a selected transformed law. The four gaps were used 176, 28, 11 and 68 times respectively. The 3,396 full expectation identities included 345 negative shifts and 446 lists with repeated guesses. Each tested true expectation was also computed directly on the original masks. The four lines of (7) were checked after summing the incidences.
* A separate example of (5) uses $`F=\max(0,p_0-p_1)`$ and an interval with endpoint values $`p_2-2F,p_3+F`$, each duplicated. All ordered mass splits in quarters among the four endpoints and all primary splits in quarters give 36,750 preimage identities across pure rows and midpoints. Of these, 4,550 are simultaneous winning ties. This tests the signed term on the right of the mass equation and attainment of support. The arbitrary-fiber argument in the proof uses exact linear identities, independent of the grid.
* The opposite-row test enumerated 10,380 instances of pairings on six, eight or ten labels, including 30 surviving comparisons and 324 residual zero readings after deletion. There were 8,255 finite checks of the expected cost bound and 889 checks on sign probabilities for larger groups.
* Across seven signed matches the 1,896 tight triples had the stated annihilator dimensions. Restricting to the two matrix blocks gave exactly the predicted graphs, with all seven distinct pairs transverse. A further 120 exact rank tests applied opposite signs at a pivot row with a common additive term.

### Lean

[Triples.lean](Triples.lean) passed with warnings fatal. All 15 `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`.

* `four_gaps`, `omission`, `complement` and `positive_shift` verify the local gap, clipping and coloring identities.
* `signed_single` and `signed_pair` control the signed changes. The single bound uses the common sign of a true and predicted coefficient at each index. `terminal_budget` and `terminal_identity` check the remaining charge and the finite sum of all reserves, using the symmetric form of the pair sum. `telescope` checks cancellation after including the bounded image coefficients in the equations.
* `opposite` and `shift` check equality for disjoint opposite pairs and the shift of their rows. `common` covers a positive average of nonnegative deficits. `cube_step` checks the cubic error estimate in one round.
* `signed_pivot` gives the sum of ranks lower bound for the two signed maps in every coordinate under joint separation by their differences. `active_overlap` proves the shared-index rank inequality from the codimension and disjointness conditions on the three spaces.

The existence and composition of all the branches and lifts, extraction of a common face, combinatorial counts, stochastic arguments, identification of the graph spaces and final asymptotic bounds remain hand proofs. There is no approximation or randomness in a claimed factorization. Random labels in the lower bounds certify the existence of one adverse choice after the body has been given.

## Earlier work and limits

The primary internal comparisons are pinned in each proof. [KERNEL's four-pattern argument](../om-kernel/triples.md#four-columns-per-triple) is used with rows and columns interchanged. It assumed a common maximizer, obtained there from equal singleton frequencies. This assumption cannot be inferred from equal singles when the body sees pair frequencies. [GLUE's simplex result](../om-glue/simplex.md) uses extra label banks and has an alternative allowing new cell vertices. The arguments here tolerate arbitrary subdivision size within the stated classes. The [pool payment](../om-dense-pools/pools.md#5-paying-the-whole-table) supplies the earlier bit correction. The new step treats omissions in the almost-certain set and composes an arbitrary supplied edge body with all ten readings, including invalid branches. The overlap count is [SWITCH's](../om-switch/intersections.md#3-intersecting-the-actual-row-sets). Its application here needs a separate rank theorem because only three labels vary and the earlier whole-subset tests are absent.

For the underlying rectangle principle see [Fiorini, Kaibel, Pashkovich and Theis, v2, section 2.4, equation (2), p. 9](https://arxiv.org/pdf/1111.0444v2#page=9), [journal DOI](https://doi.org/10.1016/j.disc.2012.09.015). That principle charges nonnegative factors once the common columns have been identified. The proofs above include the counting argument and no external quantitative estimates are needed.

The program semantic query on monochromatic triples and pair readings returned KERNEL. Academic semantic, title and external comparisons on metric and cut polytopes, triangle inequalities, extensions and rectangle covering were limited. Local sources included S2AG CS v2 of 2026-11-10, arXiv updates through 2026-12-29 and Crossref/arXiv from July 2026. Reference and citation queries under both identifiers for the rectangle paper reported 20 S2AG citations but zero S2AG references, with seven Crossref citations and eight references in the local subset. The two editions were not fully reconciled. Priority remains open.

The total cost on the triple union is bounded above by cubic order from the reduction. All pure masks occur, so the [ordinary-rank argument](../om-dense-pools/checks.md#cost-on-the-restricted-union) already gives a quadratic lower bound. The stronger exclusions have hypotheses on the support subdivision, covering spaces or hidden rank. They do not preclude a general projection with many different edge directions spanning nearly the full space and large shared hidden changes. This is the first gap for the requested counting-order decision.
