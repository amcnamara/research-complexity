# A signed weight test needs growing rank at positive density

**TRANSFER · numerical part of the [nested obstruction](chain.md).** This part uses one external vector subsequence theorem. The [binary mask and support conclusions](chain.md#4-binary-masks-and-fractional-packings) are independent of it.

## Statement and use

Fix an integer $`r\ge1`$ and $`0\lt\delta\le1`$. Suppose $A$ is any finite nonnegative real matrix of ordinary rank at most $r$. Let $W$ be a real matrix of signed charges satisfying

```math
 \langle W,P\rangle\le1\quad\text{whenever }P=uv^\top,\qquad 0\le P\le A .
```

Then the number of columns with net charge $`\sum_i W_{ij}A_{ij}\ge\delta`$ is bounded solely in terms of $r,\delta$. There is no restriction on the number of rows or on the range of the positive entries.

For the application, let each raw block have at most $Cn$ column rays, with a fixed constant $C$. After [splitting](chain.md#3-separate-the-two-costs) each column has charge at most one. At rank at most a fixed $R$, the statement gives block charge at most $`\delta Cn+O_{R,\delta}(1)`$. At larger rank the charge is at most $Cn$. There are at most $D+1$ nonzero blocks and at most $`(D+1)/R`$ large-rank blocks. Divide by $`n^3`$, take the limit superior, then let $\delta$ tend to zero and $R$ tend to infinity. The total raw charge is $`o(n^3)`$ uniformly over these tests. The summand contributes at most $a$ by (8) of the linked proof.

## Extracting columns

Call a column heavy if its net charge is at least $\delta$. Its positive contribution is at most one since a single column restricted to the positive weights is an allowed product. Its negative contribution has absolute value at most one as well. Thus on any $L$ heavy columns the sum of $`|W_{ij}|A_{ij}`$ is at most $2L$.

Assume there are arbitrarily many heavy columns. For any prescribed large integer $N$, more than $`(2^N)^r`$ heavy columns suffice for the following argument. Among spans of heavy columns choose a subspace maximizing their count divided by $`(2^N)^{\dim U}`$, as in the support proof. In dimension $d$ of this span, every proper subspace contains at most a $`2^{-N}`$ fraction of the heavy columns there. One can greedily pick $N$ of them with every at most $d$ linearly independent. At any step fewer than $`2^N`$ proper subspaces spanned by subsets of the previously selected columns must be avoided. If $d=1$, all selected columns are proportional and together have charge at most one, impossible for $N\delta\gt1$.

For each $`2\le d\le r`$, choose a target length $L$ and separation $q$ as specified below. Take $N$ at least the maximum of the finitely many thresholds from [Pór, Theorem 1.3](https://arxiv.org/pdf/1805.07197v1#page=2). In a basis of the selected span, the theorem supplies $L$ columns with strictly positive coordinates $`x_{sj}`$ such that each ratio of two distinct coordinates increases by a factor greater than $q$ between successive columns, or its reciprocal does. Restrict to these columns. Write

```math
 A_{ij}=\sum_{s=1}^d a_{is}x_{sj},\qquad
 b_{isj}=|a_{is}|x_{sj},\qquad M_{ij}=\max_s b_{isj}.
```

The coefficients $`a_{is}`$ can have either sign. Columns omitted from the test are assigned zero product entries. Ignore rows with all coefficients zero.

## Where two terms are close

Put $`B=\binom d2`$, $`\lambda=2^{-B-1}`$ and $`G=d+B`$. Take $`L\gt2G/(\lambda\delta)`$. Choose $H$ large enough that $`\epsilon=d/H\le\delta/32`$. Then take $`q\gt H^2`$ so large that

```math
 \beta=2dH/\sqrt q,\qquad B\beta\le\lambda\delta/16 . \qquad (9)
```

At an entry call the column exceptional for this row if the second largest term $b$ is at least $`M_{ij}/H`$. Use one fixed rule to break ties. Assign the exceptional entry the unordered pair of its two leading indices. Every pair can be assigned at most once per row, by the separation of coordinate ratios. Thus the exception set $`E_i`$ has size $`e_i\le B`$.

At an ordinary entry all terms other than the largest sum in absolute value to at most $`\epsilon M_{ij}`$. Nonnegativity forces the largest term to have positive sign. In particular

```math
 (1-\epsilon)M_{ij}\le A_{ij}\le(1+\epsilon)M_{ij}.
```

If $j$ is exceptional for pair $`s,t`$, put $`g_k=\sqrt{x_{sk}x_{tk}}`$. At any ordinary $k$ of this row,

```math
 A_{ij}\frac{g_k}{g_j}\ \le\ \beta A_{ik}. \qquad (10)
```

Indeed $`b_{isj}b_{itj}\ge M_{ij}^2/H`$. At $k$ the smaller of the same two terms is at most $H/q$ times the larger by ratio separation, so their product is at most $`(H/q)M_{ik}^2`$. Dividing cancels the two coefficient magnitudes, both nonzero. Take square roots and use $`A_{ij}\le d M_{ij}`$ and $`M_{ik}\le2A_{ik}`$. This works even if the two leading terms nearly cancel at $j$.

## One product violates the charge test

Select each column independently with probability one half to form $C$. Choose one of $G$ tests uniformly. Each test uses just one nonnegative product, set to zero outside $C$. The row multiplier in each case can depend on $C$.

* For a coordinate $s$, use column values $`x_{sj}`$ on $C$. If $`C\cap E_i`$ is empty, take multiplier $`2^{e_i-B}(1-\epsilon)|a_{is}|`$ on row $i$. Otherwise take zero. Every product entry is at most $`A_{ij}`$ by the ordinary estimate.
* For a pair $`s,t`$, use the values $`g_k`$ on $C$. If $`C\cap E_i=\{j\}`$ and $j$ is assigned this pair, take multiplier $`2^{e_i-B-1} A_{ij}/g_j`$. Otherwise take zero. At $j$ this is affordable, and (9)–(10) verify domination at every other selected column.

Write $P$ for the tested product and $`U=G\,\mathbb E P`$. For an ordinary entry the coordinate tests contribute exactly $`\lambda(1-\epsilon)\sum_s b_{isj}`$ to $`U_{ij}`$, since the selection event has probability $`2^{-e_i-1}`$. This is between $`\lambda(1-2\epsilon)A_{ij}`$ and $`\lambda(1+\epsilon)A_{ij}`$. The pair tests add at most $`B\beta A_{ij}`$. For an exceptional entry, only its assigned pair contributes, on an event of probability $`2^{-e_i}`$, giving exactly $`\lambda A_{ij}`$. Thus

```math
 |U_{ij}-\lambda A_{ij}|\le(\lambda\delta/8)A_{ij}.
```

By the absolute weight bound on the selected columns,

```math
 G\,\mathbb E\langle W,P\rangle
 \ge\lambda\delta L-(\lambda\delta/8)\,2L
 \gt G.
```

Some allowed product therefore violates the test. This proves the necessary rank growth. No bound on the number of inequalities follows by reversing this argument.

## Source and status

* Fawzi and Parrilo, [v1, 11 April 2014, Definition 2, (8) and Theorem 2](https://arxiv.org/pdf/1404.3240v1#page=6), [journal](https://doi.org/10.1007/s10107-015-0937-7), give precisely this signed functional test for $`\tau_+`$. The test permits every product dominated entrywise by the matrix. The elementary implication for physical slacks is proved in [Section 1](chain.md#1-the-proposed-charge-on-physical-inequalities).
* **External preprint P1 for this ticket only.** Attila Pór, [v1, 18 May 2018, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/1805.07197v1#page=2). For $`d\gt1`$, $`q\gt1`$ and every desired length, a sufficiently long real vector sequence in dimension $d$ with every $d$ elements independent has, after one invertible linear transformation, a subsequence of that length with the positive coordinates and the pairwise ratio growth stated above. The triangular refinement is unused. The arXiv record inspected lists v1. No publication or independent proof audit was established here. The unrestricted numerical implication depends on this theorem. No Tverberg partition result is assumed.
* The step from the coordinate ratios to a violated signed charge is an author argument. [Verification record](verification.md) gives tests and search scope. This result concerns linear certificates with the given unit constraint, not the nonnegative rank itself.
