# Verification and scale tests

[Sharper dimension estimate](orientation.md) · [Transfer](transfer.md) · [Selection](selection.md) · [Existence](existence.md) · [Edge extension](edges.md) · [Selector](selector.md) · [Mixtures](mixtures.md) · [Selector obstruction](limits.md)

## Formal coverage

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The seventeen printed declarations across the five files report only `propext`, `Classical.choice` and `Quot.sound`.

* [Grouped.lean](Grouped.lean) checks the entire padding and indexing step given the factorizations for the groups.
* [Moments.lean](Moments.lean) checks the square moment with centered orthogonal features, used for the unordered sign products. It checks clipping given ordered eigenvalue comparison, selection of the sign word given the moment bounds, and selection of the joint event given the three sampling estimates.
* [Recovery.lean](Recovery.lean) checks the lower Gram bound from its diagonal and off-diagonal estimates, the incident and nonincident split of the pair errors, and a second proof of the final price bound. In the notation of the selection proof take $`y=Vd/\sqrt s`$, $`u=Cf`$ and the formal error $`e=(-2Vd+4Uf)/\sqrt s`$. Taking inner products with $y$ gives the premise $`2\|y\|^2=4d^\top u-y^\top e`$. The Gram estimate yields $`\|d\|^2\le2\|y\|^2`$. Twice the normal equation and the squares of $`d-4u`$ and $`y+e`$ give $`\|d\|^2\le32\|u\|^2+2\|e\|^2`$. With $`256m\|u\|^2\le1`$ and $`16m\|e\|^2\le1`$ this gives $`4m\|d\|^2\le1`$. Cauchy–Schwarz gives the unit bound.
* [Centered.lean](Centered.lean) checks recentring the tightened linear inequalities by a common positive scale, summing them for copies whose total scale is unchanged, the scalar balance step in (16) and the XOR product identity.
* [Orientation.lean](Orientation.lean) checks the selection of one column from the three trace estimates, the scalar barrier update given the Schur complement and trace formulas, selection of a common orientation with (26) given the summed moment bound, and both residual bounds from (27). The matrix and sign-moment premises in these steps are proved by hand in [the sharper estimate](orientation.md).

The input signs' cancellation, matrix identities, spectral estimates, band and sampling probabilities, geometric construction, LP statements, rank theorem, determinant, avoidance and asymptotic arguments rely on hand proofs or the named external theorem. The complete equivalence in the selector test, the padding operation, the mixture constructions and the adverse family with random subsets are also hand arguments. The checks do not constitute an independent review.

## A direction invisible to the measurements

An exact test distinguishes the small error conclusion from injectivity. Use three primary bits and three bits storing their products on a face of $`C_{10}`$. The other four are zero. Use all positive signs at the base. Index the six bits by $`1,2,3,12,13,23`$ where a string denotes the corresponding nonempty set. Write $`X_I`$ for the monomial on $I$ and $`y_{I,J}`$ for a signed edge between two stored positions. Set

```math
 T=8192,\qquad
 a=\frac{T^2-1}{T^2+1},\qquad b=\frac{2T}{T^2+1},\qquad c=\frac{2b}{a+b}.
```

Here $a,b$ are rotation coefficients only. Take six orthonormal readings $`y_{0,I}`$, replacing two of them by

```math
 a y_{0,1}+b y_{1,23},\qquad a y_{0,23}+b y_{12,23}.
```

Take a direction $v$ of the face with changes $`\Delta X_{123}=1`$, $`\Delta X_{23}=c`$, $`\Delta X_1=c(1-c/2)`$ and zero on all other primary monomials including the constant. These are possible by Boolean inclusion-exclusion. A stored product changes by the value at the union of its two sets. Both tilted readings vanish on $v$, since $`(a+b)c=2b`$ and $`(a+b)c(1-c/2)=2b-bc`$. The other four also vanish.

