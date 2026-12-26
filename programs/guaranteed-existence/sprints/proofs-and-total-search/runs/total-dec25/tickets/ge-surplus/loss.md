# What rescaling does the lift require?

Use the notation of the [construction](proof.md). The **peak** of a mass-one signed measure is the largest absolute mass of a column. Its reciprocal is the largest feasible objective from rescaling that measure. Both conventions have identical peaks for measures on one-hot boards.

Fix the normalized tight measure $`L_{n+1}`$. Consider **all** signed measures on one-hot boards with $n+2$ rows whose projection after deleting **each** single row is this tight measure. The joint distribution need not be invariant under relabeling. Let $`b_*`$ be their infimum peak, $`b_+`$ the peak of our explicit extension, and $`b_0`$ the peak before extension. As $n$ grows,

```math
b_0\sim\frac{4}{n^2 2^n},\qquad
b_*\sim b_+\sim\frac{2}{n 2^n}.
```

Thus even the best compatible one-hot extension loses a factor asymptotic to $n/2$ in feasible objective. In particular a tight dual saturated at its own peak cannot simply keep its scaling. The result concerns a specified marginal constraint and support. It does not identify the best leading constant for unrestricted duals.

## Two complementary columns constrain every extension

Take $n\ge2$. Fix a collision $K$ at hole $j$. On the other $n$ rows prescribe allowed sets with indicators $`f_i`$. Write $W$ for this refinement and $W'$ for the refinement using all complementary sets. On one-hot boards the latter tests really are $`1-f_i`$. For every eligible measure $\Lambda$,

```math
\Lambda(W)-(-1)^n\Lambda(W')
=\sum_{i=1}^n\Lambda\left(K\prod_{k\ne i} f_k\right). \qquad (4)
```

Expand the complement. Omitting two or more rows gives zero by the injective marginals. The unknown full product cancels. Each term on the right is fixed by a tight projection. This is why changing just the highest-order moments cannot repair the loss. On boards with arbitrary row supports the complementary set tests would cease to sum to one.

Write $Q$ for the following symmetric multilinear form on $n-1$ centered row functions,

```math
Q(h_1,\dots,h_{n-1})
=2\mathbb E\left[\prod_{k=1}^{n-1}h_k(\pi(k))\ \middle|\ \pi(n)=j\right]
-\mathbb E\prod_{k=1}^{n-1}h_k(\pi(k)).
```

By (3) of the construction, leaving the last row free gives tight collision mass $`Q(g_1,\dots,g_{n-1})/n^2`$ for the corresponding centered indicators. Choose one common allowed set of size $`k=\lceil n/2\rceil`$ containing $j$, put $p=k/n$ and let $g$ be its centered indicator. Then

```math
D=(1-p)^k(-p)^{n-k},\qquad
Q(g,\dots,g)=\frac{2D}{1-p}-D\left(\frac{p}{1-p}-\frac{1-p}{p}\right)
=\frac{D}{p(1-p)}.
```

Indeed the product over all holes is $D$ and the omitted hole is either fixed to $j$ or uniform. Here $`|D|=2^{-n}(1+O(1/n))`$, since $`2p=1+O(1/n)`$ and the two multiplicities differ by at most one. The tight column supplies the claimed lower estimate on $`b_0`$. The sum on the right of (4) has magnitude $`|Q(g,\dots,g)|/n`$, yielding the claimed lower estimate on $`b_*`$ by the triangle inequality.

## Uniform control, including unbalanced rows

Give centered real functions the norm from uniform mean square. Let $A$ be the **unpinned** expectation in $Q$ and $B$ the pinned one, so $Q=2B-A$. First,

```math
\|A\|\le \sqrt{e/n}. \qquad (5)
```

