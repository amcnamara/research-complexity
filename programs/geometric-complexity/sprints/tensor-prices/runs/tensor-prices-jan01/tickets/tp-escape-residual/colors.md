# Exact residual test for the original color weights

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This keeps **both** the [original body and the original payment](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`, including the choice of any containing simplex at each closed cell. It sharpens the last necessary test of [the grid comparison](grid.md) at `aacbdcb5295355dcec68e91ff18700c13400a3c3`. A test of membership alone leaves the color weights undetermined. With those outputs prescribed, there is a converse.

## 1. The extra requirement on the grid

Use the notation of [the local comparisons](local.md) at `7c8060d12869136778151bae7eda932f29499a4b`. In particular $P$ is the original comparison body. For a vertex $v$ its $d$ columns of $`Z_v`$ are the simplex corners in color order. If its actual winning region is empty, fix any maximal simplex as before. Extend the color map $`\alpha`$ homogeneously from $X$ to $`K=\mathrm{cone}(X)`$ by multiplying by the mass and putting $`\alpha(0)=0`$. Each simplex cone has an invertible matrix $Z$ of corners. There $`\alpha(y)=Z^{-1}y`$ including all boundaries.

Write $`s_0`$ for the minimum number of deficit terms plus signed corrections for $`M_x-a_x^\top Z_v\alpha(w)`$. The deficit factors may be changed freely. On the same $N$-bit grid, denote the linear decoding by $`Y(u)`$ and put $`A=\{u\in\{0,1\}^N:Y(u)\in K\}`$. Write $`b(u)=\alpha(Y(u))`$ for $`u\in A`$. Let $`p_0`$ be the least lift cost of a polytope in $`[0,1]^N\times\mathbb R^d`$ whose fiber at every binary input $u$ is

```math
 \{b(u)\}\quad(u\in A),\qquad \varnothing\quad(u\notin A).         \qquad (1)
```

Only the **projected** output must be unique. Auxiliary witnesses may vary. There is no constraint at fractional inputs besides membership in the ambient space and convexity of the polytope. If $m$ copies with $g$ maxima in total form the original graph, then

```math
 p_0\le s_0+2g+6N+3d,\qquad
 s_0\le 4md\,p_0+\mathrm{poly}(n).                              \qquad (2)
```

For the first inequality use [the reconstruction cone (6)](local.md#4-keeping-the-original-barycentric-formula) of cost at most $`s_0+d`$, impose $`y=Y(u)`$, and match its height against one point of $P$ as in [the bit product test (2)](grid.md#1-from-any-solution-on-the-grid-to-the-binary-test). At each binary input this forces exact support contact. On $K$ the required output lifts by homogeneity, including zero. Conversely for any winning vertex we get $`y=Z_v\beta`$ with $`\beta\ge0`$. Hence $`y\in K`$ and $`\beta=b(u)`$. Add $2d$ bounds on the outputs large enough to include all prescribed outputs, making the projection bounded.

## 2. Using the same copy at all its positive scales

Start the reverse proof with the original support epigraph. As in [the grid proof](grid.md#3-one-cone-for-all-losing-values), at equality every signal of the comparison graph is exact. Use one common vector $`\beta\ge0`$. We will force this vector at contact without knowing which copy succeeds.

For one copy with clean input digits through termination use [the integer updates (3)](grid.md#2-why-the-grid-can-be-fixed-before-seeing-the-witness) at scales $`s_i`$, with last positive index $`\ell`$. Write

```math
 P_i=\prod_{j=1}^i q_j,\qquad Y_0=0,\qquad
 Y_i=\sum_{j\le i} L^{d-j}v_j \quad(1\le i\le\ell).
```

Here $L$ is the grid radix. A nonzero bounded integer reading on $`Y_i`$ has the same sign on the input $y$, by the first nonzero term and contraction. A zero reading on $`Y_i`$ may stop being zero later. In particular if $`y\in K`$ then **all** its prefix arrays belong to the cone of **any** maximal simplex containing the normalized input. Indeed every defining signed cofactor of that simplex lies within the comparison bound by [the original cofactor estimate](../tp-escape/flags.md#2-a-common-row-map-from-flags). Each form nonnegative on $y$ is nonnegative on every prefix. At termination $`Y_\ell`$ and $y$ have exactly the same bounded signs, so $`Y_\ell\in K`$ also implies $`y\in K`$.

For such a genuine $y$, take any one of the common simplices and apply its linear color map to $`y=\sum_{i\le\ell}s_i v_i/P_i`$. This gives

```math
 \alpha(y)=\sum_{i=1}^{\ell}
  \frac{s_i}{P_i L^{d-i}}\big(\alpha(Y_i)-\alpha(Y_{i-1})\big).      \qquad (3)
```

The increments can have either sign. Computing a difference needs both grid outputs at the **same** scale, even if a previous scale is much larger.

## 3. A homogeneous lift implementing (3)

For each copy take $`D=\sum_e d_e`$ over all its rounding input digits, with $`0\le d_e\le e`$ and $`d_e\le s_j-e`$ for a digit at stage $j$. Take $`0\le t_i\le s_i`$, $`t_i\ge s_i-CD`$ for every stage $i$. The same large finite $C$ will be used throughout. Impose the following systems for every $i$.

1. Use two copies of the lift in (1), each scaled by $`t_i`$, to query $`Y_i,Y_{i-1}`$. Encode each prefix by its original magnitude fields and set all later bits to zero. For each used digit signal $b$ of $`v_j`$ at scale $`s_j`$ require the corresponding input $z$ to satisfy

```math
           0\le z\le t_i,\qquad z\le b,\qquad t_i-z\le s_j-b .        \qquad (4)
```

Apply the same rescaling to the unsigned bit signals of each $`q_j`$ for $`j\le i`$. All fields may be padded with zeros. As in the grid proof, a signed bit convention can be converted on endpoint values by scaled Boolean inequalities. At scale zero each output is zero, since the polytope being scaled is bounded. Write $`B_i^+,B_i^-`$ for the two scaled color outputs.

2. Start a vector $`E_{i0}=(B_i^+-B_i^-)/L^{d-i}`$. For $`j=1,\ldots,i`$ enforce the following coordinatewise, writing $`z_b`$ for bit $b$ of $`q_j`$ rescaled to $`t_i`$, with least significant index zero.

```math
 E_{i,j-1}=\sum_b 2^b U_b,\qquad
 |U_b|\le A_* z_b,\qquad |E_{ij}-U_b|\le A_*(t_i-z_b).              \qquad (5)
```

Use fresh vectors in every step. Here $`A_*`$ bounds twice the maximum magnitude of any prescribed output coordinate in (1), plus one. If all bits are endpoints and $`t_i\gt0`$, the equations say $`E_{i,j-1}=q_j E_{ij}`$. Division by the positive integers does not enlarge the required bound. At zero scale the vectors must all be zero.

3. For the entire copy impose

```math
               \left\|\beta-\sum_{i=1}^d E_{ii}\right\|_\infty
                       \le C D .                                  \qquad (6)
```

All these constraints are homogeneous and linear after expanding absolute values. The number of bit links and vector coordinates is polynomial, in addition to the $`2md`$ copies of the lift in (1).

**On actual rows**, first take the vertices of all closed cells of $P$ and set $`\beta=\alpha(w)`$. Use exact graph signals and the largest permitted $`d_e`$. For any copy with $`D\gt0`$, set all its activations $`t_i`$ and scaled variables to zero. Choose $C$ at least the ratios of every $`s_i`$ and $`\|\beta\|_\infty`$ to $D$ in those finitely many cases. This includes a first failure at an arbitrarily late round. For a clean copy $`D=0`$, endpoint rounding gives contraction and termination by the original pivot argument. At every positive stage $`t_i=s_i`$ all earlier scales are at least $`t_i`$. Thus (4) admits exactly the intended scaled bits. The genuine prefix prices give the required outputs in (1). Use the successive divisions for (5). Every stage after termination contributes zero. Equation (3) gives (6) for this copy, independently of which other copies succeed. Interpolate the whole system within each closed cell.

**At an arbitrary graph contact**, pick any successful copy of the nonzero input. Its endpoint input digits force $`D=0`$, including the absorbing zero stages. At every positive scale (4) forces binary values after division by $`s_i`$. By (1), the last positive query $`Y_\ell`$ must be genuine. Thus $`y\in K`$, and the forced outputs at every stage give $`\beta=\alpha(y)`$ by (3)–(6). At zero all signals vanish and (6) forces zero. At a genuine contact every tied vertex reconstructs the input from these same colors by the original flag property. This proves the reconstruction cone condition for all contacts. [The converse there](local.md#4-keeping-the-original-barycentric-formula) costs at most twice this cone lift size in deficit terms and supported corrections, as asserted in (2).

## 4. An equivalent single matrix

Rows are $`u\in A`$. Write $`D(u,v)`$ for Hamming distance. At parameter $`\epsilon\gt0`$, concatenate the following columns for each binary string $v$.

```math
 \begin{array}{ll}
 D(u,v)-\epsilon & v\notin A,\\[0pt]
 D(u,v)\pm\epsilon(b_j(u)-b_j(v)) & v\in A,\quad 0\le j\lt d .
 \end{array}
```

For the minimum nonnegative rank $q$ over nonnegative instances,

```math
                 q\le p_0+1,\qquad p_0\le q+2N+2d .
```

Indeed on a polytope realizing (1), Hamming distance from a fixed binary string is affine in the input. Where it vanishes both signed output differences vanish, and forbidden strings never occur there. A common small parameter works on the finite vertex set, hence everywhere. Use lift slacks and one constant row factor. In reverse, impose all the column equations with a common nonnegative vector of length $q$, replacing $`b(u)`$ by a free bounded output. At each forbidden string its own column is negative. At an accepted string the two signs force every output coordinate, and the prescribed values do lift.

Compare [Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8) on membership alone and [the Hamming comparison for paired probes](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. These extra columns require the same lift to realize the unique color vector. The [table for arbitrary redesign](grid.md) omits these columns and forbids only the word-negative strings. We have no proof of a separation between the two optimal prices. Neither polynomial size nor a superpolynomial lower bound for the original color payment is asserted. Author derivation, priority and independent review open.
