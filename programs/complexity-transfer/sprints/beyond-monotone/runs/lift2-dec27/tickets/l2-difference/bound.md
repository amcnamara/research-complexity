# A girth bound for nonlinear differences with unrestricted common entries

**Candidate theorem for the gadget obligation.** Fix $`\rho\gt0`$ and integer $`k\ge1`$. Let a connected simple cubic source have $n$ edges and at least $`\rho |X|`$ edges leaving every vertex set $X$ of size at most half its order. Take a simple connected host of degree at most three on $N$ vertices and of girth at least $`g\ge3`$. A forest can use any finite girth lower bound. Both graphs have arbitrary public vertex charges of odd total.

On the full product Alice holds a row $x$ with one address in $[M]$ at each source edge, for $`M\ge3`$. Bob holds one unrestricted table of $M$ bits per edge. The source task names any vertex whose addressed incident parity disagrees with its charge. On each host edge $h$, Alice supplies an arbitrary bit $`s_h(x)`$ and Bob supplies

```math
(B_h(Y),B_h(Y)+L_h(Y)).
```

All arithmetic on bits is modulo two. The two maps are separate, deterministic, with zero error and no communication. The common entry $`B_h`$ may read every input table and $`L_h`$ is an arbitrary Boolean function of at most $k$ entire tables. One fixed map $`\pi`$ from host to source vertices must decode **every** host defect to a source defect. Then for some $`\delta=\delta(\rho,k)\gt0`$,

```math
N=\Omega_{\rho,k}\big(n\min(g,n^\delta)\big). \qquad (5)
```

In particular the asked bound with $`\log_2 n`$ holds. Constants are uniform in $M$. The proof works with fixed bounded lists in place of $`\pi`$ with the corresponding dependence on the list bound. The case $k=0$ is covered by $k=1$.

We use the [local replacement and charge correction](normalization.md) and give the path argument explicitly to track the larger cutoff. The walk and two counts come from [the earlier sparse affine proof](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md). The use of products of attainable pattern spaces and two data bits per new label comes from [the earlier local-pair proof](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/projection.md). Here sparsity applies only to the nonlinear differences.

## Prune the source, leaving all original host edges

Put $`m=\min(\lfloor g\rfloor,\lfloor n^\delta\rfloor)`$, with $`0\lt\delta\lt 1`$ chosen below. We work with large $m$ and $`N\lt nm`$. For bounded $m$, each source vertex can be the sole defect and the host always has a defect, so $`N\ge2n/3`$ with a single decoder, or at least that divided by the fixed list bound. The other case $`N\ge nm`$ already suffices.

Let $`S_h`$ name the tables used in $`L_h`$ and $`P_e=\{h:e\in S_h\}`$. Then

```math
K=\sum_h |S_h|=\sum_e |P_e|\le 3kN/2 .
```

Delete the source edges with $`|P_e|\ge m`$. Write $t=2n/3$. If at least $`\rho t/16`$ were deleted then $`K\ge m\rho t/16`$ and we are done. Otherwise repeatedly discard any shore of size at most half the remaining order with current boundary smaller than $`\rho/4`$ times its size. At the first crossing of $t/2$ discarded vertices, their union would have size at most $3t/4$ and original boundary below $`\rho t/16+3\rho t/16`$, contradicting expansion. The subgraph $U$ left has order $`u\gt n/3`$ and expansion at least $`\rho/4`$. All remaining $`P_e`$ are forests since each has fewer than $m$ edges.

Fix a source word with sole defect inside $U$ and freeze every source edge outside $E(U)$ at a flat table from it and a fixed address. This includes deleted edges internal to the surviving vertices. Subtract the frozen contributions from surviving vertex charges. Exterior vertices have no defects and the adjusted total is odd, witnessed by the original word. Inputs on $U$ are still unrestricted. Restrict each $`S_h`$ to $E(U)$, allowing the old $K$ as an upper bound, and set $`D_w=\{\pi(w)\}\cap V(U)`$.

For each $h$ choose the unique component $`V_h`$ larger than $u/2$ after deleting $`S_h`$ from $U$. Indeed the sum of the sizes of all components of order at most $u/2$ is at most $`8k/\rho`$ by expansion and double counting the deleted edges. Thus $`|W_h|\le8k/\rho`$ in the notation of the normalization. At most $2km$ vertices are excluded by the original lists at the endpoints of $`\bigcup_{e\in S_h}P_e`$. Since $m=o(n)$ there is a remote $`r_h`$ as required. The enlarged lists have size at most $`\lambda=1+24k/\rho`$. They cannot cover all unordered vertex pairs since $`N\lambda^2=O(nm)=o(u^2)`$. This gives condition 2 there. With original lists of size $b$ multiply the first exclusion by $b$ and replace $1$ by $b$ in $`\lambda`$.