With addition $`[-T,T]v`$ the face exposure retains that entire segment. The singleton row on the first bit gains $`c(1-c/2)`$ per unit step and the row on the second and third bits gains $`-2c`$. Every common translation therefore has a raw gap above one on at least one of them. After the pair bounds are tightened, motion from the chosen point has magnitude at most one in units of $v$, since the product of positions $1$ and $23$ reads $`X_{123}`$. The largest absolute row change per step is $`2c=65536/67125247\lt0.001`$. This shows why tiny measurement error need not give a small **raw** gap. It does not assert failure of the best tightening without the added bounds.

This is a small test of the local estimates with $`s=3/4`$ and $K$ the identity. It satisfies the required final Gram and pair inequalities directly. It is far below the sufficient dimension in (8).

## Finite replay

[checks.py](checks.py) uses integers and rational arithmetic. All of the following passed.

| Check | Scope |
|---|---|
| Moving cube | 19,956 singleton gaps on the half grid up to six labels and 4,692 scores after pinning |
| Moments | All 128 words for six dense measurements on seven labels from a Householder reflection. All 430 triples across the tested bands, with exact multiplicities for two and three labels. Separate clipping arithmetic for a star on 400 spokes |
| Invisible direction | All 1,024 words of the penalty test, eight winners, all 56 scores, exact inclusion-exclusion weights, Gram and pair errors and signed motion |
| Determinant | 21,106 of 32,768 uniform signed assignments keep a two-column minor. On the conditional fair-bit cubes the minimum is 8 out of 32, above the guaranteed 2. The uniform count does not model the biased block law |
| Frustum | All 510 binary edge directions in dimensions two through nine |

[stress.py](stress.py) checks the later arguments with rational arithmetic. All of the following passed.

| Check | Scope |
|---|---|
| [Complement mixtures](mixtures.md) | All 126 logical columns across two through seven physical bits, with the singles and all XOR products |
| Outside compensation | Four logical columns on six physical bits, with one scale proportional to the sum of all 15 pair coordinates. Keep that sum fixed at once using the last pair, then check the conditional section and all 12 scores at $`\epsilon=1/32`$ |
| [Recentring](selector.md) and [padding](padding.md) | 486 scalar tests with affine offsets, including constant and negative rows |
| [Selector obstruction](limits.md) | 1,024 signed evaluations of the contrast on a measured four-cycle, and opposite slopes on the two diagonals. This small example has a dependence directly. It does not meet the sufficient large-label condition |
| Coupled intervals | 486 tests at individual retained columns for three scales down to $`1/137`$, checking the resulting support gains at both ends |
| Random subsets | The finite union estimate in Section 3 of the obstruction is below $`2^{-100}`$ for $`n=512,k=409`$, checked just for this value of $k$ |

## Checking the change of orientation

The last test in [stress.py](stress.py) uses the same six stored positions as the invisible-direction example above. Replace the reading on the first anchor edge by $`a y_{0,1}+b\sum_{i\lt j} y_{ij}`$ over all 15 internal pairs, with $`t=2^{22}`$, $`a=(t^2-15)/(t^2+15)`$, $`b=2t/(t^2+15)`$. The other five readings stay fixed. Thus $`a^2+15b^2=1`$. Each row of $C$ in (25) is constant across the pairs. Factoring out this row weight, the squared peak over the eight words falls from 225 for the all-positive orientation to 9 for the best orientation.

Across all 64 orientations the test checks the signed edge changes for a direction moving the triple moment by one and the first bit by the unique amount hiding that change from the tilted measurement. It checks (26) up to the entire measured range and bounds the induced first-bit change by $`1/8`$. If the measured combination of internal changes vanishes the bit does not move. These are 512 word evaluations and local checks of the measurement estimates. The example uses the required Gram and pair estimates directly, far below the sufficient dimension of (22).

From the repository root, with the pinned local toolchain and mathlib build available, run

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract
python3 -B "$d/checks.py"
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Grouped Moments Recovery Centered Orientation; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
```
