# Small eigenvalues can carry the requested directions

**RECURSE · strengthening of the unconditional example.** Many small positive eigenvalues might occur in directions irrelevant to the requested span. Here we show that even weighting them by their contribution to the sign space need not restore stability. This uses polynomial space and lists of order $`u^2/\log u`$. The different, conditional result at [the two smaller budgets](transfer.md) controls the count of eigenvalues.

For a sign $a$ let $`P_a`$ project onto $`E_a`$, and for the sum $T$ of the projected group projectors let $`\Pi_I(T)`$ denote its spectral projection for interval $I$. If the original list spans $`E_a`$, then $`P E_a\subseteq\mathrm{im}(T)\subseteq\mathrm{im}(P)`$, so

```math
 \mu_\tau=\mathrm{tr}\big(P_a\Pi_{(0,\tau)}(T)\big)
          =\mathrm{tr}(P_aP)-\mathrm{tr}\big(P_a\Pi_{[\tau,\infty)}(T)\big) .    \qquad (40)
```

Replacing $`b_\lambda`$ by $`\mu_\lambda`$ in (20) is valid by the very same trace proof. In fact for uniform signs and fixed $P$ of rank at least $`u^2/2`$, $`\mathrm{tr}(P_aP)\ge3u/8`$ except with probability $`O(1/u)`$. Write the trace as $`a^\top C a/u`$ where $C$ sums the $u$ diagonal blocks of $P$ indexed by matrix columns. Then $`0\preceq C\preceq u\,\mathrm{Id}`$, $`\mathrm{tr}(C)=\mathrm{rank}(P)`$ and the variance is at most $`2\|C\|_F^2/u^2\le2u`$ by cancellation of cross terms. Apply Chebyshev around the mean of at least $`u/2`$.

**Claim.** In [the shortest-list construction](grouping.md) at `e1fb35a2f938be4d9b967ca642ea94b7b5973d34` choose $`B=\lfloor 2\log_2 u\rfloor`$ and $`\alpha=1/4096`$. Keep its notation $`D=u^2`$, $`q=\lfloor u/B\rfloor`$, $`h=qu`$. For any prescribed $`\tau\gt0`$ one can choose the dictionary, of length $`O(u^4/\log u)`$, so that for **every** common orthogonal projection of rank at least $`D/2`$, on all but an $`o(1)`$ fraction of signs, the following holds. Every list spanning $`E_a`$ before projection with length at most $`2h+\alpha u`$ and every partition into groups of size at most $`\lfloor u/4\rfloor`$ have

```math
                             \mu_\tau\ge u/4 .                                 \qquad (41)
```

The minimum is $`2h`$ for every sign. The extra allowance here is additive and smaller than the allowance in (23). Both conclusions can hold on the same dictionary by taking the smaller perturbation.

## Simultaneous control of the leading columns

Use independent centered Gaussian entries of variance $`1/D`$ for $N$ in (24). Write $`N_a`$ for its $h$ columns in the selected colors. We can arrange $`\|N_a\|_{\mathrm{op}}\le4`$ for every sign, and for each allowed $P$ arrange both of the following on all but an $`o(1)`$ fraction of signs,

```math
 \#\{\text{singular values of }PN_a\text{ below }1/4\}\le\alpha u,\qquad
                    \|P_a P N_a\|_F\le\sqrt u/128 .                            \qquad (42)
```

We give the estimates because $P$ can be chosen after seeing all the columns. A Euclidean subset of a ball of radius $R$ in $d$ dimensions has a net of radius $r$ with at most $`(1+2R/r)^d`$ points of the subset. Pack disjoint balls of radius $`r/2`$ about a maximal separated set. For $X$ a sum of squares of $m$ independent standard Gaussians, integration of the Gaussian density gives $`\mathbb E e^{tX}=(1-2t)^{-m/2}`$ for $`t\lt1/2`$.

First, failure of the operator norm bound implies $`\|N_a v\|\gt2`$ on a point of a half-net of the unit sphere. For fixed $v$, $`D\|N_a v\|^2`$ has this square-sum law with $`m=D`$. Taking $`t=1/4`$ gives total failure probability at most $`2^u5^h e^{-D}2^{D/2}=o(1)`$.

Use a Frobenius net of radius $`1/2048`$ of the allowed projections. Its size is at most $`(1+4096\sqrt D)^{D^2}`$. For a fixed center $`P_0`$ and sign $a$ consider these two bad events, defined using only $`N_a`$.

1. Put $`k=\lceil\alpha u\rceil`$. On some point $Y$ of a fixed $`\sqrt{k}/64`$ net of orthonormal $`h\times k`$ frames in Frobenius norm, $`\|P_0N_aY\|_F\le\sqrt{k}/3`$. There are at most $`129^{hk}`$ such points. For a fixed frame, by orthogonal invariance $`D\|P_0N_aY\|_F^2`$ is a square sum with $`m=k\,\mathrm{rank}(P_0)\ge kD/2`$. Using $`t=-1/2`$ bounds the event probability over the whole net by $`129^{hk}e^{Dk/18}2^{-Dk/4}=\exp(-\Omega(Du))`$ since $`h=o(D)`$.
2. The norm $`\|P_a P_0 N_a\|_F`$ exceeds $`\sqrt u/256`$. The squared norm times $D$ is dominated by a square sum with $`m=uh`$, by the singular values of the contraction of rank at most $u$ given by $`P_aP_0`$ on each column. The upper tail with $`t=1/4`$ is at most $`\exp(-Du/(4\cdot256^2))2^{uh/2}=\exp(-\Omega(Du))`$.

