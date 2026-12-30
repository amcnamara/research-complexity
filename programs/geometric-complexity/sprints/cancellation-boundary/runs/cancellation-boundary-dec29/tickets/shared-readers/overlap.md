# What survives changing the decoder?

Fix the order of operations. Take the specified successive exposed faces of the target, the sum and the common addition. Apply the same linear map to both sides of each subtraction. Affine translations contribute known affine scores. The difference on every real price is then support of the resulting target image up to those terms. This remains true if restrictions, completions and maps are chosen **after** the addition, provided they are fixed for the input family. Once the tuple of targets is specified, [the direct sum](joint.md) even permits different representations for every value of the shared observation. A change to the targets themselves depending on the current price is outside this statement.

## Simultaneous tests

On the actual common input, retain any sublist passing the joint price substitution in [the direct sum](joint.md). All the following rules are sufficient.

* A single invertible change of the whole display preserves the test by inverse transpose, including arbitrary signed mixing. More generally any common map whose transpose lifts the test prices suffices, allowing prices constant on the relevant faces to be ignored. The dense construction only needs its marked prices. Additional completions may vary arbitrarily on the other coordinates if the tested images and all required ties persist.
* Suppose the resulting targets are exactly $`h_{C_n}(P_i w)`$ up to affine terms, with $`P_i`$ surjective. This includes projected copies with many completions that give the same monomial readings. A sublist works if the stacked map on it has full row rank. Take a linear right inverse. One may use different maps at different outputs. Check this rank **after** all changes. Individual changes invertible on their copies can still align the images.
* If the full stack has deficiency $`\delta=kD_n-\mathrm{rank}(P)`$, one may discard at most $`\delta`$ blocks to obtain such a sublist. While a dependence remains remove any block used in one dependence. The space of relations on the remaining blocks embeds in the old one with at least one fewer dimension. In particular a common projection losing $`\delta`$ dimensions on formerly independent copies still gives a bound for at least $`k-\delta`$ copies when this is positive. This last projection statement assumes the exact monomial targets above, with each individual copy retained.

These are existential linear tests. For rational data of polynomial description, a right inverse of a full row rank submatrix can be taken with polynomial bit length by minors. Clearing its denominators with one positive integer and dividing answers by that scale preserves unit accuracy for homogeneous targets after the affine corrections. A general dense right inverse takes up to the product of its dimensions in affine entries, in contrast to the sparse corrections in [the row construction](dense.md).

## Arbitrary overlaps with linear preparation

There is a stronger answer when the preparation has no maxima. It only requires individual offset tests. Let $V$ be one common test price space and use a fixed substitution matrix $J$ for all outputs. Assume for arbitrarily large boxes in $V$ that

```math
 g_i(w_{i,R}+Jv)=h_{C_n}(P_i v)+\lambda_{i,R}(v)
 \qquad(\|v\|_\infty\le R),
```

where $`\lambda_{i,R}`$ is affine, each $`P_i`$ is onto and only the offsets may differ between outputs in the input substitution. Let $P$ be the stack. In [the joint model](joint.md) take $`a=0`$. With $`t,j,b,d,B_1`$ as there, put $`\Delta=2048(n+1)t\lceil\log_2(8t)\rceil`$. Whenever $`j\ge1`$ and $`b+2\lt(3/2)^j`$,

```math
 h\ge\mathrm{rank}(P)-k(\Delta-1).
```

The same bound works on **every sublist** with its own rank and count. For polynomial budgets and fixed suffix depth the loss is $`O(k n\log n\log\log n)`$. The offset freedom here uses a common linear preparation. Merely knowing that a nonlinear preparation has finitely many slopes need not give the same slopes on different offset tests.

Indeed let $`H'`$ be the linear part of the common observation after $J$. It has rank at most $h$. Put $`L_i=P_i\ker H'`$. If $`\dim L_i\ge\Delta`$, apply the signed block lemma modulo $`L_i^\perp`$ and lift its inverse price probes through $`\ker H'\to L_i`$, exactly as in [the single constant observation step](joint.md#charge-the-projected-kernel). The exposing base in block $i$ lifts through the surjection $`P_i`$. Choose the radius large enough for these finitely many lifted probes before taking the actual offset. Thus that output alone contradicts the finite-box theorem. Consequently

```math
 \mathrm{rank}(P)\le\mathrm{rank}(H')+\dim P(\ker H')
 \le h+\sum_i\dim L_i\le h+k(\Delta-1).
```

The first inequality follows by adding the image of a complement of the kernel. [Overlap.lean](Overlap.lean) verifies the combined rank inequality over a field, with finite-dimensional domain. This extension uses the same candidate inputs as the joint theorem.

## A failure with full individual ranks

Take independent copies in one common space, writing their embeddings up to translation as $`B_i`$ from the monomial space. One common map can send every $`B_i x`$ to $x$, by defining it on the direct sum and extending. Each individual embedding survives injectively. All restricted supports now ask for the **same** scalar up to affine terms. Its observation rank is at most $`D_n`$ in the model granting arbitrary processing. This is only a factorization of the information required, with the scalar evaluation still outstanding. Separate invertible ambient maps can cause the same failure by sending the ordered columns of each copy to the same fixed frame and extending to bases. A single jointly invertible map cannot do this.

For a concrete tractable version, start with disjoint perfect matching segments on four rows each and take the face allowing one designated segment to vary, fixing the others at their first endpoints. Their direction vectors are independent. A single signed map sends them to one common unit direction or its negative, each restriction retaining dimension one. More generally use disjoint blocks of $r$ segments, one block free per output, and send each block's directions to signed coordinate vectors in the same $r$-space. This linear map can use one selected matching indicator per segment, with coefficient $`\pm1`$. After removing translations, all outputs on this changed dictionary use the same $r$ binary maxima via

```math
 \max(0,-u)=\max(0,u)-u .
```

Every orientation keeps both endpoints at zero. Before this change, all independent segment prices were available and could not be identified in this way. For any polytope addition, apply the common map to the aligned sum and the addition too. The scalar differences behave as stated. This realizes the collapse without a large primitive or an unpriced lookup table. The [matching tests](matching.md) give exact rank prices and a separate control with deep supplied terms.

## Replay

Lean 4.19 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports propext, Classical.choice and Quot.sound. This verifies the rank step only.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean"
)
```
