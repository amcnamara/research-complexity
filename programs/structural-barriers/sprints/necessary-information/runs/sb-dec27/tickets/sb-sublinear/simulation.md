# Simulating a polynomial certificate after a short first message

A supplier knows a binary selection and auxiliary field vectors. An observer knows a second binary selection, fresh field vectors and a polynomial. One coefficient counts the intersection. This lemma shows how little extra information about the **location** the polynomial can supply. A simulator has the count, a short additional message and no access to the supplier after sending. It may use unlimited local computation.

## Statement

Take $`d=2^m`$, $`h=\lfloor d/m^3\rfloor`$, $`N=hd`$ and let $F$ be a prime field of size $`d^2\lt L\lt 2d^2`$. Such a prime exists by Bertrand's postulate. We work for sufficiently large $m$. Identify $`F^d`$ with homogeneous binary forms of degree $`d-1`$ by coefficients in increasing order of the first variable. Write $`V_j`$ for the space of forms of degree $j$, $`[u]`$ for the form of a vector and $J$ for coordinate reversal. Define

```math
A=V_{2d-2},\qquad u*v=[u][Jv]\in A.
```

The middle coefficient of $`u*v`$ is $`u^{\mathsf T}v`$. Each of $S,G,R,Y$ consists of $h$ columns in $`F^d`$. The columns of $S,G$ are binary. For a fixed public $`d\times d`$ matrix $T$, use the certificate

```math
\Phi(S,G,R,Y)=\sum_{i=1}^h
\big(S_i*G_i+(T^{\mathsf T}R_i)*Y_i-R_i*(TY_i)\big).
\qquad (1)
```

Its middle coefficient is the ordinary intersection count $`c=\sum_i S_i^{\mathsf T}G_i`$ in $F$. The auxiliary terms cancel there. Since $`N\lt L`$, the count is unambiguous.

**Lemma.** There is a choice of $T$ depending only on the parameters such that the following holds. Fix any first message $`M=M(S,R)`$ of $`p=o(N)`$ bits and any fixed $S,G$. Draw $R,Y$ independently uniformly. An encoder given $S,R$ sends $M$ and additional bits, in total $`O(p+\log_2 d)`$ fixed bits. A simulator given this message, $G$ and the count $c$ can draw $`(Y,W)`$. For every test $`g(M,Y,W)\in[0,1]`$,

```math
\mathbb E\, g(M,Y,\Phi(S,G,R,Y))
\le \mathbb E_{\rm sim}\,g(M,Y,W)+2^{-12}+1/64+o(1).
\qquad (2)
```

The encoder is independent of $G,c,Y$ and the test. The error is uniform over these choices and over the first map at the indicated budget. The simulator samples $Y$ uniformly and independently of the message. The test can be chosen separately for each fixed $S,G$. The simulator never receives $S$ or the test. In the application the count is always one in the lower-bound experiment.

## Spaces of linear tests

For a linear functional $`\xi\in A^*`$ define $`H_\xi`$ by $`\xi(u*v)=u^{\mathsf T}H_\xi v`$. The map $`\xi\mapsto H_\xi`$ is injective because the products span $A$. The matrix $`H_\xi J`$ is Hankel, with entries constant on each antidiagonal. The middle-coefficient functional $`\iota`$ satisfies $`H_\iota=I`$. Testing (1) with $`\xi`$ gives the scalar

```math
\sum_i S_i^{\mathsf T}H_\xi G_i+\sum_i R_i^{\mathsf T}C_\xi Y_i,
\qquad C_\xi=TH_\xi-H_\xi T.
\qquad (3)
```

For a nonzero form $D$ of degree $`e\lt d`$ put

```math
U_D=(D V_{d-1-e})^\perp\subset F^d,\qquad
K_D=(D V_{2d-2-e})^\perp\subset A^*.
```

Use the coefficient pairing in the first space and the ordinary annihilator in the second. Both spaces have dimension $e$ by injectivity of multiplication by $D$. In particular $`U_1=K_1=0`$. Up to nonzero scalars the following facts hold.

