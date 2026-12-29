# Exactly how much winding can adaptive samples leave?

A seam word has colours $`c_0,\ldots,c_H`$ in $`\{0,1,2\}`$, with both ends fixed to two. Read it upwards. For each step take the unique increment in $`\{-1,0,1\}`$ congruent to the new colour minus the old one modulo three. Sum these increments starting from height zero to obtain the lift $z$. Write $`D=-z(H)/3`$. The sign accounts for traversing the right half's left edge downwards.

Suppose $H$ is a multiple of three. A deterministic reader may request $r$ labels, one at a time, choosing locations using previous answers. We can pad with new interior requests up to the budget, ignoring repetitions and the known endpoints. Set $`U=\max(0,H-1-r)`$. Score a transcript by the difference between the largest and smallest possible $D$ if it permits both zero and one, and by zero otherwise.

**Exact game value.** The least possible worst score on all words is

```math
C(U)=\left\lceil\frac{2U}{3}\right\rceil.
```

Moreover the replies below can preserve a centred interval of that width, rounded towards the positive side. For the geometric use we give a variant controlling the height inside the seam as well. All choices come before the polynomial at the leaf. This is an information bound on the word alone. Realizing the leaf by labelled triangles needs a further construction.

## Gap arithmetic

For an interval between consecutive observed sites let $s$ be its number of steps and $c$ its colour difference modulo three. Define two costs using the least nonnegative residues

```math
p=(s+c)\bmod 3,\qquad q=(s-c)\bmod 3.
```

Its possible increment sums are **all** values from $`-s+p`$ to $`s-q`$ in steps of three. To obtain any listed value, take that many steps in absolute value with the desired sign, filling the rest with zero steps. The width in units of winding is

```math
w=\frac{2s-p-q}{3}\le \lfloor 2s/3\rfloor=C(s-1).
```

Call the gap maximal when $`p+q\le2`$, exactly the equality condition. For a length divisible by three its ends must coincide. For residue one they may be arbitrary. For residue two they must differ. Summing gap ranges gives every integer in $`[-B,A]`$, where

```math
A=\frac{H-\sum p}{3},\qquad B=\frac{H-\sum q}{3}.
```

For the upper bound read the first $r$ interior positions in order, stopping when all are known. Only the last gap can contribute width, and it has $`U+1`$ steps.

## A reply to every split

Start with a maximal gap. When the next request splits such a gap, maintain maximality on both pieces. The sum of either cost can increase only by zero or three. A loss means the width decreases by one. Both directions of a loss are available whenever it occurs.

| Child length residues, either order | Reply | Effect |
|---|---|---|
| One is zero | Copy the endpoint across that piece. | Neither cost changes in total. |
| Two and two | Choose a colour different from both outer endpoints. | Neither cost changes in total. |
| One and two | Outer endpoints agree. Choose either different colour. | Add three to the chosen cost, leaving the other alone. |
| One and one | Outer endpoints differ. Either copy one or choose the third colour. | Add three to the chosen cost, leaving the other alone. |

To see the last two rows, the cost totals $`p+q`$ of maximal gaps in length residues zero, one and two are respectively zero, two and one. The two child totals together exceed the parent total by three in just those rows. In the one-and-two row the two nontrivial choices exchange the costs. In the one-and-one row the parent has costs one and zero in some order. Copying gives one and three, while the third colour gives four and zero, in that order. In either row the cost which increases is **positive on both children**, as no child can hold three units. [Gaps.lean](Gaps.lean) verifies every residue and both choices of charged cost in `reply`.

At a loss decrease the larger of $A,B$, decreasing $B$ at a tie. Starting with $`A=B=H/3`$ keeps $`B\le A\le B+1`$. At the end,

```math
A+B=\sum w=\sum C(s-1)\ge C\left(\sum(s-1)\right)=C(U).
```

So the surviving interval contains every integer from $`-\lfloor C(U)/2\rfloor`$ through $`\lceil C(U)/2\rceil`$. When $`U=0`$ no ambiguity is required. Padding a short strategy merely restricts its possible words. This proves the game value.

## Keeping room on both sides of the seam

Take $`H=9L`$ with $L$ divisible by eight, $`W=H/2`$, and $`L\ge128n`$ for $`n\ge1`$. We only need the centred interval of width $`b\le\min(2n-1,C(U))`$. We can keep it while arranging a separate completing word for each target integer $D$ with

```math
\max_y|z(y)|\le W-L/8+3n. \qquad (1)
```

For the first $L$ losses, group each loss by whether the requested **height** is at most $W$ or greater. Alternate the charged cost separately in each group. After that use the balancing rule above. During the first $`L+1`$ losses both capacities are at least $`3L-(L+1)\ge n`$. After $L$ losses the two totals of losses of each type differ by at most two. Two more losses suffice to return to exact balance, since $L$ is even. Thus all required targets remain available. The reader need not know which rule is used.

**At least $L$ losses.** In one group at least $`L/2`$ of the first $L$ losses occur. Each of the two costs is charged there at least $`L/4`$ times. At each split distribute the existing units of each cost among the children using their updated capacities. For the cost that grows by three, reserve at least one **new** unit in each child. This is possible because both have positive capacity and their combined capacity increased by three. The old units can stay within their parent interval forever. In particular each charge in the chosen group leaves a distinct unit in an interval wholly within that half of the height range. Use the child below the query in the lower group and the one above in the upper group. This reasoning does not need the midpoint to have been queried.

In every completion the sums of one plus the step and one minus the step on a final gap are at least $p$ and $q$ respectively. Hence on that half of the height range both sums are at least $`L/4`$, so the absolute increment there is at most $`W-L/4`$. Since $`|z(H)|\le3n`$, this gives $`|z(W)|\le W-L/4+3n`$. At an intermediate point of either half use the smaller of the bounds from its two ends, adding the distance from the respective end. This is at most their average, giving (1).

**Fewer than $L$ losses.** Let their number be $P$. First give each gap its shortest signed increment sum. The sum of their absolute values is at most $`3P`$ because each nonzero shortest value costs at least one unit and $`\sum(p+q)=3P`$. Adjust gap sums in steps of three in just the direction needed to attain $`-3D`$, which lies in the feasible interval of raw sums. This adds at most $`3P+3n`$ to the absolute total. Fill each gap using only steps of the indicated sign and zero. Total variation is then at most $`6P+3n`$. Reaching any intermediate height and ending within $`3n`$ of zero bounds its absolute value by $`3P+3n`$, sufficient for (1).

[Replay](gaps.py) compares this argument with the full decision tree recurrence for small lengths. The height argument is a hand proof. The residue, width, cost distribution and balancing lemmas have [Lean checks](Gaps.lean).
