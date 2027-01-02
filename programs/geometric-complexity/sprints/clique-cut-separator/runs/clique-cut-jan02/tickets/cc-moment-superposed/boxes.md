# What changes on the product with a marker

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate corollary for intervals.** Use precisely the [product-law construction](../../reports/2027-01-02-support-laws.md#padding-with-exact-old-losses) at `cba1bcd93b31707e9fe1a45b36184c8025604d6c` on any nonzero genuine integer source. Its specified law has product part of mass $`Km`$, with $`g=t+1`$ cells each offering $`q=bt`$ options, and background of mass $B$ carrying a marker. In particular

```math
                b B\binom R2 \le Km/100 .
```

Take $b$ fixed, $t$ prime of order $r$ and the polylogarithmic parameters of [the interval lift](cover.md#a-lift-with-exceptions-and-intervals). Write $l$ for its payment size, $p$ for its maximum number of bins and $`d_0`$ for its maximum number of exceptional neighborhoods. Put $`a=d_0+p(l-1)`$. For large parameters $`2a\lt q`$. Bins may be arbitrary subsets, and every slot may use different ones.

* Splitting the **specified law** into these slots needs at least $`(99/100)(q/a)^g`$ slots for $`a\gt0`$. At $`a=0`$ no such split exists.
* Suppose instead one gives each slot the mass and singleton entries of a nonnegative reweighting of this law, leaving all pair entries free subject to the joint lift. No slot system suffices if every reweighting on the product part has polynomial degree below $g$ on the cell indicators for each fixed source mask. The weights may be arbitrary on the marker part. They need not add to one pointwise.
* For a pure source the selected law from [the report](../../reports/2027-01-02-support-laws.md#why-changing-the-law-suffices) still gives a polynomial list. Use one bin per slot with the displayed support and payment at $`l\ge3b`$, by the genuine floor bound. More generally this works with the report's genuine source slots and their stated generation cost, substituting the [interval lift price](cover.md#generating-the-tests) for the slot price. Take no exceptions, one bin per slot, and constant $l$ for fixed $b$.

Thus the middle assertion requires actual reweighted singleton values. The report proves a stronger **support-only** assertion for ordinary slots where every declared label meets a positive floor. In an interval slot one can append a whole bin paid by zero entries. A bare list of positive labels of a reweighted law cannot be treated as the actual positive support of that slot.

## Charging a cell within a bin

A neighborhood $`D_v`$ with polylogarithmic parameter $A$ meets the cell labels only at its own label, if any. Indeed for a distinct cell label $x$ the ratio $`z_{vx}/\max(h_v,h_x)`$ is at most $`1/q+qB/(Km)`$. In the product part either the labels are incompatible or selecting the cell option is independent of the other event. The extra term uses $`h_x\ge Km/q`$. This bound is less than $`1/A`$ eventually.

In each slot and each cell call the labels in its exceptions and in bin intersections of size **below** $l$ good. There are at most $a$ per cell. For a larger intersection of size $`u\ge l`$, averaging its payment inequalities gives $`H\le (l-1)Z/(u-1)\le Z`$ for $`u\gt1`$ using that slot's entries. At $`u=l=1`$ the payment forces $`H=0`$. Labels outside the slot's allowed union have zero singleton. Summing over the disjoint intersections, cells and slots, the total singleton weight on all other cell labels is at most the total within-cell pair weight. Only the background supplies such pairs, so the bound is $`B\binom R2\le Km/100`$.

For an actual split, at least $`99Km/100`$ product mass must therefore be assigned to slots where **all** its choices are good. Each such box has original product mass at most $`Km(a/q)^g`$. Even with fractional assignments this gives the first assertion.

For the second assertion the total product mass of all reweightings is $`Km`$, by subtracting the marker singleton from the mass and summing. The same bound on bad singleton weight shows that at least $`99Km/100`$ of this weighted product mass is good in its slot. But in any one slot at most half can be good.

Indeed fix a source mask. If all good sets are nonempty, make a binary cube of statuses according as the choice in each cell is good or bad. Average the polynomial on each status under the independent uniform choices. The resulting function has degree below $g$ in the status bits. Each monomial before averaging depends on fewer than $g$ cells, so its alternating sum vanishes. Nonnegativity then bounds the all-good value by the sum of the other values. Each other status has probability at least that of the all-good status since the good sets occupy at most half of each cell. Multiplying gives the claimed weighted bound. An empty good set gives zero good mass immediately. This contradiction uses neither a positive floor within the bins nor an assumption that slot pairs come from the reweightings.

[Boundary.lean](Boundary.lean) checks the last weighted comparison assuming the alternating bound. [The replay](limits.py) checks 3,024 indicator monomials on unequal binary boxes. The charging and degree arguments are by hand. This deduction uses the stated product and its constants from the report. It does not give a lower bound against selecting a different law. On a separate family [the slice obstruction](limits.md) allows any selected law for a function whose weighted singleton readings are invariant, and treats sparse score intervals with no reweighting requirement.
