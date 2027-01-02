# Exact tests interspersed with quadratic tests that have a margin

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate depth bound.** The [genuine array](stability.md#a-genuine-array-with-every-local-change-checked) at `cf4a3655a3227a1c79067dd0273096eb80b8b154` also survives **exact** endpoints certified on the current relaxation, subject to a depth bound. At polylogarithmic square degree, even polylogarithmically many sequential exact batches of arbitrary width and unlimited intervening quadratic batches with reserve cannot empty this slice. A margin test can interrupt the accumulation of degree along a dependency path. A later test can bypass the interruption by using an earlier exact inequality directly.

## Rule and conclusion

Keep the parameters $`k=\Theta(t^{171})`$ and $`H=t^{132}`$, substitution, signed family $`P_D`$, negative grid loss and every comparison for up to $t$ bit flips from [stability](stability.md). Fix an integer $`2\le d\le t`$. The initial slice uses normalized Boolean moments through degree $`2d`$ and square positivity through base degree $d$. Require the initial quadratic inequalities on all squares of degree at most $`d-1`$ in the multiplier. Grant any consistent fixing along a path touching at most $`H/2`$ groups, as in that proof. All references below to a degree bound on a square multiplier refer to the degree **before squaring**.

A finite acyclic list can give node $i$ any subset $`E_i`$ of earlier tests as premises. Its slice $`K_i`$ consists of the initial slice with the tests in $`E_i`$ imposed. Include every constraint the validity statement needs. In particular a test certified only on the entire current slice may have to list all earlier tests. A test adds

```math
       T(u^2 q_i)\ge 0\qquad(\deg u\le s_i),\qquad
       2s_i+\deg q_i\le 2d .
```

Here $T$ ranges over candidate readings and all polynomials are Boolean-reduced. The scalar polynomial $`q_i`$ may be chosen adaptively. Give each test a charge $`c_i`$ in degree units, using one of two justification rules.

* **Exact.** Require $`T(q_i)\ge0`$ on $`K_i`$. Set $`c_i=s_i+\max(\{0\}\cup\{c_j:j\in E_i\})`$. This even allows higher-degree scalar polynomials inside the displayed limit.
* **With reserve.** Use a quadratic, $`s_i\le d-1`$, and require $`\inf_{K_i}T(q_i)\ge t^{-2}\sup_{K_i}|T(q_i)|`$. Set $`c_i=0`$.

**Claim.** If $`c_i+d\le t`$ for every node, the entire family after the path fixing passes **all** tests simultaneously when truncated to $`2d`$. Each untouched main mask can still hit $`t^{10}`$ in a surviving reading. For a sequence of $L$ exact batches of quadratic tests with $`s_i\le d-1`$, each batch justified using previous batches alone, $`L(d-1)\le t-d`$ suffices even with unlimited reserve tests interspersed. With smaller dependency sets use the actual recurrence.

For example take $`d=4`$ and $`t\ge10`$ sufficiently large. Two successive fully localized quadratic tests may have charges three and six. A reserve test using both has charge zero. An exact test using that last test alone has charge three. If it also needs the second exact test, its charge becomes nine. Thus repeating the first pattern arbitrarily often is allowed if every new pair of exact steps relies on the past only through the preceding reserve test and the initial slice.

## Proof

Use the signed readings **before truncation**. For every node, every family member and all $f$ with $`\deg f+d+c_i\le t`$, prove

```math
         P_D(f^2 u^2 q_i)\ge0\qquad(\deg u\le s_i).                    \qquad (1)
```

Proceed in list order. All parent tests already hold with $`f=1`$ for every family member. These members satisfy the initial conditions, so their truncations are in $`K_i`$.

At a reserve node, [estimate (8)](stability.md#why-localization-cannot-remove-the-family) for this same family applies with multiplier $`fu`$. Indeed $`\deg(fu)\le t-1`$. The reserve is measured on $`K_i`$. Its consequence for the unweighted family suffices for that estimate. This is exactly why no parent charge enters this step.

At an exact node put $`w=fu`$. Then $`\deg w+d\le t`$ and $`\deg w+d+c_j\le t`$ for each $`j\in E_i`$. For any $`\epsilon\gt0`$ define a functional through degree $`2d`$ by

```math
             B(v)=P_D(w^2v)+\epsilon P_D(v).
```

It has mass at least $`\epsilon`$. Its normalization satisfies the initial constraints. Indeed if $`\deg v\le d`$, then $`\deg(wv)\le t`$, so both summands are nonnegative on $`v^2`$. For the localized quadratic constraints the corresponding degree is at most $`t-1`$. Fixed coordinates remain fixed. The first summand satisfies each parent test by (1) with $w$ in place of $f$. The second satisfies them by the already established unweighted case. Therefore $`B/B(1)\in K_i`$. Apply exact validity and multiply by $`B(1)`$ to get $`P_D(w^2q_i)+\epsilon P_D(q_i)\ge0`$. Let $`\epsilon`$ decrease to zero. This proves (1) without any assumption that $`P_D(w^2)`$ is positive.

Now take $`f=1`$. The same family persists, including the member with all bits in any one untouched group fixed to one. For nested coordinate choices, fix a consistent completion for the whole path and use this family throughout. Each earlier test valid under weaker fixings remains valid on the restricted slice. A merge that adds conditions beyond the two stated rules needs a separate justification.

## Scope and checks

The [tight endpoint example](stability.md#a-tight-endpoint-breaks-this-witness) uses validity on the family alone. At $`2d-1\le t`$ a single fully localized quadratic valid on the initial slice cannot remove that family. In particular the endpoint in that example must fail in expectation elsewhere in the small-degree slice. Concretely, its linear multiplier gives a violating reweighting by the same argument with no parents. The reweighted functional has positive mass because the linear multiplier is nonzero on at least one of the positive layers and the domination estimate (2) in the earlier proof holds.

Thus to empty the slice within these rules at small $d$ one needs a dependency path of exact tests whose summed multiplier degrees exceed $`t-d`$. The necessary path length at $`d\ge2`$ for quadratic tests with $`s_i\le d-1`$ exceeds $`(t-d)/(d-1)`$. The argument even grants free choice of inequalities and real coefficients. It gives a depth requirement, compatible with polynomial cost. It proves no representation or bit lower bound for an unrestricted [grid separator](../../../../MODEL.md). A separately valid test on actual violating words can escape the rule. Each actual evaluation in the starting slice retains the same word throughout because a nonnegative reading there stays nonnegative after multiplication by a square. The initial bit comparisons themselves only guarantee preservation of a minimizing representative.

[Depth.lean](Depth.lean) proves the induction on an arbitrary dependency graph in topological order using the unnormalized perturbation above. In `survival` take `read a f v` to mean $`P_D(f^2v)`$, `loc u v` to mean $`u^2v`$ and `base` to describe membership of the restriction to degree $`2d`$ in the homogeneous initial slice. The inputs include the degree rules, initial feasibility for reweightings, validity after positive normalization and the implication of the separate reserve estimate. The latter and the signed construction remain hand proofs. The [Lean replay command](stability.md#verification-and-comparison) with `Depth.lean` gives only `propext`, `Classical.choice` and `Quot.sound` for both theorems with trust zero and warnings as errors.

Square reweighting with a degree loss is standard. See [Barak, Kothari and Steurer, section 3, PDF page 12, 1 February 2017](https://www.ias.edu/sites/default/files/math/csdm/16-17/BarakKoSt_2017.pdf#page=12). Here it combines with (8) of the earlier proof to count only uninterrupted exact dependencies. I checked the primary passage, searched the shared index for pseudo-distribution reweighting and checked limited citation and reference listings at [arXiv](https://arxiv.org/abs/1701.06321) and [DOI](https://doi.org/10.1145/3055399.3055488) in the [same snapshot](stability.md#verification-and-comparison). The semantic search reported a stale local shard. The broad title search exhausted temporary database space after finding the record. Both direct identifier searches completed. The S2AG reference list was empty and I did not compare every version. Priority remains open.
