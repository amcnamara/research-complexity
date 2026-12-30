# What remains after fixing signs

**Signed obligation.** The rank at issue is joint over a partition of the physical labels. Local blocks may have arbitrary internal depth. This reduction keeps the effect of ties even if their signs are known in advance. It turns the triangular recurrence into a collection of fixed small linear spaces. The sampling bound uses these spaces without enumerating their local sign words.

## One family of prices

Use [the original grid and its winning pairs](../interval-entropy/boundary.md#the-orders-and-the-observations) at `c9f5c59c2a90e3ac56ef54a89448f1db48dac6a0`. One deterministic scalar acyclic graph of signed real affine operations and $`G`$ physical binary maxima works on all real prices up to any fixed finite uniform absolute error. Depth, coefficients, skips, sharing and redesign are unrestricted. Divide on rays to obtain the exact homogeneous graph on the same labels. The target is support of the correlation hull on $`n`$ bits in $`D=n(n+1)/2`$ coordinates.

Take $`t`$ selectors, $`p`$ left labels and $`q\ge2`$ right labels, $`t+p+q\le n`$. Put $`a=tp`$. Let $`u_{il}\in\{0,\ldots,q\}`$ be the number of right labels preceding left label $`l`$ at selector $`i`$, keeping right order fixed. For a $`p`$ by $`q`$ matrix $`X`$ put

```math
 A^j_{il}=\mathbf1\{u_{il}\lt j\},\quad
 B_{il}=\sum_j(1-A^j_{il})X_{lj},\qquad
 C_{ij}=\sum_l A^j_{il}X_{lj}.                                           \qquad (1)
```

The raw prices are a fixed linear map of $`w=(X,B,C)`$ plus fixed terms. In binary selector, left and right variables $`y,x,z`$ respectively, the score is

```math
 P(1-(\mathbf1^\top y-1)^2)+x^\top Xz-y^\top Bx-y^\top Cz
```

with negative singles for unused bits. Take $`X`$ in an open positive box with total below $`P`$. The penalty has no constant upon expansion. At one selector the loss from $`P`$ is the sum on edges with just the later end chosen. Thus all prefixes win. Other selector counts lose strictly. Keep every additional winner.

Write $`W_u:X\mapsto(X,B,C)`$ for (1) in weight increments. All orders use a common center in the box avoiding all proper formal gap hyperplanes on the respective weight spaces. There is such a center by finiteness. Each tie there persists in weight space on a neighborhood. For every designated winning vertex fix an actual incident open continuation by a small generic ambient perturbation favoring the ones and penalizing the zeros. Other ties persistent on the ambient cell can be resolved consistently. Use these same continuations across every pair and increment. For the prefix **before minus through** right label $`j`$ at selector $`i`$ of order $`v`$, the gradient difference $`\lambda^v_{ij}`$ pulled back to $`w`$ obeys

```math
 \lambda^v_{ij} W_u X = \sum_l (A^j_{il}(u)-A^j_{il}(v))X_{lj}.             \qquad (2)
```

Indeed the term $`C_{ij}`$ contributes positively and the newly present left-right products negatively. Other prices cancel or have zero variation.

We use one consequence of (2) that applies to controls too. Write a row in raw coordinates as $`f=(x,b,c)`$, so

```math
 (fW_u)_{lj}=x_{lj}+\sum_i\big(b_{il}(1-A^j_{il}(u))+c_{ij}A^j_{il}(u)\big).
```

For $`1\le j\lt q`$ define $`J_j f=c_{:j}-c_{:,j+1}`$ and let $`J f`$ stack these $`t(q-1)=d`$ coordinates. The rows $`J\lambda^v_{ij}`$ over all $`i,j`$ span dimension $`d`$ for each $`v`$. In fact an error from the literal row described after (2) must annihilate every $`W_u`$ by (2). Varying a single position across its $`j`$th threshold forces $`c_{ij}=b_{il}`$ in that error for every $`i,l,j`$. Its image under $`J`$ is zero. The literal $`c`$ coordinates are the units, proving the span.

Thus this part only needs a fixed linear input map from the same $`w`$ with fixed terms, genuine continuations and (2) for **all** orders and increments. The graph may have more ambient inputs on which the continuations are taken. The map may even depend on the chosen graph. Extra order-dependent inputs outside that map would need additional accounting. An isolated permutation test or equal-weight values alone do not imply the span argument.

## Conditional substitution and tied rows

Let $`T`$ be a finite deterministic record of $`u`$, with all choices below determined by that record unless specified otherwise. Allow a separate topological order and gap orientations on each part. Normalize to gaps $`s=Lw+Nh`$ and hinges $`h=[s]_+`$ in increments, with strictly lower triangular $`N`$. Here $`L`$ composes the actual raw rows with the fixed pullback. The signs always refer to the actual centers, before taking increments.

Supply the ternary signs of any set of gates within $`T`$. Eliminate the strict ones by [equation (25)](../interval-entropy/condition.md#elimination-for-the-sign-count). This is ordinary substitution, using the chosen slot of each strict gate on all continuations. Explicitly, for the removed indices $`P_0`$, their positive-bit diagonal $`D_0`$, and the rest $`R`$, set

```math
 B_0=(I-D_0N_{P_0P_0})^{-1}D_0,\quad
 L'=L_R+N_{R P_0}B_0 L_{P_0},\quad
 N'=N_{RR}+N_{R P_0}B_0 N_{P_0 R}.                                    \qquad (3)
```

The inverse terminates by triangularity. Count all $`G`$ maxima, regardless of elimination. A supplied tie can be retained. Equivalently, for the next argument alone, give it zero hinge value, zero its outgoing column and keep its gap row as a test of equality. This implements forward elimination with the original tied row available. If these rows are deleted altogether one must account for their lost directions. The cross term in (3) cannot in general be ignored.

For a single $`u`$ let $`D_u`$ have ones at remaining strictly positive gaps and zero elsewhere. Use the linearization with all remaining ties set to zero. With the full remaining columns in (3) write

```math
 S_u=(I-N'D_u)^{-1}L'.
```

This is the matrix of gap slopes on the auxiliary word. Zeroing the outgoing columns of known ties gives the same $`S_u`$. Let $`I_u`$ denote all remaining tie labels. We have

```math
 (S_u)_{I_u} W_u=0,\qquad
 \mathop{\mathrm{rank}} J\big(\mathop{\mathrm{rowspan}}(S_u)_{I_u}\big)
       =d.                                                              \qquad (4)
```

The first equality follows from the open weight patch. For the second, if an increment of $`w`$ annihilates these tied rows then the auxiliary gap increments at ties are zero. Under **every** compatible continuation the gap and hinge increments agree with this evaluation, by forward induction through the original coefficients. All actual gradient differences therefore vanish on this kernel and belong to the tied row span. Apply (2). We never assume the zero word at ties is an actual continuation. In particular the statement survives redundant or cancelling ties.

## A reduction to small spaces

Partition $`R`$ into arbitrary blocks $`I`$ of at most $`k`$ labels, allowing interleaving. Subtract any strictly lower triangular matrix $`H`$ supported inside the individual blocks. Let

```math
 N'=H+UV^\top,\qquad \mathop{\mathrm{rank}}(N'-H)=r,                    \qquad (5)
```

where $`U,V`$ have $`r`$ columns. All choices in (3) and (5) are fixed given $`T`$. This is a joint rank. It includes all nonlinear contributions after substitution, with no condition on $`L'`$.

Put $`Y_u=V^\top D_u S_u`$. Then

```math
 S_u=(I-HD_u)^{-1}[\,L'\ \ U\,]\binom{I}{Y_u}.                           \qquad (6)
```

For a tied label $`g`$ let $`(f_g,z_g)`$ be its row of the first two factors, so $`(S_u)_g=f_g+z_gY_u`$. This row belongs to the fixed space $`P_I`$ spanned by the rows of $`[\,L'\ \ U\,]`$ in its block. Computing its **coefficients** in those rows requires only the local positive bits. The rows with $`g\in I_u`$ can use different settings on different orders.

For this order, choose labels whose $`z_g`$ form a basis of all the tied $`z`$ rows. There are $`e\le r`$ such labels. Supply their indices and the positive bits in their blocks as an additional record $`T'`$. This needs at most

```math
 \lceil\log_2(G+1)\rceil+e(\lceil\log_2(G+1)\rceil+k)                     \qquad (7)
```

bits. One can instead charge the actual conditional entropy $`H(T'\mid T)`$, specifying each used block word only once. For each block take the subspace of $`P_I`$ with $`z`$ coordinate in the span of the supplied pivots. Subtract the unique linear combination of pivot pairs cancelling $`z`$ and retain just the raw row. This gives a space $`R_I`$ determined by the two records. It satisfies

```math
 \dim R_I\le |I|\le k,\qquad \sum_I\dim R_I\le G,\qquad
 \dim\sum_I J\{f\in R_I:fW_u=0\}\ \ge\ d-e.                             \qquad (8)
```

Indeed every tied row after correction belongs to the indicated kernel by (4) and (6), since the same $`Y_u`$ occurs in every block. Their span together with the $`e`$ actual pivot gap rows contains all original tied rows. Project by $`J`$ and use (4). The last inequality only loses the number of pivot rows, even when their downstream influence is dense.

It is enough more generally that the residual gap increments after subtracting $`H`$ and the raw rows factor through $`U Y_u`$ on **all** raw increments of the auxiliary word, with $`U`$ fixed by the record. Equations (6)–(8) then need no formal factor $`V`$. Testing the factorization only on the weight directions $`W_u`$ would not justify (4) after correction. This distinction separates a bound on observed center values from the stronger premise used here.
