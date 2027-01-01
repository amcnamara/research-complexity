# Subtracting disagreement of the Hamming weights

**Author candidate.** Write $H$ for Hamming distance on the whole Boolean cube in $`N\ge1`$ bits and $r$ for exact nonnegative rank over the reals. There is an absolute constant $`C_0`$ such that

```math
 r\big((H(x,y)-[|x|\ne|y|])_{x,y}\big)\le C_0N. \qquad (1)
```

Here $`|x|`$ counts ones. In particular this works before choosing **any** Boolean function of the weight. This is a full matrix with both orientations, a zero diagonal and zeros on all hypercube edges. We construct actual nonnegative products. Their number includes every local choice of rectangle, scale and node. Each factor sees just its own word.

The obstacle is keeping the cost of an exact count below linear **at a merge**. Sending the two full counts into a table can cost quadratically many products. Sorting at each merge also gives too large a sum. We use short cyclic distances to distinguish nearby counts and a small multiple of a square to cover distant counts. When the largest period doubles, the old square pays for the increase of cyclic distance.

## Potentials on a balanced tree

Pad both words by common zeros to $`n=2^K`$, the smallest power of two at least $N$. At height $k$ a node contains $`s=2^k`$ bits. Write $t$ for the integer difference of its two counts, row minus column. Define

```math
 C_m(t)=\min_{z\in\mathbb Z}|t-mz|,\qquad
 p(t)=C_2(t),\qquad Q(t)=t^2-p(t).
```

In particular $p$ is the odd indicator and $Q$ is nonnegative. Use dyadic periods with these weights and cutoff.

```math
\begin{aligned}
 T_\ell&=(2/3)^{\ell-1},&
 B_j(t)&=\sum_{\ell=1}^{j-1}(T_\ell-T_{\ell+1})C_{2^\ell}(t)+T_j C_{2^j}(t),\\[0pt]
 j_k&=8+\lceil4k/5\rceil,&
 a_k&=\tfrac1{16}(7/16)^k,\qquad d_k(t)=a_k Q(t)+B_{j_k}(t).
\end{aligned}
```

Thus the weights in $`B_j`$ sum to one. For a step from height $k$ put $`j=j_k`$, $`j'=j_{k+1}\in\{j,j+1\}`$, $`q=2^j`$ and $`\gamma=a_k-2a_{k+1}=a_k/8`$. The useful reserve is

```math
 \frac{\gamma q^2}{32}\ \ge\ q T_{j+1}. \qquad (2)
```

Indeed this says $`(7/16)^k3^j\ge4096`$, which follows from $`3^8=6561`$ and $`(7/16)^5 3^4\gt1`$. It also gives $`a_k q^2\ge1`$ since $`qT_{j+1}=(4/3)^j\ge1`$.

The potential vanishes at zero and equals one at both unit differences. It is at least one at **every** nonzero integer. For multiples of $q$ this follows from the square and $`p(t)=0`$. Otherwise let $`2^v`$ be the largest power of two dividing $t$. We have $`v\lt j`$ and $`C_{2^\ell}(t)\ge2^v`$ for every $`\ell\ge v+1`$. The weight of these scales is $`T_{v+1}`$, giving at least $`(4/3)^v`$.

## Local identity

For two children of size $s$ let $`t=A-C`$ and $`u=D-F`$ for their respective row counts $`A,D`$ and column counts $`C,F`$. Define

```math
\begin{aligned}
 G_m(t,u)&=C_m(t)+C_m(u)-C_m(t+u),\\[0pt]
 \Delta(t)&=B_{j'}(t)-B_j(t),&
 R_k(t)&=\gamma Q(t)-\Delta(t).
\end{aligned}
```

Let $`w_\ell`$ denote the coefficient of $`C_{2^\ell}`$ in $`B_{j'}`$. The merge has the exact decomposition

```math
\begin{aligned}
 d_k(t)+d_k(u)-d_{k+1}(t+u)
 &= R_k(t)+R_k(u)+a_{k+1}Q(t-u)\\[0pt]
 &\quad + (1/3-2a_{k+1})G_2(t,u)
       +\sum_{\ell=2}^{j'}w_\ell G_{2^\ell}(t,u). \qquad (3)
\end{aligned}
```

