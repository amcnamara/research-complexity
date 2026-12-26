# Pair conflicts, almost complete choices and parity

## A full-cube test

Fix an integer $`e\ge2`$. For every sufficiently large $m$ use $`n=2m`$ independent bits grouped into pairs. The first pair has ports $L,R$. Name the two ports in each later pair zero and one. These are distinct Boolean inputs. A collision means both ports of some pair are present. Write $C$ for the collision predicate, $w$ for the number of occupied pairs and $E$ for the positive even-parity computation specified below. Use the guard

```math
G=C\ \lor\ \big(L\land [w\ge m-e+1]\big)
    \ \lor\ \big([w=m]\land E\big). \qquad (9)
```

There is no input promise. On a complete word with no collision, $E$ requires even parity on the choices in the last $`m-1`$ groups. Starting with even true and odd false, on a new pair with ports $`u,v`$ use the two positive updates $`(u\land\mathrm{even})\lor(v\land\mathrm{odd})`$ and $`(u\land\mathrm{odd})\lor(v\land\mathrm{even})`$. Their behavior with a collision is immaterial.

The collision test costs $`2m-1`$ binary gates. Use $m$ ORs for occupancy. For each prefix and $`0\le j\lt e`$ store the test of at most $j$ holes. Update by OR of the previous test at $`j-1`$ and the previous test at $j$ conjoined with occupancy, with the negative index false and the empty prefix passing all nonnegative indices. This uses at most $`2em`$ gates including the full test. Adding $`6(m-1)`$ parity gates and four combining gates gives $`g\le (2e+9)m-3`$. All $n$ bits matter already at a two-port collision.

### What direct enumeration costs

The minimal ones are the $m$ pairs, collision-free words of weight $`m-e+1`$ with $L$, and complete even choices with $R$. The first type is minimal because isolated singletons fail. In the second and third types removing any position loses the only successful test. Every high word contains one of these types. The maximal zeros are the collision-free words of weight $`m-e`$ with $L$, complete odd choices with $R$, and all even choices on the last $`m-1`$ pairs with neither first port. To see exhaustion, any partial choice with $R$ and a missing later pair extends to odd parity. With neither first port any hole in a later group can be filled without turning on the guard. Thus

```math
\begin{aligned}
u(G)&=m+\binom{m-1}{e-1}2^{m-e}+2^{m-2},\\[0pt]
z(G)&=\binom{m-1}e2^{m-e-1}+2^{m-1}.
\end{aligned} \qquad (10)
```

Both direct lists are exponential. Those are costs of boundary enumeration. The identities do not force an unrestricted circuit to realize these lists.

## Price over all increasing representatives

For (9), with $`S_j=S_j(2m)`$, the two minima in [the transfer](transfer.md) are

```math
P(G)=(m+1)S_e,\qquad R(G)=m+S_e. \qquad (11)
```

First take $H=C$. The discrepancies are all high for $G$ and collision-free, of weights $`m-e+1`$ through $m$. A chain with $L$ attains all $e$ weights. Thus $`p=0,q=e`$. The $m$ pair masks cover $`T_e(G)`$. Indeed after $e$ deletions from any collision-free word its weight is at most $`m-e`$, hence low. This gives both upper bounds.

Now let $H$ be **any** increasing guard at disagreement height $t$. If a low word extends by $t$ additions to another low word, $H$ must reject it. Otherwise all $`t+1`$ words of this chain would disagree. Dually $H$ must accept every high word still high after some $t$ deletions. Use these forced decisions for $`0\le t\le e+1`$, where $`k=m-e-t\ge t+2`$ for large $m$.

1. All collision-free words of weight at most $k$ are forced low, by adding in unused groups. Every collision word of weight at least $`t+2`$ is forced high by keeping a pair. Thus maximal zeros of $H$ extending weight $k$ words are collision-free. Fix any $k$ groups and vary all their orientations. They require distinct maximal zeros, so $`z(H)\ge2^k`$.
2. For each pair take the word containing it and single ports in $t$ other groups. It is forced high. A minimal one of $H$ inside it must include both ports of that pair. Otherwise it would be collision-free of weight at most $`t+1`$, hence forced low. These $m$ words therefore require $m$ distinct minimal ones.
3. For $`t\lt e`$ all complete orientations with $L$ are forced high, since we can delete $t$ other ports. Each minimal one serving these orientations has size at least $`k+1`$, fixing at least $k$ choices outside the first group. Covering all $`2^{m-1}`$ such orientations needs $`u(H)\ge2^k`$.

Consequently smaller heights incur exponential cost on either side. At heights $e$ and $`e+1`$ both boundaries have at least $m$ entries. At $`t\ge e+2`$ already $`S_t\ge S_{e+2}\gt(m+1)S_e`$ for large $m$, since $e$ is fixed. This proves the assertion for $P$. Any list of $v$ terms in the test defining $R$ gives a representative at height at most its deletion budget with the corresponding boundary at most $v$, after dualizing back if needed. The same estimates prove the assertion for $R$. This minimizes the two specified certificates, without requiring their optimality as circuit constructions.

For every compatible source of total size $s$ on these same bits, [equations (6) and (7)](transfer.md#one-recursion-for-all-masks) use only pair insertions and deletions of at most $e$ bits. There are at most $`m+S_e`$ branch sites including the identity. The binary gate cost is at most

```math
s\big(S_e+S_{e-1}+m+1\big)=O_e(s n^e). \qquad (12)
```

The degree is $`a+e`$ at size $`s\le n^a`$. For $`e=2`$ this is quadratic overhead with both boundary lists exponential. The [mixed-site comparison](mixed.md) explains why a second deletion can make a qualitative difference.

## Equality in the certificate comparison

The quadratic inequality in (8) can be exact. Take $`n=3m`$ bits in $m$ groups of three. Let $C$ again indicate two ports on in the same group. Use $`G=C\lor[w=m]`$. The $`3m=n`$ possible pairs give the minimal ones of $C$. The only change is the antichain of $`3^m`$ complete single choices, so

```math
P(G)\le(n+1)^2,\qquad R(G)\le 2n+1.
```

For height zero the actual boundary sizes are $`n+3^m`$ and $`m3^{m-1}`$. For height $`t=1,2`$ the forced tests above with $`k=m-1-t`$ give at least $`3^k`$ maximal zeros and $n$ minimal ones. In the second test retain a prescribed two-element subset of a group and use $t$ other groups for the extra singletons. This forces a distinct minimal one for each of the three pairs per group. For $`t\ge3`$ the binomial sum alone exceeds $`(n+1)^2`$ eventually. Hence $`P(G)=(n+1)^2`$. Inequality (8) forces $`R(G)=2n+1`$, with equality in $`P(G)\le(R(G)+1)^2/4`$.
