# Sparse affine differences along an expander walk

For fixed $`k\ge1`$ and $`M\ge3`$, a simple cubic source with $n$ edges and edge expansion at least $`\rho\gt0`$ requires

```math
N=\Omega_{\rho,k}\left(\frac{ng}{\log(g+1)}\right) \qquad (1)
```

edges in a simple cubic host of girth $g$. This intermediate bound allows global selectors and uses no three-edge-connectivity assumption. It only needs the **differences** of Bob's two affine slots to have at most $`2k`$ cells. The constant is uniform in the alphabet.

## Model

Let the graphs be $G,H$, respectively. Each has a fixed public odd-sum vector of charges. Use binary arithmetic. On $G$, Alice holds the full address vector $`x\in[M]^{E(G)}`$, Bob the full table $`Y\in\{0,1\}^{E(G)\times[M]}`$, with $`[M]=\{0,\ldots,M-1\}`$. All pairs are legal. Return any vertex $v$ whose defect bit

```math
D_v=c_v+\sum_{e\ni v}Y_{e,x_e}
```

is one. On $H$ the same task uses two addresses. The local maps are deterministic, free and separate. On edge $h$ Alice chooses one binary selector using any part of her row and Bob supplies two affine bits in his cells. Each slot in the assignment is a public constant plus at most $k$ cells. The reduction must have one fixed map $`\pi:V(H)\to V(G)`$ sending **every** defective host vertex to a defective source vertex, with zero error. There is no interactive choice of decoder.

These maps preserve the upper cost when pulling back a host rectangle DAG. Take preimages on the two sides and compose each vertex answer with $`\pi`$. The root is still full, the binary child covers still hold with arbitrary overlaps and enlargement, and one answer is valid throughout each nonempty sink. Empty preimages and redundant unary steps can be dropped. Count physical nodes including sinks once. A bound on $n$ limits the exponent available from the source minimum, which is at most $`\exp(O_M(n))`$ by a full input tree at fixed alphabet. This says nothing by itself about an upper bound for the host minimum.

## Pruning and normalization

Let $`t=2n/3`$. At fixed $x$ each host defect is an affine indicator bounded by $`D_{\pi(w)}`$, so is zero or identical to that defect. Indeed two nonconstant affine indicators both occupy half the column cube. Call the latter vertices active. Over each $v$ there are oddly many active witnesses. Realize just that one defect by fixing the non-tree edges to zero and then setting the parent edges of a spanning tree rooted at $v$ from the leaves up. Make each table constant at that bit. The host has odd total defect and all its defects are exactly the active witnesses over $v$. In particular $`N\ge n`$.

For each host edge take the cell support of the XOR of its two Bob slots. Write $`B_e`$ for the set of host edges where this difference uses any cell of $e$. Then $`\sum_e |B_e|\le 2kN`$. Delete the source edges with $`|B_e|\ge g`$, a set $Q$ of size at most $`2kN/g`$. If $`|Q|\ge \rho t/16`$ we have the stronger bound of order $`ng`$. Otherwise the remaining graph has an induced subgraph $U$ on more than half the vertices and with edge expansion at least $`\rho/4`$.

To see this last fact, while expansion fails remove a nonempty offending shore of size at most half the current order. For any union $A$ of the first removed shores the boundary in $G$ has size at most $`|Q|+\rho |A|/4`$. If $A$ first reaches size $`t/2`$ it has size at most $`3t/4`$. Its original boundary is at least $`\rho t/4`$, contradicting this upper bound. The terminal subgraph therefore has the asserted properties.

Restrict all edges outside $U$ to fixed addresses and constant tables taken from a word with just one defect in $U$. All outside equations stay satisfied, and $U$ carries adjusted charges of odd sum. The active-witness argument applies again on $U$, which is connected and nontrivial. A host vertex decoded outside $U$ always has zero defect on this restriction.

**Light cells.** This is the supervisor's proposed difference test. Fix a cell $`(e,j)`$ on $U$. Between any two rows avoiding this cell, the change in its selected coefficient vector on host edges is even at every vertex. Indeed neither host defect can have that coefficient. The change is supported on $`B_e`$, a forest, so vanishes. Every selector on whose difference the cell occurs is constant on the avoiding rows. Any two cells can be avoided simultaneously, including two on one edge, since $`M\ge3`$. Thus all the required baseline values for a given selector agree.

