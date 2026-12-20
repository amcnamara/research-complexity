# How many affine sections do simultaneous inequalities need?

SYNTH · `j20-synth-slices` · 20 December 2026 · start `3ece6e0c8` · for MIX `j20-mix-interval` · method of [`bb925f909` (1)](j20-collective.md)

**The subexponential partition threshold is sharp.** On the sign cube $`\{-1,1\}^n`$ consider intersections of at most $k$ real affine inequalities. A section is the cube intersected with **any** affine subspace over the reals, allowing arbitrarily many equations and any coefficients. Let $`P(n,k)`$ be the largest over such intersections of the smallest number of sections partitioning the intersection. Let $`C(n,k)`$ allow overlapping exact covers instead. Each section must still be contained in the intersection. For $`k\ge4`$ and all sufficiently large $n$,

```math
 \log_2 C(n,k)\asymp\log_2 P(n,k)\asymp\min(n,k\log_2 n).
 \qquad (1)
```

Thus $`k=o(n)`$ alone is insufficient. The worst-case partition count is subexponential exactly when $`k=o(n/\log n)`$. The lower bound already holds for intersections of symmetric integer slabs. The affine change of coordinates to bits preserves sections.

## What the one-cut result gives

[Hansen and Podolskii, *Exact Threshold Circuits*, Theorem 7 and Proposition 1, pp. 2–5](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) give a polynomial-size disjoint affine expansion for a threshold on bits. In the first-crossing argument used by MIX and the supervisor, take an integer representation with $`O(n\log n)`$ bits per coefficient, using strict positivity for acceptance. At scale $t$ floor each coefficient divided by $2^t$, including the constant, obtaining the score $`F_t`$. At a sufficiently coarse scale the score is nonpositive. Since $`0\le F_t-2F_{t+1}\le n+1`$, an accepted word crosses to positive exactly once while refining. Both adjacent scores there have only $`O(n)`$ possible values. Specifying their values and scale gives the disjoint sections. This uses only the sign crossing, even when negative scores are not monotone.

Intersecting one cell per cut still gives a section, proving $`P(n,k)\le n^{O(k)}`$. Singletons also give $`P(n,k)\le 2^n`$. The question is whether joint selection can improve the order of the logarithm.

## A finite obstruction

Write $`\ell=\log_2 n\ge1024`$ and take an integer $`2\le m\le n/\ell`$. There exist $m$ integer rows $`B_j`$ with coefficients of absolute value at most $`\lfloor\sqrt n\rfloor`$ such that

```math
 T=\{x\in\{-1,1\}^n: |B_j x|\le2n\text{ for every }1\le j\le m\}
 \qquad (2)
```

has at least $`2^{n-m-1}`$ points and needs at least $`2^{m\ell/512}`$ sections even in an overlapping cover. Taking $`m=\min(\lfloor k/2\rfloor,\lfloor n/\ell\rfloor)`$ proves the lower bounds in (1).

### Count large sections by their spanning lists

Set $`h=\lfloor m\ell/256\rfloor`$ and $`s=n-h`$. Call a section large if it contains at least $2^s$ points. An affine space of dimension $t$ meets the sign cube in at most $2^t$ points. Project to $t$ coordinates giving an invertible minor on its direction space.

Choose an ordered list of $s$ affinely independent cube points of a large section. At every step at least $`2^{s-1}`$ choices remain because the affine span of the earlier points contains at most $`2^{s-1}`$ cube points. Extend each initial list to span the section and pad it by repetitions to length $`n+1`$. Each resulting list identifies its section uniquely, since the section equals the intersection of its own affine hull with the cube. Consequently the number of large sections is at most

```math
 2^{n(n+1)-s(s-1)}\le2^{2nh+2n}.
 \qquad (3)
```

Paying only for the possible points of an arbitrary spanning list would lose the dependence on $h$.

### Probability of containing one large section

