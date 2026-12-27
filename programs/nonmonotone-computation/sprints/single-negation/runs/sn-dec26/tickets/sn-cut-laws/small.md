# A finite obstruction and an exact cost for the recursive rule

For the uniform targets let $`N=4m`$, $`m\ge2`$. Allow arbitrary positive real probabilities, repetitions and arbitrary balanced cuts. I get the necessary conditions

```math
t\ge N+6,\qquad
t\le N+7\ \Longrightarrow\ m-1\mid 4.
\qquad (10)
```

In particular **every** power of two $`N\ge16`$ needs at least $`N+8`$ rows. These are statements about cut solutions. For an arbitrary vector redesign use [the extraction argument](cuts.md), which has separate source and length hypotheses.

## Cap on one mass

Use [the sign moments (8)](construction.md#sign-moments). For a fixed row $a$ and random row $y$, put $`z=a^\top y`$. This is a multiple of four since $z$ equals four times the intersection of the two positive sets minus $N$. Thus $`z(z+4)\ge0`$, while $`\mathbb E z=0`$ and $`\mathbb E z^2=N^2/(N-1)`$. Count just the event $`y=a`$ to get

```math
\Pr[y=a]\le \frac{N}{(N-1)(N+4)}=\frac1{\gamma}.
\qquad (11)
```

This cap is the intersection polynomial bound of [Dobcsányi, Preece and Soicher, introduction, p. 2](https://maths.qmul.ac.uk/~lsoicher/designtheory.org/library/preprints/repeated11.pdf#page=2) with their integer parameter $`m-1`$, written directly for real probabilities. It holds after merging repeated rows.

For every pair the $++$ and $--$ masses are $`\lambda=(N-2)/(4(N-1))`$ each. The other two masses are each $`N/(4(N-1))`$. Scaled by $`\gamma`$ these become

```math
m+\frac12-\frac1{2m},\qquad m+1,
\qquad (12)
```

respectively. Since no list position contributes more than one scaled unit, every pattern occurs at least $`m+1`$ times. For any fixed raw coordinate and sign, each row giving that sign there agrees at exactly $`2m-1`$ other positions. Hence the count of that sign at that position is at least

```math
\left\lceil\frac{(4m-1)(m+1)}{2m-1}\right\rceil=2m+3.
```

Summing the two signs gives the first bound of (10).

## If there are just seven extra rows

Split masses as necessary to reach exactly $`t=4m+7`$ rows. At each raw position one color occurs $`2m+3`$ times, the other $`2m+4`$. Group positions into two sides by **which color occurs less often**. As each row is balanced, each side has $`2m`$ positions. Write $`U_i`$ for the set of draws giving the less frequent color at position $i$.

Give draw $j$ the nonnegative deficit mass $`1-\gamma w_j`$ and use $`\nu`$ for this finite measure. Delete zero-deficit draws **only when comparing sets under this measure**. All original occurrence counts are retained. Since each color has probability one half,

```math
\nu(U_i)=2m+3-\gamma/2=1+s,\qquad
s=\tfrac12+\tfrac1{2m}\lt1 .
```

For any two distinct positions the unweighted count $`|U_i\cap U_k|`$ is either $`m+1`$ or $`m+2`$. Indeed the intersection and the difference each have count at least $`m+1`$ by (12). Subtract the corresponding scaled mass in (12). On the same side the intersection has deficit mass $s$ or $`1+s`$, the latter exactly when the sets coincide on the positive-deficit draws. On opposite sides it has mass zero or one.

On each side merge positions with the same set on those draws. A class $a$ has size $`c_a`$ and representative set $`U_a`$. Link two opposite classes when their sets have zero intersection mass. Then

```math
c_a+\sum_{b\sim a}c_b=m-1.
\qquad (13)
```

To check this, fix a position in $a$ and count other positions giving its less frequent color together with it. Relative to $`m+1`$ per partner, the total excess is

```math
(2m+3)(2m-1)-(4m-1)(m+1)=m-2.
```

A same-side partner gives an extra unit exactly within $a$. An opposite-side partner gives an extra unit exactly when $`|U_i\cap U_k|=m+1`$, since matching the first position's color there uses the complement of $`U_k`$. This is exactly a link. Adding the first position itself proves (13).

## The links form a matching

If $u$ has two distinct neighbors $a,b$, then every class $v$ on the side of $u$ must link to at least one of them. Indeed the claim holds for $`v=u`$. Otherwise $`\nu(U_v\setminus U_u)=1`$ by the same-side intersection. If $v$ links to neither, its intersections with $`U_a,U_b`$ each have mass one. Both lie outside $`U_u`$ up to zero mass, so the two intersections coincide there. This forces $`\nu(U_a\cap U_b)\ge1`$, contradicting the same-side value $`s\lt1`$.

But by (13) the combined sizes of the neighbors of $a$ and of $b$ sum to at most $`2(m-1)`$, too small to cover the $`2m`$ positions on that side. Thus the links are a matching. Each isolated class or matched pair has total size $`m-1`$ by (13). Consequently $`m-1\mid4m`$, proving (10). For a dyadic $`m\ge4`$, $`m-1`$ is odd and greater than one.

[Small.lean](Small.lean) verifies the measure inequality forcing coverage, the weighted counting contradiction giving a matching, and divisibility by counting representatives. It starts from the intersection and quota hypotheses above. [patterns.py](patterns.py) checks the coefficients and pointwise inequalities and replays the boundary $`N=8,t=15`$ by splitting a row in the 14-row law. That example has eight isolated classes. It shows why the divisibility exception matters. The $`N=8`$ minimum of 14 also follows from (10) and [the construction](construction.md). This small case is classical, see [Hedayat and Hwang (1984)](https://doi.org/10.1016/0097-3165(84)90002-5) and [Hedayat, Stufken and Landgev (1989)](https://doi.org/10.1016/0097-3165(89)90051-4) on distinct blocks.

## Exact minimum within one fixed recursive layout

Require every cut row to have some scale in [the construction (9)](construction.md#split-into-equal-and-opposite-halves), all using the same order of raw coordinates. Allow arbitrary distributions and patterns $z$ at each scale. For $`N=2^q`$, $`q\ge2`$, the minimum here is exactly $`N+4q-6`$.

For each dyadic $`m\lt N`$ the map $`z\mapsto(z,-z)`$ repeated to length $N$ has orthogonal columns of squared length $`N/m`$. Its image subspace is orthogonal to every other scale by cancellation across halves. The dimensions sum to $`N-1`$, so together they span the orthogonal complement of the constants. Project (8) onto one such space. Taking traces gives total mass $`m/(N-1)`$ there, since each row has squared length $N$. In orthonormal coordinates the projected rows are $`\sqrt{N/m}\,z`$ on this scale and zero otherwise. Thus $z$ must have conditional mean zero and identity second moment.

For $`m=1,2`$ this takes at least two and four rows respectively. For $`m\ge4`$ fix an atom $a$ of the conditional signs and put $`d=a^\top z`$. Now $d$ is even, with mean zero and second moment $m$. The nonnegative polynomial $`d(d+2)`$ gives mass at most $`1/(m+2)`$ per atom. On any pair of sign coordinates all four patterns have probability $`1/4`$. Each therefore requires $`\lceil(m+2)/4\rceil=m/4+1`$ rows. This costs at least $`m+4`$ rows at this scale. Summing gives (7), attained by (9). Nothing in (8) has forced a common recursive layout for arbitrary cuts.
