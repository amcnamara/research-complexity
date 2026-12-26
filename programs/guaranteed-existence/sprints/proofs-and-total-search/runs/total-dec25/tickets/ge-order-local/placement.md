# Placement and the actual triangle refinement

Let $k\to\infty$, $m\le n$ and use [the family (1)–(3)](lines.md) at `c9788c3eb12cb8a8119d4197a4dbdc616498b963`. This includes [the locally uniform prescription (24)](../ge-order-completions/scope.md). In particular $`h=b_1`$, $m\ge2h-1$. Use arbitrary uncovered moments, delete sources, and put the resulting law on a uniform $m$-subset beating a uniformly ordered independent tail. Call this functional $Y$. It has mass one and is supported on source-free tournaments. Define $\Delta$ as the maximum absolute value of $Y$ on any conjunction fixing a directed triangle with any other comparison literals of either polarity. We can even restrict the maximum to degree at most $n$.

Put
```math
L=\log_2 n,\quad z=\log_2(n/m),\quad
t=k-2,\quad b=b_{k-1}=2b_k,\quad B=b+1 .
```
**Candidate theorem.** For $`B\le L^c`$ with fixed $c$ we have
```math
-\log_2\Delta\le
 t z+z\min(z,B)-\tfrac12\min(z,B)^2+O_c(L\log L).
\qquad (9)
```
Consequently the leading exponent is at most $1/4$ for $`b_k=o(k)`$, in particular at $`m=2^{k+1}-1`$ near $\sqrt n$. Indeed $`t z\le k(L-k)\le L^2/4`$ and $`Bz=o(L^2)`$ there. The same ceiling holds throughout $`\log_2 m\ge L/\sqrt2`$ with $B$ polynomial in $L$, since $`(\log_2 m)z+z^2/2\le L^2/4`$. For $`b_k`$ of order $k$ near $m=\sqrt n$ the bound can be weaker.

This is a restriction on how much a single witness can be rescaled subject to absolute value at most one on every violation refinement. The cheapest general proof remains a separate question. No degree reduction, integrality transfer or control of the total variation of the completion is assumed. Even if the tail order and label assignment are chosen differently before drawing the internal tournament, a uniform relabeling of the placed functional cannot increase the peak. For the test below the internal covered observations are unchanged by any such relabeling.

## Choosing one large star and a final set

Fix $t$ centers, one distinguished. Take $0\le w\le z$. Use a random parameter $x$ with density $2x$ on $[0,1]$. For each other label independently given $x$,

1. Assign it to the final set $S$ with probability $`p=B2^{-w}/(m-t)`$.
2. If still available, assign it as a leaf to one of the $t-1$ ordinary centers with probability $q=b/(m-t-B)$ **per center**, disjointly.
3. If still available, assign it as a leaf of the distinguished center with probability $x$.

