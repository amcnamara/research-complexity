# Many negative endpoints meet the same opposing price

**Candidate.** For [the finite experiment (38)](coverage.md), fix one graph as there. Except with probability $`\exp(-\Omega(L))`$ over its source price $w$, the following holds. For **every** compatible fractional mask at $w$ there exists **one** other price $u$ in the same support such that

```math
\#\{i:\exists\sigma,\quad
(i,\sigma)\text{ on the list (27) at }w,\quad f_{i,\sigma}(u)\gt0\}
\ \ge\ \Omega\left(\frac{L}{\log^2(B+2)}\right). \qquad (42)
```

Thus at polynomial budgets $`\Omega(N\log\log N/\log^3 N)`$ different comparisons contract at $w$ and encounter a strict opposing factor together. The opponent may depend on the mask. At a source tie it is a negative endpoint coefficient that matters. There may be no strict source sign. For arbitrary real coefficients the strong threshold of (27) still has individual witnesses, potentially different from the common opponent.

## A count for directed intersections

Each element $x$ of a finite set has two disjoint subsets $`P_x,Q_x`$ of a universe of $m$ labels. Suppose $`|P_x\cap Q_y|\le r`$ for every ordered pair. Then the set can be partitioned into at most

```math
(m+1)^{r\log_2(m+1)} \qquad (43)
```

classes with all directed intersections empty inside each class. We use only this cardinality inequality.

For a nonempty subfamily $X$ let $`\mathcal D(X)`$ consist of all subsets of $`P_x\cap Q_y`$ for any $`x,y\in X`$. Its size lies between one and $`(m+1)^r`$, the latter by padding a sorted list. For a fixed label $i$, write $`X_P,X_Q`$ for the portions of $X$ containing that label on the indicated side. Then

```math
|\mathcal D(X_P)|+|\mathcal D(X_Q)|\le|\mathcal D(X)|. \qquad (44)
```

Neither smaller family of subsets uses $i$, since each element has disjoint marks. Their union belongs to $`\mathcal D(X)`$ elementwise. For each subset $K$ in their intersection we can add $i$. Choose the source realizing $K$ from $`X_P`$ and the destination from $`X_Q`$. The resulting $`K\cup\{i\}`$ lies in $`\mathcal D(X)`$. These extra subsets are distinct and absent from the union, proving (44).

For each label select the side with fewer patterns, resolving equality arbitrarily. Assign any element occurring on a selected side to one such label. The remaining elements have no directed intersections because one side of every label is absent. This partitions $X$ into at most $m$ pieces with at most half the old pattern count each, plus a single class already satisfying the requirement. If the count was one, $X$ itself suffices. Induction gives at most $`(m+1)^{\log_2|\mathcal D(X)|}`$ classes, proving (43). Empty families require no classes.

