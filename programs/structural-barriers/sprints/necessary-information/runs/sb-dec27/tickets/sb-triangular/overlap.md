# An obstruction to combining many small tasks

A candidate for the intermediate regime might use many copies of the small excluded-position test, so that a label only names a position within a copy. The following bound allows different groupings for every observer input. It even allows the separate decoder to use the entire label. It rules out bounded participation in small groups as a way to obtain the proposed unrestricted lower bound.

## Statement

Use the [triangular model](upper.md) and let $`K=2^b`$. Suppose for each $y$ the questions satisfying $`Q(y,z)`$ can be partitioned into pieces with both properties below, for positive integers $h,L$.

* Restricting $P$ to the questions in any one piece gives triangular length at most $h$.
* Each supplier admits questions in at most $L$ pieces of this partition.

Neither sender needs to know the actual $y$ before the supplier message. The final reader need never see the grouping. Define

```math
s=\lfloor p/(2L)\rfloor,\qquad
\ell=\lfloor R/(s+1)\rfloor+1,\qquad
u=\min\{R,2\ell+2Lh\}.
```

There is a deterministic chain with supplier length at most $p$ and

```math
q\le p+bu+\lceil\log(1+R(b+1))\rceil. \qquad (1)
```

The proof also works if the two properties are available only for the selected witnesses below, with the first property replaced by the bound of $h$ witnesses per piece.

## Partition by the pieces a supplier can miss

At a node of suppliers $F$ form the ordered greedy blocks as in [the upper argument](upper.md#why-discarding-questions-releases-triangular-length). For a test input $y$, call a block active when at least one of its questions satisfies $`Q(y,z)`$. If some test has $`m\ge 2\ell+2Lh`$ active blocks, take one such question per active block. These witnesses together with their representatives form a triangular list. Consequently any one piece contains at most $h$ witnesses.

Assign the pieces to $2L$ bins by repeatedly adding a piece to a currently lightest bin. Weights count witnesses. Each final bin has at least $`m/(2L)-h`$ witnesses, since the last addition to a heaviest bin increased its count by at most $h$ from a then minimum at most the final minimum.

Each supplier sees witnesses in at most $L$ bins. Its child is indexed by a fixed public choice of $L$ bins in which it admits **no** witness. Use a $2L$-bit mask. As usual the test input and all bins are public constants of the node. Every nonempty child misses witnesses in at least

```math
L\left(\frac{m}{2L}-h\right)\ge\ell
```

distinct blocks. By (2) of the upper proof its triangular length drops by at least $`\ell`$. No path has $`s+1`$ steps since $`(s+1)\ell\gt R`$. The supplier can send the path with fixed padding, consuming at most $`2Ls\le p`$ bits. The leaf therefore has at most $u$ active blocks for **every** observer input, even though the active indices can vary.

## A common report without specifying the active blocks

At each leaf choose a public array on at most $R$ columns, one for each block. Each row gives a label for each block. We require every assignment on up to $u$ columns to occur as a restriction of a row. This is the covering array condition, as in the [program's array comparison](../../../../../../TRANSFER.md#one-codebook-for-all-first-messages) at `e3855738b24139821134c4b77542ee2ee8f9bb3c`.

There are at most $`(1+K)^R`$ partial assignments. Each independent uniform row matches any given assignment on at most $u$ columns with probability at least $`K^{-u}`$. With $`K^u(1+R(b+1))`$ rows the probability of missing some assignment is at most

```math
(1+K)^R\exp(-1-R(b+1))\lt1.
```

Fix such an array. The observer repeats the header and sends a row matching the representative labels $`\beta(x_j,y)`$ on all active blocks. The reader uses the indicated label at the block of $z$ and applies $`D_2`$. The representative admits $z$ and the observer promise is unchanged. This proves (1), including the cost of a single decoder.

## Consequence

Consider $`p=b\to\infty`$ and $`R\to\infty`$. If $`L=o(b)`$ and $`Lh=o(R)`$, then $`s\to\infty`$ and (1) gives $`q=o(bR)`$. This falls short of the target $`b^2R/(p+b)=bR/2`$ for a lower example. In particular, if a test row consists of copies where each supplier selects one copy and each copy excludes up to $d$ positions, then $L=1$ and $h=d+1$ suffice when the active questions all concern that row. Partition them by copy and use the final exclusion set in each piece to bound its triangular length.

Thus even a hidden, input-dependent choice of small copies and a joint decoder for them cannot by itself close the gap. The argument says nothing against a family with substantial overlap or pieces that already have large triangular length.
