# How little of a projected face can be downward closed?

**Answer.** With $`L\ge3`$ winning words the largest guaranteed downset has exactly **three** words if the ambient dimension is unrestricted. The obstruction persists with superpolynomially many winners. The same examples have a strong lower bound on the number of tied comparisons.

Here $p(x)$ lists the bits of $`x\in\{0,1\}^n`$ and their unordered distinct pair products. Prices are real linear forms on $p(x)$, equivalently quadratic bit scores up to constants. Work on the full correlation hull $`C_n=\mathrm{conv}\{p(x)\}`$. Every word gives a distinct vertex, exposed by a linear Hamming score. Let $W$ be **all** the winners at a price, $`L=|W|`$, $`\ell=\log_2 L`$. Write $H$ for the largest size of a subset-closed family contained after keeping any subset of **bit labels** and complementing any of those retained bits, with one fixed mask. All auxiliary bits are eligible.

## An exact obstruction

Use $r$ blocks, each with $m$ bits, $`m\ge2`$. With $`n=rm`$ maximize

```math
-\sum_{i=1}^r\sum_{j=1}^{m-1}(1-x_{ij})x_{i,j+1}.
```

The maximum zero holds exactly on products of prefixes, with independent lengths from zero to $m$. There are no auxiliary bits. Thus $`L=(m+1)^r`$. These are ideals of disjoint chains. See [Stanley, Corollary 1.3](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=4) for the order-polytope vertex description with the dual convention.

Fix a projection keeping $`d_i`$ bits in block $i$. Before flips these give all prefixes of each shorter block, independently. A nonempty downset contains zero, so the mask must itself be a product of prefixes, of lengths $`z_i`$. A row of height $h$ in one retained block differs from the mask on the interval between the two heights. At distance at least two this contains a bit away from the mask boundary. That bit alone cannot be the difference of the mask with any prefix. Downward closure excludes the row. Each block therefore allows at most the center and its immediate neighbors. These choices are simultaneously attainable as a product of the empty set and available singletons within each block. Taking interior centers whenever possible gives

```math
H_{\mathrm{fixed\ projection}}=\prod_{i=1}^r\min(3,d_i+1), \qquad H=3^r,\qquad \frac{\log H}{\log L}=\frac{\log 3}{\log(m+1)} .
```

The exponent tends to zero even for $r=m$, when $L$ is superpolynomial in $n$. With $r=1$ this also rules out a uniform positive exponent if individual pair columns are eligible for retention. Each pair is another copy of a threshold bit on that chain. Removing duplicate thresholds preserves every attainable downset size, since a repeated threshold with flips compatible with zero can never be active in a downset.

Conversely, three distinct words can always be separated on two bits. Split them on one bit, then separate the remaining pair on another. Any three corners of a square can be flipped to give zero and both singletons. One chain of length $`L-1`$ attains this lower bound for each $`L\ge3`$. For $`L=1,2`$ one gets $H=L$.

### Separate witnesses do not supply simultaneous prefixes

The shattered sets are exactly the choices of at most one bit per block. All are even **strongly** shattered, since we can fix all other bits and vary the chosen bits between adjacent heights. Their count is $L$. In three blocks with $`m\ge3`$, take a payload bit in each of the first two and three selector bits in the third. Each individual selector extends the payload to a strongly shattered triple. Yet no flips on these retained bits realize even the three one-selector patterns together. They would form three points at pairwise Hamming distance two in an isometric path, where distances are absolute differences of heights. This precludes the simultaneous prefix test on that split, even at the empty prefix.

