# Limits of an isolated distinct list

Use the [same notation](result.md). For $`x\in D`$ let $`\lambda(x)`$ be the minimum binary multilinear degree of a function that is one at $x$ and zero on $`D^c`$. Then
```math
\min_{x\in D}\lambda(x)=\mu,\qquad
\max_{x\in D}\lambda(x)=mw/2 .
```
Here $`\mu`$ is the sum of weights of the $m$ lightest labels. In particular the supervisor's submask cube has the **largest possible dimension** among all affine cubes with exactly one distinct list. The bound on $`\lambda`$ concerns one chosen distinct list. Requiring the function to be one on every distinct list gives the higher degree $mw$.

## A polynomial for one prescribed list

Let $S$ consist of the $m$ labels of a given distinct list $x$. Evaluate all squarefree monomials in $b$ bits on $S$. These evaluation vectors span all functions on $S$ because point indicators expand as sums of monomials. Order the masks $`A\subseteq\{0,\ldots,b-1\}`$ by the integer $`\sum_{j\in A}2^j`$. Greedily retain an evaluation vector when independent of those already retained.

The resulting family $U$ of $m$ masks is downward closed. If mask $A$ is skipped, its vector is a combination of earlier ones. Multiply the relation pointwise by the monomial on a disjoint mask $B$. For each earlier mask $`A'`$, the index of $`A'\cup B`$ is at most the sum of the two indices, strictly less than the index of $`A\cup B`$. Thus $`A\cup B`$ is skipped as well. See also the [downward-closed basis via shifting](https://arxiv.org/pdf/1511.08245v3#page=8).

On a variable list $z$, take the determinant over the binary field of the square evaluation matrix of order $m$ with rows the slots of $z$ and columns the chosen monomials. Repeated words give equal rows. At $x$ the matrix is invertible. The degree is at most $`\sum_{A\in U}|A|`$ by the determinant expansion. No determinant circuit is needed by the encoder.

The sum is the number of cube edges induced by $U$, because all immediate predecessors of each mask are present. A family with $a$ vertices induces at most $`a\log_2(a)/2`$ edges by [cube edge isoperimetry](https://arxiv.org/pdf/1909.10435#page=2). For a direct proof split on one coordinate, take the smaller fraction $`p\le1/2`$, and induct on the number of coordinates. At most $pa$ edges cross. The two inductive bounds sum to $`(a\log_2 a-a h(p))/2`$ with $h$ binary entropy. Concavity gives $`h(p)\ge2p`$ and covers the crossing edges. Empty sides contribute zero. At $`a=m`$ this proves $`\lambda(x)\le mw/2`$.

## Sharpness at both ends

On the submask cube of dimension $`mw/2`$, every such polynomial witnessing its unique distinct point restricts to a point indicator. That indicator has full degree on the cube. More generally, substitution of an affine embedding never raises binary degree. The same determinant witness at the unique surviving list therefore bounds the dimension of **any** such affine cube by $`mw/2`$.

For the other end, every polynomial vanishing on $`D^c`$ vanishes on the entire ball of radius $`\mu-1`$ about zero. If its degree were less than $`\mu`$ it would vanish identically. Choose $S$ to be the $m$ lightest labels, resolving ties arbitrarily. Their masks form a downward-closed set. Taking these same masks as the determinant columns gives a triangular matrix with diagonal ones when labels and masks are both sorted by weight. Each column tests containment of its mask in the row label. The resulting degree is at most $`\mu`$, proving equality for this list.

Thus both the low-weight cutoff in the interpolation argument and the dimension in the single-point argument are exact for their respective tests. This does not imply optimality of the depth bounds in [the main result](result.md).
