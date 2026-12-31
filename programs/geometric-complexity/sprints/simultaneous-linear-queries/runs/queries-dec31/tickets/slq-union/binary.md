# A binary test for beating the logarithmic saving

**CONSTRUCT · author reductions for the [common list problem](../../../../SPRINT.md).** The model below allows the active set and the real decoder to vary together. There is no limit on their complexity. The point of reducing to one bit is to permit genuinely joint choices without having to pay separately for the original digits. The reductions leave the truth of the lower bound open.

## Two equivalent tests

For data in a fixed linear space $`E\subseteq\mathbb R^{m\times j}`$ of dimension $`d\gt0`$, store $L$ arbitrary fixed scalar real linear forms. For each successful query $x$ of length $m$, one list of at most $s$ of those forms must recover all $j$ coordinates of $`W^\top x`$ exactly for every $`W\in E`$. The list and all coefficients can depend on $x$ and the scheme, independently of $W$ and the readings. Charge distinct indices. Put $`B=\log_2(2L)`$.

Each of the following would be **equivalent** to a sequence of integers $`u\to\infty`$ with $`T(u)=o(u^2/\log u)`$ at storage $`u^3`$.

1. There are schemes of the above kind, with arbitrary $`m,j,L,E`$, succeeding for every $`x\in\{0,1\}^m`$, with $`s B=o(d)`$ along a sequence.
2. There are schemes on **all** $`m\times j`$ matrices, for a fraction $`\delta=\exp(-o(m))`$ of the uniform sign cube $`\{-1,1\}^m`$, with $`m\to\infty`$ and $`sB=o(mj)`$.

Thus the proposed unrestricted $`\Omega(u^2/\log u)`$ lower bound is equivalent to the assertion $`d=O(s\log(2L))`$ uniformly in test 1. In particular no cap relating the three finite parameters is necessary there.

For necessity restrict a full scheme to binary vectors. Differences of complementary binary vectors give all sign vectors at cost at most $`2s`$. For sufficiency we will turn test 2 into test 1, and test 1 into original full-grid schemes. All transformations preserve zero error and the observation rules. A sequence of witnesses gives explicit side lengths below. These statements do not assert the existence of those witnesses.

## From a binary scheme on a subspace to the whole grid

First reduce the dimensions in test 1. The readings separate $E$ since the unit queries recover the rows. Thus $`1\le d\le L`$ and $`s\ge1`$. Choose $d$ matrix positions giving coordinates on $E$ by elimination. Keep only rows and columns occurring in those positions. Restriction is injective, with linear inverse on its image. Use this inverse when storing measurements. For a binary request extend it by zero and retain just the specified output coordinates. Pad to a square of side $`q\le d`$. Denote the new space again by $E$. We have preserved $d$, without increasing $L$ or $s$.

