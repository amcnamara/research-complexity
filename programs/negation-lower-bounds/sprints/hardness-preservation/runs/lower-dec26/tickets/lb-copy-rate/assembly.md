# One test of many physically distant choices

Use the [designated graphs](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots), with $h$ vertices per shore physically and $b$ per shore in each of $t$ smaller copies. Each physical slot has one fixed assignment to zero, one or a positive logical flag. Repetitions are unrestricted. Require the resulting function to be the AND of the $t$ whole copies on every simultaneous setting of their distinct flags. Throughout this proof logarithms are binary, and $b$ is sufficiently large.

Let $C$ be the fixed number of split kinds per point per shore, $`r=\lfloor\sqrt{b/C}\rfloor`$, $`n=r^2=\Theta(b)`$, $`N=tn`$ and $`w=2+h/N`$. Put

```math
L=\min\{\log b,(\log h)/\log b\}.
```

We show

```math
L=O(w\log^3 w).
\qquad (7)
```

The main step is to get $`\Omega(N/\log w)`$ **simultaneous** binary choices with their two sets of physical ends at distance $`\Omega(L)`$. This improvement over assigning one representative to each site is essential when repetitions vary.

## The available regional tests

Use [the site construction](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names) up to and including [the regional pins](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups). Only the later occurrence count in that proof used a cap. Each point of the smaller torus supplies one specified logical flag. Within each copy, choose disjoint connected regions of the undirected graph of eight unit moves. For each region choose two sites. Logical pins realize an AND of the ORs of the chosen pairs. A singleton region with one chosen site tests just its flag.