Apply the normalization. In particular the corrected pair is sound with lists $`D_w^+`$ and has exactly the original host charge. No claim about solving the original unrestricted source follows from a map restricted by freezing. The restriction suffices for a necessary size bound on the very same host.

## Fixed labels control switching

On $`S_h`$, group source edges by the equivalence generated by appearing together in one of the small-component equations defining $`Q_h`$. Include singleton groups. Then $`Q_h`$ is the product of nonempty pattern sets on the groups. Each group has bounded diameter in $U$, since one link passes through a connected component on at most $`8k/\rho`$ vertices and there are at most $k$ edges to link. Fix a retraction onto each factor separately, leaving its valid inputs fixed and sending other inputs to a fixed valid pattern. Write $`p_h`$ for their product. Let $`l_h(q)`$ be the value of $`L_h`$ on flat $q$ and use $`c_h,m_h`$ from the normalization. Define the auxiliary host word on a source word $z$ by

```math
F_h(x,z)=m_h+(s_h(x)+c_h)l_h(p_h(z|_{S_h})).
```

If the source has no defect in $`D_w^+`$ then every incident pattern is valid and these edge bits agree with the corrected map on flat $z$ by (4). Hence every defective $w$ for $F$ still lists a defect. The functions $F$ are used for counting. No separate encoding of this auxiliary evaluation on invalid patterns is needed.

Call a group essential if changing only this factor can change $`l_h`$ on $`Q_h`$. Write $`R_h`$ for the union of essential groups. With $x$ fixed, $`F_h`$ depends only on $`z|_{R_h}`$ by the product retraction. For each essential group, projections onto it of rows with $`s_h(x)\ne c_h`$ are pairwise agreeing in at least one coordinate. This is the extra consequence of (4) applied to two witnessing patterns differing on this factor alone. A uniform row hits this projection set with probability at most $1/M$. Partition the address vectors on that group into orbits under adding one simultaneously to every address modulo $M$. Each orbit has size $M$ and its members disagree everywhere in pairs.

