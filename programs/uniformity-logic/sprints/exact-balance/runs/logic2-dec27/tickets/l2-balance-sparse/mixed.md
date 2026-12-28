# A limit of choosing shifts by intervals and residues

The [direct membership test](cover.md#actual-order-output-and-single-queries) takes polynomial time in the bit length through mixed count zero. For a positive count, trying a list of shifts and then testing squares looks expensive. Here is a lower bound on **that operation** even when one needs only a sparse superset. It is already effective at one genuine summand and one damaged rectangle. We make no general time lower bound for decision on a binary input.

## Model and conclusions

Work in $`X\le M\lt2X`$ with a fixed progression from [the graph criterion](cover.md#scope-and-parameters). Suppose there is a compatible triple $`(i,s,a)`$ with $`1\le s\lt P`$. For the lower bound we only need this one triple. Define

```math
\theta=\frac{2P-2}{2P-1},\qquad \alpha_1=\frac{1}{2P},\qquad \alpha_s=\frac{1}{2P}\left(\sum_{j=0}^{s-3}\theta^j+2\theta^{s-2}\right)\quad(s\ge2) .
```

The sum is empty at $s=2$. In particular $`\alpha_s\le s/(2P)\lt1/2`$.

**Size.** Every sufficiently large block contains $`\Omega(X^{1/2+\alpha_s})`$ actual passing quotients in this progression, witnessed by this triple alone using only immediately accepting inputs for its genuine squares. For $`s=1,2`$ the exponent matches the mixed enumeration bound for that count up to logarithmic factors. This is a lower bound on cardinality, even if the cover uses another representation.

**Choice of shifts.** Allow different partitions and tests on each block, with arbitrary constants.

* Partition the block into integer intervals $I$. On each interval choose a positive modulus $`q_I`$ and give a separate initial state for each residue of $M$ modulo $`q_I`$. Write $`K=\sum_I q_I`$. The progression can be given for free. The model is tested on its members only.
* Until its first positive reply, the test can use this state and the preceding replies, asking whether $`4M-d'`$ is a nonnegative square for any chosen integer $`d'`$. Allow at most $T$ questions before a match or termination. After a match allow arbitrary computation. If all replies are negative the output is specified by the state. Each state may have an arbitrary different list. The only restriction before a match is the stated access to $M$.

Suppose a yes output means inclusion in the cover. For every fixed $`\epsilon\gt0`$, a test including all passing orders under

```math
T\le X^{\alpha_s-\epsilon},\qquad K(1+T)\le X^{1/2-\epsilon} \qquad (1)
```

must include at least $`X^{1-o(1)}`$ members of the progression. It cannot give a power saving. In particular, even $`(1+\log X)^{O(1)}`$ translated-square tests with $`K\le X^{1/2-\epsilon}`$ states is insufficient. The statement also holds along any unbounded sequence of blocks satisfying (1).

The direct upper algorithm fits these observations. For the pure part the units $`L^2 2^{P(n-2r)}`$ at all used cuts are multiples of the smallest unit. Thus the relevant floors are constant on at most $`O(X^{1/(2P)})`$ intervals, since $`4Pr\le n`$. The number is one if no cut is used. The progression is fixed. For a mixed sum $Z$ test the shift $`d'=4(Z-i)-a^2`$, then check the positive side requirement after a match. All candidate shifts can be enumerated from the block, independently of $M$. Thus for maximum compatible count $`S=1`$ or $`S=2`$ the exponent $`S/(2P)`$ in the number of tests is sharp up to subpower factors for $`K\le X^{1/(2P)+o(1)}`$, since $`(1+S)/(2P)\lt1/2`$. A polynomial-time algorithm that uses the entire integer to compute an input-dependent shift, or tests a different property, need not fit this model.

## Many actual shifts from one description

Use the [previous interval of immediate acceptances](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md#two-lengths-of-valid-inputs). A one-state one-tape machine with three symbols and no rows is in its accepting halt initially. With deadline exponent zero and all words of length $m$ this gives $`H=2^m`$ consecutive arguments $j+2$ for $F$, starting at some $`V\asymp H^2`$. The outer clock always runs for its full time. Use whichever finite length scales are specified below. No source test is involved.

For all sufficiently large $H$ on such an interval,

```math
F\asymp H^{2P},\quad F'\asymp H^{2P-2},\quad 0\lt F''\ll H^{2P-4} .
```

These are polynomial estimates with a fixed positive leading coefficient. A single term has $H$ choices, spacing at least a fixed multiple of $`H^{2P-2}`$ and total variation $`O(H^{2P-1})`$.

For a final **pair** take the first $`\lfloor\gamma H\rfloor`$ arguments for a small fixed $`\gamma\gt0`$. All unordered pairs, including repetitions, give different sums. Indeed, for offsets $`u,v`$ the sum equals

```math
2F(V)+(u+v)F'(V)+E,\qquad 0\le E\le C\gamma^2 H^{2P-2} .
```

Taylor's theorem gives an effective fixed $C$. Choose $`\gamma`$ so that the error is smaller than $`F'(V)`$. Equality forces the same $u+v$. With this sum fixed, strict convexity makes the value strictly decreasing as the smaller offset increases up to the midpoint. This gives $`\asymp H^2`$ distinct choices.

For one term choose $`H\asymp X^{1/(2P)}`$ with a sufficiently small fixed constant. For $`s\ge2`$ use one term at each of the first $s-2$ scales and the pair at the last scale

```math
H_j\asymp X^{\theta^j/(2P)},\qquad 0\le j\le s-2 .
```

Take powers of two by rounding down. Choose the first coefficient small enough for the total to be below $X/4$ for large $X$. Choose each subsequent coefficient so that the variation at that scale, counting both terms of the last pair, is at most one quarter the minimum spacing at the preceding single term. This works because $`(2P-1)\theta=2P-2`$. All later variations are smaller by powers of $X$, so the first differing single-term choice cannot be canceled by the tail. The final pair is already separated.

We obtain a set $`\mathcal Z`$ of $`\asymp X^{\alpha_s}`$ distinct shifts $`z=\sum F(j_\nu+2)-i`$, all in $`[0,X/4]`$ and all congruent to $`sf_0-i`$ modulo $g$. Only the **variation** of the later scales needs to fit. Their absolute offsets are common to both sums in each comparison.

## The actual passing sequences

Take one compatible residue $`w_0`$ from (1) of [the cover proof](cover.md#scope-and-parameters). For each $`z\in\mathcal Z`$ retain the sequence

```math
M=z+w(w+a),\quad w\equiv w_0\pmod g,\quad X\le M\lt2X,\quad w\gt0 .
```

It has $`\asymp\sqrt X`$ points, since $`0\le z\le X/4`$ and $g$ is fixed. Each $`w\asymp\sqrt X`$ is eventually large enough for the [actual damaged rectangle](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#realizing-the-large-shapes). Together with the $s$ genuine squares it has $M+i$ cells and $s+1$ corners. Add precisely $`2(h-ci)+s+1`$ leftover vertices as in the [identical-order assembly](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#assembly-at-the-identical-order). The deficit in one simple subcubic graph, over the same edges for all markings, is

```math
c-1+h-ci+s+[a=2]+[2(h-ci)+s+1=2]\le D .
```

In particular our lower bound needs only the established large-shape constructions. It uses no analytic representation theorem.

Put $`\sigma_z=4z-a^2`$. Then $`4M-\sigma_z=(2w+a)^2`$. Any test using $`d'\ne\sigma_z`$ can be positive on only $`X^{o(1)}`$ members of this sequence, uniformly in the integer $`d'`$. If there are two positive answers, the two distinct nonnegative roots for $`4M-d'`$ have squares differing by less than $4X$. Thus their sum is at most $4X$ and $`|d'|=O(X^2)`$. Otherwise the bound is immediate. At every intersection, the absolute difference and sum of the roots for the two tests form a factor pair of $`|d'-\sigma_z|`$. The sign determines the ordering, so each pair determines at most one $M$.

Here and below $`\tau(k)`$ counts divisors of positive $k$ and satisfies $`\tau(k)=O_\eta(k^\eta)`$ for each $`\eta\gt0`$. Indeed, $`e+1\le2^e\le p^{\eta e}`$ for primes $`p\ge2^{1/\eta}`$. Bound $`(e+1)p^{-\eta e}`$ at each smaller prime by its convergent series sum. This proof also gives effective constants in all subpower losses. No procedure to obtain factor pairs is required.

Two distinct shifts thus share at most $`X^{o(1)}`$ points. Subtracting pair intersections from the sum of sequence sizes loses $`O(X^{2\alpha_s+o(1)})`$, negligible compared with $`X^{1/2+\alpha_s}`$. This proves the size claim.

## Why few tests force many inclusions

Call an interval long if its length $`D_I`$ satisfies

```math
D_I\ge q_I(1+T)X^{1/2+\epsilon/2}.
```

The total length of the others is at most $`K(1+T)X^{1/2+\epsilon/2}\le X^{1-\epsilon/2}`$. In a long interval write $`q'=q_I`$. For each shift, look at the image modulo $`q'`$ of

```math
t\longmapsto z+Q_a(w_0+gt) .
```

Its size is at least $`q'/(2g^2\tau(q'))`$. For a collision between $t$ and $t+u$ one has

```math
gu(2w_0+2gt+gu+a)\equiv0\pmod {q'} .
```

For fixed $u$ this gives at most $`\gcd(2g^2 u,q')\le2g^2\gcd(u,q')`$ values of $t$ modulo $`q'`$. Summing over all $u$ costs at most $`2g^2 q'\tau(q')`$ by summing the multiples of each divisor of $`q'`$. Cauchy–Schwarz applied to the fiber sizes proves the bound. No coprimality of $`g,q'`$ is required.

Every reached state in this interval contains $`\gg D_I/(q'\sqrt X)`$ members of this shift's sequence. The real preimage in $w$ has length $`\gg D_I/\sqrt X`$ by the derivative bound, and a fixed residue modulo $`gq'`$ suffices. The long-interval condition absorbs integer endpoints and makes this count larger than $`T X^{o(1)}`$ for all sufficiently large $X$.

If the all-negative path would **reject** in such a state, its list must contain $`\sigma_z`$. Otherwise all its positive first answers combined could cover at most $`T X^{o(1)}`$ points from this shift, by the intersection bound. An uncovered point would be incorrectly rejected. Hence a rejecting default can serve at most $T$ distinct reachable shifts.

Let $`A_I`$ count states accepting by default. Count incidences of shifts and reached states in two ways, as checked in [Selection.lean](Selection.lean).

```math
|\mathcal Z|\frac{q'}{2g^2\tau(q')}\le |\mathcal Z| A_I+q'T .
```

By (1), $`T/|\mathcal Z|=O(X^{-\epsilon})`$. It follows that $`A_I\ge q'X^{-o(1)}`$ uniformly. We may count **only reached states** here. Each contains at least $`\lfloor D_I/(gq')\rfloor`$ members of the designated progression since the two congruences are consistent. Summing over long intervals, the default inclusions thus number at least $`X^{1-o(1)}`$. Even allowing arbitrary action after the first match, at most $`O(KT\sqrt X)`$ inputs can be removed. Each tested translate hits at most $`O(\sqrt X)`$ integers anywhere in a block of length $X$, independent of its offset. The removal is $`O(X^{1-\epsilon})`$ by (1), proving the obstruction.

## The first case really occurs

For every $`1\le s\lt P`$ use $`h=1,x=s+1,r\equiv sf_0+1\pmod g`$ on the **fixed compiler**. The [budget](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md#why-there-is-room-for-the-required-number-of-squares) gives $`c-1\gt P`$. The upper cell count is impossible, the lower permits at most $s$ and $`(0,s,0)`$ is compatible, using $`w_0=1`$. Large sides in that class are available. Thus the maximum count is exactly $s$. These examples compare decision tests on already available progressions. They add no hardness assumption.
