# Independent derivation · a signed test and a leaf partition

The [first checkpoint](freeze.md) records the statement, exposure and adverse test. I knew the supplied file name and equation numbers. The proof and [exact tests](check.py) here precede displaying the pinned file, related evidence or literature for this assignment.

## Claim and conventions

On an $`n\times n`$ board of independent bits with $`n\ge1`$, a source fixes an entire row to one, an entire column to zero or a two-by-two rectangle to one of its two checkerboards. A term is a source with any extra zero or one literals. Count distinct fixed cells, **including the source**. Delete contradictions and merge identical masks by adding coefficients. One finite list must give one on every input. I obtain minimum maximum degree $`3n-2`$ for real and integer coefficients. Neither proof needs auxiliary variables, error or a bound on mass.

## Lower bound from one signed set of nested boards

Use column one as a pivot. For each row $i$, form a family of boards with the following independent bits.

* Row $i$ is all ones.
* Each other row $a$ has its own bit $`u_a`$ in the pivot column.
* In each remaining column $j$ a single bit $`v_j`$ fills every row except $i$.

There are $`2n-2`$ free bits. The non-designated rows differ only in one position. Their one sets are nested, and row $i$ contains them all. Consequently neither alternating pattern occurs. Every column meets row $i$, so there is no zero column.

Give the resulting board weight $`(-1)^{|u|+|v|}`$, using Hamming weights. Take the **union** of the families, retaining each board once. This is well defined.

1. If some $`v_j=0`$, the only all-one row is $i$. These boards uniquely determine the family. For each such $v$ their weights sum to zero by flipping any $u$ bit. This case is absent when $`n=1`$.
2. If every $v$ bit is one, the board is determined by the nonempty set $T$ of rows with pivot bit one. It occurs once in each family indexed by $`i\in T`$ and nowhere else. Its weight is always $`(-1)^{|T|-1+n-1}`$. Thus the total weight of the union is

```math
\sum_{\varnothing\ne T\subseteq[n]}(-1)^{|T|-1+n-1}=(-1)^{n-1}.
```

Here the sum of $`(-1)^{|T|}`$ over *all* subsets is zero by toggling a specified row. No multiplicity or denominator for tied rows enters.

Now fix a cube with an all-one source row $i$. A board of the union satisfies this source exactly when it belongs to family $i$. Thus its signed test on the **union** is calculated by summing on this one full Boolean family. Each extra prescribed cell tests at most one of the $`2n-2`$ free bits. Repeats or conflicting demands on a shared bit cause no problem. A degree less than $`3n-2`$ permits fewer than $`2n-2`$ extra cells, leaving a bit untouched. Flipping it cancels the signed sum of the term. For $`n=1`$ there is no such cube of degree below one.

Both other types of sources vanish on the union. Applying this single test to any supposed lower-degree identity therefore gives zero on the left and $`(-1)^{n-1}`$ on the right. This proves the lower bound even on the nested boards alone. The argument works directly for arbitrary signs and both coefficient conventions.

## Upper bound by elimination

Think of a one at $`(i,j)`$ as row $i$ defeating column $j$, and a zero as column $j$ defeating row $i$. Number both sides from one to $n$.

Start with row and column one. Query their cell, remove the loser, and advance its index to the next unused label. Keep the winner. Stop when either side is exhausted. Every step removes exactly one vertex, and at least one vertex survives, so there are at most $`2n-1`$ queries. The last winner has won at least one queried comparison.

Suppose the columns are exhausted and row $a$ was the last winner. Scan its opponents in descending column order. Use any already queried comparison without paying again. If all answers are one, we have a full row. Otherwise take the first failed comparison in this scan, at column $b$. Column $b$ had been eliminated by a different row $c$ with $`x_{cb}=1`$. That row subsequently lost to a column $d$ with $`d\gt b`$ and $`x_{cd}=0`$. Indeed the indices advance only upon elimination, and row $a$ had to be reached after leaving row $c$. The reverse scan has certified $`x_{ad}=1`$. Thus on rows $`(c,a)`$ and columns $`(b,d)`$ we have queried

```math
\begin{pmatrix} 1&0\\[0pt]0&1\end{pmatrix}.
```

If the rows are exhausted, interchange the two sides and complement every answer. This preserves the procedure, swaps the two line sources and sends an alternating rectangle to an alternating rectangle. In either case the scan costs at most $`n-1`$ more queries.

Each leaf gives one cube by listing its queried cells and answers. Its source is certified by those very cells. Take the entire leaf list once, with all coefficients one. Every board follows exactly one path, and distinct paths disagree at their first branch. This is one static identity of degree at most $`(2n-1)+(n-1)=3n-2`$. It needs no rounding or symmetry. For $`n=1`$ the two leaves are the two one-cell sources. For $`n=2`$ the two alternating boards have neither line source and each forces its full four-cell checkerboard.

## Exact adverse checks

Run `python3 -B check.py` in this directory. For sizes through three the program generates all source refinements of both signs up to the proposed threshold. It merges equal masks, forms their evaluation columns, and performs fraction-free elimination with integer coefficients. The ranks are exact over the rationals and hence over the reals. The augmented column is the target constant. The nested calculation keeps every input mask, including those restricting to zero.

| Size | Input boards | Degree | Masks | Rank | Augmented rank |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 0 | 0 | 1 |
| 1 | 2 | 1 | 2 | 2 | 2 |
| 2 | 16 | 3 | 20 | 12 | 13 |
| 2 | 16 | 4 | 36 | 16 | 16 |
| 2 | 14 nested | 3 | 20 | 12 | 13 |
| 2 | 14 nested | 4 | 36 | 14 | 14 |
| 3 | 512 | 6 | 2,274 | 452 | 453 |
| 3 | 512 | 7 | 4,830 | 502 | 502 |
| 3 | 230 nested | 6 | 2,274 | 222 | 223 |
| 3 | 230 nested | 7 | 4,830 | 230 | 230 |

On the third square even the restricted system fails at six. On the full cube at seven the target lies in the span although some other functions do not. The program also checks the test pairing for every lower-degree column individually. Exactly 43 boards have nonzero test weight at size three.

For the integer check I explicitly generated the leaf cubes, tested each source and degree, checked distinctness, and counted their completions. The program checked exact coverage on **every board** through size four. At size three the numbers of leaves of degrees three through seven were $`2,2,8,18,12`$, totaling 42. Through size eight all leaves passed, including 90,092 leaves at size eight. The larger cases check total volume and sources, with disjointness proved by first divergence. An initial completion iterator mistakenly updated the set of available bits along with the current subset. Fixing the available set throughout restored exhaustive enumeration.
