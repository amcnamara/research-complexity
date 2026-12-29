# Concentrating errors on a canonical image

Use the [same measure and schedule](canonical.md#hypothesis-for-the-typical-case-implication). These are adverse sets of products. The counts do not assert that the errors of any particular clocked computation equal these sets.

## All names free, even at variable arity

At large input lengths fix a single promised canonical pair with constant zero readout and let $`X_0`$ be its normalized core. For instance keep a valid relation instance fixed and pad an identically zero circuit by successively ANDing with another constant. The explicit lengths increase. Use their corresponding larger dimensions, ignoring finitely many coincidences at the initial threshold. At other dimensions one can set the error set empty.

Now permit **any** valid loop background, even outside the ternary slice. Take the vector $`v(R)`$ of length $`D'=14k`$ of all truth slots after the first bit in each of the $2k$ rows, including padded zeros. The first bit is forced zero in every row. Any fixed vector is compatible with at most $`Z_k^{2k}`$ backgrounds, where

```math
Z_k=\sum_{j=0}^3(k)_j,\qquad
128Z_k/F_k=1+O(1/k).
```

Indeed once an arity and name tuple are chosen, the truth vector gives at most one record. A union of $M$ affine subspaces of codimension at least $r$ in this truth space therefore marks at most $`M Z_k^{2k}2^{14k-r}`$ backgrounds. Declare precisely the products at $`X_0`$ with such backgrounds bad. By [the two-sided promised count](../bit-uniform-padding/mass.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a`, their fraction is at most

```math
M\,2^{-\gamma m-H_m(n,0)-r+O(\log m)}. \qquad (1)
```

No background name or arity is tested beyond the product domain. On the [positive slice](blocks.md#a-family-with-free-truth-entries) substitute the 21 forced bits. Each subspace still gives at most one affine term, possibly empty. Other cores at this split have no errors by injectivity. Thus for polynomial $M$ even

```math
r=\left\lceil m^\epsilon+(\log_2 m)^2\right\rceil=o(k)
```

suffices for (1) to meet the budget for all sufficiently large selected dimensions.

## A necessary length for a common list

Any $`g=D'-r+1`$ vectors lie in an affine subspace of codimension at least $r$. Take the first vector plus the span of the differences from it. This also works with repetitions. Given a list of length $J$ at $`X_0`$, split $`\lceil J/2\rceil`$ selected entries into groups of at most $g$. If $`J\le2Mg`$, the $M$ available terms suffice to cover all those groups. Hence **no** such list gives a strict clean majority against all these sets. At $`J\le Mg`$ every entry can be marked bad. This applies even to a list tailored to this pair before the adverse set is chosen.

Consequently, for full affine terms with a fixed polynomial envelope, a universal list needs $`J=\Omega(Mk)`$. The [construction](list.md#quantitative-statement) gives $`O(M^2k^2)`$ for $w=1$. The [length comparison](cost.md) narrows the gap for small budgets and gives a separate bound with advice. In particular one should not read the transfer as providing a single polynomial length bound independent of the polynomial exponent of the number of terms.

A still simpler test marks the entire vector of every listed background separately, so even **exact truth prescriptions alone** defeat any predetermined polynomial list when the adversary may choose a sufficiently large polynomial term budget afterward. For the proposed field list one can also group by the first field element $x$. For fixed $x$ the remaining truth vector is a linear image of $y$, of dimension at most $t$. Just $q$ affine terms of high codimension suffice to contain all $`q^2`$ words. The guaranteed envelope is smaller. In the other direction the old test that every table is zero caught the entire [name-only list](../bit-uniform-padding/majority.md#stress-tests-and-quantifiers). Under the new list it occupies at most $`2^{-D}+\beta`$ by the affine estimate.

## One adverse family for all uniform printers

Without a term bound there is even a **single** truth-only family catching every fixed uniform polynomial printer eventually on the test lengths. Adapt the [earlier description count](../bit-uniform-padding/quantifiers.md#a-common-obstruction-over-every-smaller-dimension) at the same parent revision. At the chosen pair and split take the truth vectors of background outputs of descriptions shorter than $`l=\lceil\log_2(m+1)\rceil^2`$ within $`2^l`$ steps. Supply the whole input, core and dimensions. Count only complete items of a fixed format. There are fewer than $`2^{2l}`$ marked vectors. Apply (1) with rank $14k$ and this larger number of exact terms. The linear saving $14k$ dominates $`2l+m^\epsilon+O(\log m)`$. Every fixed polynomial-time printer of valid products eventually fits the description and time bounds, including any polynomial-time conversion to the background format. No name restriction is used to pick out the targets.

This shows the quantifier difference. For each fixed polynomial envelope and fixed predicate width there is a common uniform list. A universal guarantee for a single list against arbitrary polynomial envelopes fails even at one core. Dropping the bound entirely allows a common obstruction across printers. None of these examples rules out a different decision representation, or implies a class separation.
