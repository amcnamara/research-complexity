# One certificate using many separately selected counts

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [tests](rows.py)

There is a single polynomial physical test covering the ternary examples, all disjoint cell examples of the [shared-summary obstruction](recovery.md), the [switching layouts](layout.md), the signed controls and additional mixtures with overlapping rare groups. Here is a sufficient condition and its limitation. All statements concern the decomposition **on the given input**, with no requirement that a hidden law be supplied or that every representation work.

## Visible groups

Take $a=12,b=4$ in [the paid test](payment.md). For $i$ among the rare labels $R$ and any incident rare pair value $u$, generate
```math
        D(i,u)=\{i\}\cup\{j\in R\setminus\{i\}:Y_{ij}\ge u\}.
```
Offer every intersection of at most $t$ such sets, each threshold chosen separately. Include the empty intersection $R$. Offer the resulting set and its complement in $R$ as the two count classes of a position. Include also [the layout position](layout.md), trying every legal guard parameter from zero to $`\lfloor s^{1/11}\rfloor`$. As always invalid proposals can use a dummy partition.

Give each position the two types of quadratic payments from [identity (1)](payment.md#legal-payments), and sum **all** slots from **all** positions in that identity. Check sign, named exceptions and invariance separately for each slot. This is [the multiple partition test](layout.md#direct-application-to-multiple-partition-circuits). In particular one shared outside record for a group is still the sum of all local payments avoiding the group. Its difference from the true cost has one common certificate.

Suppose the input admits a nonnegative mixture of size $s$ masks such that each distinct rare part $A$ of size greater than four is offered. For all masks with the same rare part use one count payment. Its quadratic on a cut is the weighted sum of $g(j)$ where $j$ equals the selected count in $A$ plus the selected members of the particular heavy portion. This is invariant under every permutation within each count class. The heavy portions, their weights and their number can differ arbitrarily. Size at most four uses the local slots. A separate quadratic symmetric on $R$ passing the reduced tests may be added, including the uniform smoothing, provided the group condition holds on the resulting data. In particular the groups do not have to form a partition of the rare labels.

To pay for this, multiply the upper bound [in (3)](payment.md#one-physical-lift) at $q=2$ by $`O(s+1+\sum_{j=0}^t k^{2j})`$ positions. One may use $`O(k^8(w+1)^2)`$ selector gates per position when $`t\le k`$, including the layout choices. Compare the input fields at full width, break row-order ties by including the entire tied class and rescan each proposed row to build the intersection. All loops have polynomial generation cost in the bound. The coefficient bounds from the empty, singleton and doubleton tests still hold because every slot is nonnegative on those tests. The result is polynomial for fixed $t$ and quasipolynomial for polylogarithmic $t$.

## Conditions on a law

Write $`w_A`$ for the positive mass of masks with rare part $A$. Suppose any separate background contributes the same value to every rare pair. Fix $`i\in A`$ and $j$ outside $A$ in $R$. Each pair from $i$ to another member of $A$ receives all weight from sets containing $A$, including $`w_A`$. The pair $ij$ gets at most the weight of strict supersets plus
```math
        \sum_{C:\ i,j\in C,\ A\not\subseteq C} w_C .
```
If this sum is below $`w_A`$, the row from $i$ at the minimum internal threshold excludes $j$. Later intersections cannot lose members of $A$.

* A single $i$ working for every $j$ suffices with $t=1$. This includes all laminar families, where two rare parts are disjoint or one contains the other. It includes all the rare cells in [the recovery example](recovery.md). There the active pairs in a cell have a common positive extra entry and all fillers are heavy. Marker groups are disjoint from the cells and use local slots.
* If for every outside $j$ the condition holds on at least a fraction $`\gamma`$ of $A$, choose $t$ pivots there independently and uniformly. Each outsider survives with probability at most $`(1-\gamma)^t`$. For $`t\gt(\log k)/\gamma`$ some choice excludes every outsider. Enumeration pays for the choice without a random seed. This is related to [the earlier signed score criterion](../cc-rational-overlap/scores.md#sufficient-separation) at `39f12b9327153cfe3268ad1422c40bb86b2bac81`. Here the tests can use different order thresholds for different pivots and work directly on rare parts even with arbitrary heavy completions.
* For an explicit crossing family take the rows and columns of a square array of rare labels with equal group masses. Every label occurs in two groups. No single pivot in a row works, since its column gives tied outsiders. Two different pivots in the row have exactly that row as the intersection of their neighborhoods, and likewise for columns. This works at unbounded side length, using $s$ equal to the number of labels, filling each mask from a separate pool of $s$ labels and putting weight 48 times the total group mass on the whole pool. Mix in one percent uniform noise. The pool stays heavy and all other labels rare. Generate observed entries with polynomial bit length using integer group masses one and the uniform pair probability. Every long group is paid by one count even when the heavy completions have arbitrary weights.

In contrast, use as groups all complements of singletons on the array at equal masses. Every internal pair has the same entry. No such group is the intersection of its internal row neighborhoods. This failure to list the original groups can coexist with easy payments, for example by using identical completions and symmetry on the array. A stronger limitation holds for the row mechanism **without** the layout position. It sees only a polynomial list of numerical comparison signs to generate every partition, including heavy membership and all row ties. On the [switched inputs](switch.md) the entire list of such signs can be held constant. The [quadratic capacity](separate.md) then forces exponentially many positions for polylogarithmic count and exception budgets, even allowing arbitrary postprocessing of these signs. The extra layout position reads the fields again after learning the partition.

[rows.py](rows.py) tests relabeled, smoothed signed arrays. It recovers six disjoint cells, fourteen nested or disjoint groups and twelve crossing groups, checks that the crossing example requires both rows, and verifies all twelve failed intersections in the dense example. The proof of the lift, the sampling bound and the implication from the earlier comparison result are manual.
