# Scope of the checks

[Result](result.md) · [history](library.md) · [first row](rows.md) · [correction](correction.md) · [simulation](simulation.md)

## Fixed sources and comparisons

The checkout at start was `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. Use that revision for the [sprint](../../../../SPRINT.md), [model](../../../../MODEL.md), [source list](../../../../SOURCES.md), [controls](../../../../controls.py), [shared affine recourse comparison](../../../../../../SECOND-LOOK.md) and [reviewed grid transfer](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md). The grid and its gate accounting supply the contract. The row proof uses the full-span swap argument there and adds the two-slice calculation. The recourse comparison concerns affine witnesses over shared domains. It does not give the adaptive zero conditions on a conditional row.

* [Kurz, aiXiv 2701.00878v1, January 2027, Theorem 2 and equations (4)–(5)](https://aixiv.online/pdf/2701.00878v1#page=3) is an external preprint. The calculation uses the proposed ansatz, with no appeal to its sufficient theorem. Its printed harmonic endpoints are recorded in [the correction note](correction.md#the-rule-being-tested). The author's formalization was not audited.
* [Friesecke and Vögler, SIAM Journal on Mathematical Analysis, 2018, Theorem 2.1](https://arxiv.org/pdf/1801.00341#page=8) describe the two-point marginals at a fixed length. See also [Vögler, Journal of Mathematical Analysis and Applications, 2021](https://arxiv.org/abs/1901.04568) for the finite geometry. The distinction among extension lengths is established background. The examples here retain diagonal exclusion, a full contrast covariance and exact cut signs on the prescribed grid. In particular a proper extension is compatible even with strict rejection.
* [Warren, 2003, Theorem 2 and p. 95](https://www.cs.rice.edu/~jwarren/papers/unique.final.pdf#page=2) gives the facet vanishing principle for vertices in rational barycentric coordinates. Conditional rows need not be vertex coefficients. The extra work here is to find many mandatory neighbors in one row under a weak comparison and to charge an adaptive menu on a finite grid. No priority is claimed for the cut inequalities or the factor principle.
* The first-hit estimate is a finite stopped nonnegative supermartingale argument of the type discussed by [Howard, Ramdas, McAuliffe and Sekhon, 2020](https://arxiv.org/abs/1808.03204). A simpler distinct-subset count on a permutation language would resemble the [Glaister–Shallit lower bound, 1996](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf). The exposure proof instead allows arbitrary history-dependent convex combinations and early exit, and requires no fixed accepted language. The simultaneous path selection and disjunction use the classical [Adleman, Theorem I, 1978](https://mikael-monet.net/share/papers/adleman1978.pdf) and [Balas, 1998](https://www.sciencedirect.com/science/article/pii/S0166218X9800136X) arguments. These are explained in the simulation itself.

**Search coverage on 2 January 2027 UTC.** Queried the local program and cumulative indexes, including semantic search for conditional pair laws, sampling without replacement, clique facets, rational barycentric coordinates and forced padding. The local historical shard reported staleness. Used the offline academic index with arXiv changes through 29 December 2026, Crossref to arXiv July 2026 and partial S2AG CS v2 dated 10 November 2026. Looked up references and citations under the arXiv and DOI keys for `1507.04985`, `1603.01039`, `1801.00341`, `1901.04568`, `1808.03204` and `1711.00891`, and DOI keys for Warren, Glaister–Shallit, Adleman and Balas. Warren's identifier had no local match. Several reference sets were empty. The aiXiv edition postdates the local arXiv window and is a different service. Web checks included the primary copies linked above and searches on fixed-cardinality clique facets, triple entropy and pair-marginal extension. Coverage of subsequent editions, citation chains and other names for these questions is incomplete. The arguments are self-contained within the registered model. Priority remains open.

## Replay

Run at the repository root. The Lean command uses the pinned Lean 4.19.0 and the matching mathlib installation in the sibling checkout.

```sh
sprint=programs/geometric-complexity/sprints/clique-cut-separator
ticket="$sprint/runs/clique-cut-jan02/tickets/cc-design"
python3 -B "$sprint/controls.py"
for src in "$ticket"/*.py; do python3 -B "$src" || exit 1; done
for src in "$ticket"/*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$src") || exit 1
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

| Check | Scope |
|---|---|
| [checks.py](checks.py) | 15 independent tight bases modulo $1009$, 21 actual translated boxes and 253 full-support terminal margins. Each sampled box contributes one point, not an enumeration of the box. |
| [triple.py](triple.py) | 1,262 positive transitions and 8,896 equations including zero pairs on the uniform, weighted group and parity controls. Two-hit fits at 124 sizes and 254 proper-extension tests including negative perturbations at four bit depths. |
| [padding.py](padding.py) | Plain supports and weighted singleton multisets at five sizes, one asymmetric choice with exact average recovery and 24 strictly negative padded losses. |
| [Exposure.lean](Exposure.lean) | Four declarations for the convex mixture and norm bounds, path inequality and exponential step. The stopping argument and application to cut losses are manual. |
| [Row.lean](Row.lean) | Three declarations for a zero contribution, a weighted selection and a neighbor count. The hypotheses come from the cut calculation. |
| [Grid.lean](Grid.lean) | One interpolation and counting theorem using the line argument below. |
| [Padding.lean](Padding.lean) | Seven declarations for compulsory rows, copying, marker updates, distinguishable ratios, endpoint inheritance and counting an injection. The induction through all state coordinates, bit budgets, path selection and convex hull proof are manual. |

The 15 printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. There is no end-to-end formalization of a grid price. All experiments are finite, with no search over arbitrary hidden laws.

## A second proof of the interpolation count

Here is the application of `MemberGrid.price` to [(1) of the row note](rows.md#statement-and-price). Use one polynomial $G$ equal to the product of **all** marked polynomials in the retained rules. It is nonzero and has degree at most $`M(r-2)D_0`$. For each rule take as exceptions those $S$ that miss its marks. The binomial count in the note bounds this exception set. For every other cut outside the union of exceptions, at each of its box points a successful rule must zero at least one of its marks. Thus $G$ vanishes at all box points, even with a different choice at each point.

Choose a point $x$ where $G$ and all the nonproportional forms $`L_S`$ pulled back to the two fields are nonzero. Choose a direction $v$ where all $`L_S(v)`$ and all differences $`L_S(x)L_T(v)-L_T(x)L_S(v)`$ for distinct cuts are nonzero. Each avoidance is possible since the finite product is a nonzero polynomial over the reals. The line $x+tv$ meets the hyperplanes at distinct parameters $`-L_S(x)/L_S(v)`$. If the polynomial restricted to the box's affine span vanishes identically, the corresponding parameter is a root of $G$ on this line.

These are the manual hypotheses of [Grid.lean](Grid.lean). It uses one variable per box parameter, a grid side at least the number of cuts and the same degree bound on the box and line restrictions. The theorem handles the large-degree case directly. Otherwise it checks interpolation using `MvPolynomial.eq_zero_of_eval_zero_at_prod_finset`, bounds the union of exceptions, and injects all remaining cuts into the roots of the nonzero line polynomial. The resulting bound also holds with the original number of rules before discarding those with too few coordinates.
