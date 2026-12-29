# Reordering the columns and sharing across trials

Here are two simultaneous tests at the **end** of the scan. They apply to arbitrary different scan orders and can use the [same masks](matrix.md) that fail the [individual-term test](cover.md) in its specified order. They obstruct the method of making every required table reliable. They do not assert that every projected answer is wrong.

## Two budget conditions

On the exact layer $`M+\Delta`$, all orders end with $`w=M+\Delta`$. Consider the whole bank of choices at these last live states, fixed after seeing the matrix but before seeing the input. Permit any of the following operations without a cost in the lower test.

* Pick an arbitrary order in each trial. Use any maps and extra directions at the terminal cut as in [(4)–(6)](cover.md#pool-all-available-directions). Allow contraction of the fixed units and zero-bottom columns. One may also contract other common columns whose projection to $U$ is zero, using the stated dimension adjustment.
* Apply arbitrary labels to a solution, including after the order change or a fixed omission of coordinates. These may be **nonlinear**. Each label from a set of size at most $`2^q`$ contributes $q$ bits to the budget. A predeclared transformation of the coefficients before labeling gives just another function. On a true solution the auxiliary coefficients can all be taken zero. A label used at multiple lists with the same restriction to zero auxiliaries need only be included once. More generally, count enough joint bits to determine all label values on full solutions. This allows free deterministic postprocessing.
* Pick the best choices or combine labels after seeing the mask. There is no charge for this advice in the lower argument. The **functions in the menu** still precede the mask. A label allowed to depend on arbitrary extra readings of the mask without accounting for all resulting choices is a different hypothesis.

Let $Z$ be the dimension of the projection to $U$ of the sum of the terminal spaces (5), and $H$ the total label bits. The following conclusions hold together if

```math
                         Z\lt r,\qquad H\lt r.                    \qquad (9)
```

Each conclusion can also be used separately under its own inequality. For the same choices across all $`\Delta`$, sum the direction spaces and take joint labels over all these end states. If (9) holds for that larger menu, the same witness choices work through the entire band.

## No onto terminal choice

Take a nonzero functional on $U$ killing the projected sum, extended by zero. Use the basis of its kernel in the second part of [the example](matrix.md#three-parts-of-a-single-example). This functional kills every enabled column and the target. One fixed ordinary column in that part takes value one under it, since the entire part spans $U$. Its right side is missing under **every** choice by (4), even with cooperation under (5). In particular every augmented image fails to be onto, on both signs. The same holds under all allowed contractions. The missing column is disabled and may not itself be needed at the end. This test directly targets the second property in [the trial specification](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis). For an indispensable enabled operand the earlier scan argument is needed.

## No separation even on actual target solutions

Now fix all hyperplanes, the selected later indices and their positive pairs. For each $`y\in\mathbb F_2^r`$ there is a prescribed coefficient vector $`v(y)`$ on the full set of ordinary columns.

* Use the first-block choice encoded by $`Cy`$ and zero on other columns of that part.
* Use the two later terms per group, zero on the hyperplane bases and zero on all zero-bottom positions other than the units.
* Set the coefficients at the initial units uniquely to give $t$, with all other coefficients zero.

This vector is well defined **before** any second data word or rank extension has been chosen. It solves $`Bv(y)=t`$. There are $`2^r`$ such vectors. When $`H\lt r`$ there are two distinct choices $`y,z`$ whose vectors agree on the entire menu of labels. Use the [rank extension](matrix.md#three-parts-of-a-single-example) of this pair to finish specifying the enabled positions. Both vectors are now genuine target solutions on **one** valid positive, in every order. No predeclared label or combination of all labels separates them. They remain different on the first-block coefficients even after contracting the units and permanent zero-bottom positions.

For a linear label this also gives a common nonzero killed homogeneous vector $`v(y)+v(z)`$ supported in the mask. It belongs with zero auxiliary coefficients to the kernel of **every** projected system. This vector has zero coefficients on all later and optional columns. It is still supported on every corresponding negative control and still killed by the same labels. Thus on both signs every linear label fails the kernel condition of [the third trial property](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis). Every nonempty fiber in that system then has collisions. The two true vectors prove failure of nonlinear injectivity on the positive. No nonlinear implication on all translated fibers is needed.

The test does not charge the exponential number of requests the choices might encode. It charges the **total information of labels that must distinguish solutions**, even if the table can be shared by every map. Nor do we need a claim that the actual output is incorrect when two true solutions collide. A proof using just one representative per successful mask has a different burden from separating a complete fiber.

## Whole trials and the effect of sharing

Suppose the rank requirement on real prefixes is $`w-b`$ with $`b=O(R)`$, a trial has $`O(R)`$ lists of $`O(R)`$ directions and $`O(R)`$ labels of $`O(R)`$ bits each, with $`R\ge g`$. In the supplier the same labels are used for all lists. At one fixed layer the contribution to (6) is $`O(R^2)`$ per trial since $`m-w\le2g`$. As before one can discard any map with insufficient rank for that certification. The bit contribution is $`O(R^2)`$ even without linearity. Since $`r=\Theta(M)`$, a bank ensuring the three properties for at least one trial on each mask requires

```math
               \Omega(M/R^2)\quad\text{whole trials}.             \qquad (10)
```

This follows from either terminal test alone. If every list uses its own labels, use the actual combined bit count for the second test. The first test needs no restriction at all on labeling. In particular repeating the same directions or the same labels across many trials can leave the bank insufficient even with many more trials. Permitting a different family for every anchor does not help (10), which uses one anchor. With $`M^{1-\epsilon}`$ trials of these sizes at logarithmic $R$, (9) still holds after pooling over all $g$ layers, as does (7) for the specified scan. All three failures can therefore be realized on the same matrix, masks and hidden contraction through the interval.

**A control that escapes.** On the restricted masks of the construction, test each later pool for at least one of the $`b_{ji}`$ columns and AND the answers. Every positive has one in each pool and each negative is missing one such pool. This costs $`O(gd)`$ binary gates with zero NOTs and is correct also on the closures generated by those restricted signs. It need not distinguish any pair of solutions. One can even allow arbitrary masks on the first three parts at a fixed total there, with the additional optional zero-bottom positions providing the entire width and the initial units present. At the fixed total compute missing signs by thresholds omitting each position in the counted part. Signed span membership there after contraction then costs $`O(M^3)`$ positive gates using both rails. This last control requires that fixed total. Neither control solves the unrestricted middle promise.
