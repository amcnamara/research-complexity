# A test for the actual joint labels

Use the [exact model](upper.md), $\sigma=3/4$, $\alpha=4/3$, $M=2^{\lceil k\log_2\alpha\rceil}$ and $h=\alpha k$. A side is a subset of the indices on one axis. Write $E_{ji}$ for the side at label $j$, axis $i$. These tests apply to **arbitrary** products of sides covering all words. In particular they apply after enlarging each supplier cell to its box. They impose no rank, linearity or sampling assumption on a decoder.

**Conclusion.** To achieve $w=k+c$ for fixed $c$, a positive fraction of the axes must have growing real incidence rank, even after each axis separately removes exponentially many exceptional labels at a sufficiently small rate. On each such axis every four indices must lie together in a remaining side. This excludes arbitrary selections of joint labels from fixed bounded lists of side patterns. It also excludes the strategy of omitting one of four nonempty groups in each axis and making only a few exceptions. The [construction](upper.md) instead has $O(\ln k)$ different index membership patterns per axis and achieves $c=O(\ln k)$.

## The integer slice that creates pressure

The [near-budget argument](../sb-array/triangles.md#lower-bound-over-all-partitions) implies that in dimension $n\ge4$, at most $n+2$ boxes of relative width $1-u$ are impossible if $u\gt 2/(2n+1)$. The alphabets can be arbitrary finite probability spaces. Here is the needed proof. Pad to $n+2$ labels. For each coordinate, each index omits the labels not using it. Every label is omitted with probability at least $u$. In the weighted case split atoms if necessary to reduce each omission probability to exactly $u$, removing labels from omission sets only. This preserves coverage.

No single index can omit three labels because one can then omit the remaining labels one per other coordinate. For each coordinate, make the pairs it can omit into a weighted simple graph using the mass of each pair. Weighted degrees are at most $u$ and total weight is at least $(n+2)u-1\gt3u/2$. Thus each graph has two disjoint edges, since pairwise intersecting edges are in a star or a triangle. Two disjoint edges **of different coordinates** also suffice to defeat coverage by assigning the remaining $n-2$ labels to the unused axes. If there were no such edges, fix two disjoint edges of the first graph. Every other graph could only use the four crossing pairs between those edges. Each would contain one of the two perfect matchings of this four-cycle. Two other graphs must choose the same matching, allowing disjoint edges from different coordinates after all.

In particular a cover with relative width strictly below $7/9$ requires **at least seven labels on four axes**. At width $\sigma$ this is sharp. Use two disjoint triangles on six labels and one singleton. In each coordinate use eight equally likely indices, one omitting each of the six pairs of the triangles and two omitting the singleton. Each label is omitted twice. Omitting all labels requires at least five coordinates.

## Independent weights, actual products

Reserve a set of $d$ axes. Suppose that at least $T$ boxes must survive after any fixing of the other axes $I$. On each $i\in I$ choose any probability distribution $\pi_i$ on indices. Then

```math
T\le\sum_j\prod_{i\in I}\pi_i(E_{ji}). \qquad (1)
```

This is the expectation of the number of surviving labels under independent indices. In particular it counts only the selected products. [Prices.lean](Prices.lean) proves (1) for rational weights, including the separate allowance for a set of exceptional labels below. We use rational weights for the linear programs. The same finite-sum proof applies to real weights, or approximate any such weights by rational ones. Compare [Karchmer, Kushilevitz and Nisan, Theorem 2.6, citing Lovász](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=5) for the underlying fractional product rule. Here the reserved axes retain an integer requirement.

At $w=k$ the uniform measures with $d=4$ give $7\le M\sigma^{k-4}\lt2\alpha^4\lt7$, a contradiction for every multiple of three $k\ge6$. Hence $K\ge k+1$ independently of the report. In particular **even an absolute-density cover on the four-symbol alphabet by sides omitting a symbol would not directly suffice**. For four nonempty groups, give each group mass one quarter on all axes including the reserved four. This gives the same contradiction for any selection of products that omit at least one group per side.

## Quantitative robustness under deletions

Let $1\le c\lt k/27$, so $(k+c)/h\lt7/9$. Set

```math
\beta=\ln(7\sigma^4/2)=\ln(567/512),\quad
\theta=\frac{\beta}{4c},\quad
F=7(1-e^{-\beta/2})\exp\left(\frac{\beta(k-4)}{18c}\right).
```

In each axis delete any list of at most $\lfloor F/(2k)\rfloor$ labels **for the following test only**, independently across axes. Call an axis marked if no probability distribution on its indices gives mass at most $\sigma$ to every remaining side.

**Claim.** More than $\theta k$ axes must be marked. Suppose at most that many are marked. Use $d=4,T=7$ in (1). On marked axes in $I$ use the uniform measure. On other axes in $I$ mix a successful test measure with weight $1-\theta$ and the uniform measure with weight $\theta$. A label outside the union of all deletion lists has product at most

```math
\sigma^{k-4}\exp\left(\theta c+\theta k\cdot c/k\right)
=\sigma^{k-4}e^{\beta/2}.
```

Indeed the factor relative to $\sigma$ is at most $1+c/k$ on a marked axis and $1+\theta c/k$ elsewhere. All these labels together contribute less than $7e^{-\beta/2}$. Every label, even an exceptional one, has mass per tested axis at most $1-2\theta/9$ by the uniform portion. Thus (1) needs at least $F$ exceptional labels, whereas the union has size at most $F/2$. This proves the claim. In particular if $c$ stays bounded, then the deletion allowance grows exponentially in $k$.

## How many different sides and membership patterns?

On a marked axis let $A$ have one row per remaining side and one column per index, with entries zero or one for membership. Every four indices occur together in some remaining side, since otherwise the uniform measure on the four succeeds. The claim holds with repetitions as well, so all columns are covered. Put $s=\mathrm{rank}_{\mathbb R} A$. Then

```math
\frac h{k+c}\le \tau=\max\left\{\sum_x z_x:Az\le\mathbf1,\ z\ge0\right\}\lt\frac43 .
```

The lower bound uses constant weights $1/(k+c)$. A value at least $4/3$ would give a successful distribution upon normalization. The feasible polytope is bounded since every index is covered. At an optimal vertex with $a$ positive weights, tight side constraints have rank $a$ on those columns, else a small two-sided perturbation contradicts extremality. A nonsingular square submatrix of size $a\le s$ therefore gives all the positive weights by solving with right-hand side one. The common denominator divides the absolute determinant, at most $a^{a/2}\le s^{s/2}$ by Hadamard's bound. Compare the basic solution argument in [Hansen et al., proof of Proposition 1](https://arxiv.org/pdf/1206.1751#page=7).

Consequently

```math
\frac{1}{3s^{s/2}}\le\frac43-\tau\le\frac{4c}{3(k+c)},
\qquad s^{s/2}\ge\frac{k+c}{4c}. \qquad (2)
```

For $c=O(\ln k)$, at least order $k/c$ axes must have rank at least order $\ln k/\ln\ln k$, even in the surviving matrices. Both the number of distinct sides and the number of distinct column patterns are at least the rank. The [switch construction](upper.md#1-omitted-sets) uses at most $4d+4R=O(\ln k)$ column patterns in its own level notation. The lower bound concerns incidence over the reals and says nothing about linearity of the reader.

## A necessary density condition for unrestricted geometry

For each $d$ define $T_d$ as the smallest number of arbitrary products covering some product of $d$ finite probability spaces, each side of probability at most $\sigma$. The distributions and supports may be chosen afresh. Equivalently this is the corresponding continuous cube problem with measurable projections. For one direction split intervals by the point masses. For the other direction group each axis by membership in the finitely many projections and retain the types of positive measure. Write $D_d=\sigma^d T_d$. By slicing $D_d$ is nondecreasing. It is bounded above by $1+d\ln 3$ by the [finite translate bound](https://arxiv.org/pdf/0910.3815#page=5) on the four-symbol product. Unrestricted sides could be better than translates.

Suppose a cover in the ticket has width $k+c$ and $4\le d\le k$. If

```math
4c\, T_d^{T_d/2}\lt k+c, \qquad (3)
```

every slice on $d$ free axes has at least $T_d$ labels. Indeed if fewer survived, apply the argument for (2) to each free axis using just the surviving labels. Its incidence rank is below $T_d$, so the probability test must succeed there. Take these distributions simultaneously. Restricting to their positive supports preserves coverage and would contradict the definition of $T_d$. Therefore (1) with uniform weights gives

```math
D_d\le M\sigma^k(1+c/k)^{k-d}\le M\sigma^k e^c . \qquad (4)
```

In particular if $c=O(\ln k)$, then (3) holds eventually even for $d=\lfloor(1-\varepsilon)\ln\ln k/\ln(4/3)\rfloor$ for any fixed $0\lt\varepsilon\lt1$. Indeed $T_d\ln T_d=O((\ln k)^{1-\varepsilon}(\ln\ln k)^2)=o(\ln k)$. Use $c=K-k$ here by [the upper bound](upper.md). Thus divergence of $D_d$ would force $K-k$ to tend to infinity, entirely before charging any decoder.

Conversely, if $Q\le k+C$ eventually, then $\sup_d D_d\le e^C$. For each fixed $d$, use (4) along multiples of three for which $M\sigma^k$ tends to one. Such a subsequence exists by density of the multiples of the irrational $3\log_2(4/3)$ modulo one, approaching one from below. Irrationality follows from unique factorization. This necessary condition is on unrestricted geometry. A bound on $D_d$ alone still lacks a construction that fits the actual label ceiling, the finite number of symbols and the common reader at once.

## Exact controls

The first three multiples of three have $K=Q$.

| $k$ | $h$ | $M$ | $K=Q$ | Lower test on the preceding width |
|---|---|---|---|---|
| 3 | 4 | 4 | 3 | Four boxes of width two have insufficient volume. |
| 6 | 8 | 8 | 7 | Four axes at width six require seven labels. Slicing up gives ten, then fourteen. |
| 9 | 12 | 16 | 11 | Six axes at width ten require nine labels by the pair argument with $u=1/6\gt2/13$. Slicing up gives eleven, fourteen, then seventeen. |

Each slicing step on the same alphabet takes a lower bound $m$ in dimension $n$ to $\lceil hm/w\rceil$ in dimension $n+1$, by counting incidences with the fixed coordinate. In all three cases use $h$ labels, each omitting its own symbol in every coordinate. A word uses at most $k\lt h$ distinct symbols, so some label survives. The even-parity words form one array of size $2^{h-1}$ realizing every pattern off any one symbol. Thus these extra bits over $k$ already arise in width.

At $k=3$, independently drawing the omitted symbol of every label in every axis succeeds on exactly $24^3$ of $4^{12}$ outcomes. A repeat on any axis lets an index kill two labels and the other two coordinates can kill the rest. With permutations in all three axes at least one label always survives. This also shows why even a small success probability in [the sampling test](batches.md) is different from an impossibility.

[small.py](small.py) checks the three lower counts, all attainable unions of omissions and all even-word projections, the 4096 words of the seven-label four-axis control and the sampling count. [Prices.lean](Prices.lean) covers the weighting and exceptional set calculations only. The rank, deletion rate and density conclusions are hand deductions.
