# A single subtraction must change many coefficients

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author result, pending independent review.** For every body and dictionary solving the [whole mixture table](../../../../MODEL.md) at polynomial joint width $b$, arbitrarily close to every pure mask, **every feasible correction at every point of most open winning regions** must change at least

```math
   \begin{cases}
    \Omega_P(D/\log^2 D) & \text{if } b\le n^P,\\[0pt]
    \Omega_K(D/(\log D\log\log D)) & \text{if } b\le K D\log D
   \end{cases}                                                          \qquad (1)
```

coefficients at once. This counts actual nonzero entries of the correction, including negative ones. One sign suffices for the same order on the support of **one zero-word column**. On those indices the differences of feasible corrections project onto every vector, yet no nonzero such difference or linear combination can be supported just there.

Here the count of regions is by distinct winning affine functions on the specified weight polytope. It gives no lower bound on their volumes. For any fixed **selection** the same conclusions hold using only its correction differences, with possibly different exceptional regions. The columns, pure coefficients and negative body may all be redesigned before applying the statement. The quantifiers on feasibility fix the pure coefficients as in the model.

This rules out a shared set smaller than (1) and even a choice of such a small set separately at every mixture. It leaves open larger shared sets and the unrestricted growth of $`B(n)`$ beyond the direct counting scale.

## From two opposite payments to one correction

Fix a polytope $W$ of probability weights and restrict to its relative interior. Write $`p_\lambda=C\lambda`$ for the average of the fixed nonnegative pure coefficients. For each negative vertex $q$ let $`t_q(\lambda)=\sum_A\lambda_A T_A(q)`$. The smallest of these affine values is the subtraction $`\Delta_\lambda`$. Identify functions agreeing on $W$. Retain the $M$ functions minimal on relatively open sets, one vertex per function. The open region of such a function consists of the relative interior points where every distinct function is strictly larger. This definition permits several vertices with the same function. If $`M\gt1`$ the subtraction is positive throughout the relative interior, since a nonnegative affine function vanishing there would vanish identically.

Allow a nonempty set of corrections at **each** such interior point, anywhere in the full feasible set. This covers both one selection and all feasible choices. Let $H$ span all differences in this collection, including across weights. Put $`R_b(s)=\sum_{j=0}^s\binom bj`$.

**Finite claim.** For $`M\gt1`$ and integer $`s\ge1`$, at most $`R_b(s)^2`$ open regions admit any point and allowed correction violating the following joint requirements.

1. The correction has at least $s$ nonzero entries.
2. On a set $Z$ of at least $`\lceil s/2\rceil`$ of its entries the sign is strict and constant. Either these positive corrections cancel positive pure averages at a winning zero-word column, or these negative corrections create new payments from zero pure averages on one losing zero-word column. Each index touches the indicated column. In both cases $H$ projects onto all of $`\mathbb R^Z`$ and has no nonzero vector supported on $Z$.

