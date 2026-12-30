# A polynomial integer box forces the full leading comparison bound

RED · Candidate for [signed](../../../../../../OBLIGATIONS.md) · [Grid sections](slices.md) · [Lean](Grid.lean) · [Finite checks](probes.py)

The [supervisor's prefix faces](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` give the all-real count and a finite test using rational gate heights. The following test allows arbitrary real coefficients on a finite grid. It uses **interior points of the flat regions near the prefix prices**, so a comparison cell may end arbitrarily close to any exact tie.

## Statement

Let $`C_n`$ be the correlation hull of the singles and unordered pair products of binary words. Write $n=t+m$, $`t\ge1`$, $`m\ge2`$. Consider a finite acyclic graph of arbitrary real signed affine gates with biases and binary maxima. Allow arbitrary depth, input access, reconvergence and reuse, including jointly computing outputs before subtracting them. Count each physical binary maximum once and denote the total by $G$. An $a$-way maximum can be expanded at cost $a-1$.

For one output set $b=1$. More generally let $`b\ge1`$ be a number of independently priced copies. Set

```math
d=btm,\quad H=2048d^4m^2,\quad K=16dmH,\quad W=2mK,\quad P=m^2+1,\quad R=2PK=65536d^5m^3(m^2+1).
```

Require uniform absolute error at most one on integral scores of maximum norm at most $R$. Each of the following targets suffices.

* A tuple of $b$ supports $`h_{C_n}(w_i)`$, with coordinatewise error at most one.
* The scalar sum of those $b$ supports, with error at most one on the sum.
* Either target with **any finite convex function** of all scores added to each requested output. Different outputs may have different additions. In particular one may add the support of any polytope. The error test concerns the resulting value.

Then

```math
(m!)^{bt}\ \le\ 2^G \max_{0\le s\le d}\binom Gs \ =\ 2^G\binom{G}{\min(d,\lfloor G/2\rfloor)}. \qquad (1)
```

For balanced $`t=\lfloor n/2\rfloor`$, $`m=\lceil n/2\rceil`$, this gives $`G\ge (1/4-o(1))bn^2\log_2 n`$, with $`O(\log(2bn))`$ magnitude bits per input coefficient. The estimate is uniform in $b$. Indeed if $`G\le bn^2\log_2 n`$, the log of the maximum binomial is $`O(d\log\log(4n))`$, using $`2^G`$ when $`G\lt2d`$ and $`(eG/d)^d`$ otherwise. Apply $`\log_2(m!)=m\log_2 m-O(m)`$ by integral comparison. Larger $G$ already suffices.

## The price slice

Use the supervisor's selectors $`y_1,\ldots,y_t`$ and payload $`x_1,\ldots,x_m`$. In one copy write $`u=\sum_i y_i`$ and $`a=\sum_j x_j`$. With a $t$ by $m$ block of prices $z$ in $[0,W]$, set the score to

```math
K a^2-\sum_{i,j} z_{ij}y_i x_j-PK(u-1)^2+PK .
```

The fixed coefficients are $K,2K$ on payload singles and pairs and $PK,-2PK$ on selector singles and pairs. The variable coefficients are $`-z_{ij}`$. All are within $R$. At $`u\ne1`$ the score is at most $`m^2 K\lt PK`$, and the empty payload at any single selector gives $PK$. Hence the excess above $PK$ is exactly

```math
e(z)=\max_{i,\ S\subseteq[m]}\left(K|S|^2-\sum_{j\in S}z_{ij}\right)\ge0 .
```

Allow the blocks to vary independently in the one box $`[0,W]^d`$. Only its integer points will be queried. The only fact needed about an addition on this slice is midpoint convexity on the tested triples. An affine substitution into the graph preserves its maximum count.

For each of the $bt$ rows choose an order $`\sigma`$ independently. Give position $`\ell`$ in that row the coordinate $`U_{\sigma(\ell)}=K(2\ell-1)`$, suppressing row indices. We will distinguish all $`(m!)^{bt}`$ arrays $U$. Define the cube

```math
D_U=U+[H,2H]^d .
```

It lies inside the price box. At each $`p\in D_U`$ every empty payload has excess zero. Every nonempty payload in any row has excess at most $-H$, since the smallest $j$ distinct odd weights sum to $`j^2`$. In particular the full tie occurs at $U$, and the test points in $`D_U`$ have a uniform margin against all nonempty competitors.

## Midpoint obstruction

Take any convex region on which the graph outputs are affine, and any two integer points $p,z'$ of that region in the box with $`p\in D_U`$ and $`z'\equiv p\bmod 2`$ coordinatewise. The midpoint $w$ is also a tested integer point. In each copy,

```math
2 e(w)\le\max(0,e(z')-H).
```

This follows by evaluating each nonempty competitor at the midpoint, and keeping zero for the empty payload. It also holds for the sum of the excesses by $`\sum_i\max(0,e_i-H)\le\max(0,\sum_i e_i-H)`$ for nonnegative $`e_i`$.

Write $E$ for a tested excess, either an individual one or the sum. The two endpoint target values minus twice the midpoint value are at least $`\min(H,E(z'))`$, including after any convex addition. On the graph this difference is zero. The three absolute errors allow a discrepancy of at most four. Since $`H\gt4`$, we obtain $`E(z')\le4`$. For the scalar sum this bounds every individual excess by nonnegativity. The [Lean midpoint proof](Grid.lean) also allows error $`\varepsilon`$ when $`4\varepsilon\lt H`$, replacing four by $`4\varepsilon`$.

## Recovering a corner without extending a comparison cell

Choose one winning branch at every maximum, allowing equality. Topological substitution gives a closed convex region $C$ inside $`[0,W]^d`$ cut out by at most $G$ weak affine inequalities besides the box. Each output is affine there. Empty regions can be dropped. The regions cover the box, with at most $`2^G`$ branch records. Ties may belong to more than one record. This description uses no coefficient separation.

Apply [the section lemma](slices.md) once per region with

```math
\alpha=H/W=1/(32dm^2),\qquad 64d^3/\alpha=H .
```

Fix one resulting leaf $`C\cap E`$ and suppose it contains a grid point $p$ in $`D_U`$. For **every real point** $z$ of this same leaf the lemma supplies a point $z'$ in the leaf congruent to $p$ modulo two, with $`\lVert z-z'\rVert_\infty\le H`$. Thus every copy at $z'$ has excess at most four.

On each row use the $m$ nonempty prefix slacks for the chosen order,

```math
s_\ell(z)=\sum_{j=1}^\ell z_{\sigma(j)}-K\ell^2,\qquad 1\le\ell\le m,\qquad s_0=0 .
```

There are $d$ such nonempty slacks in total. Put $M=mH$. Each is at least $-4$ at $z'$ and hence at least $`-4-M\ge-2M`$ at $z$. At $p$ each is at most $2M$.

Minimize the **sum** of these $d$ slacks over the leaf and take a minimizing vertex $v$, which exists by compactness and nonemptiness. The sum is at most $2dM$. Adding $2M$ to each slack makes them all nonnegative with sum at most $4dM$. Hence each original slack has absolute value at most $4dM$. Taking consecutive differences gives

```math
|v_{\sigma(\ell)}-K(2\ell-1)|\le 8dM=K/2 .
```

This vertex is strictly inside the original box because the extreme center coordinates are $K$ and $W-K$. It identifies the entire array $U$, since different odd levels are separated by $2K$. This argument only selects a vertex for counting. The graph is never asked for its value at $v$. No maximizing word, subgradient or optimizer oracle is assumed.

## Counting physical comparisons

Write $`s=\dim E`$ for the dimension of the leaf's **ambient flat**. Each interior-box vertex of the leaf is determined inside $E$ by $s$ linearly independent tight comparison rows. If the tight rows did not span the dual direction space of $E$, a small movement in both signs of a common kernel direction would preserve them, the slack inequalities and the box. This contradicts extremality, even if the polytope has smaller dimension than $E$. A point flat uses the empty set. There are at most $`\binom Gs`$ such vertices. Therefore the leaf meets at most that many different cubes $`D_U`$ in grid points.

Count incidences $(U,p)$ with $`p\in D_U\cap\mathbb Z^d`$. Each cube supplies $`(H+1)^d`$. Each leaf contributes at most $`\binom Gs(H+1)^s`$ by coordinate projection on $E$. By the section lemma, summing $`(H+1)^s`$ over all leaves of any one branch costs at most $`(H+1)^d`$. Summing over the branch records now gives

```math
(m!)^{bt}(H+1)^d\le 2^G\left(\max_{0\le s\le d}\binom Gs\right)(H+1)^d .
```

Cancel the common factor to obtain (1). The proof counts no gates by number of downstream uses. Its slicing and charging occur on the same branch simultaneously for all orders.

## Checks and scope

[Grid.lean](Grid.lean) proves the midpoint implication, real slack transport, the individual slack estimate from its sum, disjointness of two coordinate ranges and the child capacity inequality. It does not prove flatness, lattice sections, the global branch count or the matching and recoding consequences.

Run `python3 -B probes.py` here. [The finite checks](probes.py) expand the bit scores at small sizes and check the tied prefixes, shifted cubes, midpoint inequality with a large matching addition, slack decoding, parity in primitive tilted planes and the numerical bound. They cover 660 order arrays, 2,640 midpoint triples and 1,440 tilted-plane cases. Selected lower bounds from (1) are below. Radius bits mean the bit length of the positive integer $R$, before a sign bit.

| Bits $n$ | Copies $b$ | Slice dimension $d$ | Required binary maxima at least | Radius bits |
|---|---|---|---|---|
| 16 | 1 | 64 | 63 | 62 |
| 32 | 1 | 256 | 357 | 77 |
| 64 | 1 | 1,024 | 1,886 | 92 |
| 128 | 1 | 4,096 | 9,545 | 107 |
| 32 | 4 | 1,024 | 1,419 | 87 |

The quantitative claim is a lower bound for a prescribed finite criterion. It does not require generating the grid, which has many points. It gives no complexity-class conclusion. No independent verdict is claimed.
