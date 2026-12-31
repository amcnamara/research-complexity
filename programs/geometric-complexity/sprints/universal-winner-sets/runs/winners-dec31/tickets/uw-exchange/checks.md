# Exchange tests, formal coverage and attribution

**Author evidence.** [Short cycle and simultaneous separation](cycle.md) · [Limit criterion and proof](limits.md). The proposed inference from overlapping lists to forced common optimizers or to equality at every larger tie fails. The structural cost lower bound for all admissible pairs remains open.

## Both inclusions can fail at the same limit

Use the [four independent tagged vectors](cycle.md#three-exchanges-that-defeat-stronger-conclusions) for $n=k=2$. Denote their coordinates by $`e_0,\ldots,e_3`$. Set $`T=\{0,1,2\}`$, $`b=3e_3-e_0-e_1-e_2`$, and use the limit scores $`p=(0,0,0,-1)`$. Take

```math
\begin{aligned}
q_0&=(1,-1/2,-1/2,0),\quad q_1=(0,-1,1,0),\quad q_2=-q_1,\\[0pt]
Q&=\mathrm{conv}\{q_0,q_1,q_2\}+[0,b],\\[0pt]
x&=e_0+q_0,\qquad y=(2,-3/4,-1/4,0).
\end{aligned}
```

In the finite generating set of $`U_2+Q`$ formed from all sums of generators (both endpoints of the segment), drop $x$ and insert $y$. Let $R$ be the resulting convex hull.

Write $`d_i=\max_j w(e_j)-w(e_i)`$. Suppose exactly two words win, both in $T$. If the omitted index $i$ is zero, $`e_0`$ loses. Otherwise $`q_0`$ loses to a point with coordinate $i$ equal to $-1$. Thus $x$ always loses. The excess of $y$ over the best word score is

```math
-2d_0+(3/4)d_1+(1/4)d_2 .
```

This is strictly below the support of the triangle in $Q$, which is zero for $i=0$ and $`d_i`$ otherwise. If word $3$ wins then $`w(b)=d_0+d_1+d_2\gt0`$, so $x$ loses to $x+b$. The same excess of $y$ is strictly below $w(b)$, and the triangle contains zero. Thus neither change alters any winning face for any eligible real price.

At $p$ the expected sum and actual face have unique coordinate-zero maxima $x$ and $y$ respectively, both at value two. Each excludes the other's maximizer. The expected support minus the actual support on these two faces is $`1/4`$ at $`(8,1,0,0)`$ and $`-1/4`$ at $`(8,-1,0,0)`$. Both differences survive adding $`\Delta_T+(-\Delta_T)`$ to each body. Along the three visits from [the cycle](cycle.md), this common term separates the optimizers by its negative simplex and permits both word decompositions by its positive simplex. Thus these adverse effects can occur together.

## The endpoint slices alone do not suffice

Use one extra transverse coordinate in the same published ambient space, for example the never occupied residue $4$ modulo $5$. Write a point as $`(u,z)`$ with four coefficients $u$ as above, scalar $z$, and a score as $`(w,\eta)`$. All word vectors and $b$ have last coordinate zero. At the limit $`(p,0)`$ compare the two negative faces

```math
B_0=\mathrm{conv}\{(0,0),(0,2)\},\qquad
B_1=\mathrm{conv}(B_0\cup\{(e_0-e_1,1)\}).
```

Use $`Q_i=B_i+[0,b]`$ and begin at $`U_2+Q_i`$. Both projections on $z$ are $[0,2]$ with the same singleton endpoint slices. Every slice of $`B_0`$ is a point, so [Section 3](limits.md#3-one-extra-winner) forces equality there for every admissible pair with that negative face. The slice of $`B_1`$ at one is a nontrivial segment, incompatible with a translated nonnegative multiple of a triangle.

Add the point $`((1/4,-3/4,3/2,0),1)`$ to the positive generators in the second case. It wins at the limit outside the expected sum, whose coordinate two is at most one. To see why it loses at every eligible price, subtract the best word score and $`\eta`$ from its score, leaving

```math
-(1/4)d_0+(3/4)d_1-(3/2)d_2 .
```

The segment $`B_0`$ alone supplies at least $`\eta`$. When word $3$ wins, the extra available $w(b)$ strictly exceeds the display. With both winners in $T$ the display is negative unless the omitted word is $1$, when $`(e_0-e_1,1)`$ supplies $`\eta+d_1`$. The point therefore loses strictly in all cases. The identical change with $`B_0`$ fails already at $`((0,-1,0,-2),0)`$.

## Replay and proof boundary

[Guard.lean](Guard.lean) verifies the convex-hull step of [Section 2](limits.md#2-why-2-is-the-full-local-requirement-under-redesign). The level set of a hull at any upper bound is the hull of that level set on the original generators. For $X=R$, the proposed replacement $K$ and $Z=R+V$, use their support values for $r,k,z$ in `guard`. The two cases are agreement of the first two exposed faces and supports, or the outside-vertex bound with anchor score $t$ and dilation $m$. The lemma gives the level equality for the two hulls at the old maximum and bounds the new term. That level is attained because the old face is nonempty. It includes equality of both contributions in a tie. The geometric premises and lift charge are hand arguments. The two declarations about hulls use only `propext`, `Classical.choice` and `Quot.sound`. The four complementary Lean checks and their premises are recorded in [Section 6](limits.md#6-verification-and-scope).

In addition to the commands there, run

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-exchange
python3 -B "$d/slices.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guard.lean")
node graph/github_math.cjs "$d/checks.md"
```

The [additional exact replay](slices.py) covers 588 eligible scores with signed transverse prices, the endpoint comparison and 180 tests of the simultaneous loss of both inclusions, including the two signed support gaps after padding. These finite checks use rational arithmetic. They do not establish the quantified results on their own.

## Prior results and costs

* **Residues.** Eppstein, Goodrich and Hirschberg, [SIAM J. Comput. 36 (2007), Lemma 1 and Theorem 1](https://ics.uci.edu/`dhirschb/pubs/cgta.pdf#page=3) ([journal](https://doi.org/10.1137/050631847), [preprint](https://arxiv.org/abs/cs/0505048)), give disjunctness by products of coprime moduli. Their sieve count $`O(d^2\log^2 N/(\log d+\log\log N))`$ is $`O(n^4/\log n)`$ tests at $`N=2^n`$, $d=k+1$. The [sprint](../../../../TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists) fixes a different prime schedule and appends bits to each bucket, giving $`O(n^5\log(n+1))`$ displayed coordinates by the usual prime growth bound. The only exposure input needed here is the elementary collision count. Neither count prices inequalities after cancellation.
* **Boolean powers.** Maksimenko, [2013 original, Theorems 8–9 and Corollary 10](https://www.mathnet.ru/links/06d668de12bc234021574a2f99447609/fpm1501.pdf) ([2014 translation](https://doi.org/10.1007/s10958-014-2171-x)), gives neighborliness through $`p+\lfloor p/2\rfloor`$ for Boolean powers of degree $p$ and embeds even powers as faces of Boolean quadric polytopes. Using that sufficient bound on $n$ bits to reach $k+1$ needs degree of order $n$, with exponentially many monomials in that display. The fixed-neighborliness consequence in the corollary does not itself supply the growing parameters here. This comparison makes no claim of optimal degree.
* **Random binary polytopes.** Mendelson, Pajor and Tomczak-Jaegermann, [13 June 2005, v1, Theorem C](https://arxiv.org/pdf/math/0506239v1#page=5) ([2007 publication](https://doi.org/10.1007/s00039-007-0618-7)), give random sign polytopes with neighborliness up to $`cD/\log(c'N/D)`$ using their strict “fewer than” convention. Take $`N=2^n`$, $`D=\lceil Cn^2\rceil`$ for a sufficiently large constant and ask for $k+2$ in their convention. An affine change converts signs to bits. Thus even growing Boolean neighborliness at polynomial dimension has antecedents. The theorem does not prescribe these tagged coordinates, two cancelling summands or the common cost.
* **Cancellation and lifts.** [PIN, Sections 1–3](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md) and [positive padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `c196584f8e55e25da36f050f5be18122e70b62f2` are the prior obstructions. PIN gives a better cost for separating incomparable positive faces than the elementary two-row proof here. That proof is enough for the polynomial-overhead conclusion without the sorting-network bound. The hull cost is the standard Balas disjunctive bound, [Theorem 2.1 in this account](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=15), with the zero-weight argument included in Section 2. No computational compilation theorem or class assumption is an input.

**Search scope and priority.** On 31 December 2026 the local history and programs searches included common optimizers, incomparable faces, padding, barycentric subdivision, enlarged faces and fiber minima. Semantic retrieval was available on some queries, with stale-vector fallback on others. The academic index reported S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026 and arXiv changes through 29 December. Reference and citation checks for the group-testing paper by DOI and preprint resolved the same corpus item. Coverage was partial, including empty reference sets. The Maksimenko title appeared in updates with no resolved S2 citation neighborhood in the DOI lookup. Crossref supplied a reference to [ordinary extension lower bounds](https://arxiv.org/abs/1111.0837). The random-polytope preprint and journal lookups also had incomplete linkage. The primary statements above were checked in the cited accessible editions. Translation and later edition equivalence were not independently verified. Searches on prescribed faces, partial support data, Minkowski summands and neighborliness give no priority verdict. The claims for assessment here are the exact freedom at a chosen positive face, the slice criterion and the [simultaneous failure of both inclusions on selected closed cones](closed.md). The assignment has no independent review in this evidence.