Suppose more regions fail. Choose one bad interior weight and allowed correction in each, and apply [the crossed payment argument](cross.md#a-charge-from-any-collection-of-open-regions) at those choices. That argument uses only linear identities on the span of the normalized corrections. It applies unchanged with the whole allowed collection defining the span. In particular the sparse column representatives there agree with the affine profile on the entire region by using an allowed correction at each point. Thus for two bad regions $i,j$ we obtain disjoint sets of size at least $s$ in both orientations, with the projection and absence of supported motion on each set. On the first set the multiplier at $i$ pays strictly on a zero-word column winning at $j$. On the other set interchange the roles.

At any index $l$ of the first set,

```math
         p_{i,l}-\Delta_i v_{i,l}\gt0,\qquad
         p_{j,l}-\Delta_j v_{j,l}=0 .
```

The pure average at $l$ is nonnegative affine in the weights. It is positive at both interior points or zero at both. Equivalently both distributions are positive on precisely the masks that occur anywhere in $W$. If positive, charge the strictly positive correction at $j$. If zero, charge the strictly negative correction at $i$. This assigns the entire set. Repeat on the opposite set. By disjointness at least one row gets at least $s$ distinct indices in total, and one orientation contributes at least half of them. Projection and absence of supported motion pass to that subset. This contradicts the bad choice in that row. No sign condition was put on the kernel.

In particular, if every index touching the winning zero columns occurs in a pure coefficient of a mask present in $W$, only the positive alternative is needed. More generally, counting only decreases could miss the entire charge in an orientation.

## How many regions and where

Use [the packed profile estimate](cross.md#supplying-many-profiles-in-the-same-chamber) from the direct masks. At $`b\le n^P`$ one can take $W$ arbitrarily near any prescribed pure mask, with fixed individual frequencies and pair frequencies in a single strict order. It has $`M\ge 2^G`$ with $`G=\Omega_P(D/\log D)`$. At $`b\le K D\log D`$ one can also take [the smaller hull with each local mean fixed](triples.md#what-survives-arbitrary-redesign), choosing the block constant sufficiently large for $K$. The profile counts use the exact joint table and allow all choices of winning vertex.

For a full-dimensional version take instead a small homothetic copy of the entire weight simplex about the given pure mask, containing the first $W$. The closed regions of its open profiles cover the copy, hence their vertices also give a list meeting all the packed faces. The same lower count applies. In this version individual frequencies can vary. There is no restriction on how many optimizers tie elsewhere.

In each case choose $s$ at the scale in (1), decreasing its constant so that $`R_b(s)^2\le 2^{G/2}`$ by [the binomial estimates](cross.md#supplying-many-profiles-in-the-same-chamber). Thus at most a $`2^{-G/2}`$ fraction of the counted regions are exceptional. The proof also applies to a separate factorization of the actual negative losses with its own width in the binomial sum, keeping the joint bound to supply the profiles. The full-dimensional version allows unbounded lift fibers via [the support certificate](segment.md#model-and-scope-check).

## What the other tests decide

| Test | Conclusion and limitation |
|---|---|
| [Direct prices and the segment](segment.md) | Transfer to the full price holds. The historical comparison is for one fixed order. The same segment needs exponentially many independent signed corrections in one dictionary and a constant nonnegative correction in another. |
| [All feasible changes](corrections.md) | At $`O(D\log D)`$ width, feasible affine dimension is $`\Omega(D\log D)`$ near each pure mask, visible at the tight indices of one order row. Either selected corrections pay that rank or representatives of equal rows can vary by that much. |
| [Crossed payments](cross.md) | The lower rate (1) for **selected** rank survives arbitrary equal-row choices. The present argument forces actual individual support as well. |
| [Many independent regions](polygons.md) | Linear total cost on the one-pattern union and small selected offset corrections on its hull coexist with exponential joint cost on that hull for the same body. Counting profiles and offset directions alone cannot certify the joint cost. |
| [Two patterns](triples.md) | On all two-mask segments the price is cubic for individual-frequency readings. The existing quadratic controls use pair readings. Two patterns per packed block fit the counting scale using local means. |
| [Sparse pure payments](midpoints.md) and [their adverse test](antipodes.md) | A common midpoint optimum and sparse pure activity force many newly positive payments of independent rank. The same body and dictionary with dense pure payments admit a constant correction on the complementary segments. Even the same dense pure coefficients admit selections of both ranks. |

**Decision.** The scoped support and feasible-dimension tests give necessary charges across cells under full redesign. The examples invalidate replacing a required selection bound by the dimension of the feasible family, or importing a sparsity premise. They leave a particular issue for a stronger test. When a pure coefficient is absent throughout a region, a new payment can be created at a loss and switched off at a win. A useful next inequality would have to limit reuse of those same indices across different losing **word** columns even when the pure coefficients can be redistributed. Summing (1) over regions lacks such an inequality. The unrestricted sprint verdict remains open.

## Verification

[Support.lean](Support.lean) verifies identical vanishing at common positive weight support, the orientation of a strict correction, and the two-set count. With the six other Lean files this gives 50 checked declarations at Lean 4.19.0, trust zero and warnings as errors. Axiom reports contain only subsets of `propext`, `Classical.choice` and `Quot.sound`. The six Python files were replayed with exact arithmetic. The proofs of the geometric applications, asymptotics and complete factor assemblies are by hand. See the linked notes for individual coverage, prior comparisons, primary sources and the limits of the literature checks. This is author evidence, pending independent review.

Replay from the repository root with the adjacent Mathlib checkout.

```sh
set -e
p=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel
for file in "$p"/*.py; do python3 -B "$file"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in "../$p"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file"
  done
)
```