For every edge $h$ with nonempty restricted difference support $`S_h`$ use this common value as baseline and let $`\tau_h(x)`$ indicate departure from it. If the indicator is ever one, **all** cells in $`S_h`$ must match $x$ simultaneously. Empty and never-activated supports can be ignored for the linear coefficients. For the rest let $`R_h`$ be the set of underlying source edges. Each occurs just once in $`S_h`$, with a fixed prescribed letter. Put $`R_h=\varnothing`$ in ignored cases.

At each host vertex the sum of the fixed baseline coefficients is zero. For each cell compare on a row avoiding that cell, where the variable terms on it vanish. Reading the coefficient of each currently addressed cell now gives, as edge sets over $`\mathbb F_2`$,

```math
\sum_{h\ni w}\tau_h(x)R_h
=
\begin{cases}
\delta_U(\pi(w))& \text{if }w\text{ is active},\\[0pt]
\varnothing&\text{otherwise}.
\end{cases} \qquad (2)
```

Here $`\delta_U(v)`$ is the incident star. Constants need no common baseline across rows. Equation (2) only uses the linear coefficients.

**Quotient check.** Projecting (2) modulo cuts gives conservation. Among the nonzero classes at a vertex of the host each is used in some row. With at most three incidences, the possibilities besides none are an equal pair, an equal triple or three distinct classes summing to zero. In the last case the three indicators agree on every row, forcing simultaneous matches. In an equal triple a row can use any pair consistent with the other conditions. Two sparse representatives of the same class differ by a cut of size at most $`4k`$. Its smaller shore in $U$ has at most $`16k/\rho`$ vertices. This local statement alone need not identify a unique position on a path. We instead project (2) directly onto a walk.

## A projection that works for walks with repeated vertices

For each host edge $h$ let $`V_h`$ be the set of source endpoints of edges in $`R_h`$. Form a symmetric relation on the vertices of $U$. Relate each vertex to itself and relate every element of $`V_h`$ to every element of $`V_{h'}`$ when the two host edges are equal or incident. Each source vertex has at most

```math
D=1+60kg
```

partners. Indeed, there are at most three incident source edges, each marked on fewer than $g$ host edges. Each host edge has at most five choices including itself and its neighbors, and $`|V_h|\le4k`$.

Let $`P=(v_0,\ldots,v_T)`$ be a walk in $U$ with holds allowed. Let $`T=(L+1)d`$ for integers $`L\ge16`$, $`d\ge1`$. Suppose

```math
v_i\text{ related to }v_j \quad\Longrightarrow\quad |i-j|\le d. \qquad (3)
```

Its ends are distinct. For a non-hold step $`v_i v_{i+1}`$ use departure time $i$. Give every traversed source edge $e$ the index $`f(t_e)`$, where $`t_e`$ is its first departure time and

```math
f(i)=\max(1,\min(L,\lceil i/d\rceil)).
```

Let $F$ consist of all host edges $h$ for which $`R_h`$ contains a traversed source edge. Label $h$ by the index of the earliest such source edge and its prescribed letter in $`S_h`$. These are fixed labels independent of $x$. Adjacent edges of $F$ have indices differing by at most one, by (3). Put $`m=|E(F)|`$.

For any word of length $L$ assign to each traversed source edge the address of the word at its index and extend arbitrarily elsewhere. Retain host edges for which $`\tau_h(x)=1`$ and the total number of traversals of $`R_h`$ is odd. These are in $F$ and agree with the word, even if the particular edge defining the label had even traversal count. By taking the dot product of (2) with the traversal parities, the odd-degree vertices are exactly the active witnesses over $`v_0`$ and $`v_T`$. There are oddly many of each type. Some component therefore contains both types, and a simple path joins them.

At the first endpoint, take the first source edge leaving $`v_0`$ after any holds. By (2) some incident host edge carries this source edge, so $`v_0`$ is related to the departure vertex defining the first path label. Its time is at most $d$, giving index one. Similarly the last label has time at least $`T-d`$ and hence index $L$. Internal witness vertices and repeated positions cause no problem for this argument.

