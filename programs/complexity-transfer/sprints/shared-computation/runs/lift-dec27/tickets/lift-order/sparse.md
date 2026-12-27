# Exact and approximate balance on the same sparse hard set

Here is a sharpening of the positive comparison in [the cluster construction](clusters.md). Use $`s=\log_2 n`$, $`m=\lceil s^3\rceil`$, $`k=\lceil m/\log_2 m\rceil`$, and set

```math
u=\left\lfloor m/(100s)\right\rfloor .
```

**Claim.** For all sufficiently large $n$ there exists one set of distinct rows with

* index length $`m+O(\log m)`$ bits,
* exactly uniform projections through order $u$,
* every projection probability through order $k$ within relative error $`1/m`$ of uniform,
* a partition into $`2^{o(m)}`$ equal clusters, each using $`O(m/\log m)`$ addresses at each of the first $`h=\lceil m\log_2 m\rceil`$ positions.

Each cluster separately forces $`2^{\Omega(m)}`$ physical rectangle vertices for every linear-width Boolean CNF in the ticket model, even after arbitrary erasure of one eighth of its rows. The same follows on the union by averaging. The row set is fixed before the formula. As usual for linear width the asymptotics hold for each fixed positive width fraction.

A supported pattern on $k$ letters forces at least $`m^k/(1+1/m)`$ rows. By the dimension argument in [clusters.md](clusters.md), an exact order $v$ at this size satisfies $`v\le (2+o(1))m/s`$. Indeed first $`m^v\le |A|`$ implies $`v=O(k)`$, and then the term of order $`\lfloor v/2\rfloor`$ in the dimension bound gives the assertion. Thus both the leading index length and the order of growth of the exact strength are optimal. Exactness all the way to $k$ still requires a larger set.

## A small exact array with few points in any narrow box

Write $`a=\lceil\log_2 m\rceil`$, $`B=[m]^n`$, and put

```math
N=m^u\left\lceil 2^{m/2}/m^u\right\rceil,\quad p=N/|B|,\qquad R=\lceil 6s\rceil .
```

We construct a strength $u$ array $`P\subseteq B`$ of size $N$ in which the suffixes of length $`n-h`$ are distinct. Every box restricting any $k$ positions to lists of size at most $a$ will contain fewer than $R$ points of $P$.

