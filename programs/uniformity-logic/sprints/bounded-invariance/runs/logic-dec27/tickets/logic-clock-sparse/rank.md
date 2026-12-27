# A rank obstruction from ordered returns

CLOCK · [clock register](../../../../../../OBLIGATIONS.md) · a restriction on the unit case

**Result.** An infinite eligible length set without an infinite arithmetic progression at the unit coefficient requires large triangular submatrices on **two independent bit streams** for every sufficiently large block size. In particular, each normalized rank matrix below must have maximum row sum at least one. A strict failure at even one size implies a fixed exponential saving over the count of windows along any single accepting word if there is no progression. Both heads can stall, cross and change speed. The argument checks each proposed return on one tape.

Use the [model and first arrivals](bounds.md). Keep the orientation fixed just for the following relation. At the start a designated front head is about to read a fresh bit. A type $s$ specifies its name, the control and the current rear bit, giving $`S=4Q`$ types with $Q$ control states including stops. The relation ignores positions. It runs the two named heads on independent streams with the same control and no markers.

## A matrix for each pair of advance counts

For $`k\ge1`$ and $`\ell\ge0`$, let $`R_{\ell,k}^{s,t}`$ have rows indexed by $`x\in\{0,1\}^{\ell}`$, columns by $`y\in\{0,1\}^k`$. Its entry is one precisely under these conditions.

* Start with the control and names in $s$. Give the rear stream $xb$ with $b$ the rear bit in $t$. Check that its first bit agrees with $s$, also when $`\ell=0`$. Give the front stream $y$.
* Stop **at** the first arrival after $k$ front advances. Demand exactly $`\ell`$ rear advances, with final type $t$ in the same orientation. The front has not read its next position. The last rear bit $b$ was available for reads even if the rear arrived there before the front completed its moves.

Failure, too many rear advances or no such arrival gives zero. The matrix concerns the two independent streams only. Use rational rank and put

```math
B_k(s,t)=\sum_{\ell\ge0} 2^{-(k+\ell)/2}\,
\mathrm{rank}\,R_{\ell,k}^{s,t}.
```

Each summand is at most $`2^{-|k-\ell|/2}`$, uniformly summable. For every positive $k,j$,

```math
B_{k+j}\le B_k B_j
```

entrywise. Split at first arrival after $k$ front advances. For fixed total rear length, sum over its splittings and intermediate types. Each summand in the indicator matrix is a tensor product under the corresponding row and column concatenations. In particular the intermediate rear bit is supplied at the end of the first factor and checked at the beginning of the second. Even when a rear length vanishes this is exactly the same stream. Determinism and the first-arrival convention make the sum disjoint. Rank is subadditive and tensor ranks multiply. The weights multiply too.

## Why the order of visits forces a triangle

Assume no eligible progression for a fixed positive coefficient. On a raw accepting run, use arrivals indexed by $r$ when the leading position first becomes $`r+1`$. Ignore $`r\lt d`$ for actual peak $d$. The [replay lemma](bounds.md) already excludes repeated records. More strongly, **no positive-length path on fresh bits can return from any such record to itself**, even via positions with a greater peak. Use the prefix reaching the record, traverse that path arbitrarily often, then resume the original accepting suffix, with the marker only in the final continuation. The fixed new peak is eventually affordable. This argument uses the entire trailing interval and applies even to an original word failing the external test.

Use pairs of arrivals $r$ and $`r+k`$ with $`d\le r\le m-k`$. Write their gaps as $`g=d-h`$, $`g'=d-h'`$. Keep for now only $`0\le h,h'\le K`$, with

```math
K\lt k,\qquad k+K\lt d-K,\qquad 2k\lt d-K .
```

The rear cannot reach the old front within the pair. That would leave both heads at or ahead of the old front, giving final gap at most $k$, which is too small. This excludes a change of order. In the unchanged order the number of rear advances is

```math
\ell=k+g-g'=k+h'-h\le k+K\lt g .
```

The start interval is $xz$ and the end interval is $zy$, with $`|x|=\ell`$, $`|z|=g'-k`$ and $`|y|=k`$. The intervening path reads from only $x$, possibly the first bit of $z$, and the fresh $y$. Thus it gives a one in $`R_{\ell,k}^{s,t}`$ for its two types, using exactly that first bit of $z$ as $b$.

Fix $`h,h',s,t,z`$. Discard a group if $z$ has a positive period at most $k$. Two remaining occurrences in the group must be more than $k$ positions apart. Indeed $z$ is a suffix ending at $r$ in both start intervals, so closer occurrences would force that period. Order the pairs chronologically as $`(x_i,y_i)`$. For $`i\lt j`$, the entry on $`(x_j,y_i)`$ must be zero.

If it were one, start at the later record with interval $`x_j z`$. Supply the fresh bits $`y_i`$. The partial run is legitimate on one tape because the rear never leaves the old interval and the front has no old constraints. It ends at the earlier **end** record with interval $`z y_i`$. Follow the original path from there to the later start record. This gives a positive return and hence a progression. Any differing next unread front bits are free at first arrival. The reasoning permits an amplified peak on the new path.