On the operator norm event, outside these two bad events (42) holds throughout the neighborhood. Indeed, a violating $k$-frame for a nearby projection would give a frame net point with norm at most $`(1/4+4/2048+4/64)\sqrt{k}\lt\sqrt{k}/3`$. The second norm changes by at most $`4\sqrt u/2048`$ since $`P_a`$ has rank $u$.


It remains to make these bounds simultaneous across projections. Partition all signs into orbits as follows. Flip any subset of coordinates 2 through $B$ **in every block together**, with the same subset in each block. Leave the first and any extra coordinate unchanged. There are $`m_0=2^{B-1}=\Theta(u^2)`$ signs per orbit. Two different signs in one orbit use distinct colors in every block even modulo reversal, since the first sign agrees. Thus their $`N_a`$ have disjoint columns, and for a fixed center the bad events across the orbit are independent. We have kept the global operator norm test separate for this reason.

With $`\eta=u^{-1/4}`$, the probability that either bad event occurs on at least an $`\eta`$ fraction of a given orbit at a given center, counting the union of the two events per sign, is at most $`2^{m_0}\exp(-\Omega(\eta m_0 D u))`$ by a subset union bound. This tends to zero even after multiplying by $`2^u(1+4096\sqrt D)^{D^2}`$, since $`\eta m_0 D u=\Theta(u^{19/4})`$ dominates $`D^2\log D`$. This proves (42) with exceptional fraction at most $`\eta`$. Algebraic independence of $N$ holds with probability one by the nullity of each nonzero polynomial's zero set, obtained by iterating the one-variable root bound and integrating. Now choose the remaining coefficients independently in the algebraic sense required in (24).

## From column estimates to target weight

Fix $P$ and a sign satisfying (42) and $`\mathrm{tr}(P_a P)\ge3u/8`$. Put $`S=\mathrm{im}(PN_a)`$. Each unit left singular vector of positive singular value less than $`1/4`$ contributes at most one to $`\mathrm{tr}(P_aP_S)`$. For every other left singular vector in $S$, charge its squared projection onto $`E_a`$ to sixteen times the corresponding squared projected column in a right singular basis. Thus

```math
            \mathrm{tr}(P_aP_S)\le \alpha u+16\|P_a P N_a\|_F^2
                                  \le 5u/4096.                                \qquad (43)
```

Take one list and partition in the claim. As in [the perturbation proof](grouping.md#a-single-positive-perturbation), temporarily discard at most $`3\alpha u`$ extras. The kernel of $`PN_a`$ has dimension at most $`\alpha u`$. By (27), making each group's projected leading columns independent discards at most $`4\alpha u`$ more positions over all groups together. For a nearby projection $`P'`$ and small perturbation, the sum $`T_0`$ of the reduced projectors converges to a matrix with range in $S$ as $`(P',\epsilon)\to(P,0)`$. Therefore $`\|(\mathrm{Id}-P_S)T_0\|_{\mathrm{op}}\lt\tau/16`$ in a neighborhood.

Restore the positions to form $T$ and let $W$ be the sum of $S$ and the range of $`T-T_0`$. It may vary with the projection and the perturbation. This adds at most $`7\alpha u`$ dimensions, so $`\mathrm{tr}(P_aP_W)\le12u/4096\le u/256`$. If $`H=\Pi_{[\tau,\infty)}(T)`$, then

```math
 \|(\mathrm{Id}-P_W)H\|_{\mathrm{op}}
       \le \|(\mathrm{Id}-P_W)T\|_{\mathrm{op}}/\tau
       \le \|(\mathrm{Id}-P_S)T_0\|_{\mathrm{op}}/\tau\lt1/16 .                  \qquad (44)
```

The first inequality inverts $T$ on the high eigenspace only. By splitting $H$ through $W$ and its orthogonal complement,

```math
 \|P_aH\|_F\le\|P_aP_W\|_F+\sqrt{u}\|(\mathrm{Id}-P_W)H\|_{\mathrm{op}}
             \le\sqrt{u}/8 .
```

Thus the second trace in (40) is at most $`u/64`$. Shrink the neighborhood so $`\mathrm{tr}(P_a P')\ge u/3`$ and apply (40) at $`P'`$. This proves (41) there. Intersect the finitely many neighborhoods for good signs and admissible lists and partitions at a fixed center. A finite subcover of the compact set of projections again gives one positive perturbation for all projections. The fraction bound $`\eta+O(1/u)`$ is uniform.

## Limit of the test

The example shows that a large supply of nearly invisible **target** directions is possible at the sharp stable list scale even with a choice of projection, shortest list and grouping. There are also well-conditioned dictionaries at that scale. Neither fact addresses the minimum over dictionaries at (31), or the feasibility of the columns in (11). The proof is a hand argument. Its use of (27) has the formal coverage stated in [the original example](grouping.md#reproduction).

A finite check of the orbit step, including an extra coordinate in the last block, gives 256 disjoint orbits of four signs on ten bits. This tests the partition independently of the asymptotic choice of $B$.

```python
from itertools import product

orbits = {}
for a in product((0, 1), repeat=10):
    shift = (0, a[1], a[2]) * 3 + (0,)
    rep = tuple(x ^ b for x, b in zip(a, shift))
    colors = tuple(tuple(v ^ a[i] for v in a[i+1:j])
                   for i, j in ((0, 3), (3, 6), (6, 10)))
    orbits.setdefault(rep, []).append(colors)
assert len(orbits) == 256
for orbit in orbits.values():
    assert len(orbit) == 4
    assert all(len(set(c)) == 4 for c in zip(*orbit))
```
