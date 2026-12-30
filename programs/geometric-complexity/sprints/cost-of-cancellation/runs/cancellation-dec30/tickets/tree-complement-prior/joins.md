# Splitting the edge prices between two inputs

Use the [same three polytopes](paths.md) $`P+Q=R=\Pi_m`$ on $`K_N`$, $`m=\binom N2`$. This is a test of how values depend on two groups of prices. The groups can be chosen by the designer. Both are inputs, unlike in a slack matrix with prices against fixed points.

**Candidate.** Color the edges red and blue with class sizes differing by at most one. Rows select any red edges, columns any blue edges. Write $F$ for their union. Give present edges price zero, absent edges price $`-1`$. For a polytope $X$ form the real matrix

```math
 M_X(F)=-h_X(-\mathbf1_{E\setminus F})
       =\min_{x\in X} x(E\setminus F).
```

For each of $`X=P,Q`$, the best balanced split satisfies

```math
 \min_{\mathrm{split}}\ln\mathrm{rank}_{\mathbb R} M_X
 =\frac{N}{\sqrt2}\big(\ln N-\ln\ln N\big)+O(N).
 \qquad (1)
```

Yet $`\mathrm{rank}\, M_R\le3`$ for **every** split. For a completely redesigned pair $`P+Q'=R'`$ at least one of its two tables has at least half the rank of $`M_P`$ on the same split. In fact the minimum of the log of the larger rank, over splits and pairs, also has expansion (1), since $`Q'=\{0\}`$ is allowed. All objectives here retain all ties. No winning representatives are chosen.