Use the local central limit theorem of [Kuperberg, Lovett and Peled, v3, Theorem 4.1, equation (37)](https://arxiv.org/pdf/1302.4295v3#page=29). We need the estimate at **all lattice points**, in addition to the central value used for existence of an array. Here are the parameters from [their orthogonal array calculation, Claims 3.3–3.5 and (15)](https://arxiv.org/pdf/1302.4295v3#page=15).

Take the space spanned by indicators of named patterns on at most $u$ coordinates. It contains constants and is transitive by relabeling the letters. Use the basis $`\phi`$ of these indicators avoiding one reference letter on their named coordinates, including the constant. Its lattice is the full integer lattice, its divisibility constant is $`m^u`$, and its dimension $d$ and the integer basis bound $`c_3`$ for the orthogonal complement satisfy

```math
d\le(emn/u)^u,\qquad c_3\le 2^{u+1}d,\qquad
\log_2 d,\ \log_2 c_3\le m/100+o(m).
```

The primal basis bound is one. Here $`u\log m=o(m)`$, so $`\log_2 N=m/2+o(1)`$. The theorem's required lower bound on $`\min(N,|B|-N)`$ is at most $`2^{(8/100+o(1))m}`$ by substituting into the constant times $`c_3^2 d^6\log^6(2c_3d)`$. The normalized additive error in (37) is $`O(d^3\log^{3/2}(2d)/\sqrt N)=o(1)`$ uniformly.

Draw a Bernoulli subset $T$ of $B$ at rate $p$, and let $`X=\sum_{x\in T}\phi(x)`$, $`\lambda=\mathbb E X`$. Divisibility puts $`\lambda`$ in the lattice. The Gaussian factor at that point is one and at every other point is at most one. Thus eventually

```math
\sup_z\Pr[X=z]\le 2\Pr[X=\lambda],\qquad \Pr[X=\lambda]\gt0 .
```

The central event makes $T$ a set of exactly $N$ words with the desired strength. For any fixed $r$ distinct words forming a set $F$, remove $F$ from each central sample containing it. This injection lands at the lattice value $`\lambda-\sum_{x\in F}\phi(x)`$. The ratio of original to image probability is $`(p/(1-p))^r`$. Consequently

```math
\Pr[F\subseteq T\mid X=\lambda]\le2(p/(1-p))^r. \qquad (1)
```

This argument avoids applying a limit theorem to a punctured domain.

For a fixed box the conditional chance of at least $R$ points is at most $`2(N(a/m)^k/(1-p))^R`$ by summing (1) over the possible choices. Its binary logarithm is at most $`1+R(-m/2+o(m))`$. The logarithm of the number of boxes is at most $`k(\log n+(a+1)\log m)=o(ms)`$, using lists with repetitions for nonempty choices. The chance of any repeated suffix is at most $`2N^2m^{-(n-h)}/(1-p)^2=o(1)`$ by (1) for pairs. Fix a single central sample $P$ passing both tests.

## Independent translations with a coarse prefix

Use the strength $k$ array $`\mathcal C\subseteq[a]^h`$ and the prefix map $`f(c,x)`$ of [clusters.md](clusters.md). Recall that $`\log_2|\mathcal C|=o(m)`$. At each position the map retains leftover letters and sends every other input to the same offset in the block designated by $c$. For fixed $c$, each output has at most $a$ possible input letters at that position.

For each $`c\in\mathcal C`$ take

```math
Q=\left\lceil\frac{m^6m^k}{N|\mathcal C|}\right\rceil
=2^{m/2+o(m)}
```

independent uniform translates of $P$ by coordinatewise addition modulo $m$, independently across $c$. Apply the designated prefix map to each translated word, leaving the suffix unchanged. Each cluster uses one label $c$ and has $QN$ entries. Within each translate the suffixes are distinct by construction. Across translates the probability of any repeated suffix is at most $`(QN|\mathcal C|)^2m^{-(n-h)}=o(1)`$. Hence we can use the uniform counting law with equal weights on the labels, translates and original points.

Every translate has uniform input letters through order $u$. For each label this gives a product of uniform input letters on the tested positions before applying the prefix map, irrespective of the shifts. Averaging over the uniform coarse label restores exactness at these orders by the offset calculation in [clusters.md](clusters.md). It handles mixed requests because suffix letters in the projection were independent of the prefix letters and uniformly distributed conditional on the label.

For a specified $k$-pattern, its number of occurrences contributed by a single translated array is between zero and $R$. Indeed the inverse image imposes lists of size at most $a$ on those $k$ positions of $P$, even after undoing the shift. The contributions are independent over the translates. Each translated point has a uniform input in expectation over its shift. Averaging the prefix map over the labels now uses strength $k$ of the coarse array. Thus the total expected count is $`QN|\mathcal C|m^{-k}\ge m^6`$. Divide contributions by $R$ and apply the bounded-variable multiplicative Chernoff bound. The chance of relative error greater than $`1/m`$ is at most

```math
2\exp(-m^4/(3R)).
```

This tends to zero even after summing over all $`\binom nk m^k`$ choices since $`k\log(nm)=O(ms)`$. Summing over extensions gives the same relative error on all smaller projections. The total index length is $`\log_2(QN|\mathcal C|)=k\log_2 m+6\log_2 m+o(1)`$ before rounding.

## Hard continuations in every cluster

For each label, look down the list of translates at one fixed point of $P$. Its suffixes are $Q$ independent uniform words. Apply the [sparse finite transfer](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/transfer.md) and [erasure bound](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/result.md) at capacity $`\lfloor 2^{m/4}\rfloor`$ on $`n-h`$ variables with the same alphabet. Its record budget is $`2^{m/4+o(m)}`$, so failure has probability at most $`2^{2^{m/4+o(m)}-Q/8}`$. This permits a union bound over all labels along with the previous tests. For the other points of $P$ the lists are fixed translates of this one, which preserve the same conclusion by relabeling Bob's tables.

After the stated erasure some point's list retains at least seven eighths of its entries. Fix the prefix tables to a Boolean setting leaving width at least the original width minus $h$. Use each surviving suffix to select its full row. As in [the restriction proof](clusters.md), these are separate maps preserving every original legal output, binary cover and merge. The [full-product estimate](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md) at the remaining linear width and the finite transfer give the claimed exponent. All sampling is for nonuniform existence.

## What this much exactness can still hide

Fix any $`0\lt c\lt1`$ and width fraction $`0\lt\gamma\le1`$. Even with index length $`m+O(\log m)`$, exactness through $`\Theta_c(m/s)`$ and relative error at most $`1/m`$ through $k$, there are examples where a side of mass at least $`2^{-cm}`$ needs **linearly many** positions put aside just to restore singleton address support. It can also defeat the decoded singleton guarantee in [the range theorem](range.md). Every cluster still forces the full graph exponent at width at least $`\gamma n`$.

Here are the changes. Use $`h=\lfloor\gamma n/4\rfloor`$, $`0\lt\epsilon\lt\min(1/100,c/16)`$ fixed and $`u=\lfloor\epsilon m/s\rfloor`$. The construction of $P$ works unchanged with this $u$ and linear prefix, since $`n-h=\Omega(n)`$ and the dimension estimates only improve.

For the coarse labels take an exact array of strength $u$ on $h$ positions over $a$ symbols with size

```math
N_0=a^u\lceil 2^{10\epsilon m}/a^u\rceil .
```

Indeed use the central value of the same local limit theorem. The lattice condition follows from divisibility by $`a^u`$. The dimension and complementary basis bounds have logarithm at most $`(\epsilon+o(1))m`$. The required size has logarithm at most $`(8\epsilon+o(1))m`$, below $`\log N_0=(10\epsilon+o(1))m`$, and the normalized error tends to zero.

Use as the new label list $`\mathcal C`$ the concatenation of $`\lceil m^6a^k\rceil`$ independent uniform translates of this coarse array modulo $a$. Repeated labels are allowed, with separate indices. Each translate retains exact strength $u$. For each specified $k$-pattern the fractions within the translates are independent variables in $`[0,1]`$ of mean $`a^{-k}`$. Their sum has expectation at least $`m^6`$. The same bounded-variable estimate with relative error $`1/(4m)`$ gives failure probability at most $`2\exp(-m^4/48)`$ per test, sufficient for all $`\binom hk a^k`$ tests. Fix a passing list. Its logarithmic size is $`(10\epsilon+o(1))m`$ since $`k\log a=o(m)`$.

Use independent translates of $P$ for each **index** of this list, with the same formula for $Q$. Now $`Q=2^{(1/2-10\epsilon+o(1))m}`$, still sufficient for the capacity and union bound above. Exactness through $u$ is unchanged. In the longer projection calculation the expected count incurs relative error at most $`1/(4m)`$, since the prefix probabilities are nonnegative sums over tested coarse patterns and the suffix is uniform in expectation. Require another relative error of at most $`1/(4m)`$ from translation sampling. This still has failure probability $`2\exp(-\Omega(m^4/R))`$ per test, and the combined relative error is below $`1/m`$. Collision control and the index length remain as before.

A single indexed cluster has relative mass $`1/|\mathcal C|\ge 2^{-cm}`$. Each of its first $h$ positions uses only $`O(m/\log m)`$ letters. At any such position left after omissions, fixing those accessible cells to zero costs $`o(m)`$ table bits and prevents **every** row of this cluster from realizing a one there. The column set may be chosen after the omitted positions, as allowed in the simultaneous guarantee. This distinguishes exactness at the optimal order for a sparse set from exactness at the much larger ceiling $k$.