Consequently the restricted matrix has diagonal ones and zeros strictly below. Its rows and columns are distinct and its rank is at least the number of pairs. Also every rectangle of ones covers at most one diagonal. A matching alone, without the order and the forbidden reverse paths, would give neither conclusion.

## Quantitative count

At most $`4Q2^{d-K}`$ pairs have a low endpoint. This sums the record counts for gaps below $`d-K`$ twice. For each choice of $`h,h',s,t`$, the discarded short-period groups have fewer than $`2^{k+1}`$ possible $z$ and at most $`2^{k+K}`$ choices of $x$ each. The start records cannot repeat. All other groups for this choice have at most $`2^{d-h'-k}`$ possible $z$. The triangle bound gives

```math
\begin{aligned}
m\ \le\ &d+k+4Q2^{d-K}+S^2(K+1)^2\,2^{2k+K+1}\\[0pt]
&+\sum_{h=0}^{K}\sum_{h'=0}^{K}\ \sum_{s,t}
2^{d-h'-k}\,\mathrm{rank}\,R_{k+h'-h,k}^{s,t}.
\end{aligned}
```

The display is understood with the double sum running over all pairs of deficits. It also holds if there are no paired arrivals. The last line is at most

```math
2^d\left(\sum_{h\ge0}2^{-h/2}\right)^2 S\,\lVert B_k\rVert_\infty ,
```

where the norm is maximum row sum. Indeed the exponent $`d-h'-k+(k+\ell)/2`$ equals $`d-(h+h')/2`$.

* For the unit cap choose $K$ fixed with $`4Q2^{-K}\le1/16`$. For each fixed $`k\gt K`$ take arbitrarily large peaks of eligible words. These exist if their lengths are unbounded without a progression. Then $`m\ge2^{d-1}-1`$. At least $`2^{d-2}`$ pairs remain after the losses for all sufficiently large such $d$. Some matrix with $`|\ell-k|\le K`$ contains a triangular submatrix of size at least $`2^k/(4S^2(K+1)^2)`$ by grouping those pairs, since each choice of deficits and types has at most $`2^{d-k}`$ possible middle strings. There is no loss of a factor $k$ for spacing.
* If $`\lVert B_b\rVert_\infty\lt1`$ for even one positive $b$, take $k$ the largest multiple of $b$ at most $`d/4`$ and $`K=\lfloor d/8\rfloor`$. For large $d$ the inequalities on $`K,k,d`$ hold. Submultiplicativity gives $`\lVert B_k\rVert_\infty\le\lVert B_b\rVert_\infty^{k/b}`$. All terms are then $`O_A(2^{(1-\epsilon)d})`$ for some $`\epsilon\gt0`$. This rules out an infinite eligible set without a progression at unit and even for fixed multipliers sufficiently close above it. For such a multiplier require $`\alpha(1-\epsilon)\lt1`$ and use $`d\le\alpha L(m)`$.

## What it excludes

For example, on ordinary bits suppose the only indefinitely continuing phases apart from loading the gap compare two-bit blocks synchronously for equality of their **parities**, with fixed alignment. Loading advances only one designated head. Let the first block of the comparison be selected at a header transition, with no return to loading. The end is checked on a marker. Wrong parity rejects. Here every binary block on either side has possible partners, even a perfect matching, so counting possible blocks on either side alone sees no loss.

First name the loading head as front. For $k$ front advances, group paths by how many steps were spent loading. In the comparing part every full aligned pair of blocks contributes rank at most two. There are two possible parity rows. A fixed number of partial blocks and boundary bits affects this by only a constant, including arrival on rejection at the last bit. An initial comparison state may be partway through a block. In a loading phase terminated by a fixed header test the loading bits contribute only a bounded number of rear rows, since the rear position stays fixed. The weighted contribution for $u$ loading steps and $`k-u`$ paired steps is at most a constant times

```math
2^{(k-u)/2}\,2^{-(2k-u)/2}=2^{-k/2}.
```

This applies, for example, to loading until the first front one, moving past it with the front alone and then beginning the comparison. For the opposite orientation, all $k$ front advances must be in comparison. The $u$ loading moves are then extra rear advances. For each $u$ the header test again factors off from the paired part up to fixed endpoint types. The weighted bound becomes $`O_A(2^{k/2}2^{-(2k+u)/2})`$, summable over $u$. Thus the matrix norm is $`O_A((k+1)2^{-k/2})`$. Full copying instead gives identity submatrices and is not excluded by this estimate. A large rank does not produce a long acyclic path.

[Bridge.lean](Bridge.lean) checks the reverse-connection implication for abstract finite paths, injectivity of rectangular labels on the diagonal, and integer linear independence by elimination, giving the rational version by clearing denominators. Run from `lean/` with `~/.elan/bin/lean -t0 -DwarningAsError=true` and the relative file path. Lean 4.19.0 printed only subsets of `propext` and `Quot.sound`. The machine interpretation, period count, tensor decomposition and asymptotic estimates are hand proofs.