1. The columns of $`H_\xi`$ lie in $`U_D`$ exactly when $`\xi\in K_D`$, by testing all multiples of $D$ in the first factor of the product. The products of $`V_{d-1-e}`$ and $`V_{d-1}`$ span $`V_{2d-2-e}`$.
2. If $B$ is the least common multiple of $D,E$ with $`\deg B\lt d`$, then $`U_D+U_E=U_B`$. The common multiples in degree $`d-1`$ are exactly the multiples of $B$. Also $`K_D\subseteq K_B`$.
3. If $`H_\xi`$ has rank $`k\lt d`$, there exists $D$ of degree $k$ with column space exactly $`U_D`$ and row space, viewed as columns, $`J U_D`$.

Here is the argument for the third fact, using the homogeneous formulation of [Elkies, Lemma 4, Proposition 1 and its corollary](https://arxiv.org/pdf/math/0105007v2#page=6). Call a form $P$ of degree $j$ a relation if $`\xi`$ vanishes on $`P V_{2d-2-j}`$. A nonzero relation of degree $`d-1`$ exists by the left kernel. Take a nonzero relation $D$ of least degree. For any other nonzero relation $E$ of degree at most $`d-1`$, the sum of the spaces of multiples of $D,E$ in degree $`2d-2`$ equals the space of multiples of their greatest common divisor. Indeed inclusion holds, and subtracting the dimension of the multiples of the least common multiple gives equality of dimensions since $`\deg D+\deg E\le 2d-2`$. Thus their greatest common divisor is a relation and $D$ divides $E$. Conversely all multiples of $D$ through degree $`d-1`$ are relations. The left kernel is exactly $`D V_{d-1-\deg D}`$. This gives the degree and column space claimed. Symmetry of $`H_\xi J`$ gives the row space. Homogeneous forms include relations with a root at infinity.

## A single public matrix for all tests

Put $`k_0=d/32`$. Call $`\xi`$ small if $`H_\xi-\lambda I`$ has rank at most $`k_0`$ for some $`\lambda\in F`$. Such a scalar is unique by the rank bound on a difference. We can fix $T$ satisfying both conditions below.

* For every nonzero form $D$ of degree $`e\le d/8`$, both $`U_D+T U_D`$ and $`J U_D+T^{\mathsf T}J U_D`$ have dimension $2e$.
* For every $`\xi`$ outside the small case, $`\mathrm{rank}\,C_\xi\ge d/128`$.

To see existence draw all entries of $T$ independently uniformly. For a fixed $e$-space $U$, failure of dimension $2e$ requires a nonzero $`u\in U`$ with $`Tu\in U`$. Its probability is at most $`L^{2e-d}`$ by union over vectors. Apply this to both maps and at most $`L^{e+1}`$ forms of each degree. The sum of the bounds tends to zero.

For the second condition fix $`H=H_\xi`$ with $`\mathrm{rank}(H-\lambda I)\gt k_0`$ for every scalar. There exist $`t=d/64`$ vectors $`v_j`$ for which all $2t$ vectors $`v_j,Hv_j`$ are independent. Otherwise take a maximal shorter list with span $U$ of its pairs. Each $`v\notin U`$ satisfies $`Hv\in U+Fv`$. Comparing $v$ and $`v+u`$ for any $`u\in U`$ gives $`Hu\in U+Fv`$ for every such $v$. Since the quotient has dimension at least two, $`HU\subseteq U`$. The induced map preserves every line, hence is scalar by considering sums of independent vectors. This implies $`\mathrm{rank}(H-\lambda I)\le\dim U\lt k_0`$, a contradiction.

Now $`THv_j-HTv_j`$ are independent uniform vectors because the values of $T$ on the $2t$ independent inputs are independent uniform. If their span has dimension at most $`t/2`$, some $`t/2`$ of them span the others. The probability is bounded by $`2^t L^{-(d-t/2)t/2}`$. Even after a union over $`L^{2d-1}`$ functionals this tends to zero. Fix a successful $T$ once and for all.

Write $`B_D=U_D+T U_D`$. For small $`\xi`$ apply the third fact to $`H'=H_\xi-\lambda I=H_{\xi-\lambda\iota}`$, obtaining a form $E$ with degree $`k\le k_0`$. Then

```math
\mathrm{im}\, C_\xi=B_E.
\qquad (4)
```

Indeed $`v\mapsto (H'v,H'Tv)`$ has row space $`J U_E+T^{\mathsf T}J U_E`$ of dimension $2k$. It is onto $`U_E\times U_E`$. Taking $`(u,v)\mapsto Tu-v`$ gives (4), including the zero-rank case.

## Partitioning the first-message classes

Fix $S$. Let $`P_0=p+12`$, $`v=\log_2 L`$ and $`e_*=P_0/(hv)`$. For large $m$, $`e_*\le d/1024`$ since $`p=o(hd)`$. The $`L^{hd}`$ possible arrays $R$ are uniform. Partition each fixed-message class into disjoint sets called leaves, with a small leftover.

As long as the remaining part of this class has at least $`2^{-P_0}L^{hd}`$ elements, start with that entire remainder as the current set and $D=1$. Maintain a form $D$ of degree $e$ such that on the current set all $`R_i`$ have fixed pairings against $`B_D`$. The set will have size at least

```math
2^{-P_0} L^{hd-he}.
\qquad (5)
```

For each $`1\le r\le k_0`$ and nonzero form $F'$ of degree $r$, consider the vector of pairings of every $`R_i`$ against a basis of $`B_{DF'}`$. If any single value occurs on more than a fraction $`L^{-hr}`$ of the current set, restrict to that value and replace $D$ by $`DF'`$. This preserves (5). Choices use fixed public tie rules.