[Bousquet, Lagoutte and Thomassé, v3, Theorem 27 and Claim 28](https://arxiv.org/pdf/1301.2474v3#page=14) ([journal](https://doi.org/10.1016/j.ejc.2014.02.003)) compare polynomial chromatic bounds for fixed orders of biclique covers by reducing the maximum multiplicity one unit at a time. Here the directed rectangles of the labels can have growing multiplicity. The calculation keeps all subsets of the realized directed intersections in the same count. We make no claim of priority for (43).

For one undirected cover per edge, [Fox, v1, Theorem 1](https://arxiv.org/pdf/2605.28915v1#page=1) gives a sharper recursive upper bound. [Pabbaraju, v2, Theorem 3](https://arxiv.org/pdf/2608.02533v2#page=4) supplies graphs with a partition into $m$ bicliques and chromatic number $`\exp(\Omega(\log^2 m))`$. Orient each biclique arbitrarily and use its two sides as the marks of its label. Directed multiplicity is at most one, and classes without directed intersections are exactly independent sets. Thus even at $r=1$ the squared logarithm in the exponent of (43) cannot in general be replaced by a single logarithm. This limit concerns generic marks, with no realization asserted by matching comparisons.

## From a small class to one opposing price

Mark one mask at each price that could violate (42) with at most $r$ common hits against every opponent. Take $`P_w`$ to be its list and $`Q_w`$ all strictly positive row slots at $w$. These are disjoint by compatibility. Only one row leg per physical comparison can be positive at any price. Hence the size of each directed intersection counts distinct physical comparisons and is at most $r$. In any class given by (43) with $m=2B$, every ordered pair fails (27) in every slot. Indeed any interaction would be on the source list and strictly positive at the destination. By [the marked-set estimate](coverage.md#the-probability-of-a-complete-path) the class has mass at most $`\exp(-\Omega(L))`$. The number of classes is $`\exp(O(r\log^2(B+2)))`$. Taking $`r=\lfloor c_2 L/\log^2(B+2)\rfloor`$ for a sufficiently small positive constant proves (42). Only one adverse mask per bad source was selected. The contradiction thus covers the event that even one such choice exists.

### Quantitative common opponent with bounded encodings

Suppose the strictly positive row factors on these integer prices lie between $`2^{-h}`$ and $`2^h`$ for an integer $h\ge1$. This holds with polynomial $h$ for polynomial total rational bit length. On a fixed branch each path product uses each coefficient occurrence at most once. Clearing the product of the denominators therefore suffices for their sum. Its logarithmic magnitude is bounded by total coefficient bits plus the logarithms of the input size in magnitude and the number of paths, all polynomial. There is no bit bound on the chosen masks.

Use labels $`(i,\sigma,j)`$ for $`-h\le j\le h`$. Put the label on the destination side for a row factor in $`[2^j,2^{j+1})`$, and on the source side when $`(-y_{i,\sigma})_+2^j\gt1/(4BA)`$. Again the marks are disjoint at the same price, and at most one label per gate can meet a given destination. An interaction (27) forces a hit because distinct integer prices have distance at least one. Every hit has actual product exceeding $1/(4BA)$ at the **common** opponent. Repeating the proof gives the bound (42) with $`\log^2((B+2)(h+2))`$ in the denominator and this absolute product guarantee. The labels in this version need not belong to the original list. The denominator still costs order $`\log^2 N`$ at polynomial bit and gate budgets. This absolute threshold does not control the ratio to a possibly very large distance between the two prices.

[Crossing.lean](Crossing.lean) checks (44) for arbitrary disjoint marks, including the injection using a new label. Its printed theorem uses `propext`, `Classical.choice` and `Quot.sound`. Use [the Lean command](ancestors.md#limits) with `Crossing.lean`. The induction, probability and circuit applications are hand deductions.

## Strictness at the source can disappear at every price

In a supplied graph replace each hinge $r=(z)_+$ by four physical comparisons, keeping a single copy of each new wire.

```math
r=(z)_+,\qquad a=(r)_+,\qquad b=z+(r-z)_+,\qquad R=b+(a-b)_+ . \qquad (45)
```

Both $a$ and $b$ equal $r$ on every price. Use $R$ for all original consumers of this hinge. This preserves the entire scalar function and hence every exposed target face.

When $z\le0$ choose $a$ at the last comparison, and choose fraction zero at the tied hinge of $a$. When $z\gt0$ choose $b$ and choose fraction zero at its tied hinge. Always use compatible choices at the remaining comparisons. For arbitrary total downstream coefficient $c$ of $R$, the last comparison has coefficient $c$ and is tied. Its choice sends coefficient $c$ to the selected branch and zero to the other. The selected branch comparison is tied and sends zero to $r$. Thus the first comparison also has coefficient zero. The coefficient sent directly to $z$ is zero when $a$ was selected and $c$ when $b$ was selected. These are legitimate compatible resolutions of the original hinge.

Apply this policy everywhere. At every price **every strict comparison in the redesigned graph has zero backward coefficient**. All negative coefficients are at ties, even on open cells with a unique winner. After a shift and the final hinge in the triangular construction, only the new last comparison may be strict with nonzero coefficient, and that coefficient is positive. This costs $4G+1$ comparisons there. The policy still permits the many strictly opposing factors at a common destination in (42). Indeed the selected tied hinge can become positive elsewhere. The construction refutes a universal requirement of strictness at both ends for all compatible choices. It uses globally redundant comparisons, so gives no counterexample restricted to graphs of minimum size.
