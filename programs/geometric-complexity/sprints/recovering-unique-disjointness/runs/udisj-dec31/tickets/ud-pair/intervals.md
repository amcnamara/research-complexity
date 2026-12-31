# A linear-size pair that forces high width after arbitrary redesign

**PAIR · adverse test of [the partition charge](partition.md) at `b951afed07f6cc9503cf2feedff8e921a257dcec`.** Use the same real lift conventions and the same cut charge (2). This tests the implication from unavoidable high charge to many inequalities. It changes the target.

There are full-dimensional polytopes $`X\subset\mathbb R^N`$ with

```math
 \mathrm{xc}(X)\ge 2^{\Omega(N^{1/8})},\qquad
 \mathrm{vxc}(X)=O(N),                                                 \qquad (10)
```

such that for **every** choice $`X+Q=R`$ and every pair of polynomial-size lifts, with $a$ inequalities for $Q$ and $b$ for $R$,

```math
                 a\,w_Q=\Omega(N^2),\qquad b\,w_R=\Omega(N^2).          \qquad (11)
```

In fact, given any polynomial list of partitions of both lifts into groups of size at most $`N/20`$, one common price forces the charges on the two lifted faces to be at least $`N/5-O(N^{1/4})`$ and $`N/5`$, respectively. The same proof allows larger groups of output rank at most $`N/20`$. Thus even the simultaneous conclusion on **actual faces**, with all choices of lifts and of summand, can hold at linear virtual cost.

