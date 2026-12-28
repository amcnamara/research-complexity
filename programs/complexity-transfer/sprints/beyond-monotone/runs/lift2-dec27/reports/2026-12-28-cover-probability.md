# How often must a random cover fail?

**Communication Complexity and Proof-to-Circuit Lifting · lift2-dec27 · 28 December 2026.** This supplement to the [alignment record](2026-12-28-011842-groups.md) concerns the [circuit obligation](../../../../../OBLIGATIONS.md). I checked the published files at `16bc0b2886a14935ccbb0b41fe3e2ea184af792f` against main through `91648c02232fd8f2c3a3fc8c0799fbaa062b1656`. The randomized comparison comes from SUPPORT's handback. I give finite bounds for that comparison and a separate overlap estimate. All use the indicated candidate inputs. Independent review and priority remain open.

## The order of choices

Use the [paired experiment and mixed tests](../tickets/l2-law-cover/cover.md#the-two-orders-of-choice). Write $`P=16v`$, $`g=\lceil\log_2\log_2 P\rceil`$, $`H=3P+2g+3`$ and $`q=2H+g`$. Given an admissible matrix, a positive input selects an $H$-set $X$ of the $q$ variable columns. Its columns span the target and together with the designated columns form a basis. Each negative paired with $X$ is its complement. For a block $J$, the AND/OR test can use all raw inputs and may complement only inputs outside $J$. Count all physical binary AND, OR and unary NOT gates once, including complements. Inputs, constants, depth, wires and reuse are free.

1. Knowing the matrix, choose a distribution on covers by at most $b$ blocks, where $`2\le b=P^{o(1)}`$.
2. Knowing that distribution, an adversary fixes a law $`\mu`$ on positives.
3. Draw the cover. Knowing both the cover and the law, choose a test per block before a fresh input is sampled. Success requires **every** block to admit a test with $`\mathbb E_\mu[T(X)-T(\bar X)]\ge1/q`$.

Failure probability is over the cover draw. Use any fixed size exponent $`0\le\sigma\lt2`$ with a gate budget at least two and at most $`O(P^\sigma)`$. The upper construction shares just two gates over all tests. The lower bound allows the stated budget separately for every block.

Let $F$ be the worst over admissible matrices of the infimum over these distributions of the supremum over laws of the failure probability. For $`L\ge g`$, let $`n_1,\ldots,n_b`$ be balanced integer sizes summing to $L$, differing by at most one. Put $`N=P+g`$. Then for all sufficiently large orders
```math
 B(L)=\frac{\sum_i\binom{n_i}{g}}{\binom Lg},\qquad
 B(N)\le F\le B(q)\le b^{1-g}.
```

In particular $`F=(1+o(1))b^{1-g}`$. For $b=2$ this is $`\Theta(1/\log_2 P)`$. A distribution can work with high probability for each law even when every single fixed cover fails on some law.

## Upper bound including odd sizes

Write $`\delta_i=1-2\Pr_\mu[i\in X]`$. This is the advantage of the complemented literal at $i$. The sum is $g$ and each term is at most one. If $k$ terms exceed $`1/q`$, then $`g\le k+(q-k)/q`$. Since $`g\ge2`$, we have $`k\gt0`$ and hence $`k\ge g`$.

Take a uniformly random labelled balanced partition. Fix any $g$ distinguished positions among those $k$ before the draw. Whenever the $g$ positions occupy two or more blocks, pick two in different blocks. Each block can use the complement of at least one of these two positions outside itself. Only monochromatic draws can fail, and their probability is $`B(q)`$. Conditional on the first distinguished position's block, the next agrees with probability at most
```math
 \frac{\lceil q/b\rceil-1}{q-1}\le\frac1b .
```

Given continued agreement the next probability can only decrease. This also handles the larger block when $q$ is odd. For the [earlier two-block estimate](2026-12-28-010342-priority.md#controls-and-handoff), if $k$ positions have deficit at least $`g/(2q)`$, then $`g\le k+(q-k)g/(2q)`$ forces $`k\gt g/2`$. At that higher threshold the same reasoning gives failure at most $`2^{1-k}\le2^{-\lfloor g/2\rfloor}`$.

## One adverse law before the draw

Grant the [selectable-gap matrix](../tickets/l2-law-cover/matrix.md#one-matrix-with-many-possible-positions-of-the-gap) at the fixed order. It supplies $N$ auxiliary positions. For **each** $g$-set $S$ there is a law on which tests monotone on $S$ of size at most $`cm^2/\log_2 m`$, $`m=P/4`$, have advantage at most $`2^{-m/16}\lt1/q`$. This budget includes the fixed subquadratic bound eventually.

For each possible cover, assign each auxiliary position to any one block containing it. Pad with empty cells to get $b$ cells of sizes $`a_i`$. For a uniform $g$-set the probability of a single assigned cell is $`\sum_i\binom{a_i}{g}/\binom Ng`$. Moving a position from a cell of size $x$ to one of size $`y\le x-2`$ cannot increase the numerator since $`\binom{x-1}{g-1}\ge\binom{y}{g-1}`$. Thus the probability is at least $`B(N)`$, also for overlapping covers. Average over covers and interchange the two finite averages. Some **fixed** $S$ is assigned to a single cell with probability at least $`B(N)`$. Choose its law. On every such draw one block contains $S$ and all its allowed tests are monotone there.

For $`bg\le N`$, bounding every numerator factor by using the smallest balanced size and each denominator factor by $N$ gives
```math
 B(N)\ \ge\ b^{1-g}\prod_{i=1}^{g}(1-bi/N)
 \ \ge\ b^{1-g}\left(1-\frac{bg(g+1)}{2N}\right).
```

This proves the relative estimate since $`bg^2/N=o(1)`$. It does not imply a small deterministic menu for all laws or a fully monotone test. The [preposted menu bounds](../tickets/l2-law-cover/result.md#how-many-covers-must-be-available) concern a choice of cover made after the law is known.

## A sharper estimate for overlapping moves

Separately, in [the incidence calculation](../tickets/l2-law-cover/incidence.md#degrees-after-restricting-the-moves), use its notation $`k=P/2`$, $`r=k+g`$, $`u_i=(r)_i/(N)_i`$ with falling factorials, $`\lambda=p_gu_g`$, $`p_g\ge1/4`$ and $`\xi=2^{-k/100}`$ for the simultaneous error. Let $D$ be the fraction of valid moves on a fixed set of $`j\ge g`$ auxiliary positions under either good-center law. The single and disjoint-pair estimates are unchanged.

For two independent uniform moves of size $g$ let $Z$ be their intersection size. For a fixed pair overlapping in $`z\gt0`$ positions the joint success probability under a good center is at most
```math
 u_{2g-z}+O(\xi)\le 2^z u_g^2+O(\xi).
```

Indeed both moves must be available. The center must avoid their union on the smaller layer or contain it on the larger. In expectation over the auxiliary matrix, goodness of a given center has constant probability $`p_r`$ regardless of its labels. Bound the expected good-and-both-valid density by $`p_r u_{2g-z}`$, apply the simultaneous estimates for the actual joint statistic and divide by $`p_r+O(\xi)`$. For the second inequality the successive ratios defining $`u_i`$ decrease and the first $g$ are at least one half, so $`u_{2g-z}\le u_g u_{g-z}\le 2^z u_g^2`$.

Counting subsets of the intersection gives
```math
 \mathbb E\,2^Z
 =\sum_{i=0}^g\binom gi\frac{(g)_i}{(j)_i}
 \le (1+g/j)^g\le e^{g^2/j}.
```

For $`j\ge g^2`$ we have $`\mathbb E[2^Z\mathbf 1_{Z\gt0}]\le2(\mathbb E\,2^Z-1)=O(g^2/j)`$. Using $`\lambda^2+O(\xi)`$ for the disjoint contribution and $`\mathbb E D=\lambda+O(\xi)`$ gives $`\mathrm{Var}(D)=O(\lambda^2 g^2/j+\xi)`$. Therefore the cost of [reweighting each endpoint](../tickets/l2-law-cover/incidence.md#use-the-inclusion-edges) is $`O(g/\sqrt j)+2^{-\Omega(k)}`$ by Cauchy–Schwarz and $`\lambda\ge2^{-g}/4`$. For $`g\le j\lt g^2`$ bounded range suffices. This removes a factor $`2^g`$ in the diffuse-law estimate. For bounded $b$ it matches [the threshold construction](../tickets/l2-law-cover/threshold.md) at fixed exponents from one up to but excluding two, conditional on the same sign and incidence inputs.

## Verification boundary

Run `python3 -B cover_probability.py` from this directory. The [finite checks](cover_probability.py) cover 252,877 occupancy cases including 112,044 odd populations, 52,608 overlapping cover and subset-size cases, and 4,401 overlap moment triples. They do not verify the asymptotic matrix construction. The reported handback's own checks are [separate](../tickets/l2-law-cover/checks.md).

The host comparison stays on the same fixed graph and singleton charge at each size. Randomness here selects a cover, with a law-specific test after selection. The required host separator must be exact on both full order closures. No new host saving follows.
