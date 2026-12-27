# Perfect matching parity as an equivalent test

The [remaining rank question](proof.md) has a formulation using only combinatorial choices of edges. Let $J$ be a simple bipartite graph on two sides of size $s$ with a perfect matching. Order the rows and columns by any one such matching so that its biadjacency $A$ has a diagonal of ones. Define

* $`b(A)=s-\mathrm{rank}_2 A`$.
* $`d(A)`$ is the fewest edges one must require in a perfect matching so that the number of perfect matchings containing all the required edges is odd. The empty requirement is allowed.
* A signing $B$ assigns an integer $`1`$ or $`-1`$ at each one of $A$, leaving other entries zero. Write $`v_2`$ for the exponent of two dividing an integer, with $`v_2(0)=+\infty`$.

**Candidate identities and bounds.** With $`\mathcal B`$ ranging over partitions of the matched index set,

```math
\begin{aligned}
b(A)&\le d(A)=\min_B v_2(\det B)
\le\max_{\mathcal B}\sum_{I\in\mathcal B} b(A_{I,I}),\\[0pt]
\lceil d(A)/2\rceil&\le \min_B v_2(\mathrm{per}\,B)\le d(A).
\end{aligned} \qquad (1)
```

Consequently the unrestricted physical lower bound is equivalent to each of the following assertions for all such **subcubic** graphs with $m$ edges and girth at least $g$.

1. Some $`O(m/g)`$ edges suffice to leave an odd number of perfect matchings.
2. There is a signing whose determinant has order $`O(m/g)`$ at two.
3. There is a signing whose permanent has order $`O(m/g)`$ at two.

Indeed a bound on $b$ on all these graphs also applies to the union of the diagonal blocks, which has at most $m$ edges, still has a perfect matching, and has girth at least $g$. Conversely a bound on any of the three quantities bounds $b$. A rectangular graph can be restricted to the endpoints of a maximum matching without reducing its deficit. Apply the [equivalence](proof.md). In particular the maximum of $d$ over balanced subgraphs with a perfect matching equals the maximum of the binary matching deficit over all subgraphs of a given bipartite graph. No asymptotic bound on these maxima is assumed here.

## Forcing and weighted choices

The parity of the number of perfect matchings containing a given partial matching is the binary determinant after deleting its rows and columns. Thus $`b(A)\le d(A)`$. Another description of $d$ is the minimum cost of a basis taking exactly one option for every column $j$. Options for $j$ are the original binary column $`A_j`$ at cost zero and each unit vector $`e_i`$ with $`A_{ij}=1`$ at cost one. Invertibility with the chosen unit columns says exactly that the forced positions form a partial matching with invertible complement. Equivalently $d$ is the least degree of a polynomial over the binary field in edge indicators whose sum over perfect matchings is one, since monomials require specified edges.

We give the needed weighted intersection argument for completeness. The general context is the [matroid intersection polytope, Section 6.3](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=6). Choose positive integer prices $`\lambda_j`$ on the columns. Give each option weight its column price minus its cost. Write $`E_\ell`$ for options of weight at least $`\ell`$ and $`r(E_\ell)`$ for their binary rank. The largest weight of a basis without column restrictions is $`\sum_{\ell\ge1} r(E_\ell)`$. Indeed a basis has at most that many elements at or above each level and the greedy basis attains all these bounds. Hence

```math
d(A)\ge\sum_j\lambda_j-\sum_{\ell\ge1}r(E_\ell).
\qquad (2)
```

Some prices give equality. Start with all prices one. At each weight $`\ell\ge0`$ project its options modulo the span of all strictly heavier options, and use independent direct summands for the different levels. A basis of this new list is exactly a maximum-weight basis of the original, by the same cumulative rank counts. The total projected rank is $s$ since the unit options include a perfect matching.

