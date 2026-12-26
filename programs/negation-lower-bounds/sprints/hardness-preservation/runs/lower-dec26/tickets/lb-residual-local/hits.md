# Simultaneous hits after the private coordinates have been chosen

Fix $`t\ge1`$ and sets of positions $`H_1,\ldots,H_t`$ with $`|H_j|\ge\alpha k`$ for fixed $`\alpha\gt0`$. They may overlap and can depend on the length. By successive selection we can shrink them to disjoint sets of a common size $`h_0=\lfloor\alpha k/(2t)\rfloor`$. Use the smaller sets here. Let $`\phi`$ be uniform among invertible affine maps of $`\mathbb F_m`$. Put $`p=h_0/m=\Theta(1/k)`$.

For the $k$ evaluations $`Y(1),\ldots,Y(k)`$ of a uniform polynomial of degree below $c$, there is a constant $`\beta\gt0`$ independent of the sets and length such that with probability at least $`3/4`$ the following is true **for every subset** $K$ of its image of size at least $`k/3`$.

```math
\Pr_\phi[\phi(K)\cap H_j\ne\varnothing\ \text{for all }j]\ge\beta. \qquad (5)
```

The probability over the polynomial in this statement is for large lengths. We prove it for any law with $c$-wise independent uniform evaluations. A pairwise bound for one set would give no common lower bound on all $t$ hits.

## An incidence estimate

For a single $`H_j`$ let $`I_y(\phi)=[\phi(y)\in H_j]`$. For any nonnegative function $W$ on the affine group, set $`\mu=\mathbb E_\phi W`$ and $`a_y=\mathbb E_\phi[W(I_y-p)]`$. Then

```math
\sum_{y\in\mathbb F_m} a_y^2\le 2p\,\mathbb E_\phi W^2. \qquad (6)
```

Indeed a distinct pair of points maps to a uniform ordered pair of distinct points. Thus the centered indicators have variance $`p(1-p)`$ and covariance $`-p(1-p)/(m-1)`$ off the diagonal. For arbitrary real $`b_y`$,

```math
\mathbb E_\phi\left(\sum_y b_y(I_y-p)\right)^2
 =\frac{m p(1-p)}{m-1}\sum_y b_y^2
   -\frac{p(1-p)}{m-1}\left(\sum_y b_y\right)^2
 \le 2p\sum_y b_y^2.
```

Take $`b_y=a_y`$ and apply Cauchy–Schwarz against $W$. This proves (6), including the case of zero left side.

## Independent blocks of evaluations

Divide the evaluation indices into $`q=\lfloor k/r\rfloor`$ full blocks of size $`r=\lfloor c/t\rfloor`$, leaving fewer than $r$ indices aside. Thus $`q=\Theta(\log k)`$ and any $t$ distinct full blocks together are independent uniform draws by interpolation. Use $`\lambda=1/8`$. For a subset $A$ of a block define

```math
N_j(A,\phi)=\sum_{i\in A}[\phi(Y(i))\in H_j].
```

We claim that, with probability $`1-o(1)`$, for every ordered choice of $t$ distinct blocks and every choice of subsets $`A_j`$ in them with $`|A_j|\ge\lambda r`$,

```math
\mathbb E_\phi \prod_{j=1}^t N_j(A_j,\phi)
 \ \ge\ (\lambda r p/4)^t . \qquad (7)
```

First, with probability $`1-o(1)`$ no affine map puts more than $`M=\lceil\ln m\rceil`$ evaluation indices in any one $`H_j`$. For fixed $`\phi,j`$, the probability of at least $M$ hits is at most $`\binom{k}{M}p^M\le(\exp(1)kp/M)^M`$ by independence through order $`M\le c`$. This beats the union over fewer than $`t m^2`$ choices. The count uses indices even when values coincide.

To prove (7), grow the product along the ordered blocks. Expose the first $`j-1`$ blocks only, and for any choices on them let $W$ be the product so far. Start with $`W=1`$. It suffices to consider previous choices satisfying

