# Why a large vote gap needs several row blocks

[Shared parity proof](shared.md) · [Finite checks](cube.py)

The [linear cost at the minimum](shared.md#effect-on-the-minimum) uses a unit vote gap. At shift one the same argument asks for a much larger gap. We show a limit on **that argument** even if both masks are chosen by arbitrary functions. The number of blocks must grow at least logarithmically. There is no corresponding rank lower bound here.

## The model and bound

Use $`n,N,b,s,d,t,X,B`$ and $h$ from [the statement](shared.md#statement). Cover $X$ by row blocks, with all of $B$ present in every block. On each block $C$ allow masks $`a_C(x),c_C(y)\in\{0,1\}^n`$ and a list $`L_C`$ of correction masks. Require only the following.

* For every $`x\in C`$ there is $`u\in L_C`$ such that $`x\oplus\pi_{a_C(x)}\oplus\pi_u`$ is within distance $t$ of an allowed tree. This permits choosing a fresh description.
* For every $`x\in C,y\in B`$,

```math
h(x,y)\ \ge\ \gamma_C h(a_C(x),c_C(y)),\qquad
\gamma_C\ge N/n^2. \qquad (4)
```

This is just nonnegativity of the vote slack with a specified minimum gap. For (3) of the shared parity proof to handle $`\epsilon=1`$ with its normalized subtraction $`t+1`$, it needs $`\gamma_C\ge N/(2t)\gt N/n^2`$.

**Claim.** If the cover has at most $b$ blocks then

```math
\max_C |L_C|\ \ge\ 2^{n-O((\log n)^2)}.
```

Thus the old $`2^{n/16}`$ list budget, or even $`2^{(1-\alpha)n}`$ for fixed $`\alpha\gt0`$, requires more than $b$ blocks. The upper construction uses $`O(b^2)`$ blocks. Widths need not add in an arbitrary factorization. This test concerns the number of blocks for (4).

## A cube of rows

Every table has a member of $B$ within $`n^3`$ changes. Indeed the ball contains at least $`\binom N{n^3}\ge (N/n^3)^{n^3}`$ words, more than the $`2^{O(n^2\log n)}`$ accepted tables. Consequently two rows in the same block at distance less than $`N/n^2-n^3`$ have the **same row mask**. Use a rejecting column near the first row. Its distances to both rows are strictly less than the gap, so (4) forces both masks to equal this column's mask in that block. This is the only use of the rejecting columns.

Put $`r=\lceil 3\log_2 n\rceil`$, $`M=2^r`$, $`p=n-r`$. View an address as a prefix $`w\in\{0,\dots,M-1\}`$ and $p$ suffix bits $z$. On the faces of dimension at most $b$ of the $p$-cube, subdivide each edge into $M$ steps. A grid vertex is given by $`\lambda\in\{0,\ldots,M\}^p`$ with at most $b$ coordinates strictly between the endpoints. Give it the row

```math
x_\lambda(w,z)=\bigoplus_{i=1}^p z_i {\bf1}[w\lt\lambda_i].
```

For **any** corner $v$ of an original face of dimension at most $b$ containing this point, use the suffix parity $`\pi_v`$ as the shared mask, extending $v$ by prefix zeros. The difference is a tree. Split on successive prefix bits only in intervals containing an interior change of coefficient. At each depth there are at most $b$ such intervals. At each of the at most $`1+rb`$ terminal prefix intervals, the remaining parity uses only the varying coordinates of the face. This costs at most $`2^b`$ leaves per interval. The resulting tree has at most $`(1+rb)2^b\le s+1`$ leaves and depth at most $`r+b\le d`$ for large $n$. No edits are used.

Assign each grid vertex to one covering block and label it by the pair $`(C,a_C(x_\lambda))`$. Two vertices of one small grid cell have rows differing in at most $`bN/M`$ positions. Each coordinate that changes by one step can affect only one prefix. This distance is below $`N/n^2-n^3`$ for large $n$. Thus each cell has at most one label per block, so at most $b$ labels if there are at most $b$ blocks.

## How far one label can spread

Fix a label $`(C,a)`$. Let $V$ consist of all original corners of all original faces of dimension at most $b$ that contain a grid vertex with this label. For each $`v\in V`$, the two descriptions at that vertex give a parity $`\pi_{v\oplus a\oplus u}`$ within $t$ of the XOR of two allowed trees, for some $`u\in L_C`$. Executing the second tree at every leaf of the first gives at most $`(s+1)^2`$ leaves. On any leaf that does not fix all the bits supporting a parity, the parity is balanced. A leaf that fixes all $j$ supporting bits has probability at most $`2^{-j}`$. Correlation with the approximating tree therefore gives

```math
1-2t/N\ \le\ (s+1)^2 2^{-j}.
```

It follows that $`j=O(b)`$. Each correction $u$ allows at most $`\sum_{i=0}^{O(b)}\binom ni=2^{O(b^2)}`$ choices of $v$. Hence

```math
|V|\le |L_C|\,2^{O(b^2)}. \qquad (5)
```

## Some label reaches many original corners

We need an estimate with explicit dependence on $p$ and $b$. We give the counting argument. All chains and cochains below have coefficients in $`\mathbb F_2`$, so two equal contributions cancel. A cochain assigns a bit to each face of a given dimension. Its norm counts nonzero entries. Its coboundary $`\delta`$ sums the values on the facets of each face of one higher dimension.

**Cube cofilling.** On the original cube, if a cochain $A$ of positive degree satisfies $`\delta A=0`$, there exists $D$ with $`\delta D=A`$ and $`\|D\|\le\|A\|`$. This is [Dotterrer, Proposition 8.2.1](https://www.math.toronto.edu/graduate/Dotterrer-thesis.pdf#page=69). To see it, cut along one coordinate. Call the two restrictions $`A_0,A_1`$ in increasing order of norm and the values on crossing faces $`A_*`$, viewed in degree one lower. The slices are closed and $`\delta A_*=A_0+A_1`$. By induction on dimension take a primitive $`D_0`$ of $`A_0`$ of no larger norm. Use $`D_0,D_0+A_*`$ on the two slices and zero on crossing faces. The coboundary is $A$, and the norm is at most $`2\|A_0\|+\|A_*\|\le\|A\|`$. The dimension-zero case is vacuous. We use this only through degree $`b-1`$, so all closedness tests involve faces of dimension at most $b$.

**Counting labels.** Triangulate each small grid cell by the orders of its variable coordinates within the cell, consistently on shared faces. For each set $\sigma$ of $`j+1`$ distinct labels, let $`A_\sigma`$ be the cochain on original $j$-faces counting modulo two the small $j$-simplices with exactly those labels. All these cochains vanish at $`j=b`$. Write $`\tau\succ\sigma`$ if $\tau$ adds one label to $\sigma$. Then

```math
\delta A_\sigma=\sum_{\tau\succ\sigma}A_\tau.
```

Indeed interior facets cancel in pairs. A small simplex one dimension higher with exactly one repeated label contributes twice or zero times, and one with fewer labels contributes zero. With all labels different it contributes once exactly when its label set contains $\sigma$.

For $`j=b-1,\ldots,1`$ in descending order set

```math
Z_\sigma=A_\sigma+\sum_{\tau\succ\sigma}D_\tau,\qquad
\delta D_\sigma=Z_\sigma,\qquad
\|D_\sigma\|\le\|Z_\sigma\|,
```

starting with $`D_\tau=0`$ at degree index $b$. Here $`D_\sigma`$ has degree $`j-1`$. These choices exist by cube cofilling. In fact $`\delta Z_\sigma=0`$ by the previous identity and the induction equations, since two successive label additions occur in both orders. At $`j=0`$ define $`Z_{\{l\}}`$ by the same sum for each label $l$. Each is closed, hence constant on the connected cube. Their sum is the all-ones function on the $`2^p`$ corners because each edge term appears twice and each corner has one label. At least one $l$ has $`\|Z_{\{l\}}\|=2^p`$.

Expand the norm estimates for this label. A set $\sigma$ of $`j+1`$ labels containing $l$ is reached by $`j!`$ orders of addition. On an original $j$-face there are $`j!M^j`$ small simplices of dimension $j$, each counted for at most one such set. Every original face contributing has a corner in $V$, and a given corner meets $`\binom pj`$ such faces at most. Thus

```math
2^p
\le \sum_{j=0}^{b-1} j!\!
   \sum_{\substack{\sigma\ni l\\ |\sigma|=j+1}}\|A_\sigma\|
\le |V|\sum_{j=0}^{b-1}(j!)^2 M^j\binom pj
\le |V|\,2^{O(b^2)}.
```

The last estimate uses $`M\le2n^3`$, $`p\le n`$ and $`j\lt b`$. Combining with (5) and $`p=n-O(b)`$ proves the claim. In particular the number of possible labels does not enter the loss.

## Precedents and scope

The cochain argument adapts the cube coloring method of [Matdinov, Theorem 1.1 and Section 2](https://arxiv.org/pdf/1111.3911#page=1). His theorem bounds the frequency of a color on a triangulated skeleton with a dimension-dependent coefficient. Here we count corners of the **original** faces touched by a color, after refining only their low-dimensional skeleton, with a loss explicit enough for growing dimension. The related [Karasev, Theorem 1.2](https://arxiv.org/pdf/1109.1078#page=1) counts monochromatic components in a partition of the whole cube. The descending cochain correction is related to the overlap method in [Dotterrer, Kaufman and Wagner, Theorem 8 and Section 3](https://arxiv.org/pdf/1506.04558#page=5). Our proof uses the established cube inequality directly and gives the counting details for this labeling. Priority is open.

The limitation applies even to implicit, nonuniform row and column maps. It concerns reconciling all masks with (4) and a small correction list. A factorization can avoid (4), change how the normalized shift is paid for, or share factors across blocks. The argument leaves those possibilities open. In particular it gives no obstruction at the arbitrarily small shifts used for linear removal.