The example uses [V2](../../../../../../LITERATURE.md#virtual-formulations), Black, Hertrich, Kober and Loho, [v1, 11 October 2026, Theorem 1.1 and Section 1.1](https://arxiv.org/pdf/2610.15909v1#page=2), as an EXTERNAL-PREPRINT. The transfer from the two base costs is a hand argument here. The test does not produce a cheap pair for the correlation hull or assert a unique-disjointness representation in the example.

## 1. An interval construction that preserves addition

For a polytope $`P\subset\mathbb R^u`$, a matrix $`A\in\mathbb R^{v\times u}`$ and $c$ with $`c+Ax`$ strictly positive throughout $P$, set

```math
 I_{A,c}(P)=\{(x,y):x\in P,\quad 0\le y\le c+Ax\}.
```

One lift of $P$ and $2v$ extra inequalities suffice. Given $`P+Q=R`$, choose $e$ making $`e+Aq`$ strictly positive throughout $Q$, possible by boundedness. Then

```math
 I_{A,c}(P)+I_{A,e}(Q)=I_{A,c+e}(R).                                  \qquad (12)
```

For each decomposition of a base point the two intervals in each coordinate have lengths adding to the required length. Every intermediate value splits into a sum, independently in each coordinate. This proves both inclusions and adds at most $4v$ inequalities to the pair.

Each binary mask $`\sigma\in\{0,1\}^v`$ exposes a face which is an affine graph over *all* of $P$. Minimize the sum of $`y_i`$ for zeros and $`c_i+(Ax)_i-y_i`$ for ones. All these terms are nonnegative and simultaneously zero at the designated endpoints over every $x$. For full-dimensional $P$ its direction space is

```math
         W_\sigma=\{(x,\mathrm{diag}(\sigma)Ax):x\in\mathbb R^u\}.
```

Use matrices with rows $`(1,i,\ldots,i^{u-1})`$ for $`1\le i\le v`$. Any $u$ rows are independent by the Vandermonde determinant. All counts below concern inequalities alone.

## 2. Two ways of avoiding prescribed spaces

**A list of small spaces.** Suppose $`u\le v/4`$ and $`T\subseteq\mathbb R^{u+v}`$ is a linear space of dimension $`h\le v/16`$. At most a fraction $`2^{-v/4}`$ of the masks have $`T\cap W_\sigma\ne0`$.

Indeed consider the equations $`y_i=\sigma_i(Ax)_i`$ restricted to $T$. For a nonzero intersection record a subset forming a basis of their rows and the mask bits there. At most $h$ rows are needed. The record determines the full kernel inside $T$. Fix any nonzero vector of that kernel based **only** on the record. Its $x$ is nonzero since it lies in a graph. At all but at most $`u-1`$ positions the nonzero value $`(Ax)_i`$ now determines the bit by the equation. This uses the root bound for a nonzero polynomial of degree at most $`u-1`$. The number of bad masks is at most

```math
       2^{u-1}\sum_{l=0}^h\binom vl 2^l
       \le 2^{u-1}16^h(1+2/16)^v
       \le 2^{3v/4}.
```

Use $`(9/8)^4\lt2`$ at the last step. A union bound avoids any list shorter than $`2^{v/4}`$.

**One space of large dimension.** Suppose instead that $T$ has codimension at least $2u$. Some mask still gives $`T\cap W_\sigma=0`$. In the quotient by $T$ the $y$ axes have rank at least $u$, since the $x$ axes have rank at most $u$. Take $u$ independent $y$ axes there. On the quotient choose $u$ linear readings sending their images to the standard basis. Set unchosen mask bits to zero. The image of the graph under the quotient and these readings is parametrized by the matrix

```math
                         C+\mathrm{diag}(\tau)A_* ,
```

where $C$ reads the original $x$ axes, $`A_*`$ consists of the selected rows and $`\tau`$ consists of the selected bits. The determinant is multilinear with coefficient $`\det A_*\ne0`$ on the product of all $u$ bits. That coefficient is the alternating sum over the binary cube, so some binary choice is invertible. This proves injectivity on the graph and thus avoidance.

## 3. A common face for both lifts

Start with any full-dimensional $`P\subset\mathbb R^p`$ in the nonnegative orthant, $`p\ge1`$. Add $m$ intervals in the first layer, $`m\ge p`$. Put $`d=p+m`$, add $`v=4d`$ intervals in the second and put $`N=5d`$. With Vandermonde matrices of the indicated sizes take

```math
             Y=I_{A,\mathbf1}(P),\qquad X=I_{B,\mathbf1}(Y).
```

The lengths are positive, and both bodies have full affine dimension. Putting all added variables at zero exposes $P$. Thus

```math
     \mathrm{xc}(X)\ge\mathrm{xc}(P),\qquad
     \mathrm{vxc}(X)\le\mathrm{vxc}(P)+4(m+v).                         \qquad (13)
```

Now fix **any** pair $`X+Q=R`$ and lifts. For each listed group take the output space of slack directions supported there, as in [Section 1](partition.md#1-the-charge-and-the-finite-alternative). Suppose there are fewer than $`2^d`$ spaces of dimension at most $`d/4`$ in the list, with no larger ones. The first avoidance test gives one outer mask whose graph direction space $W$ meets each only at zero. Use a generic exposing price in the relative interior of the normal cone of this graph face of $X$. As in [equation (8)](partition.md#3-one-face-charges-every-listed-partition), all negative face directions belong to $W$ and positive face directions span $W$. All within-group slack moves on either face map to zero. Hence each restricted positive charge is at least $d$, and each restricted negative charge is at least the dimension of the negative face.

Project the graph onto its first $d$ coordinates, an isomorphism on directions. The restricted target becomes $Y$. Let $T$ be the projected negative direction space. If $`\dim T\le d-2p`$, the second avoidance test supplies an inner endpoint mask with graph transverse to $T$. Expose its graph on $Y$ at a generic price in that face's normal cone. All directions in the corresponding subface of the projected negative term are both in $T$ and in the inner graph direction space, hence zero. The positive subface projects onto a translate of $P$. The two exposures and projections use no new inequalities. Thus

```math
 b\lt\mathrm{xc}(P)
 \quad\Longrightarrow\quad
 \kappa(L'_Q,\mathcal B)\ge d-2p+1,\qquad
 \kappa(L'_R,\mathcal B)\ge d .                                        \qquad (14)
```

The primes refer to the **first** price for the whole list. At the second step it suffices to choose a single mask after seeing $T$. The tree and order argument in [Section 5](partition.md#5-from-physical-groups-to-a-width-product) now applies with $`H=\lfloor d/4\rfloor`$.

## 4. An inexpensive pair and the boundary of this test

For even $`l\ge4`$ take $P$ from V2, the hull of complete-graph edge sets on $l$ vertices whose spanning graph has an odd-order connected component. Zero and every unit vector are included by isolated vertices, so $`p=\binom l2`$ is the full dimension. The cited theorem gives $`\mathrm{xc}(P)\ge2^{\Omega(l)}`$ and $`\mathrm{vxc}(P)=O(l^8)`$. Choose $`m=l^8`$. Now $`N=\Theta(l^8)`$ and $`p=O(N^{1/4})`$. Equations (13) and (14) give (10) and (11). In particular the concrete linear-size construction in (12) pays the high widths and **no polynomial-size redesign** can avoid them.

This rules out a general conversion from cheap virtual size to small width on one side at comparable cost, even when both widths can be optimized along with the pair. It also rules out multiplying the independent directions in (5) by the number of alternative exposures as a general cost rule. A stronger correlation-specific argument could still use the actual unique-disjointness rows, their numerical losses, or more than these rank conclusions. The interval target has real coordinates and the second mask recovers the smaller body $P$. No claim of a small virtual formulation of that kind for $`C_n`$ follows.

**Comparison.** [Sanyal and Ziegler, v1, Definition 2.9](https://arxiv.org/pdf/0710.2162v1#page=6) give a general lower triangular deformed product. [Alexeev, Cahill and Mixon, v2, Lemma 2](https://arxiv.org/pdf/1110.3548v2#page=5) record the classical Vandermonde property. Compare the [slope control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/slope-cover-control/price.md) at `313f12ec151661a8ce254f1ff16ca50295ec2b94` for a different use of varying slope spaces against lists in signed graphs. Here independent interval lengths split across arbitrary virtual pairs. The two masks force ranks in both slack spaces even when the designer replaces that pair. Priority remains open.