```math
0\le W\le M^{j-1},\qquad \mu=\mathbb E_\phi W\ge(\lambda r p/4)^{j-1}.
```

Declare a field point bad if $`\mathbb E_\phi[W I_y]\lt p\mu/2`$ for the next set $`H_j`$. By (6) their fraction is at most

```math
\frac{8\mathbb E_\phi W^2}{mp\mu^2}
 \le\frac{8 M^{2(j-1)}}{mp(\lambda r p/4)^{2(j-1)}}=o(1).
```

Here $`mp=\Theta(k)`$ and $`rp=\Theta(1/\log k)`$. Denote a uniform upper bound on this fraction by $`\epsilon_m=o(1)`$. The next block is independent of the exposed ones. The conditional probability that at least $`\lambda r/2`$ of its indices are bad is at most $`2^r\epsilon_m^{\lceil\lambda r/2\rceil}`$. A union bound over all at most $`2^{(j-1)r}`$ previous subset choices and at most $`t q^t`$ orders and steps still gives $`o(1)`$. We did **not** condition the new draws on the event bounding the maximum over maps. That event is imposed after the preceding estimate, to bound $W$ for all the choices used by induction.

Every subset of size at least $`\lambda r`$ in the new block thus has at least $`\lambda r/2`$ good indices. Its new product has mean at least $`(\lambda r p/4)\mu`$. This proves (7).

## From the blocks to every private set

For any $K$ as in (5) take one evaluation index per member. Let $A$ be that set of indices. At least $`q/8`$ full blocks meet $A$ in at least $`\lambda r`$ indices eventually. Otherwise $`|A|\le(q/8)r+q\lambda r+r\lt k/3`$. Thus for large lengths there are at least $`(q/16)^t`$ ordered choices of distinct such blocks. In expanding the product of the total counts, these choices use disjoint lists of index tuples. Sum (7) with $`A_j`$ equal to the restriction of $A$ to the indicated block. This gives

```math
\mathbb E_\phi Z_A\ge(q\lambda r p/64)^t\ge b\gt0,\qquad
Z_A=\prod_{j=1}^t N_j(A,\phi)
```

for a fixed $b$ independent of the subset. Here the notation $`N_j`$ extends by the same sum to any index set. We used $`qr=k-o(k)`$ and $`kp`$ bounded below.

For the second moment it suffices to use $`A=I`$, the full set of evaluation indices. For each fixed map and set, the $`2t`$-th moment of the full count is bounded by a constant, by expanding the power and grouping tuples by their number $d$ of distinct indices. They contribute at most $`O_t((kp)^d)`$ using $`2t\le c`$. By Hölder, $`\mathbb E_Y\mathbb E_\phi Z_I^2\le C`$ for a constant $C$ depending only on the fixed parameters. By Markov, with probability at least $`7/8`$ over the evaluations, $`\mathbb E_\phi Z_I^2\le8C`$. Together with (7) this leaves probability at least $`3/4`$. On this event all the subsets above satisfy

```math
\Pr_\phi[Z_A\gt0]\ge b^2/(8C)
```

by Cauchy–Schwarz. This proves (5).

## One map for many rows

For any desired fixed number $N$ of rows, first take $L$ fixed with $`\beta L/2\ge N`$, choosing $`\beta`$ from (5). Use the independent polynomials in [the common minimization](rows.md). With probability at least $`1/2`$ at least half the rows satisfy the universal assertion (5), by Markov on the number failing. On the simultaneous event that (3) also holds, choose the private sets $`K_i`$ there. Over a **single** uniform affine map the expected number of those sets meeting all $t$ requirements after relabelling is at least $`\beta L/2`$. Some map therefore succeeds on at least $N$ rows. One can also insist on any additional property of the original samples that holds with probability $`1-o(1)`$, including a property required for every affine map. The proof never requires independence among the chosen $`K_i`$.
