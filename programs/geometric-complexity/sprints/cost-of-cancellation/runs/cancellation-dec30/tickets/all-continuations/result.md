# The price of one section for every continuation

BOOLEAN · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author candidate

**Finding.** The minimum joint correction rank on a complete McCormick block grows **linearly** in the number $b$ of labels at the budgets below. This remains true when one section must fit every open execution incident to zero, every gradient fiber and every binary resolution of a persistent tie. There is no quadratic necessity under unrestricted size. Conversely no choice of graph or section brings the rank down to a constant.

## Exact statement and budgets

Use $`d=b+\binom b2`$. Choose one graph computing the support on all real prices by signed affine operations and binary maxima. Charge every physical maximum once, including preprocessing, with arbitrary depth, skips, shared signals and real constants. Fix one linear right inverse of the raw gradient map. Measure the rank of the concatenation of all differences of the backward coefficients after subtracting that inverse on the gradient differences. Include executions returning the same gradient, whose difference already lies in the kernel. The experiments are deterministic, exact and nonuniform. A globally bounded absolute error can be removed by taking the recession graph first. Internal claims then concern that graph.

Let $`R_b(B)`$ be the minimum rank over such graphs of size at most $B$ and their sections. Let $g$ be the minimum scalar support size of the block, and let $H$ price one network returning a maximum flow vector on [the specified topology](prices.md#2-alternative-using-one-supplied-maximum-flow). For all sufficiently large $b$,

```math
0.023b\ \lt\ R_b(B)\ \le\ b \qquad\text{if}\qquad B\ge\min\{(4b^2+1)g,H\}+C b^3
```

for an absolute constant $C$. The lower bound holds at every feasible budget. The upper bound is attainable in order $`b^6`$ by a published flow theorem, or at a factor $`O(b^2)`$ of optimum by the scalar route. The cost at a fixed constant times the unknown minimum $g$ is open.

1. **Fixed graph.** [The section formula](readout.md#1-which-choices-count) gives affine dimension of the observed backward vectors minus $d$. Arbitrary words at zero include impossible gradients even for an average of two identical hinges. Discarding persistent choices can also lose dimensions.
2. **Lower bound.** [Triangular square reduction](hilbert.md) bounds the degree-limited polynomial evaluations on any gradient list by the squarefree count in that affine dimension. A fixed negative triangle leaves many independent signs in the fractional body. Specializing at up to four integral labels gives a strict excess over the count in $`d+0.023b`$ variables at degree $`\lfloor b/20\rfloor`$. This works even with one binary execution per vertex.
3. **Upper bound.** [The certificate](prices.md) gives complementary multipliers and positive tags for the winner slacks. At a generic price their positive equations identify the winner. A special price with a unique vertex may still have a deficient certificate. Every open execution contains a generic price. [The readout](readout.md#3-give-the-switches-zero-input-on-purpose) feeds a residual price of value zero to shared switches, routing the whole gradient directly to the input. Every helper has zero passed coefficient for every compatible mask. Two executions of the same vertex therefore give identical backward vectors. The rank is exactly $b$ in this graph for $`b\ge4`$.

## Implication for repeated use of the same gates

The [parent](../incident-pairs/result.md) at `f31a422817bb69cd07500c71efc079ea02c1b908` showed that choosing one execution per vertex of a supplied fractional block can give rank at most $b$ with only quadratic added size. Its last varying coefficient argument excluded rank zero. The result above strengthens both rank statements, at increased upper-bound cost. In the [independent product](../incident-pairs/product.md#optimization-of-corrections) the two new blocks together therefore add at most $`2b`$ to joint rank over **all** product executions at the original prices, with zero contribution on binary differences. The core can still have large rank. The independent product can violate selector overlap.

**When selector overlap is imposed**, as on the exact face, [the joint count](joint.md#2-joint-rank-on-the-secondary-prices) strengthens the result on the same [nested prices](../incident-pairs/nested.md). Fix a primary matching price, all its tied labels $T$ and a section before the second prices. A basis of at most $h+r$ active slots recovers the entire array when $r$ is the correction rank of the **concatenation** on $T$. There are $`N=(2-o(1))b^2`$ cells, $`p=\lfloor b/\log b\rfloor`$ choices each and $`h=2p(b-p)`$ independent weights. For any fixed positive fraction $\eta$ of arrays covered, even with a different patch and compatible choices per array,

```math
\eta p^N\ \le\ \sum_{j=1}^{h+r} 2^j\binom{|T|}{j}.
```

The earlier multiplier $`p^r`$ disappears because one can intersect with the annihilator of the **common** correction space. At $`G=O(D\log D)`$ for $`D=3b(3b+1)/2`$, this forces $`r=\Omega(D\log D)`$ on those tied gates. A joint cap $`r\le N`$ on constant coverage would already force $`G=\Omega(D^{3/2}/\log D)`$. The earlier sufficient cap $`N/2`$ permitted a separate space per array.

**First missing implication.** We have no such joint upper bound for the exact face. Large rank on one set of primary ties can still fit in the common graph. No addition of ranks over different prices is justified. Neither the individual endpoint inequalities nor the all-execution result on one fractional body imply selector overlap. The [sprint thresholds](../../../../SPRINT.md#what-would-change-the-program) remain open unconditionally.

## Dependence versus deletion

The [general face count](joint.md#1-face-bound-from-all-incident-executions) shows that faces of codimension $c$ admit descriptions by at most $r+c$ labeled slots on a graph with optimal all-execution rank $r$. At rank zero the facet count is at most $2G$. Conversely a zero passed row need not permit any affine substitution in place. There is even an obstruction to replacing an entire graph by one of size proportional to its backward dimension.

For the [binary example](cubes.md) with $s$ choices of each of two selector indices, $t$ bits and dimension $`D=s^2-1+(2s-1)t`$, ordinary size is at most $`ts^2+s^2-1`$. The **optimal size at rank zero** is $`\Theta(t4^s)`$. Taking $`s=\lfloor\log_2 t\rfloor`$ gives a polynomial rank-zero graph of backward affine dimension $D$, yet every graph costs $`\Omega(D\log\log D)`$. Thus the proposed compression fails even after redesign. The zero-rank implementation is far from minimum. At minimum size in this regime the rank is at least $`(1-o(1))D`$.

**Next discriminating test.** Compare the least size of a McCormick graph with rank $`O(b)`$ with the scalar optimum $g$. A concrete missing step is to supply complementary multipliers and sign tags in $`O(g)`$ maxima, or to exclude such a budget without relying on a supplied flow graph. For the stronger selector test the relevant numerical target is a common space of dimension $`o(D\log D)`$ for a positive fraction of second exposures at one primary price.

## Comparison and attribution

* [Ordered residuals](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` and [the parent sections](../permutation-masks/sections.md) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` supply the triangular recurrence, two slots and active-span argument. The [gradient fiber control](../gradient-fibers/result.md) at `62128dd487eb4b6660a7ef5fbc253ca7c6578e19` exhibits many records of one gradient. The new count measures the affine hull of all their coefficient vectors. The earlier [sprint comparisons](../../../../PRIOR-ART.md) and the closeouts in the [brief](../../../../SPRINT.md) do not give a dependence-to-deletion rule for this hull.
* On strict executions the backward vector is the differential in the gap biases. With one free output bias, the matrix of these parameter readings has rank one plus their affine dimension. Compare [Grigsby, Lindsey, Meyerhoff and Wu, v2, 18 January 2026, Definitions 4.8 and 4.12](https://arxiv.org/pdf/2209.04036v2#page=18), [journal](https://doi.org/10.1016/j.aim.2025.110636). They use evaluation Jacobians at parametrically smooth samples, including weight derivatives. Here the slice of parameters is smaller, the rank subtracts the gradient dimension and every persistent tie choice is included whether or not the parameter derivative exists. The abstract of [Matveev et al., v2](https://arxiv.org/abs/2608.30741) discusses pruning with a performance tolerance. Only abstract coverage was available for that lead.
* [Lindgren, Dimakis and Klivans, ICML 2017, Theorem 5](https://proceedings.mlr.press/v70/lindgren17a/lindgren17a.pdf#page=5), [preprint Theorem 6](https://arxiv.org/pdf/1703.02689#page=9), and [Kolmogorov, v2, 2 September 2010, (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7) supply the fractional vertex and doubled-literal context. [Hertrich and Sering, v5, 17 July 2024, Theorem 2](https://arxiv.org/pdf/2102.06635v5#page=4) supplies the vector flow size. The two-evaluation saturation of a row, the masked residual argument and the all-execution bounds are deductions here.
* [Felszeghy and Rónyai, 2009, Section 2.2](https://old.sztaki.hu/~ronyai/Felszeghy-Ronyai-grobner_combinatorics.pdf#page=4) gives the standard polynomial dimension method. [Santos and Sturmfels, v2, 12 July 2002, pp. 1 and 5](https://arxiv.org/pdf/math/0202104#page=5) describes the single-bit Lawrence configuration. No priority is claimed for the underlying squarefree method, the configuration or its cocircuit facets.

**Priority open.** Searches on 30 December 2026 used the programs index, S2AG CS v2 of 10 November 2026, Crossref-to-arXiv July 2026 and arXiv snapshot 316 with selected updates through 29 December. The late programs check had digest prefix `e905b49d99d1e7`. Lexical and vector terms included `backward coefficient span`, `persistent ties`, `squarefree monomials`, `Hilbert function`, `union of cubes` and `two selectors`. Leading comparisons included the sections and incident-pair results above, `triangular-matching/wall.md` and `tape2-scale-guarded/rank.md`. The latter two address different rank questions.

S2AG covers CS-to-CS links for citing years from 2020 and abstracts from 2018. Both identifiers for the functional-dimension paper led to 20 local citations and 20 references. The pruning lead had 35 references without local citations. The standard-monomial chapter had two citing records and no references. Neither identifier for the Lawrence paper resolved to a local S2AG corpus ID. The [parent search](../incident-pairs/result.md#dependencies-and-prior-work) records sparse coverage for the older fractional results. Live citation requests and the two additional PDF requests remained pending. Locators above refer to the editions linked. Matching final edition numbering, external priority and exhaustive coverage are unresolved.

## Verification and replay

Author derivations and checks only. No independent verdict. The five notes identify the precise scope of each computation. The 22 Lean results check components, including section minimization, tie cancellation, the row update, triangular independence, dimension bounds and the local bypass obstruction. Reported axioms are a subset of `propext`, `Classical.choice` and `Quot.sound`. The global circuit constructions, asymptotic estimates and application to all exposures remain hand proofs.

Run from the checkout root with the pinned sibling Mathlib build.

```sh
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/all-continuations
for test in readout prices hilbert joint cubes; do python3 -B "$ticket/$test.py" || exit 1; done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Rank Prices Hilbert Joint Cubes; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$ticket"/*.md
```
