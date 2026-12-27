# One unbounded product layer over arbitrary depth-three factors

**Candidate extension, separate from the [pinned depth-four proof](depth.md).** For every sufficiently large graph in that construction we give an explicit polynomial-size DNF on $K$ bits with a $`2^{\Omega(\sqrt K)}`$ lower bound for monotone AMC certificates of ordinary depth at most **five** and arbitrary fan-in, including DAGs, for every $`2^{-c\sqrt K}\le\epsilon\le1`$ with a fixed $`c\gt0`$. Here $`\Sigma\Pi\Sigma\Pi\Sigma`$ allows a sum of products of arbitrary unary tables within each factor of a top product. We change the encoding of the selectors. With plain binary addresses we also get $`2^{\Omega(K^{1/3})}`$ down to $`2^{-c'K^{1/3}}`$ by using a larger data pool.

**Why a different estimate is needed.** On $b$ bits the unary product $`\prod_i(1-\delta\,1[x_i=1])`$ has maximum one, full support and minimum at least $`1-b\delta`$ for $`0\lt\delta\lt1/b`$. It survives every pin. Even its full average can be arbitrarily close to its old maximum. The number of monomials in its expansion is exponential while its number of unary products is one. The argument below charges the bias of an individual product only at sampled locations. The issue is that the choice of product can itself depend on the sampled locations via the selectors.

## Parameters and address condition