The path structure is classical. [Mészáros and Rónyai, Proposition 2.1 and discussion on p. 5](https://arxiv.org/pdf/1211.0732v1#page=5) characterize the tree case and discuss the obstruction to turning a nonstar into a downset by flips. Here we optimize **contained** downsets after arbitrary deletions and use the entire exposed family. The [shattering and downshift framework of Moran and Rashtchian](https://arxiv.org/pdf/1511.08245v3#page=3) allows different witnesses or motions of different words. Those motions are outside the projection test.

### Keeping the ambient dimension

For arbitrary words, let $d$ be their VC dimension. Each shattered projection is a cube, so $`\log_2 H\ge d`$. The number of shattered sets is at least $L$. Indeed, on splitting off a bit, the union of the two collections of shattered sets survives without that bit and their intersection extends by that bit. Induct starting with zero labels. Consequently for $`L\ge2`$,

```math
L\le\sum_{i=0}^d\binom ni\le(\mathrm e n/d)^d,\qquad \log_2 H=\Omega\!\left(\frac{\ell}{\log_2(2n/\ell)}\right).
```

For the binomial bound weight each term by $`(d/n)^i`$ and use the binomial theorem. For the inversion put $`x=\ell/d`$, so $`x\le\log_2(\mathrm e n/\ell)+\log_2 x`$, and use $`\log_2 x\le x/2`$ for $`x\ge4`$. Products of chains attain this order since $`d=r`$ and $`n/\ell=m/\log_2(m+1)`$.

## Consequence for physical maxima

Fix any exact signed affine and binary maximum DAG for the support of $`C_n`$ on all real prices. Count $k$ physical maxima with equal input values at this **one** price, allowing arbitrary redesign. The [earlier downset bound](../identified-inputs/ties.md#a-sharper-bound-when-the-winners-contain-a-downset) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` gives

```math
H\ge L^c\quad\Longrightarrow\quad k=\Omega\big((c\ell)^2\log(c\ell)\big) \qquad(c\ell\to\infty).
```

Here even the best exponent feeds only $`\Omega(r^2\log r)`$ into this estimate. The independent dimension test gives $`k\ge\dim\mathrm{conv}\,p(W)=rm+\binom r2m^2`$. Within blocks products reduce to singles. Independence across blocks follows by taking mixed successive differences in two heights to isolate each product coefficient, then single differences for the remaining terms. For $`m=\lfloor(\log r)^{1/4}\rfloor`$ both estimates are $`o(\ell^2\log\ell)`$. Thus even taking the larger fails to reach the sharp target. Here $`\log H=\Theta(\ell/\log\log\ell)`$, on the scale of the loss in the earlier general estimate.

### An alternative count on these very faces

At the given price take the one-sided directional derivative at every gate. Affine gates keep their linear parts, strict maxima keep their winning inputs, and tied maxima compare both derivatives. This gives one circuit computing the support of $`\mathrm{conv}\,p(W)`$ in **all** directions with at most $k$ maxima. Finiteness keeps all strictly losing words out for sufficiently small displacements in each direction. The circuit retains the original sharing.

It exposes at most $`3^k`$ distinct faces. If two directions have identical ternary records, every comparison retains its outcome along the segment and a little past both ends. Induct over gates using affine tests with common strict signs or equality at both ends. On this extended segment the output is affine. A vertex deficit is nonnegative affine, so if zero at either interior endpoint of the original segment it vanishes on the whole segment. This argument uses all ties.

For $`r\ge3`$ take $`a=\lfloor r/2\rfloor`$ selector blocks and $b=r-a$ payload blocks. On each selector block use the differences $`y_{ij}=x_{ij}-x_{i,j+1}`$ with $`x_{i,m+1}=0`$. Each positive height selects its own row and height zero selects none. These differences are affine on raw bits. Index the $N=bm$ payload bits by $l$ and call them $`z_l`$. For each of the $am$ rows independently interleave the $b$ payload chains, respecting their internal orders. Let $`c_{ij}(l)`$ be the position starting at one in that row. With $`u=\sum y_{ij}`$, $`v=\sum z_l`$, use the direction given by

```math
v^2-\sum_{i,j,l}(2c_{ij}(l)-1)y_{ij}z_l-(N^2+1)(u-1)^2 .
```

This is a quadratic score in the original labels. On $W$ every difference is nonnegative, so $`u\ne1`$ loses strictly. With one row the least possible sum of $v$ distinct positive odd costs is $`v^2`$, attained exactly at that order's prefix. Every prefix occurs because it respects each chain. Reading the winners at consecutive sizes recovers the order for each row. This applies the [ordered-prefix test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` to affine differences and restricted orders. Permuting blocks independently at each of the $m$ levels already gives

```math
3^k\ge\left(\frac{(bm)!}{(m!)^b}\right)^{am} \ge (b!)^{am^2},\qquad k=\Omega\big((rm)^2\log r\big).
```

This implies $`k=\Omega(\ell^2\log\ell)`$ since $`\log^2(m+1)(1+\log\log(m+1))=O(m^2)`$. For $r=1,2$ dimension alone suffices for that target as $m$ grows. The counterexample concerns extraction by coordinate operations. The lower bound on comparisons survives by using the score space.

## Controls

**Sparse layers.** The layer of weight $j$ is exposed by $`-(\sum x_i-j)^2`$, with $`L=\binom nj`$. Retaining $d$ bits gives all weights from $`l=\max(0,j-n+d)`$ to $`u=\min(j,d)`$. At a center of weight $`z\in[l,u]`$, a word belongs to the maximal downset exactly when it deletes at most $`z-l`$ center bits and adds at most $`u-z`$ outside bits. These two extremes test all subwords. Its size is

```math
\left(\sum_{i=0}^{z-l}\binom zi\right) \left(\sum_{i=0}^{u-z}\binom{d-z}i\right).
```

By complementing first use weight $`s=\min(j,n-j)`$. Dropping $s$ bits gives all weights up to $s$ on the remainder, hence a downset of size at least $`2^s`$. Each projected word has at most $`2^s`$ completions. Therefore $`H\ge\max(2^s,L/2^s)\ge\sqrt L`$, and $`\log H/\log L\to1`$ when $`1\le s=o(n)`$ by $`\binom ns\ge(n/s)^s`$.

**Parity.** With $`n\ge3`$ the even words alone cannot be all winners on just those $n$ bits. Even and odd uniform laws agree on every quadratic monomial by toggling an unused bit. Expose them using $`q=\lceil\log_2(\lfloor n/2\rfloor+1)\rceil`$ extra bits by maximizing

```math
-\left(\sum_{i=1}^n x_i-2\sum_{j=0}^{q-1}2^j z_j\right)^2 .
```

Every even word has exactly one completion. On all $n+q$ labels we have $`L=2^{n-1}`$. Keeping $`n-1`$ data bits gives the whole cube and $H=L$, already optimal even allowing all extra labels. Keeping all data bits instead, two payload bits have every single remaining data bit as a shattered extension for $`n\ge4`$. Each fixed selector pattern forces payload parity and misses a complete prefix row. This extends the [seven-bit control](../identified-inputs/ties.md#a-sharper-bound-when-the-winners-contain-a-downset) in the cited earlier ticket.

## Verification

[Chains.lean](Chains.lean) checks that singleton closure forces neighboring heights and gives the $`3^r`$ cap given an injective height representation with the indicated singleton witnesses. Both theorems use `propext`, `Classical.choice` and `Quot.sound`. Projection into heights, sharpness, exposure, asymptotics and comparison counts are hand arguments. [chains.py](chains.py) enumerates 1,280 chain projections over four products, checks the three-selector failure and counts 36, 1,296 and 8,000 distinct interleaving faces, including competing multiple selectors. It checks 284 layer projections up to symmetry and seven parity lifts. These are finite checks. Priority of the deductions is open.
