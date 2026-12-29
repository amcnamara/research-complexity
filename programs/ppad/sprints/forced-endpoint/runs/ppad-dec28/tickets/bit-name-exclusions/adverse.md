# Which common lists can be marked?

Use the [parent distinct-print measure](../bit-variable-names/count.md#domain-and-positive-implication) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Take any list of $J_0$ products at a fixed split $m=n+k$ of the scheduled size. Each has a promised core on the first $n$ positions and a background on the full ternary loop slice. Repetitions are allowed. The cores can all be identical, or may use unrelated encodings of the same requested readout. All arguments concern sets of marked prints. No computation with exactly these errors is assumed.

## A budget for rectangles

Set $`f=\lceil m^\epsilon\rceil`$. Consider a conjunction specifying allowed sets independently for the first name in each of the $2k$ background records. Suppose each misses at least $f$ of the $k$ legal labels. In each record of a ternary loop the number of choices is at most

```math
128(k-f)(k-1)(k-2)\le F_k(1-f/k).
```

This bound counts every order of the other names, all seven free table bits, and permits unrestricted sharing of names between rows. At a single core the whole rectangle therefore contains at most $`F_k^{2k}\exp(-2f)`$ products. Mark the products on the slice in the union of at most $M=m^a$ such rectangles. These are positive terms using zero pins and no affine restrictions.

One can even mark the same backgrounds at **every** promised core of this dimension. The number of possible core strings is bounded by $`(2F_n)^{2n}`$. At a fixed split each product recovers its two prints, so this marking still has the asserted positive description at each core. By the [two-sided denominator estimate](../bit-uniform-padding/mass.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a` the error fraction is at most

```math
\frac{(2F_n)^{2n}M F_k^{2k}\exp(-2f)}{B_m}
\le 2^{-\gamma m-2f/\ln 2+O_a(n+\log m)}
\le 2^{-\gamma m-m^\epsilon}
```

eventually, using $`F_k,F_n\le F_m`$ and $`n=o(m^\epsilon)`$. This pays more than just the cost of one prescribed normalized input. It does not allow changing the product split. Use natural logs below.

## A necessary list length

Suppose

```math
J_0\le\frac{k\ln(k/(2f))}{-\ln(1-1/(2M))}. \qquad (1)
```

Assign each list index independently and uniformly to one of $2M$ groups. For a particular group and one first-name field, let $`d_j`$ be the number of indices with label $j$ in the field. The number of missing labels in the group is a sum of independent zero-one variables. The indices determining missingness of different labels **in this field** are disjoint. Its mean satisfies

```math
\sum_{j=1}^k(1-1/(2M))^{d_j}
\ \ge\ k(1-1/(2M))^{J_0/k}\ge2f .
```

This is convexity, including labels of frequency zero. The chance of fewer than $f$ missing labels is at most $`\exp(-f/4)`$ by the elementary multiplicative Chernoff bound. Union over $`4Mk`$ group and field choices. For large $m$ a partition exists in which **every** group misses at least $f$ labels at every tested field. No independence across fields is needed.

Keep the $M$ largest groups. In each take the product of the sets of labels seen in the respective fields. The resulting $M$ rectangles meet the budget above and cover at least half the list. This works even if the groups' products are different from one another and different index sets represent the same print. It also works with weights by keeping the groups of greatest total weight.

Consequently any list guaranteeing a strict clean majority against all such error sets must have length greater than (1), in particular $`\Omega_\epsilon(Mk\log m)`$. For growing $M$ the right hand side of (1) is $`(2(1-\epsilon)+o(1))Mk\ln m`$. This strengthens the order-$`Mk`$ necessary supply from [the truth-only affine test](../bit-canonical-padding/adverse.md) at `30a50e324c906eee8ae9973c49c3a146d8511704`. The lower bound is still polynomial.

## A necessary spread within a print

Let $u$ be the number of distinct first names among all $2k$ records of one member. For one uniformly chosen set of $f$ names forbidden in every first field, its chance to pass the entire conjunction is

```math
p_u=\frac{{k-u\choose f}}{{k\choose f}}.
```

With $M$ independent choices and the union of their rectangles, the expected marked fraction is the list average of $`1-(1-p_u)^M`$. Hence some allowed union attains at least that fraction. In particular suppose every member uses at most $`k\ln(2M)/(8f)`$ distinct first names, even with different pools on every member. Then for large $m$,

```math
\ln p_u=\sum_{i=0}^{f-1}\ln(1-u/(k-i))\ge-4fu/k\ge-\tfrac12\ln(2M),
```

using $`f=o(k)`$ and $`u=o(k)`$. Thus $`1-(1-p_u)^M\ge1-\exp(-\sqrt{M/2})\gt1/2`$. This obstruction has **no** list length restriction. A fixed common alphabet missing at least $f$ names is even easier, since just one rectangle then catches everything. That is the [parent's fixed-union failure](../bit-variable-names/scope.md#adverse-conditions). The new construction varies a middle layer and tests its incidence with arbitrary exclusions.

## Failure if two membership tests can be joined

Here is a boundary for [the new printer](printer.md#loop-and-closure). Enlarge the syntax to allow an OR of two arbitrary unary name-set tests on different fields as one predicate. For every slot $s$ and every background label $c$ impose

```math
(a_s\ne c)\quad\lor\quad (a_{S_c,1}\in H),
```

where $`a_{S_c,1}`$ is the first name of the successor record at position $c$. Every listed print passes. Any used label is in $`H\cup D`$ and all those positions read only $H$. This is one conjunction in the enlarged syntax. In the positive claim, arbitrary whole-name tests are separate conjuncts. An OR of two such tests is a different premise.

Count actual satisfying backgrounds by the set $T$ of labels read anywhere. If $`|T|\le k/2`$, each first name is in $T$ and hence the count for a fixed $T$ is at most $`F_k^{2k}2^{-2k}`$. Otherwise, at least $k/2$ specified successor records have their first name in $H$, with cost factor at most $`(p/k)^{k/2}\le2^{-2k}`$ eventually. Summing over the $2^k$ possible $T$ gives at most $`F_k^{2k}2^{-k}`$ backgrounds. This fits the budget even after the union over cores. For this particular printer it rules out tolerance of the enlarged syntax. It leaves open different generators and unrestricted uniform separation.
