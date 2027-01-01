# Regularization still loses on mixed products

**PRICE · author candidate.** The [power price](power.md) obeys $`c_\infty(X^{\otimes p})=c_\infty(X)^p`$. Yet even on strictly positive rational matrices the ratio

```math
 \frac{c_\infty(X\otimes Y)}{c_\infty(X)c_\infty(Y)}
```

can tend to zero. In fact, given any finite $`k\ge 2`$ and $`\epsilon\gt 0`$, there are $k$ such matrices with the ratio at most $`\epsilon`$ for every distinct pair. Thus no fixed finite list of multiplicative functions below $c$ approximates $`c_\infty`$ everywhere within any fixed factor. Every such function is at most $`c_\infty`$ by powering (we take nonnegative values). For a factor $C$, take $`\epsilon\lt C^{-2}`$ and more matrices than functions. The same function cannot be within factor $C$ on two of them.

## A weighted use of a fitting matrix

Let $X$ have order $D$ and unit diagonal. Suppose over any field a matrix $P$ has rank at most $R$, nonzero diagonal, and

```math
 i\ne j,\quad P_{ij}\ne0\quad\Longrightarrow\quad X_{ij}X_{ji}\le\delta^2,\qquad 0\lt \delta\lt 1 .
```

Then

```math
 c_\infty(X)\ge\frac{D}{R(1+(D-1)\delta)} .                             \qquad (1)
```

Indeed, write $`s_u`$ for the diagonal shares of one arbitrary dominated atom of $`X^{\otimes p}`$. On the support of $`P^{\otimes p}`$ the two-cross identity gives $`s_us_v\le\delta^{2d(u,v)}`$ for Hamming distance $d$. Take a row basis of $`P^{\otimes p}`$ greedily in nonincreasing share order. Each word $v$ has a selected row $u$ no later than itself with nonzero entry at column $v$, since these selected rows span row $v$ and its diagonal entry is nonzero. Consequently $`s_v\le\delta^{d(u,v)}`$. Charge each word to one such row. Each selected row receives mass at most $`(1+(D-1)\delta)^p`$ and there are at most $`R^p`$ rows selected. Sum diagonal demands and take roots. The field is used only for the support of $P$ and linear dependence. All payments remain nonnegative real numbers.

## Many mutually incompatible tests

Fix a subset size $s$ and $k$ pairwise coprime prime powers $q$ with

```math
 2(\max q-1)\lt s\lt \min_{q\ne q'}qq'.
```

For instance use $`s=5`$, $`q=2,3`$. In general take $k$ different primes at most $B$, choose an integer $`L\gt 2B+2`$ and take for each prime its first power at least $L$, hence below $`BL`$. Use $`s=L^2-1`$.

Make $N$ replicas of each of the $`m=\binom ds`$ subsets of size $s$ in a ground set of size $d$. For subsets $A,B'$ put $`h=|A\setminus B'|`$. For each $q$ define a symmetric matrix $`X_q`$ of order $`D=mN`$ on the replicated subsets. Put one on the diagonal. Elsewhere put $`\delta`$ if $`q\mid h`$ (including different replicas of the same subset), and $`1/\delta`$ otherwise.

Write $`q=l^a`$ for a prime $l$. The fitting matrix over $`\mathbb F_l`$ with entries $`\binom{h+q-1}{q-1}`$ is one for $`q\mid h`$ and zero otherwise. In the generating polynomial $`(1+t)^{h+q-1}`$, factors $`(1+t)^q=1+t^q`$ do not affect the coefficient at $`q-1`$, leaving a power below $q$ that equals $`q-1`$ precisely for zero residue of $h$. Each row is an evaluation of a polynomial of degree at most $`q-1`$ in the membership bits of $`B'`$. Take the coefficient of $`t^{q-1}`$ in

```math
 (1+t)^{q-1}\prod_{i\in A}(1+(1-\mathbf1_{i\in B'})t).
```

Thus in (1) we may take $`R_q=\sum_{j=0}^{q-1}\binom dj`$, independent of $N$.

For $`q\ne q'`$ we have the **one-copy** upper bound

```math
 c(X_q\otimes X_{q'})\le mN^2+2(m+1)mN .                              \qquad (2)
```

For fixed replicas $i,j$ and a permutation $`\pi`$ of the ground set take the indicator of the square on $`\{((A,i),(\pi A,j)):|A|=s\}`$. These are dominated since distinct subsets give the same nonzero distance in both components and $`qq'\gt s`$, so both factors cannot be small. Weight each by $`m/d!`$. A uniformly random permutation sends any fixed $A$ to any specified subset with probability $`1/m`$. These atoms therefore pay every diagonal with total cost $`mN^2`$. As in the [one-copy counterexample](square.md), a constant $`\delta`$ atom and one rectangle per row subset on its large cells cover all nondiagonal entries of each factor. Multiply by full row splits of the other factor in both orders, giving (2).

With $`N=m^2`$, $`\delta=D^{-2}`$, divide (2) by the product of the bounds (1). This yields at most

```math
 (1+2(m+1)/N)(1+(D-1)\delta)^2\,R_qR_{q'}/m\longrightarrow0
```

as $d$ grows, by the strict degree inequality. No passage from strict positivity to a zero pattern is used.

## Direct sums also fail

The regularized price is subadditive on fully tagged sums. Expand the power by block type, bound the price of each block by the product of the two single-factor power prices, and use $`c(X^{\otimes j})\le C_\eta(c_\infty(X)+\eta)^j`$ for each fixed $`\eta\gt 0`$ and all $j$ by convergence. The binomial theorem, roots and $`\eta\downarrow0`$ give the bound. Here $c$ itself is additive because no nonzero atom can meet both diagonal blocks.

Already two factors with strict product loss have strict sum loss. Expand $`(X\oplus Y)^{\otimes2}`$ into four blocks and use subadditivity and the power law. Moreover take the family above with $`\epsilon=k^{-2}`$, and replace each member by enough tagged copies that all regularized values lie in $`[M,2M]`$ for $M$ their old maximum. Repeating a matrix in $j$ tagged blocks multiplies both prices by $j$, by taking powers of this direct sum. Mixed ratios are unchanged. The square of the regularized value of the resulting sum is at most $`4M^2(k+k(k-1)\epsilon)`$, while the sum of individual values is at least $`kM`$. Thus the ratio of these costs tends to zero too. These sums use tagged zeros.

**Attribution and scope.** The different-characteristic construction is adapted from [Alon, *The Shannon capacity of a union*, 1998, Sections 2–4](https://web.math.princeton.edu/~nalon/PDFS/shann3.pdf), including the Haemers representation method and modular intersections. Here a basis is ordered by actual numerical payments, and the upper certificate covers all off-diagonal demands. [Exact controls](mixed.py) check the coefficient identity in small characteristics, all five-set pairs on nine elements, 864 share and pivot cases, and a symbolic ratio below one tenth for $`d=32,s=5`$ and $`q=2,3`$. They never materialize the large matrix. Run `python3 -B mixed.py`. The proof is by hand, with no external conjecture, formal coverage of the pivot argument or novelty assertion. These are obstructions to a universal numerical optimum, with no lower bound on redesigned lifts.
