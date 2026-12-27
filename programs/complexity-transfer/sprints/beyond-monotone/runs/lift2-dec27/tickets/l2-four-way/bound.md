# Degree-four hosts pay the girth factor

**Candidate structural theorem.** Let $G$ be a connected simple cubic graph with $n$ edges and edge expansion at least $`\rho\gt0`$ (boundary at least $`\rho`$ times the smaller shore). Let $H$ be a connected simple graph of order $N$, maximum degree at most four and girth at least $`g\ge3`$. For a forest use any finite such lower bound. Give each graph an arbitrary public charge of odd total. Work over $`\mathbb F_2`$. A vertex is defective if its incident sum differs from its charge.

At each edge of $G$, Alice has an independent legal address in $[M]$, $`M\ge3`$, and Bob has an unrestricted table of $M$ bits. The source word consists of the addressed entries. On the full product of rows $x$ and table inputs $Y$, host edge $h$ has Alice selector $`s_h(x)`$ and Bob entries

```math
B_h(Y),\quad B_h(Y)+L_h(Y).
```

Allow arbitrary Boolean selectors and common entries. Each difference $`L_h`$ is any function of at most $k$ whole source tables for fixed $k$. Require separate deterministic maps, zero communication, zero error, and a fixed vertex map $`\pi`$ decoding **every** defective host vertex to a defective source vertex on each pair. Then some $`\delta=\delta(\rho,k)\gt0`$ gives

```math
N=\Omega_{\rho,k}\big(n\min(g,n^\delta)\big). \qquad (3)
```

This implies the requested cutoff at $`\log_2 n`$, uniformly in $M$, in particular on four-regular expanders. There is no host expansion hypothesis. We may increase $k$ to at least one.

