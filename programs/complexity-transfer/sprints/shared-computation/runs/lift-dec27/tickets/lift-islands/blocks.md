# A threshold for exponential field cost under independent placement

**Candidate.** In the [bare pyramid](placement.md), independently put XOR at each site with probability $p$ and the complemented product elsewhere. Let $`p_c`$ be the critical probability for **site** percolation on the directed lattice with steps $`(0,1),(1,1)`$ in position and time. For each fixed $p$ the following events hold simultaneously over all fields $K$.

* If $`p\lt p_c`$, for any $`A>0`$ the count $`\chi_K(T)`$ is at most $`n^{O_{p,A}(1)}`$ except with probability at most $`n^{-A}`$ for large $n$.
* If $`p=p_c`$, for every fixed $`\epsilon>0`$ the count is below $`2^{\epsilon n}`$ except with probability $`\exp(-\Omega_\epsilon(n^2))`$ for large $n$.
* If $`p>p_c`$, then $`\chi_K(T)=2^{\Theta_p(n)}`$ except with probability $`\exp(-\Omega_p(n))`$.

The event is over the public set $T$ alone. The identities within each instance are exact on the entire private product. At criticality the estimate above only excludes linear growth of the logarithm. The linear bound on its order of magnitude above criticality needs a **lower** bound, proved below by implementing a second, coarser pyramid. No assumption about crossings in an independently drawn pair of inputs is made.

## Percolation inputs and small probabilities

