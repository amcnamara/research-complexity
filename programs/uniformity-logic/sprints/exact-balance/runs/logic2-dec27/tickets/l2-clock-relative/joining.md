# Keeping and merging states at a join

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · [Carry changes](cuts.md) · [Literal strip counts](weights.py)

Fix a realized schedule $s$ and $`w\ge1024`$. Omit the independent terminal multiplier and carry fields throughout, or multiply the final sum by $`F_w=2\cdot4^{w+1}`$ once. The terminal **digits** stay in every sum. All probabilities use the actual uniform filling of the free square given $s$. Write

```math
m=\lfloor(w-1)/28\rfloor,\qquad b=\lfloor(w-1)/15\rfloor,\qquad
\rho=\frac{28\cdot27(1+2\cdot15\cdot14)}{28\cdot27(1+2\cdot15\cdot14)+1}.
```

The following comparisons distinguish deleting states, imposing weaker matches and approximating the joint table. In each case the small parameter is a **probability** under the exact count.

## Cutting into strips with polynomial cost per term

Take any internal cut, or take $k$ internal cuts at least five columns apart. The tuple of exact carry vectors at these cuts has atom probabilities $p_i$ bounded by

```math
 p_*=\max_i p_i\le \rho^{mk}.
 \qquad (1)
```

