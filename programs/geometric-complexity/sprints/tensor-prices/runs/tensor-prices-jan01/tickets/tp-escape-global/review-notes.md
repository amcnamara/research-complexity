# What the collective comparison decides

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author evidence. The question is the **maximum over required grid arrays** of the minimum price of a cover admitting that array. The price here is the larger of the interval count and the longest expanded monomial list. Each cover has to rule out *all* forbidden nonnegative inputs at zero allowance. The witnesses across intervals may differ. Acceptance of required inputs allows the original small tolerance. All upper constructions here admit them at zero. Negative entries already fail the two-label test in another mode.

## Decision and evidence

The previous local lower strategy **fails on its own required input**, even allowing just scalar systems enforcing a positive-part demand bound. A forbidden completion that evades one long interval cannot pass the entire new cover. There is also a full local versus collective separation on an open region containing full-support examples. The maximum over *all* required arrays remains open. These are claims about the interval model.

* [The original layer](pairs.md), revision `a11558d827917fab671ddfb19e9b0634a53ba11a`, uses $`O(k^4)`$ systems with just one monomial. It replaces the bound from [the first profile test](profile.md) for that particular example. The [tagged layer](ray.md) even forces a single ray with $`O(k^2)`$ scalar systems. The corresponding local exponent is $`\Omega(r^{1/3}\log r)`$ in the logarithm of the price.
* [The robust scalar proof](scalar.md), revision `84d6a3b5c10723bba45ce29b784eb78ff4fac5f9`, is the strongest comparison. It supersedes [the first perturbed estimate](open.md). With $`l=\lceil20r^{2/3}\rceil`$ and $`|H|=\lfloor4(r-l)/3\rfloor`$, take the independent uniform layers of counts $`r-l`$ on $H$ and $l$ on the rest. Add arbitrary contamination through weight $`1/(100k)`$. One fixed list per $H$ gives the quartic count and constant monomial throughout. Every nonzero required grid array here still pays the full local exponent. The local lower uses actual grid completions, the tolerance after rescaling, and the external degree premise below.
* [Rare labels](rare.md), revision `0bab12b4ab04775378c471e7ca060089fffcb81a`, gives another polynomial scalar branch when an $r$-set loses at most one member in expectation and each positive miss has the indicated spread. Even exponentially rare labels can be distinct. Here the two-miss demand can be signed. The lower estimate on every twenty-subset, together with the signs on those subsets, pays each larger word by averaging.
* [Transferred counts](counts.md) allow arbitrary correlations when only $`O(k/\log k)`$ representatives have marginal below $`r^{-1/3}`$. [Partial deletion](budget.md) and [sparse supports](sparse.md), the latter at `6439a54377267789fddea167355e1e50b51887dc`, improve the exponent even with individual soundness for any law on $`O(k^{1/3}\log^\eta k)`$ masks at fixed $`0\le\eta\lt1`$. No lower threshold on their weights is used.

For the two polynomial branches with perturbations or rare labels, the high set can be selected by comparisons at binary endpoints, with its cardinality checked. All scalar systems have exact polynomial evaluation cost there. Listing the possible sets literally could cost exponentially many covers. For the sparse and general profile upper bounds the choices are made at the intended law. One per grid string can already cost $`2^N`$ for bit length $N$. The latter choices have no efficient common selector proved here. Sampling is only for existence of a fixed list. There is no probability of error in testing signs.

For a full family one may retain the earlier general cover on all uncovered inputs. The previous upper bound then remains the worst-case guarantee. To improve it one needs either a general certificate or a way to treat **arbitrary** large overlapping supports with many distinct rare labels, including misses giving much more concentrated conditional profiles. A new lower test must defeat the whole coordinated list for some required input. Neither direction has been established. Nothing here sharpens the full joint price $B$ or gives an upper bound for $V$.

## Sources and priority