Use [Hartarsky and Szabó, Generalised oriented site percolation, v3, section 1.1](https://arxiv.org/pdf/2103.15621v3#page=2) with neighborhood $`\{(0,1),(1,1)\}`$, which generates the whole integer lattice. They require openness after the starting vertex and denote survival probability from one seed by $`\theta(p)`$. Requiring also the initial bit multiplies it by $p$ and does not change $`p_c`$. One has $`0\lt p_c\lt1`$. For example, a union over paths suffices below $`1/2`$. For the other inequality the [single-seed contour](holes.md#two-boundary-estimates) bounds extinction before any given height by $`1-p+\sum_{a\ge4}(3(1-p)^{1/4})^a`$, below one for $p$ sufficiently close to one.

Below criticality [equation (20)](https://arxiv.org/pdf/2103.15621v3#page=15) gives an exponentially small probability of reaching distance $`\ell`$ in time, with $`p=0`$ immediate. Union over the $`N=n(n+1)/2`$ seeds with $`\ell`$ a sufficiently large multiple of $`\log n`$. Then use [the scan bound (2)](placement.md#an-explicit-placement-bound) with no marked XOR sites.

At criticality [Remark 4.6 and Theorems 4.1 and 4.2](https://arxiv.org/pdf/2103.15621v3#page=13) give $`\theta(p_c)=0`$. Fix $`a>0`$ small enough that $`4\sqrt{aN}\le\epsilon n/2`$. Choose a **constant** $`\ell`$ so the expected indicator of starting an open path of $`\ell`$ steps is at most $`a/2`$. This uses continuity of probabilities for decreasing events and finite branching. In the finite triangle truncation can only decrease each probability.

Color sites by row and position modulo $`\ell+1`$. Indicators inside a color class are independent by disjoint forward cones. If $`u_\ell`$, the number of such starts, exceeds $`aN`$, some class exceeds its expectation by $`aN/(2(\ell+1)^2)`$. The independent bounded-sum inequality of Hoeffding, with class size at most $N$, bounds the probability by $`(\ell+1)^2\exp(-a^2 N/(2(\ell+1)^4))`$. Now use [equation (3)](placement.md#an-explicit-placement-bound). The constant $`\ell`$ and the logarithmic overhead are negligible at the chosen scale.

## Supercritical windows

Use row position $x$ and time $t$ for paths with increments zero or one. The centered position $`z=2x-t`$ has increments $`\pm1`$. Write $`\alpha`$ for the right-edge speed in $x$ from the initially occupied left half-line. By [Theorems 5.1 to 5.3](https://arxiv.org/pdf/2103.15621v3#page=19) this deterministic speed exists almost surely, the left-edge speed is $`1-\alpha`$ by reflection, and for $`p>p_c`$ the interval between the speeds has nonempty interior by Theorems 1 and 5.2. Hence $`v=2\alpha-1>0`$. This also holds directly at $`p=1`$.

On survival of a single seed, its rightmost reached site at every time equals the right edge from the left half-line with endpoint that seed. Indeed any path from farther left finishing farther right would have met a surviving seed path. Their order cannot switch strictly without equality at some integer time. Splice at the meeting. The left edge is the reflected statement. Thus in centered coordinates the two extremal displacements divided by time tend to $`-v,v`$ on survival. This argument only uses the half-line limits and planar unit steps.

Choose a large even constant $H$, and let $F$ be an even integer within one of $`vH/2`$. Eventually $`vH/3\le F\le H`$. The nominal location of coarse site $`(i,j)`$ is

```math
t=(4+j)H,\qquad z=(2i-j)F.
```

Take $`m=\lfloor(n-1)/H\rfloor-4`$ coarse rows starting with $`j=0`$. For large $n$ all forward and backward cones below lie inside the physical pyramid. Indeed the window has $`|z|\le jF+F/10`$, and over $H$ more steps the absolute displacement is at most $H$, even while the physical width shrinks backward. The last forward endpoint is at most time $`(m+4)H`$.

Call the coarse site good if some physical vertex in that row within centered distance $`F/10`$ of its nominal location has the following properties.

1. It is an XOR site. It has a backward path of XOR sites of length $H$.
2. Its leftmost and rightmost reachable vertices after $H$ steps through XOR sites have centered displacements in $`[-5F/2,-3F/2]`$ and $`[3F/2,5F/2]`$, respectively.

Choose one such vertex by a public rule, for example the leftmost. For every $`\delta>0`$ the probability of a bad site is at most $`\delta`$ for sufficiently large $H$. Here are details ensuring uniformity before choosing the spacing.

On the infinite lattice a candidate is open and has both infinite backward and forward survival with probability $`b=p\theta(p)^2>0`$ by reflection and independence of the two time directions. Choose a fixed number $k$ of candidates with $`(1-b)^k\lt\delta/3`$. Then choose a fixed finite horizon $h$ such that testing both survivals to $h$ in place of infinity introduces probability of a false success below $`\delta/(3k)`$ at each candidate. For all large $H$ we may place $k$ candidates in the window separated by centered distances greater than $`2h`$. The short tests are independent. The chance none passes is at most $`(1-b)^k`$. A union bound pays at most $`\delta/3`$ for any short success that fails infinite survival. Finally the edge limits and $`F/H\to v/2`$ give probability below $`\delta/(3k)`$ of infinite survival but wrong extrema at each candidate, by translation invariance for all large $H$. Infinite survival was used for the probability argument only. Goodness itself depends only on the indicated finite windows and cones.

Let $`\eta`$ be the absolute constant of the [dependent deletion estimate (1)](holes.md). Color coarse sites by $j$ modulo three and $i$ modulo $`B=\lceil8/v\rceil`$. Windows in one class are independent. Different times in that class separate the cones in time. At a common time their centers are separated by at least $`2BF>2(H+F/10)`$. Choose $`\delta=\eta^{3B}`$ before taking $H$. Any prescribed set $A$ contains at least $`|A|/(3B)`$ members of one class. Thus the probability that **all** are bad is at most $`\eta^{|A|}`$. This is the precise hypothesis needed on the coarse graph. Its good sites need not be independent across classes.

## Connecting the right endpoints

Consider two successive coarse rows. A selected good center can reach every good child center. Their displacement has absolute value at most $`1.2F`$, between the two reached extrema. The backward path from the child begins either to the left or to the right of the chosen parent at the earlier time. It must meet the corresponding extremal forward path by the same order argument, giving the connection. No path can connect to any other next-row center because that would require displacement at least $`2.8F`$, exceeding the extremal range.

For every intended edge between good sites choose any open directed path connecting the centers. Two chosen paths with different sources and different targets cannot meet. A meeting would give both cross connections by splicing. Two distinct parents cannot both have the same two distinct children. Paths from the same source may meet many times, and paths entering one target need not be disjoint. These possibilities matter to the output rule.

## Mapping every violation, including at a split or a merge

Apply the [word proof with holes](holes.md#restriction-to-any-surviving-root) to the good sites of this coarse triangle. It uses the following restricted family. From a chosen starting row onward, bad sites are zero, all good-site bits are XORs of separate private functions, and a designated good vertex on the starting row has a fixed one. Above it the proof used a fixed path of ones to prevent earlier violations. Replace that prefix by any physical path of ones from the physical apex to the designated good center, all other earlier sites zero. Both gadgets allow constants. Hence only the good-site graph from this row onward needs to be implemented.

At every retained good center put its coarse bit. In a band do the following.

* With two good children use the **last common vertex** of their two chosen paths. Carry the parent bit along one common route to that vertex, using the prefix of either path. From there use their two disjoint suffixes, copying each child bit from the first step through its own center. The first steps are necessarily the two different physical children. A failure at the split is precisely the coarse parent failure.
* With one good child let the source itself test the parent rule and put the child's value on the path after that source. With no good child use the source as the only test. A failure in either case certifies the coarse site since omitted children are zero.
* In the final row use just the centers, and put zeros below. Unused sites everywhere are zero.

A prefix leading to a two-way split cannot be touched by another source's path. Otherwise that source would reach both children. Suffixes that meet from different sources carry the same child, by the cross-connection exclusion. At the lower interface of a band every path agrees with its center, where the next band takes over. Thus all prescriptions are consistent, including when paths with a common source diverge and rejoin before the selected split. Each one on a copying segment has its own successor one. Extra adjacencies can hide a failure but cannot create an invalid one. A terminal one with no good successor gives a coarse site label, even when it lies above the physical bottom.

Every potential physical failure therefore has a fixed valid coarse label. The maps are separate on the two private words since copying an XOR uses its private factors. Pulling back a rank-one term along the composed maps leaves at most one rank-one term with a fixed valid word label. This proves the lower bound of the holes estimate with $`m=\Theta_p(n)`$ in place of $n$. The exceptional probability is exponentially small in $n$ for fixed $p$. The upper bound follows from ordinary descent.

## Coverage

[Lean](Blocks.lean) checks the discrete crossing, bracketing, adjacency after splicing, distinct first steps and window constants. [Replay](blocks.py) checks 6,714 nonempty seed patterns to height four and 87,947 two-parent route systems, of which 12,156 have repeated meetings after a split. Each route system is tested on all 32 assignments to its five possible bits. The extremal speed, critical extinction and subcritical decay are external results. The random construction, probability bounds, full routing reduction and use of the rank witness are hand arguments. These claims have not received independent review.
