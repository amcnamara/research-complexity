# One set of columns for the prefix, parity and affine tests

Let $`D=n(n+1)/2`$. Consider the following union of tests in the original $D$ coordinates.

* Take every ordered-prefix center at every nontrivial split, as in [paired-slack](../paired-slack/prefix.md) at `b621d6fa7a62ce89ef536a48787dd8c8b16b14f1`.
* Take a fixed [gadget layout](parity.md) with all the simultaneous Göös–Jain–Watson menus.
* Take a fixed [binary block layout](box.md#binary-block-menus-with-a-large-local-lower-bound) with all the structured shifted menus there.
* Take a fixed [sign layout](noise.md#fixed-conflict-face) with **one** fixed mask in each slot, possibly empty. Take every low menu and every replacement of one low slot by a high slot with any damping in the stated interval.

For each conflict layout include its own exposure $u$ and **all** ambient prices $`Lu+\pi^\top w`$ with $`L\ge n^2+1`$ and $w$ from the indicated family. Include nonnegative multiples of all rows. The layouts can overlap. With the two cited local inputs below, there is one zonotope $Q$ of lift size $`O(D)`$ for which the exact support slacks of $`C_n+Q`$ on all these rows against **all** translated words admit common nonnegative rank $`O(D\log D)`$. The order is optimal even minimizing over negative terms. This is a bound on the restricted table. The support of an outer polytope realizing the table may differ elsewhere.

## Moving from the exposed face to ambient words

For each of the last three groups first work with its own negative term $`Q_i`$. Use the zonotope of [paired-slack, conflict](../paired-slack/conflict.md) at the same revision for the gadget group. Its projected-table bound is $`O(d)`$ for $d$ retained coordinates. Alternatively [the direct charge](parity.md#one-factorization-for-every-column) gives $d+1$ with an odd-parity flow and a box if one drops the zonotope requirement. For the last two groups use [the box calculation](box.md) with the reviewed linear comparison cited there, giving $`O(D\log D)`$ for each group. No lower bound from the preprint is needed for these upper controls. In each case $`Q_i`$ is embedded on the slots, so every point of it ties at $u$.

Use $`P=\pi F_{C_n}(u)`$. For an original word point $p$ put $`c=-u\cdot p`$ and $`X=\pi p`$. Hence $c$ is a nonnegative integer and $X$ is binary. The entries of $w$ have magnitude at most one. For $c=0$ the column projects to the stated test on $P$, and for $`c\ge1`$ the score is strictly negative. Thus $`h_{C_n}(Lu+\pi^\top w)=h_P(w)\ge0`$. For a column $`p+q_i`$ with $c=0$ use the projected factorization on $`X+\pi q_i`$. On the complementary group the target slack is exactly

```math
 h_P(w)+\left((n^2+1)c-\sum_j X_j\right)
   +(L-n^2-1)c+\sum_j(1-w_j)X_j .
```

Every term separates nonnegatively, at cost $d+3$. Add the ordinary slack of $`Q_i`$ on those columns by LP duality. These two groups depend only on the column, so zero extension and concatenation suffice. Include the primary row at cost one, with column value $c$. Positive multiples scale row factors and the zero row costs nothing. This proves the ambient bound uniformly in $L$.

## Putting the groups together

For the first group use the prefix zonotope and factorization in [paired-slack, prefix](../paired-slack/prefix.md), taken here as an author premise. Its negative cost is $2n$ for all splits together. Put $`Q=\sum_i Q_i`$. Choose a decomposition of each $q$ into the $`q_i`$ once. Fix one such word and decomposition for duplicate sums. At a row assigned to group $i$, use its factors on $`p+q_i`$ and add the ordinary support deficits of all $`Q_j`$ with $`j\ne i`$. Each ordinary slack needs its lift size only once, with row coefficients set to zero in its own group. Assign any overlap of rows once. All factors evaluate on this same column across every group. The exact scores follow by support additivity. Averaging fixed convex decompositions extends the result to every point of $`C_n+Q`$.

The same proof permits another negative addition at the cost of its lift size, or any bounded number of layouts per group. With growing lists the additional cost here is additive over the layouts. No common bound for arbitrary lists of masks is asserted.

One can impose the slack equations with a nonnegative variable per factor and a box enclosing the sum, as in [the direct argument](parity.md#one-factorization-for-every-column). A finite basis of the affine equations suffices even for continuum prices. This gives one bounded outer image $T$ with $`O(D\log D)`$ inequalities and the given column factors as fixed lifts. All these are existence statements over the reals, allowing arbitrary equations. No generation time, bit bound for arbitrary damping, gate count or depth guarantee follows.

This outer image also matches the **secondary support values** on each exposed face. For any polytope $B$ and fixed $`u,v`$,

```math
 h_{F_B(u)}(v)=\lim_{L\to\infty}\big(h_B(Lu+v)-Lh_B(u)\big).
```

Indeed, each of the finitely many vertices outside the winning face is excluded for sufficiently large $L$. Apply to $T$ and $`C_n+Q`$ with $`v=\pi^\top w`$. The other groups' summands need not tie at this $u$. Restricting the lift by a single equation keeps every original winning column, including its chosen factors. This does not exclude **extra** winners on the primary or secondary face.

For the lower bound take a balanced split with $m$ payloads and $n-m$ selectors. The winning words for each selector are its chain of prefixes, so they recover its order. On the set of all pairs $`(p,q)`$ the projection of the zero columns onto $p$ gives exactly the winning words, since a negative maximizer exists for every row. Duplicate sum columns can always be repeated. Hence there are at least $`(m!)^{n-m}`$ distinct zero sets for every $Q$. Width $r$ permits at most $`2^r`$, by fixing the subset of positive row coefficients. This yields $`\Omega(D\log D)`$ as in the prefix source. This last comparison uses all translates and need not follow for one prescribed translate per word.

The simultaneous prefix and gadget ceiling is already in the paired-slack result. The addition here concerns the two affine families, the unrestricted primary multiplier and their common column accounting. The [numerical mean lower bound](noise.md) is compatible with this example. Even at high numerical cost the tested rows fit one set of factors. The missing requirement for the full identity is equality of support at every price.
