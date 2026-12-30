# A simultaneous obstruction on fourteen labels

**Author inequality.** Let $`d\ge3`$, $`u=3^d`$, $m=17u$, $`N=m^2`$ and $`E=\mathbb R^m\otimes\mathbb R^m`$. On the first factor index coordinates by a residue modulo $17$ and a string of $d$ ternary digits. Let $P$ cyclically advance the residue. In operators on $E$ all displayed matrices implicitly act by the identity on the last factor, which counts the $m$ copies.

Use five real orthogonal involutions $R$ on ternary strings.

* Swap symbols $0,1$ or $1,2$ at digit zero, giving two permutations.
* Change the sign just on strings with digit zero equal to $0$.
* Permute digit positions by $`i\mapsto-i`$ or $`i\mapsto1-i`$ modulo $d$, giving the last two permutations.

All commute with $P$. Take the following fourteen matrices $`M_i`$,

```math
 I,\quad -P,\quad P^2,\quad -P^{-1},\qquad
 P^{3+k}R_k,\quad -P^{8+k}R_k \quad(0\le k\lt5).                  \qquad (1)
```

A slot on these labels is allowed on one label on its row side and on every other label on its column side, or the reverse. Call these the outgoing and incoming orientations at the singled-out label. Allow arbitrary real rows and columns in each orientation, with full dependence on the corresponding label. Charge every position once. Suppose each label has at most $c$ positions **in each orientation** and

```math
               V_j^\top U_i=M_i-M_j \qquad\text{for all } i,j.       \qquad (2)
```

Then

```math
               \boxed{\quad c\ge N/2+u/(420000d^2).\quad}             \qquad (3)
```

The individual directed blocks require at most $`\lceil N/2\rceil`$ positions per orientation, since each block can use two groups. The loss in (3) diverges. This concerns the simultaneous directions, without any normalization, integrality or positivity assumption on their nonzero entries.

## A common subspace forced by the shared slots

Let $`X_i`$ be the common kernel in $E$ of the outgoing rows at label $i$. Let $`Y_j`$ be the span in $E$ of the transposed incoming rows at label $j$. Then

```math
 \dim X_i\ge N-c,\quad \dim Y_j\le c,\qquad
 (M_i-M_j)X_i\subseteq Y_j.                                        \qquad (4)
```

Indeed the outgoing part vanishes there and the remaining terms have output in $`Y_j`$. Conversely, given (4), take fixed outgoing rows with kernel $`X_i`$ and fixed incoming columns spanning $`Y_j`$. For each pair extend the restriction to $`X_i`$ to a map on $E$ valued in $`Y_j`$. The difference from the desired map vanishes on $`X_i`$. These two parts factor through the fixed incoming columns and outgoing rows, respectively. The other sides of their slots are free independently at each other label. This gives (2). This linear subspace formulation is the kind of containment used in interference alignment. The matrices here are differences in one specially chosen family.

Use just the two kernels $`U=X_{I}`$ and $`V=X_{-P}`$, with subscripts now naming the corresponding matrices. Then (4) gives

```math
 \rho_M(U,V):=\dim\big((I-M)U+(P+M)V\big)\le c
                         \quad\text{for every matrix in (1)}.         \qquad (5)
```

The two images lie inside the **same** incoming space at $M$, with the second image taken up to sign. Since $I+P$ is invertible, the two anchor tests imply

```math
 N-c\le\dim U,\dim V\le c.
```

In particular $`\delta=c-N/2\ge0`$. Only the two anchor rows of blocks are needed in this implication. There is no requirement that the other kernels also fit together.

## Passing between subspaces with small dimension loss

For a linear map $T$ write

```math
 \lambda(T;A,B)=\dim(TA+B)-\dim B,\qquad
 \lambda(T;A)=\lambda(T;A,A).
```

This is the rank of the induced map from $A$ to the quotient by $B$. Losses add as upper bounds under sums of maps and compositions, using the intermediate subspace for a composition. Indeed one may restrict the first map to a subspace of codimension its loss where it lands in the intermediate space. Requiring the second to land in the last space then costs at most its own loss. Also, within an invariant summand, restricting both $A,B$ by intersection with that summand can only decrease the loss. For polynomials of degree at most eight we use

```math
                  \lambda(p(T);A)\le 36\lambda(T;A),
```

by summing the bounds for powers one through eight.

Take $`C=P^{-1}-I`$, $`D_0=P-I`$ and $`Z=D_0 C=2I-P-P^{-1}`$. The anchor $`M=P^2`$ in (5) gives $`\dim(CU+V)\le c`$ by applying $`(P+P^2)^{-1}`$, and $`M=-P^{-1}`$ gives $`\dim(U+D_0V)\le c`$ by applying $`(I+P^{-1})^{-1}`$. Thus

```math
 \lambda(C;U,V),\lambda(D_0;V,U)\le2\delta,\qquad
 \lambda(Z;U),\lambda(Z;V)\le4\delta.                              \qquad (6)
```

Write $`E=E_0\oplus E_1`$ for the fixed subspace of $P$ and its orthogonal complement. Put $`U_i=U\cap E_i`$ and $`V_i=V\cap E_i`$ for $i=0,1$. All the matrices in (1) preserve this splitting. The projection onto $`E_0`$ is a real polynomial of degree at most eight in $Z$, by interpolation on its nine distinct eigenvalues $`2-2\cos(2\pi j/17)`$ for $`0\le j\le8`$. Its loss on $U$ is exactly the codimension of $`U_0\oplus U_1`$ in $U$, since precisely that subspace projects back into $U$. The same holds for $V$. Consequently both codimensions are at most $`144\delta`$.

## Recovering any of the five involutions