For this step use the real Hilbert space symmetric tensor norm principle (Banach, also [Friedland, Theorem 1, symmetric case](https://arxiv.org/pdf/1110.5689v3)). Here is a proof in the finite dimension needed. Among tuples of unit vectors maximizing the absolute form choose one maximizing the norm of their sum. If two entries $x,y$ are nonparallel, freeze the others, obtaining a symmetric bilinear form $C$ attaining the maximum $M$ in modulus at $x,y$. Polarization gives

```math
4M=|C(x+y,x+y)-C(x-y,x-y)|
\le M(\|x+y\|^2+\|x-y\|^2)=4M.
```

Hence two copies of the normalized sum also attain the maximum. The inner product of $x+y$ with the sum of the other entries is nonnegative, since reversing both signs preserves maximality of the form. Replacing the pair therefore strictly increases the norm of the tuple sum. This contradiction forces parallel entries, so a diagonal tuple suffices. For a single argument the reduction is automatic.

For one centered unit function $h$, put $`P(z)=\prod_{\ell=1}^n(h(\ell)+z)`$. The unpinned diagonal average is $`P'(0)/n`$. On the complex circle of radius $`n^{-1/2}`$, the arithmetic-geometric mean bound on the squared moduli gives $`|P(z)|\le(1+1/n)^{n/2}\le\sqrt e`$ because the cross terms sum to zero. Extracting the linear coefficient by circle averaging proves (5).

For the pinned estimate it matters that the tests are indicators. Write $`d_i=f_i(j)`$ and put

```math
r_i=\frac{2(n+1)a_i-n-2d_i}{n},\qquad
4\mathbb E_{\ell\ne j}g_i(\ell)^2=
\frac{4(na_i(1-a_i)-(d_i-a_i)^2)}{n-1}
=\frac{n^2}{n^2-1}(1-r_i^2).
```

The last step uses $`d_i^2=d_i`$. In particular $`|r_i|\le1`$. By the permanent inequality applied on the remaining holes, with $`c_n=(n^2/(n^2-1))^{(n-1)/2}=1+O(1/n)`$,

```math
2^{n-1}|B((g_k)_{k\ne i})|\le c_n\prod_{k\ne i}\sqrt{1-r_k^2}.
```

The corresponding left side for $A$ is bounded by $`\sqrt{e/n}`$ from (5), since each centered indicator has norm at most $1/2$. Thus $`n^2 2^{n-1} b_0\le 2c_n+\sqrt{e/n}`$ as required.

To sum over omissions in (3), use $`2a_i\le1+1/(n+1)+|r_i|`$ and

```math
\sum_i |r_i|\prod_{k\ne i}\sqrt{1-r_k^2}
\le\sqrt{n\sum_i r_i^2\prod_{k\ne i}(1-r_k^2)}
\le\sqrt n.
```

The inner sum selects the singleton terms of the expansion of $`\prod_i(r_i^2+(1-r_i^2))=1`$. Combining with the full product estimate $`|\mathbb E G|\le2^{-n}`$ gives

```math
n^2 2^n b_+
\le 1+2c_n(n+1+\sqrt n)+2n\sqrt{e/n}
=2n+O(\sqrt n).
```

Together with $`b_*\le b_+`$ and (4) this proves both asymptotics. In particular $`T_F\ge(1/2-o(1))n2^n`$ and the same lower bound holds for $T$. The inability to preserve scaling concerns the compatible one-hot family, while the resulting cost bound covers all identities.

## Cost of ignoring a pigeon

On the tight board the same peak calculation gives real cost at least $`(1/4-o(1))n^2 2^n`$ in both conventions. With functionality this order is attained by [the same excess identity](proof.md) with $m=n+1$ and reciprocal $`1/(1+z)`$, whose expansion has cost factor $`\int_0^1(2-u)^n\,du=(2^{n+1}-1)/(n+1)`$. Consequently a proof confined to the first $n+1$ rows is more expensive by a factor of order $n$ at the functional optimum. Even allowing the last row in multipliers alone cannot help if no source involving it is used. Fix that row arbitrarily and simplify to obtain a tight proof at no greater cost. This comparison needs a matching upper bound on the surplus board and is left open for plain axioms.
