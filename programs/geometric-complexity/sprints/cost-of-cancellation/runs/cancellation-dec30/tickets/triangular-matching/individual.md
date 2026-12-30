# A contracting comparison can be forced to have almost full ancestry by itself

**Candidate strengthening of [(4)–(7)](ancestors.md).** Fix an arbitrary [homogeneous scalar graph](faces.md) for perfect matching on $`K_N`$, $N$ even, with $G$ physical binary maxima. For each comparison $i$, let $`V_i`$ span the gradients of **all** full-dimensional linear pieces of its preactivation $`z_i`$ in the $`D=\binom N2`$ price coordinates. A physical comparison and all its proper ancestors supply at most one raw row each. Thus comparison $i$ has at least $`\dim V_i-1`$ **distinct proper ancestors** in this graph. No claim of independent ancestry across different $i$ is intended.

At polynomial $G$, for all sufficiently large $N$ and all but a vanishing fraction of matchings $M$, there is an open set of prices uniquely exposing $M$ on which **every** compatible resolution has

```math
\Omega\!\left(\frac{N^{1/4}}{\log^{3/2} N}\right)
\quad\text{distinct indices }i\text{ with }\quad
\lambda_i\lt0,\qquad \dim V_i\ge D-O(D/\log N). \qquad (17)
```

A separate choice of region forces at least one contracting index with $`\dim V_i\ge D-O(N\log^3 N)`$. One can require a height cutoff as well, with a trade in the number of indices below. For a moving facet, use (2) from [the common projection calculation](faces.md). In particular (17) gives a large cost for the proposed measure that sums individual ancestor counts over contracting comparisons on a **single invocation**. The resulting lower bound $`\Omega(N^{9/4}/\log^{3/2}N)`$ is for that sum only. Charging one physical gate once across every use precludes that multiplication.

## A random matching face avoids many given spaces

Choose an even $b\ge4$, and put

```math
p=\binom b2,\qquad l=\left\lfloor\frac{N}{128p}\right\rfloor,\qquad d_0=8192 Np\log(N(G+2)). \qquad (18)
```

