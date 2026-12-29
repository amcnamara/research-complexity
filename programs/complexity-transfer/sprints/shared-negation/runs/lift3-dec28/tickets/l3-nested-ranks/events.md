# Nested rank events at the two bandwidths

**PRIOR · compare · candidate.** These are mathematical events in the random choice of a circuit. No bit indicating an event is available during evaluation. We include a stronger optional event for changing equations between every ordered pair of endpoints. This only supplies ranks. It makes no assertion about the number of gates for moves between records.

## Coarse forms and centers

Fix a binary matrix $A$ of height at most $`Cn`$ and $n$ columns, a mark $v$ and an arbitrary permission mask $X$. Write $`W_i`$ for the enabled span through $i$, $`\rho_i=\dim W_i`$, and $`U_i=W_i+\mathrm{span}\{v,A_{i+1}\}`$, omitting the last incoming column at the end. These definitions include the empty and terminal prefixes. Fix $`16\le g\le\log_2 n`$, a width for a later weight interval.

Let $`u=\lceil\log_2(n+2)\rceil`$. Take positive integers $s,z$ with $`s,z=n^{1/3+o(1)}`$ and set

```math
 S=sz,\qquad N=4S\left\lceil\frac{n+16S+16s+3S}{4S}\right\rceil.
```

Thus $`N=O(n)`$, divisible by both block lengths, with padding beyond the largest rank index for both windows. Take $`p_z=z\,n^{o(1)}`$ centers and $`p_s=s\,n^{o(1)}`$ leaves per center, with $`p_z\ge16z`$ and $`p_s\ge16s`$. In particular $`p_zp_s\le n`$ eventually.