The new step is the [degree-four pairing and label count](stars.md). I use the [normalization](https://github.com/amcnamara/research-complexity/blob/a1f8ffffb39c219217461393fa358a6fa8e3879a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference/normalization.md) and adapt the [subcubic count](https://github.com/amcnamara/research-complexity/blob/a1f8ffffb39c219217461393fa358a6fa8e3879a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference/bound.md), descended from the [sparse affine proof](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md). Below I give the details including the change of domain at a star, the probability price of its side labels and the physical edge count.

## Pruning and admissible patterns

Write $t=2n/3$ and $`m=\min(\lfloor g\rfloor,\lfloor n^\delta\rfloor)`$ for a fixed exponent between zero and one chosen below. Every vertex can be the sole defect by solving the required parity equations from leaves to root on a spanning tree. The host always has a defect, so $`N\ge t`$. Thus bounded $m$ is immediate, as is $`N\ge nm`$. Assume $m$ large and $`N\lt nm`$.

Take fixed supports $`S_h`$ for the differences and write

```math
P_e=\{h:e\in S_h\},\qquad K=\sum_e|P_e|=\sum_h|S_h|\le2kN .
```

Delete from $G$ the edges with $`|P_e|\ge m`$. If at least $`\rho t/16`$ edges were deleted then $`K\ge m\rho t/16`$, as needed. Otherwise discard repeatedly a shore of size at most half the current order with current expansion below $`\rho/4`$, whenever one exists. At the first crossing of $t/2$ discarded vertices, their union would have size at most $3t/4$ and boundary in $G$ strictly below $`\rho t/16+3\rho t/16`$, impossible. The remaining graph $U$ is connected, has $`u\gt n/3`$ vertices and expansion at least $`\rho/4`$. Each remaining $`P_e`$ has fewer than $m$ edges, hence is a forest.

Fix a word with sole defect in $U$. Freeze all source edges outside $E(U)$, including deleted internal edges, at the corresponding constant tables and fixed addresses. Subtract the frozen contributions at the surviving vertices. All exterior vertices stay correct, the residual charge has odd total and the residual inputs are still unrestricted. Intersect $`S_h`$ with $E(U)$, keeping the original $K$ as an upper bound. The decoder now gives lists $`D_w=\{\pi(w)\}\cap V(U)`$ with the guarantee that a host defect always lists a source defect.

For $`T\subseteq E(U)`$ of size at most $4k$ delete $T$ from $U$, keeping all vertices. The union $W(T)$ of components of size at most $u/2$ has order at most $`8|T|/\rho`$, by summing expansion and counting each deleted edge at most twice. There is a unique larger component for large $n$. Write $Q(T)$ for the bit patterns on $T$ that extend to words with a sole defect at a prescribed vertex of that larger component. They are exactly the solutions of the summed charge equations on the small components. Each equation uses just its boundary edges in $T$. Sufficiency follows by the tree solution in each component, since the remaining parity equation follows from odd total. In particular the prescribed vertex can be **any** vertex in the large component. Any word with no defect in $W(T)$ restricts to $Q(T)$.

For $`S\subseteq T`$ the large component for $T$ is contained in that for $S$. Consequently $`W(S)\subseteq W(T)`$ and the restriction $`Q(T)\to Q(S)`$ is **onto**. For surjectivity extend a given admissible pattern on $S$ with sole defect in the large component for $T$, then restrict. At each host vertex $w$ put

```math
T_w=\bigcup_{h\ni w}S_h,\qquad D^*_w=D_w\cup W(T_w),\qquad |D^*_w|\le\lambda=1+32k/\rho .
```

This uses the components after deleting the **whole** star support. Taking the union of the individual small-component sets could miss constraints tying different edges together.

## Reduction to fixed functions of the selected bits

Here are the checks and the argument for the normalization used below. For $h$ put $`Q_h=Q(S_h)`$. Pick a remote sole defect $`r_h`$ in the large component for $`S_h`$ outside the original residual lists $`D_w`$ at all ends of $`\bigcup_{e\in S_h} P_e`$. This costs at most $`8k/\rho+2km`$ exclusions, which is $o(u)$. Also two distinct vertices $r,t'$ occur together in no $`D^*_w`$, since $`N\lambda^2=o(u^2)`$. These choices meet both conditions of the [normalization lemma](https://github.com/amcnamara/research-complexity/blob/a1f8ffffb39c219217461393fa358a6fa8e3879a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference/normalization.md).

For precision, let $`l_h(q)`$ be $`L_h`$ on the flat tables with entries $`q_e`$ on $`S_h`$. Let $`c_h`$ be the majority of $`s_h`$ on three rows constant on $E(U)$ at three distinct addresses. Write $`\alpha_h(x)=s_h(x)+c_h`$. The lemma gives a local entry $`b_h(A)`$, for table tuple $A$ on $`S_h`$, satisfying for every row reading $`q\in Q_h`$ there

```math
b_h(A)+s_h(x)L_h(A)=\alpha_h(x)l_h(q). \qquad (4)
```

To recall why, edit a single cell in table $`e\in S_h`$ without changing the selected words of two rows, both having sole defect $`r_h`$. The sum of the four host words before and after the edit on the two rows is supported in $`P_e`$ by cancellation of common entries. Its boundary vanishes since all ends of that forest are correct throughout. Hence the sum is zero, by stripping leaves. In particular the selectors' sum at $h$ times the change of $`L_h`$ vanishes.

For any readable $`q\in Q_h`$, the bit $`s_h(x)(L_h(A)+l_h(q))`$ is therefore independent of the row reading it. Start from a flat sole-defect extension and edit to $A$ keeping both witnesses fixed. For two readable patterns the sum of these bits is constant over tuples reading both. Indeed the joint domain is a product, one factor per table. Tables required to contain one prescribed bit connect to the constant table. Tables required to contain both bits are nonempty proper sets of ones, connected by shrinking to singletons and joining two singletons through their union since $`M\ge3`$. At adjacent tuples the unchanged cells offer witnesses for both patterns. Choose rows with these witnesses and with distinct addresses on every exterior edge of $U$, so a common exterior input realizes both sole-defect extensions. The edit identity proves constancy. Evaluating with the two agreeing majority rows gives $`c_h`$ times the sum of the flat values. Thus adding $`c_h l_h(q)`$ to the row-independent bit defines $`b_h(A)`$ independently of the readable pattern, giving (4). Use zero if no pattern is readable.

The incident sum of the left side of (4) is constant over inputs good at $w$, meaning the selected word has no defect on $`D^*_w`$. In fact, by (4) one may flatten the selected word without changing these local values. On flat inputs every row is good for this word. The old parity is correct and the correction from $`B_h`$ to $`b_h`$ is row-independent. To compare two good words realize them on one input in distinct constant rows and use the same cancellation of the common correction. Finally realize two words with sole defects $r,t'$ on a **single** full table input $`Y^*`$ in distinct constant rows. Each $w$ has at least one good row there. The masks

```math
m_h=B_h(Y^*)+b_h(Y^*|_{S_h})
```

therefore restore the original host charge at every good star on every input. In particular Bob's corrected entries $`m_h+b_h,m_h+b_h+L_h`$ are separate functions of the same local tuple, with the original differences. These statements apply to the restricted source and enlarged lists.

## Static labels and the star vectors

Factor $`Q_h`$ by grouping the edges of $`S_h`$ under the equivalence generated by common membership in a small-component equation. Keep isolated labels as singleton groups. The resulting factors are nonempty and independent in the pattern space. Each group has bounded diameter in $U$ depending only on $`\rho,k`$. Each generating link uses one component of order at most $`8k/\rho`$, and at most $k$ links are needed. Let $`p_h`$ retract onto $`Q_h`$ factor by factor, fixing admissible patterns and replacing invalid factor inputs by a fixed admissible choice. For an arbitrary word $z$ set

```math
f_h(z)=l_h(p_h(z|_{S_h})),\qquad F_h(x,z)=m_h+\alpha_h(x) f_h(z).
```

At every star good for $z$ the incident $F$ bits agree with the corrected evaluation on flat $z$. Thus every defect of $F$ still lists a defect in $`D^*_w`$. We use $F$ only in the proof. No encoder is required to observe the other party's input.

Call a group essential when varying only this factor can change $`l_h`$ on $`Q_h`$. Let $`R_h`$ be the union of the essential groups. Then $`f_h`$ depends only on $`R_h`$. Enabling $h$ means $`\alpha_h(x)=1`$. For an essential group take two witnessing patterns. Any two enabling rows must agree at some coordinate where these patterns differ, since otherwise a single local tuple could realize both, contradicting (4). Their projections on the group are pairwise agreeing. A uniform projection belongs to this set with probability at most $1/M$ by partitioning the address space into orbits under simultaneous addition of one modulo $M$. Each orbit consists of $M$ pairwise everywhere-different projections.

For each star form the vector space of bit functions on $`Q(T_w)`$ modulo the constant functions. Use the incident vectors

```math
v_{wh}=[q\mapsto l_h(q|_{S_h})] .
```

Surjectivity of the restriction proves that this vector is nonzero exactly when $`l_h`$ is nonconstant on $`Q_h`$. Thus any change of $`f_h`$ entails nonzero vectors at both ends, even for inadmissible word restrictions. Every pattern on $`T_w`$ in $`Q(T_w)`$ extends to a sole-defect word good at $w$, since the large component contains a vertex outside $`D^*_w`$. The parity of $F$ at $w$ is correct on each such extension for every row. Passing to classes therefore gives

```math
\sum_{h\ni w}\alpha_h(x)v_{wh}=0 \quad\text{for every }x. \qquad (5)
```

Take as terminals all stars bad for either of the two words under comparison. Elsewhere both restrictions belong to $`Q(T_w)`$, equal classes have equal changes, and the retained degree is even by subtracting two correct parities. Here retention means that the two $F$ values at fixed row differ. This verifies all three hypotheses of [the local lemma](stars.md).

Use its fixed augmented labels $`J_h`$. For any fixed path with $a$ distinct such labels the probability over a uniform row that it can be retained, even with the words chosen afterwards, satisfies

```math
\Pr_x[\text{all path edges can be retained}]\le3^{-a/C}. \qquad (6)
```

Indeed all contributing edges in (1) must be enabled, including side edges at a marked terminal. Take a maximal disjoint family of essential groups of those edges. Each group and all groups meeting it use at most $`C=C(\rho,k)`$ labels in total by the diameter bound and source degree. Thus at least $a/C$ disjoint projection tests must pass. They depend on independent coordinates of the uniform row, regardless of dependencies among the selectors. This proves (6).

## A walk yields a terminal trail

Independently of the row, walk on $U$ for $m$ steps from a uniform vertex, with probability $1/6$ per neighbor and the rest holding. Write $`v_i`$ for its position at time $i$. In either direction,

```math
\Pr[v_j=b\mid v_i=a]\le 1/u+\theta^{|i-j|},\qquad \theta=1-\rho^2/576 .
```

Indeed, for a nonnegative function $f$ supported on at most half the vertices, sum expansion over the level sets of $`f^2`$. This gives $`\sum_{ab\in E(U)}|f(a)^2-f(b)^2|\ge(\rho/4)\sum_v f(v)^2`$. Since $`\sum_{ab\in E(U)}(f(a)+f(b))^2\le6\sum_v f(v)^2`$, Cauchy–Schwarz bounds the Laplacian energy below by $`\rho^2/96`$ times squared norm. Apply this to the positive and negative parts after subtracting a median from a mean-zero vector. Their energies sum to at most the original energy and their squared norms sum to at least the original squared norm. The walk matrix is symmetric, identity minus one sixth of the Laplacian, with nonnegative spectrum by laziness. The bound follows by removing the constant eigenvector. Stationarity and symmetry justify the reverse estimate.

Put $`A(v)=\{w:v\in D^*_w\}`$. Each of $`A(v_0),A(v_m)`$ has expected size at most $`\lambda N/u=O(m)`$. The probability they meet is at most $`\lambda^2(N/u)(1/u+\theta^m)`$ by summing over lists. Thus with probability tending to one as $m$ grows the sets are disjoint and each has size at most $`(m+1)^2`$. They are nonempty since $F$ has an odd number of defects when the source has a sole defect.

Choose $z$ with sole defect at $`v_0`$ and obtain $z'$ by toggling each edge traversed an odd number of times. Its sole defect is $`v_m`$. On the disjointness event the terminal classes are exactly $`A(v_0),A(v_m)`$. Each contains an odd number of odd retained degrees, since the odd vertices are the symmetric difference of the two host defect sets for $F$. By the pairing lemma some retained trail $`\gamma`$ joins the two classes. The trail may have repeated vertices.

Let $Z$ be the number of distinct host edges in the union of $`P_e`$ for traversed source edges. Every retained edge has a changed label in its own $`R_h`$, hence belongs to this union. No physical edge is repeated on $`\gamma`$. A given undirected source edge is traversed at any one step with probability $1/(3u)$, so

```math
|\gamma|\le Z,\qquad \mathbb E Z\le mK/(3u). \qquad (7)
```

The expectation is unconditional. Side labels do not increase this cost.

## Counting short segments in both orders

Set $`r_0=\lfloor m/40\rfloor`$. Say a host edge touches time $i$ when $`v_i`$ is an endpoint of a label in $`J_h`$. Every edge on the trail touches some time. There are at most $21m$ host edges labelled at a given source vertex, since its at most three source edges each occur on fewer than $7m$ augmented sets.

**Anchors.** For each source vertex $v$ and length $`1\le L\le m+1`$ choose at most $`C_0L^2`$ host vertices using only $v,L$ and fixed data. Include $A(v)$ if its size is at most $`L^2`$. Also meet every simple path of length $`r_0`$ with at least $`r_0/L`$ edges labelled at $v$.

To construct the latter set, for $`L\ge r_0`$ take all ends of the labelled edges. Otherwise put $`a=\lceil r_0/L\rceil`$. Pack a maximal disjoint collection of balls of radius $`r_0`$ centered at possible starts of such paths. There are at most $21m/a=O(L)$ balls. Every eligible path lies in a ball of radius $`3r_0`$ around one of the chosen starts. Each enlarged ball is a tree as $`6r_0+1\lt m`$. Root it and repeatedly mark a deepest vertex whose remaining descendant subtree has at least $a$ labelled edges, discarding that subtree. This makes at most $21m/a$ marks per tree. After deleting the marks every component has fewer than $a$ labelled edges, by maximal depth at each step and the stopping condition. This proves the asserted bound with an absolute $`C_0`$.

For an interval $I$ of $L$ consecutive times, take the union of the anchors for its positions, of size at most $`C_0L^3`$. Every length-$`r_0`$ segment of $`\gamma`$ whose edges all touch times in $I$ meets an interval anchor. Indeed it is simple by girth, and some time in $I$ labels at least $`r_0/L`$ edges.

**First fix the walk.** Between any two distinct ordered interval anchors there is at most one simple path of length at most $`8r_0`$, since $`16r_0\lt m`$. This bounds their total by $`C_0^2L^6`$. Put $`d_L=\lceil a_0\log_2(2L)\rceil`$. Choose $`a_0`$ large enough, depending only on $`C,C_0`$, that by (6) the probability of any such retained path having more than $`d_L`$ augmented labels is at most

```math
C_0^2L^6 3^{-d_L/C}\le 2^{-20}L^{-10} .
```

**Now fix the row instead.** For each $`i\in I`$ condition only on $`v_i`$. This fixes its anchor set. At each such anchor the union in (2), ranging over **all** word pairs with the given row and admissible trail segments of at most $`d_L`$ labels, has size at most $`4d_L8^{d_L}`$. In particular no other walk positions have been used to choose this union. For $`b_L=\lceil b_0\log_2(2L)\rceil`$, the probability that some label in such a union touches $`j\in I`$ with $`|i-j|\gt b_L`$, summed over all $i,j$, is at most

```math
8 C_0 L^4 d_L 8^{d_L}(1/u+\theta^{b_L}).
```

The factor eight includes both ends of a source label and the four possible first edges. The prefactor is at most $`C_1 L^{5+3a_0}`$ for a fixed $`C_1`$. Take

```math
\delta=\frac{1}{20+3a_0}.
```

Then $`L^{15+3a_0}/u=o(1)`$ uniformly up to $`m+1\le2n^\delta`$. Choose $`b_0`$ so that $`C_1L^{15+3a_0}\theta^{b_L}\le 2^{-21}`$ for all $L$. The second probability is at most $`2^{-20}L^{-10}`$ for large $n$. These estimates use neither a distribution on the chosen trail nor a conditioning on its existence.

Call an interval bad when either test fails. The expected sum of bad lengths is at most $`2^{-19}(m+1)\sum_{L\ge1} L^{-9}`$. By Markov and the endpoint estimates, with probability at least $1/2$ the terminal classes survive disjoint and small and the sum of bad lengths is at most $(m+1)/100$. Fix such an outcome. In particular the full interval is good.

On any good interval, take a positive length segment of $`\gamma`$ of length at most $`8r_0`$ between interval anchors, oriented from a start anchored at $i$. The segment is simple with distinct ends by girth. Its augmented labels touch times in that interval **only** within $`b_L`$ of $i$, by the two tests. This holds in either direction because the pairing is symmetric. The full trail must have length more than $`8r_0`$. Otherwise some time touched by an edge would be within $`b_{m+1}`$ of both zero and $m$, impossible for large $m$.

## Paying for the full walk

Split $`\gamma`$ into $p$ consecutive pieces of lengths between $`r_0`$ and $`2r_0`$, appending a short remainder to the last full piece. For each consecutive pair of pieces take the smallest time interval spanning **all** times touched by that pair, including zero for the first pair and $m$ for the last. These $p-1$ spans cover all times since successive spans share a time touched by their common piece.

Each end span has length at most $`1+b_{m+1}`$. Use the endpoint and a full-interval anchor in the third piece from that end, enclosing the first two pieces in a segment of length at most $`6r_0`$. For an interior span let $I$ be its union with the two neighboring spans. In each flanking piece outside the middle pair there is an interval anchor since every edge there touches $I$. The segment between those anchors has length at most $`8r_0`$ and encloses the middle pair. If $I$ is good the middle span has length at most $`1+2b_{|I|}`$.

Fix $B$ so large that $`1+2b_{5s}\lt s`$ for integer $`s\gt B`$. A span of length $`s\gt B`$ is an end span, is contained in a bad interval, or overlaps a neighboring span of length at least $2s$. Otherwise its three-span union has length at most $5s$, contradicting the preceding bound. Enlarge intervals by their own length on each side. Enlargement preserves inclusion, and the enlargement of a span lies in that of any overlapping span at least twice as long. Following strictly increasing doublings thus covers every long span by the enlarged bad intervals and end spans. Consequently

```math
m+1\le B(p-1)+3(m+1)/100+6(1+b_{m+1}).
```

Hence $`p=\Omega(m)`$ and $`|\gamma|\ge r_0 p=\Omega(m^2)`$ on an event of probability at least $1/2$. By (7), $`K=\Omega(um)`$. Since $`u\gt n/3`$ and $`K\le2kN`$, this proves (3). Repeated visits carry no extra factor in (7) and every segment used for anchor uniqueness lies inside the original girth scale.
