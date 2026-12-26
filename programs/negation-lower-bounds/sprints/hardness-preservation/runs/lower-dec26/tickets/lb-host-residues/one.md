# One missing witness position can require a large change of word

**HOST · family · strengthening and control.** Each bound in [vectors](vectors.md), [mixed clauses](mixed.md) and [short supports](clauses.md) holds when the negative promise consists only of false $p$-sets missing **one** element of a witness. A word at that distance from truth need not be within one exchange of the particular winner that a term covers. Indeed polynomially many permitted terms using only counts in one region per atom can protect even **all** $p$-sets against any $`O(L/\ell)`$ exchanges. We give the matching order for this protection problem on the actual pivotal winners.

## Avoid the witness in the reserve

Use the notation of each respective proof. In the first two, $K$ and a witness $W$ are chosen using only $`P,S`$, before $R$ is drawn uniformly within $P$. The event on $`P,S`$ allowing these choices has probability $`1-o(1)`$. We now require $`R\cap W=\varnothing`$ instead of asking the chosen subset of $R$ to contain $`W\cap R`$. Since $`|W|\le k`$ and $`r=o(m)`$, the conditional chance is at least

```math
\prod_{i=0}^{r-1}\left(1-\frac{k}{|P|-i}\right)
\ge \exp\!\left(-\frac{2kr}{|P|-r}\right).
```

* In [the unrestricted observation bound](vectors.md#paying-for-the-witness-before-exchanging), $`|P|-r\ge m/9`$ eventually. Thus the chance is at least $`\exp(-18c\nu/2048)\ge 2^{-c\nu/32}`$. This still exceeds the $`2^{-c\nu/4}`$ failure bound even after the factor $`1-o(1)`$.
* For [both rows of the mixed bound](mixed.md#assemble-a-winner-before-choosing-the-measurements-to-preserve), $`|P|-r\ge m/64`$ eventually. The exponent costs $`O_A(\ell^{3/2})`$ since $`r=O_A(m/L)`$. The failure bounds are exponentially small in at least $L$.
* The [short-support argument](clauses.md) already uses only single exchanges.

These comparisons use unconditional failure estimates. Nothing is resampled conditional on avoidance in those estimates. On a common good draw the starting winner still exists with the same weight because the whole witness lies outside the reserve. Compensation in the reserve can now lose **no** witness positions. The dropped pivotal point is the only one lost. In particular the numerical ranks and the simultaneous conclusions remain unchanged.

## An exchange guard using only subset counts

Fix $`m/32\le p\le m/16`$. Call the exchange distance of $p$-sets $`X,Y`$ the number $`|X\setminus Y|=|Y\setminus X|`$. A menu protects up to distance $d$ if at each required winner $X$ some term accepts it and rejects **every other** $p$-set within distance $d$, including other winners. This is a local control on individual terms. We do not require rejection by the full OR here.

For every fixed $`C\gt0`$ set $`d=\lfloor CL/\ell\rfloor`$. Identify positions with the prime field. Use $2d$ measurements

```math
 M_j(X)=\sum_{v\in X}v^j\bmod m,\qquad
 0\le j\lt 2d,
```

using the constant-one function for $`j=0`$. List all $`m^{2d}=n^{O_C(1)}`$ simultaneous values, one CNF per list entry, each enforcing its specified vector. Two distinct $p$-sets at distance at most $d$ have unequal vectors. Otherwise their difference is a nonzero signed vector on $`s\le 2d`$ field positions annihilated by the first $s$ rows of the matrix, impossible by the Vandermonde determinant on distinct positions.

Implement each fixed $`M_j`$ constraint as a CNF using [the allowed partition](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) into $`G=O(\ell^5)`$ regions of size at most $`\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$. For each region and each bit of the integer representative of the coefficient $`v^j\bmod m`$, use the subset of that region whose coefficients have this bit set. Its count is exact modulo $m$. The weighted sum of these counts with binary place values gives $`M_j`$. For each vector of regional bit counts in $`\{0,\ldots,m-1\}^{G\lceil\log_2 m\rceil}`$ yielding a wrong value, include one clause. Its alternatives assert inequality to the proposed count in one of these subsets. All wrong vectors are thereby excluded. The number of clauses per measurement is at most

```math
 m^{G\lceil\log_2 m\rceil}=2^{O(\ell^7)}=n^{o(1)}.
```

Charge every atom occurrence and its full coefficients and membership description, costing at most a polynomial factor in $m$ per occurrence. All choices have one polynomial price. There are no supplied count signals or shared predictions for the different clauses. Even though the **mathematical** label uses global sums, each **atom** uses just a subset count in one region. This guards all $p$-sets. Its OR would also accept every loser.

## Ceiling on the same winners

Choose a pool $P$ of size $`\lfloor m/8\rfloor`$ missing more than $`k/16`$ elements of every witness, a minimal $K$ and a witness $`W\subseteq P\cup K`$ as in [the pool argument](vectors.md#an-exterior-image-point-outside-all-the-obstructions-for-a-given-system). For $`1\le u\le\min(d,\lfloor L\rfloor)`$, fix a $`(p-u)`$-set $B$ between $W$ and $`P\cup K`$. This is possible since $`p-u\ge k`$ eventually. Every extension of $B$ by $u$ positions of $`P\setminus B`$ is a pivotal winner by minimality. All these extensions are at pairwise exchange distance at most $u$. No two can use the same protecting term even with arbitrary computation.

Thus at least $`\binom{|P\setminus B|}{u}\ge(\Omega(m)/u)^u`$ terms are needed. For a polynomial menu this forces $`d=O_A(L/\ell)`$, first excluding $`d\ge\lfloor L\rfloor`$ and then taking $`u=d`$. This is related to [the earlier ceiling for increasing guards](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/profiles.md#a-ceiling-for-guards-protecting-every-present-bit). Here the comparisons are between equal-weight pivotal winners and protection covers all other nearby words, without a monotonicity assumption. The ceiling alone places no restriction on a separator allowed to group nearby winners together.

This guard prevents an argument that seeks, inside every accepting term, an equally accepted loser within a small number of exchanges. For each of its terms the vector of actual weighted sums has only $`m^{2d}`$ possible values. The strengthened observation bound instead finds a common pivotal winner with a possibly distant false word of the **same** vector missing one element of its witness.
