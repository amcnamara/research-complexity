# The inner bound with local selector dependence

**Candidate lemma.** A sum of products of factors may use **different unary decompositions for every setting of each factor's own selector bits**. Count the largest number of products needed on any one such setting. Even in this model the inner family below needs exponential cost. The proof restates and generalizes [the depth-five charge](../bt-depth/unary.md) at [revision cf604321e](https://github.com/amcnamara/research-complexity/commit/cf604321ec2b688b179e70738e459cab0ec3e520). That argument has not been independently verified. [The review at 94cf36abc](../bt-review-two/review.md) covers only the original depth-four claim. The local dependence test was also suggested by the run supervisor.

## Inner instance

Use the [explicit graph family and one odd charge](../bt-depth/depth.md#base-estimate-and-conclusion) of the original proof. We need simple graphs with $n$ vertices, $`m=\Theta(n)`$ edges, edge connectivity at least three, constant maximum degree at most $\Delta$, and edge boundary at least $`h|U|`$ for every set of size at most $`n/2`$, with fixed $`0\lt h\le\Delta`$. Let $`T_\epsilon`$ on edge signs count vertices with incorrect incident parity and subtract a common shift. Use

```math
\eta=\frac{h\ln 2}{4096\Delta},\qquad
N\ge 2^{193}m^2/\eta^2,\qquad N=\Theta(m^2),\qquad
r=8\log_2 N .
\qquad (1)
```

Take $N$ a power of two, for instance round up a sufficiently large fixed integer times $`m^2`$. Each edge role $e$ has a private word of $r$ raw selector bits decoding to an address $`A_e`$ in the same set of $N$ data bits. For uniform independent raw bits the address stays uniform given **any** at most $`r/8`$ of its bits. To realize this, take $`r/8`$ binary rows of length $r$ whose nonzero combinations have weight greater than $`r/8`$. The address consists of their inner products modulo two with the raw word. Greedily avoid balls of radius $`r/8`$ around the span of previous rows. Their union has size at most $`2^{r/8}2^{r/8}(3/2)^r\lt2^r`$ by weighting words of weight $i$ by $`2^{-i}`$. Enumeration is polynomial in $N$. Deleting the revealed columns leaves full row rank.

Use a term for each pair of roles and pair of raw words decoding to the same location. Use another term for each vertex and tuple of incident raw words with distinct addresses, for each violating pattern at those addresses. Fix just those words and the indicated data. The DNF has $`N+mr`$ bits and at most $`\binom m2 2^{2r}+n2^{(r+1)\Delta}`$ terms of width at most $`(r+1)\Delta`$. Call its count minus $\epsilon$ the inner output. A collision contributes at least one. Without collisions the count is the unshifted edge count, positive by odd total charge, with one attained on all-zero data. In all cases the count is at most $`M=\binom m2+n`$. The shift is in $`[2^{-hn/12},1]`$.

Fix all raw words. If their addresses are distinct, average the unused data uniformly to obtain $`T_\epsilon`$ on the $m$ live bits. Write $I$ for this event under random raw words. It has probability at least $`1-\binom m2/N\ge1/2`$. Given $I$ the ordered addresses are a uniform injection. Averaging distributes over products on disjoint blocks. In formal variables for bit $i$, fixing it to $v$ assigns one to $`x_i^v`$ and zero to the other variable. Averaging assigns one half to each. The polynomial is set-multilinear with the required entry as the coefficient of each full Boolean word.

## Resource bound

Suppose the whole inner output on **all** words is a sum of at most $R$ nonnegative products. For each product separately its factors partition the input bits, with constants allowed. For each factor and each setting of **just its local raw bits**, suppose its remaining data table is a sum of at most $R$ nonnegative products of unary tables. Both the scalar weights and the tables can depend arbitrarily on those local bits. Empty data scope allows an arbitrary nonnegative scalar function of the local selectors. Then $`\log_2 R=\Omega(m)`$.

Here and in the direct test the following functional suffices. For a decomposition into products of unary tables, call the sum of their maxima its charge. This adds for sums and multiplies on disjoint scopes. By [Lee, Theorem 1.1, proof in sections 2–3](https://zenodo.org/records/24668142/files/Main.pdf#page=6) as [derived in the original note](../bt-depth/depth.md#base-estimate-and-conclusion), a signed linear functional on the edge tensor satisfies

```math
\Lambda(T_\epsilon)=-\epsilon,\qquad
\Lambda(g)\ge-2^{-hn/6}\max g
\quad\text{for each nonnegative unary product }g .
\qquad (2)
```

Indeed the cut cutoff is $`d=\lceil hn/2\rceil-1\ge\Delta`$ for large $n$, with $`2d\lt hn`$. The cylinder exponent is at least $`(d+1)/3`$. This uses the estimate before bounding the individual maxima by the maximum of the target. Thus **every** injective slice after averaging needs charge at least $`\epsilon 2^{hn/6}`$.

Assume $`R\le2^{m/2}`$. Fix one top product. Drop zero products and divide each factor $`F_j`$ by its maximum on its own **entire** cube of selector and data bits. The extracted scalar is at most $M$ since scopes are disjoint and this top product is pointwise dominated by the output. This single normalization holds even on raw collisions. Write $`B_j`$ for its data set, and $`u_{ej}`$ for the number of raw bits of role $e$ it holds. These sets and counts are fixed before sampling. In particular $`\sum_j u_{ej}=r`$.

* If $`|B_j|\le\eta N/m`$, expand the live table by slicing all but one live bit. For $a$ live bits its charge is at most $`2^{\max(0,a-1)}`$, including zero bits. Let $C$ count repeat hits to these small sets. After $i$ draws the probability of another is at most $`i\eta N/(m(N-i))\le2i\eta/m`$. Iterating the multipliers $`1+14i\eta/m`$ gives $`\mathbb E[8^C\mid I]\le e^{7\eta m}`$.
* If $`|B_j|\gt\eta N`$, use the local decomposition. Every term is bounded by one and remains so after averaging. The large factors together cost at most $`R^{1/\eta}`$.
* There are at most $`m/\eta`$ other, medium factors. We handle these by sampling one term per factor.

Fix one decomposition at each local word once and for all. At this word, express each nonzero term in sign coordinates as

```math
p_{j\ell}\prod_{x\in B_j}(1+\beta_{j\ell x}z_x),\qquad
b_{j\ell x}=\log_2(1+|\beta_{j\ell x}|)\in[0,1],\qquad
L_{j\ell}=\sum_x b_{j\ell x}.
```

Here $`p_{j\ell}`$ is its data mean. All these quantities may depend on the same local bits. We have $`\sum_\ell p_{j\ell}\le1`$ and $`p_{j\ell}2^{L_{j\ell}}\le1`$. Averaging deletes unused normalized unaries. Thus terms with $`L_{j\ell}\gt2m`$ have total charge at most $`t=R2^{-m}`$ per factor. Sample each remaining label with probability $`p_{j\ell}/(1+t)`$, putting spare mass, at least $`t/(1+t)`$, on a dummy with zero bias vector. Use independent samples $`Y_j`$ given raw words, defined on the full raw cube.

Call a hit to medium $j$ heavy if $`u_{ej}\gt r/16`$. A role has at most sixteen such sets. Given previous locations on $I$ the next hit is heavy with probability at most $`32\eta`$. Thus their count $H$ satisfies $`\mathbb E[8^H\mid I]\le e^{224\eta m}`$. Let $X$ sum $`b_{jY_j A_e}`$ over the other, light, medium hits. The charge for this product is at most

```math
M R^{1/\eta}(1+t)^{m/\eta}\,2^{C+H}\mathbb E_Y[2^X\mid\text{raw words}] .
\qquad (3)
```

The dummy covers the discarded charge after rescaling. The factor $`2^H`$ covers even the largest possible heavy biases.

## Which bits must stay hidden

Independently retain each medium factor with probability $`1/32`$, forming $J$. A role is free if its bits in $J$ number at most $`r/8`$. Let $`X_J`$ count only contributions to $X$ with retained factor and free role. For fixed words and labels each light hit survives with probability at least $`1/64`$. Conditional on retaining its own factor the expected additional bits read are at most $`r/32`$, so the chance of exceeding $`r/16`$ more is at most half. Jensen's inequality and then dropping the injection condition give

```math
\mathbb E[8^X\mid I]\le\mathbb E[2^{192X_J}\mid I]\le2\mathbb E[2^{192X_J}].
```

In the last expectation fix $J$, reveal its raw bits and sample its labels. Both the **law** of each retained label and its **entire vector** are determined by these revealed bits and the local random choice. The unretained labels sum out. The free addresses are independent uniform locations because the remaining raw bits are independent and fairness survives the exposure. This order would be unjustified if we still conditioned on $I$ or selected decompositions using nonlocal bits.

Each free role now contributes a variable $`V\in[0,1]`$ of mean at most $`2m^2/(\eta N)`$ by summing the bias budgets of retained factors. The chord $`2^{192V}\le1+(2^{192}-1)V`$ and (1) bound each conditional moment by $`1+\eta`$. Consequently $`\mathbb E[8^X\mid I]\le2e^{\eta m}`$. Hölder's inequality with three equal exponents gives $`\mathbb E[2^{C+H+X}\mid I]\le2e^{78\eta m}`$. Summing (3) over products under that one law, using $`(1+t)^{m/\eta}\le2`$ eventually, and applying (2) yields

```math
\epsilon 2^{hn/6}\le 4M R^{1+1/\eta}e^{78\eta m}.
\qquad (4)
```

Since $`m\le\Delta n/2`$, the last exponential is at most $`2^{hn/24}`$. This proves the claimed lower bound throughout the shift range.
