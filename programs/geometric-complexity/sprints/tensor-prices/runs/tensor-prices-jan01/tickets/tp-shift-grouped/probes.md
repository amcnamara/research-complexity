# Signed contractions detect a cost invisible to pair coverage

In [the grouped square (1)](slices.md) put $`M=2^n`$, $`K=2^{n/3}`$ and $`k_0=K/64`$. There is no upper limit on the length of the list in this argument. The shift $`0\lt e\le1`$ is common to the two copies.

**Consequence.** Even allowing exponentially many parity tests to choose from, using one literal of a parity test to control one copy of each product costs $`\Omega(nK)`$ on almost all cuts, under the modulation condition below. This reaches the order of [the six-list square (9)](routing.md#what-the-six-lists-pay). It applies to the dense parity cover at the end of that file, where pair multiplicities alone allow $`O(K)`$ products.

## A negative diagonal after extrapolation

Let $V$ be a space of real functions on the full cube, of dimension $`d\le k_0`$, containing one and the bits. Fix a basis and write $z$ for its evaluation vector. Suppose the linear restrictions of $V$ to $A$ and to $B$ are both injective. We will verify this condition for the needed spaces. A table with an extension in $`V\otimes V`$ has the form $`z(x)^{\mathsf T}Dz(y)`$ on the cut. Its extension to the whole cube is unique by injectivity.

Suppose a nonnegative table $T$ on $`A\times B`$ has such an extension which is **strictly negative at every diagonal point**. On all but at most $`2^{M/16}`$ labelings for this $V$, we have

```math
 r_+(T)\gt k_0. \qquad (10)
```

Indeed for a factorization of width $k$ let $`r_x,s_y`$ denote its two nonnegative vectors. Use $`E=\mathrm{span}\{(z(x),r_x):x\in A\}`$. Membership of $`(z(w),r)`$ in $E$ for some $`r\ge0`$ recognizes the accepting words. For any rejecting $y$ the linear form $`(z,r)\mapsto z^{\mathsf T}Dz(y)-r\cdot s_y`$ vanishes on $E$ but is strictly negative at $`(z(y),r)`$. Apply [the minor count](slices.md#counting-the-tests-including-zero-signs) with no recorded extensions and at most $`2d+k+1`$ unknowns after padding. This counts all possible subspaces, absorbing the choice of $D$ and the factorization. It gives (10) at $`k=\lfloor k_0\rfloor`$. The argument needs only the negative sign on the rejecting diagonal.

## A condition on grouped products

Write the decomposition with a separate optional nonnegative constant product. Assign each other product to one of two lists.

* In the first list, for each $`x\in A`$ and $`y\in B`$, the two functions $`f_i(x,\cdot)`$ and $`g_i(y,\cdot)`$ on the second copy extend to members $`F_{ix},G_{iy}`$ of $V$. Require $`F_{ix}(w)G_{iy}(w)=0`$ at every word $w$ and for all $x,y$. The functions can vary with the other copy.
* In the second list, impose that condition with the copies exchanged. The spaces used for the two lists may differ, with (10) and the restriction hypothesis for both. Below the notation uses the same space for clarity.

Take a real linear functional $`\lambda`$ on the second space with $`\lambda(1)=0`$ and $`c=2\sum_{j=1}^n\lambda(w_j)^2\gt0`$, where $`w_j`$ is the bit function. Extend it to linear functionals $`\lambda_A,\lambda_B`$ on the vectors of actual values on $A,B$ respectively. Injectivity is precisely what permits these two extensions. Use the signed contraction $`-\lambda_A\otimes\lambda_B`$ on the second copy. This is a proof device, with the sign and product count checked below.

Since $`H(u,v)=\sum_j(u_j+v_j-2u_jv_j)`$, the contracted target is $`cX_e(x,y)`$. The optional constant vanishes. Each second-list term becomes a table on the first copy extending in $`V\otimes V`$ with zero diagonal. Indeed it is a signed sum over fixed $u,v$ of such tables, using the actual row and column weights of the contraction. Thus their sum $D_0$ has this property. It need not be nonnegative. We obtain

```math
 cX_e(x,y)-D_0(x,y)
 =\sum_{i\ \mathrm{in\ first\ list}} -\lambda(F_{ix})\lambda(G_{iy}). \qquad (11)
```

Whenever **each summand** on the right is nonnegative at all pairs, each nonzero one costs one nonnegative product. Its two signed vectors have consistent signs up to a common sign change, or we can simply use their absolute values. The left side extends with diagonal $`-ce`$. By (10), more than $`k_0`$ products on the right must then be nonzero. Exchanging the roles of the two copies proves the same condition on the other list. There is no assertion about the cost of a contraction that leaves signed products on the right.

## Parity tests, including modulation on one side

Let $`\chi_S(w)=(-1)^{\sum_{j\in S}w_j}`$ for subsets of bit positions. Use as $V$ the span of at most $`k_0`$ distinct characters including the constant and all singletons. Even the subset of characters may be chosen after seeing the labeling, as justified below. For a first-list product choose one mask $S$ and one sign $`\sigma\in\{-1,1\}`$. Require that

```math
 F_{ix}(u)=a_i(x)[\chi_S(u)=\sigma],\qquad
 G_{iy}(v)\ge0,\qquad G_{iy}(v)=0\ \text{if }\chi_S(v)=\sigma. \qquad (12)
```

Here $`a_i(x)\ge0`$, both sides belong to the specified space as functions of the second word, and the conditions hold on the full extensions. The column function may depend arbitrarily on $y$ while varying across the opposite parity class of $v$ within the space. The transpose of (12) is also allowed independently for each label. The corresponding rule holds for the second list in its assigned copy. In particular this permits one mask with an oriented disagreement, multiplied by arbitrary nonnegative functions on the other copy.

For each $j$ use $`\lambda(h)=M^{-1}\sum_w\chi_{\{j\}}(w)h(w)`$. Orthogonality gives $`c=1/2`$. The first factor in (12) is killed unless $`S=\{j\}`$. In the latter case,

```math
 \lambda(F_{ix})=\sigma a_i(x)/2,\qquad
 \lambda(G_{iy})=-\sigma M^{-1}\sum_w G_{iy}(w).
```

Thus the products in (11) are nonnegative for this contraction. We need more than $`k_0`$ labels with the singleton mask $`\{j\}`$. These requirements are disjoint over the $n$ choices. Under (12) on **both** lists the total width satisfies

```math
 R\gt 2nk_0=\frac{n\,2^{n/3}}{32}. \qquad (13)
```

Only the first list must obey (12) to force $`nk_0`$ products in that list. The second list then needs only the stated zero-diagonal extension. The literal of the mask can be on either side. A function varying freely on its support on **both** sides of (12) need not have the Fourier coefficients used here.

## Why the restrictions are injective

For any set of $d$ characters the nonzero functions in its span have support at least $`M/d`$. In fact for uniform measure orthogonality and Cauchy–Schwarz give $`\|h\|_\infty^2\le d\|h\|_2^2`$, whereas $`\|h\|_2^2\le|\mathrm{supp}(h)|\,\|h\|_\infty^2/M`$. For this fixed set of characters there are at most $`(24M)^d`$ possible supports by the linear sign count including zeros. A fixed support of size at least $`M/d`$ misses a color with probability at most $`2^{1-M/d}`$ under independent fair labels. Union over all character sets of size at most $`k_0`$ costs at most $`(1+M)^{\lfloor k_0\rfloor}`$. Thus with failure probability $`2^{-\Omega(K^2)}`$ every such space restricts injectively on both colors. The same union with the much smaller failure fraction in (10) proves (13) simultaneously for these spaces on the claimed typical cuts.

## A necessary condition for general Boolean tests

Suppose the first list uses pure oriented disagreements $`b_i(u)(1-b_i(v))`$ times a product on $x,y$, with $`b_i`$ or its complement chosen for orientation, in any fixed space satisfying the hypotheses above. For every admissible $`\lambda`$ in (11) the scalar multiplier is $`\lambda(b_i)^2`$. Consequently **after deleting any at most $`\lfloor k_0\rfloor`$ first-list labels**, the remaining tests and the constant function must still span every bit function over the reals. Otherwise a linear functional annihilating that span and nonzero on a missing bit contradicts (11). This is a requirement of exact linear recovery, stronger than distinguishing all pairs. It does not forbid all nonlinear tests.

Both this condition and (13) allow the other orientation to exploit shared functions of its pair subject to the extension hypotheses. The unrestricted square does not supply those extensions automatically. The [slice obstruction](slices.md) remains applicable to arbitrary grouped factorizations.