Indeed in the [unsplit labels and paths](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md#pins-on-exactly-the-prescribed-slots) a perfect matching realizes a directed cycle cover, with a stay between two particular labels giving the designated flag. Use outward and inward copies of a rooted tree in each region, sharing the root label. At either selected site link the outward track to the inward track through its designated arc. The root has no loop. Every other label can loop. Thus just one available choice suffices, and at least one is needed for a cycle through the root. At most four labels per point suffice. All unused labels can loop, all padding pairs are high, and the internal path pins implement this on the original graph. One can activate multiple flags in a row.

Each of the $N$ designated names must therefore occur on an actual physical edge. All occurrences together cost at most $`3h`$, so $`N\le3h`$ and $`b=O(h)`$. Give a name the set of **both ends** of all its occurrences. At most three different names have an end at any physical vertex. Measure distances in the whole undirected physical graph, even across edges later pinned low. This can only shorten distances.

## Eligible sites

We may assume $`w\le\log b`$, since otherwise (7) holds immediately. We can also assume $L$ exceeds any sufficiently large absolute constant. Call a site eligible if it has at most $`a=\lceil768 w\rceil`$ occurrences and all its ends avoid the exceptional vertices of the [physical partition lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/local.md). At most $`3h/a\le N/256`$ sites fail the first requirement. At most $`O(h^{5/8})=o(N)`$ fail the second, since $`N\ge h/\log b`$. Retain at least half the copies with at most $`n/16`$ ineligible sites each. All their points are still available to connect a region.

## A partition for just one copy

In a retained copy let $Z$ consist of the physical ends of eligible sites, discarding duplicates. We have $`|Z|\le2an`$. Set $`G=\gamma\log\lfloor\sqrt{h/C}\rfloor`$ as in the physical lemma. There is a distribution on partitions of $Z$ with the following properties, for a sufficiently small absolute $`c\gt0`$ and $`D=\lfloor cL\rfloor`$.

* Every part contains at most $`\sqrt b`$ vertices.
* Any two vertices of $Z$ at physical distance less than $D$ are in a common part with probability at least $`3/4`$.

First choose a uniform random ordering of centers in $Z$ and a common real radius uniform on $`[G/16,G/8]`$. Assign each vertex to its first covering center. For vertices at distance $`d_0`$, order the centers by increasing minimum distance to the two vertices, breaking ties deterministically. Ignore centers infinitely far away. If the center of rank $j$ is the first in the random ordering to cover either vertex and separates them, its radius lies in an interval of length at most $`d_0`$, and it precedes the other $`j-1`$ centers of smaller rank. Thus separation has probability at most

```math
(16d_0/G)\sum_{j=1}^{|Z|}1/j
=O(d_0\log b/\log h).
\qquad (8)
```

Within each cluster take shortest paths to its center and a shortest path for every pair in it, in the original physical graph. Their union is connected, contains the nonexceptional center and has intrinsic diameter at most $`G/2`$. Each cluster member is within $`G/8`$ of the center, and each point of a pair path is within $`G/8`$ of one member. The center need not itself be assigned to the cluster.

Now use the random refinement in the [proof of the local lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/local.md#translation-coordinates-inside-a-tree-component) on this union, restricted back to the members. With integer parameter $`d=\lfloor c_0\log b\rfloor`$ the parts have size at most $`K_0 2^{K_1d}\le\sqrt b`$ for small fixed $`c_0\gt0`$. Each physical edge is separated with probability at most $`70/d`$. Conditional on sharing the cluster, two members of distance $`d_0`$ are therefore separated with probability at most $`70d_0/d`$ by their chosen path. Together with (8) this proves both properties. No single small-diameter partition of the entire physical host is assumed.

## Finding a pair even after earlier regions have been used

The simple graph of unit moves on the $n$ smaller points has maximum degree eight and edge expansion at least $`\alpha=1/48`$ through half its order. Indeed the [spectral bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L363-L375) gives outgoing stochastic mass at least $`|S|(1-|S|/n)/24`$ by centering the indicator of any set $S$. Each simple boundary edge carries at most one unit.

Even after removing at most $`\alpha n/256`$ points there is an induced graph $H$ on more than $`3n/4`$ points of the remainder with expansion at least $`\beta=\alpha/4`$. Repeatedly discard a subset of at most half the remaining order with boundary below $`\beta`$ times its size inside the remainder. If total discard first reached $`n/4`$, it would be at most $`3n/4`$ and have boundary at most $`\alpha n/32+3\beta n/4\lt\alpha n/4`$, contradicting expansion.

On $H$ take a walk giving probability $`1/16`$ to each neighbor and otherwise staying. It is symmetric and has mean-zero spectral norm at most an absolute $`\rho\lt1`$. Here are the details. For a nonnegative function $g$ supported on at most half the vertices, summing expansion over level sets of $`g^2`$ gives

```math
\beta\sum_v g(v)^2
\le\sum_{uv\in E(H)}|g(u)^2-g(v)^2|
\le\left(16\sum_v g(v)^2\sum_{uv\in E(H)}(g(u)-g(v))^2\right)^{1/2}.
```

The second inequality uses Cauchy and degree eight. Apply this to the positive and negative parts after subtracting a median. Their energies sum to at most the original edge energy, and the sum of squared deviations from a median dominates the sum from the mean. Thus the gap is at least $`\beta^2/256`$. Holding probability at least half makes the spectrum nonnegative.

Start uniformly on $H$ and take $`k=O(\log w)`$ steps with $`2a\rho^k\le1/16`$. Independently sample the physical partition above. For a fixed part $P$ let $`p_P`$ be the fraction of points of $H$ which are eligible and have some end in $P$. We have

```math
p_P\le3\sqrt b/|V(H)|,\qquad \sum_P p_P\le 2a.
```

Conditional on the partition the probability that both walk endpoints have such ends in some common part is at most

```math
\sum_P (p_P^2+\rho^k p_P)
\le 2a(3\sqrt b/|V(H)|+\rho^k)\le 1/8
\qquad (9)
```

for large $b$, using $`a=O(\log b)`$. This again tests centered indicators. For any two eligible sites at distance less than $D$ between their sets of ends, fix one closest pair. Such sites share a part with probability at least $`3/4`$. Averaging (9) therefore puts probability at most $`1/6`$ on an eligible close pair. The probability either endpoint is ineligible is at most $`2(n/16)/(3n/4)=1/6`$. Hence there is a walk with two eligible endpoints at distance at least $D$ between **all** their physical locations. In particular they are distinct.

## One application of the distance bound

Use the at most $`k+1`$ visited points as a connected region and remove them from consideration in this copy. Repeat until more than $`\alpha n/256`$ points have been removed. The preceding argument is valid after any previous choices up to that threshold. Over the retained copies we have $`m=\Omega(N/\log w)`$ disjoint regions. All can be pinned in **one** test using the one original substitution. Dropping low physical pins cannot decrease the distances.

Apply [the unrestricted binary bound](layers.md) (3). Since $`h/m=O(w\log w)`$, we obtain $`D=O(w\log^3 w)`$. This proves (7), including the cases of bounded $L$ and $`w\gt\log b`$ set aside above.