Keep the simple three-edge-connected graphs of [depth.md](depth.md#base-estimate-and-conclusion) with $n$ vertices, $m$ edges, constant degree bound $\Delta$, constant edge expansion lower bound $h$ and one odd charge. Take $`0\lt h\le\Delta`$. Use $N$ data bits. Each edge role $e$ has its own $r$ raw selector bits. A fixed map from raw words to $N$ locations gives the address $`A_e`$. Draw the raw bits independently and uniformly. Require each address to be uniform. After fixing **any subset of at most** $`r/8`$ **raw bits of one role**, require the conditional probability of each location to be at most $\rho$. Set

```math
\eta=\frac{h\ln 2}{4096\Delta},\qquad
N\ge2m^2,\qquad m^2\rho\le \eta^2 2^{-193}.
\qquad (3)
```

Two constructions are given below. The constants keep the estimates simple.

As in [the binary construction](depth.md#model-and-the-family), use one term for each colliding pair of roles at each **pair of raw words** decoding to the same location, and one term for each vertex, tuple of incident raw words with distinct decoded addresses and violating pattern on those locations. Terms fix the specified raw bits and, for a violation, the data pattern. On every assignment at most $`M=\binom m2+n`$ terms hold. On a valid injection every fixing of unused data gives exactly the base violation count on the selected bits. There are at most $`\binom m2 2^{2r}+n2^{(r+1)\Delta}`$ terms, polynomial in $`K=N+mr`$ when $`r=O(\log N)`$. The minimum count is one.

Let $I$ be the event of distinct addresses. It has probability at least $`1-\binom m2/N\ge1/2`$. Conditional on $I$ the addresses form a uniform ordered sample without replacement. Fix the raw bits and **average** the unused data uniformly. In the polynomial these substitutions use zero and one for a pinned block, and one half for both variables in each averaged block. The target becomes $`T_\epsilon`$ on $I$. Disjoint products commute with this operation.

## What the functional charges

Write $\Lambda$ for the signed cut functional of [Lee, Theorem 1.1](https://zenodo.org/records/24668142/files/Main.pdf#page=6), as derived in [depth.md, (2)](depth.md#base-estimate-and-conclusion). With $`d=\lceil hn/2\rceil-1\ge\Delta`$ its two needed properties are

```math
\Lambda(T_\epsilon)=-\epsilon,\qquad
\Lambda(g)\ge-2^{-hn/6}\max g
\quad\text{for any nonnegative product of unary tables }g.
\qquad (4)
```

Charge a decomposition the **sum of the maxima** of its unary products. Charges add under concatenation and multiply when taking products on disjoint scopes. A bound on this charge suffices by (4), even if the list is very long.

Take a pruned $`\Sigma\Pi\Sigma\Pi\Sigma`$ formula with $S$ leaves. Assume $`S\le2^{m/2}`$ since otherwise the conclusion already holds. Fix one top product. Its factors $`F_j`$ are sums of at most $S$ nonnegative unary products on disjoint **factor** scopes, by automatic set-multilinearity. The products within a sum use the same scope. This follows because a bottom linear form with nonzero support uses just one block, and the next product above it has disjoint child scopes. Normalize each factor by its maximum over its own selector and data bits. The product of these maxima, including any outer scalar, is the maximum of this top product by disjointness, at most $M$ by domination on the full input cube. Thus each normalized factor takes values in $`[0,1]`$. Its data set is $`B_j`$. These sets partition the $N$ locations, ignoring empty sets. The number of raw bits of role $e$ in this factor is $`u_{ej}`$, with $`\sum_j u_{ej}=r`$. These partitions are fixed before sampling and may differ for every top product.

## Three bounds on normalized factors

1. **Small** means $`|B_j|\le\eta N/m`$. With $`a_j`$ selected bits in this factor, the restricted table costs at most $`2^{\max(0,a_j-1)}`$ by expanding all but one bit. Every summand has maximum at most one. Let $C$ count repeat hits to small factors, summing the exponents. After $i$ draws the conditional probability of another repeat is at most $`i\eta N/(m(N-i))\le2i\eta/m`$. Consequently $`\mathbb E[8^C\mid I]\le\prod_{i=0}^{m-1}(1+14i\eta/m)\le\exp(7\eta m)`$.
2. **Large** means $`|B_j|\gt\eta N`$. Use the given sum of unary products. Each summand is at most one everywhere and stays so when averaged, giving cost at most $S$ per factor. There are at most $`1/\eta`$ of them.
3. **Medium** covers the rest, fewer than $`m/\eta`$ factors. Here individual products can put their bias almost anywhere, so we must account for the selector bits in the same factor.

For a medium factor and fixed raw words, write its summand $\ell$ in sign coordinates as

```math
p_{j\ell}\prod_{x\in B_j}(1+\beta_{j\ell x}z_x),\qquad
b_{j\ell x}=\log_2(1+|\beta_{j\ell x}|)\in[0,1],\qquad
L_{j\ell}=\sum_{x\in B_j} b_{j\ell x}.
```

Divide each data unary by its uniform mean, dropping identically zero terms. The normalized unary values are fixed before any raw word is sampled, and $`p_{j\ell}`$ is the data mean of that term, depending only on raw bits in factor $j$. Nonnegativity gives $`\sum_\ell p_{j\ell}\le1`$ and $`p_{j\ell}2^{L_{j\ell}}\le1`$. Averaging unused bits retains the prefactor and removes their normalized unaries. On $I$ the resulting maximum is

```math
p_{j\ell}2^{\sum_{e:A_e\in B_j} b_{j\ell A_e}} .
```

Terms with $`L_{j\ell}\gt2m`$ therefore cost at most $`t=S2^{-m}`$ in total per factor. For each medium $j$, sample a label $`Y_j=\ell`$ with probability $`p_{j\ell}/(1+t)`$ for the remaining terms. Put spare probability on a dummy with all biases zero. Its probability is at least $`t/(1+t)`$. Use independent samples given the raw words. Define this experiment on **all** raw words including collisions, using the same local means.

Let $H$ count hits $`A_e\in B_j`$ to medium factors reading $`u_{ej}\gt r/16`$. For each role at most sixteen such factors exist. Given any preceding addresses on $I$, the probability of such a hit is at most $`16\eta N/(N-i)\le32\eta`$. Hence $`\mathbb E[8^H\mid I]\le\exp(224\eta m)`$. For all other medium hits define

```math
X=\sum_{\substack{e,j\ \text{with }j\ \text{medium}\\[0pt] A_e\in B_j,\ u_{ej}\le r/16}} b_{jY_j A_e}.
```

The dummy contributes at least $t$ after rescaling by the common denominator, covering the discarded terms. Each hit in $H$ contributes at most one to the bias exponent. Multiplying the label expectations over factors, the top product after restriction on $I$ has a decomposition of charge at most

```math
M S^{1/\eta}(1+t)^{m/\eta}\,2^{C+H}\mathbb E_Y[2^X\mid\text{raw words}].
\qquad (5)
```

## Separating a sampled label from the bits that select its location

This step allows dependencies in both directions between different factors. Independently retain each medium factor with probability $`1/32`$, obtaining a set $J$. Call role $e$ free if factors in $J$ together read at most $`r/8`$ of its raw bits. Write $`X_J`$ for the part of $X$ using retained factors and free roles.

Fix the raw words and all sampled labels. Each summand of $X$ survives with probability at least $`1/64`$. Indeed, conditional on retaining its $j$, this factor uses at most $`r/16`$ bits of its role and the expected additional number seen is at most $`r/32`$. Markov's inequality gives the claim. Thus $`X\le64\mathbb E_J X_J`$. By convexity and then dropping the injection condition for a nonnegative integrand,

```math
\mathbb E[8^X\mid I]\le\mathbb E[2^{192X_J}\mid I]\le2\mathbb E[2^{192X_J}].
\qquad (6)
```

For the last expectation, fix $J$, reveal exactly its raw bits and sample only its labels. Label probabilities use just the revealed bits. Unread bits remain independent fair bits. This order is legitimate because all unretained labels have been marginalized out and $I$ is no longer imposed. The free addresses are now independent across roles, each with point probabilities at most $\rho$. For each free role its contribution $V$ lies in $`[0,1]`$ by disjointness of the data sets, with

```math
\mathbb E V\le \rho\sum_{j\in J}L_{jY_j}\le 2\rho m^2/\eta .
```

The chord bound $`2^{192V}\le1+(2^{192}-1)V`$ and (3) give a conditional moment at most $`1+\eta`$ per free role. Multiply over at most $m$ independent roles, then remove the conditioning in this experiment. Equation (6) yields $`\mathbb E[8^X\mid I]\le2\exp(\eta m)`$.

## Consequence at this depth

Hölder with exponents three on the joint distribution given $I$ yields

```math
\mathbb E[2^{C+H+X}\mid I]\le
\left(2\exp((7+224+1)\eta m)\right)^{1/3}\le2\exp(78\eta m).
```

Since $`(1+t)^{m/\eta}\le2`$ for large $m$, each top product costs at most $`4M S^{1/\eta}\exp(78\eta m)`$ in expectation by (5). Sum over at most $S$ products, always using the same distribution of valid slices. Apply (4) to each decomposition. Every slice has the same negative target value. Therefore

```math
\epsilon\,2^{hn/6}\le4M S^{1+1/\eta}\exp(78\eta m).
```

We have $`m\le\Delta n/2`$ and $`78\eta m\le hn(\ln 2)/24`$. Thus $`\epsilon\ge2^{-hn/12}`$ forces $`S^{1+1/\eta}\ge2^{hn/24}/(4M)`$, exponential in $n$. This is a functional bound, with no upper bound asserted on the number of expanded terms.

**Product output.** For $`\Pi\Sigma\Pi\Sigma\Pi`$, fix any valid addresses and arbitrary unused data. The star argument of [depth.md](depth.md#product-at-the-root) forces all live data into the same root child. Every pair of data locations can be live together. Hence a single child contains all data blocks before restriction. All other children are scalars after pinning selectors, with nonzero product on every valid slice. The distinguished $`\Sigma\Pi\Sigma\Pi`$ child restricts to a positive multiple of $`T_\epsilon`$, with identical tensor rank. Apply [depth.md, (1)](depth.md#sum-at-the-root) to that child. Its proof ignores address conditions, uses uniform injections and fair pins of unused data, and requires only the same rank on each slice. Both root cases allow arbitrary gate reuse by unfolding at most five layers, with at most the fifth power of the maximum fan-in in leaves as in the depth-four proof.

## Explicit selector choices

* Plain binary words suffice for $N$ the least power of two at least $`m^3`$. Here $`r=\log_2 N`$ and $`\rho=N^{-7/8}`$ suffice, so (3) holds eventually.
* To keep $`K=\Theta(m^2)`$, take $N$ the least power of two at least $`2^{193}m^2/\eta^2`$, $`b=\log_2 N`$ and $`r=8b`$. Choose $b$ binary rows of length $r$ with every nonempty XOR of rows having weight greater than $`r/8`$. Greedily avoid the balls of radius $`r/8`$ around the span of earlier rows. A ball has size at most $`2^{r/8}(3/2)^r`$ by weighting words of weight $i$ by $`2^{-i}`$. Even $`2^b`$ such balls cover fewer than $`2^r`$ words. Take the first available row each time. Enumeration is polynomial in $N$. One may use a fixed integer multiple of $`m^2`$ above the indicated threshold before rounding. The address consists of the $b$ binary inner products of the raw word with these rows. Deleting at most $`r/8`$ columns leaves full row rank by construction, so the conditional address is uniform and $`\rho=1/N`$ works.

Both choices give the claimed input lengths and shift ranges since $`m=\Theta(n)`$. The large constants serve an asymptotic argument. The second construction uses the elementary linear orthogonal array criterion. Neither claim concerns every positive shift or unrestricted depth. This extension is a separate mathematical derivation pending independent review.

## Control with private tables

Give each of an even number $m$ of roles its own $q$ data bits and a local address. Pair the roles. For each pair test equality of their two selected bits. The test is a sum of $`2q^2`$ unary products by listing the two addresses and their common bit. Multiply the tests across pairs. This is a single small product of depth-three factors. After **any** valid choice of addresses and averaging unused bits, the remaining table is equality on two words of length $`m/2`$. Its flattening across the paired sides is the identity of order $`2^{m/2}`$. A nonzero nonnegative unary product below this table can cover only one diagonal entry, so every decomposition costs at least $`2^{m/2}`$ in summed maxima. This is an obstruction to a per-product estimate with private tables. It need not be the whole shifted certificate. The data pool in the proof above is shared, and a factor holding both selectors of a pair cannot concentrate their locations in a small private set.
