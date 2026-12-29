# Empty rectangles need a longer list, even with all alternatives

**WIDTH · sharing · candidate.** In the [balanced permutation problem](entropy.md#local-descriptions), take any common library of $`s\le k^c`$ predicates for fixed $c$. A predicate specifies a rectangle $`U\times V`$ of arbitrary shape in the row-column array, and holds if no matched edge is in that rectangle. Neither side has to be small or contiguous. There is no limit on repeated use, the number of offered lists or how lists are chosen.

If every positive has a sound intersection of at most $p$ of these predicates, then

```math
 p=\Omega_c\left(\frac{k\log_2\log_2 k}{\log_2 k}\right).
 \qquad (1)
```

This includes the case of edge exclusions combined with **all** implications of the perfect matching constraint. We do not require a direct cover of the two forbidden colour classes. More generally the same bound holds for any predicates that can be expanded on a passing permutation into a bounded number of empty rectangles from a fixed polynomial library. This means the expansion must hold there and imply the original predicate on every permutation. For example, a nonempty-rectangle test can be certified by specifying one matched pair $`(i,j)`$, which is forced by emptiness of $`\{i\}\times([k]\setminus\{j\})`$. So both signs, and bounded Boolean combinations of the tests, are allowed up to constants.

## Charging one side of each rectangle

Assume $`1\le p\le k`$, enlarging $s$ to at least two as needed. Set $`L=\log_2 k`$. Use the random positive from [the entropy bound](entropy.md). For each one choose any successful list, including the data $`X,Z`$ in its description. Padded by a vacuous test there are at most $`2^{2k}(2s)^p`$ possible descriptions, so we can take

```math
 C=2+p\log_2(2s)/k.
 \qquad (2)
```

Intersecting the emptiness tests simply forbids the union of the rectangles. By soundness the graph of remaining edges has only perfect matchings taking $X$ to $Z$. Use the [component ranks](entropy.md#why-ranks-suffice-even-for-global-implications) to retain that implication.

For a threshold $h$ assign a rectangle of height $`a=|U|`$ and width $`b=|V|`$ to its rows if $`a\le h`$, and otherwise to its columns. Each row stores the identifiers of just those row-assigned tests that contain it. Likewise for columns. These are sufficient local descriptions to exclude every forbidden edge by a test at one end. Let $`A_h`$ be the sum of $a$ over row-assigned tests in the list, and $`B_h`$ the sum of $b$ over column-assigned ones. In addition to the rank, a label stores its list length and then that many identifiers. Therefore the two mean entropies obey

```math
 u\le O_c(L)\left(1+\mathbb E A_h/k\right),
 \qquad
 v\le O_c(L)\left(1+\mathbb E B_h/k\right).
 \qquad (3)
```

For example the entropy of a list length is at most $`\log_2(p+1)`$. Conditional on that length the list entropy is at most the length times $`\log_2 s`$. There is no need to transmit or price the ranks in the global description separately.

## A common threshold for both entropies

A fixed rectangle is empty with probability at most $`\exp(-ab/k)`$, by exposing the images of its rows without replacement. Thus with probability at least $`1-k^{-5}`$ **every** test holding on the drawn permutation has area at most

```math
 M=(c+5) k L .
```

Set $`\mathcal H`$ to the powers of two in $`[k^{1/4},k^{3/4}]`$. Its size is $`\Theta(L)`$. For each individual rectangle of area at most $M$,

```math
 \sum_{h\in\mathcal H,\,a\le h}a/h
 +\sum_{h\in\mathcal H,\,a\gt h}bh/M\ \le\ 4 .
```

Indeed the first geometric sum is at most two and the second at most $`2ab/M`$. This works also for a vacuous test. On the exceptional permutations use $`ab\le k^2`$ and the same geometric sums. The exceptional contribution to the expectation is $`o(p)`$. Adding over at most $p$ tests and averaging over thresholds gives **one fixed threshold**, independent of the input, such that

```math
 \mathbb E A_h/h + h\,\mathbb E B_h/M\le O(p/L).
 \qquad (4)
```

The threshold does not have to be good separately on every list. It only has to control the entropies of the random labels. Equations (3) and (4) give

```math
 \begin{aligned}
 (1+u)(1+v)
 &\le O_c\big((L+ph/k)(L+pL/h)\big)\\[0pt]
 &\le O_c\left(L^2+p L^2 k^{-1/4}+ p^2 L/k\right).
 \end{aligned}
 \qquad (5)
```

Write $`w=pL/k`$. If $`w\ge\log_2 L`$ then (1) holds. Otherwise combine (5) with [the entropy lower bound](entropy.md#local-descriptions) and (2) to obtain

```math
 2^{-128-32(c+1)w}\le O_c\left((1+w)^2/L\right).
```

For large $k$ the first two terms in (5) divided by $k$ are each $`o(1/L)`$. Taking logs gives $`32(c+1)w\ge\log_2 L-O_c(\log_2\log_2 L)`$ and proves (1).

## Boundary

A singleton row with all columns except its actual match forbidden can force the entire permutation in $k$ tests from a polynomial library. That upper bound permits a different list at every positive. The improvement in (1) addresses the smaller proposed order and leaves a gap to the scan. For an arbitrary permutation predicate, the permutations it accepts may be a strict subset of all perfect matchings on its allowed edges. Moreover scattered exclusions can have small area with large support at **both** ends. Neither step of the reduction to (5) is automatic for those predicates.
