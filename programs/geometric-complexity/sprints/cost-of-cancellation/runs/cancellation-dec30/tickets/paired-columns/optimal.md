# Two minimum lifts with opposite behavior on independent faces

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

**Answer for a supplied lift.** Even imposing *global inequality minimality* on the supplied lift does not make the mixed directions for independent exposed blocks add. In dimension $`D=\Theta(k^2)`$ there is a product of two linear images of bipartite perfect matching faces with

```math
\mathrm{xc}(R)=18k^2-10k.
```

One optimum has an additive section everywhere. Another optimum needs $`\Omega(D)`$ joint directions on every rectangle retaining exponentially many labels on both sides of the tests below. This holds even with total projected error plus negative defect $o(D)$. There are $`\Theta(k)`$ disjoint exposed products of faces in a direct sum of visible direction spaces. They all use the **same** mixed space in the second lift, so the sum of local minima can be $`\Theta(D^{3/2})`$. The contrast with [the selector joins](rigidity.md#a-quantitative-restriction-for-every-lift) is that the joins force additivity at the optimum.

## The visible product and the coupled lift

Let $`k\ge2`$. Use $k$ chains on the first side $C$, and another $k$ on the second side $Q$, with disjoint coordinates. Write $`R=C+Q=C\times Q`$. In each chain use signed coordinates in $[-1,1]$ in the order

```math
A_1,B_1,A_2,c_1,B_2,A_3,c_2,B_3,\ldots,A_k,c_{k-1},B_k.
```

For each link $`j=1,\ldots,k-1`$ also use a coordinate $`y_j`$ with

```math
0\le y_j\le6,\qquad y_j\ge g_j(x)=
A_j-B_j+A_{j+1}-c_j+B_{j+1}-1 .
```

The five signed positions occur in the indicated relative order, even when they are not consecutive. All chains are independent. In total there are $N=2k(3k-1)$ signed coordinates and $`s_0=2k(k-1)`$ links, so $`D=N+s_0=8k^2-4k`$ by strict feasibility. This direct lift has $`m=2N+3s_0`$ inequalities and zero mixed cost.

Write $`A_{ir}`$ for position $`A_r`$ of chain $i$, with primes on the second side. For each $`i,r\in[k]`$ replace the four bounds on $`A_{ir},A'_{ri}`$ by the four nonnegativities of a probability distribution on two signs, with total one and those coordinates as its two means. Leave all other inequalities unchanged. Every pair of allowed means is feasible by independence. This is [the usual two-bit lift](rigidity.md#the-exact-answer-for-the-ordinary-cube). It preserves $m$. At prescribed sign endpoints the distribution is forced. Its four states are the only auxiliary coordinates needed for this pair of positions.

## A fooling set certifying the exact minimum

Concatenate all the signed lists in chain order, denoting the coordinates by $`x_i`$. Use a global label $j$ for each link. Write $`I_j`$ for its ordered five positions and $`z^j_i`$ for $+1$ if an odd number of those positions are at most $i$, and $-1$ otherwise. Thus $`g_j`$ is the alternating sum on those positions starting with plus, minus one. In particular $`g_j(z^j)=4`$ and $`g_j(-z^j)=-6`$.

For different links $h,j$, the two values $`g_j(z^h),g_h(z^j)`$ are zero and $-2$ in some order. To check this take $h$ earlier. For disjoint supports the later five signs of $`z^h`$ are all positive and the earlier five of $`z^j`$ all negative. For successive links in a chain, the later five are again all positive, while the earlier five in $`z^j`$ are $(-,-,+,+,-)$. Their alternating sum is $-1$. Thus for $h$ earlier,

```math
g_j(z^h)=g_h(-z^j)=0,\qquad
g_h(z^j)=g_j(-z^h)=-2. \qquad (1)
```

This is the reason for two shared signed coordinates. In an earlier trial with triples sharing one end, both cross values at the positive labels were zero. The required complement identity failed already at two adjacent links.

For every visible inequality give one feasible column with strictly positive slack in that row. For any two distinct labels at least one of the two cross entries will be zero.

* For literal slack $`1+a x_i`$, $`a\in\{-1,1\}`$, take $`x_u=a`$ for $`u\le i`$ and $`x_u=-a`$ for $`u\gt i`$. Set $`y_j=0`$ when $`a=z^j_i`$ and six otherwise. Indeed $`g_j(x)=a z^j_i-1`$ at this column. For different coordinates $`i\lt u`$, positivity in both cross positions would require simultaneously equal and opposite signs. Opposite literals at the same coordinate are disjoint.
* For the three link slacks $`L_j=y_j`$, $`M_j=y_j-g_j(x)`$, $`H_j=6-y_j`$ use respectively $`(x,y_j)=(z^j,4),(z^j,6),(-z^j,0)`$. At each other link $h$, set $`y_h=0`$ when $`g_h(x)=0`$, six otherwise. Feasibility follows from (1). Within this triple, $`M_j`$ vanishes at the first column, $`H_j`$ at the second, and $`L_j`$ at the third.
* A literal positive at either of the first two link columns has both lower slacks of that link zero at its own column. A literal positive at the third has the upper slack zero at its own column.
* For $h$ earlier than $j$, both lower columns of $h$ have both lower slacks of $j$ zero. The upper column of $j$ has both lower slacks of $h$ zero. Both lower columns of $j$ have upper slack of $h$ zero. The upper column of $h$ has upper slack of $j$ zero. These four cases use (1).

All visible bounds are tight somewhere. For any lift choose nonnegative duals for these rows and one preimage per listed point. Each lifted inequality contributes a nonnegative rank-one matrix, so can cover at most one designated positive entry. This proves the lower bound $m$, also for free equations and unbounded fibers. The method is the classical fooling set bound, as for [Fiorini et al., Proposition 5.9](https://arxiv.org/pdf/1111.0444#page=19). The link rows and their compatibility with the switch columns are the additional certificate. No product additivity theorem is assumed.

## The exposed tests

Put $`l=\lceil k/2\rceil`$. For each $`l\le s\le k`$, on each side use these faces.

* Set every $`B_j=1`$ and every $`c_j=-1`$.
* In the first $l$ chains set the first $s-1$ links tight at both lower bounds. Thus $`y_j=0`$ and $`A_{j+1}=-A_j`$ there. Fix every $`A_j`$ past position $s$ to $-1$.
* In the remaining chains set every $`A_j=-1`$. Set all unspecified $`y_j`$ to six.

The definitions use only tight inequalities and leave exactly $l$ free interval coordinates, the first signs in the active chains. Unused links are feasible since $`g_j\le4`$. This is an exposed cube, for example by maximizing the negative sum of those defining slacks. Different $s$ give disjoint faces by the link values. In each active chain the varying vector has alternating entries in the first $s$ positions of its $A$ list and zeros later. These vectors over $s$ are independent by their last nonzero coordinates. Thus the diagonal products of the two exposed faces have direction spaces forming a direct sum.

Use all endpoint columns on these first-side faces. On the second side take one price for each endpoint. Price its signed coordinates by their own signs, and each link by $+1$ for six or $-1$ for zero. This uniquely selects the prescribed endpoint even in the surrounding box. On the first side give price zero so every column ties, or select the corresponding endpoint the same way to test losers as well. Each choice preserves the entire optimizing face. With unit coefficient bound, the negative defect equals the sum of absolute coordinate differences from the prescribed second endpoint.

### One space for all block pairs

Record the active first signs as a word in $`\{0,1\}^l`$ via the indicator of $+1$. Let $U,V$ be the resulting distinct words in any two nonempty retained lists, ignoring their block labels. Then for exact observations in the coupled lift,

```math
g_{\min}=(\dim\mathrm{aff}\,U)(\dim\mathrm{aff}\,V).
```

Indeed for $`i,r\le l`$ one can always read $`u_i v_r`$ as the probability of the pair of signs $`((-1)^{r-1},(-1)^{i-1})`$ in the corresponding distribution. All other states have mixed differences equal to this one up to sign. If either index exceeds $l$, one side of the sign pair is constant everywhere. The visible mixed differences vanish. The tensor product argument of [the selector control](blocks.md#the-exact-minimum-after-selection) now gives the formula. In particular every full diagonal block has exactly the common $`l^2`$-space, even inside the full table with all off-diagonal block pairs. The arbitrary choice of lifts cannot reduce it. The other optimum, using the direct description, has zero mixed dimension on the same table.

### Stability even for pooled lists

For a retained grid of cells allow any feasible lifted outputs with at most $`\epsilon`$ total absolute projected error and negative defect at most $`\eta`$. Let $I,J$ be shattered positions of $U,V$ respectively, meaning that all words occur upon projection to the specified positions. Then every such section has

```math
g\ge |I||J|-8(\epsilon+\eta). \qquad (2)
```

The readout of the designated states on $`I\times J`$ differs from the intended product table per cell by at most $`(\epsilon+\eta)/2`$ in total absolute error. For each entry the deviation is bounded by the sum of the two marginal bit errors by the union bound, and each signed mean is used only once. Its bit error is half the signed error. This argument even permits negative points varying within their allowed defect from cell to cell.

Take one representative per projected word, with all signs chosen independently and uniformly on $I$ and $J$. Also use the representatives of the two complementary words. The alternating sum of the four ideal tables is the outer product of two independent uniform sign vectors. The corresponding actual sum lies in a fixed linear image of the mixed space. The total absolute error is at most $`2(\epsilon+\eta)`$ and the largest entry error is at most four, so squared Euclidean error is at most $`8(\epsilon+\eta)`$. The vectorized ideal product has second moment matrix the identity. Its expected squared distance to a fixed subspace is the trace of the perpendicular projection, at least $`|I||J|-g`$. This proves (2).

A list of size $`2^{\alpha l}`$ for fixed $`0\lt\alpha\le1`$ loses at most a factor $k$ when forgetting its block label. Such a binary family shatters $`\Omega_\alpha(l)`$ positions. Indeed the number of shattered subsets dominates family size by induction. Split at the last bit, count shattered sets of the union without that bit and of the intersection with that bit restored. If all shattered sets have size below $c l$, their count is at most $`\sum_{i\le cl}\binom li`$, too small for sufficiently small constant $c$. Thus (2) proves the robust lower bound on arbitrary retained lists, globally or within each block.

## Matching representation and scalar cost

This control uses **linear images** of matching faces. The [first control](blocks.md#a-family-of-matching-faces) uses faces with affine inverses. To check the image claim here, all vertices of each chain have half-integral coordinates. At a vertex eliminate variables fixed at their bounds, then take an invertible square system of tight link equations for the rest. The right sides are integral and each column has one or two entries equal to $1$ or $-1$ and no other nonzeros. In each connected component on the equation rows, two-entry columns give edges and a single-entry column attaches to one row. Invertibility implies equal numbers of rows and columns per component. Hence it is a tree with one single-entry column or a connected graph with one cycle and none. Strip leaves, starting away from the single entry in a tree. The leaf equations determine incident variables integrally. On a cycle, including a parallel pair, substitution around it gives a final coefficient of absolute value two by nonsingularity. This proves the assertion.

The half-integral configurations are paths in a layered acyclic graph with a state $`(A_j,B_j)`$ at each layer. A transition records the two adjacent states and $`c_j,y_j`$ satisfying the link. All alphabets and transitions per layer have absolute constant size. Reading coordinates from path incidence is linear and the path hull projects onto the chain by the vertex assertion. Subdivide parallel arcs, use a single return arc and unused-node loops, and take bipartite copies as in the first control. This gives matching face images of total graph size $`O(k^2)`$. The constant-size transitions give an $`O(k^2)`$ upper bound on physical binary maxima for the scalar support by taking successive path maxima once per state, retaining all tied choices. Products add the supports. This prices a tractable control only. No implication from an arbitrary scalar graph to the particular sections is used.

[Test script](test_optimal.py) checks the full slack certificates at $k=2,3,4,5,8,12$, variable-length faces, all pooled products at $k=3,5$ and 225 small subgrids. This is finite evidence. The general fooling set, half-integrality, direct sums and stability are hand arguments.
