# A dense comparison that escapes the planted examples

A single positive comparison can defeat all three replacement tests on the indicated versions of their promises. For a graph on $v$ vertices put $`h=\lceil v/2\rceil`$, $`W=\binom h2`$ and define

```math
B_{ij}=x_{ij}\left[\sum_{z\ne i,j}x_{iz}x_{jz}\ge h-2\right],
\qquad D_M=\left[\sum_{i\lt j}B_{ij}\ge M\right].
\qquad (12)
```

The inner value reads two full stars. Every edge of an $h$-clique qualifies. The positive circuit uses at most $`n(v-2)`$ ANDs to form common-neighbor bits, $`2n(v-2)^2`$ binary gates for all local counts, $n$ gates to mask by the edge and $`2n^2`$ for the outer count. Thus the price is $`O(n^2)`$ at $`n=\binom v2`$.

Use the comparison itself as a two-level nondecreasing rank. For each promise below it equals the answer, so the rank-one cut has a one-test certificate on the whole cube. The rank-zero cut is constant. True raw guards with names zero at one and $n$ at zero suffice on the promise. An empty conjunction at each level costs no gates. One singleton per present edge can also cover the yes inputs at level one and no guard is needed at zero for this directional convention. The scalar output on the promise is the comparison bit, with no NOTs.

## Ordinary and noisy examples

