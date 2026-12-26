# Two estimates for one common affine permutation

Here $m$ is prime, $`k=\Theta(\sqrt m)`$, and $`0\lt u\lt1`$ is fixed. Take a product subset $R$ of $`\mathbb F_m`$ of density $u$. Let $Y$ be any subset of size at most $k$ independent of $R$. A second set $W$ of size at most $k$ may be chosen using **all** of $`R,Y`$ and any other data available before a fresh uniform invertible affine map $`\phi`$. Write primes for images under this map. In [the private rows](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md#the-form-used-for-the-seed), $Y$ is the original image, $W$ is a witness chosen by minimization, and each possible deletion belongs to $`Y'\cap W'`$. The whole point of using both sets is that $W$ can depend on $R$.

Take a deterministic collection of $`M=O(m)`$ orders of the field, allowing repetitions. Each order has its own first point $p$, prefix $`A_d`$ of length $d$ and rank function $r$ starting at one. Use

```math
\alpha=u/8,\qquad \beta=u/2,\qquad D=\lceil C\ln m\rceil ,
```

where $`C\gt 32/u`$. For a cutoff $T$ sufficiently large depending on $u$, call a set sparse from $T$ in an order if it has at most $`\alpha d`$ points of $`A_d`$ for every $`T\le d\le m`$, and dense from $T$ if it has at least $`\beta d`$ throughout that range.

## A rich prefix of the witness

Uniformly in the choices before relabelling, for $`T\le m`$ the probability of failure of sparsity of $`W'`$ from $T$ in **any** of the $M$ orders is at most

```math
O_u\left(\frac{M}{mT}\right). \qquad (1)
```

The constants also allow the fixed bounds in $`k=\Theta(\sqrt m)`$. To see the gain over the [ordered-pair moment](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#where-an-unweighted-threshold-could-fall), fix one order and condition on the original sets. If a prefix violates sparsity then $`d\lt k/\alpha`$. Round $d$ up to the next power of two $b$ (possibly unchanged). Thus $`T\le b\lt2k/\alpha\lt m`$ eventually and $`|A_b\cap W'|\gt\alpha b/2`$.

Each inverse map $`z\mapsto az+e`$ gives a distinct line meeting the grid $`A_b\times W`$ in exactly that many points. Let $N$ count the lines from these maps with more than $`\alpha b/2`$ incidences. Counting ordered pairs of distinct grid points on each such line gives $`N=O_u(k^2)`$, since each pair determines at most one line. Put $`a_0=\min(b,|W|)`$ and $`b_0=\max(b,|W|)`$. We claim $`N=O_u(k^2/b)`$.

* For $`N^3\lt a_0 b_0^2`$ we have $`N=O_u((bk^2)^{1/3})=O_u(k^2/b)`$ since $`b=O_u(k)`$.
* Otherwise $`a_0N=O_u(k^3)=o(m^2)`$ meets the characteristic condition of [Stevens and de Zeeuw, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3). Interchange the axes if necessary. For $N$ positive this gives

```math
(\alpha b/2)N\le I(A_b\times W,\mathcal L)
\ll a_0^{3/4}b_0^{1/2}N^{3/4}+N
\ll_u b^{3/4}k^{1/2}N^{3/4}+N. \qquad (2)
```

Take $T$ large enough to absorb the linear term and raise to the fourth power to get the claim. For bounded smaller $b$ with $`\alpha b\ge4`$ one may enlarge the constant in the pair estimate instead. Sum $`O_u(k^2/b)`$ over the powers of two, divide by $`m(m-1)`$ maps, and sum over orders. This proves (1), including the useful choice $`T=D`$.

## A background deficit with two prescribed hits

By a product lower tail bound, $`R'`$ is dense from $D$ in all orders except with probability at most $`Mm\exp(-uD/8)=o(1)`$. Consider smaller prefixes. For a given order the event of interest is

```math
p\in W',\quad
\exists\, T\le d\le D,\quad
\exists\, x\in (A_d\setminus\{p\})\cap Y',\quad
|R'\cap A_d|\lt\beta d. \qquad (3)
```

For $`T\ge 8`$, the probability of (3) in any order is at most

```math
O\left(\frac{M}{m}\sum_{d\ge T}d e^{-\gamma d}\right)+o(1),
\qquad \gamma=u/32. \qquad (4)
```

The error is uniform for $`M=O(m)`$. We do not multiply a conditional probability of two hits of $`W'`$ by an unconditional background tail.

Condition only on $Y$. Fix the order, $d$, $`x\in A_d\setminus\{p\}`$ and **any** $`z\in\mathbb F_m`$ as possible preimage of $p$. For each $`y\in Y\setminus\{z\}`$ the unique inverse map sending $`(p,x)`$ to $`(z,y)`$ is

```math
\psi_y(v)=z+\frac{v-p}{x-p}(y-z). \qquad (5)
```

Let $Z$ count the $y$ for which $R$ has fewer than $`\beta d`$ hits on $`\psi_y(A_d\setminus\{p\})`$. Each set has $`d-1`$ points, so the expected count is at most $`k e^{-\gamma d}`$ by the binomial lower tail bound. Omitting $p$ is important. For **each** remaining $v$, the right side of (5) is injective in $y$. Hence changing one bit of $R$ affects at most $`d-1`$ summands. There are at most $`k(d-1)`$ relevant bits.

In particular

```math
\Pr[Z\gt k e^{-\gamma d}+k^{3/4}\mid Y]
\le\exp(-2\sqrt{k}/D^3). \qquad (6)
```

Indeed reveal the relevant independent bits in turn. Each increment of the conditional mean has conditional mean zero and range of length at most $d$. Its conditional exponential moment at $`\lambda`$ is at most $`\exp(\lambda^2 d^2/8)`$ by the bounded variable inequality. Iterating and optimizing at $`\lambda=4k^{3/4}/(kD^3)`$ gives (6). The bound beats the union over $`MmD^2`$ choices, so outside an event of probability $`o(1)`$ the count bound holds simultaneously.

Now expose everything except $`\phi`$. We may sum this uniform bound over just the at most $k$ choices $`z\in W`$, however these were selected. Each ordered pair $`(z,y)`$ costs one of the $`m(m-1)`$ maps. The deficit on the full prefix implies the one counted by $Z$. Summing over the orders and $`x,d`$ gives an upper bound on the good event of

```math
\frac{Mk^2}{m(m-1)}\sum_{d=T}^D d(e^{-\gamma d}+k^{-1/4}). \qquad (7)
```

Since $`D^2k^{-1/4}=o(1)`$, this proves (4). The argument permits the same map for any fixed number of rows by a union bound.

## What the two estimates give together

Suppose a Boolean slot respects prefix dominance in this order. This means that if every prefix count of a word is at most the corresponding count of a second word, its answer is also at most the second answer. Suppose further that

* on all sets sparse from $T$, acceptance requires $p$,
* on all sets dense from $T$, presence of $p$ suffices for acceptance.

Consider deleting **any** $`x\in (Y'\cap W')\setminus\{p\}`$ and augmenting the remaining witness by $`R'`$. Outside (1), if the slot falls then $`p\in W'`$. The new word contains $p$, so it fails density at some length at least $T$. If $`r(x)\ge T`$, prefix dominance gives a prefix with strictly more hits on the witness than on the new word. Such a prefix includes $x$, and by sparsity it has fewer than $`\beta d`$ background hits. Thus in both cases we have a deficit on a prefix of length at least $`\max(T,r(x))`$. Outside failure of density from $D$ this gives (3). The probability of **any** such fall over these slots and possible deletions is therefore

```math
O_u\left(\frac{M}{m}
\left(\frac1T+\sum_{d\ge T} d e^{-\gamma d}\right)\right)+o(1).
\qquad (8)
```

This is small for large fixed $T$ and vanishes even for a fixed admissible $T$ when $`M=o(m)`$. For arbitrary slots respecting prefix dominance, deletions at ranks past $D$ cannot cause a fall whenever $`W'`$ is sparse and $`R'`$ dense from $D$. This last event holds with probability $`1-o(1)`$ by (1) and the product bound.
