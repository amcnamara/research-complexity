# Counting supports within the repair problem

In the [restricted graph](reduction.md#a-graph-with-short-lists-of-questions), restrict the vertices further to those where $E$ has at most $N$ different nonempty supports **on $F$**. The common report cost on this induced graph is at most

```math
O_\eta\big((b+N)\log_2(2N)\big) \qquad (N\ge1).
```

The estimate holds for every first map, even the constant one. In particular $`N\le b^2/\log_2(2b)`$ suffices for a quadratic report whether or not the full problem has large length. We do not use the length bound $`r(F,E)\le b`$ in this estimate.

## A uniform margin

Write $`A_z=F\cap S_z`$. There is a public coloring of the questions with $`O_\eta(1)`$ colors such that $`\mu(A_z\cap A_w)\ge c_\eta\gt0`$ within each color. Here $`\mu`$ is the admissible distribution supplied in the restricted problem.

To verify the exact hypothesis, use [the neighborhood proof](upper.md#2-even-small-intersections-can-be-treated-as-edges) and [the color proof](upper.md#3-a-bounded-coloring-with-a-positive-margin) with cost given directly by $`\mu`$ and parameter $`\eta`$. Every support has mass at least $`1-2^{-\eta}\ge\eta/2`$. In the first neighborhood count, after removing the $d$ weak intersections and the complement of the center, all remaining suppliers miss the $d$ listed questions, hence have mass at most $`2^{-\eta d}`$. In the second count each large pattern misses the indicated sublist, so its mass is at most $`2^{-\eta M/(2d)}`$. The combined small patterns miss an entire partner and have mass at most $`2^{-\eta}`$. Both contradictions therefore still hold. The rest of the color proof uses monotonicity and subadditivity for the two deletions, so works unchanged. No bound on the mass of an arbitrary set from its own length is required.

## Sending the masks

Use the universal question copies and the vertex's labeling $h$. Within a color take the distinct supports on $F$ of its questions in $E$. Choose a tuple of

```math
s=\left\lceil(1+2\ln N)/c_\eta\right\rceil
```

suppliers from $F$ hitting every pair intersection of these supports. Allow a support paired with itself. Independent sampling from $`\mu`$ misses at least one pair with probability at most $`N^2\exp(-s c_\eta)\lt1`$. Fix a deterministic tuple for each case. Empty families impose no condition.

Send the $s$ labels of the tuple and, per support, its $s$-bit mask on the tuple, with zero masks as padding up to $N$. All actual masks are nonempty and pairwise intersect. As in [the rectangle proof](rectangles.md#large-records-without-a-hash-index), evaluate the question predicate on the labels and take the constant on any nonempty mask where it is constant. Any two such constants agree. Whenever required the actual support's mask certifies the right answer. Knowing the question's public color is sufficient, even if many original questions have the same trace on $F$ but different full supports or predicates. The fields use $`s(b+N)`$ bits per color.

## What an obstruction would have to use

A superquadratic sequence in the restricted graph must survive deletion of the vertices with $`N\le b^2/\log_2(2b)`$. Indeed for any first map one can use disjoint palettes for the deleted and remaining vertices, paying at most one extra report bit above the larger cost. The deleted vertices are cheap for **every** first map, so this applies to a map optimized for the remainder. By the same proof any fixed constant multiple of that threshold can be deleted. Since a vertex touches at most $b$ first-hit blocks, the hard part must allow blocks with more than a constant times $`b/\log_2(2b)`$ distinct traces in one observer domain.

This can happen without a lower bound. In [the binary linear example](linear.md) take $`F=X`$ and the nonzero forms of a $b$-dimensional subspace as $E$, with $`n\ge b`$. This has $`2^b-1`$ different supports at length $b$. The projected reader there can describe all the tests implicitly.
