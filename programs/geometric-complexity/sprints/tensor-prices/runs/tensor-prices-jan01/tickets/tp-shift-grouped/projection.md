# A common set of test columns saves a factor in the count

This gives a strict obstruction beyond literal masks. It also gives a necessary operation for **any** small grouped square, phrased in terms of the matrices seen by signed linear tests. It leaves the fully unrestricted square price open.

As before $`M=2^n`$, $`K=2^{n/3}`$, $A,B$ are the two colors of the cube, $`X_e=H-eJ`$ on $`A\times B`$, $`0\lt e\le1`$. Fix real features $`z(w)\in\mathbb R^d`$ on the whole cube including the constant and the input bits. Set

```math
 r_0=\lfloor K n^{1/3}/64\rfloor,\qquad d\le K/(128 n^{2/3}).
```

For all large $n$, outside at most $`2^{M/16}`$ labelings, there is **no** identity of the following form with $`r\le r_0`$,

```math
 2X_e(x,y) I_n
 =D(x,y)+\sum_{i=1}^r p_i(x)q_i(y)\,a_i a_i^{\mathsf T}. \qquad (14)
```

Here $`p_i,q_i`$ are arbitrary nonnegative functions on $A,B$, respectively. Each $`a_i\in\mathbb R^n`$ is arbitrary and can depend on the cut. Every entry of the matrix $`D(x,y)`$ must extend as a bilinear form in $`z(x),z(y)`$ taking value zero at $x=y$ on the full cube. Signed entries are allowed in $D$. There is no bound on any coefficient or on the number of products one might use to make this remainder. The lower bound is for $r$ alone.

## How this tests a grouped square

