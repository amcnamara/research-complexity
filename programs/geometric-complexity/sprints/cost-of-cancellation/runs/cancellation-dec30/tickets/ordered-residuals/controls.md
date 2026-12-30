# A binary control with full response in both directions

The [two-slot identity](residuals.md) gives an incidence bound. The [ordered proof](cuts.md) also forces a quadratic sum of ranks. Here both numerical demands coexist with **minimum linear cost**, even when every label of a large shared bank responds in both directions on every tested row. The missing requirement in this example can be measured. Only an exponentially small fraction of its masks can yield maps repeated on the right.

We use the [binary split graph](../binary-ancestors/control.md) and [mask count (3)](../binary-ancestors/redesign.md) at `f71967663872f154e5793101304ffe06f70b329c`. The choice of matrix, the common price parametrization, the two-sided test and the comparison with repeated maps below are additional deductions. The simpler [Cauchy pyramids](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` already give quadratic ancestor incidence, with nonbinary gradients.

## One fixed split graph

Take $`q\ge2`$, $`t=q`$, $`p=128q`$, $`r=q^2`$, $`m=pq=128r`$. Identify the $`r`$ coordinates in row-major order with $`q`$ by $`q`$ matrices, and $`m`$ coordinates with $`p`$ by $`q`$ matrices. Write $`\mathcal R`$ for reshaping, with the dimensions understood. There exists a binary $`r`$ by $`m`$ matrix $`W`$ with

```math
 \mathop{\mathrm{rank}}\mathcal R(W_{:i})=q\quad(1\le i\le m),\qquad
 |\{i:(W^\top v)_i\ne0\}|\ge r\quad(0\ne v\in\mathbb R^r).                \qquad (15)
```

For each column independently take a unit upper triangular binary matrix with independent fair bits above the diagonal. Independently permute its rows and columns uniformly, then flatten it. The first property holds. In a nonzero functional choose one fixed nonzero coefficient. Its entry is a free bit with probability $`(q-1)/(2q)\ge1/4`$. Conditional on such permutations and the other bits, at most one value makes the functional vanish. Thus each proper linear subspace has probability at most $`7/8`$.

Failure of the second property means that, after ignoring fewer than $`r`$ exceptions, all columns lie in a proper subspace spanned by fewer than $`r`$ of them. Specify both index sets and condition on the spanning columns. A union bound gives failure probability at most

```math
 \left(\sum_{j=0}^{r}\binom mj\right)^2(7/8)^{m-2r}
 \le (128e)^{2r}(7/8)^{126r}\lt1 .
```

The binomial bound follows by weighting by $`(r/m)^j`$ before summing. Fix $`W`$ once. The target is the stable-set hull on $`m`$ independent vertices and a clique of $`r`$ vertices with cross adjacency $`W`$. On all real independent and clique prices $`(x,Z)`$ its support is

```math
 B_0=\mathbf1^\top[x]_+,\qquad
 B_j=B_0+Z_j-W_{j,:}[x]_+,\qquad
 h=\max_{0\le j\le r} B_j .                                             \qquad (16)
```

The case $`j=0`$ means no clique option. All maximizing cases and all available zero-price choices give the full exposed face by convex hull. This is the elementary tractable split-graph rule. The displayed circuit uses $`m`$ positive parts followed by $`r`$ binary maxima. Set $`H_0=B_0`$ and use $`H_j=H_{j-1}+[B_j-H_{j-1}]_+`$. Its normalized gap in the second bank is $`Z_j-W_{j,:}[x]_+`$ minus all earlier second-bank positive parts. The full graph uses one label per dimension, hence is minimum by the raw rank bound since the origin and every unit vector are vertices. Its affine incidences are $`O(mr+r^2)`$ with elementary signed coefficients. It can also use a balanced maximum tree at the same gate cost. No claim of a uniform choice of the fixed graph family is needed.

## Common directions, distinct maps

Choose an invertible rational $`m`$ by $`m`$ matrix $`L_0`$ such that every reshaped row has column rank $`q`$ and

```math
 -W L_0=[I_r\ \ 0].
```

Indeed extend the rows of $`-W`$ to an invertible matrix and take its inverse $`L'`$ first. By (15) deleting any column leaves full row rank, so $`\ker W`$ contains a rational vector $`u`$ with all coordinates nonzero. Each coordinate can be nonzero separately and finitely many proper subspaces cannot cover the kernel over the rationals. Take $`b`$ reshaping to the identity atop zeros. Put $`L_0=L'+\lambda u b^\top`$. The determinant is nonzero at zero and each row's leading reshaped $`q`$ by $`q`$ minor has leading coefficient $`u_i^q`$ in $`\lambda`$. Avoid the finitely many roots. This is just a choice of test prices. The binary vertices of (16) stay fixed.

Let $`\alpha\in\{0,1\}^m`$, $`D_\alpha=\mathop{\mathrm{diag}}\alpha`$. For independent weights $`X`$ throughout the same open unit box put

```math
 x=L_0\,\mathrm{vec}(X)+a_\alpha,\qquad Z=W D_\alpha x,\qquad
 M_\alpha=-W D_\alpha L_0 .                                              \qquad (17)
```

Choose the offset on each coordinate to be a common magnitude larger than all absolute row sums of $`L_0`$, positive on ones and negative on zeros of $`\alpha`$. This fixes the strict first-bank mask. Every second-bank gate ties throughout. The baseline vertex and the $`r`$ option vertices form a simplex by their clique coordinates. Their differences, option minus baseline, are the columns of

```math
 \begin{pmatrix}-D_\alpha W^\top\\[0pt] I_r\end{pmatrix}.
```

Strictly decrease all option prices for the baseline, or increase just one and decrease the others to choose that option. These are actual open continuations. At row $`\alpha`$ the baseline-minus-option price difference for endpoints of $`\beta`$ is $`W(D_\beta-D_\alpha)x`$. Its **derivative** is $`M_\alpha-M_\beta`$ as in (4). Offsets may contribute constants to the undifferentiated scores.

For the displayed chain $`Q`$ in (3) has second-bank block $`I_r`$, since the baseline passes no second-bank hinge and the chosen option passes just its own. Thus on first-bank gate $`i`$ the row of $`N^\top Q`$ is $`-W_{:i}^\top`$. At the same mask the forward and backward slots there are exactly

```math
 \begin{array}{c|cc}
 \alpha_i & U\ \text{pair} & V\ \text{pair} \\[0pt]
 0 &(0,-(L_0)_{i,:}) &(-W_{:i}^\top,0) \\[0pt]
 1 &((L_0)_{i,:},0) &(0,-W_{:i}^\top)
 \end{array}                                                            \qquad (18)
```

For **every** nonzero right vector $`v`$, the nonzero forward slot responds to some $`x'v^\top`$ by the row rank property of $`L_0`$ after reshaping. Likewise each nonzero backward slot responds to some $`y'w^\top`$ for **every** nonzero $`w`$ by (15). Generic left probes work simultaneously on any prescribed finite list. All $`m`$ first labels are in both physical supports on all $`2^{tp}`$ rows. With one charge per gate this gives at least $`mq`$ incidences on every pair of bases using $`m+r`$ maxima. For distinct masks, a differing bit ensures the crossed slot supports meet in both directions even for arbitrary choices of nonzero right vectors.

All the maps in (17) are distinct since $`L_0`$ is invertible and no column of $`W`$ is zero. They include zero and the repeated map keeping the first $`q`$ rows of $`X`$. Yet **at most** $`2^p`$ masks can realize any maps of the form $`X\mapsto AX`$, allowing even real $`A`$. Indeed choose $`y`$ so that $`a^\top W`$ has no zero coordinate for $`a=\mathrm{vec}(y e_1^\top)`$, possible by (15). The map $`d\mapsto -a^\top W\mathop{\mathrm{diag}}(d)L_0`$ is injective. On repeated maps this reading is supported on just the first column of $`X`$, a $`p`$-dimensional subspace. At most $`2^p`$ binary vectors can lie in the inverse subspace by pivot projection. The same count holds for any translate of the space of repeated maps, so subtracting a common map does not help. In particular the full set of repeated differences in (4) is absent from this parametrization.

## The quadratic rank cost persists after redesign

Even for this binary target, **every polynomial-size** redesign in the model of (7) satisfies the quadratic cut sum, the two tree products and the simultaneous signal bound (13), with $`D`$ replaced by $`m+r`$. This claim uses the *full* price coordinates $`(x,Z)`$. The variation in (17) is relatively open in the orthogonal complement of

```math
 \mathcal P_\alpha=\{(-D_\alpha W^\top v,v):v\in\mathbb R^r\}.
```

Take any list of polynomially many blocks of at most $`h_0=\lfloor m/4096\rfloor`$ labels of the competing graph. Consider their raw row spans. For each such span $`V`$ the [mask count](../binary-ancestors/redesign.md#counting-masks) bounds the fraction of masks with a nonzero intersection by

```math
 2^{-r}\sum_{j=0}^{h_0}\binom mj 2^j
 \le 2^{-r}(8192e)^{m/4096}\le 2^{-17m/4096}.
```

In detail, restrict the $`m`$ equations $`x_i+\alpha_i(W^\top v)_i=0`$ to $`(x,v)\in V`$. For each hitting mask record indices of a basis of these forms and the bits there. The common kernel on $`V`$ is the same for all masks with that record. A nonzero solution has $`v\ne0`$, so (15) fixes at least $`r`$ bits in the entire group. This gives the sum, then use the weighted binomial estimate above. Thus almost all masks work simultaneously for the list.

Choose a constant comparison record in a relative open subbox for a successful mask. Now (11) holds with the full raw comparison matrix of the redesign and the true matrix of endpoint differences above. Every tied substituted slope lies in $`\mathcal P_\alpha`$ by annihilating the full tangent space of (17). The product has rank $`r`$ and the same minor argument selects $`r`$ common gates. Apply (12) with $`h_0`$ in place of $`H`$ and $`r`$ in place of $`d`$, using either the windows or the tree components. This proves the assertions, including arbitrary order and affine wiring. It also applies after taking the recession graph for uniform finite absolute error.

The all-directions assertion (18) is for the explicit minimum graph. The rank lower bounds hold under redesign. Thus even these rank requirements together with full reuse in both directions and the correct number of distinct masks allow linear gate cost on a binary support. Any improvement using the particular aligned differences of the correlation orders would need further information beyond those tests. This example makes no assertion about other parametrizations of the split graph or the existence of cheap graphs for correlation support.

## Small replay

Run `python3 -B checks.py` in this directory. [The script](checks.py) uses the six invertible binary columns reshaped to order two, so $`p=3`$, $`q=2`$. This checks the algebra on a small example. The distance constants in (15) and the asymptotic union bounds are not assumed for this size. There are 64 distinct maps, two repeated, 4,096 ordered identities and 24 masks avoiding all one- and two-label raw spans. The common minor is checked on all five specified continuations per mask. It also checks an incompatible word, 5,760 original prefix differences, 1,764 compensated variations in (9) and 1,024 oriented crossing ranks on a separate signed example.