Fix $R$ and write $`M_+=P^jR`$ and $`M_-=-P^{j+5}R`$ for its two labels. Denote by $`\rho_{\sigma i}`$ the dimension in (5) restricted to $`U_i,V_i`$ for sign $`\sigma`$. For either sign, $`\rho_{\sigma 0}+\rho_{\sigma 1}\le c`$ by direct sum. On $`E_0`$ the projections $(I+R)/2$ and $(I-R)/2$ are complementary. The two summands in each image in (5) are disjoint, so

```math
 \rho_{+0}+\rho_{-0}
   =\dim U_0+\dim V_0+\lambda(R;U_0)+\lambda(R;V_0).                 \qquad (7)
```

For example the sum of the dimensions of the two projections of $`U_0`$ equals $`\dim(U_0+R U_0)`$.

On $`E_1`$ both $`I-M_\sigma`$ and $`P+M_\sigma`$ are invertible. Indeed in the simultaneous complex eigenspaces $P$ has eigenvalue $z$ of order $17$ and $R$ has eigenvalue $`r=\pm1`$. Neither exponent $j,j+5$ is zero or one modulo $17$. Thus each $`\rho_{\sigma 1}`$ is at least both $`\dim U_1`$ and $`\dim V_1`$. Set

```math
 S=(P+M_+)^{-1}(I-M_+)\quad\text{on } E_1.
```

Use $`\rho_{+1}=\dim V_1+\lambda(S;U_1,V_1)`$ and $`\rho_{-1}\ge\dim U_1`$. Adding the two budgets in (5), subtract the four intersection dimensions, whose sum is at least $`2(N-c)-288\delta`$. By (7),

```math
           \lambda(R;U_0)+\lambda(S;U_1,V_1)\le292\delta.            \qquad (8)
```

On $`E_1`$ the operator $`T=D_0 S`$ therefore has $`\lambda(T;U_1)\le294\delta`$ by (6).

Here is an explicit identity recovering $R$. Use the two symmetric Laurent polynomials

```math
 a(z)=\sum_{i=0}^{j-2}z^{2-j+2i},\qquad
 b(z)=\sum_{i=0}^{2j-2}(-1)^i z^{1-j+i}.
```

They are polynomials in $`z+z^{-1}`$ of degree at most six since $`3\le j\le7`$. This follows by the recurrence for $`z^k+z^{-k}`$ obtained by multiplying by $`z+z^{-1}`$. On $`E_1`$ we have

```math
                             R=a(P)T+b(P).                          \qquad (9)
```

Indeed, on a simultaneous eigenspace the eigenvalue of $T$ is $`t=(z-1)(1-r z^j)/(z+r z^j)`$. Multiply the defining relation by $`r-z^{1-j}`$. The two identities

```math
 \begin{aligned}
 (r-z^{1-j})(1-r z^j)&=(1+z)(r-b(z)),\\[0pt]
 (r-z^{1-j})(z+r z^j)&=(1+z)(z-1)a(z)
 \end{aligned}
```

follow by telescoping and $`r^2=1`$. They give $r=a(z)t+b(z)$. This establishes the real operator identity, since the two commuting orthogonal operators diagonalize simultaneously over the complex numbers.

By (6) the two polynomial losses on $`U_1`$ are each at most $`144\delta`$. Hence $`\lambda(R;U_1)\le582\delta`$. Return to $U$ at the cost of the discarded codimension and use (8) to obtain

```math
         \lambda(R;U)\le(144+292+582)\delta\le1024\delta            \qquad (10)
```

for **each** involution. None of these rank calculations needs a bound on a singular value or on the coefficients of a polynomial.

## A multiple of the odd dimension

The generated group $`\mathcal G`$ is finite. Every element is a product of independent signed permutations of the three symbols at each digit followed by a dihedral permutation of the digits. The latter normalizes the former. A local permutation needs at most three adjacent swaps, and a local sign at any specified symbol needs at most five generators at digit zero by conjugation. Thus 18 local operations suffice per digit. The two reflections give a rotation in two steps, so conjugating each operation to any digit uses at most $4d+1$ steps including the operation. The remaining dihedral element costs at most $2d+1$. This totals at most $`100d^2`$. From (10), with $`\Delta(A,B)=\dim A+\dim B-2\dim(A\cap B)`$,

```math
              \Delta(U,gU)=2\lambda(g;U)\le204800d^2\delta
                                 \qquad(g\in\mathcal G).             \qquad (11)
```

Apply the finite orbit argument of [Polishchuk and Ryan, v1, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/2612.00906v1#page=6), also used in [the parity comparison](../hamming-prior/parity.md) at `1dbc1111dd0bdb8559e6d00143515d72cba8a793`. For clarity, minimize $`\sum_g\Delta(B,gU)`$ over subspaces $B$. The values are nonnegative integers. The objective is submodular since dimension is modular and intersection dimension against a fixed space is supermodular. Thus the sum of two minimizers is a minimizer. A minimizer of maximum dimension contains them all and is invariant. Comparing its cost with that of $U$ yields $`\Delta(B,U)\le204800d^2\delta`$.

Every invariant subspace is a direct sum by ternary string. Indeed averaging identity with the negative of a local sign operator projects to a specified symbol, and such projections can be composed. Local swaps identify the summands for every two strings, so $`\dim B`$ is divisible by $u$. But $`N/u=17^2 u`$ is odd. Since $`|\dim U-N/2|\le\delta`$,

```math
             u/2\le|\dim B-N/2|\le(1+204800d^2)\delta.
```

This proves (3). The odd number of copies is material. If it is even, one can take $`X_i`$ and $`Y_j`$ to be the same half of the copy coordinates for every label, meeting the analogue of (4) at half the total dimension. This cannot be excluded by an argument about generic matrices.
