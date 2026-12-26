# Independent calculations before reading the pinned proof

The [test and exposure record](freeze.md) fixes the starting conditions. This file records what the statement alone yielded. The mass comparison at the end remains a separate step.

## What can survive degree truncation

Write $`x_{ij}`$ for the indicator that $i$ beats $j$, with $`x_{ij}+x_{ji}=1`$. A consistent conjunction fixes a set of distinct unordered pairs, each with one orientation. Its degree is the size of this set. Inconsistent products vanish. Let $`S_A(i)`$ denote the star in which $i$ beats every other label of $A$, and write

```math
W(A)=\sum_{i\in A} S_A(i),\qquad F(A)=1-W(A).
```

For a set of free comparisons $J$, hold all other bits fixed and take the signed sum of the values over completions $z$ with weights $`(-1)^{\sum_{e\in J} z_e}`$. Any column missing a bit in $J$ has zero sum by pairing. A column that fixes all of $J$ consistently with the outside has sum of magnitude one.

Choose a winner and a matching of $`r=\lfloor(N-1)/2\rfloor`$ pairs among the losers for $`N\ge5`$. Hold the star true. Each refinement fixing the matching in pattern $z$ has the corresponding sign on this test. Summing the refinements over all patterns and subtracting the original star gives a zero identity with merged mass $`2^r+1`$, since the columns are distinct. It can be added to an exact list. To distinguish the degree cutoff itself, free the star as well. Now $`|J|=N-1+r\gt N`$ and the same refined column still has sum of magnitude one. Every degree-capped column has sum zero, even if a different violation is used. The identical obstruction applies to a fully specified tournament containing a directed triangle, using all $`\binom N2\gt N`$ comparisons for $`N\ge4`$.

Thus no exact function-preserving replacement of each individual column can work. For the whole identity the signed sum vanishes on every nonempty set of free bits. A successful conversion can change individual contributions and preserve only their sum.

## A direct construction for the numerator

Let $`V=A\sqcup B`$ with both parts nonempty. Writing $`A+j=A\cup\{j\}`$ and likewise for $B$, one has

```math
F(V)=F(A)F(B)+\sum_{i\in A} S_A(i)F(B+i)+\sum_{j\in B} S_B(j)F(A+j).
```

Indeed the two sums give $`W(A)+W(B)`$ minus the stars on $V$ and the cross terms $`S_A(i) S_B(j)(x_{ij}+x_{ji})`$. The latter sum to $`W(A)W(B)`$. No transitivity between the two blocks is used.

Expand the first product as a certificate for $`F(A)`$ times $`1-W(B)`$. The other two sums use one recursive certificate each per displayed star. Each recursive triangle keeps all its literals. Multiplication adds at most $`|B|-1`$ edges in the first product, $`|A|-1`$ in the first sum and $`|B|-1`$ in the last. By induction the respective degrees are at most $`N-1`$, $N$ and $N$. Use the empty list for one or two labels and the two cyclic orientations for three. For larger sets take $`a=|A|=\lfloor N/2\rfloor`$ and $`b=|B|=\lceil N/2\rceil`$. All children are strictly smaller.

With $`T(n)`$ the mass of the resulting triangle list on $n$ labels, the triangle inequality gives

```math
T(N)\le (1+b)T(a)+aT(b+1)+bT(a+1).
```

Subtract two from the size parameter. The largest child now has parameter $`\lceil(N-2)/2\rceil`$. For $`k=\lceil\log_2(N-2)\rceil`$ and depth $`0\le j\lt k`$, a node has size at most $`2+2^{k-j}`$. Its total branching multiplier is at most twice its size and hence at most $`4\cdot 2^{k-j}`$. The terminal mass is at most two. Adding back the $N$ full stars gives an integer pointwise list with

```math
D_N\le N+2\cdot 4^k\,2^{k(k+1)/2}=2^{(\log_2 N)^2/2+O(\log N)}.
```

This estimate uses no input. In particular the output can always be rational. To get the requested overhead this way would require a matching lower bound for $`C_N`$ up to the specified loss.

## A failed attempt to charge the input

For an arbitrary exact identity with merged mass $M$, multiply by $`F(V)`$. Every winner term vanishes. Expanding $`1-W(V)`$ on the remaining terms gives a triangle-only expression for $`F(V)`$ with mass at most $`(N+1)M`$. One might hope to shrink such expressions to half the labels and gain a factor close to $N$ in mass at each step.

Take a uniform $`m=\lfloor N/2\rfloor`$ element subset $U$ and an outside label $v$ chosen uniformly. Place $U$ first with arbitrary internal edges, then $v$, then the others in a fixed linear order. Subtract the evaluation with $v$ moved to the very top. The output is exactly $`F(U)`$. Every surviving triangle belongs to $U$. A column can change only if it mentions $v$. A bound by the number of touched labels divided by $N$ is useful for short conjunctions.

For a countertest take a full star and, on three other labels, a directed triangle. The column is erased exactly when all four labels lie in $U$. It appears in the reverse direction when $v$ is its center and all triangle labels lie in $U$. These disjoint events have probabilities

```math
\frac{\binom m4}{\binom N4},\qquad \frac{\binom m3}{N\binom{N-1}3}.
```

The first tends to $`1/16`$. On that event the surviving restriction is a valid star times a triangle on the smaller tournament. Bounding absolute mass before merging in this manner fails even for this single column. This failure does not disprove a bound on the optimal list.

## Independent finite tests

Run `python3 -B blocks.py` in this directory. The code expands the block formula, combines identical directed edge sets, checks every remaining column, then adds the stars and tests all completions. It uses exact integer arithmetic. Results include the stars.

| Labels | Tournaments | Largest degree | Columns after merging | Mass |
|---|---:|---:|---:|---:|
| 3 | 8 | 3 | 5 | 5 |
| 4 | 64 | 4 | 12 | 12 |
| 5 | 1,024 | 5 | 27 | 27 |
| 6 | 32,768 | 6 | 62 | 62 |
| 7 | 2,097,152 | 7 | 115 | 115 |

The matching tests cover every polarity for five through eleven labels. At five labels the joint test varies the star and matching for every setting of the remaining comparisons. It also checks all 256 full assignments with a cycle of either orientation on a designated triple. The two probabilities above are checked by direct enumeration for eight, ten and twelve labels. These are controls for the argument, with no claim of optimality.