At each step $`e\le e_*`$. Indeed this holds initially, and after an extension by at most $`k_0`$ we still have degree below $`d/8`$ before reapplying the bound. Fixing all the pairings on the current $`2e`$-dimensional space allows at most $`L^{hd-2he}`$ arrays. Comparing with (5) gives $`he v\le P_0`$. Thus the procedure stops. At that time declare the current set a leaf and remove **only this leaf** from the remainder of the class. Start the next leaf with the full new remainder. There are no efficiency requirements. The total probability of leftover inputs over all classes is at most $`2^p2^{-P_0}=2^{-12}`$.

The encoder sends $M$, a failure flag for leftovers and, on a leaf,

* the degree $e$ and coefficients of $D$,
* the pairings of each $`S_i`$ against $`U_D`$ and each $`R_i`$ against $`B_D`$, in public bases.

It sends no leaf index. The length including padding can be taken to be

```math
p+1+\lceil\log_2(d+1)\rceil+
\big(1+(1+3h)\lfloor e_*\rfloor\big)\lceil\log_2 L\rceil
=O(p+\log_2 d).
\qquad (6)
```

The simulator draws $Y$ and uses (3) to recover all tests in the subspace

```math
\mathcal K=F\iota+K_D\subseteq A^*.
```

For $`\xi\in K_D`$, columns of $`H_\xi`$ belong to $`U_D`$, and those of $`C_\xi`$ belong to $`B_D`$. The one other value is the given count. The sum is direct since $`H_\iota`$ has full rank. Draw $W$ uniformly in the affine slice of $A$ with these values. It is nonempty and contains the real certificate. On failure the simulator can use any polynomial with the given count. The extra data determine the slice for every $Y$ without further access to $S$.

## Collision estimate on a leaf