Draw every entry independently uniformly from the integers in $`[-\lfloor\sqrt n\rfloor,\lfloor\sqrt n\rfloor]`$. Fix a large section $A$. It projects onto the entire sign cube on some set $D$ of $`d=\lceil n/16\rceil`$ coordinates. Indeed, by the [Sauer–Shelah bound](https://doi.org/10.1016/0097-3165(72)90019-2), failure gives

```math
 |A|\le \sum_{j\lt d}\binom nj
 \le 4^{n/16}(5/4)^n\lt 2^{n/2}\lt 2^s .
```

For the middle inequality insert weights $`4^{-j}`$. For completeness, the number of coordinate sets on which a family projects onto the whole cube is at least its size. Induct on the dimension, taking the two fibers at the last coordinate. Sets projected onto by their union count without that coordinate, those projected onto by their intersection count with it, and the two family sizes add to the original size. The empty and zero-dimensional cases are immediate.

Fix one row outside $D$. Suppose coefficient vectors $a,b$ on $D$ each complete this same outside row to a slab containing $A$. There is an $`x\in A`$ with $`x_i`$ the sign of $`a_i-b_i`$ on $D$ using either sign on ties. Subtract the two inequalities on this **same** word. All outside terms cancel regardless of how the remaining coordinates of $x$ depend on the selected signs. Hence

```math
 \|a-b\|_1=\sum_{i\in D}(a_i-b_i)x_i\le4n .
 \qquad (4)
```

If any completion works, fix one. All others lie in its integer ball of radius $4n$ in this norm. Counting signs and absolute values with a slack variable, the conditional probability of success is bounded by

```math
 \frac{2^d\binom{4n+d}{d}}{(2\lfloor\sqrt n\rfloor+1)^d}
 \le 2^{4n+2d-d\ell/2}
 \le 2^{6n-n\ell/32}.
 \qquad (5)
```

This bound is uniform in the outside row. It applies to arbitrary large sets, with the affine hypothesis needed only for (3).

### Keep many points while excluding every large section

By (3), (5) and row independence, the probability that $T$ contains **any** large section is at most

```math
 2^{2nh+2n+m(6n-n\ell/32)}
 \le 2^{-mn\ell/128}\le 2^{-m-1}.
```

In contrast, at any fixed sign word the random score in one row has mean zero and variance at most $n^2$, so that row accepts with probability at least $`3/4`$ by Chebyshev. Thus the expected fraction of retained points is at least $`(3/4)^m`$. Discarding every draw containing a large section loses at most $`2^{-m-1}`$ of this expectation. Some remaining draw has fraction at least $`2^{-m-1}`$. Dividing by the maximum size of a contained section proves the cover lower bound since $`h-m-1\ge m\ell/512`$.

## Consequence and checks

For a fixed quadratic background restricted to a disjoint section partition, each cell can be enforced in closure by penalizing the sum of squares of its affine equations. Mixing with the actual masses gives the exact restricted law. In (2), even if one only seeks to cover a fixed positive fraction of the uniform law on $T$, **using cells contained in $T$**, the counting lower bound loses at most that same constant factor. This says nothing about arbitrary quadratic zero sets, components leaking outside the target, or other ways to approximate the restricted law.

Before transfer MIX had the single-interval expansion and proposed testing common crossing tuples for narrow slabs. MIX accepted that the matching obstruction here rules out a universal subexponential section partition beyond the threshold. The archive search for simultaneous affine sections pointed to the active question. Hansen and Podolskii supply the one-cut input. The counting and random intersection proof is by hand. Priority and independent review remain open.

[Lean](j20-synth-slices.lean) uses Mathlib `Finset.card_le_card_shatterer`, derives the trace step given the small-set count, proves (4) with arbitrary common outside contributions and checks the exponent inequality in (3). Lean 4.19.0 with Mathlib `c44e0c8ee` reports only `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-synth-slices.py) enumerates all 57 and 537 nonempty sections in dimensions three and four by integer elimination. It checks 21406 coefficient pairs in small ternary slabs of half-width one and 25 large integer exponent cases. These are controls on the proof steps.

```sh
f=metrics/information-dec20b/j20-synth-slices
python3.13 -B "$f.py"
p="$PWD/$f.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs "$f.md"
node --test graph/test_markdown_math.cjs
```
