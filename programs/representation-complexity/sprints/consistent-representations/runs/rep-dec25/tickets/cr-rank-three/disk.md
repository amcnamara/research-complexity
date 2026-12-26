# A disk criterion for signed rank-three trees

TIMING · `rep-dec25/cr-rank-three` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · positive sufficient condition

The [positive distance family](distance.md) at `bda708e36565056dd9aa37168fa884157225d7c5` requires large polyhedral descriptions in ordinary row space, even after tree redesign. Here is a criterion that passes that family and permits signed biaffine joins on arbitrarily deep trees. Its cost is $`O(n^2)`$ explicit edges with sharing. The [consecutive-root perturbation](gap.md) at `c809177849a5323a5af82f02323441a53622e187` rules out this criterion on any tree while still having a polynomial list. Thus both the extra reach and the limitation can occur under the monotone source promise.

## Test on the table

Give one binary tree on $n$ bits. Each nonroot node sends a point $`x=(x_1,x_2)`$ in the closed unit disk, meaning the three coordinates $`(1,x_1,x_2)`$ are available. Specify two points at each leaf, one per bit value. Each internal update $`F(x,y)`$ is affine in each child separately, with arbitrary real coefficients. Write $`\Delta(x)=1-\|x\|^2`$. Require the following polynomial identity at each update.

```math
\Delta(F(x,y)) =
\sum_i B_i(x,y)^2 + H(y)\Delta(x)+K(x)\Delta(y) . \qquad (1)
```

The $`B_i`$ are biaffine. The two multipliers are sums of squares of affine functions of the indicated child. This is a fixed-size positive semidefinite feasibility test for a given update. Use Gram matrices on the nine products of coordinates including the two constant coordinates, and on the two sets of three coordinates. Matching coefficients suffices. One may take at most nine local squares and three squares per multiplier by real matrix factorization. In particular (1) preserves the disk. No division by a state value is needed, even on the boundary.

The root may use a linear readout with a constant term on one final disk update, or **any** biaffine scalar readout nonnegative throughout the product of the two disks. Allow an additional scalar factor equal to a product of nonnegative singleton functions. Test equality with the desired table. Without the additional factor, the functions below each edge involved in the output span at most the constant and the two coordinates. The factor multiplies this whole span by its local part. Thus all edge ranks are at most three on this tree.

This is a sufficient condition on an ordinary representation. It does not prescribe a vector of target amplitudes. For example, when starting with a rank-three table, one can take a basis of its edge functions, express joins by products of child bases, and seek such coordinates. The inclusion in the product of child spaces follows by fixing the exterior, expanding in a basis on the left child and taking the coefficients by linear combinations of evaluations there. Each coefficient lies in the right child's space. A basis change alone need not supply the constant function. The test also permits completing smaller spaces by extra coordinates. For supplied data on a monotone circuit's tree, exact equality can be checked by propagating spans of simultaneous source and test message pairs. At leaves take both assignments, and at joins span the images of all pairs of child basis vectors by the two bilinear updates in parallel. The scalar difference must vanish on the resulting root span. If a singleton factor is used multiply each leaf's three coordinates by that factor, propagating all three homogeneously. There is no inference that a suitable set of coordinates always exists or can be efficiently located.

## Propagate one local correction at a time

At a leaf take a singleton table of square roots of the two possible defects. At an update start a new group for each $`B_i`$, padded with three zeros. Transport each existing four-component group from the left by multiplying it as a quaternion by the three affine functions for $`H(y)`$, padded to four. Transport those from the right using $`K(x)`$. The four-square identity says the transported group's squared length is the old squared length times the multiplier. This is the classical norm composition used also in [the earlier product construction](../cr-build/lift.md) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. The groups from the two children concatenate, since (1) has no product of the two child defects. Induction gives the precise squared length $`\Delta`$ and at most one group per leaf and nine per join. This holds even on a path.

For a final affine readout $`c+d\cdot x`$ with $`c\ge\|d\|`$, return zero if $`c=0`$. Otherwise use

```math
2c(c+d\cdot x)=\|cx+d\|^2+c^2\Delta(x)+(c^2-\|d\|^2).
```

