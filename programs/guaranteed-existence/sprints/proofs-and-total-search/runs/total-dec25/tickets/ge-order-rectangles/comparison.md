# What fails in the reverse transfer

The [independent-cell lower bound (12)](matching.md) at `1eaa5b794a8f94825e351deb886681a83ccc937e` rules out quasipolynomial real mass. Here are the costs of the two directions and of two natural attempts to handle ties. Throughout, $`L=\log_2 n`$.

## Complementary cells as the control

Impose $`x_{ii}=1`$ and $`x_{ij}=1-x_{ji}`$ off the diagonal. Continue to use actual matrix violations with any literal refinements, and require equality only on this promise. These inputs are in bijection with tournaments.

**Tournament to matrix.** Keep one matrix literal per specified tournament comparison. On a winner term append its true diagonal cell. For a triangle $`i\to j\to k\to i`$ choose rows $i,j$ and columns $i,k$. The four entries in row order are $1,0,0,1$. Use the three corresponding off-diagonal literals to represent the three triangle comparisons and append $`x_{ii}`$. All remaining comparison literals keep their own single-cell representations. Each term thus translates to **one** legal product, of degree at most one higher. The [reviewed integer list](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` gives degree at most $n+1$ and at most $`2^{L^2/2+O(L)}`$ signed units.

**Matrix to tournament.** A zero column is impossible. An all-one row requires a tournament winner. In an alternating rectangle the four required directions go around a cycle of row and column vertices. Identify equal labels and erase diagonal steps. A consistent projection contains a directed triangle or a directed cycle of length four. Indeed it is a nonempty closed directed walk after identification and opposite requirements contradict each other. In the length-four case the diagonal of the cycle, now a tournament comparison, splits it into two cases each exhibiting a triangle. Keep all old literals. Thus each term costs at most two terms and at most one extra comparison. This is [the earlier projection](../ge-order-local/cycles.md#a-polynomial-formula-without-triangles) at `a9f569f7f83eeba01539fb01ba79940da86c8333`. The [reviewed tournament lower](../ge-check-thirteen/review.md) at `3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f` gives the matching leading mass exponent $1/2$ on the promise. This factor-two argument concerns mass and support of a given expansion. The cited lower verdict is about mass.

**Independent cells.** Even a conversion correct only on all ordered independent-cell inputs would have to pay (12). More precisely, take any fixed signed-unit tournament identity on $`N=n^{O(1)}`$ vertices with $`U=2^{O(L^2)}`$ occurrences. If each occurrence produces a signed list of legal matrix columns and their sum is one on the ordered inputs, the total absolute coefficient sum before merging is at least $`2^{\lfloor n/160\rfloor}`$. At least one occurrence pays that amount divided by $U$, still $`2^{\Omega(n)}`$. The same conclusion holds for the number of output products by (12). There is no requirement that a translation treat all occurrences of one column the same way. An identity rebuilt globally is subject to (12) directly.

### An intermediate promise

Take $r$ paired labels and allow **all** cells within that square to be independent. Retain the complementary control on the rest, including all pairs crossing the square. Fix the remaining labels to a total order and have each of the $r$ labels beat each outside label. This restriction leaves an arbitrary $r$ by $r$ matrix. No outside vertex can win, since there is an incoming edge from the square, and every surviving directed four-cycle is internal. Cross edges all point out of the square, and outside the square the fixed comparisons come from the complementary control of a total order. More explicitly, order the outside pairs by strength with the row beating its matched column. This realizes the outside matrix by a total order on its two banks. A consistent column therefore restricts to one legal internal column. Hence the real mass and support are at least $`2^{\Omega(r)}`$, including when $r=o(n)$. If $r$ outgrows every fixed power of $`\log n`$, a quasipolynomial reverse simulation already fails on this promise.

## A cheap comparison whose joint test is expensive

Let $`s_i`$ be the first zero in row $i$, with $n+1$ allowed for no zero. Prefer larger $`s_i`$, then smaller row index. On all inputs this gives a transitive tournament of rows. To express $`s_i\gt s_j`$, split at $`s_j=t\le n`$. This requires a prefix of $t$ ones of row $i$, $t-1$ ones of row $j$ and its zero at $t$. It costs at most $n$ terms. Ties use the joint first zero at $t$, or two all-one rows, at most $n+1$ more terms. Each comparison therefore has a disjoint expansion with at most $2n+1$ terms of degree at most $2n$. Naive multiplication on $d$ comparisons costs up to $`(2n+1)^d`$ terms, with conflicts discarded and degree capped at $`n^2`$. A row winner still needs conversion to an actual violation.

Even on the branch with row $i$ all ones, identifying it as the chosen row requires the product
```math
R_i\prod_{u\lt i}(1-R_u),
\qquad R_j=\prod_{t=1}^n x_{jt}.
\qquad (23)
```
For $`n\ge2`$, this function on all matrices has minimum **real mass and support both exactly** $`2^{i-1}`$ in unrestricted literal products. Expansion attains this. For the lower bound, fix row $i$ to ones and leave just two free cells $`a_u,b_u`$ in each earlier row, setting all its other cells to one. Fix all remaining inputs. The restricted function is a product of $`1-a_u b_u`$.

* Give the two input pairs $01,10$ weight one each, $11$ weight minus one, and $00$ weight zero. Every literal subcube on the pair has absolute weight at most one, while $1-ab$ has evaluation two. Take the product of these signed weights across all earlier rows. Every subcube still costs at most one, proving the mass bound.
* Flatten between the $a$ and $b$ bits. Each subcube has rank at most one and the product matrix is the tensor power of an invertible two-by-two matrix. Its rank proves the support bound.

This last obstruction alone would leave other ways of choosing a winner open. The matching argument covers all identities, even ones using arbitrary fractional tie allocations.

For a full upper bound continue the first-zero test as in [the exponential construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case). In the absence of an all-one row, split by the selected row and its first zero column, then the first one in that column or its absence. A first one has an earlier zero in its own row. Reveal the first such zero to expose a rectangle. This takes at most $`n^2(n+1)n`$ choices before expanding at most $n-1$ remaining row exclusions into signed pairs. Including (23) for all $i$ costs at most
```math
U_n=2^n-1+n^3(n+1)2^{n-1}.
```
On a branch with an all-one row the other comparisons can remain unread. All terms use only original literals, and any term has degree at most $`n^2`$. The merged support, maximum absolute coefficient and mass are each at most $`U_n`$. Binary coefficients need $`O(n+\log n)`$ bits each. Each unmerged product including its witness fits $`O(n^2\log n)`$ bits and can be generated in polynomial time per branch. Sorting and merging has polynomial overhead in $n$ per occurrence. The degree-optimized list of [equation (19)](degree.md) at `72d60e643b30a47e719a36622f4df64427c180ee` has a different accounting.

## A control on the mixed coefficient estimate

In (14) at $m=4$ take as positive the entries denoted one, as optional the entries denoted zero, and keep the dot absent,
```math
\begin{pmatrix}
\cdot&1&1&1\\[0pt]
1&0&0&0\\[0pt]
1&0&0&0\\[0pt]
1&0&0&0
\end{pmatrix}.
```
The optional three-by-three graph must have a matching of size at least two, which is also sufficient by using the two arms. This remains true with the dot fixed present. The signed sum over all optional sets is zero. The part with matching size at most one consists of the empty graph, nine singleton edges, eighteen pairs sharing an endpoint and six full stars. Any two edges must meet and there is no triangle. This part gives $1-9+18-6=4$. Thus $D=-4$ in either case.

Repeating $h$ disjoint blocks and leaving all cross entries absent gives $`(-4)^h`$ by factorization. To require a genuine winning row, add one row and one column. Force every edge in the new row present and keep every other edge to the new column absent. The new row must use this column, so the same response occurs on a row term of side $4h+1$. In particular a uniform bound on the absolute mixed coefficient needs exponential dependence, even on row terms. The estimate $`16^m`$ suffices for (12).

[The control checks](control.py) test the proposed comparison on all 87,380 ordered pairs of rows of lengths one through eight, the two-bit functional on all nine subcubes, the triangle translation on 6,840 ordered triples and the mixed coefficient for both settings of the corner.