Keep $S,G$ fixed. Condition on any leaf, leaving $R$ uniform there, and draw $R'$ independently from it. Write $`a_0=2d-1-\dim\mathcal K`$. For each $Y$ the slice has size $`B=L^{a_0}`$ and direction space $`\mathcal K^\perp`$. The difference of the two certificates is a linear map of $Y$ into that direction space. For fixed $`R,R'`$, let its rank be $j$. Its zero probability is $`L^{-j}`$. The number of functionals on the direction space killing its image is $`L^{a_0-j}`$. Such functionals are the cosets in $`A^*/\mathcal K`$. By (3) the condition for a representative $`\xi`$ is

```math
(R_i-R'_i)^{\mathsf T} C_\xi=0\quad\text{for every } i.
\qquad (7)
```

Consequently $B$ times the mean collision probability of the two certificates equals one plus the sum of the probabilities of (7) over nonzero cosets. This uses only rank-nullity. There is no independence assumption between the columns on a leaf.

**Cosets with a small representative.** Choose that representative and its form $E$ from (4). Let $`D'=\mathrm{lcm}(D,E)`$ and $`r=\deg D'-e\le k_0`$. If $r=0$ then $E$ divides $D$, so $`\xi-\lambda\iota\in K_E\subseteq K_D`$, the zero coset. Otherwise (7) is equality of the pairings on $`B_E`$. Those on $`B_D`$ are already fixed, and $`B_E+B_D=B_{D'}`$ by the sum identity. As $`D'=DF'`$ for a form of degree $r$, the stopping rule bounds the conditional probability given $R'$ by $`L^{-hr}`$.

For each $r$ there are at most $`L^{r+1}`$ choices of $F'$. For each choice, all such cosets lie in the image of $`K_{DF'}`$ modulo $`\mathcal K`$. This gives at most $`L^r`$ cosets because $`K_D\subseteq K_{DF'}`$ and the difference in dimensions is $r$. Counting cosets here avoids paying for the possibly much larger degree $e$.

**All other cosets.** Choose one representative per coset. It has $`\mathrm{rank}\,C_\xi\ge d/128`$. For fixed $R'$ there are at most $`L^{hd-hd/128}`$ arrays in the whole space satisfying (7). Dividing by (5) gives probability at most $`2^{2P_0}L^{-hd/128}`$. Summing the two bounds shows that the normalized collision probability is at most $`1+\delta`$, where

```math
\delta=\sum_{r=1}^{k_0}L^{2r+1-hr}
   +L^{2d-1}2^{2P_0}L^{-hd/128}=o(1).
\qquad (8)
```

Here $`h\to\infty`$ and $`P_0=o(hd)`$.

**From collisions to tests.** For fixed $Y$ let $`D_Y(w)`$ be $B$ times the conditional probability of the true polynomial $w$ on this leaf. Averaging over $Y$ and the simulated uniform point on its slice, the density has mean one. Its second moment is $B$ times the mean collision probability just bounded. Hence $`\mathbb E_{\rm sim}(D_Y-1)^2\le\delta`$ on the leaf. For $`0\le g\le1`$,

```math
(D_Y-1)g\le 16(D_Y-1)^2+1/64.
```

This follows by completing the square. The true success on a leaf exceeds the simulated probability by at most $`1/64+16\delta`$. The simulator uses the same slice even if distinct leaves give the same transmitted data. Average over leaves and charge the full leftover probability to get (2). In fact the last two terms can be replaced by $`\sqrt\delta`$ by Cauchy–Schwarz. We use the displayed constants.

## Verification boundary

Run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/verify.sh` from the checkout root. [Rank.lean](Rank.lean) checks the normalized zero probability identity for a linear map over a finite field using the annihilator of its image. [Collision.lean](Collision.lean) checks the passage from this pairwise identity and per-functional upper bounds to (2) on a leaf, including the constants. Use any bijection of each slice with the common index type of size $B$. The events of equality are unchanged. Both files pass Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, zero trust and warnings as errors. The printed theorems report only `propext`, `Classical.choice` and `Quot.sound`.

The polynomial spaces, common matrix, leaf construction and its size accounting, identification of the restricted functionals with cosets and estimates for (7)–(8) are hand arguments. No computational efficiency or result about a different access order is asserted.
