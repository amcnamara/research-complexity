# A supported Gram criterion preserving every edge cap

MIX · i20-mix-cappedgraph · Start `125367664` · Hand proof using the [unrestricted graph theorem](i20-mix-gram-full.md) at `942dfa98f` and [its independent check](i20-check-completion.md) at `cf6ba9129`.

## Decision

Let $`P=p^{\otimes n}`$ for a fixed positive nonproduct probability table on two signs, with $`\log p(x,y)=c+hx+ky+Jxy`$. Thus $`J\ne0`$. A single label drawn before generating the visible signs chooses a Gibbs law $Q$ with arbitrary unary fields and interactions only across distinct adjacent pairs in a prescribed graph shared across labels. Every distinct cross coefficient in the combined log score has magnitude at most $`a_n`$. No within-pair edges or further hidden variables are allowed. Use natural logs, free sampling randomness, and fixed whole-word TV tolerance $`0\lt\epsilon\lt1`$. All following conclusions also hold with nonnegative **edge-specific** caps $`a_{ij}`$ shared across labels, including zero for nonedges. Each cap applies to all four scalar cross coefficients on an edge.

The following are equivalent along every graph and cap sequence.

1. A mixture of $`\exp(o(n))`$ components attains the TV tolerance.
2. Some single component per size satisfies $`-\log\mathcal A(P,Q)=o(n)`$ for affinity $`\mathcal A(P,Q)=\sum_w\sqrt{P(w)Q(w)}`$.
3. There exist real positive semidefinite matrices $G$ satisfying

```math
 G_{ii}=1,\qquad |G_{ij}|\le a_{ij}/|J|\ (i\ne j),\qquad\space
 \log\det(I+G)=o(n). \qquad (1)
```

4. A mixture of $`\exp(o(n))`$ components attains vanishing uniform relative error.

In particular, if the minimum normalized log determinant is bounded below by a positive constant, the required count is exponential. Indeed, a subsequence violating this lower bound on count would yield (1) along that subsequence. Limits of positive components respecting the caps preserve the implication by positive approximation in affinity at each size.

