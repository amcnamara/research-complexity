# Packing many small grids at logarithmic cost

Use the intermediate torus $`G_s`$ and the [constant-scale transfer](transfer.md). For all large $r$ and $`s\ge r^{10}`$ we will place at least

```math
\frac{c\,s^2}{r^2\log_2 r}
\qquad (11)
```

disjointly labelled copies of the logical torus $`G_r`$. Each logical point has a representative and each of its eight directed moves has a physical walk to the representative of its neighbor. At each physical point the total number of representatives and walk visits, with repetitions, is bounded by an absolute constant. The walks can intersect.

The difficulty is keeping the bound independent of $r$ even though each walk uses $`O(\log r)`$ steps. To do this we reserve different sets of points for different powers of a single matrix. We will also need the load **at any one power** to be bounded. The second part of the proof arranges the rows and columns to ensure this.

## Disjoint levels

Let

```math
A=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
k=\lceil\log_2(100r)\rceil,\qquad
D=256r,\qquad W=D\,3^{2k}.
```

Both $A$ and $`A^{-1}`$ cost two linear shear moves. Both have sup row-sum norm three. All maps act on the left. Select a union $U$ of disjoint axis-parallel integer squares of side $D$ in $`G_s`$ such that the $`2k+1`$ levels

```math
A^j U,\qquad -k\le j\le k
\qquad (12)
```

are pairwise disjoint, and the number of selected squares satisfies (11).

To prove existence, partition each coordinate into consecutive intervals of lengths between $W$ and $`2W`$ by absorbing a remainder in the last full interval. The product rectangles are called cells. In each cell fit a rectangular array of full squares of side $D$, starting at its lower corner. At least $`s^2/4`$ points are covered. The parameters fit because $`W=O(r^{1+\log_2 9})`$.

Discard any square having a point whose image by $`A^j`$ lies in the square's **home cell** for some $`0\lt |j|\le 2k`$. If one point witnesses this, every point $x$ of the square satisfies

```math
\|(A^j-I)x\|_{\infty,\bmod s}\le 3W
```

for that $j$. Indeed the displacement of the witness is at most $`2W`$ and comparing the image of $x$ with that of the witness costs at most $`3^{2k}D=W`$, while $x$ itself is still in the home cell. Equivalently compare the witness's image directly with $x$ in that cell and add the image difference. Use least absolute residues. The nonidentity integer matrix $`A^j`$ has an entry of $`A^j-I`$ of nonzero absolute value at most $`3^{2k}+1\lt s`$. For one scalar row with such an entry, fix the other coordinate. Each possible output has at most $`3^{2k}+1`$ preimages in the remaining coordinate by the congruence count in [equation (5)](local.md#lifting-a-ball-of-moves). This bounds the number of points lost over all $j$ by

```math
4k\,s\,(6W+1)(3^{2k}+1)=o(s^2),
```

since $`1+2\log_2 9\lt 10`$ and $`s\ge r^{10}`$.

Now mark the cells independently with probability $`1/(100k)`$. Retain a surviving square if its home cell is marked and every cell hit by one of its images for $`0\lt |j|\le 2k`$ is unmarked. For each $j$ the image lies in a product of two circular intervals of coordinate span at most $W$, meeting at most nine cells. This follows by taking integer lifts before applying $`A^j`$ and then reducing the coordinate ranges. No forbidden cell is its home. The probability of retaining the square is at least $`(1-36/100)/(100k)`$ by independence of its own mark and a union bound. Taking expectation proves the desired count. The images of a selected square under those nonzero powers lie outside all selected squares, which proves (12) by applying the inverse of the smaller power. This is an existence argument at each size, with no divisibility assumption on $s$.

## Placing one grid in a square

The two orthogonal unit eigenvectors $`p_+,p_-`$ of $A$ have eigenvalues $`\lambda=(3+\sqrt5)/2`$ and $`\lambda^{-1}`$. Orient both to have positive dot product $`\beta_\sigma`$ with $`e=(1,0)`$. Both dot products exceed $`1/2`$ by direct substitution. For $`\sigma\in\{+1,-1\}`$, $`A^\sigma`$ expands $`p_\sigma`$ by $`\lambda`$ and contracts $`p_{-\sigma}`$ by $`\lambda^{-1}`$.

