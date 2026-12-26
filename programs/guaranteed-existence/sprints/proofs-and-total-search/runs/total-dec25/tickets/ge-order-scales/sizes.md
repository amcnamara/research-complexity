# How close can the block sizes be?

The [dyadic obstruction](grid.md) at `53ee0778b1a4f6207398cc5051d38d0e8f789271` extends to a family with every integer size available. Opposite signs within one row budget need some separation. No separation across different budgets is required.

## Claim

Use $`L=\log_2 n`$. For $`k\ge\lceil(\log_2 L)^2\rceil`$ allow each integer

```math
(2k+1)2^k\le m\le n/L^{10}.
```

Choose one block law per $(k,m)$ as in [the response lemma](response.md), with $`b_k=\lfloor m/2^k\rfloor`$, $`b_t=2^{k-t}b_k`$. Use the exact cutoff, delete sources and place as before. These laws exist by the [gap construction](../ge-order-peak/gaps.md) with the indicated widths. The initial degree $m$ is at least $`b_0`$. The split argument only uses $`b_{t-1}=2b_t`$ and the first-rank bound at the preceding level. The normalized coefficient calculation is unchanged.

Let $`c_{k,m}`$ be arbitrary real mixing coefficients with the following restriction, for an absolute constant $A$ sufficiently large.

```math
c_{k,m}c_{k,m'}\lt0\quad\Longrightarrow\quad
|\ln m-\ln m'|\ge A/\sqrt k.
\qquad (12)
```

Then the maximum absolute mass of an actual triangle refinement under their signed combination is at least

```math
2^{-L^2/4-O(L\log L)}\sum_{k,m}|c_{k,m}|.
\qquad (13)
```

Thus each budget can use every allowed size with a common sign, varying the sign freely between budgets. Within one budget one may also use arbitrarily tight groups of sizes, with opposite signs across groups satisfying (12). In particular for any fixed geometric spacing greater than one there is eventually no sign restriction on those spaced sizes.

## Shape of a single response

Recall $`B(x)=(1-e^{-x})/x-e^{-x/2}`$ from the [grid proof](grid.md). It is positive for $x\gt0$ by its Poisson series and tends to zero at both ends. It has a unique maximizer $`x_0\gt0`$ with $`B''(x_0)\lt0`$. Indeed for $`G(x)=x^2 B'(x)`$,

```math
G(x)=(1+x)e^{-x}+\tfrac12 x^2 e^{-x/2}-1,\qquad
G'(x)=x e^{-x/2}\left(1-x/4-e^{-x/2}\right).
```

The expression in parentheses starts at zero with positive derivative and is strictly concave, eventually negative. So $G$ first increases from zero and then decreases to $-1$, giving the claim. Write $`\beta_0=B(x_0)`$. By Taylor expansion around zero in the logarithmic displacement $z$ and strict maximality away from zero, there are positive absolute constants $c,C$ such that

```math
\frac{B(x_0 e^z)}{\beta_0}\le e^{-c\min(z^2,1)},\qquad
\frac{B(x_0 e^z)}{\beta_0}\ge e^{-C z^2}\quad(|z|\le1)
```

where the upper estimate holds for all real $z$. The lower estimate follows by continuity of the quotient of the negative logarithm by $`z^2`$ after removing its singularity.

For each test budget $u$ with nonempty size range, take a mesh on its allowed log interval $`[\ln((2u+1)2^u),\ln(n/L^{10})]`$. Include both endpoints, taking equally spaced segments whose number is the ceiling of the length times $\sqrt u$. Use a singleton for length zero. Every point is within $1/\sqrt u$ of a mesh point. Each interval of that length meets at most four mesh points. Each budget uses $O(L\sqrt u)$ points. At point $s$ take a triangle and $u$ disjoint partial stars of $`\lfloor x_0 n e^{-s}\rfloor`$ leaves each.

For the measure at $(k,m)$ set

```math
a_{k,m}=\frac{(m)_{k+3}}{8(n)_{k+3}}\beta_0^k,
\qquad v_{k,m}=a_{k,m}c_{k,m}.
```

Entries of the response matrix below are pre-deletion evaluations divided by $`a_{k,m}`$. They vanish for $u\lt k$. For $u\ge k$, replace $x$ in the grid calculation by $`x_0 m e^{-s}`$ and let $z=\ln m-s$. The three estimates needed here are

