# The extra price of preserving the selected witness

The assigned [identity (2)](transfer.md) can redistribute its signed contributions across different valid answers. A natural local translation of a circuit might keep the answers separate. The two requirements have different costs even on the [same explicit selector](selector.md).

Give each answer $w$ its own list of refinements of its bare event and demand

```math
\sum_{W\text{ labeled }w} c_{w,W} W(x)=F_w(x)
\quad\text{for each }w\text{ and each input }x. \qquad (8)
```

Here $`F_w`$ is the actual indicator computed by the circuit. Count distinct pairs of label and cube after merging within each list, and sum absolute coefficients the same way. Summing (8) supplies (2). The converse need not hold. In particular the following exact lower bounds use (8) and do not apply after arbitrary redistribution between labels.

## One indicator

Let $C$ be a consistent cube. Take $d$ disjoint nonempty sets of variables outside it with lengths $`l_i\ge2`$. Let $`P_i`$ be one full conjunction on block $i$ in any polarities. Consider

```math
F=C\prod_{i=1}^d (1-P_i).
```

If required to force an answer cube, assume $C$ includes it. Even permitting all literal subcubes for the lower bound, **the minimum support and minimum absolute mass coincide**. With arbitrary real signs both equal $`2^d`$. With nonnegative coefficients both equal $`\prod_i l_i`$. Both upper bounds are simultaneously attained for count and mass in their respective domains by integer lists.

For the signed upper bound expand the $d$ differences directly. To lower bound support, set $C$ true, leave two literals free in each block, set the others there true and fix all remaining irrelevant variables. Name the free literal values $`x_i,y_i`$. Treat a negative input literal as a flipped coordinate. The resulting function is the disjointness matrix

```math
D(x,y)=\prod_i(1-x_i y_i),\qquad
D=\begin{pmatrix}1&1\\1&0\end{pmatrix}^{\otimes d}.
```

Its rank is $`2^d`$ since each factor is invertible. Each restricted cube is zero or a product of a row indicator with a column indicator and has rank at most one. Rank subadditivity gives the support bound, regardless of coefficient magnitude. This is the [usual communication matrix test](https://cs-people.bu.edu/mbun/courses/591_F19/notes/lec2.pdf). The rank argument also works over any field.

For absolute mass on the restricted variables use the signed array

```math
Y=\begin{pmatrix}0&1\\1&-1\end{pmatrix}^{\otimes d}.
```

A factor sums to a number of absolute value at most one on every product of two subsets of $`\{0,1\}`$. Every literal cube factors across the pairs, so its pairing with $Y$ also has magnitude at most one. The pairing of $D$ with $Y$ is $`2^d`$. The triangle inequality proves the claim. Under pointwise absolute error at most $`\epsilon`$ on this indicator the same argument gives only $`2^d-3^d\epsilon`$, since the array has absolute sum $`3^d`$. No constant-error lower bound is inferred.

For nonnegative weights, each positive term must vanish off the support of $F$. In each block it must therefore force at least one failed literal. Test all points with $C$ true, exactly one failed literal per block and fixed values elsewhere. Each permitted positive term covers at most one of these points. Their number is $`\prod_i l_i`$ and each needs weight one. For the reverse direction specify the first failed literal in each block, forcing all prior ones true. These choices partition the support and use one term of weight one per choice.

Thus even a single read-once formula of clause width two after restriction can require the full exponential price. The same restriction has an ordered branching program reading pairs once with at most three states at a position. The example contains no fan-out between logic gates. At the same time, bounded $d$ suffices for a constant cost per flag, regardless of clause lengths, and the dependence $`2^d`$ is exact.

## All labels on the first selector

Apply this calculation to [equation (1)](selector.md#gate-output-and-copy-costs). For each $h$ there are $`(h-1)(h-2)`$ ordered choices of $`j,k`$. Its later blocks have lengths $`h,h+1,\ldots,n-1`$. Every star costs one. The exact common optimum of the two costs for (8) with real signs is

```math
A_n=n+\sum_{h=3}^n(h-1)(h-2)2^{n-h}
    =2^{n+1}-n^2-2. \qquad (9)
```

For instance $`A_3=5`$, and extending one vertex doubles each old triangle contribution, introduces $`(n-1)(n-2)`$ new ones at size $n$, and replaces the stars. With nonnegative weights the corresponding optimum is

```math
B_n=n+\sum_{h=3}^n(h-1)(h-2)\frac{(n-1)!}{(h-1)!}
   =n+(n-1)!\sum_{a=0}^{n-3}\frac1{a!}. \qquad (10)
```

These are separate minima over **all** representations of the indicators, including ones unrelated to the displayed circuits. The comparisons at the same data length are now polynomial size for the circuit, $`2^{\Theta((\log n)^2)}`$ for (2) with signs, $`2^{\Theta(n)}`$ for (8) with signs and factorial cost for (8) with nonnegative coefficients. Even [Potechin and Zhang's nonnegative construction](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=19) for (2) costs only $`2^n-n`$. Its choice of witnesses can differ from this selector.

## Even the minimum gate count can force the exponential expansion

Use the [four-vertex base](gates.md#attaining-the-exact-bound) instead, achieving the minimum $`r=n-4`$ with AND, input literals and just $`n-4`$ shared internal NOTs. Each of its eight initial triangle indicators is one cube times $`\prod_{t=5}^n (1-P_t)`$. The other triangle indicators for $`h\ge5`$ are unchanged. Thus (8) costs exactly

```math
n+8\cdot2^{n-4}+\sum_{h=5}^n(h-1)(h-2)2^{n-h}
=15\cdot2^{n-3}-n^2-2
```

in both signed support and mass. Replacing $`2^{n-4}`$ by $`(n-1)!/3!`$ and $`2^{n-h}`$ by $`(n-1)!/(h-1)!`$ gives the nonnegative optimum. The case $`n=4`$ gives twelve by either calculation.

In particular a flag computed with $r$ shared internal complements and no ORs already requires $`2^r`$ terms and mass with real signs. This attains the per-flag [positive transfer (6)](gates.md#a-positive-implication-for-dags). It also holds for a version with no reused internal wires in that flag. No assertion about *every* gate-minimizing tie rule follows.