In each selected square, with integer center $o$ (take the lower corner plus $`(D/2,D/2)`$), place logical point $`(u,v)`$ at

```math
x=o+\mathop{\mathrm{round}}\nolimits\big(20(u p_++v p_-)\big),\qquad 0\le u,v\lt r .
\qquad (13)
```

Round the two ordinary coordinates to the nearest integers with a fixed tie convention. Euclidean error is less than one. The representatives are distinct by separation.

A move in the first logical coordinate uses $`\sigma=+1`$ and a move in the second uses $`\sigma=-1`$. Call the changing coordinate $a$, the unchanged one $`b_0`$. For a given move type and $`b_0`$, its signed change $n$ in the ordinary representatives of $`\mathbb Z/r`$ has at most two possibilities, since one adds or subtracts $`b_0`$ or $`b_0+1`$ and wraps at most once. The intended displacement before rounding is $`20n p_\sigma`$.

## Walk for a displacement

Write a greedy expansion of $`20|n|/\beta_\sigma`$ in descending powers of $`\lambda`$ down through the units place. It is less than $`\lambda^k`$ since $`\lambda\gt 2`$ and $`20|n|/\beta_\sigma\lt40r`$. Give the digits the sign of $n$. Since $`\lambda\lt3`$, all digits $`c_j`$ have magnitude at most two. The residual in absolute value is below one. Thus

```math
V_i=\sum_{0\le j\lt i} c_j A^{\sigma j} e,\qquad 0\le i\le k
```

has transverse component of magnitude at most $`2\sum_{j\ge0}\lambda^{-j}\lt4`$. Its longitudinal component has magnitude at most $`20|n|`$, since the coefficients have a common sign. At $`i=k`$ this component differs from $`20n`$ by less than one. Hence $`x+V_k`$ differs from the desired rounded endpoint by a bounded integer correction, of Euclidean norm less than eight. All $`x+V_i`$ lie in the home square. Indeed the initial distance from its center is at most $`20\sqrt2\,r+1`$ and the subsequent changes have norm below $`20r+5`$.

Start at $x$. For $`i=0,\ldots,k-1`$ do the following at level $`-\sigma i`$.

1. From $`A^{-\sigma i}(x+V_i)`$ translate by $`c_i e`$, reaching $`A^{-\sigma i}(x+V_{i+1})`$.
2. Apply $`A^{-\sigma}`$, reaching $`A^{-\sigma(i+1)}(x+V_{i+1})`$.

From the last level use $k$ applications of $`A^\sigma`$ to return to $`x+V_k`$, then apply the bounded correction. All formulas reduce modulo $s$. Unit translations require just two of the allowed moves by [the shear identity](transfer.md#placement-through-a-final-constant-change-of-scale). The level sets need only contain the **starts** of these bounded-length operations.

## Counting every visit

First count the starts of the operations above, counting the translation and the change of level separately. Include starts of the return moves and the final correction. For a fixed physical point, (12) determines at most one level $j$. Applying $`A^{-j}`$ recovers at most one point of $U$ and its home square. For each of eight move types and each of the four operation types, the level fixes the step in the corresponding leg. The recovered point is $`x+V_i`$, $`x+V_{i+1}`$ or $`x+V_k`$.

Its transverse coordinate relative to $o$ differs from $`20b_0`$ by less than five, by the rounding and geometric series bounds. Thus it determines $`b_0`$ uniquely. There are at most two changes $n$ on that row or column. For each, the digits and partial displacement are fixed independently of the changing coordinate. Subtracting the partial displacement recovers $x$, hence the source. This proves a constant bound for operation starts, including the return leg.

Finally each operation uses one of finitely many words of bounded length, independent of $r$. For a fixed word and prefix the map from its starting point is a permutation, so the bound on starts gives a constant bound on all visits, including intermediate steps of the shear implementations. This proves (11) with the promised traffic control.