The base model and the dyadic completion are in [the individual bound](../tp-escape-plane/limits.md) at `66f3a57a3075df36c7b4fb34349ea95e4537115b`. The [endpoint linkage and capped tests](../tp-escape-plane/plane.md) are at `5b2ad307915ba1301c60086b523a5488d6c5207c`. [The joint review](../tp-check-joint/review.md) at `53f6538e615552d74da5c2851355bb1451fd9aff` confirms the previous direct price upper bound. Its verdict excludes the local lower test and this new comparison. [The deletion review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md) at `38884242a408962919eee6d5a1d405f4110156ae` supplies the invariant adapted to the smaller charged set. [SWITCH's families](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/families.md) at `0194cabe63cb3be8bbdc5433afaab9014bcc70cc` and [PRICE's lists](../tp-price-flags/intervals.md) at `185c06abbd45f916ba69cbe8c163d3361d07a739` are earlier local counts. [PRICE's neighborhood proof](../tp-price-flags/neighborhood.md) at `805d36b619868066f25e752c22ec8fd3534242ae` uses direct tests of a quadratic lower bound in a different construction. Here the positive-part inequalities from specified intervals must themselves imply enough pair bounds or finite signs, on every array that passes simultaneously.

[Lee, Prakash, de Wolf and Yuen, Theorem 1.1(1)](https://arxiv.org/pdf/1601.02311#page=3) gives the uniform-error square-degree lower bound used on the restricted cube, with first root one and error $`1/100`$. It supplies the degree premise for the local comparison. No collective conclusion is taken from it. Compare the random covering argument of [Erdős and Spencer, Theorem 13.4](https://real-eod.mtak.hu/19636/1/505_642.pdf#page=78) for the thinning step. The particular union bound and one-dimensional partial-sum ordering are proved directly in the evidence.

The program search included semantic matches for hit moments, deletion, capped intervals and conditional counts. The academic search included covering designs and partial-sum ordering, with both reference and citation queries on [the degree preprint](https://arxiv.org/abs/1601.02311), [the proceedings record](https://doi.org/10.4230/LIPIcs.CCC.2016.17) and [the covering-design record](https://doi.org/10.1006/jcta.1998.2927). The index reported arXiv 316 through 2026-12-29, S2AG CS v2 of 2026-11-10 with citing years from 2020, and Crossref to arXiv of 2026-07. The degree preprint returned eight S2AG citations and one Crossref citation with no outgoing references. The proceedings DOI did not resolve locally, and the covering-design DOI had no S2AG edges there. A follow-up abstract search exceeded the local temporary-storage limit. Narrower title searches recovered the covering-design record and had no exact hit for conditional marginal polytope inequalities. Coverage of older books, other editions and non-CS citations is incomplete. Priority remains open.

## Verification and replay

These are author checks. The four Lean files were replayed at trust zero with warnings as errors. Their 23 declarations report only `propext`, `Classical.choice` and `Quot.sound`. [Collective](Collective.lean) verifies selected square, balancing, average, count and duplicate steps. [Sharing](Sharing.lean) checks the pair coefficient, rounding, a sign, tag identity and overflow estimates. [Robust](Robust.lean) covers the all-extension high pair, averaged tuple, perturbed pair calculation and one-high sign. [Rare](Rare.lean) covers the maximum-miss inequality, two-miss demand, extension from twenty and addition of further high labels. Construction of the systems, the mask witnesses, index counts, asymptotic estimates, sample-cover existence, grid completion and endpoint cost accounting remain hand proofs.

[Collective controls](collective.py) checked 471,495 cyclic windows, 378 conditional sums, 81 excluded masks, 816 ties and 16,832 covering fractions. [Sharing controls](sharing.py) checked 350 tag equations with eight zero-mass conditionals, 2,002 uniform sizes, 13,951 integer excess inequalities and nine grouped-weight cases. They include a sparse numerical case outside the pair rounding regime. [Perturbation controls](robust.py) checked both schedules and the sampled lower margins with exact rationals in 3,009 dimensions, including ceilings off the perfect cubes. Finite substitution does not establish an asymptotic result.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-global
python3 -B "$d/collective.py"
python3 -B "$d/sharing.py"
python3 -B "$d/robust.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Collective Sharing Robust Rare
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
