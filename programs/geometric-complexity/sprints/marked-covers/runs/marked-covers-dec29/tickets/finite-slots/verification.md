# Finite certificates and remaining premises

[SlotTest.lean](SlotTest.lean) is a second computation of the numerical evidence for [the two Smith forms](period.md#certificate-for-all-integer-parameters) and [the exterior obstruction](exterior.md#the-missing-binary-factor-is-necessary). It uses the Lean 4.19.0 kernel and `Std`. Run from the checkout root.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/finite-slots
(cd lean && ~/.elan/bin/lean "../$d/SlotTest.lean")
```

## What the kernel reduces

The four literal tables in the file are the integer constant and difference coefficients from the Python walk, one pair per sign. They are targets for independent checks, not premises about the topology.

1. `negative_zero`, `negative_one`, `positive_zero` and `positive_one` walk signed words of $40$ and $98$ crossings. They compute the bottom ordering, writhe, longitude and relator permutations and all $20$ rows of eleven edge weights at $k=0,1$. They compare with the tables for $`A_0+kD`$ before row deletion. The word implementation adapts [the earlier binary walk](../ring-period/TwistTest.lean) at `9b8e796d04fff4a70aee806d6f8d74b2f134db36`.
2. `row_lattice` checks the matrix sizes, nine signed sums and the last entry of the first row for the constant and linear tables. Each sum ends with a different omitted row with coefficient one and uses only retained rows otherwise. `minus_det` and `plus_det` check the $24$ signed determinant samples. The square submatrix always uses the same ordered row list. `constants` checks the three gcd computations.
3. `kernel_columns` verifies two relations among columns modulo two in both families and two modulo three in the negative family, on both coefficients. In each pair the last two coordinates form the identity, forcing the rank at most nine. `small_minors` checks the indicated ten-row minors modulo four and nine and also the minor deleting row one and column eight. The latter is one modulo five in the negative family and two modulo three in the positive family. These checks over complete residue systems suffice with the gcd bound to give the exact tenth divisors. The Python rank test supplies another method.
4. `circle_row` computes the entering product permutation on the negative prefix and the vector on its length-two lift through sheet one. `detects` checks the determinant on replacing row three at the four arguments modulo four.

The four walk declarations, `circle_row` and `constants` print `propext` only. The other six declarations print no axioms. No native evaluation axiom is used.

## Reading the arithmetic

The walk packs each signed coefficient modulo $`H=2^{192}`$ in a base $`B=2^{193}`$ digit, with the first column least significant. A five-sheet record has five lanes, each containing a three-bit destination and eleven such digits, $2126$ bits per lane. Addition of two residues fits before masking. For inversion, subtract the vector from the vector with all digits $H$, then mask. No borrow crosses a digit. Path composition uses the destination of the first factor as the starting sheet of the second. The strand names start at zero, with even names traveling down. The computed bottom order gives successive downward and upward pairs at zero-based positions $(2,3),(4,5),(0,1)$. This accounts for the raw path ordering in `walk`.

Here the modular check determines the exact signed entries. After $j$ letters an arc word has length at most $3^j$ by conjugation. Each crossing contributes at most one such word to the raw path. At $`N\le98`$ even the surgery relator has length at most $`1+15(N+N3^N)\lt 2^{191}`$, and each cap product has length at most $`2\cdot3^N`$. Every lifted coefficient is bounded in magnitude by the corresponding length. The displayed tables evaluated at zero and one have magnitude at most $3150$. Thus the compared values lie strictly between $-H/2$ and $H/2$.

`elim` is fraction-free elimination. At each step it puts the first nonzero pivot in front by a single row exchange if needed, negating the result for that exchange. For pivot $p$ and preceding pivot $q$ (initially one), it replaces the remaining entries by $`(p a_{ij}-a_{i1}a_{1j})/q`$. These are the next bordered minors by the two-by-two determinant identity, so division is exact. A zero first column has zero determinant. The remaining scalar at size one includes the accumulated elimination factors. Row exchanges here are only on the still unused rows.

## Coverage

This formal work checks the specified arithmetic algorithms on the finite data. The interpretation of arc transport and filling, the packing bound, the determinant algorithm's general justification, interpolation, Smith theory and the arguments for all moduli are mathematical proofs outside the Lean statements. The [Python replay](certify.py) additionally compares full signed-letter and compressed walks at a negative parameter and tests direct Smith reductions. Neither implementation constitutes independent research review.
