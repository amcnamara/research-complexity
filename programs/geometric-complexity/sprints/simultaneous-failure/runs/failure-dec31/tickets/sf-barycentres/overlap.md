# How much of an earlier support must move again?

**Adverse test for [the common payload mixtures](payload.md) at `633747020939e4920af78b814bdc5daedac8d89d`.** Two conclusions distinguish keeping whole supports tight from allowing them to move. Neither uses a preferred lift. They apply to arbitrary physical preimages on a common parent, even when a later translation depends on the mixture column.

## An obstruction to repeating the charge

Use $`C_n`$, $Q$ and $`R=C_n+Q`$ with the [sprint assumptions](../../../../SPRINT.md). On a common exposed parent the positive and negative lifts have physical slacks $`s^+,s^-`$. For a minimizing price write $W$ for its target loss and $D$ for its negative loss. Optimal multipliers $`u,v`$ on these two parents satisfy
```math
      u^\top s^+(q+c)=W(c)+D(q),\qquad v^\top s^-(q)=D(q) .              \qquad (1)
```
Evaluation means any chosen preimage. All terms on the right are nonnegative. Keep the multipliers fixed over the whole parent. In a sequence of parents take later tests inside the earlier parents on which their identities are used.

A complementary table on a bank of original bits with reference bit $0$ has the same displayed changes as the mixtures in [the payload test](payload.md#columns-chosen-before-branching). Thus movement is confined to pure pairs inside this bank. The other bits and the preimages may be chosen freely subject to that identity. Write $`c_B`$ for the columns with relative bits $`x_i=\mathbf1_{i\in B}`$ for the nonreference indices $i$. The two constituent words have opposite orientations. For distinct nonreference indices $i,j$ the displayed pair at a column, up to a constant common to all columns, is
```math
             (x_i x_j+(1-x_i)(1-x_j))/2
                   =1/2-(x_i+x_j)/2+x_i x_j .
```
Pairs with the reference bit give $`(1-x_i)/2`$ up to constants. In particular the four-column contrast
```math
        c_{\{i,j\}}-c_{\{i\}}-c_{\{j\}}+c_\varnothing
```
is the unit direction of the displayed pair $`ij`$. These contrasts and the differences on singletons span **all** pair directions in the bank, including those involving the reference bit. Indeed after removing the nonreference pairs, the singleton differences each give $`-1/2`$ in their own pair with the reference. Complementing fixed bit conventions only changes signs of the unit directions.

Suppose an earlier price has strictly positive target loss at the empty column and zero loss at each singleton from a set $A$. Its linear part has a nonzero coefficient on every pair of $A$. Evaluating on the four-column contrast gives the empty loss plus the nonnegative double-hit loss. This needs no agreement on larger sets or on individual word orientations. It applies to any tilted price preserving the stated observations.

If every row in the positive support of $u$ is kept tight on all later translated columns, (1) makes $W$ zero at every corresponding target column, with **any** negative translations. Another complementary table can therefore use at most one bit of $A$ anywhere in its bank, even if a different bit now serves as reference. Otherwise its differences span a pair on which $W$ has a nonzero coefficient. For any sequence enforcing this tightness,
```math
                   \sum_h\binom{|A_h|}{2}\le\binom n2.                 \qquad (2)
```
This accounts for destroyed target directions. It gives no lower bound by summing uses of a physical row.

In particular one can take the obstructed prices of [the rank test, (5)](payload.md#choices-after-the-price) with $`|A|\ge k/256`$ for all sufficiently large $k=m-1$ at balanced parameters, polynomial $b$, and $`\log_2 N=o(k)`$. In that formula choose $d$ a small enough constant times $`k/\log_2 n`$ rounded down. There are at least $`2^{k/16}-1-2^{k/32}`$ obstructed prices for large $k$. Meanwhile
```math
              \sum_{j\le k/256}\binom kj
              \le 128^{k/256}(1+1/128)^k\lt 2^{k/20}.
```
Thus the linear-size tests with these active sets can occur only a bounded number of times along a sequence using full support tightness, even with adaptive reordering of the banks. For the exact square price there is another restriction. Its zero set on words imposes the linear relation $`\sum_{i\in A}z_i=(|A|-2)z_0`$ on the individual signs. If a new square has a positive loss somewhere and minimum zero, this relation is new on the affine hull of the surviving sign vectors. At most $n$ such proper restrictions can be made even if the reference and the selected original bits change each time. This latter argument needs the asserted square on the words.

## Partial retention forces distinct old rows to change

Return to the exact square tests (2) of [the payload proof](payload.md), all on one parent. The obstructed family above shatters a set $T$ of at least $`\lfloor k/256\rfloor`$ nonreference indices. Indeed a family shatters at least as many sets as it has members. Splitting at the last coordinate, take the union and intersection of the two trace families. Sets shattered by the union are shattered without that coordinate, and sets shattered by the intersection also give shattered sets including that coordinate. Induct from the empty universe and apply the binomial estimate above. This is the [Sauer–Shelah argument](https://doi.org/10.1016/0097-3165(72)90019-2).

For each obstructed price choose **any** fixed optimal multipliers on both lifts on this parent. Allow the later complementary table to use a new bank containing $s$ of the indices of $T$, including a possible new reference bit. All later columns stay on this parent. For each pair of those $s$ indices, select an obstructed price tracing exactly that pair on $T$. The selected prices read the unit directions of those pairs as twice the identity. Indeed the coefficient of $`ij`$ in $`(1-\sum_{i\in A}x_i)^2`$ after binary reduction is two if both indices belong to $A$, zero otherwise. The contrast calculation identifies it with the displayed coefficient. The unit directions are available as linear combinations of changes in the later table, even with a new reference.

Consequently at least $`\binom{s}{2}`$ distinct positions in the union of the earlier positive supports must change on that later table when it has one common translation. To see this, the matrix of selected target losses centered at the later empty column has rank at least $`\binom{s}{2}`$. By (1) it factors through the centered physical slacks on the earlier supports. A constant physical row contributes nothing. With **a different translation per column**, subtract the two identities in (1). The same number of distinct changing positions is required in the two earlier lists combined. In either case preimages are arbitrary but shared across the selected prices. A changing position with a positive multiplier really pays at one of these later columns by nonnegativity. The bound is on one set of positions regardless of how many prices use each position.

This last conclusion concerns simultaneous alternative prices on a common parent. They need never have been exposed one after another. In particular it does not show that the independent changes required by each price have disjoint supports. [REPLACE](../sf-erasures/payments.md) at `35df770979da42ef7da28e31433e280bace7e308` obtains restrictions on actual payments from differing control masks. Here the controlled directions are the complementary payload pairs, with a negative translation that can vary across a later table.

The argument survives ordinary padding at total cost at most $`a+2b`$, and applies afresh to any replacement using its own supports. It permits arbitrary choices realizing the stated output changes. A different encoding whose changes contain extra mixed coordinates can invalidate the four-column isolation. Permitting only some earlier support positions to remain tight also escapes (2). There is no refutation here of the full physical bridge or conclusion on the cubic decision. The geometric and combinatorial arguments are by hand. [Pairs.lean](Pairs.lean) verifies the local coefficient, sign and independence steps.