**Matched degrees.** In [the first construction](degree.md#high-degree-outsiders-without-another-large-clique), assign disjoint helper sets of size $`3d+3`$ to the two sides $P,Q$ of the rectangles, and reserve another $`3d`$ helpers for the dummy core vertex. This fits in $`u-4d`$ for large $v$. Every helper used at an outside vertex is drawn from its side, including the initial $`2d+3`$. Keep all previous choices of active core helpers unrestricted. These conventions may be set before labelling, with all rectangle estimates unchanged.

Helpers themselves have degree at most $`6d+1\lt h-1`$, since at most $`2d`$ active core vertices, $`4d`$ outside vertices and one dummy can use them. They cannot belong to qualifying edges. A rectangle edge has no common outside neighbor and at most $`h-2d-4`$ common core neighbors. A present edge from a rectangle vertex to a core vertex has at most $`h-2d-5`$ common core neighbors and at most $d$ common outside neighbors. Indeed that core vertex lies outside both active sets, and even the dummy uses disjoint helpers. Thus only core edges qualify. With $M=W$ the comparison is exact before and after any scheduled deletion.

**Noisy full rows.** In [the sparse-pair construction](partners.md#a-fixed-supply-of-rows), one may require in addition that every pair with an outsider have fewer than $`h-2`$ common neighbors even in the maximum graph. For two outsiders, a core vertex sees both with probability at most $`1/4`$ independently across core vertices. Each remaining outsider is a common neighbor with probability $`1/4`$ independently. For a mixed pair, first expose the core endpoint's outside prefix. At most $`u/2`$ outsiders in it can be common neighbors, with independent probability one half each, ignoring the other endpoint itself. Each remaining core vertex independently contributes with probability at most one half. The means in both cases are at most $`3h/4`$. Independent bounded-sum tails and a union bound cost exponentially small failure before the outside-edge count is imposed. Hence the extra condition coexists with the proof and $M=W$ again works throughout.

## A version preserving the weighted-vector proof

Here a shift of threshold accounts for universal padding. We give details because the arbitrary helper choices in [the weighted construction](weighted.md) could create additional qualifying edges.

Use the same parameters with $`\lambda`$ decreased by a factor of $`2^{16}(r+1)^4`$. The rank length is still linear for fixed parameters. Use three disjoint sets among the helpers, of sizes $`\lfloor 3v/8\rfloor,\lfloor v/32\rfloor,\lfloor v/32\rfloor`$ respectively. Choose them by a uniform partition with the remaining labels. Use the first set for bases, the second for a fixed additional offset and the third for filling. Even just the first set gives inclusion probability at least $`3^{-r}`$ for each removed basis for large $v$. Fix the required supply, choose the role set $U$ as before, and use the following refinements before choosing roles.

1. Each label in $U$ is given $H$ fixed neighbors from the second helper set. They are added to its offset in (6). This uses $`2H^2`$ initial edges, within the spare allowance in (11). Every role vertex now has residual degree at least $H$, even after a deletion. Here residual refers to the graph without the $s$ padding vertices.
2. For each label choose the required $`a=4H+d(2r+3)`$ complete bases from its first-set supply. Retain their original relative order and use them as in (6). Count all their helper indices as potential neighbors, including those never inserted.
3. These choices can be made so each helper in either set serves at most $`H/8`$ role vertices and each pair of role vertices has at most $`H/8`$ common potential helpers. To see this, make the two samples independently at each label, uniformly without replacement. For the second set a helper is used at a given label with probability at most $`64H/v`$. For the first set write $`m_0=v/(2^{22}r3^r)`$ for a lower bound on supply. Each helper occurs in at most one basis at any label, so its probability is at most $`a/m_0`$. Both bounds are less than $`1/64`$. Load concentration follows by independence over labels.

For the pair bound fix one label's samples. A second label has expected overlap at most $`64H^2/v`$ in the second set and at most $`ra^2/m_0`$ in the first. Both are at most $`H/64`$ by the choice of the smaller core fraction and $`a\le(r+5)H`$. A transposition in the second sample changes the overlap by at most two for individual helpers and at most $`2r`$ for bases. The bounded difference estimate of [the degree proof](degree.md#which-missing-edges-pay) gives exponentially small probability of exceeding $`H/16`$ in either set, for fixed $r$. Sum over all labels and pairs. This proves the simultaneous requirements.

Fill between two equal parts of the third set, ignoring an odd spare vertex. With $l$ vertices per part, order edges in $l$ consecutive perfect matchings by cyclic shifts. The first $`\lfloor H/8\rfloor`$ matchings supply at least $`l\lfloor H/8\rfloor`$ edges. This exceeds $`(10r+10+(3C_r+1)/8)H^2`$ by the reduced $`H/v`$ and $`l\ge v/128`$ eventually. Thus each helper has residual degree at most $`H/8`$ throughout.

Now every pair containing a helper has too few common neighbors to qualify. A residual pair of role vertices involving an outside role has at most $`H/64+d`$ common role neighbors, by the exception bound and the one opposite rectangle side. It has at most $`H/8`$ common helpers. This is less than $`H-2`$ altogether. Even adding the $s$ padding vertices leaves it short. Every pair within the padding and every edge from padding to $U$ qualifies, since a role vertex has at least $H$ residual neighbors. The only remaining qualifying edges can be in the residual core. Consequently use

```math
M=\binom s2+2Hs+\binom H2=W+sH.
```

The comparison is exact on all undeleted and deleted graphs in this refinement. Its threshold depends on the schedule parameters alone. This is an escape on one version that still supports the lower bound, without asserting that every allowed choice in the original construction is vulnerable.

## First failures on the full cube

For $M=W$ take a complete balanced four-partite graph on $`v=4j`$ vertices, $`j\ge3`$. Every edge has $`2j=h`$ common neighbors. At least $W$ edges qualify but the maximum clique size is four. For $`M=W+sH`$ with $`s,H\gt0`$, a single $h$-clique with all other vertices isolated is a yes where only $W$ edges qualify. Thus neither threshold solves native HALF-CLIQUE.

The successful promises use **dense** pair comparisons that can jointly inspect which individual labels the two endpoints share. The sparse-pair argument excludes the direct pair only when few such exclusions are needed. The bounded-dimensional argument relies on a common small span for the degrees. The direct coordinate representation of (12) uses all incident singleton coordinates. No impossibility of a different implementation is needed for the escape on these promises.
