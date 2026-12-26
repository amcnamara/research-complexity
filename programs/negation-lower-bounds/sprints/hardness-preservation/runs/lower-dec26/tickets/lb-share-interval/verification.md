# Scope of the checks and prior comparisons

## Closest comparisons

* [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) supplies the majority construction. Use [the host's fixed conventions](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output) for all rounding, the predicate at prime seed size and the suffix. We only need the seed properties in [the tree argument](layers.md#growth-of-the-tree-probabilities).
* [D’Andrea and De Sanctis v1, Proposition 1 and Theorem 2, pp. 8–9](https://arxiv.org/pdf/1208.4702v1#page=8) and [the journal article](https://doi.org/10.1239/jap/1437658612) give shadow bounds and characterize ordinary signatures. For the colex formulation see [Serra and Vena v1, Theorem 1 and the discussion on pp. 2–3](https://arxiv.org/pdf/2305.10152v1#page=2). We use one common order for the tree words in every cell. The three integer observations must still be realized with the two actual graph denominators and the same increasing rule across totals.
* [Coolen and Coolen-Maturi, section 3, pp. 10–11](https://maths.dur.ac.uk/stats/people/fc/Coolen-DepCos12-preprint-online.pdf#page=10) and [the published chapter](https://doi.org/10.1007/978-3-642-30662-4_8) use conditional averages given component counts by type. [Marichal v2, Theorem 1](https://arxiv.org/pdf/1211.4999v2#page=4) and [the journal article](https://doi.org/10.1016/j.jmva.2013.11.002) express subsignatures through weighted differences. A conditional average places no requirement that one deterministic rule be constant across all graphs in a split for each tree word. That invariance matters both for the integer columns and for the split probabilities.
* [Ellis, Keller and Lifshitz v2, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4) and [the journal article](https://doi.org/10.1016/j.jcta.2018.12.001) give the weak biased edge inequality for the increasing sections in [the persistence proof](persist.md). In [the fixed-rank proof](ranks.md) there is instead a loss from deleting a uniformly chosen tree zero and a comparison by single exchanges.
* [Bohman and Hofstad v1, Theorem 1](https://arxiv.org/pdf/2410.05420v1#page=2) assumes more than $`w^{5/4+\epsilon}`$ edges for two-point concentration. The needed range here is $`\Theta(w)`$. [Glasgow, Kwan, Sah and Sawhney v2, Theorem 1.2](https://arxiv.org/pdf/2402.05851v2#page=2) and [the journal version](https://doi.org/10.1112/jlms.70101) concern the matching number. A central limit theorem for that statistic does not give the uniform tails of the independence number in [equation (40)](smooth.md). See also [the earlier comparison and its scalar examples](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/result.md).
* [Gessel and Viennot, Lemma 5, p. 302](https://sites.math.washington.edu/~billey/classes/561.fall.2019/past.articles/Gessel.Viennot.1985.pdf#page=3) gives the path cancellation method. [The padding calculation](padding.md) credits the supervisor's polynomial argument and uses cancellation on a matrix with fixed path length and different endpoints to obtain a support and rank refinement.

I compared the shared program and historical indexes, the academic graph and external primary statements under layer shadows, system signatures, count order, pivotal profiles, sparse graph independence numbers, moderate deviations and binomial minors. I also checked the relevant earlier results on this same host. The mathematical comparisons refer to the editions specified above. The local discovery snapshot reported S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv dated 2026-07, and arXiv metadata through 2026-12-25, plus selective updates.

I checked references and citing records for the preprint and publication identifiers where located. Serra–Vena returned four S2AG references and one citation. Each of the biased isoperimetry and subsignature papers returned zero and one, the multi-type chapter zero and 78. Local S2AG did not resolve the ordinary signature paper, the two sparse graph preprints, the path paper or the Kardeş preprint. Crossref returned one citation for the ordinary signature preprint and three references for the matching journal identifier. A dated OpenAlex update had five citing records for Kardeş. I did not resolve separate journal editions for the fixed-count Bohman–Hofstad preprint, Serra–Vena or Kardeş, or an arXiv edition for the chapter or the path paper. These searches are incomplete. **Priority remains open.**

## Partial verification

The six Lean files passed at trust zero with warnings treated as errors. Nineteen printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| File | What is checked |
|---|---|
| [Columns.lean](Columns.lean) | Weighted interior and axis transport, the final integral corner, the inverse three-cell repair, and the last shadow inequality |
| [Compare.lean](Compare.lean) | The positive comparator and weight test are equivalent to containing an eligible equal-size word |
| [Intervals.lean](Intervals.lean) | Two endpoint chains force the upper or lower subcube alternative and the latter gives cross-incomparability |
| [Rank.lean](Rank.lean) | Exchange inequality, limiting signs and quadratic constraint, contributing and single-count algebra, and the scalar switch comparison |
| [Smooth.lean](Smooth.lean) | Component trade, adjacent-group size identity under its two recurrences, and summation of the discrete curvature inequality |
| [Quarter.lean](Quarter.lean) | Stationary count algebra, the quadratic minimum and the one-quarter threshold |

The entire ordered construction, probability estimates, graph and tree interpretation, circuit resource count, asymptotics and application to K3 remain hand arguments awaiting independent review. The checks below are finite tests of formulas and sample controls.

* [counts.py](counts.py) uses exact rational arithmetic on 141 triangular rounding passes with 12,586 changed entries, 30 synthetic quantile profiles with 4,149 cells, and a failing constant-mass quantile test. It checks 2,238 small shadow families, 1,364 containment comparisons and both values of all named graph pins on 70,144 padded words for synthetic monotone rules.
* [rank_checks.py](rank_checks.py) compares direct pivotal deletion counts, their reconstruction and the split formula on 264 ranks. It tests 25,080 exchanges and 832 rate identities.
* [components.py](components.py) enumerates 273,421 different labeled assemblies on even vertex counts through ten, including two interior adjacent-ratio checks.
* [padding.py](padding.py) independently reproduces the supervisor's 10,860 nonzero profiles and 108,810 coefficients. It also checks 3,238 positive minors and 199,948 pairs of columns for the rank bound.

## Reproduction

Use the existing pinned sibling build from the research checkout.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval"
for f in counts rank_checks components padding
do
  python3 -B "$ev/$f.py"
done
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Columns Compare Intervals Rank Smooth Quarter
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
