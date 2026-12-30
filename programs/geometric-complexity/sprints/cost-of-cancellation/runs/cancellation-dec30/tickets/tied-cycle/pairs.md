# A shared negative optimizer on every tied edge

GLUE · A second realization of the [six labels](matching.md), using paired optimizers instead of lifted adjacency.

## Forced within one price

Write $`P+Q=R`$ for nonempty polytopes, and $`F_X(w)`$ for all winners at $w$. A **valid** pair of optimizers has $`r-q\in P`$. For every $`q\in F_Q(w)`$ all $`p\in F_P(w)`$ are realized by $`r=p+q\in F_R(w)`$. One can fix one lifted preimage of $q$ for that entire face. Conversely, if $`r,q`$ are optimal and $`r-q\in P`$, the difference is optimal. These facts follow by adding the scores. They hold on arbitrary lifts including lifts with unbounded fibers.

For a fixed finite set of prices there is one common valid lifted pair exactly when both the target faces and the negative faces have nonempty respective intersections. Equivalently the positive faces have nonempty intersection. Indeed **any** decomposition of one common positive point is optimal in both summands at every one of the prices, by nonnegativity of the two deficits. Choose the same preimages throughout. A prescribed common target point can then be used with any common negative point. For one lift with no cancellation this reduces to intersection of the target faces alone.

Over all possible pairs, only prices lying on one nonnegative ray universally retain a common full pair. If two nonzero prices lie on different positive rays, a rational vector separates them strictly in sign, by elementary linear algebra and density. Append the segment from zero to this vector to both terms. Its opposite endpoints are forced at the two prices, hence there is no common optimizer on either side. This costs two inequalities per term or one shared binary maximum for the extra support. The [box result](box.md) gives one addition **before** any choice of the two integer prices and prices the effect of limited removals.

## An extra rule across prices

Suppose each positive lifted point has a label given by a fixed affine reading. For each observed edge $ij$ of $P$ use a price exposing that edge. Relate labels $`a,b`$ if a **single lifted negative optimizer** at that price works with a positive lift reading $a$ to give endpoint $i$, and with one reading $b$ to give endpoint $j$. Positive points may differ. A section reuses the same positive label at each vertex in all its incidences. It need not reuse the entire positive point. This distinction allows ties with convex fibers.

Here is one matching display on which even that weaker reuse rule can fail. Fix $`P=\Delta_4\times[0,1]^s`$ as in [matching](matching.md), with $`s\ge6`$. Write $`e_i`$ for simplex unit vectors and $`d_c`$ for the first six cube unit vectors. Let $E$ consist of the two triangles $`0120,0340`$. Put $`m_f=e_i+e_j`$ for $`f=ij`$. Use the negative polytope

```math
Q=\mathrm{conv}\{(m_f,d_c):f\in E,\ 0\le c\lt6\}.
```

Its lift uses independent probability vectors on edges and colors. The positive lift uses a single probability vector $`\lambda`$ on the $180$ triples $`(k,f,a)`$ of simplex index, edge and label, and a separate cube variable $z$. The readout is

```math
r=(0,z)+\sum_{k,f,a}\lambda_{kfa}(e_k+m_f,d_{\sigma_{k,f}(a)}),
\qquad \mathrm{mark}_a=\sum_{k,f}\lambda_{kfa}.
```

Each $`\sigma_{k,f}`$ is a permutation. Changing any of them leaves the multiset of projected generators unchanged. The image is $`R=P+Q`$ because the sum of two convex hulls is the hull of all pairwise sums. In particular each individual support, full projected winning face and number of winning lift vertices stays fixed at **every** price. We make no such claim about the marked marginal at prices outside the experiment.

At price $`(m_f,-\mathbf1)`$ the target tie consists of the two endpoints $`(e_i,0),(e_j,0)`$ and their segment. The edge $f$ alone wins in the negative edge simplex, since its score before the color is two and every other edge has at most one. Every color ties. On the positive side the same edge is forced, $`z=0`$, and only $`k=i,j`$ can occur. To return endpoint $i$ all mass must be on $`k=i`$. At the pure mark $a$ (the corresponding unit probability vector), **even allowing fractional witnesses**, all the mass must be on $`(i,f,a)`$. The negative color distribution must then be the unit mass at $`\sigma_{i,f}(a)`$. The same negative point works at $j$ precisely when

```math
\sigma_{i,f}(a)=\sigma_{j,f}(b).
```

Orient the two nonidentity edges out of zero. Put the first and second generators at $`(0,02),(0,04)`$ respectively and identity elsewhere. The two displays thus realize exactly the two actions of [the table](matching.md#matching-and-the-loops) on tied edges that really meet at shared target vertices. They have identical pure marginal choices on the tested incidences and identical cycle types for every closed walk. The section counts are two and zero. Replacing just the color readout by identity makes the count six. If all probability vectors are allowed as marks, the same calculation transports distributions by permutations. The uniform distribution is always a section.

More generally, to realize arbitrary **nonempty relations** on these edges, allot a common palette at least as large as the largest relation and enough cube coordinates for it. List each relation surjectively by palette entries, repeating pairs if needed. Use identity color projections and mark $`(k,f,c)`$ by the appropriate endpoint label of the listed pair when $k$ is incident to $f$, arbitrarily otherwise. Read marks by averaging the corresponding unit vectors. A pure mark restricts the support of the common color distribution to entries bearing that label. A common distribution thus exists exactly for listed pairs. Here the reading of the mark can vary. Missing marginal labels are permitted. This argument uses explicit lists, with lift dimensions and inequalities linear in palette size plus $s$ for this fixed graph.

The six-color version has $12$ negative and $`180+2s`$ positive inequalities, free equations, $`O(s+1)`$ variables and nonzeros, and $`O((s+1)\log(s+2))`$ indexed bits. Both maps are fixed before prices. The target needs exactly $`s+4`$ scalar maxima, independent of these prescriptions. No randomness or accuracy loss is used. [pairs.py](pairs.py) with [check.py](check.py) compares the $180$ entries, tied pure relations and counts for both actions and identity. Run `python3 -B pairs.py` in this directory.

The [concurrent paired comparison](../scalar-filtration/paired.md) at `d24f9740a73a827dd0b79e3bae213ac0ee61a999` changes a relation between **two marked sides** at one price by changing the split of a matching box. Here one actual negative point is shared between **two different target endpoints**, and an additional label constraint spans different prices. Neither rule is a requirement on scalar output.