Use $`d_0\le D`$ and $N$ sufficiently large. Embed a complete graph on $b$ branch vertices by replacing each edge with a path with $4l$ private internal vertices. Assign distinct labels uniformly to all positions. At most $`4lp+b\le N/16`$ positions are used. Pair all unused labels uniformly. Force this exterior pairing, forbidding every other edge outside the subdivision. This is an exposed face $F$ affine-isomorphic to perfect matching on $b$ labels by the two alternating path fillings in [the graph lemma](ancestors.md#finding-a-face-that-avoids-a-prescribed-space). Its direction space $`T_F`$ is contained in the span of the $p$ alternating path vectors. Each has entries $`+1,-1,+1,\ldots,+1`$ along its own path and zero elsewhere.

We prove that, except with probability at most $`2Gp[N(G+2)]^{-8}`$,

```math
T_F\cap V_i=\{0\}\quad\text{for every }i\text{ with }\dim V_i\le D-d_0. \qquad (19)
```

Fix one such space $V$ of codimension $d$ and one target path. We bound the probability that the path vector belongs to $V$ plus the span of the other path vectors. The proof has three steps.

### Independent edge images on unused labels

Fix a set $I$ of $d$ edges whose unit vectors have independent images modulo $V$. Such a set exists because all edge units span the ambient space. With probability at least $`1-\exp(-d/(4N))`$, at least $d/2$ of these edges have both endpoints still unused even after assigning the whole subdivision.

Indeed let $`a_v=\deg_I(v)/N\in[0,1]`$. For the set $B$ of used labels, the probability of containing any fixed $j$ of them is at most $`(1/16)^j`$. Expanding a product with nonnegative coefficients gives

```math
\mathbb E\exp\left(\sum_{v\in B}a_v\right)\le\prod_v\left(1+\frac{\exp(a_v)-1}{16}\right)\le\exp\left(\frac{2(\exp(1)-1)d}{16N}\right).
```

We used convexity on the unit interval and $`\sum_v a_v=2d/N`$. Losing more than $d/2$ edges requires $`\sum_{v\in B}a_v\gt d/(2N)`$. Exponential Markov proves the assertion. This controls every prefix of the assignment. We do **not** condition the following draws on this future event.

### Independent switches on one path

First assign all positions except the internal vertices of the target path. The other path vectors are now fixed. Reveal the target's internal vertices in consecutive groups of four. After assigning them one may independently swap the middle two in each group by a fair coin, preserving the unconditional law. For four labels $a,x,y,b'$ in order, the change in the alternating path vector, up to an overall sign, is

```math
e_{ax}+e_{yb'}-e_{ay}-e_{xb'}.
```

Indeed the middle edge is unchanged and both boundary vertices stay fixed. Changes add across groups.

On any set of $s\ge4$ unused labels such quadrangles span the kernel of the vertex degree map on the complete graph there. To see this, an annihilating vector $w$ has $`w_{ax}-w_{ay}`$ independent of the choice of $`a\notin\{x,y\}`$. Fix a reference label $r$. For $`x\ne r`$ call the common difference $`w_{ax}-w_{ar}`$ by $`c_x`$. Symmetry gives $`w_{ar}-c_a=w_{xr}-c_x`$ for distinct $`a,x\ne r`$. With this common constant $C$, $`w_{ax}=c_a+c_x+C`$ for all distinct labels upon setting $`c_r=0`$. These are exactly the sums of vertex potentials. Thus the quadrangle span has codimension at most $s$ on the unused edge space.

At each step work modulo $V$, all other path vectors and the previously revealed switch vectors. If at least $d/2$ independent edges remain unused at the start of this step, the quadrangle span has image dimension at least

```math
d/2-N-(p-1)-l\ge d/4.
```

The last inequality follows from (18). A uniform ordered quadruple therefore produces a new independent image with conditional probability at least $`d/(4D)`$. Indeed take a basis of at most $D$ quadrangles on the unused labels, permute their labels uniformly, and count members outside the current subspace. Every permutation still gives a spanning family, and each member separately has the law of a random quadrangle up to sign.

### From switch rank to probability

Let $R$ be the number of rank increases. Conditional on the positions before the extra fair swaps, the probability of membership of the target path vector in $V$ plus the other path span is at most $`2^{-R}`$. Fix all coins except those on an independent subset of the projected changes. At most one choice of the remaining coins can give membership. For the sequential bound, record an artificial success instead of a rank test whenever fewer than $d/2$ independent edges remain unused. Each step then discounts the expected value of the running power of $1/2$ by a factor at most $`1-d/(8D)`$. The artificial count agrees with $R$ except on the exceptional event in the first step. The membership probability is at most

```math
\exp(-d/(4N))+\exp(-ld/(8D))\le 2[N(G+2)]^{-8},
```

since $`l\ge N/(256p)`$. Union over paths and spaces proves (19). We can choose a different last path to analyze each failure event. No simultaneous independence between these events is used.

## Returning to the same invocation

Take a face satisfying (19). At a generic price exposing it, every comparison covered by (19) is strict or identically zero on a neighborhood, as in [the local slack argument](ancestors.md#local-slack-on-a-face). Call these comparisons stable. The same holds for any chosen additional indices made stable on a price section by the height argument below.

Use prices in this neighborhood to test the face. In the coordinates of the smaller complete graph, add a sufficiently small multiple of each test price on the first edge of each path. Every vertex in the face reads the prescribed score. The strict sign rule for a column from a subsequent refinement ensures that every negative term at a stable comparison vanishes on every such row. Hence **stable comparisons can be left out of the candidate set** $Z$ throughout [the proof of (13)](simultaneous.md#a-chain-that-records-distinct-comparisons). In detail, if their preactivations are zero on the section both row factors vanish. Otherwise every relevant column and test row has the same strict sign. Quiet rows need only keep the tied members of $Z$ tied. The two factors per gate and the conditional law of the free matching are unchanged. All perturbations stay within the stability neighborhood until the final move into an ambient open cell. That move preserves every previously strict sign. This proves the bound with $`\sqrt b`$ in place of $`\sqrt N`$, counting only indices with $`\dim V_i\gt D-d_0`$, if $`\log(G+2)\le c\sqrt b`$.

For polynomial $G$ take $b$ the largest even integer at most $`\sqrt N/\log N`$. Then $`d_0=O(D/\log N)`$. The face failure probability in (19) tends to zero. Conditional on a good face, only a fraction $`\exp(-\Omega(\sqrt b))`$ of the face matchings can lack a suitable cell. A uniform vertex of the random face before conditioning is a uniform matching by relabeling invariance. Therefore the fraction of original matchings lacking such a cell is bounded by the sum of these probabilities. This proves (17), including the common price for all the counted signs.

For the one-index conclusion choose even $`b=\Theta(\log N)`$ with a sufficiently large constant depending on the polynomial exponent. At the initial face use **all** odd-set rows on the $b$ labels. On columns having a witness with no negative coefficient at any unstable index, clip as above. They have nonnegative rank at most $2G$. In [(15)](simultaneous.md#the-rank-test-for-a-dense-row-set) take the entire row family of its prescribed size, with $m$ odd of order $b$ small enough that $`3m(k-3)+2k\le b`$. Now $`\mu_3`$ of the rectangle equals the column density $\rho$, so $`\rho\le(5/4)Gt\,2^{-\delta_0 m}=o(1)`$. For all other columns, any nearby ambient open cell realizing the column suffices. Equation (18) gives the sharper rank bound claimed.

For the height version, start with the larger $b$ used for (17). Before the chain, apply [the repeated random subdivision argument](ancestors.md#making-the-lower-levels-stable-too) inside this face for $H$ levels. It gives a smaller face with $b'$ labels whenever $`\log b\ge 2^H\log(2(l'+1)b')`$ for even $`b'\ge256(l'+1)`$, $`l'=\lceil\log_2(G+2)\rceil`$. If the retained size is larger, fix the excess labels in pairs. Comparisons up to height $H$ are strict or identically zero on the price section parallel to this final face. Use the inverse transpose price transfer on its affine hull, meaning that for a linear isomorphism $A$ from matching differences onto this direction space, choose section price $v$ solving $`A^{\mathsf T}v=u`$ on matching differences. This gives the same slacks, up to the positive perturbation scale. Now use the chain there. If $`\log(G+2)\le c\sqrt{b'}`$, the number above height $H$ with rank exceeding $`D-d_0`$ is $`\Omega(\sqrt{b'}/\log(G+2))`$. For polynomial $G$, one can take $`H=\lfloor(1-\eta)\log_2\log_2 N\rfloor`$ for any fixed $`0\lt\eta\lt1`$ with $b'$ larger than every fixed power of $`\log N`$. This last variant asserts existence of a price region. The smaller faces may depend on the graph, so the original vertex density is not inferred from this variant.

The argument is geometric and exact. It uses the rectangle lemma through (13) and does not require a procedure for computing a matching. It does not require the linkage theorem used in the first proof of the union bound. The high ranks measure the range of a function across open pieces. At the one common price, each such gate still has just one scalar value.

[Finite checks](switches.py) give exact ranks $`\binom s2-s`$ for the quadrangles on four through eight labels. In 120 fixed-seed tests of four independent swaps the largest atom of the projected path distribution was always at most $`2^{-R}`$. Run `python3 -B switches.py` here. These tests exercise the switch calculation. The probabilistic and geometric bounds are hand proofs.
