# The fourth-root price is attained by the actual predicate

SYNTH · Candidate · [Circuit and block parameters](reject.md) at `8627476030210bc9314291cc072af6abc8212dc9`

Use exactly the circuit convention, threshold schedules and partitions of (1). Write $A$ for the YES matrix and $C$ for the NO matrix. For a real matrix $F$, define $`\gamma_2(F)`$ by taking the infimum of $`(\max_x\|u_x\|_2)(\max_y\|v_y\|_2)`$ over representations $`F_{xy}=\langle u_x,v_y\rangle`$. On **every balanced split** of the $M$ truth-table positions,

```math
\log\gamma_2(A)=(1/4+o(1))L,\qquad
\log\gamma_2(C)=(1/4+o(1))L . \qquad (8)
```

Both conclusions already hold in the single exact cost pair (2) on the leading split. More generally $`\gamma_2(C)\ge 2^{\rho L/2-O(sJ)}`$ for smaller side fraction $`\rho`$, with the same lower bound minus one for $`\gamma_2(A)`$. Here $`J=6\lceil\sqrt{h\ell}\rceil`$ as in (6). The upper bounds are [ONLINE (13)](../tape-online-replies/prices.md#counting-positive-words) at `0bc7ce2e3a8142e090e25aec5deda96c682e5027`, at most $`K^{1/4}`$ and $`1+K^{1/4}`$, with (3). These two norms differ by at most one by the triangle inequality and the constant one factorization. For the triangle inequality balance each pair of factor bounds by rescaling, then use orthogonal direct sums.

The [earlier switch argument](../tape-synth-split/split.md) at `4c6461f711cbfba32c0c569660e43146856f762e` used a modified catalogue. Here the gate budget itself forces exact agreement on a large enough collection of words to certify (8). A rectangle lower bound alone would not justify the conclusion. An identity has norm one even when the fractional cover weight equals its order.

## A choice of dictionary for the norm test

Write $`\mathbf 1`$ for an all-ones matrix in the local dimensions. For a matrix $F$ with $q$ rows and $r$ columns put

```math
b(F)=\frac{\|F\|_{\mathrm{op}}}{\sqrt{qr}} .
```

This normalized Euclidean operator norm is multiplicative on Kronecker products by singular value decomposition, and $`b(\mathbf 1)=1`$.

Use the circuit assertion of [the packing](reject.md#paying-for-the-dictionary-and-all-remaining-bits), which works for **any** dictionary of at most $`2^d`$ distinct $B$-bit patterns. We choose it afresh for this argument. Independently include each pattern with probability $`p=2^{d-B-1}`$. For each local partition, let $H$ be its dictionary indicator matrix, $`D=H/p`$ and $`Z=\mathbf 1-D`$. For some fixed dictionary within budget and **all** local partitions simultaneously, putting $`u=\log\min(q,r)`$,

```math
b(Z)\le 16p^{-1}2^{-u/2},\qquad b(D)\le 1+16p^{-1}2^{-u/2}. \qquad (9)
```

Here $`qr=2^B`$. For one partition the entries of $`H-p\mathbf 1`$ are independent and centered. For fixed unit vectors $x,y$ the bilinear form has tail probability at most $`2\exp(-v^2/2)`$ above absolute value $v$. Indeed each Bernoulli variable minus its mean has moment generating function bounded by that of the variable minus an independent copy by Jensen. The latter is bounded by $`\cosh t\le e^{t^2/2}`$. Multiply for coefficients $`x_i y_j`$ whose squares sum to one, and use the exponential bound for each sign.

Take nets of radius $`1/4`$ in both unit spheres, of sizes at most $`9^q,9^r`$. Maximal separated sets suffice by comparing volumes of disjoint balls of radius $`1/8`$ with the ball of radius $`9/8`$. Approximating the maximizing pair loses at most half the operator norm by expanding one vector at a time. This is the standard [net argument, Vershynin, Lemmas 5.2–5.4](https://arxiv.org/pdf/1011.3027#page=7). At $`v=4\sqrt{q+r}`$ the union bound for failure is at most $`2\cdot9^{q+r}\exp(-8(q+r))`$. Sum over $`2^B`$ partitions using $`q+r\ge2^{1+B/2}`$. The sum tends to zero. With probability at least half the dictionary has at most $`2^d`$ entries by its expectation. Choose a successful outcome. Dividing the operator bound by $`p\sqrt{qr}`$ proves (9).

## A matrix equal to one on every NO in the product

Use the $N$ blocks and physical support from [the rectangle proof](reject.md#physical-partitions). Reorder each side's partial words by their block coordinates. Write $`D_j,Z_j,u_j`$ for the two local matrices and smaller bit count in block $j$. For $`I\subseteq[N]`$ take the tensor $`W_I`$ with factor $`D_j`$ at $`j\in I`$ and $`Z_j`$ at every other index. Then

```math
\mathbf 1=\bigotimes_{j=1}^N(D_j+Z_j)=\sum_{I\subseteq[N]}W_I,\qquad
W=\sum_{|I|\lt T} W_I . \qquad (10)
```

At a genuine NO entry every omitted term vanishes. It would require hits at all indices of $I$, and $T$ hits suffice for a genuine YES. Consequently $W$ **is one on every NO** of the product, with no constraint on its values on YES entries. There is no cancellation assumption about unknown circuit answers.

Set $`R_*=32/p`$. For each term retained in (10), (9) gives

```math
b(W_I)\le R_*^N\,2^{-\frac12\sum_{j\notin I}u_j}
\le R_*^N\,2^{-\frac12\sum_j u_j+TB/2}.
```

On the factors at $`j\in I`$ we have used only $`b(D_j)\le R_*`$. There are at most $`2^N`$ terms. In particular,

```math
b(W)\le 2^{-\rho U/2+O(sJ)}. \qquad (11)
```

Indeed $`\sum_j u_j\ge\rho U-N\sqrt B`$, $`\log R_*=O(J)`$, $`N=O(s)`$, and $`TB=O(sJ)`$. Large individual entries of $W$ on YES cause no difficulty for exact agreement on NO.

## The two pairings

In the following, $q,r$ denote the numbers of rows and columns of the whole product, so $`qr=2^U`$. For any matrix $F$ on that product,

```math
\frac{|\langle W,F\rangle|}{qr}\le b(W)\gamma_2(F). \qquad (12)
```

In fact if $`F=XY^{\mathsf T}`$ then the numerator is at most $`\|W\|_{\mathrm{op}}\|X\|_F\|Y\|_F`$ by Cauchy–Schwarz on columns. Bound each Frobenius norm by the square root of its row count times its largest row norm. Take the infimum. This direct dual estimate uses no equality case of the [weighted factorization theorem](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7).

* Pair with $C$ restricted to this product. By (10) the left side is the true NO density, at least $`1-2^{-s\ell+O(s)}`$. One can also keep just the product of the identical cost sets from (2), zeroing the other rows and columns. The density in the original dimensions then remains at least $`1/(8(s+1)^2)`$ eventually. Zero padding and restriction cannot increase the factorization norm. In both cases (11) and (12) prove the asserted lower bound with the polynomial factor absorbed. Apply the complement inequality **inside the restricted product** for YES. This proves (8).
* For any all-NO rectangle of relative size $z$ in the product, pair $W$ with its indicator. The left side is $z$, and using the two indicator vectors in the same calculation gives the sharper upper bound $`b(W)\sqrt z`$. Thus $`z\le b(W)^2`$. This is a second proof of the fractional price obstruction in (1). Neither proof assumes independence across the coordinates of a rectangle.

The agreement is exact and one-sided. An approximation to $C$ can put mass where $W$ is large. We infer no analogous statement for approximate norm. The full-price conclusion for the true indicator also need not hold for the subsets of histories realizable by a particular machine.
