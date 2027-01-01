# Both incident ranks survive signed errors in individual payments

**Author candidate under [faces](../../../../../../OBLIGATIONS.md).** For every prescribed edge and all sufficiently large $n$, the same $`2^{\Omega(D\log D)}`$ distinct incident facets force both ranks below. Here $`D=n(n+1)/2`$. After normalization the sum of the maximum absolute errors of the individual row payments on the whole table may be as large as $`1/(1024b^2n^2)`$. The following simpler radii suffice.

| Budget for positive inequalities | Allowed summed error | Rank on four corners | Rank after adding slice dependencies |
|---|---|---|---|
| $`b\le n^p`$, fixed $`p\gt2`$ | $`n^{-(2p+3)}`$ | $`\Omega_p(n/\log n)`$ | $`\Omega_p(D)`$ |
| $`b\le C_1D\log D`$, fixed $`C_1\gt0`$ | $`n^{-7}`$ | $`\Omega_{C_1}(n/\log n)`$ | $`\Omega_{C_1}(D\log D)`$ |

Keep one exact real $`R=C_n+Q`$ for all signed objectives and ties. The two lifts cost $`a+b`$ inequalities, with free equations, possibly unbounded fibers and full redesign. The displayed caps thus also suffice on the total. Fix the lifts and one table of positive preimages for **all displayed words paired with all negative vertices**, including nonwinners. Select facets after fixing the table. For every retained label, normalize the price to the specified display slack. Both conclusions hold for every such extension, every supporting certificate and every admissible choice of signed replacement readings, even restricting the ranks to the original positive multipliers.

The [proof](stability.md) at `3a74388eba53414eefa40bdd66c631dcf1c06dae` gives separate exceptional fractions for orders and subsets. Its tests act on the formal table. The first uses alternating four-corner differences. The second adds affine dependencies of the displayed moment words in one fixed negative slice. Both tests use the common empty prefix. In particular this stability assertion does not restrict the mixed test to second-part words alone.

The main issue is that both multiplier scales and off-winner deficits can be unbounded. Restoring the aggregate in one reading preserves the rank upper bound and costs at most a factor two in error. A dependence on few rows then carries a measurable share of the **original** nonnegative payment. Its rows vanish at a common tight word in a winning column and a column fixed by the support. This controls the transfer even when the second column loses. The six-order estimate propagates one payment to all nonprefixes. A subset of the original normalized row profiles distinguishes paid entries from tight ones at a fixed threshold. Recording that subset adds at most one bit per supported row to the two counts.

## Limits and checks

The [exact review](../cv-check-target/review.md) covers the earlier unperturbed ambient ranks. The [comparison and reproduction record](verification.md) at `7833bb6732cfa02b169755a1ef3c322e8fdc6ad8` separates that result, the earlier error models and the external rectangle bound from this argument. [Integer controls](controls.py) passed. [Lean replay](replay.py) checks [weighted support selection](Selection.lean) and [error estimates](Payment.lean). The geometric application, combinatorics and final counts remain hand arguments. Independent review of stability and priority are open.

On [winning translates alone](../../reports/2027-01-01-common-payment.md), both ranks at a given price can vanish for the supplied certificate choices at additional cost $`O(D\log D)`$ on a supplied pair. The full-table radius also gives no uniform amplitude after the [one-output mixture step](../../reports/2027-01-01-local-fibers.md). No bound here prevents the same rows from serving many facets. An improvement of the unrestricted $`\Omega(D\log D)`$ floor would need a further cost argument valid under redesign, for example a quantitative restriction on such reuse. This result neither excludes polynomial budgets nor asserts stability of nested dependencies.
