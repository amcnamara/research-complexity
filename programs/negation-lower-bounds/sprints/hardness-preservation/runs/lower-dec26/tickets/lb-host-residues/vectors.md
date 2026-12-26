# Many overlapping residue measurements on the same pivotal winners

**HOST · family · candidate obstruction.** The [literal result](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md) used a decision tree for each signed CNF. A single residue constraint can depend on many live bits. Here every term may inspect a **whole vector of sums** on unrelated, overlapping sets, and decide by any function of the vector. We prove a lower bound on the number of possible joint values that must be available in this model. It applies even to weighted tests using the entire input.

## Price and promises

Use the fixed [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) seed $h$. Let $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`\lambda=\log_2 m`$ and $`\nu=\log_2\lambda`$. A witness is the image on $`1,\ldots,k`$ of a polynomial of degree less than $c$ over the prime field of order $m$, provided it has at least $`\lceil k/2\rceil`$ distinct values. Here $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$ and $`m^c\le2^{k/2}`$ by the [CKR choices, v2, proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12). The seed tests whether the support contains any witness.

At **each** integer $`m/32\le p\le m/16`$, use [the two promises](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). Cover all true $p$-sets with a pivotal deletion. Reject false $p$-sets missing at most $`\lceil 2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ positions of some witness. No other answers are prescribed.

Put

```math
\delta=1/512,\qquad
r=\left\lfloor\frac{m c\nu}{2048 k}\right\rfloor,\qquad
H=\delta r/32 .
```

Before seeing the input, list at most $`2^{c\nu/8}`$ measurement systems. Each system has its own part $J$ of size at most $`\delta m`$, inspected without restriction. On the complement it has an additive map $`A(T)=\sum_{i\in T}a_i`$ with values in any abelian group. On subsets of any fixed set of at most $r$ positions outside $J$, assume at most $`2^H`$ distinct sums. The observation consists of $`X\cap J`$ and $`A(X\setminus J)`$.

**Claim.** For all sufficiently large lengths there is one required winner $X$ such that **for every** system some required loser gives exactly the same observation. The loser can depend on the system. Consequently even arbitrary functions of these observations, one per system, cannot give a valid OR cover. Indeed any term accepting that winner accepts its corresponding loser. The claim allows the accepting term to be chosen after seeing the whole input.

In the [local atom model](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) take one system per CNF term. Stack **all** coefficient vectors used by its atoms, including each component of vector tests, and restrict the columns to positions outside $J$. If the field rank is $d$, the complete sum vector takes at most $`m^d`$ values on that complement. The bits on $J$ restore the other contributions. Thus some term must have rank **greater than** $`H/\lambda`$ even after the best choice of such a $J$. In particular the required rank is at least of order

```math
\frac{m\log_2\log_2 m}{(\log_2 m)^2}
=\Theta\!\left(\frac{m\log_2\ell}{\ell^2}\right).
\qquad (1)
```

Here $`c\nu/L\to\infty`$, so one ambient polynomial price allows fewer than the displayed number of systems. This consequence covers arbitrary membership sets, any number of occurrences of dependent measurements, any grouping into clauses, and any number of independent choices among the atoms of each clause. Exact subset counts on proper subsets are special cases. All their values from zero through the subset size are distinct modulo $m$. No common partition across terms is required.

## An exterior image point outside all the obstructions for a given system

Draw a uniform set $P$ of size $`\lfloor m/8\rfloor`$. Independently draw a uniform polynomial of degree below $c$ by its coefficients and let $S$ be its image before any validity test. With probability $`1-o(1)`$,

1. $S$ is valid, by the expected count $`\binom k2/m=O(1)`$ of colliding pairs.
2. Every witness has more than $`k/16`$ positions outside $P$. Otherwise one can discard $`j=\lfloor k/16\rfloor`$ positions from some witness and find all remaining ones in $P$. The union bound is at most $`2^{k/2}\binom kj 8^{-k/2+j}=2^{-\Omega(k)}`$.

On these events choose $`K\subseteq S\setminus P`$ inclusion-minimal with $`h(P\cup K)=1`$ and fix a witness $`W\subseteq P\cup K`$, before any further draws. Every true subset of $`P\cup K`$ must contain $K$, so $`W\setminus P=K`$ and $`|K|\gt k/16`$. This is the [minimality argument](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#an-accepting-path-must-read-many-positions) with a larger pool. We cannot assume that an arbitrary point of $`S\setminus P`$ is essential.

Independently of all choices given $P$, take a uniform $r$-subset $R$ of $P$ and fair independent bits with support $`Z\subseteq R`$. Use the same draw even when one of the first two events fails. Marginally $R$ is a uniform $r$-set on the whole domain and $`(R,Z)`$ is independent of $S$.

For each system zero its columns on $J$ and append an integer count of positions outside $J$. On any $R$ this costs at most $`(r+1)2^H\le2^{\delta r/16}`$ possible values eventually. The [movement lemma](movement.md) gives a blocked set of size less than $`\delta m`$ for each system simultaneously, except with probability at most

```math
2^{c\nu/8}\exp(-\delta r/16).
\qquad (2)
```

For one system let $U$ be the union of its blocked set and $J$. Consider $`|U|\le2\delta m`$. Conditional on the reserve and its bits, $U$ is fixed and does not depend on the polynomial. The number $N$ of evaluations in $U$, counting repeats, is a sum of $k$ Bernoulli variables of mean $`|U|/m`$ each. They are $c$-wise independent by interpolation. For $`u=2\lfloor c/2\rfloor`$ the centered moment of degree $u$ agrees exactly with the independent one by expansion. Hence

```math
\Pr[|S\cap U|\ge k/16\mid R,Z]
\le \Pr[|N-\mathbb EN|\ge k/32\mid R,Z]
\le (C u/k)^{u/2}
=2^{-(1/2-o(1))c\nu}.
\qquad (3)
```

Here the mean is conditional on the fixed set. For the moment bound, integrate the independent Hoeffding tail $`2\exp(-2x^2/k)`$ against $`ux^{u-1}`$ to get $`2(k/2)^{u/2}(u/2)!`$, then apply Markov. We used $`\log_2(k/c)=\nu+O(1)`$. This estimate uses no independence beyond $c$ on the polynomial. After summing over the systems and adding (2), the probability of either kind of failure is at most $`2^{-c\nu/4}`$ eventually since $`r/(c\nu)\to\infty`$.

## Paying for the witness before exchanging

The preceding probability was **unconditional**. We still need the fair bits to include every witness position in the reserve. Given $`P,S`$ satisfying 1 and 2 and the chosen witness,

```math
\mathbb E[|W\cap R|\mid P,S]\le 9kr/m\le 9c\nu/2048 .
```

Thus with probability at least $`3/4`$, $`|W\cap R|\le c\nu/32`$. On such a reserve the chance of $`W\cap R\subseteq Z`$ is at least $`2^{-c\nu/32}`$. The joint probability of 1 and 2 and these two reserve conditions is at least $`2^{-c\nu/32}/2`$ eventually. This exceeds the unconditional failure bound for the systems. Fix a draw satisfying everything. Conditioning the polynomial on the witness before (3) would have been unjustified.

Form a $p$-set $X$ inside $`P\cup K`$ containing $W$ with $`X\cap R=Z`$. Indeed $`|W\cup Z|\le k+r=o(m)`$, and the positions of $P$ outside $R$ suffice to pad to $p$. Every $`v\in K`$ is pivotal. For each system, $`|S\cap U|\lt k/16`$ ensures some $`v\in K\setminus U`$. Since $`v\notin R`$ it is unblocked. Drop it and change the bits of $R$ as in [the specified-part rule](movement.md#ignoring-a-specified-part-of-the-input), preserving weight and the whole observation. The new word $Y$ is inside $`P\cup K`$ and omits $v$, so $`h(Y)=0`$. It can lose no more than

```math
 |W\setminus Y|\le 1+|W\cap R|
 \le 1+c\nu/32
 =o(k/\log_2\ell)
```

positions of $W$. Thus it is an actual required loser. The number of bits changed outside the witness is unrestricted. This last argument uses the prescribed near-witness promise and does not assert a single swap.

## Limitation

A count of all positions in each cell of a partition can be maintained by moving one bit inside a cell. The [partition argument](https://github.com/amcnamara/research-complexity/blob/c93d9f3043a7867d705d9bdc284d9e3a41fefa15/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/partition-exchange.md) also handles some additional signed CNF answers. In the present model even one weighted row can give all positions different coefficients, so matching columns one at a time is unavailable. For example distinct coefficients on a region force every nontrivial single exchange within it to change the sum. The present compensation can reconfigure the entire reserve.

Conversely, the local model permits high rank on most coordinates within each term. Even the $m$ singleton rows have full rank. This argument counts whole vectors per term, regardless of which atoms are active. It does not replace the literal argument at full rank, prove a lower bound on all local sources, or charge distinct expanded choices of the raw five layers as separate gates.