Fix $z,z'$ independently of the row. Call $h$ retained when $`F_h(x,z)\ne F_h(x,z')`$. For a fixed simple path with $a$ distinct labels in the union of its $`R_h`$,

```math
\Pr_x[\text{every path edge retained}]\le 3^{-a/C} . \qquad (6)
```

Indeed take a maximal disjoint family of essential groups along the path. Each chosen group and all groups intersecting it together use at most a constant $`C=C(\rho,k)`$ distinct labels by the diameter bound and degree at most three. Thus there are at least $a/C$ disjoint groups. For retention their projection tests must all pass. Those tests use disjoint random coordinates even though the actual selectors can be correlated globally.

## A random path between two types of defect

Independently of a uniform Alice row, walk on $U$ for $m$ steps, starting uniformly and using probability $1/6$ per neighbor and the remainder to hold. Write $`v_i`$ for position at time $i$. In either direction,

```math
\Pr[v_j=b\mid v_i=a]\le 1/u+\theta^{|j-i|},\qquad
\theta=1-\rho^2/576 .
```

For completeness take a mean-zero vector, subtract a median and use its positive and negative parts. Each part $f$ is supported on at most half the graph. Summing expansion over level cuts of $`f^2`$ gives $`\sum_{ab\in E(U)}|f(a)^2-f(b)^2|\ge(\rho/4)\sum_v f(v)^2`$. Cauchy–Schwarz and $`\sum_{ab\in E(U)}(f(a)+f(b))^2\le6\sum_v f(v)^2`$ give Laplacian energy at least $`\rho^2/96`$ times squared norm. The two energies sum to at most the original energy and the squared norms sum to at least the original squared norm. The walk operator is identity minus one sixth of the Laplacian, symmetric with nonnegative spectrum by laziness. The stated bound follows on removing the constant eigenvector.

Put $`A(v)=\{w:v\in D_w^+\}`$. Each endpoint set $`A(v_0),A(v_m)`$ has expected size at most $`\lambda N/u=O(m)`$. The probability of intersection is at most $`\lambda^2(N/u)(1/u+\theta^m)`$ by summing over the lists. Except with probability tending to zero for large $m$, they are disjoint and each has size at most $`(m+1)^2`$. Take a word $z$ with sole defect $`v_0`$ and toggle traversal parities on all edges to obtain $z'$ with sole defect $`v_m`$. The choices depend only on the walk. In the retained graph the odd vertices are the symmetric difference of the two host defect sets. On the disjointness event this gives an odd number of each type, counted separately in their disjoint classes. Some component joins the two types. A shortest path $`\gamma`$ between opposite odd types is simple and has retained degree exactly two at every internal vertex, since another odd vertex would shorten it and the host is subcubic.

Every retained edge has some label traversed by the walk. For $Z$ the **number of distinct host edges** in the union of $`P_e`$ over all traversed source edges,

```math
|\gamma|\le Z,\qquad \mathbb E Z\le mK/(3u). \qquad (7)
```

The expectation is unconditional, since each undirected source edge is traversed at a given step with probability $1/(3u)$. The goal is to force $`|\gamma|=\Omega(m^2)`$ with probability bounded below.

## Count short paths in two orders

Put $`r=\lfloor m/40\rfloor`$. Say that $h$ touches time $i$ if $`v_i`$ is an endpoint of a label in $`R_h`$. Every edge of $`\gamma`$ touches some time.

**Anchors.** For every $v$ and integer $`1\le L\le m+1`$, choose at most $`C_0 L^2`$ host vertices depending only on $v,L$ and the fixed data. They must meet every simple path of length $r$ with at least $r/L$ edges labelled at $v$. Include $A(v)$ if its size is at most $`L^2`$.

There are at most $3m$ host edges labelled at $v$ by the light-support condition. For $`L\ge r`$ take their endpoints. Otherwise put $`a=\lceil r/L\rceil`$. Pack a maximal family of disjoint balls of radius $r$ centered at possible starts of such paths. There are at most $3m/a=O(L)$ balls. Every eligible path is in some enlarged ball of radius $3r$, which is a tree since $`6r+1\lt m`$. In each rooted tree mark a deepest vertex whose current descendant subtree has at least $a$ labelled edges and discard that subtree, repeating while possible. At most $3m/a$ marks result per tree. Deleting the marks leaves each remaining component with fewer than $a$ labelled edges by the choice of depth. This gives an absolute $`C_0`$. For an interval $I$ of $L$ consecutive times use the union of the anchor sets for the $`v_i`$ in it, at most $`C_0L^3`$ vertices. Every segment of length $r$ with each edge touching some time in $I$ meets this union by pigeonhole.

**Walk fixed.** There are at most $`C_0^2 L^6`$ oriented simple paths of lengths one to $8r$ between distinct interval anchors. Two different paths between the same ordered vertices would give a cycle of length at most $`16r\lt m`$. Take $`d_L=\lceil a_0\log_2(2L)\rceil`$ with $`a_0`$ a sufficiently large constant depending on $`C,C_0`$. By (6) the chance any such path is retained with more than $`d_L`$ labels is at most $`C_0^2 L^6 3^{-d_L/C}\le 2^{-20}L^{-10}`$.

**Row fixed.** Start at any given anchor. Consider all simple paths of lengths one to $8r$ retained for **any** pair of words, with retained degree two internally and at most $`d_L`$ labels. The union of their labels has size at most $`3d_L 8^{d_L}`$. To see this specify the first edge, and for each new label record its bit in each word and one direction bit. Use fixed edge and label orders. For several new labels on one step repeat its direction bit. Pad to $`d_L`$ triples. Paths with the same record agree up to the end of the shorter path. Indeed, if one possible forward edge has all labels known its retention is determined by the known data, which forces the continuation since exactly one forward edge is retained. A missing edge is disabled. If both choices have unseen labels the next direction bit determines the chosen edge. The newly encountered labels then agree and their bits are read in order. Thus one longest path for each record suffices to count all the labels.

**Choosing the cutoff.** For the fixed row, condition only on $`v_i`$ for one $`i\in I`$, so that all its anchors are fixed. Consider the label sets from the second count for each such start. The probability that any label on these lists touches a time $`j\in I`$ with $`|j-i|\gt b_L=\lceil b_0\log_2(2L)\rceil`$, summed over all $i,j$, is at most

```math
6C_0L^4 d_L 8^{d_L}(1/u+\theta^{b_L}).
```

The prefactor is at most $`C_1 L^{5+3a_0}`$ for a fixed $`C_1`$. Now take

```math
\delta=\frac{1}{20+3a_0}.
```

Uniformly over $`L\le m+1\le 2 n^\delta`$ we have $`L^{15+3a_0}/u=o(1)`$ since $`u\gt n/3`$. Choose $`b_0`$ sufficiently large that $`C_1 L^{15+3a_0}\theta^{b_L}\le 2^{-21}`$ for every $L$. The displayed probability is at most $`2^{-20}L^{-10}`$ for large $n$. Neither probability estimate conditions on the actual selected path. In particular this power cutoff does not require a lower bound on host order from girth, which could fail on a subcubic graph with many degree-two vertices.

Call $I$ bad if either test fails. The expected sum of lengths of all bad intervals is at most $`2^{-19}(m+1)\sum_{L\ge1} L^{-9}`$. By Markov and the endpoint estimates, with probability at least $1/2$ the endpoints survive and the sum of bad lengths is at most $(m+1)/100$. Work on this event. On a good interval, any positive-length segment of $`\gamma`$ of length at most $8r$ between distinct interval anchors touches times in that interval only within $`b_L`$ of the index of the initial anchor. This holds in either orientation. The full interval is good. The path has length greater than $8r$, since otherwise a time touched by an edge would be within $`b_{m+1}`$ of both zero and $m$.

## From short paths to the physical size bound

Split $`\gamma`$ into $p$ pieces of lengths between $r$ and $2r$ by appending a short remainder to the last full piece. For each adjacent pair take the smallest interval of times containing all times touched by those two pieces. Include zero as well for the first pair and $m$ for the last. Consecutive spans overlap because their shared piece touches some time. Thus all times are covered.

Both end spans have length at most $`1+b_{m+1}`$. Use the respective path endpoint and a full-interval anchor in the third piece from that end. For any interior span take $I$ to be its union with its two neighbors. The two flanking pieces outside the pair have interval anchors. Between them is a segment of length at most $8r$ containing the middle pair. If $I$ is good the middle span has length at most $`1+2b_{|I|}`$.

Choose a constant $B$ such that $`1+2b_{5s}\lt s`$ for $`s\gt B`$. A span of length $`s\gt B`$ is an end span, lies inside a bad interval, or meets a neighboring span of length at least $2s$. Otherwise its three-span union has length at most $5s$ and the previous estimate contradicts its length. Enlarge each interval by its own length on both sides. These enlargements preserve inclusion and the enlargement of a span is contained in that of any overlapping span at least twice as long. Following doublings to termination covers all long spans by the enlargements of bad intervals and the two end spans. Therefore

```math
m+1\le B(p-1)+3(m+1)/100+6(1+b_{m+1}).
```

It follows that $`p=\Omega(m)`$ and $`|\gamma|\ge rp=\Omega(m^2)`$ on the stated event. By (7) this forces $`K=\Omega(um)`$, proving (5) since $`K\le3kN/2`$. All quantities hidden in these orders depend only on the fixed parameters.

## Exact resource consequence

For the original input the lengths are $`n\lceil\log_2 M\rceil`$ address bits with legal codes and $nM$ data bits. At the host the lengths are $`|E(H)|`$ and $`2|E(H)|`$. For the binary rectangle DAG convention, take one preimage at each physical vertex under the two separate maps. Full root, binary covers, overlap, enlargement and merges are preserved. Every nonempty original host sink relabels by $`\pi`$ at no cost. The changed map on $U$ would instead inspect at most $`3\lambda`$ addresses and the corresponding bits to select an actually defective list member, costing at most $`2^{1+3\lambda(\lceil\log_2 M\rceil+1)}`$ vertices **once** per sink. Empty preimages may be discarded. This extra cost concerns the auxiliary list decoder only. It is not a factor in the graph-size bound.

At fixed $M$ the source minimum is at most $`2M^n t`$ by sending a row and an answer. On hosts of girth at least a positive constant times $`\log N`$, (5) gives $`n=O(N/\log N)`$ by separating off $`n\le\sqrt N`$. Thus this method of importing the source minimum has at most a logarithm of order $`N/\log N`$. The estimate concerns the certified lower bound obtainable by this comparison. It gives no upper bound on the actual host DAG. For the two-address vertex ports the host port count $`\sum_w 2^{\deg w}`$ lies between $N$ and $8N$. No inference about circuits with a NOT gate is needed.