These choices are valid for large $k$ because $kB/m=o(1)$. Require every assigned leaf to lose to its center and denote this conjunction by $U$. Test $U F(S)$ with the [no-winner convention (4)](lines.md#disjoint-stars-and-a-deletion-rule). All choices are made independently of placement and of the tournament. Integrating out $x$ just gives a finite probability distribution on tests. Write $`(a)_j`$ for a falling factorial. We prove
```math
\mathbb E_{\rm test}Y(U F(S))\ge
\frac{(m)_t}{(n)_t}\,\frac{2^{-wB}}{m^2(8B)^{2t}} .
\qquad (10)
```

## The internal calculation

For any exact pattern of internal and external centers, $F(S)$ reduces to its restriction to the internal members of $S$. Put $`r=|S\cap\text{block}|`$. Any internal leaf assigned to an external center kills the conjunction. Check this condition first for the ordinary centers. Let $\mathbf a$ be the sizes of the internal ordinary stars including their centers and only internal leaves. Put $`C=r+\sum a_j`$. These variables are fixed before using step 3. When $r=0$ the response vanishes. The response also vanishes for $1\le r\lt B$ by (4), since the number of internal centers is at most $t$.

When the distinguished center is internal, $G=m-C\ge1$ counts that center and the still available internal labels. For $1\le g\le G$ its resulting size has probability
```math
\int_0^1 2x\binom{G-1}{g-1}x^{g-1}(1-x)^{G-g}\,dx
=\frac{2g}{G(G+1)} .
```
This follows by integration by parts. Tail conditions only involve external ordinary centers and are independent of $x$. Thus (4) and (5) give the exact internal mean
```math
\frac{2D}{G(G+1)\prod a_j}.
\qquad (11)
```
By (6) this is nonnegative when $C\le h/2$.

When the distinguished center is external, step 3 must select no internal leaves. The probability is $`(1-x)^{m-C}`$. Given success the internal factor is (4) for $\mathbf a$ alone, identically zero at $C\le h$ by uniform agreement. Its magnitude is at most $`2^{h+2}`$ everywhere by (3) and deletion, including when there are no internal centers.

## A positive contribution

Measure everything relative to placing all $t$ centers inside, which has probability $`(m)_t/(n)_t`$. On that event require $r=B$ and $`a_j=B`$ for all ordinary centers. This costs probability at least
```math
2^{-wB}(4B+2)^{-t}.
\qquad (12)
```
For $r$ first use $w=0$. The binomial of integer mean $B$ has a mode there by the adjacent probability ratio. At least half the mass lies at or below twice the mean by Markov's inequality. Thus the mode has probability at least $1/(4B+2)$. Changing $w$ loses at most the factor $`2^{-wB}`$ at this count. Given $r=B$ the ordinary leaf counts are multinomial on $m-t-B$ trials, with mean $b$ each. Expose counts successively. After $j$ successful counts the next is binomial on $m-t-B-jb$ trials with probability $q/(1-jq)$, still of integer mean $b$. The same bound proves (12).

Here $C=tB\le h/2$ for large $k$. By (6) and the case following it, $D\ge1$. There are no tail conditions. Therefore (11) gives a positive contribution of at least
```math
\frac{2^{-wB}}{m^2 B^{t-1}(4B+2)^t}.
\qquad (13)
```

## Bounding all possible losses

Suppose exactly $d$ named centers are external and $u=t-d$ internal, and skip impossible patterns. The placement probability divided by the reference probability is $`(n-m)_d/(m-u)_d`$. Among the $N=n-m-d$ other tail labels let $`J_i`$ count assigned leaves of each external center and $`\rho_i`$ be their respective single-label assignment probabilities given $x$. The mean probability that these centers win in the independent uniform tail is at most
```math
\begin{aligned}
\mathbb E\prod_{i=1}^d (1+J_i)^{-1}
&=\int_{[0,1]^d}\left(1-\sum_i\rho_i(1-v_i)\right)^N\,dv\\[0pt]
&\le \frac{N!}{(N+d)!}\prod_i\rho_i^{-1}.
\end{aligned}
\qquad (14)
```
The disjoint relative orders give the product. Substitute $`\rho_i(1-v_i)`$ and enlarge the integration box to the unit simplex as in [the earlier tail calculation (13)](../ge-order-completions/random.md#the-cost-of-missing-centers) at `31d55e77fa74cc15b8e757126ab571983eb52e69`. This cancels $`(n-m)_d`$. Each external ordinary center now costs at most $4/b$ since $`\rho_i=(1-p)q\ge b/(2m)`$ and $m-t\ge m/2$. If external, the distinguished center costs at most $4/(mx)$ since $`\rho_i=(1-p)(1-(t-1)q)x\ge x/2`$. The endpoint $x=0$ has zero probability.

For an internal distinguished center use (11), with (8) for $C\gt h/2$. Since $m/G\le C+1$, after removing the factors for external ordinary centers the possible negative part is bounded by
```math
\frac{32}{m^2}(h+C+1)^3 2^h
\,1_{\{C\gt h/2,\ r\ge B\}} .
\qquad (15)
```
For an external distinguished center average the remaining cost including its internal avoidance probability,
```math
\int_0^1 2x\frac4{mx}(1-x)^{m-C}\,dx
=\frac8{m(m-C+1)}\le\frac{8(C+1)}{m^2}.
```
Combining with the bound after (11) gives (15) here too. In these bounds we may ignore the prohibition on internal leaves of external ordinary centers by majorizing the error by a nonnegative expression for every assignment in steps 1 and 2.

The estimate must remain relative to $`2^{-wB}`$ even at very small $p$. For every fixed $v\gt0$ and every pattern,
```math
\mathbb E\left[e^{v C}2^{wr}\right]\le
e^{vt}\big(1+p2^w e^v+tq e^v\big)^m
\le \exp(O_v(kB)).
```
This uses independent internal labels before step 3. On $r\ge B$ use $`2^{wr}\ge2^{wB}`$. On $C\gt h/2$ use $`(h+C+1)^3\le O(1)e^C`$ and $`1\le e^{8C-4h}`$. Summing (15) over all patterns costs at most another $`2(1+4/b)^{t-1}`$. Thus the loss relative to placing all centers inside is bounded by
```math
\frac{2^{-wB}}{m^2}\exp\big(-(4-\ln2)h+O(kB)\big).
```
Since $`h=2^{k-2}b`$ this is negligible compared to (13), uniformly in $w$. This proves (10).

## Cost, degree and extraction

For $`R=|S|\ge3`$ expand $F(S)$ by [the checked balanced split](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7`. Its triangle refinements fix at most $R$ pairs with total absolute coefficient sum at most $`2^{(\log_2 R)^2/2+O(\log R)}`$. For smaller $R$ use the empty list. To see the price directly, for a balanced partition into $A,D$ use
```math
F(S)=F(D)+\sum_{i\in A}s_i(A)\big(F(D+i)-F(D)\big)
 +\sum_{j\in D}s_j(D)F(A+j),
```
where $`s_i(A)`$ is the winner indicator and $D+i$ adjoins $i$. Expand the difference literally. The winner products across the partition cancel by the complementary orientations. There are at most $3R$ children, on at most $\lceil R/2\rceil+1$ labels. Recur down to size three, where the two directed triangles suffice. The size minus two halves with rounding up, so there are at most $`\log_2 R+O(1)`$ steps and at step $j$ the size is at most $`R2^{-j}+3`$. Multiplying the child bounds gives the claimed price. The guard size is at most the size lost at each step. Multiplication by $U$ costs at most $n-t-R$ more comparisons. Hence each term is a legal triangle refinement of degree at most $n-t$.

Here $R$ is binomial of mean $\lambda=(n-t)p\ge B$ and
$`\ell=\log_2\lambda=z-w+\log_2 B+o(1)`$. The **mean** price is at most $`2^{\ell^2/2+O(\ell+1)}`$. For $R\le\lambda$ this follows from the increasing bound. For $R\ge\lambda$ the excess over $`\ell^2/2`$ in its logarithm is at most $`C_0(\ell+1)R/\lambda`$ since $`(\log_2 y)^2=O(y)`$ for $y\ge1$. For $`a=C_0(\ell+1)\ln2`$ the binomial bound $`\mathbb E e^{aR/\lambda}\le\exp(\lambda(e^{a/\lambda}-1))`$ is $`2^{O(\ell+1)}`$, uniformly for $\lambda\ge B$.

Each response in (10) is at most $\Delta$ times its price by the triangle inequality, even with negative coefficients. Thus some actual refinement has absolute value at least the ratio of (10) to the mean price. Since $`t^2=o(m)`$,
```math
-\log_2\Delta\le tz+Bw+\tfrac12(z-w)^2+O_c(L\log L).
```
Here $`2\log_2 m`$ and $`2t\log_2(8B)`$ from the extra star and exact counts are included in the error. Taking $w=\max(0,z-B)$ proves (9). In the special completion retaining uniform laws through $h$ labels, every term contributing nonzero value must touch more than $h$ labels. The argument uses the full triangle expansion, without treating a deficit as a new axiom.
