# Checks of the private-label grid

[Argument](private-labels.md) at `abb900ed47f5547cba61e619585c1980a80d116f`. Structural control for the specified mixtures with the zero target winner.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/grid_checks.py"
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Grid.lean"
)
node graph/github_math.cjs "$`d/private-labels.md" "`$d/grid-checks.md"
```

[Integer and rational identities](grid_checks.py) test all $`2^{18}=262144`$ terminal lists for $`k=3`$, $`N=1`$. Exactly 1,536 have zero discrepancy. The check compares directly with matrix equality, including columns with unused weight slots and arbitrary membership bits at those slots. Matrix equality can hold outside the allowed row family, which is harmless for nonnegativity.

The word tests use four true rows, including shared labels, unequal weights and repeated occurrences of the same mask. They check the least private choice, digits and true moments, then for nine lists per row and every priced word check (5), (6) and all four corner products for each mismatched bit. The 7,200 entries include 290 with strictly negative provisional word loss. The tests clear all denominators. In their units the loss is multiplied by $N$. With $L$ as in the proof and $`S=\sum_j u_j`$ for its positive integer probe, the true row functions are normalized by $N$ and $`NS`$ respectively. On the unit-square corners $`|c_l|\le 4\cdot 2^L S^2`$. A nonzero discrepancy has magnitude at least one and the negative part of the provisional loss has magnitude at most $`k2^L`$. These bounds give one finite value of the terminal mass for each tested size, including the untested columns.

[Lean 4.19.0](Grid.lean) checks the square difference, the discrepancy ratio including a zero denominator, signed repair for any finite list and the nonnegative four-corner interpolation. All four printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The [mass identities](Profiles.lean) are unchanged. The classification of private labels, counting of alternatives, choice of separating evaluation, normalization and assembly of the complete factorization remain hand arguments. The numerical checks concern the displayed scalar formulas and do not enumerate a lifted polytope.

## Related guarantees

[GLUE's rank control](../om-glue/patterns.md) at `b101f2eb66f4d24f37125832e20c935264d517ac` covers the continuum under a bound on the rank of the label moments, at exponential dependence on the square of that bound. Private labels make the supported mask vectors linearly independent by their private coordinates. The moment rank here can therefore grow linearly. Conversely, the small-rank control permits masks with no private labels and all real weights. [DENSE's segment replacement](../om-dense/segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` uses the actual two-mask mismatch. Here one quadratic identity corrects aggregate counts against the second description, at the price of restricting denominators. The two-block pivot argument does not apply to just the grid.

[Profile comparisons](profile-checks.md) record the deformed-product input and academic coverage. [Binary comparisons](binary-checks.md) record the distinction from general slack and projection bounds. The new identity is direct finite polynomial algebra. The comparison is partial, including the program records on inconsistent columns and finite price sets. Priority and independent review remain open.