For 1 to 2 use $`1-\mathrm{TV}\le\mathcal A`$ and bound mixture affinity by the largest affinity times the square root of label count. For 3 to 4 use [Gaussian quadrature](i20-synth-gram.md#a-pointwise-finite-mixture) at `3230bd9e5`, [checked](i20-check-gram.md) at `97ce80085`. In the component field score the cross term is exactly

```math
 -|J|G_{ij}(x_i+\mathrm{sign}(J)y_i)(x_j+\mathrm{sign}(J)y_j).
```

Every coefficient meets the prescribed cap and the diagonal cancels the target's within-pair interaction, including at cap equality. The discretization preserves this formula. The last condition implies the first.

## Necessity

The point of the argument is that a supported matrix with small log determinant obtained by **some** means need not obey the desired caps. Instead we track the entries of the actual certificates in the checked proof. We may even set $`a_{ij}`$ to the largest magnitude of the four actual cross coefficients of the positive component in condition 2.

Write $A$ for the symmetric matrix of cross coefficients of $`\log Q`$ in the convention $`w^\mathsf T A w/2`$ on the $2n$ individual signs. It has zero diagonal blocks. Taking any section by fixing exterior pairs keeps the remaining coefficients exactly. No cap applies to the resulting unary terms.

The [large-scale proof](i20-mix-gram-full.md#extracting-the-certificate) uses $`e(G)=\mathrm{tr}(G(I+G)^{-1})`$. On unit Gram matrices $`e(G)=o(n)`$ is equivalent to the log determinant conclusion by splitting eigenvalues at one and applying concavity to the large eigenvalues of total sum at most $n$. Both costs add on direct sums. We may therefore delete interactions between the constructed groups. This replaces entries by zero and respects every cap.

### Large spectral scales

Apply the comparison and nested-scale accounting of `942dfa98f` through inequality (7), **before** normalizing the matrices. In the notation of that proof take the fixed bottom scale $B$ also at least $`4|J|`$. This only helps the term proportional to $`1/B`$ in the discard bound. The terminal upper spectral bound is still a fixed constant.

At each scale $`\tau\ge B`$ the extracted group uses one coordinate per selected pair with price $`h_i\ge\tau/4`$. Before normalization its positive matrix is the corresponding principal restriction of

```math
 \mathrm{diag}(h)+\delta\tau I-A.
```

Here $A$ denotes the current principal matrix and $`\delta\gt0`$ is the comparison slack. Its diagonal entries are at least $`|J|`$. Its distinct entries are negated original cross coefficients. Normalizing by diagonal congruence divides each by at least $`|J|`$ in magnitude. This proves the cap in (1) on every such group without altering the cost bound $`5r_\tau+4\delta m_\tau`$ of the parent, where $`r_\tau`$ is the removed spectral rank and $`m_\tau`$ the group size. The comparison walks and their signed tests are variational inequalities and impose no cap on auxiliary trial distributions.

### Bounded upper spectrum at the terminal group

The terminal group of sublinear size can be assigned identity. Along any subsequence where the size is at least a fixed fraction of $n$, take an exterior section of the **original** component of affinity at least the original value to the restricted product. This uses the weighted average of section affinities with exterior geometric weights of total at most one. Relabel the terminal size $m$. Its upper spectral bound on $A$ is fixed.

Use the [terminal proof](i20-mix-gram.md#repair-the-matrix-without-losing-exact-zeros) at `cf52d0f8f` through the estimate on the nuclear norm of $W$. More precisely let $`A'`$ be the interaction matrix of $`\log(Q/P)`$ after the preliminary deletions of $`o(m)`$ pairs by conditioning. Its within-pair entries are $`-J`$, while cross entries are unchanged. The cited proof, [checked independently](i20-check-completion.md), supplies

```math
 \Delta-A'=H-W,\qquad H\succeq0,\qquad\space
 \mathrm{rank}(H)=o(m),\quad\|W\|_*=o(m),\quad W\preceq C I.
```

Here $`\Delta`$ is the scalar diagonal of $H$, $W$ has scalar diagonal zero, $C$ is fixed and the star denotes nuclear norm. In particular $`H_{i1,i2}=J+W_{i1,i2}`$ for the two signs of each remaining pair $i$. A matrix swapping the two signs with the sign of $`W_{i1,i2}`$ on each block is a contraction. Trace duality yields $`2\sum_i|W_{i1,i2}|\le\|W\|_*`$.

Choose the coordinate with **larger diagonal** in $H$ on each pair, with diagonal value $`d_i`$. Testing positivity against the two sum and difference vectors gives $`d_i\ge|J+W_{i1,i2}|`$. Use the extra diagonal

```math
 u_i=(|J|-d_i)_+\le |W_{i1,i2}|,\qquad \sum_i u_i=o(m). \qquad (2)
```

This is stronger for cap preservation than selecting an arbitrary coordinate with a fixed positive lower bound on its price.

We give the rest using the [elementary principal restriction argument](i20-check-completion.md) in `cf6ba9129`. On the selected coordinates compress the original positive part of $W$ divided by $C$. This is a positive contraction of trace $`o(m)`$. Given fixed small $`\alpha\gt0`$, the cited resolvent deletion estimate partitions all but at most $`\alpha m`$ indices into boundedly many groups, at fixed $`\alpha`$, with compression norm at most $`3\alpha`$ on each for large $m$. In detail each extraction from $`N\ge\alpha m`$ available indices keeps $`\lfloor\alpha N\rfloor`$ with norm at most $`2\alpha+o(1)`$, leaving the rest available for the next extraction.

On each group $U$ take

```math
 Z_U=(\Delta-A')_{UU}+\mathrm{diag}(u_i:i\in U)+3C\alpha I\space
     =H_{UU}+\left(\mathrm{diag}(u_i:i\in U)+3C\alpha I-W_{UU}\right).
```

Both summands on the right are positive semidefinite. The first has rank $`o(m)`$ across the bounded number of groups. The second has total trace at most $`o(m)+3C\alpha m`$ by (2). The left side shows that each off-diagonal entry equals a negated original cross coefficient. Every diagonal is at least $`|J|`$, so the unit normalization meets (1) exactly, even for arbitrarily small positive caps or zeros. The trace of the normalized second summand grows by a factor of at most $`1/|J|`$, while the rank of the first cannot increase. The effective cost $e$ is at most that rank plus that trace by compression to the kernel of the first summand.

Give the discarded indices separate orthogonal directions. The terminal cost is at most $`(1+3C/|J|)\alpha m+o(m)`$. Taking $`\alpha`$ arbitrarily small proves sublinear minimum cost with every cap respected. This argument avoids assuming a relative error bound on entries of $W$ compared with the caps. Only diagonal corrections use its total error.

### Returning to the whole graph

Use the parameter order of [the original extraction](i20-mix-gram-full.md#extracting-the-certificate). At any fixed desired accuracy the large groups and discarded pairs cost at most that accuracy times the starting size plus a sublinear error. The terminal group also has sublinear minimum cost, by the preceding subsequence argument. The proof extracts at least a fixed positive fraction from each uniform activation of the target. A fixed finite number of rounds with fresh exterior conditioning leaves an arbitrarily small fraction for identity directions. At every round the sections keep the original cross coefficients, and direct sums meet all caps. Taking the accuracy arbitrarily small proves 2 to 3.

## Stress tests

### Unequal degrees and fragmentation

Let $`c_{ij}=\min(1,a_{ij}/|J|)`$ for distinct vertices. On any induced set $U$ the [local Jensen bound](i20-synth-frames.md#a-local-lower-bound) at `264764470` gives

```math
 \log\det(I+G)\ge\sum_{i\in U}
 f\left(1+\sum_{j\in U\setminus\{i\}} c_{ij}^2\right),\space
 \qquad f(t)=\log(1+t)/t .
```

Indeed on the principal Gram the spectral weights at each row are eigenvalue times squared eigenvector coordinate. They sum to one and have mean equal to the squared row norm. The integral $`f(t)=\int_0^1 (1+ut)^{-1}\,du`$ gives convexity and monotonic decrease. Apply Jensen and interlacing. Thus even after cutting down to a linear-sized subset, the internal sum of squared caps must diverge in vertex probability for subexponential cost. This agrees with the [direct affinity obstruction](i20-mix-strength.md#stress-test-with-strong-exceptions) of `0b69a5f69`, [checked](i20-check-strength.md) at `757dd72ae`.

On a disjoint union of cliques with common cap $`a_n`$, let $`c_n=\min(1,a_n/|J|)`$ and $`S_n`$ be the size of the clique of a uniformly sampled vertex. Combining the lower bound and [the direct-sum real frames](i20-synth-frames.md#real-frames-for-every-size) gives the exact criterion $`c_n\sqrt{S_n}\to\infty`$ in probability for arbitrary visible mixtures. On a complete graph this recovers the known $`\sqrt n a_n\to\infty`$ condition. On one clique of size $`k^2`$ and $k$ cliques of size $k$, take $`c_n=k^{-1/2}`$. Here $`n=2k^2`$, and the complete-graph condition holds. Yet half the vertices have $`c_n\sqrt{S_n}=1`$, forcing exponential count. Without the cap, the all-ones clique matrices have sublinear total log determinant.

### Bounded clique number and vanishing cap

A cap decreasing as a fixed power of the size can coexist with a linear clique cover number. We strengthen [SYNTH's tensor example](i20-synth-gram.md#bounded-cliques-beyond-the-partition-construction) by deleting close pairs too. The base parameters appear in [Alon and Szegedy, introduction](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=1).

Take the 24 unit directions in four dimensions from vectors with one, two or four nonzero entries equal to signs, up to common sign. The finite check below gives maximum squared inner product $`1/2`$ between distinct directions and, in the nonorthogonality graph, 96 maximal cliques of size five and 32 of size three. Choose $`N=\lfloor b^t\rfloor`$ independent uniform words of length $t$ over these directions, with $`b=4.01`$. Represent a word by its unit tensor product in dimension $`4^t`$, again taking nonorthogonality as adjacency.

For 18 indices to form a clique their letters must lie in one maximal clique at every coordinate. The expected number of such index sets is at most

```math
 \left[96(5b/24)^{18}+32(3b/24)^{18}\right]^t\lt3.78^t.
```

Also the expected number of distinct index pairs with Hamming distance at most $`t/20`$ is bounded by

```math
 \frac{b^{2t}}{24^t}\sum_{j\le t/20}\binom {t}{j}23^j\space
 \ \le\ \left(\frac{2 b^2\,23^{1/20}}{24}\right)^t\lt2^t.
```

Take a realization with the combined number at most the sum of these bounds. Delete one vertex from each obstruction still present. The remaining size $n$ is asymptotic to $`b^t`$, the clique number is at most 17 and every distinct tensor inner product has magnitude at most $`2^{-t/40}`$. Therefore (1) holds with $`a_n=|J|n^{-\gamma}`$ for $`\gamma=\log 2/(40\log b)`$, since $`n\le b^t`$ and rank $`4^t=o(n)`$. One may realize all sufficiently large sizes by restriction using the first $t$ whose guaranteed survivor count reaches the requested size. Such $`b^t`$ is at most a constant times that size. Every clique partition still needs at least $`n/17`$ parts.

## Verification boundary

[Lean](i20-mix-cappedgraph.lean) checks `CappedGraph.bump` for (2) and `CappedGraph.normalize` for the exact normalized entry bound. Lean 4.19.0 with prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at `lean --trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and matrix arguments use the cited parent proofs and handwritten deductions. Independent review of this extension and priority are open.

Run `python3.13 -B metrics/information-dec20/i20-mix-cappedgraph.py`. The [exact checks](i20-mix-cappedgraph.py) enumerate the finite direction graph by pivoted clique search and check both deletion bases by rational arithmetic. Two matrix controls at 20 signed settings down to cap $`2^{-1200}`$ show why the diagonal matters. With block diagonals $`1/4,8`$ and within entry of magnitude one, choosing the smaller coordinate can quadruple the cap after normalization. With both diagonals $`1-\eta`$ and within error of magnitude $`\eta`$, even the larger coordinate may miss the exact cap before the bump in (2). These are tests of the normalization algebra and do not assert that these finite matrices arise as asymptotic Gibbs witnesses.

This characterizes subexponential size on prescribed graphs. It leaves the exact resource rate for general graphs and polynomial feasibility beyond complete graphs open. No class obligation changes.
