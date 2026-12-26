# Bounded span at each scope suffices

TIMING · `rep-dec25/cr-branch` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate extension to structured DAGs

**Claim for circuits.** Consider a smooth monotone structured-decomposable Boolean circuit with $S$ edges, binary products and nonnegative rational singleton tables and weights of bit size at most $B$. At each distinct scope, take the real span of the functions of **all** gates of that scope. Let $`k\ge1`$ bound these dimensions. There is an exact sum of compatible real squares of total expanded edge size

```math
[(S+2)(B+1)]^{O(k^3)} . \qquad (1)
```

In particular the number of gates per scope can grow polynomially while the required span stays fixed. The target may use a different common tree. At the end we give a version using only the table on a tree, which includes all polynomial-bit nonnegative Boolean tables whose edge flattenings have real rank at most two on one tree.

The extra issue relative to [fixed bonds](branch.md) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a` is that rebalancing can expose a **linear map** whose full array has very high dimension. Restricting its input to a small span still leaves signed coefficients. We give a rule that controls them by nonnegativity on specified cones. Everything here concerns exact representation size, with the same Boolean singleton and explicit self-product conventions as the fixed-bond proof.

## Input as a tree of positive maps

We first prove the bound $`[(n+r+2)(B+1)]^{O(k^3)}`$ in a slightly broader model on a full binary tree with $n$ bits. At every node let the actual message be a vector of at most $r$ coordinates. Let $U$ be its linear span over the local inputs, of dimension at most $k$. Use the cone

```math
C=U\cap\mathbb R_{\ge0}^{r_v}
```

where $`r_v`$ is the local number of coordinates. Assume all actual messages are nonnegative. A local bilinear update maps the two child spaces to the parent space, and their two cones into the parent cone. It admits a rational array in the ambient coordinates with entries of at most $B$ bits, **possibly signed**. Leaf entries have the same bit bound. The root is a scalar. If a whole node vector is identically zero, bilinearity gives the zero output, so assume otherwise. In particular each actual cone spans its space.

The circuit claim follows from this model by grouping by scope. For the usual tree and circuit correspondence see [Quist et al., Theorems 3–4](https://arxiv.org/pdf/2605.00106v1#page=6). Here use the outputs of all gates at a scope as its vector. Expand sums on that scope into linear combinations of the product gates there. At singleton scopes evaluate the given tables and sums. Each nonsingleton product uses one index from each of two common child scopes. Hence the update is bilinear with nonnegative coefficients. The image of the child spans belongs to the parent span by bilinearity and independent choice of both subtree inputs. At the root keep the desired scalar. There are at most $`S+1`$ reachable gates, counting the output. The linear expansions have polynomial bit length in $S,B$. Each path uses a parameter location at most once, the product of the denominators clears every term, and there are at most $`2^S`$ paths. The bound in the broader model therefore implies (1). Gate spans can be determined by keeping bases of actual rows bottom up, selecting independent images of child basis pairs at each step.

## Balancing with restricted interfaces

At each original edge choose one nonzero generator per extreme ray of $C$. There are at most $`(r+1)^k`$ and they can have bit length polynomial in $`n,r,B`$. Here are details.

* Each actual vector has polynomial bit length. Expand over hidden labels. At most $`r^{2n}`$ terms occur, each using each local table at most once. All rational denominators are cleared by the product over the polynomially many table positions, including with signed coefficients. Thus $U$ has a basis of such vectors.
* Slice the cone by coordinate sum one. This is a bounded polytope since the coordinates are nonnegative. A vertex is specified in the chosen basis by this equation and at most $`k-1`$ independent active coordinate zeros. If they do not determine the point, move in both directions along a nonzero null vector until more coordinates vanish. Iteration writes every point as a convex combination of vertices. Counting the possible constraints gives the stated bound, and solving these linear systems by determinants gives the bit estimate.

Use the [matching contraction](branch.md#balance-before-increasing-powers) to get depth $`D=O(\log n)`$. Interpret each connected piece as a multilinear map from the spaces at its incoming boundary edges to the space at its single outgoing edge, or to the scalars if it contains the original root. With no inputs it is just a vector. It is nonnegative on the specified input cones. At each retained piece there are at most two boundary edges altogether.

Represent the map by its **values on tuples of ray generators**, in ordinary output coordinates. No incoming edge means just the output coordinates. The representation is injective because the generators span. It lies in a fixed linear subspace $V$ of dimension at most $`w=k^2`$, using the product of the dimensions over the boundary edges. Use the whole space of such multilinear maps in these coordinates. Their ambient coordinate count is at most

```math
R=(r+1)^{2k}.
```

Coordinatewise nonnegativity in $V$ is equivalent to positivity on all input cones, by multilinearity and the generator expansion. Joining two pieces composes their maps along the unique connecting edge. This operation is bilinear in the two maps and takes positive maps to positive maps. Pieces with no observed bit are fixed positive maps and can be absorbed linearly as before. This argument also covers a scalar-valued map with two incoming edges. There is no assumption that the composition extends to a nonnegative array on the two **ambient** orthants.

All positive entries of true messages on the balanced tree lie in $`[2^{-F},2^F]`$ for $`F=\mathrm{poly}(n,r,B)`$. Indeed each coordinate is a contraction of original tables with at most two rational test vectors. Use the same expansion and denominator bound as above, including only the selected test vectors. This estimate concerns the exact values, allowing cancellation in their computation.

## Rounding inside the subspace

Use the following parameters in the [local certificate](branch.md#a-local-certificate). The root still has $`h_0=1`$ and depth index $d$ starts at zero.

```math
p=2^{d+1},\quad A=\left\lceil R^{1/p}\right\rceil,\quad
L=8w,\quad h_{d+1}=h_d/(L A),\quad
M=8(2n-1)(2L)^D R .
```

Again $`\prod_{j\lt d} A_j\le2^d R`$, so $`h_{d+1}\ge1/M`$ at internal nodes. Keep the leaf labels exact. At each node form all candidates $`s=T(a,b)`$ obtained from the two finite sets of child labels using the balanced update on $V$. Each candidate is nonnegative and lies in the output subspace. Set $`\lambda=1+1/(4M)`$. Partition each positive dyadic band into $`4M`$ equal intervals, retaining zero separately. In each occupied vector box choose **one actual candidate** $`s'`$ and use the label $`f=\lambda s'`$. Then

```math
s\le f\le\lambda^2s\le(1+1/M)s,\qquad f\in V.
```

Within a subspace, if two vectors are ordered coordinatewise, their difference belongs to the nonnegative cone in that subspace. Hence the positive updates preserve the order in each argument when the other is nonnegative. Induction gives $`g\le s\le f\le(1+1/M)^{2n-1}g\le2g`$ for the true vector $g$ at an internal node. Charge one factor per retained internal node. In particular all labels have exactly the support of the true message. Independent coordinate rounding could have left the subspace.

There are at most $`N=(O(R M (F+1)))^{O(w)}`$ labels per node. The grid needs only $`O(M(F+1))`$ thresholds per coordinate in the occupied range, including a threshold separating zero. On the finite candidate set shift each threshold slightly as needed to separate the same bins with no point on the threshold. Restrict the resulting hyperplanes to $V$. In dimension $w$ at most $`\sum_{i=0}^w\binom{t}{i}`$ open regions result from $t$ hyperplanes. Adding a hyperplane splits at most as many regions as the previous ones induce on it, which proves the count inductively. Constant coordinate tests may be discarded. The boxes of the candidates therefore obey the stated bound.

## A signed mixed term with bounded coefficients

Consider a child label $a$. Restrict the child subspace to vectors zero wherever $a$ is zero. Divide the remaining coordinates by the respective positive $`a_i`$. In this relative coordinate space use a basis matrix, and select rows of maximum absolute square determinant of full rank. This is the classical maximum-volume interpolation argument, see [Mikhalev and Oseledets, Definition 1 and the following bound](https://arxiv.org/pdf/1502.07838#page=3). Inverting the selected block expresses every relative coordinate in terms of the selected ones with coefficients of modulus at most one. Indeed each coefficient is a determinant ratio with one row replaced. Undo the divisions. This gives at most $w$ vectors $`E_j`$ in the original subspace, with $`|E_j|\le a`$ entrywise. The zero subspace needs no vectors.

Let $`h=h_d`$. The true left and right messages can consequently be written

```math
g_L=a-\frac{h}{L A}\sum_j x_j E_j,\qquad
g_{R'}=b-\frac{h}{L A}\sum_k y_k F_k .
```

Here $`x_j,y_k`$ are the **selected** coordinates of the original scaled error vectors on the children. For example $`x_j=(1-g_{Lj}/a_j)/h_{d+1}`$ on a selected positive coordinate. The expansions are exact because the deviations belong to the restricted spaces. The child potentials still sum over **all** their coordinates.

Write $`s_i=T_i(a,b)`$. All four values $`T_i(a\pm E_j,b\pm F_k)`$ are nonnegative since the perturbed vectors lie in the cones. Taking the four signed averages bounds the absolute value of each of

```math
T_i(E_j,b),\qquad T_i(a,F_k),\qquad T_i(E_j,F_k)
```

by $`s_i`$. For a linear term alone the two signs suffice. This is the key use of positivity on the cones. Positivity only on actual observed inputs would not justify the perturbations.

For $`f_i\gt0`$ the scaled parent error times $A$ is exactly

```math
\begin{aligned}
u_i&=\frac{A}{h}(1-s_i/f_i)
+\sum_j \frac{T_i(E_j,b)}{L f_i}x_j
+\sum_k \frac{T_i(a,F_k)}{L f_i}y_k\\[0pt]
&\quad-\sum_{j,k}\frac{h\,T_i(E_j,F_k)}{L^2 A f_i}x_jy_k .
\end{aligned}
```

At a zero row use $`u_i=0`$ and all zero coefficients. The constant coefficient $`d_i`$ is nonnegative and at most $`A/(hM)\le1/L\le1/8`$. The absolute coefficients of the two linear lists have total at most $`w/L=1/8`$ **each**, and those of the mixed list total at most $`w^2/L^2=1/64`$ since $`h\le1`$. Move every sign into its observation and fill out the weights to one with a zero observation.

Now apply [the dyadic gap](branch.md#proof-of-3) to that mean. Write $`l_{ij},r_{ik},m_{ijk}`$ for the absolute linear and mixed coefficients. Even powers erase the signs. The only remaining operations inside each row are

```math
z+(z-1)^2/2=(1+z^2)/2,\qquad
z t+(z-t)^2/2=(z^2+t^2)/2,
```

applied with $`z=x_j^p`$ or $`y_k^p`$ and $`t=y_k^p`$, weighted by the corresponding coefficients. After scaling by $`\rho=A^{-p}`$ and summing over the rows, the constant on the right is

```math
b_0=\rho\sum_i\left(d_i+\tfrac12\sum_j l_{ij}+\tfrac12\sum_k r_{ik}\right)\le1/4 .
```

The coefficient of $`x_j^{2p}`$ is $`\rho(\sum_i l_{ij}+\sum_{i,k}m_{ijk})/2\le(1/8+1/64)/2`$ and likewise for the right child. Here $`\rho R\le1`$. Unselected child coordinates have coefficient zero. Use exactly the same nonnegative slack squares to raise the constant to one half and each child coefficient to one quarter. This proves

```math
E_v=\tfrac14(E_L+E_{R'})+\text{sum of local weighted squares},
\qquad E_v=1-\sum_i X_{vi}^p .
```

The same root identity gives the output list on one balanced tree. The proof handles simultaneous errors at both children, including when both mixed coefficients and interpolation coefficients have either sign.

## Edge accounting

Choose linear coordinates of dimension at most $w$ in each balanced subspace. The exact update in these coordinates remains bilinear. Each local amplitude is still of degree at most $p$ in each child after fixing its two labels, since the selected errors are affine forms. Thus store $`W=N(2^{D+1}+1)^w`$ label-masked monomial entries per node as an upper bound. There are $`O(nR^3(D+1))`$ amplitude slots because $`w\le R`$. Build and square as in [the single shared witness](branch.md#the-single-shared-witness). Even with a fresh copy per self-product the result has

```math
O\big(nR^3(D+1)(n^2 W^6+1)\big)
```

edges. With $`Z=n+r+B+2`$, the bounds $`R\le Z^{O(k)}`$, $`D=O(\log n)`$, $`M\le Z^{O(k)}`$ and $`F\le Z^{O(1)}`$ give $`W\le Z^{O(k^3)}`$. This proves the stated exponent and hence (1). The subspaces, coefficient tables, labels and sums are chosen for the given source. The statement is about exact edge count.

## An intrinsic sufficient condition on the table

Let a nonnegative table $P$ on $n$ bits have polynomial-bit rational entries. On some binary tree consider the flattening with subtree assignments as rows at each nonroot edge. Suppose its ordinary rank is bounded by a fixed $k$ and the cone generated by its rows has at most polynomially many extreme rays at each edge. Then $P$ has polynomial total expanded edge size in the target model. This is an existence criterion on a finite table. It does not promise a fast test from a succinct description of that table.

To see this, carry each actual row as the message, representing its space by at most $k$ independent column coordinates. Two child rows determine the parent row by a bilinear map on their spans. Indeed any linear relation among left rows holds at every fixed right assignment and exterior assignment. Hence it holds among the corresponding parent rows for that right assignment. The same holds on the other side. This makes bilinear extension from the generating pairs well defined. It takes the two cones generated by the rows into the parent row cone, by nonnegative combination. Use the scalar output as the root.

Here are the details for the coordinate presentation required by the theorem. Work in the row span of dimension $s$, with independent column coordinates. The cone is pointed because the original rows are nonnegative and the restriction to these coordinates is injective. Choose one actual row on each extreme ray. These generate the cone by normalizing nonzero rows to coordinate sum one and taking the vertices of their convex hull. Use the cone's dual, consisting of linear forms nonnegative on the chosen generators. Its slice at value one on their sum is bounded. Otherwise normalizing an unbounded sequence would give a nonzero limiting direction nonnegative on each generator and zero on their sum, impossible since they span. The slice is defined by one equality and one inequality per generator. As above it is generated by vertices, each determined by that equality and $`s-1`$ independent zero evaluations. With polynomially many rays and fixed $s$ there are polynomially many such vertices. The dual inequalities they supply characterize the original cone by finite-dimensional separation from a closed convex cone. The original cone is closed since the normalized base is compact and avoids zero.

Map the row space to the vector of these dual evaluations. The map is injective by pointedness. Its image intersects the nonnegative orthant exactly in the image of the original cone. Determinants in dimension at most $k$ give polynomial-bit rational forms. At any merge choose actual child row bases in the new coordinates. Their products map to the corresponding new parent rows. Solving for basis coefficients by nonsingular coordinate minors gives a rational ambient bilinear extension with polynomial bit size. The previous theorem now applies. If the whole table vanishes, use a zero output directly.

In dimension at most two the normalized row base is a point or a segment, so the ray condition is automatic. At rank three it can fail. Split two binary integers $a,b$ of the same bit length into separate subtrees and use $`P=(a-b)^2`$. On any cut the difference is an additive sum of the two sides, so every rank is at most three. At the displayed split each row vanishes at its own column and every other row is positive there. Thus every row is extreme, giving exponentially many rays. The law nevertheless has one small square by computing the signed linear form on a common tree. The example shows why this sufficient condition does not follow from ordinary rank alone.

## A control for the signed join

Take a three-dimensional space in four coordinates $`(a+x,a-x,a+y,a-y)`$. Its cone has $`a\ge |x|,|y|`$, meaning both bounds hold. Use a second copy $`(b+u,b-u,b+v,b-v)`$. The bilinear form

```math
T=2ab+x(u+v)+y(u-v)
```

is nonnegative on these cones because $`|u+v|+|u-v|=2\max(|u|,|v|)`$. It is exactly evaluation against an element of the dual cone. Testing that functional on the four rays $`(1,\pm1,\pm1)`$ in the first space gives twice the four coordinates in the second, in some order. This is the type of join created by attaching a piece to a hole.

No nonnegative linear combination of products of one displayed coordinate per side equals $T$. In any such combination the sum of the absolute coefficients of $`xu,xv,yu,yv`$ is at most the coefficient of $`ab`$, by the triangle inequality on each generator. Here the two quantities are four and two. Also increasing just the first displayed coordinate breaks the equality of the two pair sums, explaining the need to stay in the subspace during rounding.

For comparison, [Benvenuti and Farina, Theorem 2](https://sites.math.rutgers.edu/~sussmann/papers/res-farina-tutorial-positive-realization.pdf#page=3) uses invariant polyhedral cones for a linear positive realization problem. Our composition is bilinear, permits signed interpolation on restricted spaces and pays for the full list of real squares. The [local phase test](../cr-joint/tree.md) at `bc12278a56a5aae5db7c9d7782b2d949dc588582` and the [bilinear norm obstruction](../cr-build/defect.md) at `9c79bbde58e6ae68cf9070860b9518946ee1fc87` restrict different choices of the amplitudes. The result here leaves unrestricted growing span open.

## Verification

[Lean](Cone.lean) checks the four-corner bound, the scaled expansion after collecting the linear and mixed contributions, the two square-completion identities, and the control's nonnegativity. All five axiom reports list `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Python](cone.py) takes the maximum determinant after imposing zero coordinates in the example. It tests 1,156 exact joins at powers two through 16, including 228 nominal zeros and 224 cases with negative interpolation contributions to the update. It also checks loss of subspace membership under a single-coordinate change. These are local controls. The subspace construction, cone tests, cost bounds and table corollary are hand proofs awaiting independent review. Priority is open.

```sh
python3 -B "$T/cone.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Cone.lean")
node graph/github_math.cjs "$T/cone.md"
```
