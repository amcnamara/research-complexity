# SQUARE · Redesign on the unchanged factors

[Tensor prices](../../../../SPRINT.md#two-independent-receiving-tests) · [transfer](../../../../../../OBLIGATIONS.md) · 1 January 2027 · candidate

**Decision.** On the interleaved family below, a polynomial redesign on the very same tree prevents simultaneous real norm composition in dimension three on any two original factors, after **every** exact linear output map. Any fixed polynomial degree in the pinned values fails to achieve this. For general products the result is quantitative. A bound for polynomially growing dimensions follows conditional on the external Euclidean price. A logarithmic ceiling on every factor from the initial solution alone remains open.

## Scope

Let $`f=\prod_i f_i\gt0`$ be the given structured Boolean product on disjoint multiplicatively indecomposable blocks. Let $N$ be two plus the bit count, monotone source size and total compiled edge cost of a supplied real compatible solution. The designer chooses a single new vector before the analyst acts. The analyst may apply one real linear output map preserving the lengths at every word, pick any tested original factors and substitute arbitrary linear combinations of their postmap rows. The test requires squared norm proportional to $`\prod_i\|y_i\|^2`$ on **all** synthetic tuples with local real dimensions $`q_i`$. It does not require agreement with an observed exterior. The [precise test and costs](residual.md#one-vector-for-all-tests) allow signs, basis changes, any first tree, sharing, all self-products and output links. There is no approximation or randomness. All source blocks remain present and independently testable.

## Strongest unconditional comparison

On [the grid family](grid.md) take $`k=2^q`$ factors with $q$ independent $m$-bit integers apiece and $`m=k`$. Each factor is one plus a small weighted sum of their squares. There is an interleaved polynomial solution with pinned rank $`q+1`$ on **each** factor, giving a naive tensor list of size $`(q+1)^k`$. In fact the following two conclusions hold on the same source.

1. A redesign polynomial of individual degree below $`2^{m-1}`$ in the encoded integers necessarily admits simultaneous dimension $`q+1`$ on all factors. This includes multilinear recombination of pinned lists and survives every exact linear readout. The integer grid forces the squared identity to hold as a polynomial. Real leading terms then force affine dependence on each integer block. Homogenization is accessible by linear combinations of observed rows.
2. Using the Boolean inputs, a single redesign leaves at most one factor with $`q_i\gt2`$. The same statement holds on any tree supporting a polynomial first solution. Even a parameter choice with exponentially costly signed scalar roots works. The escape uses a long correction list at only one factor per term and ordinary dependence through just two features elsewhere. Two oversized local substitutions kill every coordinate on a tuple of nonzero inputs.

This provides a genuine limitation on transformations of the pinned outputs by low-degree polynomials. Exponential degree in those values is compatible with polynomial Boolean edge cost. It gives no general lower bound on arbitrary redesigns.

## General bound and first unpaid term

[One joint residual list](residual.md) avoids multiplying the ranks of all the factors that lack a short local description. Pin the supplied vector once on the complement of that remaining set. If its compressed length is $r$, a register of order $D$ for the ordinary factors needs fewer than $`r+D`$ total coordinates per version. All correction versions start at the same vector. Fixing arbitrary synthetic arguments elsewhere leaves the residual sites a common linear image of only $r$ coordinates, regardless of the number of versions.

* **Unconditionally**, for any fixed $`c\gt0`$ at most $`\lfloor n/(1+\lfloor c\log_2 N\rfloor)\rfloor`$ sites need exceed dimension one by tabulating small blocks, where $n$ is the total number of bits. Each additional factor with an ordinary list of logarithmic length can be capped at that length. With the local difference certificate in [the reserve lemma](reserve.md), all but one certified site can be capped at their respective ordinary feature counts. Equations (1)–(3) in [the general proof](residual.md) give the cost and residual limits.
* **Conditional on [E379](../../../../SOURCES.md#euclidean-prices)**, for any fixed $`\epsilon\gt0`$ at most $`\lfloor\epsilon^{-2}\rfloor`$ sites reach $`N^\epsilon`$ for all sufficiently large $N$ when using only ordinary and residual lists. This comparison also holds on the original supplied vector. With correction lists count one further possible site. [Equations (4)–(7)](residual.md#numerical-limits-on-the-residual-sites) give a finite test, a subpolynomial dimension threshold and a strict improvement of the finite comparison by keeping the exact wire lengths. The price premise concerns a formal identity obtained from the synthetic test. Observed lengths alone would not supply it.

For the unrestricted question the first unpaid cost of using a pinned list of dimension $d$ as an ordinary factor is register order $`2^{1+\lfloor(d-1)/2\rfloor}`$ for $`d\ge2`$. The alternative needs both few ordinary features and an affordable correction. Bare pinning has not supplied either bound in general. This is a redesign from a given solution. The [general monotone simulation question](https://arxiv.org/pdf/2408.11778v3#page=6) and the geometric lower bound are unchanged.

## Relation to earlier evidence and next decision

The [earlier common-map test](https://github.com/amcnamara/research-complexity/blob/1304eb80ae711d28e13fec8c75d2f72d2370dd2e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map/result.md) supplied the kernel argument. Its general-source version changed the table. Here every guarantee concerns the original table. The [prior difference rule](https://github.com/amcnamara/research-complexity/blob/776178a1a49ddb858ffdd5b81be26f39777dfe18/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-multiply/product.md) used reserve $`64k^4`$. The new rule needs order $`k^2`$ and proves the exact threshold among symbolic formulas with a shared ordinary parameter per term and one possible correction. [Gauss–Radau quadrature](https://www.cs.purdue.edu/homes/wxg/selected_works/section_08/164.pdf#page=1) and the [orthogonal register method](https://github.com/amcnamara/research-complexity/blob/920affd4871ad26e48b977431fb8a757bc85bc3e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/lift.md) are established ingredients. Compare the [earlier complementary-list construction](https://github.com/amcnamara/research-complexity/blob/46dde6e741f6ebd487f133ad9228f25d323100f9/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond/overlap.md) for small perturbations.

**Next decision.** Independent ordinary parameters achieve the optimal linear reserve $`R=k`$ with up to $`2^k`$ products by assigning each odd monomial to one of its sites. Can polynomially many products do this? This would extend the two-feature test to a larger perturbation range. The exact shared-parameter lower bound does not decide it.

Program and historical searches included products of compatible squares, interleaved trees, orthogonal multiplication and grid interpolation. The local index flagged staleness. The academic search included multiquadratic composition, Hurwitz–Radon and quadrature, with S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, arXiv metadata through 29 December and selected updates of 23 and 26 December. Two broad searches exhausted the local query spill limit. Narrow title searches, identifier checks and primary statements supplemented them. The circuit paper had 23 incoming and 59 outgoing S2AG links on `2408.11778` but no S2AG match on `10.1609/aaai.v39i18.34100`. OpenAlex gave 33 incoming links for each edition. [Rossman and Zhu](https://arxiv.org/abs/2512.01227) had 22 outgoing and zero incoming S2AG links there, without a resolved [ITCS edition](https://doi.org/10.4230/LIPIcs.ITCS.2026.113) in that shard. The quadrature paper had no resolved S2AG match. Cite [Sra by title and PDF](https://hexagonmath.org/pdf/2611.01066v1#page=6). The numbers in the hosting path and PDF margin correspond to unrelated titles in the local arXiv snapshot. No arXiv attribution is assumed. Priority is open.

## Reproduction and verification

| Main checkpoint | Scope | Checks |
|---|---|---|
| `352faf923`, `d74af60be` | [Reserve and endpoint rules](reserve.md) | [Five local lemmas](Reserve.lean) · [rational replay](reserve.py) |
| `8624e7870` | [Interleaved example](grid.md) | [Five local lemmas](Grid.lean) · [exact replay](grid.py) |
| `1cad9d3e2` | [General tradeoff](residual.md) | [Four local lemmas](Residual.lean) |

The sprint controls and both exact replays passed. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` on the 14 local statements. General theorems and representation costs are hand arguments. No independent review.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-redesign
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
for f in "$ticket"/*.py; do python3 -B "$f" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for src in "../$ticket"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src" || exit 1; done)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