Apply the [fixed-label graph lemma, equation (1) at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md#counting-paths-with-fixed-labels). It applies to a simple graph of maximum degree three, girth at least $g$, with such simple paths for every word, and at most $`2^{\lfloor\sqrt L\rfloor}`$ possible vertices at each end. Taking all nonisolated vertices as candidates is sufficient when

```math
2gT\le 2^{\lfloor\sqrt L\rfloor},
```

since $`m\le \sum_{e\text{ traversed}}|B_e|\le gT`$ counting each source edge once. It follows that $`2^{37}m\ge gL`$. This is the only earlier structural lemma needed for the lower bound.

## Finding a walk at low cost

Assume $`N\lt ng`$, since otherwise (1) already holds. The binary tree of nonbacktracking paths of length at most $`\lfloor(g-1)/2\rfloor`$ from any host vertex has distinct ends by girth. Hence $`N\ge 2^{\lfloor(g-1)/2\rfloor}`$ and $`n\gt 2^{\lfloor(g-1)/2\rfloor}/g`$. Bounded $g$ is handled by $`N\ge n`$, so we can take $g$ sufficiently large in terms of $`k,\rho`$.

Use the walk on $U$ started uniformly, moving along each incident edge with probability $`1/6`$ and otherwise staying put. Its transition matrix is $`I-\mathcal L/6`$ with $`\mathcal L`$ the combinatorial Laplacian. It is symmetric and positive semidefinite by maximum degree three. For $`u=|V(U)|`$ there is a constant $`0\lt\theta\lt1`$ depending only on $`\rho`$ such that at each time $j$ from any start, each point probability is at most $`1/u+\theta^j`$.

For clarity, this estimate follows by the usual Cheeger argument as in [Hoory, Linial and Wigderson, Theorem 2.4](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=16), with the following calculation to allow irregular degree. For any nonnegative function $z$ supported on at most half the vertices, integrate the boundaries of the superlevel sets of $`z^2`$ to get

```math
\frac{\rho}{4}\sum_v z_v^2
\le\sum_{ab\in E(U)}|z_a^2-z_b^2|
\le\left(\sum_{ab\in E(U)}(z_a-z_b)^2\right)^{1/2}
\left(6\sum_v z_v^2\right)^{1/2}.
```

For a mean-zero vector subtract a median, then apply this inequality to the positive and negative parts separately. Their summed energies are at most the original energy, and their summed squared norms are at least the original squared norm. Thus the Laplacian gap is at least $`\rho^2/96`$. Take $`\theta=1-\rho^2/576`$ and apply the spectral bound to the centered starting indicator.

Choose $`L=g`$ and $`d=\lceil 8\log(g+1)/(-\log\theta)\rceil`$. Now $`2gT\le2^{\lfloor\sqrt L\rfloor}`$ for all sufficiently large $g$. The failure probability in (3) is at most

```math
(T+1)^2 D(1/u+\theta^d)=o(1).
```

On the other hand each source edge has probability $`1/(3u)`$ of being traversed at each step, counting both directions, by stationarity. Therefore $`\mathbb E m\le 2kNT/(3u)`$. With positive probability (3) holds and $`m\le 4kNT/(3u)`$. Combining with $`2^{37}m\ge gL`$ and $`u\gt n/3`$ gives (1).

## A refinement in terms of distinct partners

Let $B$ be the **average** number of distinct partners per vertex in the relation above, including the vertex itself. We can replace $`\log(g+1)`$ in (1) by $`\log(B+1)`$ in the light case. This proves the full girth cost when $B$ is bounded, even if each contact is repeated on many wires.

Take $`L=g`$, $`d=\lceil C_\rho\log(B+1)\rceil`$ and use $`T=2(L+1)d`$ steps. Whenever two related visits occur at times $`i,j`$ with $`j-i\gt d`$, mark all steps between them. By stationarity and the same pointwise mixing estimate, the expected number marked is at most

```math
T B \sum_{\ell=d+1}^T \ell(1/u+\theta^\ell)\le T/8
```

for sufficiently large $`C_\rho`$ and sufficiently large $g$. Indeed the geometric tail times $B$ is uniformly small, and $`BT^2/u=o(1)`$ since $`B\le D`$. With positive probability at most half the steps are marked and $`m\le 8kNT/(3u)`$.

Give time $i$ the new time equal to the number of unmarked steps up to that point, capped at $`(L+1)d`$. Related visits have new times within $d$ since a long conflicting interval has every step marked. The two endpoints have new times zero and $`(L+1)d`$. Use $f$ of these new times on the original walk, still using the original traversals and their parities, including marked ones. All label and endpoint conclusions above remain valid. The same edge count proves the refinement.

## Verification

[Light.lean](Light.lean) checks constancy of the selector off a cell from the leaf property of its difference support (`fixed_off`), simultaneous matching from pairwise avoidance (`one_orientation`) and baseline removal (`remove_base`). The forest property follows from girth in the application. All three use only `propext` and `Quot.sound`, with `Classical.choice` also used in the first two. The graph restriction, walk projection, spectral estimate and application of the earlier lemma are hand arguments.