Use the spanning lemma (3) of [TENSOR, additive amplification](https://github.com/amcnamara/research-complexity/blob/e77b3df41e19edac6404eaef412664d3ebc3fd6f/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/amplification.md). Its hypothesis is an arbitrary positive-dimensional real matrix space of square side $q$. It supplies

```math
 p=\lceil 3q^2/d\rceil\le4q^2/d,\qquad
 P_l,Q_l\in\{0,\ldots,q^2\}^{q\times q},\qquad
 U=\sum_{l=1}^p P_l M_l(U)Q_l^\top,\quad M_l(U)\in E. \qquad (1)
```

The maps $`M_l`$ can be chosen linearly by selecting preimages of the matrix units under the spanning map. For $`q=1`$ take the identity and pad with zero terms. Applying (1) directly to a binary query would produce larger integers. Even a logarithmic charge for re-expanding them could lose the desired improvement. We apply (1) **before** reducing the alphabet, and on distinct indices from the reduction.

Take $`u=(2L)^8`$ and $`t_0=\lceil5\log_2 u\rceil`$. The [signed construction, equations (2)–(6)](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md) up to its final tabulation supplies $R$ rows, $J$ columns, $N$ paths and an integer $`1\le t_f\lt2^{16}`$. For every integer vector $a$ of length $R$ and magnitude below $`2^{t_0}`$ in each entry, its signed addresses satisfy

```math
 \sum_{\lambda=1}^N h_\lambda(a)D_\lambda(r,k)v_\lambda(e)
   =a_r\delta_{ke},\qquad |h_\lambda(a)|\lt2^{t_f}. \qquad (2)
```

All $`D_\lambda,v_\lambda`$ are fixed. The bounds used here hold at any initial bit length. In particular

```math
 R\le 2^{t_0/32}=O(u^{5/32}),\qquad
 J\le 2^{t_0/8}=O(u^{5/8}),\qquad
 N=O(RJ).
```

Indeed the bit lengths halve, and the log of the overhead at each active length $t$ is $`O((\log t)/t)`$. One term per dyadic interval costs a bounded sum. This uses the credited [CONSTRUCT and TENSOR digit construction with the supervisor's fixed-count extension](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) and the two counts, extraction and pruning of [Lee v2, Lemmas 5.1–5.2 and (7)](https://arxiv.org/pdf/2612.07975v2#page=7). The bound on signed addresses uses the integer coefficients of the actual third factors. We use no general inference from bilinear rank to table size.

Partition the input matrix into tiles of $`qR`$ rows and $`qJ`$ columns with zero padding. Write a tile as $`R\times J`$ blocks $`U_{rk}`$ of size $`q\times q`$. Write its row query as $R$ vectors $`x_r`$ of length $q$, with zeros on padding. For every $`l,\lambda`$ form

```math
 Z_{l\lambda}=\sum_{r,k}D_\lambda(r,k) M_l(U_{rk})\in E,\qquad
 a^{li}_r=(P_l^\top x_r)_i,\qquad
 y^{l\lambda}_i=h_\lambda(a^{li}).
```

Store the $L$ measurements of the binary scheme on each $`Z_{l\lambda}`$. These are fixed scalar linear forms in the original matrix. The other two arrays use only the query and the fixed maps. In particular $`0\le a^{li}_r\lt q^3 u^4\le u^5`$, so (2) applies separately for every $i$.

Every vector $`y^{l\lambda}`$ uses at most $`t_f+1`$ binary vectors with weights $`1,2,\ldots,2^{t_f-1},-2^{t_f}`$ where the positive weights are consecutive powers of two. For a negative entry add $`2^{t_f}`$ before expanding the low bits and use high bit one. Read the **union** of the binary scheme's chosen sets and combine the answers with the indicated weights. This supplies the full vector $`Z_{l\lambda}^\top y^{l\lambda}`$ for each pair. No common support or common decoder across the bit queries is assumed. For the local block of outputs numbered by $e$, take the answer of length $q$

```math
 \begin{aligned}
 \sum_{l,\lambda} v_\lambda(e)Q_l Z_{l\lambda}^\top y^{l\lambda}
 &=\sum_{l,r} Q_l M_l(U_{re})^\top P_l^\top x_r\\[0pt]
 &=\sum_r U_{re}^\top x_r .
 \end{aligned} \qquad (3)
```

The first equality applies (2) to the coefficient of each row $i$ inside $`M_l(U_{rk})`$. It permits the addresses to differ for every row and path. The second is (1). Sum over the row tiles and discard padded outputs. Every test vector uses the very same selected list.

Since $`q\le L`$, the two tile dimensions are eventually at most $u$. Even counting repetitions across pairs and tiles, the total number of copies of the binary dictionary is at most

```math
 \left\lceil\frac{u}{qR}\right\rceil\left\lceil\frac{u}{qJ}\right\rceil pN
   =O(u^2/d).
```

Hence storage is $`O(u^2 L/d)\lt u^3`$ eventually. The list costs $`O(u^2s/d)`$ because the number of bits per pair is absolutely bounded. As $`\log_2 u=8B`$, this is $`o(u^2/\log u)`$ under test 1. Here $L$ necessarily tends to infinity. For small sizes or any actual count exceeding the cap, use the paid coordinate dictionary. Within one binary call every kind of sharing, cancellation or nonlinear decoder dependence survives.

## From a dense sign family to all signs

In test 2, $`s\ge j`$ since each sign query has rank $j$. A real space of dimension $r$ contains at most $`2^r`$ sign words by projection to pivots. Thus the successful family $A$ has span of dimension at least $`m+\log_2\delta=m-o(m)`$. Independent queries require independent output spaces, so $`L\ge(m-o(m))j`$. In particular $`B\to\infty`$ and $`B=o(m)`$.

The Hamming distance $f$ to $A$ on the uniform sign cube has mean $`\mu\le\sqrt{(m/2)\ln(1/\delta)}`$. For completeness, reveal one independent sign at a time and use the conditional expectations of $f$. The two possible next expectations differ by at most one by flipping just this sign. Their equally likely mean-zero increments have moment generating function at most $`\cosh(t/2)\le e^{t^2/8}`$ by the power series. Multiply conditional bounds and optimize the exponential tail at $`t=4z/m`$ to obtain $`\Pr(f\le\mu-z)\le e^{-2z^2/m}`$ for $`z\ge0`$. Take $`z=\mu`$. By Markov's inequality at least half the cube is at distance at most

```math
 k=\max\{1,\lceil\sqrt{2m\ln(1/\delta)}\rceil\}=o(m)
```

from $A$. Some $`m+1`$ fixed coordinatewise sign masks send every sign vector into this neighborhood with at least one of the masks. Independent uniform masks fail with probability at most $`2^m2^{-m-1}`$ by a union bound.

Store a copy of the dictionary on each $`\mathrm{diag}(\sigma)W`$. Given $x$ choose a mask $`\sigma`$ and $`a\in A`$ with $`\sigma\odot x`$ within $k$ of $a$. Its one successful list recovers $`W^\top(\sigma\odot a)`$. The remaining vector $`x-\sigma\odot a`$ has at most $k$ nonzeros, each $`\pm2`$. This explains the need for unrestricted data here. A general $E$ need not be preserved under the masks.

To pay for corrections even when $`k\gg m/B`$, put

```math
 w=\min\{\sqrt{B},(m/k)^{1/4}\},\qquad
 b=\lceil wB\rceil,\qquad h=\lceil B/w\rceil .
```

Partition the rows into consecutive groups of length $b$ with a possibly shorter last group. In each group store the $j$ answers to every signed correction supported on at most $h$ rows of that group. This extends [RECURSE's sign table after (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). The number per group of possible corrections is at most

```math
 \sum_{i=0}^h\binom bi 2^i
 \le (h+1)(2eb/h)^h=2^{o(B)}
```

eventually, using $`h\le b/2`$, $`b/h=O(w^2)`$ and $`w\to\infty`$. Split the errors of each group into batches of at most $h$ positions. Even if all errors concentrate, the number of additional readings is at most

```math
 j\left(\lceil m/b\rceil+k/h\right)
 \le j\left(1+\frac{m}{wB}+\frac{kw}{B}\right)
 =o(mj/B).
```

Total storage including masks is polynomial in $L$. Double the resulting list bound to get all binary queries by adding the answers for the sign word $`2x-\mathbf1`$ and the all-ones word and dividing by two. This satisfies test 1 with $`d=mj`$ and $`\log_2(2L_{\mathrm{new}})=O(B)`$.

## Why the grid argument changes on signs

[DIMENSION, density amplification (1)](https://github.com/amcnamara/research-complexity/blob/048643d44f75d821aeab8025d7d38e65a9946549/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/density.md) applies to one dictionary serving a fraction $`\delta`$ of the **full** grid at common cost $`s\le u^2`$. Deleting $`(r+1)u`$ labels keeps a fraction at least $`e^{-4(r+1)}`$ of the successes by averaging. Disjoint translates by the multiples $`0,\ldots,u-1`$ of each new small digit vector would grow the count by $u$, while the containing box grows in volume by at most $e$ per step in the cumulative bound. Consequently $`\delta\gt(e^5/u)^{r+1}`$ gives two differences of retained queries and $r$ shared directions with total cost at most $`4s+ru`$. For $`\delta=\exp(-o(u))`$ choose $`r=\lfloor 2\ln(1/\delta)/\ln u\rfloor=o(u/\ln u)`$. The strict inequality holds eventually, so that lemma does preserve a strict saving on the full grid.

Even a full binary cube inside the original grid has fraction $`(2/u^4)^u`$. Also the integer-box growth estimate has no such slack at side two. The mask construction above uses a separate argument and spends polynomial space in the intermediate parameters. Equations (1)–(3) restore the exact original cap at a larger side.
