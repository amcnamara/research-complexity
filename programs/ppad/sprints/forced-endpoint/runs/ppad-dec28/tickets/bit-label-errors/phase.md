# The fraction depends on locality

There is no positive error fraction valid simultaneously for **all** fixed caps. For each integer $`t\ge1`$, on every sufficiently large graph of the [same unary family](errors.md#setup-and-the-stronger-tradeoff), a zero- and colour-preserving involution of locality at most $`2t+3`$ admits a deterministic ordered scan of width at most 32 with

```math
f_+=0,\qquad
f_-=2^{n-t}-3,\qquad
\frac{f_++f_-}{|F|}\ \longrightarrow\ 2^{-t-1}.
```

There is no extra promise on the scanned word. The omitted words are genuine nonzero endpoints. Holding $t$ fixed gives a positive limiting fraction, consistent with the [lower bound](rank.md). Increasing $t$ between families makes that fraction arbitrarily small. Letting $t$ grow **within** a family drops the fixed locality hypothesis.

## A one-sided test for the layer

The left layer $A$ has raw bit $`r_i\oplus u_i`$ on edge $`(i,j)`$, the right layer $B$ has raw bit $`r_i\oplus v_j`$, and $`r_i=[i=1]`$. Both have colour zero. Choose $t$ distinct right vertices, and at each choose two incident edges. Require the $`2t`$ left ends to be distinct and different from vertex one. This is possible for $`6t+3\le n`$. Ignore at most three right neighbours of vertex one. At each step take a remaining right vertex and two neighbours, then remove all right vertices incident to those two neighbours, at most six. Fix the choices by input index order.

Keep these $`2t`$ bits as controls. Use the right branch if all pairs agree, and the left branch if any pair disagrees. All right-layer words use the right branch. Exactly $`2^{n-t}`$ left-layer assignments use the right branch, by the $t$ independent pair equalities on disjoint raw labels. They include the source and both common words. This is deliberately an imperfect phase test. A separating phase on both whole layers is impossible.

## A single map and a single order

For each shore, group the edges by their vertex on that shore. Choose one pivot per group, preferring a control and breaking ties by index. Keep colour, all helpers and all controls. In the branch selected by the controls use the groups of that shore, keep their pivots, and replace every edge bit outside the controls and pivots by its XOR with its group's pivot. The controls and selected pivots stay unchanged, so repeating the operation is its own inverse on **all** words. It fixes zero. Each row uses at most the controls, its own bit and the two possible pivots. This accounts for the cap in both directions including when a bit is a pivot in just one branch.

Read the controls first in consecutive pairs. Then read all remaining bits in any order. Require blue and all helper bits zero. In the selected branch use the following test on noncontrol nonpivots.

* On the left require every transformed bit to be zero. Each group contains at most one control, necessarily its pivot if present. These are exactly the row equalities.
* On the right require the transformed bit at $`(i,j)`$ to be $`r_i\oplus r_{i'}`$ where $`(i',j)`$ is the pivot. The only extra comparisons between retained controls are the control pairs themselves. They already agree, with both offsets zero. This is exactly the column test.

Reject the two known images of the common words. No source check is needed here. Zero goes right and fails the right test since the source is left-only. For a state count, keep the first bit of the current control pair, a running disagreement flag, a flag for the validity checks and two running equalities to the common images. The scan position determines the current group, the expected values in each branch and when to update the pair flag. Five Boolean registers suffice. All branch choices are made in the same fixed order.

A left-branch word passing the left test cannot be in the right layer. A right-branch word passing the right test is a right answer unless common. Consequently there are no false positives anywhere in the enlarged cube. The false negatives are precisely the $`2^{n-t}`$ left words sent right except for the three exclusions. Unused helpers, if included, are checked explicitly and cannot contribute further errors.

## Saving one input by choosing the order

An alternative implementation uses cap $`2t+2`$ in **both** directions and width at most 128. In the left branch use identity. In the right branch keep the same column transformation as above. Now each noncontrol bit uses at most its own input, the one possible column pivot and the controls. Since the controls never change and the column pivot is unchanged whenever used, this again defines a zero- and colour-preserving involution.

Choose a row order with the two distinct rows of each selected pair consecutive. The pairs use disjoint rows. Read all edges of each row together. The control bits in this order still come in pairs, possibly separated by other bits. Keep the two possible validity tests in parallel until the last bit.

* Maintain a first-control value and a running flag for agreement of the pairs.
* For the left test, store each row's first bit and compare the rest to it, accumulating a validity flag. When there is a control disagreement, the word was unchanged, so this is exactly the left test.
* For the right test, check the same nonpivot translated pins as before in a second validity flag. When the pairs all agree, these are the correct checks. Fold the blue and helper conditions into both validity flags.
* Keep the two equality flags for the common templates. Both templates use the right branch.

These seven Boolean registers suffice. At the end require the selected validity test and exclusion of the two common words. This rejects the source for the same reason as before. The two versions miss the very same set of original answers. At $`t=1`$ this gives an involution of cap four and limiting error $`1/4`$.

## Print and scope

No padding is required. With $`d=m+h`$, $`p=\lceil\log_2(d+1)\rceil`$ and $`c=2t+3`$ or $`2t+2`$, charge $`2d(cp+2^c)`$ for the two permutation tables and $`2d(c^2p+2^{c^2})`$ for the pair obtained by clearing helpers and conjugating the unary proposals. These upper bounds omit logarithmic headers. At fixed $t$ this is $`O_t(d\log d)`$ including a printed order and constant-width scan. Greedy choices, the two templates and the truth tables are computable in polynomial time by enumeration on the named inputs. The underlying graph and all its components are transported exactly. Error is solely in the membership scan.

For a control outside the fixed-cap setting, $`t=\lfloor\sqrt{\log_2 m}\rfloor`$ makes the relative error tend to zero while the stated print and construction time remain polynomial. Indeed $`c^2=O(\log m)`$. This shows why polynomial print alone cannot replace bounded locality.

For a common cap $`c\ge4`$ the lower bound on the limiting fraction is $`2^{-2c^2}`$ and this construction gives $`2^{-1-\lfloor(c-2)/2\rfloor}`$ as an upper bound. The optimal dependence between these estimates is open. Neither bound concerns the difficulty of returning the promised colour, which is constant throughout.