If a basis of this list uses one option per column, (2) is tight. Otherwise there is a set $S$ of columns whose options have projected rank less than $`|S|`$. This follows from [the vector intersection argument](rounds.md#the-partition-used-for-fixing-selectors), using the projected vectors and the unit vector of each column on the option set. Indeed take the columns having no options on the second side of a deficient partition. The rank of the unit vectors on the second side counts all other columns. So the projected rank on the first side is strictly smaller than the number of columns taken.

Raise the prices on $S$ by one. For each $`\ell\ge0`$, the rank increase at threshold $`\ell+1`$ is exactly the rank of the old weight-$`\ell`$ options of $S$ modulo the heavier options. The total increase is their projected rank, strictly below $`|S|`$. Thus the integer right side of (2) increases by at least one. It is bounded by $`d(A)\le s`$, so the process must reach equality. No algorithmic efficiency assumption is used.

## Scaling the signed matrix

For prices giving equality let $`t_i=\max_{j:A_{ij}=1}\lambda_j`$. Write $`I_\ell=\{i:t_i=\ell\}`$ and $`J_\ell=\{j:\lambda_j=\ell\}`$. The available unit vectors at threshold $`\ell\ge1`$ are exactly those in rows with $`t_i\gt\ell`$. After quotienting by them the remaining span at this threshold is the column span of $`A_{I_\ell,J_\ell}`$, since columns of higher price vanish there. Therefore

```math
d(A)=s+\sum_j\lambda_j-\sum_i t_i
-\sum_{\ell\ge1}\mathrm{rank}_2 A_{I_\ell,J_\ell}.
\qquad (3)
```

For any signing, scale row $i$ by $`2^{t_i}`$ and column $j$ by $`2^{-\lambda_j}`$. All entries remain integers. Modulo two this matrix consists of the rectangular blocks $`A_{I_\ell,J_\ell}`$ on disjoint rows and columns. An integer square matrix of binary rank $r$ has determinant divisible by $`2^{s-r}`$. Use row swaps and additions to make $`s-r`$ rows even. Undoing the scaling now gives $`v_2(\det B)\ge d(A)`$ by (3).

Choose $`d(A)`$ required edges leaving an odd count. Take the iterated difference of the signed determinant as each of these positions switches between $`1`$ and $`-1`$, keeping all others positive. Only permutations using all the required positions survive. The result is $`\pm 2^{d(A)}`$ times the odd complementary determinant. At least one signing must therefore attain the lower bound.

Since the reference matching is diagonal, $`t_i\ge\lambda_i`$. In passing from each principal block on $`J_\ell`$ to the corresponding rectangular block, the rank can decrease by at most the number of its indices where $`t_i\gt\lambda_i`$. Summed over the levels, this is at most $`\sum_i(t_i-\lambda_i)`$. Substitution into (3) gives the upper bound by the partition into nonempty $`J_\ell`$.

## Signed permanent

The same iterated difference gives the upper bound for the permanent. For the lower bound write each permanent term as a determinant term times the sign of its permutation. The latter sign is the product of $`1-2x_e x_f`$ over inversion pairs of positions, where $x$ is the incidence vector of the permutation. Select $j$ nonconstant factors in expanding this product. Their union requires at most $`2j`$ edges. The sum of determinant terms using all those edges is zero for incompatible requirements. Otherwise it is, up to sign, the complementary signed determinant. Forcing these edges reduces the remaining $d$ by at most their number since any further requirement can be appended. Hence the contribution has order at least

```math
j+\max(d(A)-2j,0)\ \ge\ \lceil d(A)/2\rceil .
```

This proves (1).

## Scope of the parity test

**Single matrices can differ.** Take a block upper triangular matrix with two-by-two all-one blocks on the diagonal and one entry equal to one between each consecutive pair of blocks immediately above the diagonal. Use the same first row and first column inside each such off-diagonal block. For $l$ blocks the binary nullity is one. Subtracting the second row of each block from the first forces the first coordinate of each later block to vanish, and the two coordinates within each block must agree. But every perfect matching stays within diagonal blocks, so $`d=l`$. The upper bound by a partition is relevant even in maximum degree three.

**A shortcut with cycle counts fails.** Relative to the reference matching let $c$ count nontrivial cycles of the permutation specifying another matching. There are at most $`m/g`$, since their alternating cycles are disjoint. The parity of $c$ is the parity of the number of moved indices plus the inversion number. It is a binary polynomial of degree at most two in the matching indicators. If always $`c\le1`$ this already gives $`d\le2`$ by isolating the reference matching. It might seem possible to test the next digit at bounded degree too.

For a counterexample to this digit claim take $l\ge3$ layers, cyclically ordered, with three indices per layer. Include the diagonal and from each row of one layer include entries to the same index and its cyclic successor in the next layer. This is simple cubic bipartite. Consider just those perfect matchings using only forward entries, choosing either all same-index or all successor entries independently at each layer. All edge indicators are affine functions of the $l$ choices. After one circuit the three indices are shifted by the sum of these choices modulo three. Thus $c$ is three for zero residue and one otherwise. The second binary digit equals the indicator of zero residue.

That indicator has binary polynomial degree at least $`l-1`$. Its coefficient on any nonempty set of $j$ variables is the parity of the number of subsets of this set of size divisible by three, by summing its values over the corresponding subcube. With $`\omega`$ a primitive cube root in $`\mathbb F_4`$ this parity equals $`(1+\omega)^j+(1+\omega^2)^j`$, which is one precisely for $`3\nmid j`$. Restriction to these matchings shows unbounded degree for the digit even though all nontrivial permutation cycles move forward and at most three can occur in any matching. The graph has a six-cycle between each consecutive pair of layers. The example rules out this digit shortcut, leaving open the desired $`O(m/g)`$ bound on the minimum degree for an odd sum.

## Checks and comparison

[Carlson and coauthors, Theorem 6](https://karthik.ise.illinois.edu/pubs/symmetric-matrix-signings.pdf#page=5) characterize existence of a nonsingular symmetric signing by a perfect 2-matching. On the bipartite symmetric adjacency this detects existence of a perfect matching, with determinant up to sign the square of the signed biadjacency determinant. Here the question concerns the **minimum divisibility** over such signings and its relation to forcing parity in the original graph. The weighted argument and determinant calculations above are hand proofs. Priority is open.

[parity.py](parity.py) checks all 1,768 diagonal-one subcubic binary matrices of orders one through four. It enumerates perfect matching subsets, all signings modulo vertex flips along a spanning forest, and all partitions of the matched indices. It checks (1). The minimum $d$ exceeded $b$ in 24 matrices and fell strictly below the best partition bound in 462. The minimum signed permanent order fell below $b$ in 41 cases. The code also expands the second-digit function on Boolean cubes of lengths one through fifteen.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/parity.py
```