To check it, the two squares at the children satisfy the parallelogram identity. As $`p(t-u)=p(t+u)`$, the parity correction gives

```math
 2Q(t)+2Q(u)-Q(t+u)=Q(t-u)-2G_2(t,u).
```

The period-two weight $`w_1=1/3`$ covers this subtraction since $`2a_{k+1}\le1/8`$. This correction is essential for getting exactly one per differing leaf.

## Two rank estimates for the square terms

On any Cartesian rectangle we can extend a product by zero on each side outside the rectangle. We can charge a nonnegative table by the number of distinct row scores if it depends on the row only through that score. For each value take the row indicator times the corresponding nonnegative function of the column.

**Folding.** For two integer scores in a common interval of length $b$ the table $`Q(A-C)`$ costs at most $`2\lceil\log_2\max(1,b)\rceil`$. Fold both scores about an integer midpoint $z$ by replacing them with their distances to $z$. Difference parity stays unchanged, and the loss of squared difference is

```math
 4(A-z)_+(z-C)_+ + 4(z-A)_+(C-z)_+ .
```

The new interval has length at most $`\lceil b/2\rceil`$. At length one the squared difference is the parity, so nothing remains. This is the [integer parity variant](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) of [Hrubeš's squared distance fold, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6). In (3) apply it to $`A-D`$ and $`C-F`$ in $`[-s,s]`$.

**Changing the period.** We claim

```math
 r\big((R_k(A-C))_{0\le A,C\le s}\big)
   =O\big(\log(2s)+q+(1+s/q)^2\big). \qquad (4)
```

When $`j'=j`$ folding suffices. Otherwise $`\Delta(t)=T_{j+1}(C_{2q}(t)-C_q(t))`$, between zero and $`q T_{j+1}`$. Divide the residues modulo $`2q`$ into 16 consecutive bins of width $`q/8`$. Work on each of the 256 pairs of bins, leaving all higher digits unrestricted.

* If some pair of residues in these bins has circular distance less than $`q/4`$, every pair has distance at most $`q/2`$ by the triangle inequality. Here $`C_q=C_{2q}`$ and ordinary folding pays for the rectangle.
* Otherwise $`|A-C|\ge q/4`$ throughout. Split $`R_k=(qT_{j+1}-\Delta)+(\gamma Q-qT_{j+1})`$. The first part is nonnegative and costs at most $`2q`$ products by row residue, once across all higher digits. For the second part, subdivide by the two quotients on division by $`2q`$ and by both parities. This uses at most $`4(1+s/(2q))^2`$ subrectangles. Within one nonempty subrectangle, the count intervals are disjoint and ordered because each quotient and bin is fixed and the bins differ. Let $g$ be the gap between their nearest attained endpoints. Write $`|A-C|=g+z_A+w_C`$ for the nonnegative offsets from those endpoints and $`p=p(A-C)`$, constant there.

The second part on this subrectangle is

```math
 \big(\gamma(g^2-p)-qT_{j+1}\big)
 +\gamma(2gz_A+z_A^2)+\gamma(2gw_C+w_C^2)+2\gamma z_Aw_C .
```

Since $`g\ge q/4`$ and $`q\ge256`$, we have $`g^2-p\ge q^2/32`$. Thus (2) gives four nonnegative products including the constant. This proves (4). Splitting off the periodic part **before** subdividing by the higher digits keeps its cost additive.

## Cyclic distance at a merge

For dyadic $`m\ge2`$, the nonnegative table $`G_m(A-C,D-F)`$ costs $`O(m\log m)`$, uniformly in the sizes of the four counts. We give the details since pointwise nonnegativity alone would allow a quadratic cost in the period.

**On the line.** Put $`\lambda(v,w)=|v|+|w|-|v+w|`$ for differences $v$ and $w$ of integer row and column scores, each pair in a common interval of length $`O(m)`$. Translate each pair into $`[0,M]`$ with the same power of two $`M=O(m)`$. On each side encode the two scores by two unary lists of length $M$, ones first. Between the two sides the Hamming distance starts at $`|v|+|w|`$. Merging both lists on each side into a single sorted list reduces it to $`|v+w|`$.

Use the [bitonic merge of Batcher](https://doi.org/10.1145/1468075.1468121). Reverse the second list. In the concatenation the ones form a cyclic interval. Compare opposite positions, sending their maximum to the first half and their minimum to the second half. With at most half ones the second half is zero and the first is again a cyclic interval of ones by projection. With more ones apply the same argument to zeros, making the first half all ones. Recurse on both halves. The fixed permutation preserves distance. At each comparator the loss between sides is two precisely for the two ordered pairings of $`01`$ with $`10`$, and zero otherwise. These are two products of local indicators with coefficient two. Summing over the $`O(M\log(2M))`$ comparators gives the asserted price for $`\lambda`$.

**On a circle.** For $`m\lt16`$ use at most $`m^2`$ products by row residues, using the triangle inequality. Otherwise write $`m=16b`$, $`h=m/2`$. Reduce the four counts modulo $m$ and fix their bins of width $b$ separately. This gives at most $`16^4`$ rectangles. The center for a lag is the difference of the two bin starts modulo $m$. Each lag differs from its center by less than $b$ on the circle. Each center is a multiple of $b$. All representatives used below are differences of row and column scores, obtained by adding constants to residue differences on the **entire** rectangle. Their sums and negatives still use scores in intervals of length $`O(m)`$.

1. If neither center is $h$, choose signed representatives $`v,w`$ in $`[-h,h]`$ by lifting the centers there and keeping the within-bin offsets. Then

```math
 G_m=\lambda(v,w)+2(|v+w|-h)_+ .
```

The excess costs $`O(m)`$ by the row score of $`v+w`$.

2. Otherwise exchange the two lags if necessary and write $`t\equiv h+v`$ with $`|v|\lt b`$. If the other center has circular distance at least $`2b`$ from $h$, choose $`u\equiv w`$ with $`|w|\le h-b`$. Thus $`|v+w|\le h`$ and

```math
 G_m=(h-|v|)+|w|-(h-|v+w|)=\lambda(-w,v+w).
```

3. In the remaining case write $`u\equiv h+w`$ with $`|w|\le2b`$. Now $`|v+w|\le3b`$, so

```math
 G_m=(b-|v|)+(2b-|w|)+(3b-|v+w|)+(2h-6b).
```

Each term is nonnegative and uses at most $`O(m)`$ products by the corresponding row score. These alternatives include wraparound of both counts and both lags. In particular choosing the sign of a representative never requires testing a joint row and column condition inside a rectangle.

## Total cost and specialization

Summing the cyclic estimates in (3) through $`2^{j'}\le2q`$ costs $`O(q\log q)`$. Including the other terms, each merge of two children of size $s$ costs

```math
 O\big(q\log q+\log(2s)+(1+s/q)^2\big)
 =O\big((k+1)2^{4k/5}+2^{2k/5}\big)
```

since $`256s^{4/5}\le q\lt512s^{4/5}`$. There are $`n/2^{k+1}`$ merges at that step. Summation costs $`O(n)`$ by convergence of $`\sum_{k\ge0}((k+1)2^{-k/5}+2^{-3k/5})`$. The merges telescope to $`H-d_K(|x|-|y|)`$. Finally $`d_K(|x|-|y|)-[|x|\ne|y|]`$ is nonnegative and costs at most $`N+1`$ products by row weight. This proves (1), including the single-leaf case.

For any label function $g$ of weight replace the root subtraction by $`[g(|x|)\ne g(|y|)]`$ in this last step. The same estimate holds, with all merge products independent of the output labels. For a Boolean output restrict to the accepting-by-rejecting rectangle. This gives $`L-J`$. Adding the single product $`(1-e)J`$ works at every real $`0\lt e\le1`$. Tensoring two lists uses at most $`(C_0N+1)^2`$ labels on the grouped sides at the **same** shift. No limit or choice of a favorable shift enters the proof.