* entries in the $u,k$ block have magnitude at most $3\binom uk$,
* in the $k,k$ block each entry has magnitude at most $`2e^{-c'k\min(z^2,1)}`$ for an absolute $c'\gt0$,
* in that same block with $`|z|\le1`$ the entry is nonnegative for all sufficiently large $n$, and for $`|z|\le1/\sqrt k`$ it is at least a fixed $`c_0\gt0`$.

Here is why the estimates are uniform. The conditional mean of the total number of hits is bounded by $`k x_0 m/((2u+1)2^u)\le x_0 b_k`$. The tail in (10) is still $`\exp(-\Omega(k^2\log k))`$. For any fixed upper bound on $x$, the relative Poisson calculation with the same truncation $`k^2`$ applies, since the group size is at least a constant times $`L^{10}`$. In the $k,k$ block the signed entry is then $`(1+o(1))(B(x)/\beta_0)^k`$ up to the indicated tail divided by $`\beta_0^k`$. On $`|z|\le1`$ the main term is bounded below by $`e^{-Ck}`$ before the relative error. For $x$ beyond a large constant exceeding $`e x_0`$ and $`4/\beta_0`$, integration of the sampling inequality in the grid proof gives a normalized bound at most $`2^{-k}`$ for large $n$. Using (9) and decreasing $c'$ if necessary proves all three assertions.

## Recovering signed mass within a budget

Fix a budget $k$ with nonempty coefficient support. Give each mesh point the sign of the nearest occupied log size at this budget, breaking ties arbitrarily. For one particular occupied size $m$, a point of opposite sign has $`|z|\ge A/(2\sqrt k)`$ by (12) and the triangle inequality. One nearest point is within $1/\sqrt k$ and therefore has the correct sign for $A\gt2$. It contributes at least $`c_0`$ after multiplying the point sign and the coefficient sign into the normalized response.

All other points at $`|z|\le1`$ with the correct sign have nonnegative contributions. The total possible loss at opposite signs in this range is at most

```math
16\sum_{h\ge\lfloor A/2\rfloor} e^{-c'h^2}
```

by grouping distances in units of $1/\sqrt k$ and using the local mesh count on each side. Choose $A$ to make this below $`c_0/4`$. All points farther than one contribute at most $`O(L\sqrt k)e^{-c'k}=o(1)`$ in absolute sum. Thus the signed sum over the test points, with this choice of point signs, receives at least $`c_0 |v_{k,m}|/2`$ from each occupied size. The test columns themselves did not depend on the coefficients.

Let $`V_k=\sum_m |v_{k,m}|`$, and $Z$ be the largest absolute pre-deletion response of the mixture on the list. Summing at budget $u$ and bounding the smaller budgets gives, for some absolute $`C_1`$,

```math
V_u\le C_1 L^2\left(Z+\sum_{k\lt u}\binom uk V_k\right).
```

The inequality is automatic if $`V_u=0`$. Divide by $u!$ and iterate as in the grid proof, this time with geometric factor $`1+C_1 L^2`$. Hence $`\sum_k V_k\le 2^{O(L\log L)}Z`$. The lower bound on $`a_{k,m}`$ is still $`2^{-L^2/4-O(L)}`$ by $`m\ge2^k`$. Replacing $Z$ by the actual maximum adds at most $`2^{-m_{\min}/2}\sum |c_{k,m}|`$ on the right before multiplying by the inverse cost, by the same source-intersection estimate. Here $`m_{\min}`$ is the least allowed size and exceeds every fixed power of $L$. Absorb this error to get (13). The proof controls signed mass within each permitted sign pattern, without requiring one independent test per integer size.

## Arbitrary relabelings and the boundary of the test

Allow arbitrary signed weights on labeled placements and ordered tails of a fixed block law per pair. Set $`c_{k,m}`$ to the aggregate weight at each pair and impose (12) on those aggregates. Averaging over all label permutations gives exactly the uniform mixture just treated. Each tested column on this average is a mean of relabeled columns on the original functional. The maximum on the entire column family cannot increase in this operation. This proves (13) for the aggregates, even with nonuniform placements. It does not bound the absolute sum of the individual label weights.

The separation condition has a concrete role in the proof. At a common budget two opposite coefficients on sizes with log distance $o(1/\sqrt k)$ defeat the nearest-sign margin argument. For example take successive integers near the matched size and normalize their two weights to give opposite unit values of $v$. At a point within $o(1/\sqrt k)$ of both, the two normalized diagonal responses each tend to one, so their signed difference tends to zero. This does not show small mass on all refinements. It identifies the first missing estimate in extending the proof to unrestricted signs at every integer size.
