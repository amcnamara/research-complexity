# How small regions of the fixed host split

Here is the geometric property of [this sequence](test.md) used in the obstruction. Write $`R=\lfloor\sqrt{h/C}\rfloor`$ and use binary logarithms. At most $`O(h^{5/8})`$ physical vertices are exceptional. A connected subgraph $X$ containing a nonexceptional vertex and having intrinsic diameter at most $`\gamma\log R`$ satisfies the following statement, for a fixed $`\gamma\gt0`$ and large enough $R$.

**Partition lemma.** For every integer $`d\ge1`$ there is a partition of $`V(X)`$ into parts of size at most $`K_0 2^{K_1 d}`$ crossing at most $`K_2 |V(X)|/d`$ edges of $X$. All constants are independent of the subgraph and the sizes. We give the proof, including why an arbitrary modulus works.

## Lifting a ball of moves

Project each vertex of the split host back to its point in $`(\mathbb Z/R)^2`$. A physical edge follows either a stay or at most seventeen unit affine moves, even if traversed backwards. The number of physical vertices per point is at most $`2C`$. Declare padding exceptional, costing $`O(R)`$ vertices by the choice of $R$.

Consider the affine maps $`z\mapsto Mz+w`$ over the integers obtained from at most $`k=\lfloor(\log R)/40\rfloor`$ moves. Product acts by composition, with successive moves multiplying on the left. There are fewer than $`8^{k+1}`$ distinct maps. Their entries, including translations, have absolute value at most $`3^k`$ by the row-sum bound on the homogeneous matrices. For two different maps, coincidence at a point modulo $R$ implies one nonzero affine scalar equation with coefficients bounded by $`2\cdot3^k\lt R`$. If it is a nonzero constant this cannot happen. Otherwise fix one coordinate and solve in a coordinate with nonzero coefficient $a$. There are at most $`\gcd(a,R)\le |a|`$ solutions. The number of points at which **any** such pair coincides is therefore at most

```math
8^{2k+2}\cdot 2\cdot 3^k R = O(R^{5/4}).
\qquad (5)
```

Declare vertices above these points exceptional. Maps that are equal over the integers count only once. The graph can have many short cycles.

From a nonexceptional root in $X$, give each vertex the integer affine map along a shortest path in $X$ from that root. Choose $`\gamma`$ small enough that $`17(\gamma\log R+1)\le k`$ eventually. For any edge multiply the map of its first endpoint by the edge word on the left. The product agrees at the root modulo $R$ with the map of the second endpoint, so they coincide over the integers by (5). At most $`2C`$ vertices have any one affine label, since the label at the root determines the physical point.

## The linear parts have a tree

Work modulo sign on the determinant-one linear parts. Use the matrices

```math
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
U=\begin{pmatrix}0&-1\\1&1\end{pmatrix}.
```

They have projective orders two and three. The two positive linear shears are $`SU,SU^2`$ modulo sign. There are no other relations needed in their generated projective group. Indeed any nonempty reduced word alternating nonidentity letters from the two cyclic groups is conjugate to a nontrivial single letter or, after cyclic rotation, a product of $`SU`$ and $`SU^2`$. To reduce matching end factors conjugate the first to the end, multiplying there, until the ends differ or only one letter remains. A nonempty product of the indicated positive shears has a positive off-diagonal entry and cannot be scalar.

Use a graph with vertices the right cosets $`\langle S\rangle g,\langle U\rangle g`$ of the two factors. For each projective group element $g$ put an edge joining its two cosets. It is connected since the factors generate. A cycle would give a nonempty reduced alternating relation by reading successive left multipliers. Hence this is a tree. Subdivide each edge at its midpoint and use that midpoint as the coordinate for $g$. A factor letter changes this coordinate by at most two edges. Across a physical edge the distance between midpoint coordinates is therefore at most 68.

Root the tree and choose a uniformly random residue modulo $d$. Cut tree edges whose deeper endpoint has depth in that residue. Each tree component has diameter at most $`2d`$ and at most $`O(2^{2d})`$ vertices by degree three. A physical edge has its linear coordinates separated with probability at most $`68/d`$ by a union bound on its tree path.

## Translation coordinates inside a tree component

Within each nonempty tree component of labels choose a reference linear part $`M_0`$. Right multiply all affine labels there by $`(M_0^{-1},0)`$. This preserves left moves within the component and makes the labels $`(L,w)`$ with $`L=M M_0^{-1}`$. Following the tree path expresses $L$ up to sign by at most $`2d`$ letters from $`S,U,U^{-1}`$. The sup row-sum norms of these letters and their inverses are at most two. Thus $`\|L^{-1}\|_\infty\le 2^{2d}`$.

Use the integer coordinate $`y=L^{-1}w`$. For an edge acting on the left by $`(P,u)`$, still within the component, the new coordinate satisfies

```math
y'=(PL)^{-1}(Pw+u)=y+(PL)^{-1}u,\qquad
\|y'-y\|_\infty\le 2^{2d}3^{17}.
\qquad (6)
```

In that component partition the integer plane into squares of side $`d\,2^{2d}3^{17}`$ with uniform random integer shifts in the two axes. The conditional probability of separating the two endpoints is at most $`2/d`$. Each final part has at most

```math
2C\cdot O(2^{2d})\cdot 2\cdot (d\,2^{2d}3^{17})^2
```

vertices. This counts both matrix signs and uses the fact that the normalized matrix and $y$ recover the affine label. The bound is exponential in $d$. Each edge crosses with probability at most $`70/d`$ and the graph has degree at most three. Taking a partition no worse than the mean proves the lemma.

Only the small subgraph is lifted. A partition of the entire finite torus with this guarantee would contradict its expansion.
