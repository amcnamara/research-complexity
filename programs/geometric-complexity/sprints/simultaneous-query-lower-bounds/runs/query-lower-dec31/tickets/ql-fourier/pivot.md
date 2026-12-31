# Changing one column can remove exactly one survivor at every step

For any two lists of common length differing in only $r$ columns, the absolute difference of their surviving dimensions is at most $r$. Indeed, take the span of the unchanged columns. Adding $r$ columns increases the dimension of its intersection with the singleton space by at most $r$, by passing to the quotient by that span. This upper bound even allows dependent lists.

The bound is attained **simultaneously for every subset of a set of $`d=u^2`$ designated columns** in the [sparse reduction](normal.md). Start with its full list. Each designated column has an arbitrarily close replacement. For any $r$ of these replacements we get exactly $`d-r`$ survivors. Every column stays independent of the rest. All support patterns, all singleton coefficients and all the [individual conditional moments (18)](jump.md#stronger-control-at-fixed-conditional-second-moments) are unchanged. Columns outside the selection stay pointwise identical. In particular all costs and the bounds (13) are the same, though the full sign target is recovered only at zero replacements.

## Exact formula for any selection

Take the central columns in [the rotation](jump.md#rotating-the-discrepancy-terms). For any subset $I$ of indices use (19) at a common small nonzero parameter on $I$ only. Let $A$ be the central column map, $`K=\ker ((I_{\rm op}-P_1)A)`$ its common kernel and $`\pi_I`$ restriction of coefficients to $I$. Here $`I_{\rm op}`$ denotes the identity operator. The new common kernel is exactly

```math
               K_I=K\cap\ker\pi_I,\qquad
               \Delta_I=d-\mathrm{rank}(\pi_I|_K).                 \qquad (20)
```

Indeed, a vector linear function in the new span is affine in the extra signs on each chart row. For each replaced column, the coefficient at its own additional tag must vanish on every row, in every output. This coefficient is the column multiplier times $`Mb'`$ times the column's discrepancy. That discrepancy is nonzero somewhere. Otherwise the original split column would be a linear function supported on less than half the cube and hence zero, contradicting independence. Thus all multipliers on $I$ are zero. The other terms are the old columns, giving one inclusion. The reverse inclusion follows since a coefficient vector vanishing on $I$ sees no change. Projection onto rowwise affine functions still gives the original independent untagged list. Consequently there are no column dependencies to subtract on either side of (20).

Choose $d$ independent rows in a matrix whose columns are a basis of $K$. The associated coordinate restrictions give an isomorphism to $`\mathbb R^d`$, so every subset of $r$ of those rows has rank $r$ on $K$. This proves sharpness. It also describes the change after replacing a column redundant for singleton recovery, where (20) may give no loss at all.

## Uniformity of the control

The argument for (18) and preservation of entries that vanish applies separately to each column. To see that (13) persists for partial rotations, consider one translation and slot in a scalar combination as in [the proof for all columns](jump.md#every-translated-scalar-survivor-disappears). The old tag coefficient gives the sum of discrepancies times $M$, weighted by $c$ on the replaced columns and one on the rest. Add $`\lambda`$ times the sum of the additional tag coefficients for the replaced columns in that slot. The result is precisely the unweighted sum times $M$, because $`c+\lambda b'=1`$. Hence the same inverse estimate works with at most a factor $`1+L`$ in the bound on the unweighted discrepancies. This factor is independent of $M$. Increase $M$ once for all subsets. The same compactness proof and finite estimate then apply. The stronger conclusion about **all translated scalar** survivors vanishing in the other proof required rotating all columns. Formula (20) concerns the common kernel on the actual vector list.

A simultaneous invertible recombination of each list preserves the surviving dimensions. The description in terms of a specific number of columns changed and their supports applies in the exhibited basis. Changing basis can spread one modification across many columns.

## Checks

[Drop.lean](Drop.lean) proves the finite rank bound for kernels of two residual maps coinciding on $`\ker\pi_I`$, and equality given detection of the selected coordinates and surjectivity on the central kernel. The choice of pivot rows and detection by (19) above are hand arguments.

In [rotation_check.py](rotation_check.py) the two output component tables at $S$ and at $`S\mathbin{\triangle}\{1\}`$ have been mixed by the same invertible two-by-two matrix for each slot. The pivot rows for slot zero take both columns at the empty set and at each singleton. These four chart locations determine an affine function, as do their translates. For each other slot take both columns at the empty set, which determines the constant tables. The test checks the nested selections of sizes zero through 22 by exact rank, compares all column values off each selection and checks the unchanged moments and supports. It does not enumerate all subsets or translated choices.
