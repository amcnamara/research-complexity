# A random split for paying losses along one row

The loss of one endpoint will be a sum over the other unused labels on its side. We want other rows to pay that sum, even if much of the mass lies in one column. Both the set being summed over and the rows available for payment depend on the same partition.

## Statement

Fix an arbitrary array $`w_{ij}\ge0`$ on distinct labels in a set of size $`2d`$. No upper bound, symmetry or distributional assumption on its entries is needed. Fix a positive integer $b$, let $`d\ge1024b^2`$, and set

```math
\lambda=\log_2(2b),\quad
t=\left\lfloor\frac{d}{2^{24}b^2\lambda}\right\rfloor,\quad
s=(1+2b)t,\quad m=\left\lceil\frac{d}{8b}\right\rceil .
\qquad (1)
```

Split the labels uniformly into two equal classes, main and companion. Remove any set $S$ of at most $s$ labels. Write $U$ for the remaining main labels and $V$ for the remaining companions. For $`i\in U`$ and $`p\in V`$ put

```math
L_i=\sum_{z\in U\setminus\{i\}}w_{iz},\qquad
G_p(i)=\sum_{z\in U\setminus\{i\}}w_{pz}.
\qquad (2)
```

Call $i$ bad if **fewer** than $`2b`$ distinct $`p\in V`$ satisfy $`2G_p(i)\ge L_i`$. The exception probability for having at least $m$ bad labels for **some** allowed $S$ is at most

```math
8(2d+1)\,2^{-d/(512b)} .
\qquad (3)
```

In particular, a good split works through adaptive removals. For a nonbad endpoint **two** companions suffice. If there are at most $b$ arrays for which it is nonbad, select two unused companions for each in turn. Even at the final selection, at most $`2b-2`$ previous choices have been used. No gain involving column $i$ is counted.

## Proof by partial exposure

First fix $S$. Color every label independently main or companion with equal probability. We restore exact balance at the end. Independently mark each remaining label with probability one half. A row is scored only against the marked main labels.

Suppose for the moment that the entire coloring is given and there are $`q\ge m`$ bad labels. For a bad $i$, the probability it stays unmarked and that its score against the marked main labels is at least $`L_i/2`$ is at least $`1/4`$. Indeed the marks on $`U\setminus\{i\}`$ and their complement are equally likely and the two sums add to $`L_i`$. The mark at $i$ is independent. This includes zero losses.

Let $Y$ count bad labels meeting both conditions. Its conditional expectation is at least $`q/4`$. Since $`Y\le q`$, the chance of $`Y\ge q/8`$ is at least $`1/8`$, by bounding the expectation by $`q/8+q\Pr[Y\ge q/8]`$. Dependence between different rows does not matter.

Now consider the same experiment by revealing **only the marks and the colors at marked labels**. Order all unmarked, unremoved labels by decreasing score against the marked main labels, breaking ties by label. This order is fixed, with the colors in it still independent and fair.

Consider any bad $i$ counted by $Y$. Each companion $p$ preceding $i$ has

```math
G_p(i)\ \ge\ \sum_{z\text{ marked main}} w_{pz}\space
\ge\ \sum_{z\text{ marked main}}w_{iz}\ \ge\ L_i/2 .
```

Here and throughout, marks exclude removed labels. The first inequality uses nonnegativity and the fact that $i$ itself is unmarked. Thus fewer than $`2b`$ companions precede $i$. On $`Y\ge q/8`$ with $`q\ge m`$ take the last such $i$. The first $`l=\lceil m/8\rceil`$ places of the order exist and have fewer than $`2b`$ companions.

The latter prefix condition alone has probability at most

```math
2^{2b}(3/4)^l\le 2^{-l/4}.
```

For the first bound apply Markov to $`2^{-X}`$ for the companion count $X$ in these $l$ positions, taking the event as empty for a shorter order. For the second, $`l\ge d/(64b)\ge16b`$ and $`(3/4)^8\lt 2^{-3}`$. This argument never conditions on a row being bad while treating its color as independent. Combining the two exposures costs a factor of eight.

Condition on exactly $d$ labels of each color. This event has probability at least $`1/(2d+1)`$ by the central binomial coefficient. For each fixed $S$ the bound is therefore $`8(2d+1)2^{-d/(256b)}`$.

Finally $`s\le D=d/(2^{22}b\lambda)`$. When $`s\ge1`$, the base-two logarithm of the number of removed sets is at most

```math
\log_2\sum_{j=0}^{s}\binom{2d}{j}
\le s\log_2(2\mathrm e d/s)
\le D\log_2(2\mathrm e d/D)
\le 27\lambda D
\le d/(2^{16}b).
```

Use the binomial expansion at $`s/(2d)`$ for the first inequality, monotonicity up to $`2d`$ for the second, then $`\log_2 b,\log_2\lambda\le\lambda`$ and $`\lambda\ge1`$. For $`s=0`$ the logarithm is zero. A union bound gives (3).

## Why column sums matter

If $`w_{ij}`$ is supported on pairs incident with a single main label $z$, the losses can be positive for **every** other main label. A disjoint set of pairs away from $z$ would give no gain at all. The companions in (2) meet the same remaining columns as the losses. In the graph application this is achieved by changing one common neighbor at each of these pairs.

## Stronger bound when the two budgets are separate

For the graph schedule take

```math
T=\left\lfloor\frac d{2^{24}b^2}\right\rfloor\ge1 .
\qquad (8)
```

In (2) we can remove up to $T$ main labels **and** up to $`2b(T-1)`$ companions, retaining exactly the conclusion (3) with the same $m$. In particular, the scheduled form uses $T$ steps in place of $t$.

First enumerate only removed main labels, temporarily treating the removed set as an arbitrary fixed subset of at most $T$ labels. Demand $`2bT`$ qualifying companions before any further removals. The proof above uses the requirement $`2b`$ only as the threshold on the number of companion colors in the exposed order. Replace it with $`2bT`$. We still have $`2bT\le d/(2^{23}b)\le l/8`$, so the very same bound $`2^{-l/4}`$ applies.

The logarithm of the number of choices of the first set is at most $`D'\log_2(2\mathrm e d/D')`$ with $`D'=d/(2^{24}b^2)`$. This is at most $`D'(27+2\log_2 b)\le29bD'\le d/(2^{16}b)`$, which suffices for (3). Now apply the simultaneous conclusion to the actual removed main labels only. Discarding any $`2b(T-1)`$ companions can eliminate only that many qualifying rows. It changes neither sum in (2) for a surviving row. Thus $`2b`$ choices still suffice for the last selection.