Indeed the [four-column neighborhoods](cuts.md#from-changes-to-weights) are disjoint. Freeze the exterior, the enclosing seam carries and the digits on the anchor rows of each neighborhood, leaving the permitted changes free. The fillings of the $mk$ patches are conditionally independent. Each patch has conditional probability at most $`\rho`$ of agreement with the specified vector, even in parity. Multiply and average. The location of the cuts can depend on $s$.

In particular cut after every $`\ell=\max(5,\lceil\log_2(w+1)\rceil)`$ columns, except at the very end. Then $`k=\lfloor(w-1)/\ell\rfloor`$. For a **given** tuple the count is a product of counts on strips of width at most $`\ell`$ with their prescribed cut carries. In each strip try all pairs of adjacent digit rows, at most $`6^{2\ell}`$ pairs, and at most four starting carries. The other carries are forced. Check the specified ends, retain free outer choices and propagate weights by digit row. Sum freely at both vertical ends. There are polynomially many operations on $`O(w^2)`$-bit integers. Checking one tuple and computing its exact weight thus cost polynomial unary time.

Even with free selection of $L$ tuples per word, adding those terms captures at most $`L\rho^{mk}`$ of the sum, by (1) and averaging over words. For polynomial $L$ this is $`2^{-\Omega(w^2/\log w)}`$. This obstruction allows **every** word to be used. Already at one cut the retained fraction is at most $`L\rho^m`$ with no limit on computing each of those terms.

## A joint table on the two sides

At one cut observe the digits strictly to its left together with the left exterior carries. On the other side observe the other digits and the right exterior carries. **Neither observation reports the cut carries.** With the schedule known, telescoping from the respective free edge forces the cut vector on each side. Discard observations which are invalid on their own. At several cuts take the odd strips on one side and the even strips on the other. Include each strip's own two boundary vectors in this version. Each side then determines the entire cut tuple. In the mixture of schedules one can include the schedule in each observation and in the matching index. Alternatively work with one schedule throughout.

In either case the joint probability matrix $P$ is zero on unequal indices. On each matching index $i$ its block is an outer product of two nonnegative vectors of total block mass $p_i$. The restrictions on the two sides are independent when the index is given. Summing rows and columns by index takes $P$ to $`\mathrm{diag}(p)`$. Include zero rows or columns for absent indices as needed. This linear aggregation cannot increase rank or entrywise absolute sum. For the mixture, a joint atom of schedule and cut tuple still satisfies (1).

**Best signed approximation.** Write $`\|M\|_1=\sum_{a,b}|M_{ab}|`$. Let $`p_{(i)}`$ list the masses in decreasing order, padded with zeros. Then

```math
 \min_{\mathrm{rank}(X)\le R}\|P-X\|_1
 =1-\sum_{i=1}^{R}p_{(i)}\ge 1-Rp_* .
 \qquad (2)
```

Keep the largest blocks for the upper bound. For the lower bound aggregate $X$ to $M$. Let $Q$ be the orthogonal projection onto the complement of its column space. Then $QM=0$, all entries of $Q$ have absolute value at most one, and the numbers $`1-Q_{ii}`$ lie in $[0,1]$ with sum at most $R$. Hence

```math
 \|P-X\|_1\ge\|\mathrm{diag}(p)-M\|_1
 \ge \mathrm{tr}\bigl(Q(\mathrm{diag}(p)-M)\bigr)
 =\sum_i Q_{ii}p_i\ge 1-\sum_{i=1}^{R}p_{(i)} .
```

In particular a nonnegative table bounded entrywise by $P$ has its **total retained mass** bounded by the largest $R$ blocks. Compare the [earlier exact minors](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/rows.md) and the general entrywise objective in [Song, Woodruff and Zhong, v2, `1](https://arxiv.org/pdf/1611.00898v2#page=1). Exact rank alone would allow essentially all probability in a single block.

## Weakening equality can overcount exponentially

Suppose we keep all valid joins by giving each side a label depending on its own data and accepting equal labels. At one cut with $L$ labels this gives rank at most $L$ by expanding the equality indicator as a sum over labels. At $k$ cuts with $L$ labels per cut, expand over tuples to get rank at most $`L^k`$. In the alternating partition each strip checks its incident labels using only its own data. Multiply the strip counts for those labels. Normalize by the exact weight for comparison. Labels may be chosen separately for each schedule. This includes rounding vectors and then enforcing equality of the rounded values.

There is a quantitative loss even when a procedure keeps only part of the true mass. Let $X$ have rank at most $R$, and let $M$ be its aggregation by **true** indices as above. Put $`f=\sum_i\min(p_i,|M_{ii}|)`$. Then

```math
 f^2\le p_* R\|M\|_1\le p_* R\|X\|_1 .
 \qquad (3)
```

To see this, put $`r_i=\sum_j |M_{ij}|`$. Divide each nonzero row by $r_i$ and change its sign if necessary to get a nonnegative diagonal. This matrix has rank at most $R$ and every eigenvalue has modulus at most one by the maximum row sum bound. Its trace is at most $R$, since the number of nonzero eigenvalues with algebraic multiplicity is at most the rank. Thus Cauchy–Schwarz, skipping zero rows, gives

```math
 f^2\le p_*\left(\sum_i\sqrt{|M_{ii}|}\right)^2
 \le p_*\sum_i r_i\sum_{i:r_i\ne0}\frac{|M_{ii}|}{r_i}
 \le p_*\|M\|_1R .
```

For a nonnegative join that preserves all valid pairs at full weight, $f=1$ and $`\|X\|_1`$ is its count divided by the exact count. Consequently the ratio is at least $`(L\rho^m)^{-k}`$ with $L$ labels per cut. It grows exponentially even at one cut for polynomial $L$. For the logarithmic strips the exponent is of order at least $`w^2/\log w`$. These lower bounds apply separately on every realized schedule and hence also after summing their unnormalized counts. Nonrealized words can only increase a nonnegative overcount. For a nonnegative table that retains a fixed fraction of valid pairs, $f$ is at least that fraction when measured without counting any pair twice. The same bound then loses only that fraction squared.

A signed calculation can have large absolute sum and a small net value. Even a nonnegative scalar estimate may offset losses by false matches. Equations (2) and (3) do not control the accuracy of such a scalar, or of a correction for the join factor.

## A linear boundary correction after restoring terminal choices

[PRIOR's free-square comparison](https://github.com/amcnamara/research-complexity/blob/39d1bb7aa32cff1dfa6103c6bd784c39555a03a2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-digits/accuracy.md#a-strict-loss-on-the-actual-boundary) uses opposite carry signs on one row and disjoint pairs of blocks. We can charge **every** horizontal join and an entire vector at each. The terminal correction is already included on the bulk side below.

Write $`Z_w=A_w/F_w`$ and $`h=\limsup_{n\to\infty} n^{-2}\ln Z_n`$. This agrees with the entropy in the linked argument. Only the upper limit is needed here. Then

```math
 \ln Z_w-hw^2\ge b\ln 2,\qquad
 \frac{F_w\exp(hw^2)}{A_w}\le 2^{-b}.
 \qquad (4)
```

First fix a schedule realizable on the full square. For **any** strip width down to one, a free strip of height $w$ with this word has probability at most $`2^{-b}`$ of any particular left vector. The proof of the [free-edge bound](cuts.md#from-changes-to-weights) needs just the 15-letter factors supplied by the original wide square. It works after fixing the right vector when feasible. Join independent free strips from left to right. Conditional on all previous choices, the next strip must match the previous right vector. This costs a factor at most $`2^{-b}`$ each time. In particular simply multiplying the free strip masses for the same word overestimates by at least $`2^{bk}`$ with $k$ internal joins.

For (4) partition a large square of side $tw$ into $`t^2`$ blocks of side $w$, recording a $`Z_w`$ array in each. Take independent uniform block choices to count the necessary horizontal matches. The free-edge estimate applies also averaged over schedules, so the fraction that pass is at most $`2^{-bt(t-1)}`$, even ignoring schedule consistency. On each deleted nonterminal row between horizontal bands, the multiplier and one starting carry for the whole width determine every remaining carry from the recorded digits on both rows. There are at most eight choices for each of the $t-1$ rows. This gives

```math
 Z_{tw}\le 8^{t-1} Z_w^{t^2}2^{-bt(t-1)} .
```

For side $`n=tw+u`$ with $`0\le u\lt w`$, the full count $A_n$ is at most $`A_{tw}192^{n^2-(tw)^2}`$ by retaining the corner and recording every other cell. Taking logarithms and dividing by $`n^2`$, the extra cells and $`\ln F_{tw}`$ contribute vanishing terms for fixed $w$ as $t$ grows. This proves (4) without assuming convergence along multiples. The estimate concerns the bulk substitution alone. Surface terms or a different finite-size expansion remain possible.

## Direct integer checks on merging

An independent proof for ordinary labels uses only integer counts. For each label $j$ and true index $i$ let $`a_{ji},b_{ji}`$ count left and right observations, using multiplicities. If $`a_{ji}b_{ji}\le U`$ for every pair, then with $R$ labels

```math
 \left(\sum_{j,i} a_{ji}b_{ji}\right)^2
 \le R U\sum_j\left(\sum_i a_{ji}\right)\left(\sum_i b_{ji}\right).
```

Within a label apply Cauchy–Schwarz with factors of squares $`a_{ji}^2 b_{ji}`$ and $`b_{ji}`$, then use the cap and apply Cauchy–Schwarz across labels. For a partition preserving all true matches take $U$ to be the largest true index count. [Join.lean](Join.lean) verifies the displayed inequality with arbitrary finite sets of indices and labels. The axiom union is `propext`, `Classical.choice` and `Quot.sound`. The application, eigenvalue and projection arguments and entropy comparison are by hand.

[joins.py](joins.py) builds the two strips by **rows**, independently of the column sweep. For sides two through five it checks exact agreement for every word passing the integer total test, then checks the cap inequality after merging by coordinate parity or forgetting the whole vector. At side five the exact sum is 8,256,419,248,537,600. Keeping parity gives 172,178,596,597,768,192, and forgetting the vector gives 2,905,179,823,897,542,656 on the same words. Each total includes the terminal factor once. These small sides test the calculations outside the asymptotic argument.

Use the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root run

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-relative
python3 -B "$here/joins.py"
(cd lean
 export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
 "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Join.lean")
```
