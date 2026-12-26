# A support and mass bound valid for every law

**RANDOM · candidate.** Let $h$ be total increasing on $m$ bits, $`M=S_0(h)`$, and $`F=h(x_1)\lor h(x_2)\lor h(x_3)`$ on disjoint blocks. The sizes count binary AND and OR and unary NOT gates, including input negations. Inputs, wires, constants and fan-out are free, and depth and nonuniform redesign unrestricted. A law chooses a whole circuit independently of the data. Each draw has at most one NOT, the mean size is $u$, and the probability of a correct answer at each input is at least $`2/3+\epsilon`$ for $`0\lt\epsilon\le1/3`$. Draws need not be increasing. Put $`d=m+1`$.

For **any** choice of $T$ atoms with remaining mass $`\tau`$, including $`T=0,\tau=1`$, there is an absolute $C$ such that

```math
\epsilon M\le C (u+d^2)\left(d+\sqrt{d T}+\frac{d\tau}{\epsilon}\right).
\qquad (4)
```

For total support $t$ take the better of the full set and the empty set. This gives

```math
M\le O\left((u+d^2)\min\left\{
\frac{d+\sqrt{dt}}{\epsilon},\frac{d}{\epsilon^2}
\right\}\right). \qquad (5)
```

In particular the loss is linear in inverse slack for arbitrary polynomial support at **mean** price, irrespective of the smallest nonzero weight. The same conclusion holds for unlimited support if the mass outside polynomially many atoms is at most a polynomial times $`\epsilon`$. The bounds do not need the one-NOT circuit for $h$. Replacing $u$ by a maximum also works.

## Rounding the multiplicities

For atoms of masses $`p_i`$ and costs $`u_i`$ choose a common positive integer scale $N$. Write

```math
a_i=Np_i-\lfloor Np_i\rfloor,\qquad R_N=\sum_i a_i(1-a_i).
```

It suffices that

```math
N\epsilon\ge8d,\qquad N^2\epsilon^2\ge 8d R_N .
\qquad (6)
```

For a finite law independently round $`Np_i`$ up or down with mean $`Np_i`$, writing $`L_i`$ for the resulting integer. At each raw input put $`c_i=1`$ for a correct row and $`c_i=-2`$ for an erroneous one. Thus $`\sum_i Np_i c_i\ge3N\epsilon`$. We need $`\sum_i L_i c_i\gt0`$, **without** fixing the total rounded count in advance.

For centered variables $`X_i=(Np_i-L_i)c_i`$ we have $`|X_i|\le2`$ and $`\sum_i\mathbb E X_i^2\le4R_N`$. For $`0\le\lambda\le1/2`$ use $`e^x\le1+x+x^2`$ on $`[-1,1]`$ and independence. Markov's inequality gives

```math
\Pr\left(\sum_i L_i c_i\le0\right)
\le\exp\left(-3\lambda N\epsilon+4\lambda^2 R_N\right)
\le\exp\left(-\min\left\{\tfrac34 N\epsilon,
             \tfrac9{16}N^2\epsilon^2/R_N\right\}\right).
```

Use $`\lambda=\min(1/2,3N\epsilon/(8R_N))`$. At $`R_N=0`$ rounding is exact. Under (6) the union bound over $`2^{3m}`$ words is less than a quarter. The total $`J=\sum_i L_i`$ has mean $N$ and $`\sum_i L_i(u_i+1)`$ has mean $`N(u+1)`$. Each exceeds four times its mean with probability at most a quarter. Fix one list satisfying all requirements. Then $`1\le J\le4N`$ and the largest number of errors at any word is an integer $`E\lt J/3`$.

This argument [rounds each weight separately](https://doi.org/10.1007/BF02579324). No precision assumption or charge for implementing the external probabilities enters the resulting circuit. For an unrestricted law, keep the designated atoms and pool the remainder by output truth table at the cheapest represented cost. This is finite, preserves correctness probabilities, and cannot increase the mean. One can also retain both the guard and output truth tables when observations matter.

For (4) use $`R_N\le T/4+N\tau`$ and take

```math
N=\left\lceil
\frac{16d+4\sqrt{dT}}{\epsilon}+\frac{16d\tau}{\epsilon^2}
\right\rceil .
```

The two terms imply (6) by assigning half the squared budget to each contribution. One may instead use any smaller $N$ satisfying (6). For example, near a common grid a huge support may contribute very little variance.

## Positive gates on the original block

Write $G$ for the one NOT input of a row and $`y=Z(\neg G)`$ for its output. The positive bits $`G\lor Z(1)`$ and $`G\land Z(0)`$ sum to $`G+y`$. Use $`G=0`$ for a positive row. Start the three blocks at zero. With past blocks fixed to losses and future blocks zero, write $l$ for the current sum of the $J$ guards. On the next fresh block test

```math
\left[\sum_{j=1}^J(G_j+y_j)\ge l+J-E\right]. \qquad (7)
```

For nonconstant $h$ this accepts all winners since every guard is increasing from the fresh zero. Any false positive fixes another losing block and raises the guard total by at least $`J-2E\gt J/3`$. Three such increases are impossible. Thus a single restriction and a single threshold suffice for all inputs to $h$. Constant targets are free. This is the [reviewed finite-list argument](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#the-error-budget-on-completed-prefixes) with the actual rounded list.

Use two frozen copies per row, retaining sharing within each. Count the $2J$ bits with a [binary sorting network](https://doi.org/10.1145/1468075.1468121), replacing each comparator by OR and AND. The total positive price is

```math
O\bigl(N(u+1+\log^2(2N))\bigr).
```

When $`N\le2^m`$ the logarithmic term is $`O(d^2)`$. For larger $N$ a direct positive circuit costs $`O(2^m)`$ by recursively ORing the zero cofactor with the variable AND the one cofactor. This last alternative uses raw redesign. These charges prove (4).

## Prices to compare

* The [earlier sampling bound (9)](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/result.md#the-cost-on-one-triple) has the second dependence in (5). Ordinary independent sampling can spend that much even with very few support elements. Rounding centers each multiplicity first.
* The [earlier weighted bound (7)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md#number-of-distinct-circuits) pays $`O(\sum_i(u_i+1)+t^2\log^3(2t))`$ at two thirds under a nonpartition condition. At strictly greater success the same weighted comparison works even if the masses split into thirds, by [the cell test](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#from-strictly-above-two-thirds-to-four-equal-draws). That price may be smaller at maximum cost. It charges a rare expensive atom at full size. Equations (4)–(6) use the mean and impose no partition condition. The earlier [four-atom estimate](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess) has better constants there.
* Mixing three two-thirds rows with an exact positive copy of $F$ of mass $`3\epsilon`$ has mean at most $`3S_2(F)+3+3\epsilon(3M+2)`$. The new bound pays linear loss even when this mass is extremely small. At most three atoms with strict improvement would force an exact row of mass at least a third. The [two-copy restriction of Cruz](https://eccc.weizmann.ac.il/report/2026/361/) then forces $`u\ge M/3`$.
* In a uniform law on $t$ atoms, taking $`N=t`$ gives an exact list for **any** positive slack, even when (6) is not met. The zero-variance case needs no tail estimate. More generally (4) bounds the least possible mass beyond any prescribed number of atoms when $M$ is large. High cardinality alone need not make the example expensive.
