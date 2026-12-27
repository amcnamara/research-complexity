# Nesting the two readings of a matching

Use the [binary matrix observation model](README.md#access-and-cost). Fix a public matching of $`h=\lfloor n^2/2\rfloor`$ edges. Assume that on each mask the list of labels on the matching determines the witness uniquely, if one exists with that list. Equivalently, projection of $`W(X)`$ onto the matching is injective. The observer need not know the completion map. The promise includes pinned off-matching labels, and allows dependence between the selected labels.

**Claim.** On this promise, width of order $`\sqrt{\log n}`$ is necessary for polynomially many replies and sufficient for a constant number. At width two, writing $`T_M`$ for the optimum on the promise,

```math
 h\log(226/225)-O(n+1)\le\log T_M
 \le h\log(6/5)+O(1).
 \qquad (7)
```

The commuting lower bound on even the independent two-label tests is $`h\log(4/3)-O(n+1)`$ for the log cost. Thus the upper rate in (7) strictly improves on commuting queries. The exact rate for general width-two queries is undetermined.

The lower bounds follow from the matching in [the collision argument](README.md#a-collision-that-survives-every-order). In general $`K_2\le 2^{2w^2}`$. If $`2^{2w^2}\le n/2`$, then

```math
 \log T_M\ge \frac{h}{2\cdot 2^{2w^2}}-\log 3,
```

at least linear in $n$ asymptotically. Thus polynomial cost requires $`2w^2\gt\log_2 n-1`$ eventually. All these lower tests already obey the two-row cap.

## The order and its two-sided randomness

Orient each edge of the matching. Read the first endpoints in order $`1,\ldots,h`$ and the other endpoints in order $`h,\ldots,1`$. At an endpoint of edge $i$ use only the coordinate giving its matching label $x$. Use independent matrices $`U_{i,x}`$ and $`V_{i,x}`$, uniform in $`{\rm GL}_w(\mathbb F_2)`$, for the two endpoints, independently for every index and label. Set all remaining factors to the identity. Use independent uniform binary boundary vectors. This specifies an admissible distribution before seeing any replies.

For a YES mask let $S$ be its nonempty set of projected words. With no multiplicities in this projection, the sum of products before applying the boundary vectors satisfies the recursion

```math
 Y_i(S)=\sum_x U_{i,x}Y_{i+1}(S_x)V_{i,x}.
 \qquad (8)
```

Here $S$ at step $i$ is a set of suffixes, $`S_x`$ deletes the initial letter $x$ from the words starting with it, the empty set gives zero, and the singleton empty word gives the identity. Different fibers share the randomness of the suffix.

Choose one letter $`x_0`$ with nonempty fiber using only $S$ for the proof. Condition on the suffix matrices and every matrix at level $i$ except the pair for $`x_0`$. Then (8) has the form $`UYV+Z`$ for fixed matrices $`Y=Y_{i+1}(S_{x_0})`$ and $Z$, with independent uniform invertibles $U$ and $V$. In particular, no independence of the values of the different fibers is required. Given a matrix of rank $r$, the random boundaries return one with probability $`(1-2^{-r})/2`$. Indeed the random initial row misses the left kernel with probability $`1-2^{-r}`$, after which the final bit is fair.

### Width two

For a fixed nonzero $Y$, the matrix $`UYV`$ is uniform on its rank class by transitivity of independent invertible row and column operations. There are nine rank-one matrices (outer products of two nonzero binary vectors) and six rank-two matrices (ordered bases). A fixed shift can therefore kill a nonzero contribution with probability at most $`1/6`$. Descending to a chosen nonempty fiber at each step, or applying induction to (8), gives

```math
 \Pr[Z(X)=1]\ge \tfrac14(5/6)^h
```

where $`Z(X)`$ denotes the final scalar reply in the main note. This proves the upper estimate in (7) by independent repetition. The gain comes from the two multiplications on opposite sides of a common suffix.

For the special case of two terms acting on the same suffix matrix of positive rank $r$, the two images are independent uniform matrices in that rank class. The probabilities of ranks zero, one and two for their sum are

```math
 \begin{array}{c|ccc}
 r & 0 & 1 & 2 \\[0pt]
 \hline
 1 & 1/9 & 4/9 & 4/9 \\[0pt]
 2 & 1/6 & 1/2 & 1/3
 \end{array}
```

[orbits.py](orbits.py) checks this table, all shifts and all boundaries by exact enumeration. It also counts the maps $`C\mapsto ACB`$ on the four matrix units. Of the 256 ordered pairs of matrices, 31 contain a zero matrix and yield the zero map, and each of the other 225 maps occurs once. Thus merging the zero cases in the main collision test counts the distinct two-slot maps exactly here. This does not imply that all pairs of different maps lead to a nonzero reply on one given query.

## Controlling losses of rank at growing width

A bound using only the smallest orbit would lose too much at rank one. The point is that a low-rank contribution rarely loses more rank against a fixed shift, while a high-rank one rarely falls all the way to low rank.

For $`w\ge32`$ put

```math
 \delta=2^{-w/8},\qquad
 \phi(r)=1-\delta^r,\qquad
 \epsilon=5\cdot2^{-w^2/64}.
```

For every fixed pair $`Y,Z`$ of ranks $`r,t`$, let $`R={\rm rank}(UYV+Z)`$ with $U$ and $V$ distributed as above. We claim

```math
 \mathbb E\,\phi(R)\ge (1-\epsilon)\phi(r).
 \qquad (9)
```

The case $`r=0`$ is immediate and for $`t=0`$ the rank is unchanged.

**High rank.** For $`r\ge w/4`$ there are at least $`2^{r(2w-r)}/4`$ matrices of rank $r$. Indeed take an invertible leading square of size $r$, choose the two adjacent rectangles freely and set the remaining block to make the Schur complement zero. The fraction of invertible squares is $`\prod_{j=1}^r(1-2^{-j})\ge1/4`$, by bounding the tail product from $`j=2`$ below by one minus the sum of the deficits. This elementary subcount suffices. For the exact count compare [Fulman and Goldstein, equation (1)](https://arxiv.org/pdf/1211.0504v4#page=1), [Annals of Probability](https://doi.org/10.1214/13-AOP889).

Every matrix of rank below $`w/8`$ factors through dimension $`\lfloor w/8\rfloor`$, so there are at most $`2^{w^2/4}`$ such matrices. Translation by $Z$ is a bijection. Uniformity on the rank class and $`r(2w-r)\ge 7w^2/16`$ give

```math
 \Pr[R\lt w/8]\le 4\cdot 2^{-3w^2/16},\qquad
 \mathbb E\,\delta^R \le 4\cdot 2^{-3w^2/16}+2^{-w^2/64}\le\epsilon .
```

This proves (9) since $`\phi(r)\le1`$.

**Low rank.** For $`0\lt r\lt w/4`$ and $`t\gt2r`$, the inequality $`R\ge t-r\gt r`$ suffices. Now take $`1\le t\le2r`$. Let $a$ and $b$ be the dimensions of the intersections of the column spaces and of the row spaces, respectively, of $`UYV`$ and $Z$. The former depends only on $U$ and the latter only on $V$, so they are independent. We have

```math
 R\ge r+t-a-b .
```

Indeed write the two matrices as products of full rank factors of inner sizes $r$ and $t$. Concatenating the left factors gives rank $`r+t-a`$, and stacking the right factors gives rank $`r+t-b`$. The product through dimension $`r+t`$ equals the sum, proving the inequality by the dimension of the kernel of the left factor.

For $`1\le j\le r`$, a union bound over at most $`2^{rj}`$ ordered independent lists of $j$ vectors from the original column space gives

```math
 \Pr[a\ge j]\le 2^{rj}\left(\frac{2^t}{2^w-2^{j-1}}\right)^j
 \le 2^{-(w-r-t-1)j}.
```

Under $U$ the images of each fixed list form a uniform ordered independent list, leaving at least $`2^w-2^{j-1}`$ choices at every draw. The row space has the same bound. Both tails vanish past $r$. Since $`r+t\lt3w/4`$,

```math
 \mathbb E\,\delta^{-a}
 \le 1+\sum_{j\ge1}\delta^{-j}\Pr[a\ge j]
 \le 1+\sum_{j\ge1}2^{-(w/8-1)j}\le 8/7.
```

The same holds for $b$. By independence,

```math
 \mathbb E\,\delta^R
 \le \delta^{r+t}(8/7)^2 \le \delta^r,
```

as $`t\ge1`$ and $`\delta\le1/16`$. This proves (9) in the remaining case.

### Iteration and scope

Apply (9) conditionally as in (8) and average. Iteration down the chosen fibers starts from the identity of rank $w$. Since $`\phi(r)\le [r\ne0]`$, the probability of a one-bit hit is at least

```math
 \tfrac14(1-\epsilon)^h\phi(w).
```

This proves $`\log(1+T_M)=O(1+h\,2^{-w^2/64})`$ for $`w\ge32`$. In particular

```math
 w\ge \max\{32,\lceil 8\sqrt{\log_2(10h)}\rceil\}
```

gives $`h\epsilon\le1/2`$, hence constant success probability per call. The matrices at the two ends require $`2hnw^2`$ bits in an explicit table indexed only by matching labels, plus the boundary bits and the public order. The cost measure still counts one binary reply per call. Equation (8) is a distributional identity for the proof and carries no efficiency claim for evaluating the sum.

**Domain obstruction.** On an unrestricted mask, let one edge outside the chosen matching have two possible labels, pin every other label, and enable the two projections where needed. There are two witnesses with the same projected word. All the weights in this construction ignore the difference, so the two contributions always cancel. This counterexample already respects the two-row cap. It prevents extending the upper bound by this fixed projection. It does not rule out more general matrix weights, or a distribution over several orders and projections. A full-grid improvement needs a bound uniform over all YES masks, including projections with even multiplicities.