Choose signed linear functionals $`\rho_1,\ldots,\rho_n`$ on real functions on $A$, and $`\sigma_1,\ldots,\sigma_n`$ on real functions on $B$. Have each kill the constant and map the bit functions $`w_k`$ to $`\rho_j(w_k)=\sigma_j(w_k)=[j=k]`$ on its own side. Such tests exist when both colors affinely span the cube. For example the injectivity argument in [the parity case](probes.md#why-the-restrictions-are-injective) supplies this on typical cuts.

On the second pair of [the grouped square (1)](slices.md), apply $`-\rho_j\otimes\sigma_l`$ for all $j,l$. The target becomes the left side of (14), since the coefficient on each $`u_k v_k`$ is $`-2`$. Each grouped label supplies the matrix

```math
 -\Big(\rho_j(f_i(x,\cdot))\Big)_j
  \Big(\sigma_l(g_i(y,\cdot))\Big)_l^{\mathsf T}. \qquad (15)
```

This imposes no cost or sign conclusion by itself. The theorem says that at width $`O(K)`$ on the typical cuts, **no** such choice of tests can make all these matrices multiples of the respective fixed $`a_i a_i^{\mathsf T}`$ with coefficients $`p_i(x)q_i(y)\ge0`$, apart from terms summing to the indicated zero-diagonal remainder. The same is true if the matrices admit a new representation of the form (14) after combining labels, with all new products charged. This is a simultaneous condition, stronger than demanding many labels for just one probe.

For example, on one list allow any pure Boolean tests $`b_i`$ of the second word, with terms

```math
 p_i(x)q_i(y)b_i(u)(1-b_i(v)).
```

Orient by complementing $`b_i`$ as needed. Suppose the tests on the two colors can be chosen with $`\rho_j(b_i)=\sigma_j(b_i)`$ for every $i,j$. This holds if the span of these Boolean tests, the bits and one restricts injectively to both colors, by extending common linear functionals. There is no separate size or dictionary limit on this second-word span in (14). Take $`a_i=(\rho_j(b_i))_j`$. Allow a constant and an opposite list with arbitrary dependence on the second pair, provided that for every fixed second pair its subtotal on the first pair extends in $`z(x),z(y)`$ with zero diagonal. The signed contraction of this list has exactly the allowed extension. Thus even for nonlinear Boolean tests with those properties the first list costs $`\Omega(2^{n/3}n^{1/3})`$, independently of how many distinct masks occur. If a choice of first-word features depends on the coloring, this conclusion requires a union bound or some other charge for the choice. For example a predetermined family of $`2^{M/16}`$ feature spaces still leaves at most $`2^{M/8}`$ bad labelings.

## Linear algebra of the saved equations

**Lemma.** Let $`\mathcal L`$ be a real linear space of $`n\times b`$ matrices of dimension at most $s$. For a positive integer $t$, choose $`T\in\mathbb R^{b\times t}`$ maximizing the rank of the linear map $`E_T:Z\mapsto ZT`$ from $`\mathcal L`$. Define

```math
 S=\sum_{Z\in\ker E_T}\mathrm{im}(Z)\ \subseteq\mathbb R^n.
```

Then $`t\dim S\le s`$. In particular, if $`nt\gt s`$, some nonzero $`h\in\mathbb R^n`$ satisfies

```math
 Z\in\mathcal L,\quad ZT=0\quad\Longrightarrow\quad h^{\mathsf T} Z=0 . \qquad (16)
```

**Proof.** If $`Z\in\ker E_T`$ and $U$ has the shape of $T$, then $`ZU\in\mathrm{im}(E_T)`$. Otherwise take a basis of the image given by $`Z_iT`$. Appending $ZU$ gives independent vectors. They stay independent when $`Z_iT`$ are replaced by $`Z_i(T+\tau U)`$ for all sufficiently small $`\tau`$, by one nonzero minor. At $`\tau\ne0`$ the last vector is $`Z(T+\tau U)/\tau`$, contradicting maximality. By placing a vector in a single column of $U$ we see that the image of $`E_T`$ contains every matrix supported on that column with value in $S$, for each of the $t$ columns. This proves the dimension claim and gives (16) by orthogonality. This maximal-rank observation is a case of the matrix-space tangent argument. The use here is to compress a sign count.

## Encoding a separator without encoding the test columns

Pad (14) to $`r=r_0`$. For the fixed labeling index the $b$ columns by $`y\in B`$. Take $`\mathcal L`$ spanned by the $r$ matrices with columns $`a_i q_i(y)`$, together with the $nd$ matrices with columns $`e_j z_l(y)`$, where $`e_j`$ is a unit vector. Put

```math
 s=r+nd,\qquad t=\lfloor s/n\rfloor+1.
```

Take $T,h$ from (16). For each word $w$ let $`D_h(w,y)=D(w,y)h`$ using the stated bilinear extensions. For any nonnegative candidate vector $`p\in\mathbb R^r`$ form the matrix with columns

```math
 Z(w,p)_{\cdot,y}
 =2(H(w,y)-e)h - D_h(w,y)
  -\sum_i p_i (a_i^{\mathsf T}h) a_i q_i(y). \qquad (17)
```

For every $w,p$ this matrix lies in $`\mathcal L`$. The distance from $w$ is affine in $y$. Every coordinate of the next term is linear in $`z(y)`$ with $w$ fixed. Now the following test recognizes the accepting words exactly,

```math
 \exists p\ge0:\quad Z(w,p)T=0 . \qquad (18)
```

An accepting $w$ uses its actual $`p_i(w)`$ by (14). For a rejecting $w$, (16) implies $`h^{\mathsf T} Z(w,p)=0`$. At column $y=w$ this is impossible because the value is

```math
 -2e\|h\|^2-\sum_i p_i q_i(w)(a_i^{\mathsf T}h)^2\lt0.
```

Only at this point are both the common direction and the nonnegative prices used.

The test (18) consists of $nt$ scalar equations. The following data suffice to write it for every $w$.

* Use the $nr$ entries of the $`a_i`$, plus $h$ and $e$.
* For each $i$ keep just $`q_i^{\mathsf T}T`$, and keep $`(z_l(y))_{y\in B}^{\mathsf T} T`$ for each $l$. This costs $`t(r+d)`$ scalars. In particular the coefficient vector for $`H(w,y)-e`$ applied to the latter lists gives its whole projection.
* Keep the $`nd^2`$ coefficients for the $n$ bilinear forms in $`D_h`$. There is no need to store the whole matrix of forms for $D$.

Neither $B$ nor $T$ appears in the resulting equations. The test counts all possible projected data, even inconsistent ones, for an upper bound. It makes no assertion that the vectors $`q_i`$ have rank at most $t$.

## Sign count

There are at most $`v=nr+n+1+t(r+d)+nd^2`$ real parameters. For a fixed word the entries of the augmented matrix of (18) have degree at most four in these parameters. For instance the coefficient of $`p_i`$ multiplies one component of $`a_i`$ by $`a_i^{\mathsf T}h`$ and one projected column value. The minor argument of [the slice count](slices.md#counting-the-tests-including-zero-signs) tests nonnegative feasibility with all zero signs allowed. Take at most $`M2^{nt+r+1}`$ polynomials of degree at most $`4(r+1)`$, padding by repetitions. For large $n$ we have $`nd\le r`$, $`t\le3r/n`$, $`v\le10r^2/n`$. Thus the [sign bound with zeros](https://arxiv.org/pdf/2105.11996v1#page=7) bounds the base-two logarithm of the number of possible labelings by

```math
 v\big(\log_2(96(r+1))+n+nt+r+1\big)
 \le 70r^3/n\lt M/16 .
```

This proves (14). The saving over one independent sign count comes from using **the same** $T$ for the whole matrix space and retaining just one direction $h$ that it certifies. A new test column matrix separately specified for each word would not give the bound.
