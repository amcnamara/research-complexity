# Verification on row tables

[SpanTransfer.lean](SpanTransfer.lean) proves `SpanSource.orbit_transfer`, the fixed outside word inequality [(1)](affine.md#the-bound) from the following finite inputs.

* A field $F$ of characteristic two and cardinality $`2^n`$, a set $U$ of $`2^d`$ elements, a nontrivial additive sign on $F$, and $`t\gt0`$.
* An arbitrary catalogue of row tables with at most $`2^H`$ elements and $`H\lt nB(d,t)`$.
* A finite schedule type with nonnegative real weights summing to one. Every schedule has a list of equations on the full table. Each prescribes the sign of a field dot product. Inconsistent equations give the empty event. The number of equations has no upper bound.
* Acceptance probability at least $`\alpha`$ on each $`a(1+L_v^{2^t-1})`$ for the frames in the statement and all $`a\in F`$.

An address in the theorem is a set of the positions of its one bits. Each table returns a field element for every address. The conclusion is an actual table outside the input catalogue with acceptance probability at least

```math
\alpha-\frac{4(2^t-1)}{2^d}-\frac{2^H}{2^{nB(d,t)}} .
```

There is no remaining polynomial independence or grid density assumption. In particular, using the assumption that there are few tables only in the donor orbit would not justify substituting the full catalogue.

## Proof dependencies

1. [Grid](Grid.lean), [Flats](Flats.lean) and [Mixtures](Mixtures.lean) give the general transfer [described here](affine.md#checked-transfer). The only polynomial root result imported is mathlib's [`schwartz_zippel_totalDegree`](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Algebra/MvPolynomial/SchwartzZippel.lean#L183-L200) for a finite grid.
2. [Digits](Digits.lean) assigns every choice of one variable per factor a distinct vector of exponents. The separate empty choice contributes one constant monomial. All support sets through $t$ occur. This checks the degree bound and linear independence.
3. [Rows](Rows.lean) proves injectivity of evaluation by induction over support size. It identifies the sampled coefficient tuple with the stated power table on every address by distributing the product of Frobenius powers.
4. [Frames](Frames.lean) chooses coordinates from last to first, avoiding the subset sums of previously chosen entries. It proves the frame set lies in the grid and has at least one quarter of its size.
5. [SpanTransfer](SpanTransfer.lean) counts the support sets by size and pulls every ambient equation back to the tuple space. It bounds the preimage of the **entire** catalogue by injectivity, applies the transfer and returns to the row representation.

## Interpretation and replay

Here $U$ is the given binary subspace. Avoiding prior subset sums is exactly linear independence over the binary field, so a full frame in $U$ is one of the required ordered bases. Choosing the field sign from one nonzero lane and applying the [duality calculation](affine.md#one-distribution-of-positive-inputs) represents every binary parity. Every affine flat is an intersection of such equations by extending a basis of its direction space. Merging identical events gives the finite law. These identifications, the [gate count and dimension substitutions](span.md), the sharpness example and the consequences for branching are hand arguments. There is no assumption that real tape schedules necessarily have affine acceptance sets.

Use Lean 4.19.0 with built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Put the built libraries and a fresh scratch directory on `LEAN_PATH`. Copy these seven Lean sources to that directory, then run there

```sh
set -e
for f in Grid Flats Mixtures Digits Rows Frames SpanTransfer
do
    lean -j2 -t0 -DwarningAsError=true -o "$f.olean" "$f.lean"
done
```

On a clean replay the seven modules compiled with warnings fatal. The scratch copies matched the evidence byte for byte. All 17 axiom reports listed only `propext`, `Classical.choice` and `Quot.sound`. This is local verification. Independent review remains open.