**Prior tools.** [Hajnal, Maass and Turán, STOC 1988, Theorems 2 and 10](https://igi-web.tugraz.at/PDF/38.pdf#page=2) ([DOI](https://doi.org/10.1145/62212.62228)) use the rank of the indicator of a connected partition join and the regularity lemma for order $`N\log N`$ deterministic communication of connectivity under balanced edge splits. They credit the indicator rank to Dowling and Wilson. [Mattila and Haukkanen, v1, Theorems 7.1–7.3](https://arxiv.org/pdf/1110.4954v1#page=10) treat the general join matrix factorization and rank on join-closed sets. The changes here are the **number** of components, a quantitative construction for arbitrary balanced colors retaining two terms in the logarithm, and transfer to the negative complement by a rank-three correction. These are comparisons, with priority open.

## The two value formulas

If $`c(F)`$ counts components including isolated vertices, a spanning forest extends to a tree, and any tree needs at least $`c(F)-1`$ edges joining the components. Thus

```math
 M_P(F)=c(F)-1,\qquad M_R(F)=\binom{m-|F|+1}{2},\qquad M_Q=M_R-M_P .
```

The quadratic in row and column cardinalities has rank at most three. For the upper bound, put all red edges in a clique on the fewest possible vertices, $`b=N/\sqrt2+O(1)`$. Only the red component partition on those vertices matters to the first table. There are at most $`B_b`$ rows up to equality, where $`B_b`$ is the Bell number. Since $`\sum_j B_j x^j/j!=\exp(e^x-1)`$ by grouping labeled elements into nonempty blocks, taking $`x=\ln b`$ gives $`B_b\le b!e^{b-1}/(\ln b)^b`$. This suffices for both upper bounds.

## Partition coefficients

Write $`a_1=1`$ and $`a_j=(-1)^j(j-2)!`$ for $`j\ge2`$. For any partition $`\pi`$ with $c$ blocks,

```math
 c=\sum_{\tau\ \mathrm{coarser\ than\ or\ equal\ to}\ \pi} a_{|\tau|}.
 \qquad (2)
```

Here $`|\tau|`$ counts blocks. For $`c=1`$ this holds directly. Adding one more object to the $c$ objects being partitioned replaces each weight $`a_j`$ by $`j a_j+a_{j+1}`$. This equals $`a_j`$ for $`j\ge2`$ and increases by one for the unique one-block partition. This proves (2).

Let $`\mathcal L`$ be any nonempty family of partitions of one set closed under all coarsenings. The matrix counting blocks in the join of two members is

```math
 J_{\pi\sigma}=|\pi\vee\sigma|,\qquad
 J=Z\,\mathrm{diag}(a_{|\tau|})Z^\top,\qquad
 Z_{\pi\tau}=\mathbf1[\pi\text{ refines }\tau].
```

Indeed a common coarsening is exactly a coarsening of the join. Listing from fine to coarse makes $Z$ unit upper triangular, and every diagonal weight is nonzero. Thus $J$ has full real rank. Subtracting the all-ones matrix merely zeros the one-block weight.

**Consequence for coordinate simplices.** This is also a direct specialization of [Ardila, Benedetti and Doker, v3, Propositions 2.4–2.5 and Theorem 2.6](https://arxiv.org/pdf/0810.3947v3#page=3) ([article](https://doi.org/10.1007/s00454-009-9232-9)). For a nonempty edge set $A$, the simplex spanned by its coordinate units has table $`\mathbf1[A\subseteq E\setminus F]`$. On all absent sets these form the nonempty columns of the subset incidence matrix, hence are linearly independent. A partition $`\tau`$ coarsens the components exactly when every crossing edge of $`\tau`$ is absent. Different nontrivial partitions have different crossing sets. Thus $P$ has $`B_N-1`$ nonzero signed coefficients, given by (2) for $`j\ge2`$. For $`N\ge4`$ each crossing set has at least $`N-1\ge3`$ edges, so $R$, with only singleton and pair coefficients, leaves all these coefficients negated in $Q$.

In particular a decomposition into positive sums of coordinate simplices and translations cannot give $Q$, already at a two-block cut. Even with arbitrary signed reuse, a linear combination of coordinate maxima and affine prices giving the scalar difference needs each of the $`B_N-1`$ multicut maxima. This counts distinct subset outputs, independent of repeats. It applies to binary maxima building unions of subsets when each physical gate returns one such maximum. It makes no assertion for a general maximum of affine combinations.

## Realizing a large join matrix for every balanced split

All estimates below are for sufficiently large $N$. Set $`k=\lfloor N/\ln N\rfloor`$ and $`b_0=\lfloor N/\sqrt2\rfloor`$. We will use $k$ distinguished labels, called anchors. Each anchor consists of a few vertices connected by fixed present edges. Other vertices will have many possible attachments to the anchors, independently for each color.

**1. Count vertices with both colors.** Let $`d_v`$ be the smaller color degree at $v$, with values sorted $`d_1\ge\cdots\ge d_N`$. For $`0\le s\le N/16`$, the sets $X,Y$ of red and blue degree at most $s$, respectively, are disjoint. Every edge across them uses one of these small degrees, so $`|X||Y|\le s(|X|+|Y|)`$ and the smaller set has size at most $`2s`$. The red edge count gives

```math
 N(N-1)/4-1\le (N-|X|)^2/2+Ns .
```

Taking the square root gives $`N-|X|\ge N/\sqrt2-3(s+1)`$, and likewise for $Y$. At least $`N/\sqrt2-5(s+1)`$ vertices have $`d_v\gt s`$. In particular, for $`i\le b_0-160k`$, taking $`s=\lfloor(b_0-i)/20\rfloor`$ gives $`d_i\ge(b_0-i)/20\ge8k`$. Use these vertices provisionally.

**2. Many choices per vertex.** Select $k$ disjoint ordered pairs of vertices uniformly without replacement, one pair per anchor. A vertex may use an anchor if it has a red edge to the first member and a blue edge to the second. For each provisional $v$, even conditional on all earlier pairs the probability of success in a new pair is at least $`p_v=d_v/(8N)`$. At least three quarters of each color neighborhood remain, the two neighborhoods are disjoint, and the larger had size at least $`(N-1)/2`$. For the number $`X_v` of usable pairs, iterated conditioning gives

```math
 \mathbb E e^{-X_v}\le (1-(1-e^{-1})p_v)^k,\qquad
 \Pr[X_v\lt kp_v/2]\le\exp\big(-(1/2-e^{-1})kp_v\big).
```

Since $`kp_v\ge k^2/N`$, a union bound gives one selection with at least $`k d_v/(16N)`$ usable labels per provisional vertex. The selection is fixed for the whole submatrix.

**3. Allow every merger of anchors.** We need edges of each color that can join the anchors in arbitrary blocks without inadvertently joining different blocks. Reserve two disjoint pools of $`L=10000k`$ vertices each, disjoint from the chosen pairs. In the red pool require at least $`L^2/8`$ red edges, and likewise for the blue pool. This is possible successively by averaging over subsets, since removing $`O(k)=o(N)`$ vertices leaves each color at density $`1/2+o(1)`$.

In each pool use its designated color. Put $`h=\lfloor L/32\rfloor`$. Choose a subgraph on the fewest $`s\ge2h`$ vertices with more than $`2h(s-h)`$ edges. The whole pool qualifies. Necessarily $`s\gt2h`$, and minimum degree exceeds $`2h`$ by deleting one vertex. There is no separator of at most $h$ vertices. Otherwise the two sides with the separator included each have more than $`2h`$ vertices by minimum degree. By minimality their edge counts sum to at most $`2h(s+h-2h)=2h(s-h)`$, a contradiction.

Choose $k$ distinct vertices in this subgraph, one per anchor. Connect them to their respective ordered pairs by fixed present edges. For any partition of the anchors, connect the designated vertices within each block by a tree of paths, requiring at most $`k-1`$ paths. For each new path forbid all other designated vertices and all previously used interior vertices. Fewer than $`97k\lt h`$ vertices are forbidden by induction. The remaining graph is connected with minimum degree greater than $h$, and a shortest path has length below $`3L/h\lt97`$ because every third vertex on it has a disjoint closed neighborhood. This proves the induction. Only these paths are switched on in this pool. The two colors use disjoint pools, so unused pool vertices contribute isolated vertices depending on just one side.

**4. Count independent rows.** Remove the ordered pairs and both pools from the provisional vertices, leaving $W$ with $`|W|=N/\sqrt2-O(k)`$. Let $`\mathcal L`$ consist of partitions of $W$ and the $k$ anchor labels in which each block contains an anchor, and each $`v\in W`$ has at least one usable anchor in its block. This family is closed under coarsening. Already with the anchors separate,

```math
 \ln|\mathcal L|
 \ge \sum_{v\in W}\ln\frac{k d_v}{16N}
 \ge |W|\ln k-O(N)
 =\frac{N}{\sqrt2}(\ln N-\ln\ln N)-O(N).
```

Indeed the total loss $`\sum_{v\in W}\ln(N/d_v)`$ is bounded by $`\sum_{i=1}^{b_0-1}\ln(20N/(b_0-i))=O(N)`$ by the factorial estimate, and $`k\ln k=O(N)`$.

For the row of $`\pi`$, select in red the paths merging its anchor blocks and one permitted attachment for each vertex of $W$ in its block. Do the same independently in blue for the column $`\sigma`$. The edges within anchors are fixed present on their owning sides. Leave all unmentioned edges absent. Components meeting anchors are precisely the blocks of $`\pi\vee\sigma`$. All remaining vertices are isolated with count equal to a constant plus a row function and a column function. Thus the restricted $`M_P`$ differs from $J$ by rank at most two, and $`M_Q`$ differs from $`-J`$ by rank at most five. This proves (1).

## What it costs after sharing

One price table of rank $r$ needs $r$ products of a red function by a blue function in an exact sum of separated products, even signed. For a circuit with arbitrary real affine gates and binary maxima, write each physical maximum once as its first input plus the positive part of the second-minus-first gap. Substituting in topological order leaves the output affine in the original inputs and **one** correction per physical maximum. Reconverging paths and opposite signs merely change the coefficients.

Suppose there exists one balanced split for which every such gap on the tested prices has form $`a_g(\mathrm{row})+b_g(\mathrm{column})`$, and the smaller number of distinct values of the two functions is $`s_g`$. The correction has at most $`s_g`$ distinct rows or columns. Thus for an exact scalar answer $`h_P`$ or $`h_Q`$ on this grid,

```math
 2+\sum_g s_g\ \ge\ \mathrm{rank}\,M_X,\qquad X=P\ \text{or}\ Q.
```

The affine part has rank at most two. The lower bound applies afresh to any redesign meeting this condition, even if it selects the split. Polynomially many levels per gate are incompatible with polynomially many such gates. A network producing both supports may subtract them by a free affine gate, charging shared corrections only once.

**First gap.** A single separated comparison can have enormous rank. Read two binary strings as integers $`i,j\in\{0,\ldots,2^t-1\}`$ by affine maps of the prices and take $`\max(0,i-j+1)`$. Its matrix is lower triangular with unit diagonal. Later comparison gaps can even fail to separate. [Hertrich and Sering, v5, Theorem 1](https://arxiv.org/pdf/2102.06635v5#page=4) ([journal](https://doi.org/10.1007/s10107-024-02096-x)) give an actual $`O(N^3)`$ ReLU network for the minimum tree value. Negate inputs and output for maximum and charge each ReLU as one binary maximum. Sorting gives the other support $`h_R`$ in $`O(m\log m)`$ maxima, so subtraction also computes $`h_Q`$ with polynomially many gates. Likewise [the ordinary lift](paths.md) already permits this large table rank. No general conversion to physical maxima or lift size follows.

## Checks

[Exact integer checks](joins.py) give $`4,14,51,202`$ nonzero multicut coefficients for $`N=3,4,5,6`$. All $`3,20,252`$ labeled splits with the smaller side red for $`N=3,4,5`$ give respective minimum rank pairs $`(2,2),(5,6),(12,14)`$. A $`K_{16}`$ instance with three anchors, four other vertices and dedicated red and blue cliques on the reserved vertices has $`49`$ allowed partitions and component-minus-one rank $`48`$. This tests the join construction. The asymptotic selection estimates require the general argument. [Lean 4.19.0](JoinRank.lean) checks `TreeJoinRank.full` from the triangular incidence and nonzero diagonal expansion, and `charge` for any two groups of separated products representing that full matrix. Both list only `propext`, `Classical.choice` and `Quot.sound`. The graph construction, partition identity, estimates and circuit application are human arguments.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior
python3 -B "$d/joins.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/JoinRank.lean")
```