Draw one sequence $`C_0`$ of $N$ independent uniform linear forms. Use [the slack events](rank.md#statement) with the above pairs. By testing nonzero row relations at the onto cut and nonzero vectors at the injective cut,

```math
               \Pr[\neg G_S(C_0)]\le 5(n+1)2^{-S}.
```

Condition on **any** realization passing this test. Independently for each center $j$ use a fresh two-stage change $`C_j=P_{S,j}C_0`$. Its unusability event is $`\neg G_s(C_j)`$. By (1) its conditional probability is at most

```math
          \beta=5(n+1)\big((1+2^{-S})2^{-s}+2^{-S}\big).               \qquad (7)
```

This is $`\Theta(n2^{-s})`$ also as a lower estimate on the actual failure probability when $`\rho_n=\Theta(n)`$, by [the chain estimate](chain.md#the-probability-of-losing-a-center-on-an-entire-mask). The upper bound works even at zero rank.

## Fine versions

Under any fixed usable center use independent leaf choices indexed by $k$. The leaf equations use $`P_{s,j,k}C_j`$ with independent two-stage changes at scale $s$. Forward and inverse bandwidths are at most $`8s`$ relative to $`C_j`$, at most $`8S+8s`$ relative to $`C_0`$. Use [the original fine event](https://github.com/amcnamara/research-complexity/blob/0c3d11cfeba262dadb159f21d327160a1b84e977/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/blocks.md#parameters-and-random-choices) in the **center coordinates** $`Z=C_jY`$. Here and below $r$ is a rank index. Put

```math
 \begin{aligned}
 a_0&=\lceil\sqrt{48u}\rceil,\quad f=2a_0,\quad d=f+6,\quad t_0=32u+1,\\[0pt]
 q_0&=g+d+f+6,\qquad q=q_0+\lceil\log_2(4q_0)\rceil .
 \end{aligned}
```

Here are the required conditional estimates. All unions include every indicated mathematical prefix and rank, regardless of which records eventually occur.

1. Require $`G_{32u}`$ on the leaf as well. This optional sharper slack test costs at most $`5(n+1)((1+2^{-s})2^{-32u}+2^{-s})`$ by (1).
2. On $`W_i`$ require rank at least $`\min(r,\rho_i)-f`$ at every cut $`0\le r\le n`$. The [two-stage rectangle argument](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#rank-loss-in-one-block) gives failure at most $`32(n+1)(N+1)2^{-48u}`$. Indeed in one block the quotient has dimension equal to the rank increment. Its restriction up to a cut is a uniform rectangle conditioned via an invertible block. Loss above $`a_0`$ costs at most $`16\cdot2^{-a_0^2}`$ by counting subspaces of the smaller kernel and conditioning. At the first midpoints the best attainable ranks are at least $`\min(r,\rho_i)`$ by $`G_s`$. Losing at most $`a_0`$ there permits loss at most $`2a_0`$ after the second stage. This estimate uses no conditioning on the preceding optional event.
3. With $`P=P_{s,j,k}`$ draw $`t_0`$ independent uniform lists $E$ of $d$ columns of length $N$. At each true rank $`r=\rho_i`$ some list must make $`(Y,c)\mapsto (P(Z+Ec))_{[r]}`$ onto from $`W_i\times\mathbb F_2^d`$. Given the rank bound, the missing dimension is at most $f$. Testing nonzero functionals there gives failure at most $`2^{-6t_0}`$ per prefix.
4. For every list and $`\rho_i\le r+g-1`$, consider this map's kernel. It has dimension at most $`g-1+d+f=q_0-7`$. The observations $`(Z_{J_r},c)`$ with $`J_r=(r-8s,r+8s]`$ and zero padding are injective on it. A zero observation gives $`c=0`$ and early zeros through $`\max(0,r-8s)`$ by inverse bandwidth. The observed zeros extend through $`r+8s\ge\rho_i+s`$. Now use **center** injectivity. This argument would not justify reading the same short window of $`C_0Y`$. A strict majority of $`t_0`$ uniform independent maps to $q$ bits must separate this kernel, hence also every fixed affine fiber, simultaneously for all right sides. Failure is at most $`2^{-2t_0}`$ per prefix, rank and list by union over nonzero differences and failed map subsets.

One may include [the within-version mixed address condition](https://github.com/amcnamara/research-complexity/blob/0c3d11cfeba262dadb159f21d327160a1b84e977/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/blocks.md#moving-labels-with-different-coordinate-domains). For two good labels injective on the relevant difference subspace, independent uniform invertible output basis changes send each nonzero difference to independent nonzero words. The chance of a collision in any intermediate address is at most $`q2^{q_0-7-q}\lt1/64`$ by union over cuts and differences. Voting over $`t_0`$ independent pairs of bases misses a strict majority with probability at most $`2^{-2t_0}`$. The union over all $`(n+1)^2t_0^4`$ endpoint choices suffices. This only checks separation of labels under the old operation.

These bounds sum to less than $`n^{-10}`$ for large $n$. Call any failed leaf locally bad. Conditional on the exact center, the events are independent among leaves. Conditional just on $`C_0`$, for $a$ named leaves at the **same** center the probability that the center is unusable or they all fail locally is bounded by

```math
                              \beta+n^{-10a}.                         \qquad (8)
```

Using $`(\beta+n^{-10})^a`$ would incorrectly multiply the center risk. No estimate here presumes independent correctness of the replies themselves.

## Ordered changes at either scale

For completeness a rank-only interface also tolerates intermediate changes of equations as in [the single-level calculation](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/change.md#why-most-incoming-paths-work). Fix **all** endpoint choices first. Between two locally good leaves with usable centers, set $`(C,\Lambda)=(C_0,8S+8s)`$. Within a center one can also use $`(C_j,8s)`$. Work in the indicated base coordinates. For either endpoint the equation matrix at $r$ has rank $r$ in the $N$-coordinate space. Its span contains the first $`e=\max(0,r-\Lambda)`$ coordinate forms by inverse bandwidth. Subtract these units to make the remaining $`k=r-e`$ rows supported on the next $`k+\Lambda`$ positions. This is a statement about equations on the **same** base data, with all right sides expressed in that base.

Replace these $k$ rows one by one by a fresh common list of $k$ uniform rows on those positions, then replace them one by one from the other endpoint. For one intermediate system seen from the nearer endpoint in the schedule, let $j$ rows be fresh. We estimate each stage marginally before taking a union. No conditioning on success at earlier stages is used.

* Modulo the retained rows the new ambient rectangle has $j$ rows and $`j+\Lambda`$ columns. Full ambient row rank fails with probability at most $`2^{-\Lambda}`$.
* On $`W_i`$ the retained rank $l$ is at least $`\min(r,\rho_i)-f-j`$. When $`\rho_i\le r+g-1`$, the boundary is injective on the kernel of the retained rows there. Indeed the early units are retained and $`r+\Lambda`$ reaches the injective cut of $C$ in the corresponding slack test. Fresh rows restrict to an independent uniform $`j\times(\rho_i-l)`$ rectangle on this kernel. Rank below $`\min(r,\rho_i)-2f`$ thus has probability at most $`4\cdot2^{-f^2}`$.
* Fresh auxiliary lists and labels may be included with $`d_*=2f+6`$ and the two label lengths defined above using $`d_*,2f`$ in place of $`d,f`$. The true-rank and injection estimates repeat with these dimensions, using the corresponding larger window for a coarse change.

There are at most $`(n+1)^2(2\Lambda+2)`$ prefix, rank and stage choices per ordered pair per scale. The failure bound is below $`n^{-10}`$ per such family for large $n$, including the list and label unions. Draw fresh families independently across ordered pairs and scales. Only ranks and separating labels are asserted. This argument permits $`O(S)`$ rows and observations at a coarse change. It provides no method to perform that change from short records at the desired price.
