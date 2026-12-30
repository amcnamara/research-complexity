# Vanishing at the selected winners can miss the positive center

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author counterexample.** On the same guarded $`K_k`$ take $`p=m`$, $`m=rk`$ and $`r\ge2`$. For large $m$ two bounded lifts of the same size and dimension have the following properties.

* They admit the **same signed slope formulas** for all tests, giving the readings on their entire lifted sets. The slopes vanish in contribution term by term on the selected winning atoms. The norm on the fixed sections is at most $`d=m^2`$ per label and test.
* On one lift those same slopes admit positive center payments on a common box. On the other, **any** actual payments require normalized cost at least $`2^k/(4k)`$. This remains true after restricting to the affine hull of the chosen lifts of **all vertices**, even if the section is reoptimized inside that restriction.
* All the newly imposed inequalities are facets, including after that restriction.

The construction tests the usability condition of [the exchange comparison](exchange.md). Neither extension is claimed minimum. It differs from the [two interval lifts](../mf-payment/result.md#1-equal-dimensions-and-counts-different-minimum-norms) at `493207a877e8832fec031aecaccc0f85d7c8e2e9`. Here both lifts have broad rows with an inexpensive signed identity. Only the center condition detects the failure.

## 1. Five inequalities per cell

Use the scaled block tables and guard from [Cells, Section 1](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. For each label and opposite bit pair, use each of the four bit cells. Let $C$ be its mass, a sum of entries of the corresponding table, and let $s$ be the active label mass. Both are scaled by the weight of the active piece. Add five nonnegative slacks with equations

```math
 F_1+F_2=C+F_3+F_4,\qquad F_3+F_4+F_5=B.
```

Use the **cell cap** $`B=C`$ on one lift and the **label cap** $`B=s`$ on the other. Forgetting the new slacks gives the original lift in either case. For example take $`F_1=C`$, $`F_5=B`$ and the rest zero. All fibers are bounded. Each group adds three dimensions and five inequalities. Over a relative interior base point $`s\ge C\gt0`$, make $`0\lt F_3+F_4\lt B`$ and split both sums with strictly positive parts. Any one of the first four terms may instead be zero alone, or take $`F_3+F_4=B`$ for the last facet. These choices verify the claimed dimensions and facets by relative interior.

For the slopes use

```math
 C=F_1+F_2-F_3-F_4
```

in the ordinary cell formula for both lifts. If the left bit is prescribed to be $q$, use slope $`1-2q`$ in this mixed coordinate on the cell with left bit different from $q$ and right bit one, with the indicated four signs. Swap roles for right prescriptions. Summation gives exactly the active part of $A$ by the table marginal equations, even when a joint full-word distribution does not exist. Pay the guard identically in both descriptions by [Cells, Section 3](../mf-payment/cells.md#3-a-simultaneous-stable-replacement).

With the cell cap,

```math
 \frac{F_1+F_2+F_3+F_4+2F_5}{3}=C.
```

Give every mismatched cell center weight $`1/m`$ times this combination. This pays the active loss. The coefficients remain nonnegative on $`\|\theta\|_\infty\lt1/(3m)`$, intersected with the guard box.

## 2. Matching inexpensive sections

Choose a base preimage at every vertex. At a one-selector atom all active tables are deterministic. At each label, allocate three distinct even subsets of left bit positions to each cell group, all distinct across groups at that label. For the pair $`(a,b)`$ each subset must avoid $a$ and meet at least two left blocks. There are at least $`2^{m-2}-r2^k`$ choices for a fixed $a$ before excluding earlier selections. This exceeds $`12m^2`$ eventually since $`k\le m/2`$ and $`r\le m`$. Greedy selection therefore suffices.

Write $`\chi_i`$ for the product of the left signs $`2x_a-1`$ on chosen subset $i$ of a group, and put $`\delta=1/16`$. On atoms at this label set

```math
 F_1=C(1/2+\delta\chi_1),\qquad
 F_3=\delta C(1+\chi_2)/2,\qquad F_4=\delta C(1+\chi_3)/2 .
```

The equations fix the other two slacks. On other labels these three coordinates are zero. At any remaining vertices take $`F_1=C/2`$, $`F_3=F_4=0`$. These choices are feasible for both caps. The first four coordinates agree, and vanish whenever $`C=0`$. For a responsive cell their individual upper bounds in units of $C$ are

```math
 1/2+\delta,\quad 1/2+3\delta,\quad \delta,\quad \delta .
```

Since the cell indicator at its label has norm $`1/2`$, this costs at most $`(1+6\delta)/2\lt1`$ per mixed coordinate. There is exactly one such cell per pair at the label. This proves the stated signed recovery budget and vanishing on the selected winning atoms. It also checks the payment budget with the cell cap.

## 3. Even the affine hull keeps the bad fibers

On the chosen atom columns at a label every base coordinate is constant or depends on at most one left block and one right block. In particular it has zero inner product with any of the selected pure left characters. For each of $`F_1,F_3,F_4`$ the assigned character has a nonzero coefficient, from the constant $`1/4`$ of the cell indicator. There is no other selected pure left character in that coordinate. Multiplying the assigned character by the sign of bit $a$ gives odd degree since $a$ was excluded. Terms carrying a right sign are orthogonal, and the cell alone has no pure left term meeting two blocks.

Thus averaging the lifted atoms against one selected character has coefficients summing to zero, projects to zero on the entire base and varies exactly one of the independent coordinates $`F_1,F_3,F_4`$ across **all** groups. This exhibits every free direction of every new group in the affine hull. Consequently over each point of the restricted base the full private fibers remain, with the same facets by Section 1 since each cell is positive somewhere.

Now use the label cap. At each test and label select a winning atom of that label. Above it $`s=1`$. For **every** cell there, even at $`C=0`$, one can have all five slacks positive, for example by taking $`F_3=F_4=1/4`$, $`F_5=1/2`$ and splitting the first sum equally. This remains true in the tightened lift. A nonnegative representation of the loss must give every such inequality zero center coefficient. An open box then forces all their slopes to be zero as well. This argument covers any choice of preimages in measuring the norms.

It remains to pay using the original table inequalities. Atoms make every guard slack zero, and each active table slack on its own label is supported on one pair of block patterns. For $Z$ the sign-product vector the ratio $`\|\mathbb E[fZ]\|_2/\|f\|_2`$ there is $`k2^{-k}`$ for a nonzero pattern indicator, since exactly $`k^2`$ components have nonzero conditional mean of magnitude one. Any weight slacks are constant on that label. Taking the trace of the actual mixed recovery identity as in [the earlier pattern calculation](../mf-payment/result.md#1-equal-dimensions-and-counts-different-minimum-norms) gives cost at least $`2^k d/(4k)`$ per label. The obstruction is therefore to payment with bounded norm as $`k\to\infty`$, even though the same cheap signed formulas give pointwise equality.

The old table inequalities are present in both descriptions. This example exposes a false shortcut in testing candidate replacements. It does not estimate the excess over the unrestricted minimum by counting those additions.
