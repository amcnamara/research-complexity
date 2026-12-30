# What if the witness can choose a different price region?

The [individual comparison bound](individual.md) selects a price after seeing the graph. Here is a different guarantee for an adversary who can choose even an arbitrary representation of each vertex by real coefficient differences.

Fix one exact homogeneous graph for complete perfect matching support as in [the scalar model](faces.md), with polynomially many physical comparisons $G$ and $N$ even labels. For all but an $`\exp(-\Omega(N))`$ fraction of matchings $M$, **every** vector $d$ with $`M=v_0+\sum_i d_i v_i`$ satisfies

```math
\dim\left(\sum_{i:\,\min(d_i,\lambda_i-d_i)\lt0} V_i\right)
\ \ge\ \Omega\left(\frac{N}{\log(G+N)}\right),\qquad \lambda=c+A^{\mathsf T}d. \qquad (20)
```

Here $`V_i`$ is the span of the gradients of all linear pieces of $`z_i`$ on full-dimensional cells. The sum means the span of the union. For a synchronized vertex witness this counts the rank reaching the entire set of actually contracting gates. There is no generic-price requirement and no sign condition on $d$. The observation in [the individual bound](individual.md) about physical ancestors applies to the union as well, charging each comparison at most once.

## Few possible spaces

Suppose the dimension in (20) is at most $`r=\lfloor\kappa N/\log(G+N)\rfloor`$, for a small absolute constant $`\kappa\gt0`$. Call this space $S$. We can determine it by at most $r$ gate labels, greedily adjoining a space that increases the dimension. There are at most $`(G+1)^r`$ possibilities. At a price perpendicular to $S$ all preactivations with negative legs vanish, by homogeneity and continuity. Thus at any such common prices and columns belonging to this $S$, equation (3) in [the slack proof](faces.md) can be clipped to $2G$ nonnegative factors.

It would be insufficient to assign arbitrary corrections to $r$ pivot edges to make prices perpendicular to $S$. Such corrections might increase the support. Instead we use degree shifts and nonpositive corrections on a fixed list of unused edges.

## The cone of allowed corrections

Write $W$ for the kernel of the unsigned vertex degree map, $`L=S\cap W`$, and $`p_e`$ for the orthogonal projection of edge unit vector $`\mathbf{e}_e`$ to $L$. For a matching $M$ put

```math
K=\mathop{\mathrm{cone}}\nolimits\{p_e:e\notin M\},\qquad
K^\circ=\{z\in L:z_e\le0\text{ for }e\notin M\}.
```

Every polar vector has nonnegative entries on $M$ by the zero degree equations. Each nonzero incidence touches a vertex whose matched edge is positive. Let $J$ be the union of all these positive matched edges. One polar vector has exactly $J$ as its positive set, by summing a finite list of witnesses. This includes the empty case by taking zero.

For any fixed $`0\lt\alpha\lt1/8`$, outside a fraction $`\exp(-\Omega(N\log N))`$ of matchings we have $`|J|\lt\alpha N`$ simultaneously for all the spaces $S$ under consideration. Indeed, in a fixed $L$ of dimension at most $r$ there are at most $`(D+1)^{r+1}`$ possible positive sets, $`D=\binom N2`$. Shift the threshold from zero to a smaller positive number than every positive entry and treat the threshold as one extra variable. Open regions of $D$ hyperplanes in dimension $r+1$ number at most $`\sum_{j=0}^{r+1}\binom Dj`$ by adding hyperplanes one at a time and counting the regions cut on each added hyperplane. The threshold trick includes zeros on the nonpositive side. A prescribed set of at least $`\alpha N`$ edges lies in a uniform matching with probability at most $`(2/N)^{\lceil\alpha N\rceil}`$ for large $N$, by fixing the first $`\lceil\alpha N\rceil`$ disjoint edges successively. Nondisjoint sets have probability zero. Union over positive sets and spaces costs only $`\exp(O(N))`$.

All $`p_e`$ whose endpoints avoid $J$ lie in the lineality space $`K\cap(-K)`$. Indeed all polar vectors vanish there and the finitely generated cone is closed, so separation gives both signs. There is a list $H$ of at most $2r$ edges outside $M$ whose projected vectors generate this lineality space as a **nonnegative** cone. Every generator used with positive coefficient to express a lineality vector belongs to the lineality space, since its negative can be expressed using the other generators and the negative of that vector. Choose a basis of $h\le r$ such generators, then express the negative of their sum with at most $h$ generators by dropping linear dependences from any nonnegative representation. The resulting cone contains both signs of each basis vector.

## One correction for a whole group of columns

Take $C$ to be the endpoints of $J$ and all endpoints of $H$, closed under taking their partners in $M$. Then $`|C|\le2\alpha N+8r`$. Group the nonexceptional columns by $`(S,C,H)`$. We do not record their exterior pairing. In one group the remaining $`n=N-|C|`$ labels are matched among themselves. For each odd subset $U$ there, $`\sum_{e\in E(U)}p_e`$ lies in the nonnegative span of the $`p_e`$ for $`e\in H`$. This relation is common to the group. Choose $`a_e\ge0`$ giving

```math
w=\mathbf1_{E(U)}-\sum_{e\in H}a_e \mathbf{e}_e \ \in\ L^\perp=S^\perp+W^\perp.
```

Since the subtracted prices are nonnegative penalties on edges wholly inside $C$, the support cannot exceed the old odd-set bound. Equality is attained by matching the remaining labels optimally for $U$ and taking the pairing of $C$ from any group member, which avoids $H$. All group members themselves avoid the penalty. Thus the slack across the group is **exactly** (9) on their restricted matchings. Subtract a vector of $`W^\perp`$ to put $w$ in $`S^\perp`$. This adds a common constant to every perfect matching score and leaves the slack unchanged. Consequently all odd-set rows against this group's restricted matchings have nonnegative rank at most $2G$ by the first section.

By [(14)–(15)](simultaneous.md#the-rank-test-for-a-dense-row-set), taking all rows of the prescribed size with the odd auxiliary parameter $m$ proportional to $n$ and $`3m(k-3)+2k\le n`$, the restricted column density is at most $`\exp(-c_0 N)`$ for some absolute $`c_0\gt0`$. Here $n\ge N/2$ for large $N$, $G$ is polynomial and the left side of (15) equals the density itself. The density of the original group is no larger, since conditional on $C$ being closed under a uniform matching the complement is matched uniformly.

For large $N$ the number of groups is at most

```math
(G+1)^r(D+1)^{2r}\sum_{j\le3\alpha N}\binom Nj\le\exp\big((6\kappa+H(3\alpha))N\big),
```

where $H(x)=-x\log x-(1-x)\log(1-x)$ here denotes binary entropy in nats. The binomial bound follows by weighting each term by $`(3\alpha)^j(1-3\alpha)^{N-j}`$. Choose $\alpha$ and $\kappa$ sufficiently small compared with $`c_0`$. Adding the earlier exceptional fraction proves (20).

This hand proof uses the rectangle bound, elementary linear separation and the single column identity. It supplies a smaller rank than (17) in exchange for the universal witness quantifier. A single cheap exceptional vertex is consistent with it. Arbitrary masks producing points outside the matching polytope give no vertex columns and are outside its scope.
