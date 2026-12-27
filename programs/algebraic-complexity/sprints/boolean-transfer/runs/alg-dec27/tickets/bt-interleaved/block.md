# Rank comparison for a block of vertices

This is the local estimate for the [random order proof](README.md). Fix a width $w$ divisible by eight and at least 128. Put

```math
 u=w/4,\quad \delta=2^{-w/8},\quad
 \eta=\delta^u=2^{-w^2/32},\quad
 \phi(t)=1-\delta^t .
```

## Statement

A black word $a$ specifies one tuple at each of $p$ black sites. A white word $b$ does the same for $q$ white sites. At each site and possible tuple independently draw a uniform invertible binary matrix of size $w$. Write $`U(a)`$ and $`V(b)`$ for the ordered products within the colors, white in reverse exposure order. Use the **same** matrix every time the same tuple at the same site occurs.

Fix any block matrix $`M=(Y_{ab})`$ with blocks of size $`w\times w`$ over $`\mathbb F_2`$. It can be random provided we first condition on it and keep the site matrices of this block independent and fresh. Define

```math
 Y=\sum_{a,b} U(a)Y_{ab}V(b)
   =\begin{bmatrix} U(a_1)&\cdots&U(a_s)\end{bmatrix}
     M
     \begin{bmatrix} V(b_1)\\[0pt]\vdots\\[0pt] V(b_t)\end{bmatrix}.
 \qquad (1)
```

Take two specified block positions with distinct black words and distinct white words. After relabeling these are $`(a_1,b_1)`$ and $`(a_2,b_2)`$. Suppose

```math
 Y_{a_1 b_2}=Y_{a_2 b_1}=0,\qquad
 r_i={\rm rank}(Y_{a_i b_i}) \quad (i=1,2).
```

The two specified diagonal blocks can also vanish. Write $`R={\rm rank}(Y)`$. If at most $`K=16w^2`$ sites in total vary among the words under consideration, then

```math
 \mathbb E\,\phi(R)
 \ \ge\ (1-2\eta)\frac{\phi(r_1)+\phi(r_2)}2.
 \qquad (2)
```

We allow any number of other blocks and any dependencies among their values. Constant sites cost no losses in the proof. One can keep their factors as fixed invertible multipliers after conditioning. We use $`K\le 2^{w/4}`$, which holds at 128 and persists since increasing $w$ by eight multiplies the right side by four and the left side by less than four.

## Keeping a specified block from losing much rank

Choose the diagonal block of larger rank. Set $`r=\min(u,\max(r_1,r_2))`$. We will show

```math
 \mathbb E\,\delta^{\min(r,R)}\le \tfrac{17}{16}\delta^r.
 \qquad (3)
```

Reveal one site at a time, from the inside of (1) outwards, keeping the block on the chosen path. For example, first contract the last black site for every fixed shorter black prefix and fixed white word. Then shorten the black prefix again until no black sites remain, then do the white sites starting next to the coefficient. At every step the previous array is fixed. For the next block on the chosen path the update has form $`UB+Z`$ or $`BU+Z`$, where $B$ is the previous block on that path. After conditioning on the other tuples at this site, $Z$ is fixed and the chosen $U$ is still uniform invertible. This conditioning works even though many entries of the previous array used the same suffix matrices. Future sites remain unexposed.

Let $s$ and $`s'`$ be the ranks of the old and new block, each capped at $r$. For $`1\le j\le s`$,

```math
 \Pr[s'\le s-j]\le 2^{-(w-r-1)j}.
 \qquad (4)
```

For a left update restrict the domain to an $s$-dimensional subspace on which $B$ is injective. A drop by $j$ forces $j$ independent vectors there into the new kernel. There are at most $`2^{sj}`$ ordered lists to test. For each list, $U$ must send the independent images under $B$ to prescribed vectors. Its images are a uniform ordered independent list, with at least $`2^{w-1}`$ choices at each draw. This proves (4). Transpose for a right update. With a constant tuple the rank stays unchanged.

Conditional on the past, sum the tail for $`L=\max(0,s-s')`$ to get

```math
 \mathbb E\,\delta^{s'}
 \le \delta^s\mathbb E\,\delta^{-L}
 \le \delta^s\left(1+\sum_{j\ge1}\delta^{-j}\Pr[L\ge j]\right)
 \le \delta^s(1+2^{-5w/8+2}).
```

Here $`w-r-1-w/8\ge 5w/8-1`$. The starting capped rank is $r$. Iterating at most $K$ losses gives (3), since

```math
 (1+2^{-5w/8+2})^K
 \le \exp(2^{-3w/8+2})\le 17/16.
```

## Recovering one extra dimension

If both child ranks are positive and $`\max(r_1,r_2)\lt u`$, the two diagonal blocks with vanishing cross terms show that $`{\rm rank}(M)\ge r_1+r_2\ge r+1`$. We claim

```math
 \Pr[R\ge r+1]\ge 3/4.
 \qquad (5)
```

First take any fixed nonzero column indexed by black words, with a vector of length $w$ at each word. Multiplication by the block row of (1) kills it with probability at most $`k_B/(2^w-1)`$, where $`k_B`$ counts varying black positions. Follow one word carrying a nonzero vector through the same inner-to-outer contractions. Until the vector on its path dies, the next chosen invertible sends that vector to a uniform nonzero vector. At most one value cancels the other terms. A union bound over varying positions proves the claim. Constant positions preserve nonzeroness.

Choose $`r+1`$ independent columns of $M$. Each nonzero combination is covered by the preceding test. Union over their $`2^{r+1}-1`$ nonzero combinations. Whenever these columns survive independently, choose $`r+1`$ independent rows of the resulting matrix, using only what has been exposed. Apply the transposed test to the fresh white matrices, with $`k_W`$ varying positions. The total failure probability is at most

```math
 \frac{(k_B+k_W)(2^{r+1}-1)}{2^w-1}
 \le \frac{K\,2^u}{2^w-1}\le \tfrac14 .
```

The columns and rows here serve as witnesses in the proof. The query never needs to find them.

## Combining the bounds

When $`\max(r_1,r_2)\ge u`$, (3) implies $`\mathbb E\,\delta^R\le 17\eta/16`$. This implies (2) because the mean child potential is at most one.

For two positive ranks below $u$, whenever $`R\gt r`$ the difference $`\delta^{\min(r,R)}-\delta^R`$ is at least $`(1-\delta)\delta^r\ge 3\delta^r/4`$. Thus (3) and (5) give

```math
 \mathbb E\,\delta^R
 \le (17/16-9/16)\delta^r
 \le (\delta^{r_1}+\delta^{r_2})/2 .
```

If just one child has positive rank below $u$ and the other has rank zero, (3) gives at most $`17\delta/16\le 1/2`$ for the expected deficiency. If both vanish the claimed potential lower bound is zero. These cases finish (2).

[Potential.lean](Potential.lean) proves this last comparison on a finite uniform sample space with rational $`0\le\delta\le 1/4`$ and positive integral cutoff $u$. The hypotheses `moment` and `gain` are (3) and (5) after clearing denominators. The matrix estimates establishing those hypotheses and the use of (2) over the random order are hand proofs.