All scalings of square lists use square roots of nonnegative constants. If the singleton factor is present, multiply every singleton occurrence in each final amplitude by the corresponding square root. Decomposability and smoothness ensure it appears once per input variable in each monomial.

A single group's computation has boundedly many gates and edges per scope. Below its starting point use the three ordinary coordinates. Along the path from there to the root carry four coordinates by bilinear operations with the sibling's three. Constants on a scope are products of singleton ones. Each scalar amplitude thus has $`O(n)`$ edges, and its explicit paired self-product still has $`O(n)`$, since products of two constant-size local gate sets have constant size. There are $`O(n)`$ scalar outputs for the affine readout. Even separate compilation costs $`O(n^2)`$ including the sum.

## Arbitrary nonnegative root pairing

Put

```math
R(x)=\frac12\begin{pmatrix}1+x_1&x_2\\ x_2&1-x_1\end{pmatrix}.
```

A biaffine $`h(x,y)`$ nonnegative on both disks can be written as a sum of at most four terms

```math
\mathrm{tr}(A R(x) A^\top R(y)), \qquad A\in\mathbb R^{2\times2}. \qquad (2)
```

Indeed write $`h(x,y)=\mathrm{tr}(M(x)R(y))`$ for an affine real symmetric matrix $`M(x)`$. If the coefficients of $`1,y_1,y_2`$ are $`a,b,c`$, its diagonal is $`a+b,a-b`$ and the off-diagonal is $c$. Testing unit $y$ tests every real rank-one trace-one projector, so $`M(x)`$ is positive semidefinite on the disk. On $`x=(\cos\theta,\sin\theta)`$ use [Dritschel and Rovnyak, Theorem 2.1](https://arxiv.org/pdf/0903.3639#page=4). This positive semidefinite matrix Laurent polynomial has degree at most one, so equals $`P^*P`$ there with $`P=P_0+e^{i\theta}P_1`$. Multiply $P$ by $`e^{-i\theta/2}`$. Its real and imaginary rows are linear in $`u=(\cos(\theta/2),\sin(\theta/2))`$. Taking real parts of the Gram matrix gives $`M(x)=\sum Auu^\top A^\top`$ for at most four real matrices. Since $`uu^\top=R(x)`$, affine extension gives (2) on the whole disk. The factorization allows singularities.

Let $`X=2R(x), Y=2R(y)`$. Then $`4R(x)=X^2+\Delta(x)I`$, and similarly on the right. Sixteen times (2) equals

```math
\|YAX\|_F^2
+\Delta(x)\|YA\|_F^2
+\Delta(y)\|AX\|_F^2
+\Delta(x)\Delta(y)\|A\|_F^2 .
```

Use the earlier two defect lists on their respective subtrees. The final product pairs their scalar entries by Cartesian product **at the root only**. Thus there are $`O(n^2)`$ outputs and separate copies cost $`O(n^3)`$ edges after squaring. With sharing, compile each half's individual entries once at $`O(n^2)`$ total edges. A root product's self-pair needs only the two corresponding self-pairs below, hence constant additional edges per pair. The other terms use the same lists and bounded-size coordinate sets at the root. This gives $`O(n^2)`$ total edges with the shared cache, including the final sum, under the [explicit multiplication convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`. Every term uses a single common tree.

## A whole class that passes the local test

Suppose $`F(x,y)=A(y)x`$, with a real affine matrix $`A(y)`$ of operator norm at most one for every $y$ in the disk. There is **always** a certificate (1). The matrix

```math
Q(y)=I-A(y)^\top A(y)
```

is positive semidefinite on the unit circle, where its Laurent degree is at most two. The same [operator Fejér–Riesz theorem](https://arxiv.org/pdf/0903.3639#page=4) gives a factor of degree at most two there. Multiplying by $`e^{-i\theta}`$ centers the frequencies at zero. Taking real and imaginary rows now gives real affine rows in $`y=(\cos\theta,\sin\theta)`$. Stack them in $`B(y)`$. Then

```math
Q(y)=B(y)^\top B(y)+\Delta(y)C
```

for a constant real symmetric $C$. Each quadratic entry of the difference vanishes on the circle, hence is a multiple of $`1-\|y\|^2`$, as can be seen by comparing its five Fourier coefficients. Compare the coefficient of $`y_1^2`$ in the full identity. It gives $`C=A_1^\top A_1+B_1^\top B_1`$ with subscripts denoting the linear coefficients. Thus $C$ is positive semidefinite and

```math
\Delta(F(x,y))=\Delta(x)+\|B(y)x\|^2+(x^\top C x)\Delta(y).
```

The same holds with the children exchanged. Constant maps into the disk pass. The passing class is convex. For $`F=\sum_j p_jF_j`$ with nonnegative constant weights of sum one, add the weighted certificates and the local squares $`\sum_j p_j\|F_j-F\|^2`$. The Gram sizes stay bounded by combining like monomials.

## A genuinely biaffine example beyond those convex mixtures

Take $`x=(1-p,a)`$, $`y=(1-q,b)`$. For $`0\lt t\le1/9`$ set

```math
F(x,y)=(1-t(p+q+ab),\sqrt t(a+b)),\qquad
W(p,a)=t-3t^2/2+(3t^2/2)((p+1)^2+a^2).
```

An exact certificate is

```math
\begin{aligned}
\Delta(F)&=W(q,b)\Delta(x)+W(p,a)\Delta(y)\\[0pt]
&\quad +(t-9t^2)(p^2+q^2)+6t^2(p-q)^2\\[0pt]
&\quad +t^2((p-q)^2+(p-ab)^2+(q-ab)^2)\\[0pt]
&\quad +3t^2((pq)^2+(pb)^2+(qa)^2).
\end{aligned}
```

All coefficients are nonnegative. At $`t=1/16`$ the first coordinate at the origin requires weight at least $`1-2t`$ on constant maps in any convex mixture of the preceding type. The linear coefficient from $a$ to the second coordinate has size $`\sqrt t\gt2t`$, exceeding the available weight for nonconstant contractions.

This certifies $`1+T D^2`$ for **any** additive real form $D$ in the bits and $`T\gt0`$. Give each leaf a positive share of $`1/T`$, and write $`w_v`$ for the sum of shares below a node, $`D_v`$ for its partial sum. Use $`c_v=16^{\mathrm{depth}(v)}c`$ with root depth zero. Send

```math
x_v=(1-c_v(D_v^2+w_v),\sqrt{2c_v}\,D_v).
```

Choose $`c\gt0`$ sufficiently small that both entries of each leaf table of points are in the disk. Indeed the defect is $`2c_v w_v-c_v^2(D_v^2+w_v)^2`$. The displayed join at $`t=1/16`$ gives exactly the parent message since the two child scales are both $`16c_v`$. At the root take $`(T/c)(1-x_1)`$. The direct two-component construction is cheaper in output count on this special case. Here it shows the disk criterion reaches instances where every small polyhedral quotient fails. The perturbed table of [the joint-rank example](gap.md#lifts-with-inequalities-and-signed-coordinates) cannot pass this disk test even with another tree or the additional singleton factor. Its positivity forces that factor to be positive on all inputs. Include the local accumulated factor as a nonnegative scalar variable beside a disk message. All fixed-column readouts are then nonnegative polynomials of degree at most two on a domain of constant description, contradicting (3) there for large $n$.

## Checks

[Lean](Disk.lean) verifies four-square composition, the affine readout, the polynomial certificate with $`t=s^2`$, the addition update and the leaf defect. The five axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. [Python](disk.py) propagates all correction groups through 256 seven-bit cases on a path and a balanced tree, using rational coefficients and $`\sqrt{87}`$ in the quaternion weights. All 61 groups per case give the target squared length. Another 500 exact tests cover the trace expansion at the root and an affine matrix join given by averaging the identity with complex multiplication. The operator theorem is an external input. The Gram arguments, circuit conversion, applicability tests and size counts are hand proofs, without independent review. Priority is open.

```sh
python3 -B "$T/disk.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Disk.lean")
node graph/github_math.cjs "$T/disk.md"
```
